"""Confere resultados semânticos, referências e consistência PDF/Slidev."""
from pathlib import Path
import sys,re,json
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'pesquisa'))
import modelo_fluxo as m
from pypdf import PdfReader

def check():
    expected=m.results()
    stored=json.loads((ROOT/'pesquisa/resultados.json').read_text(encoding='utf-8'))
    assert stored==expected,'resultados.json desatualizado'
    sources={name:(ROOT/path).read_text(encoding='utf-8') for name,path in [('tex','relatorio/main.tex'),('slides','slides/slides.md'),('memoria','pesquisa/tabelas.md')]}
    totals=list(expected['scenario_totals'].values())+[expected['flow']['subtotal_mdf'],expected['flow']['subtotal_db'],expected['initial']['Parcial inicial MDF'],expected['initial']['Parcial inicial Databricks']]
    for name,content in sources.items():
        for value in totals:assert m.br(value) in content,(name,value)
    for path in ['relatorio/main.pdf','slides/slides-export.pdf']:
        pdf='\n'.join(p.extract_text() for p in PdfReader(ROOT/path).pages)
        for value in totals:assert m.br(value) in pdf,(path,value)
    tex=sources['tex'];bib=(ROOT/'relatorio/ref.bib').read_text(encoding='utf-8')
    keys=set(re.findall(r'^@\w+\{([^,]+),',bib,re.M))
    cited={k.strip() for group in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',tex) for k in group.split(',')}
    assert not cited-keys,('Citações ausentes',cited-keys)
    labels=re.findall(r'\\label\{([^}]+)\}',tex)
    assert len(labels)==len(set(labels)), 'Rótulos duplicados'
    assert not re.search(r'@@|\[a completar\]|\\todoc',tex),'Marcador incompleto'
    assert 'D_{MDF}' in tex and 'D_{DB}' in tex,'Auxiliares omitidos'
    log=(ROOT/'relatorio/main.log').read_text(encoding='utf-8',errors='replace')
    assert not re.search(r'undefined|multiply defined|Overfull|Missing character',log,re.I),'Avisos materiais no log'
    print('OK: sete totais nos fontes e PDFs; modelo sincronizado; citações, rótulos e log conferidos.')

if __name__=='__main__':check()
