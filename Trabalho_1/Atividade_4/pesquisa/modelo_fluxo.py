"""Modelo de custos: preços verificáveis e hipóteses explícitas de consumo."""
from pathlib import Path
import json, math
ROOT=Path(__file__).resolve().parent
GIB=2**30
BASE=3.5e15/GIB
ING=BASE/60
DAY=ING/30
FILE=.25
CHUNK=4/1024
USED=[]

def tariff(dataset,product,sku,meter,tier=0):
    d=json.loads((ROOT/'evidencias'/f'{dataset}.json').read_text(encoding='utf-8'))
    prices={i['retailPrice'] for i in d['Items'] if i['productName']==product and i['skuName']==sku and i['meterName']==meter and i['tierMinimumUnits']==tier}
    if len(prices)!=1: raise ValueError((dataset,sku,meter,prices))
    USED.append({'dataset':dataset,'product':product,'sku':sku,'meter':meter,'tier':tier,'price':next(iter(prices)),'url':d['url'],'accessed':d.get('accessed_utc','2026-09-10')})
    return prices.pop()

def adf(m):return tariff('adf','Azure Data Factory v2','Cloud','Cloud '+m)
P={'copy':adf('Data Movement'),'orchestration':adf('Orchestration Activity Run'),'internal':adf('Pipeline Activity'),'external':adf('External Pipeline Activity'),'monitor':adf('Monitoring Operations'),'entities':adf('Read Write Operations'),
   'mdf':tariff('adf','Azure Data Factory v2 Data Flow - General Purpose','vCore','vCore'),
   'dbu':tariff('databricks','Azure Databricks','Premium Jobs Compute','Premium Jobs Compute DBU'),
   'dbsql':tariff('databricks','Azure Databricks Regional','Premium Serverless SQL','Premium Serverless SQL DBU'),
   'vm':tariff('vm','Virtual Machines DSv2 Series','DS13 v2','DS13 v2'),
   'p10':tariff('premium-disks','Premium SSD Managed Disks','P10 LRS','P10 LRS Disk'),
   'p20':tariff('premium-disks','Premium SSD Managed Disks','P20 LRS','P20 LRS Disk')}
P['synapse_sql']=tariff('synapse','Azure Synapse Analytics Serverless SQL Pool','Standard','Standard Data Processed')
P['egress']=tariff('bandwidth','Rtn Preference: MGN','Standard','Standard Data Transfer Out',100)
DBSQL_DBU_HOUR=24       # warehouse Medium serverless
DBSQL_HOURS_DAY=6       # hipótese central de tempo ativo, não benchmark
DBSQL_DAYS=30
def blob(c,m,t=0):
    sku=c+(' LRS' if c=='Archive' else ' ZRS')
    return tariff('blob','General Block Blob v2 Hierarchical Namespace',sku,sku+' '+m,t)
STORAGE={c:blob(c,'Data Stored') for c in ('Cool','Cold','Archive')}
R={c:blob(c,'Read Operations') for c in ('Hot','Cool','Cold','Archive')}
W={c:blob(c,'Write Operations') for c in ('Hot','Cool','Cold','Archive')}
REC={c:blob(c,'Data Retrieval') for c in ('Cold','Archive')}
HOT=[(51200,blob('Hot','Data Stored')),(512000,blob('Hot','Data Stored',51200)),(math.inf,blob('Hot','Data Stored',512000))]
def hot(v):
    out=low=0.
    for high,p in HOT:
        out+=max(0,min(v,high)-low)*p
        low=high
    return out
def read(v,c='Hot'):return v/CHUNK*R[c]/10000
def write(v,c='Hot'):return (v/CHUNK+v/FILE)*W[c]/10000

def serving(engine='databricks_sql',hours_day=DBSQL_HOURS_DAY):
    if engine=='databricks_sql':
        query=DBSQL_DBU_HOUR*hours_day*DBSQL_DAYS*P['dbsql']
        label='Databricks SQL serverless (Medium, 24 DBU/h)'
    elif engine=='synapse':
        query=700*P['synapse_sql']
        label='Synapse serverless (700 TB processados)'
    else:
        raise ValueError(engine)
    return {label:query,'Saída de resultados':4900*P['egress']}

def scenarios(engine='databricks_sql',hours_day=DBSQL_HOURS_DAY):
    shared=serving(engine,hours_day)
    reads=read(350e12/GIB)
    a={'Acervo':hot(BASE),'Operações':write(ING)+reads,**shared}
    b={'Acervo':hot(BASE*.05)+BASE*(.15*STORAGE['Cool']+.4*STORAGE['Cold']+.4*STORAGE['Archive']),
       'Operações':write(ING)+reads+ING/FILE*(W['Cool']+W['Cold'])/10000+read(ING,'Cold')+write(ING,'Archive'),
       'Recuperação Cold para cópia':ING*REC['Cold'],'Execução da cópia entre contas':32*30*P['copy'],**shared}
    c={'Acervo':BASE*STORAGE['Archive']+hot(BASE*.05),'Operações':write(ING,'Archive')+write(BASE*.05)+reads,
       'Reidratação padrão':BASE*.05*REC['Archive']+BASE*.05/FILE*R['Archive']/10000,**shared}
    return {'A — tudo Hot':a,'B — ciclo de vida':b,'C — Archive + cópia mensal':c}

def flow(hours=6,copy_hours=1.5,raw_factor=2,raw_days=7,repeats=0,volume_factor=1):
    hours=math.ceil(hours*60)/60
    copy_hours=math.ceil(copy_hours*60)/60
    n=30+repeats
    treated=DAY*volume_factor
    raw=treated*raw_factor
    extra=hot(BASE*.05+raw*raw_days+treated)-hot(BASE*.05)
    common={'Cópia de ingestão (64 DIU)':64*copy_hours*n*P['copy'],
      'Orquestração (20 unidades/lote)':20*n/1000*P['orchestration'],
      'Controle (10 atividades de 1 min)':10*n/60*P['internal'],
      'Monitoramento (3000 registros)':3000/50000*P['monitor'],
      'Operações ADF (1000 entidades)':1000/50000*P['entities'],
      'Armazenamento bruto e intermediário':extra,
      'Operações adicionais do lake':n*(write(raw)+write(treated)+read(raw+2*treated))}
    mdf={'Mapping Data Flows (80 vCore)':80*hours*n*P['mdf']}
    db={'VMs (9 DS13 v2)':9*hours*n*P['vm'],'DBUs (2 por nó/h)':9*2*hours*n*P['dbu'],
       'Provisão discos (9 P10 + 8 P20)':(9*P['p10']+8*P['p20'])*math.ceil(hours)*n/730,
       'Atividade externa ADF':hours*n*P['external']}
    base_mdf=sum(scenarios('synapse')['B — ciclo de vida'].values())
    base_db=sum(scenarios('databricks_sql')['B — ciclo de vida'].values())
    return {'common':common,'mdf':mdf,'db':db,'subtotal_mdf':base_mdf+sum(common.values())+sum(mdf.values()),'subtotal_db':base_db+sum(common.values())+sum(db.values()),
      'raw_day_tb':raw*GIB/1e12,'copy_MBps':raw*GIB/(copy_hours*3600)/1e6,'transform_MBps':raw*GIB/((hours-.25)*3600)/1e6}

def initial():
    n=1800
    copy=64*1.5*n*P['copy']
    operations=write(BASE*2)+write(BASE)*2+read(BASE*4)
    mdf=80*6*n*P['mdf']
    db=9*6*n*(P['vm']+2*P['dbu'])
    disks=(9*P['p10']+8*P['p20'])*6*n/730
    orch=20*n/1000*P['orchestration']+10*n/60*P['internal']
    return {'Lotes equivalentes':n,'Horas de cópia':1.5*n,'Horas de transformação':6*n,'Volume bruto (PB)':7.,'Cópia':copy,'Operações lake':operations,'Orquestração e controle':orch,
       'Transformação MDF':mdf,'VMs e DBUs':db,'Provisão discos Databricks':disks,'Atividade externa ADF':6*n*P['external'],
       'Parcial inicial MDF':copy+operations+orch+mdf,'Parcial inicial Databricks':copy+operations+orch+db+disks+6*n*P['external']}

def br(v,p=2):return f'{v:,.{p}f}'.replace(',','X').replace('.',',').replace('X','.')
def results():
    s=scenarios('databricks_sql'); f=flow()
    sens={'Central (6 h)':f,'Transformação em 3 h':flow(hours=3),'Transformação em 12 h (fora da janela)':flow(hours=12),
      'Pico 3x sustentado, tempo linear':flow(hours=17.5,copy_hours=4.5,volume_factor=3),
      'Bruto 1x, mesma vazão':flow(hours=3.125,copy_hours=.75,raw_factor=1),
      'Bruto 3x, mesma vazão':flow(hours=8.875,copy_hours=2.25,raw_factor=3),
      'Retenção bruta 30 dias':flow(raw_days=30),'Um lote reexecutado':flow(repeats=1)}
    serving_sensitivity={f'Databricks SQL — {h} h/dia':sum(serving('databricks_sql',h).values()) for h in (3,6,12)}
    serving_sensitivity['Synapse serverless — 700 TB/mês']=sum(serving('synapse').values())
    return {'prices':P,'storage_prices':STORAGE,'serving':{'databricks_sql':serving('databricks_sql'),'synapse':serving('synapse')},'serving_sensitivity':serving_sensitivity,'scenarios':s,'scenario_totals':{k:sum(v.values()) for k,v in s.items()},'flow':f,
      'sensitivity':{k:{'MDF':v['subtotal_mdf'],'Databricks':v['subtotal_db']} for k,v in sens.items()},'initial':initial(),
      'units':{'base_gib':BASE,'ingestion_tb':ING*GIB/1e12,'daily_tb':DAY*GIB/1e12,'raw_retained_gib':DAY*14,'intermediate_gib':DAY},
      'hardware':{'nodes':10,'capex':529542.,'equivalence_months':529542./sum(s['B — ciclo de vida'].values())}}

def export():
    d=results()
    (ROOT/'resultados.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
    lines=['# Memória de cálculo vigente — 11/09/2026','','Histórico em `historico/`. Tarifas: Azure Retail Prices API, East US, USD, Consumption. Snapshots completos, consultas e datas UTC em `evidencias/`. Quantidades e tempos: hipóteses do modelo `modelo_fluxo.py`, não medições.','',
      'Subtotais não incluem auxiliares desconhecidos (D_MDF e D_DB), rede privada, suporte, pessoal, BI, tributos e extração nas fontes. Provisão de discos Databricks é hipótese de orçamento, não inventário padrão.','']
    def section(title,values):
        lines.extend(['## '+title,'','| Componente | Valor | Origem |','|---|---:|---|'])
        for k,v in values.items():
            if isinstance(v,(float,int)):lines.append(f'| {k} | {br(v)} | Modelo + API oficial, 10/09/2026 |')
        lines.append('')
    section('Tarifas',P);section('Armazenamento',STORAGE);section('Unidades',d['units'])
    section('Serving principal — Databricks SQL',d['serving']['databricks_sql'])
    section('Serving alternativo — Synapse',d['serving']['synapse'])
    section('Sensibilidade da camada SQL',d['serving_sensitivity'])
    for k,v in d['scenarios'].items():section(k,{**v,'Subtotal':sum(v.values())})
    for k in ('common','mdf','db'):section('Fluxo '+k,f:=d['flow'][k])
    section('Consolidado',d['flow']);section('Carga inicial',d['initial']);section('Hardware',d['hardware'])
    for k,v in d['sensitivity'].items():section(k,v)
    lines.extend(['## Fórmulas','',
      '- GiB = bytes/2^30; entrada mensal = 3,5 PB/60; lote = entrada mensal/30.',
      '- Cópia = DIU × horas/lote × lotes × tarifa. MDF = vCores × horas × lotes × tarifa + D_MDF.',
      '- Databricks = nós × horas × lotes × (VM/h + DBU/nó-h × tarifa/DBU-h) + discos + atividade externa ADF + D_DB.',
      '- Databricks SQL central = 24 DBU/h (Medium serverless) × 6 h/dia × 30 dias × tarifa/DBU-h. Synapse alternativo = 700 TB processados × tarifa/TB.',
      '- Discos: provisão 9 P10 + 8 P20; tarifa mensal/730 × horas arredondadas para cima × lotes.',
      '- Requisições: leitura em unidades de 4 MiB; escrita em 4 MiB + commit por arquivo médio de 256 MiB. O conector pode emitir mais requisições.',
      '- D_MDF: discos e armazenamento interno do Data Flow. D_DB: diferença para provisão de discos + armazenamento interno. Valores não medidos; não são zero.',
      '- Carga inicial: 1800 lotes equivalentes; adicionar integral do volume armazenado por tempo de migração, implantação e extração. Não é orçamento fechado nem prazo garantido.',
    ])
    lines.extend(['','## Rastreabilidade dos medidores','', '| Arquivo | Produto / SKU / medidor / faixa | Tarifa | Fonte e acesso |','|---|---|---:|---|'])
    for item in USED:
        lines.append(f"| evidencias/{item['dataset']}.json | {item['product']} / {item['sku']} / {item['meter']} / {item['tier']} | {item['price']} | [API oficial]({item['url']}) — {item['accessed']} |")
    (ROOT/'tabelas.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({'cenarios':d['scenario_totals'],'fluxos':{k:d['flow'][k] for k in ('subtotal_mdf','subtotal_db')},'inicial':d['initial']},ensure_ascii=False,indent=2))

if __name__=='__main__':export()
