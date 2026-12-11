# -*- coding: utf-8 -*-
"""Aritmetica da Tabela 6 -- os tres cenarios de 3,5 PB.

Nada aqui e digitado a mao no relatorio: a Tabela 6 de pesquisa/tabelas.md e
transcrita da saida deste script, e o script e a evidencia de que a conta pode
ser refeita por qualquer integrante com um comando.

  python pesquisa/cenario.py

Precos: ADLS Gen2, East US, ZRS em Hot/Cool/Cold e LRS em Archive, cotados em
07/09/2026 e conferidos por pesquisa/confere-precos.py contra a Retail Prices
API. Premissas: DECISOES.md 0.4 a 0.9, mais 1.3 (fator processado) e 1.4
(motor de processamento).

Regra da casa: nenhuma constante deste arquivo pode  ser inventada. Toda uma
delas aparece em pesquisa/tabelas.md com fonte e data.
"""
from __future__ import division

# --------------------------------------------------------------- premissas
BASE_GIB = 3259629          # decisao 0.4: 3,5 PB decimais convertidos uma vez
RETENCAO_MESES = 60         # decisao 0.5
TAM_OBJ_GIB = 0.25          # decisao 0.5: 256 MiB
EGRESS_GB = 5000            # decisao 0.5: 5 TB/mes decimais (a banda e decimal)
EGRESS_FRANQUIA_GB = 100    # 2c.2
VARRIDO_TB = 350            # decisao 0.5: volume VARRIDO por mes
FRAC_HOT_SET = 0.05         # decisao 0.5: fracao DISTINTA acessada por mes
FATOR_PROCESSADO = 2        # decisao 1.3
DISTRIB = {'Hot': 0.05, 'Cool': 0.15, 'Cold': 0.40, 'Archive': 0.40}  # 0.7

# ------------------------------------------------------------------ precos
# Hot e graduada; as demais tem faixa unica. Faixas em GiB (binarias).
HOT_FAIXAS = [(51200, 0.026000), (512000, 0.025000), (None, 0.023900)]
ARMAZENA = {'Cool': 0.019000, 'Cold': 0.004000, 'Archive': 0.000990}

# por 10 mil operacoes
LEITURA = {'Hot': 0.0050, 'Cool': 0.0130, 'Cold': 0.1300, 'Archive': 6.50}
ESCRITA = {'Hot': 0.0810, 'Cool': 0.1300, 'Cold': 0.2600, 'Archive': 0.1300}
# por GiB
RECUPERA = {'Hot': 0.0, 'Cool': 0.010000, 'Cold': 0.030000, 'Archive': 0.020000}
# retencao minima, em dias -- 5.1 / tab:camadas_a
RET_MIN_DIAS = {'Hot': 0, 'Cool': 30, 'Cold': 90, 'Archive': 180}

# Eixo de redundancia da decisao 0.6 -- coleta nova da Etapa 3, porque a Etapa 2
# so mediu a combinacao adotada (ZRS quente + LRS na Archive). Mesmo produto HNS,
# East US. A Archive NAO existe em ZRS nem em GZRS: na coluna GZRS ela cai para
# GRS, que e a redundancia geografica que a Archive suporta.
HOT_FAIXAS_RED = {
    'LRS':  [(51200, 0.021000), (512000, 0.020000), (None, 0.019100)],
    'ZRS':  [(51200, 0.026000), (512000, 0.025000), (None, 0.023900)],
    'GZRS': [(51200, 0.046000), (512000, 0.044200), (None, 0.042300)],
}
ARMAZENA_RED = {
    'LRS':  {'Cool': 0.015000, 'Cold': 0.003600, 'Archive': 0.000990},
    'ZRS':  {'Cool': 0.019000, 'Cold': 0.004000, 'Archive': 0.000990},
    'GZRS': {'Cool': 0.042000, 'Cold': 0.008500, 'Archive': 0.002990},
}
ARCHIVE_REAL = {'LRS': 'LRS', 'ZRS': 'LRS', 'GZRS': 'GRS'}

# Smart tier (decisao 1.2). Nao tem medidor proprio: cobra os medidores da
# camada de baixo. O piso dela e a Cold, porque nao suporta Archive.
SMART_DISTRIB = {'Hot': 0.05, 'Cool': 0.15, 'Cold': 0.80}

# Dedicated SQL pool (decisao 1.4), da coleta 2d.2
DEDICADO_24X7 = 11023.00    # DW1000c, 730 h/mes
DEDICADO_COMERCIAL = 2657.60  # DW1000c, 176 h/mes

EGRESS_1A_FAIXA = 0.087     # 2c.2, East US, primeira faixa paga
PROC_TB = 5.00              # 2d.1, serverless
REIDRATA_GIB_HORA = 10      # 5.2(b), por conta, recuperacao PRIORITARIA

# egresso para a internet, faixas graduadas de 2c.2 (East US). Unidade DECIMAL
# (2c.5): a pagina de banda declara "1 TB = 1,000 GB". Serve para precificar o
# que o cenario NAO paga -- ver a linha de egress interno da Tabela 6.
EGRESS_FAIXAS = [(100, 0.0), (10100, 0.087), (50100, 0.083),
                 (150100, 0.070), (500100, 0.050), (None, 0.050)]

# Reserva de capacidade de 3 anos (decisao 0.3 pediu a linha de comparacao).
# Coletada na Etapa 3, porque a Etapa 2 nao a tinha: produto
# 'Storage Reserved Capacity', East US, priceType 'Reservation'. A API publica o
# TOTAL do compromisso, nao o preco por GiB; as taxas abaixo sao derivadas do
# SKU de 1 PB dividido por 1.048.576 GiB x 36 meses -- e o fato de baterem em
# percentagens exatas sobre o pay-as-you-go (38% em Hot e Cool, 22% em Archive)
# e a evidencia de que a unidade "1 PB" da reserva e binaria, 1 PiB.
RESERVA_3A_TOTAL = {'Hot': 608510.00, 'Cool': 444680.00, 'Archive': 29150.00}
RESERVA_PIB_GIB = 2 ** 20
RESERVA_3A = dict((c, v / (RESERVA_PIB_GIB * 36.0))
                  for c, v in RESERVA_3A_TOTAL.items())
# Cold NAO tem reserva em East US -- a API nao devolve nenhum SKU Cold. E a
# camada de maior volume do Cenario B, o que limita o alcance da reserva.
RESERVA_INDISPONIVEL = ('Cold',)


# ------------------------------------------------- contraponto on-premises
# Decisao 1.5: preco de hardware vem de pagina publica de FABRICANTE, com URL e
# data, porque a Microsoft nao publica preco de hardware. Decisao 0.9: SO CapEx
# -- sem energia, espaco, rede, pessoal nem troca de disco. A assimetria e
# deliberada e favorece o on-premises.
#
# No de referencia: Supermicro ASG-2015S-E1CR24L-01-G2, unico no COMPLETAMENTE
# POPULADO com preco publico e conteudo de disco declarado que a coleta achou.
NO_PRECO = 52954.20         # store.supermicro.com, 07/09/2026
NO_HDD_N = 24               # 24x 3.5" SAS3
NO_HDD_TB = 22              # 22 TB DECIMAIS por disco (fabricante usa decimal)
NO_NUCLEOS = 32             # 1x AMD EPYC 9334
NO_RAM_GIB = 8 * 64         # 8x 64 GiB DDR5 -- RAM e sempre binaria
VIDA_UTIL_ANOS = 5          # premissa declarada

# Esquemas de redundancia. A escolha domina o resultado, e por isso ela e
# explicita em vez de embutida num "3,5 PB uteis".
ESQUEMAS = [
    (u'RAID-6 no no (22+2)', 22 / 24.0),
    (u'codigo de apagamento 8+2 entre nos', 0.80),
    (u'replicacao 3x', 1 / 3.0),
]


def gib(tb_decimais):
    return tb_decimais * 10 ** 12 / 2 ** 30


def hot(g):
    """Armazenamento em Hot, cobranca GRADUADA (5.2 a)."""
    total, piso = 0.0, 0
    for teto, preco in HOT_FAIXAS:
        if teto is None:
            total += max(0.0, g - piso) * preco
            break
        fatia = max(0.0, min(g, teto) - piso)
        total += fatia * preco
        piso = teto
    return total


def ops(n, preco_10k):
    return n / 10000.0 * preco_10k


def egresso_internet(gb):
    """Saida para a internet, cobranca GRADUADA (2c.2). So e usada para
    precificar a linha que o cenario NAO paga."""
    total, piso = 0.0, 0
    for teto, preco in EGRESS_FAIXAS:
        if teto is None:
            total += max(0.0, gb - piso) * preco
            break
        total += max(0.0, min(gb, teto) - piso) * preco
        piso = teto
    return total


# ------------------------------------------------------- volumes derivados
ingestao_gib = BASE_GIB / RETENCAO_MESES        # regime estacionario (0.5)
escritas_mes = ingestao_gib / TAM_OBJ_GIB       # objetos novos por mes
varrido_gib = gib(VARRIDO_TB)
leituras_mes = varrido_gib / TAM_OBJ_GIB        # OPERACOES de leitura por mes
vol = dict((c, BASE_GIB * f) for c, f in DISTRIB.items())

# O hot set e o dado DISTINTO tocado no mes (0.5: 5% da base, os 3 meses mais
# recentes). Os 350 TB varridos sao 2x isso -- cada objeto e lido duas vezes.
# A distincao so aparece no Cenario C: reidrata-se o dado distinto UMA vez,
# ainda que ele seja lido duas. Confundir os dois dobra a conta do C.
hot_set_gib = BASE_GIB * FRAC_HOT_SET
objetos_distintos = hot_set_gib / TAM_OBJ_GIB

# parcelas iguais nos tres cenarios
egresso = (EGRESS_GB - EGRESS_FRANQUIA_GB) * EGRESS_1A_FAIXA
processamento = VARRIDO_TB * FATOR_PROCESSADO * PROC_TB


def cenario_a():
    arm = hot(BASE_GIB)
    trans = ops(escritas_mes, ESCRITA['Hot']) + ops(leituras_mes, LEITURA['Hot'])
    return {'Armazenamento': arm, 'Transacoes': trans, 'Egress': egresso,
            'Processamento': processamento, 'Rehydrate': 0.0, 'Multa': 0.0}


def cenario_b():
    arm = hot(vol['Hot'])
    for c in ('Cool', 'Cold', 'Archive'):
        arm += vol[c] * ARMAZENA[c]
    # escrita da ingestao, que entra em Hot
    trans = ops(escritas_mes, ESCRITA['Hot'])
    # cada mes, uma coorte de um mes de ingestao desce um degrau. Mudar a
    # camada de um blob custa uma OPERACAO DE ESCRITA na camada de destino.
    for c in ('Cool', 'Cold', 'Archive'):
        trans += ops(escritas_mes, ESCRITA[c])
    # as consultas leem o hot set, que e a propria camada Hot (0.5 e 0.7)
    trans += ops(leituras_mes, LEITURA['Hot'])
    return {'Armazenamento': arm, 'Transacoes': trans, 'Egress': egresso,
            'Processamento': processamento, 'Rehydrate': 0.0, 'Multa': 0.0}


def cenario_c(segura_copia=False):
    """Base inteira em Archive. O que se le tem de ser reidratado antes.

    Reidratacao por COPIA, nao por mudanca de camada: o original fica em
    Archive e a copia nasce em camada online. E a escolha que evita a multa de
    retencao minima -- o hot set do Cenario C e o dado MAIS NOVO, que esta em
    Archive ha menos de 180 dias, e mudar a camada dele cobraria os dias que
    faltam (ver multa_mudanca_camada()). Destino Hot, e nao Cool, pela mesma
    razao: a copia vive cerca de um mes e a Cool tem minimo de 30 dias.

    Reidrata-se o dado DISTINTO (hot set), nao o volume varrido: o objeto e
    lido duas vezes no mes, mas sai do Archive uma vez so.

    segura_copia=True e a variante operacional: em vez de reidratar o hot set
    inteiro todo mes, reidrata-se so a coorte nova e a copia online e mantida
    pelos 3 meses da janela. Mesmo armazenamento, um terco da recuperacao.
    """
    reidratado = ingestao_gib if segura_copia else hot_set_gib
    objetos_reidratados = reidratado / TAM_OBJ_GIB
    arm = BASE_GIB * ARMAZENA['Archive'] + hot(hot_set_gib)
    trans = (ops(escritas_mes, ESCRITA['Archive'])       # ingestao em Archive
             + ops(objetos_reidratados, ESCRITA['Hot'])  # escrita das copias
             + ops(leituras_mes, LEITURA['Hot']))        # consultas leem a copia
    reidr = (ops(objetos_reidratados, LEITURA['Archive'])
             + reidratado * RECUPERA['Archive'])
    return {'Armazenamento': arm, 'Transacoes': trans, 'Egress': egresso,
            'Processamento': processamento, 'Rehydrate': reidr, 'Multa': 0.0}


def multa_mudanca_camada(idade_dias=60):
    """O que a reidratacao por MUDANCA DE CAMADA custaria de multa no Cenario C.

    Nao entra em nenhum total: existe para mostrar que a linha de multa so e
    zero por causa de uma escolha de implementacao declarada. O hot set tem em
    media 2 meses de Archive, contra o minimo de 180 dias.
    """
    restam = max(0, RET_MIN_DIAS['Archive'] - idade_dias)
    return hot_set_gib * ARMAZENA['Archive'] * (restam / 30.0)


def arm_redundancia(red):
    """Armazenamento do Cenario B numa das tres redundancias da decisao 0.6."""
    faixas = HOT_FAIXAS_RED[red]
    total, piso = 0.0, 0
    g = vol['Hot']
    for teto, preco in faixas:
        if teto is None:
            total += max(0.0, g - piso) * preco
            break
        total += max(0.0, min(g, teto) - piso) * preco
        piso = teto
    for c in ('Cool', 'Cold', 'Archive'):
        total += vol[c] * ARMAZENA_RED[red][c]
    return total


def onprem(eficiencia):
    """CapEx do contraponto on-premises, para uma eficiencia de redundancia.

    Retorna (nos, capex, util_gib). O numero de nos e INTEIRO e arredondado
    para cima: nao se compra 8,3 servidores.
    """
    import math
    bruto_no = gib(NO_HDD_N * NO_HDD_TB)      # GiB brutos por no
    util_no = bruto_no * eficiencia
    nos = int(math.ceil(BASE_GIB / util_no))
    return nos, nos * NO_PRECO, nos * util_no


def equilibrio_meses(capex, mensal_nuvem):
    """Em quantos meses a nuvem acumula o CapEx do on-premises."""
    return capex / mensal_nuvem


def sob_reserva(volumes):
    """Armazenamento do Cenario B com reserva de capacidade de 3 anos (0.3).

    So Hot, Cool e Archive tem reserva em East US; Cold fica a pay-as-you-go.
    Simplificacao declarada: a reserva e vendida em blocos de 100 TiB, 1 PiB e
    10 PiB, e aqui a taxa do bloco de 1 PiB e aplicada ao volume inteiro da
    camada. Blocos menores tem desconto menor, entao isto e otimista para a
    reserva -- a direcao do erro esta declarada, nao escondida.
    """
    total = 0.0
    for c in ('Hot', 'Cool', 'Cold', 'Archive'):
        if c in RESERVA_INDISPONIVEL:
            total += hot(volumes[c]) if c == 'Hot' else volumes[c] * ARMAZENA[c]
        else:
            total += volumes[c] * RESERVA_3A[c]
    return total


def brf(v, casas=2):
    s = '{:,.{}f}'.format(v, casas)
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')


LINHAS = ['Armazenamento', 'Transacoes', 'Egress', 'Processamento',
          'Rehydrate', 'Multa']

if __name__ == '__main__':
    print(u'PREMISSAS E VOLUMES DERIVADOS')
    print(u'  base ................. %s GiB' % brf(BASE_GIB, 0))
    print(u'  ingestao/mes ......... %s GiB  (base / %d meses)'
          % (brf(ingestao_gib, 0), RETENCAO_MESES))
    print(u'  escritas/mes ......... %s objetos de %s GiB'
          % (brf(escritas_mes, 0), brf(TAM_OBJ_GIB, 2)))
    print(u'  varrido/mes .......... %s GiB  (= %d TB decimais)'
          % (brf(varrido_gib, 0), VARRIDO_TB))
    print(u'  leituras/mes ......... %s objetos' % brf(leituras_mes, 0))
    print(u'  varrido / hot set .... %sx  (o hot set e a propria camada Hot)'
          % brf(varrido_gib / vol['Hot'], 2))
    print(u'  processado/mes ....... %s TB  (fator %dx, decisao 1.3)'
          % (brf(VARRIDO_TB * FATOR_PROCESSADO, 0), FATOR_PROCESSADO))
    print(u'')
    print(u'  distribuicao da decisao 0.7:')
    for c in ('Hot', 'Cool', 'Cold', 'Archive'):
        print(u'    %-8s %5.0f%%  %s GiB' % (c, DISTRIB[c] * 100, brf(vol[c], 0)))
    print(u'')

    print(u'MULTA DE RETENCAO MINIMA')
    print(u'  A politica da 0.7 mantem cada blob em Hot 3 meses, Cool 9,')
    print(u'  Cold 24 e Archive 24. Os minimos sao %d, %d e %d dias.'
          % (RET_MIN_DIAS['Cool'], RET_MIN_DIAS['Cold'], RET_MIN_DIAS['Archive']))
    for c, meses in (('Cool', 9), ('Cold', 24), ('Archive', 24)):
        dias = meses * 30
        ok = u'ok' if dias >= RET_MIN_DIAS[c] else u'MULTA'
        print(u'    %-8s %3d meses = %4d dias >= %3d  -> %s'
              % (c, meses, dias, RET_MIN_DIAS[c], ok))
    print(u'  Nenhum degrau vence antes do minimo: multa = 0 no Cenario B.')
    print(u'  No Cenario C a multa e zero por OUTRA razao, e ela e uma escolha:')
    print(u'  o hot set do C e o dado mais NOVO, que esta em Archive ha ~60')
    print(u'  dias contra o minimo de %d. Reidratar por MUDANCA DE CAMADA'
          % RET_MIN_DIAS['Archive'])
    print(u'  cobraria os %d dias que faltam: US$ %s/mes. Reidratar por COPIA'
          % (RET_MIN_DIAS['Archive'] - 60, brf(multa_mudanca_camada(60))))
    print(u'  deixa o original em Archive e nao vence minimo nenhum.')
    print(u'')

    cen = [('A - tudo Hot', cenario_a()),
           ('B - ciclo de vida', cenario_b()),
           ('C - tudo Archive', cenario_c())]

    print(u'TABELA 6 -- COMPOSICAO DO CUSTO MENSAL (USD)')
    print(u'  %-24s %14s %14s %14s' % ('', 'A', 'B', 'C'))
    for l in LINHAS:
        print(u'  %-24s %14s %14s %14s'
              % (l, brf(cen[0][1][l]), brf(cen[1][1][l]), brf(cen[2][1][l])))
    print(u'  %-24s %14s %14s %14s'
          % ('Egress interno [*]', brf(0), brf(0), brf(0)))
    tot = [sum(c[1].values()) for c in cen]
    print(u'  %-24s %14s %14s %14s'
          % ('TOTAL / mes', brf(tot[0]), brf(tot[1]), brf(tot[2])))
    print(u'  %-24s %14s %14s %14s'
          % ('TOTAL / ano', brf(tot[0] * 12), brf(tot[1] * 12), brf(tot[2] * 12)))
    print(u'  %-24s %14s %14s %14s'
          % ('TOTAL / 3 anos', brf(tot[0] * 36), brf(tot[1] * 36), brf(tot[2] * 36)))
    print(u'')
    print(u'  B contra A ........... %s%% do custo de A'
          % brf(tot[1] / tot[0] * 100, 1))
    print(u'  C contra B ........... %s%% do custo de B'
          % brf(tot[2] / tot[1] * 100, 1))
    print(u'')

    print(u'[*] A LINHA QUE NAO EXISTE -- o maior numero desta etapa e uma ausencia')
    varrido_gb_decimais = VARRIDO_TB * 1000
    evitado = egresso_internet(varrido_gb_decimais)
    print(u'  Synapse e Blob estao os dois em East US, e transferencia entre')
    print(u'  servicos Azure na mesma regiao e gratuita (2c.1). Os %d TB/mes'
          % VARRIDO_TB)
    print(u'  varridos pelas consultas custam, por isso, US$ 0,00 de egress.')
    print(u'  Se o mesmo volume saisse para a internet, pela conta graduada')
    print(u'  da 2c.2: US$ %s / mes -- %s%% do total do Cenario B, e mais que'
          % (brf(evitado), brf(evitado / tot[1] * 100, 0)))
    print(u'  o armazenamento inteiro dele (US$ %s).'
          % brf(cen[1][1]['Armazenamento']))
    saida_unica = egresso_internet(3500 * 1000)
    print(u'  Custo de SAIR: tirar os 3,5 PB de uma vez pela internet =')
    print(u'  US$ %s, uma vez (0.9 pede este numero a parte). A Azure isenta'
          % brf(saida_unica))
    print(u'  quem esta trocando de provedor -- credito a reivindicar (2c.6a).')
    print(u'')

    print(u'RESERVA DE CAPACIDADE DE 3 ANOS (decisao 0.3)')
    arm_res = sob_reserva(vol)
    b_res = dict(cen[1][1])
    b_res['Armazenamento'] = arm_res
    tot_res = sum(b_res.values())
    print(u'  taxas derivadas do SKU de 1 PiB, 3 anos (USD/GiB-mes):')
    for c in ('Hot', 'Cool', 'Cold', 'Archive'):
        if c in RESERVA_INDISPONIVEL:
            print(u'    %-8s SEM RESERVA em East US -- fica a pay-as-you-go' % c)
        else:
            pago = HOT_FAIXAS[0][1] if c == 'Hot' else ARMAZENA[c]
            print(u'    %-8s SKU 3 anos %12s  ->  %s USD/GiB-mes'
                  % (c, brf(RESERVA_3A_TOTAL[c]), brf(RESERVA_3A[c], 6)))
            print(u'    %-8s contra %s a pay-as-you-go .......... -%s%%'
                  % ('', brf(pago, 6), brf((1 - RESERVA_3A[c] / pago) * 100, 0)))
    print(u'  armazenamento do B: %s -> %s  (%s%%)'
          % (brf(cen[1][1]['Armazenamento']), brf(arm_res),
             brf((arm_res / cen[1][1]['Armazenamento'] - 1) * 100, 1)))
    print(u'  TOTAL do B / mes .... %s -> %s  (%s%%)'
          % (brf(tot[1]), brf(tot_res), brf((tot_res / tot[1] - 1) * 100, 1)))
    print(u'  TOTAL do B / 3 anos . %s -> %s'
          % (brf(tot[1] * 36), brf(tot_res * 36)))
    print(u'  A reserva alcanca so o armazenamento, e nem ele inteiro: a Cold,')
    print(u'  que e 40% da base, nao tem reserva em East US, e o serverless')
    print(u'  nao tem o que reservar (decisao 1.4).')
    print(u'')

    print(u'ABERTURA DAS TRANSACOES (USD/mes)')
    print(u'  A: escrita Hot %s + leitura Hot %s'
          % (brf(ops(escritas_mes, ESCRITA['Hot']), 2),
             brf(ops(leituras_mes, LEITURA['Hot']), 2)))
    print(u'  B: escrita Hot %s + transicoes Cool %s / Cold %s / Archive %s'
          % (brf(ops(escritas_mes, ESCRITA['Hot']), 2),
             brf(ops(escritas_mes, ESCRITA['Cool']), 2),
             brf(ops(escritas_mes, ESCRITA['Cold']), 2),
             brf(ops(escritas_mes, ESCRITA['Archive']), 2)))
    print(u'     + leitura Hot %s' % brf(ops(leituras_mes, LEITURA['Hot']), 2))
    print(u'  C: escrita Archive %s + escrita das copias reidratadas %s'
          % (brf(ops(escritas_mes, ESCRITA['Archive']), 2),
             brf(ops(objetos_distintos, ESCRITA['Hot']), 2)))
    print(u'     + leitura Hot %s' % brf(ops(leituras_mes, LEITURA['Hot']), 2))
    print(u'')

    print(u'ABERTURA DO REHYDRATE DO CENARIO C (USD/mes)')
    print(u'  recuperacao padrao %s GiB x %.3f/GiB ......... %s'
          % (brf(hot_set_gib, 0), RECUPERA['Archive'],
             brf(hot_set_gib * RECUPERA['Archive'])))
    print(u'  operacoes de leitura em Archive %s x %.2f/10k .. %s'
          % (brf(objetos_distintos, 0), LEITURA['Archive'],
             brf(ops(objetos_distintos, LEITURA['Archive']))))
    c3 = cenario_c(segura_copia=True)
    print(u'  VARIANTE: reidratar so a coorte nova e segurar a copia os 3')
    print(u'  meses da janela, em vez de reidratar o hot set todo mes:')
    print(u'    total do C ....... %s  contra %s  (%s%%)'
          % (brf(sum(c3.values())), brf(tot[2]),
             brf((sum(c3.values()) / tot[2] - 1) * 100, 1)))
    print(u'  E a variante operacionalmente realista, e nao esta adotada: o')
    print(u'  caso central supoe que "tudo Archive" nao mantem cache online.')
    print(u'')

    print(u'O TETO QUE NAO E DE PRECO -- vazao de reidratacao')
    print(u'  O unico numero de vazao que a Microsoft publica e de %d GiB/h por'
          % REIDRATA_GIB_HORA)
    print(u'  CONTA, e vale para a recuperacao PRIORITARIA (5.2b). Para a')
    print(u'  padrao -- que e a precificada acima, a 0,02/GiB -- nao ha numero')
    print(u'  agregado publicado: fica como NAO ENCONTRADO. O teto abaixo e,')
    print(u'  portanto, o da opcao que se paga para ser rapida.')
    for rot, g in ((u'hot set do C, por mes', hot_set_gib),
                   (u'volume varrido, por mes', varrido_gib),
                   (u'Archive do Cenario B (anos 4-5)', vol['Archive'])):
        h = g / REIDRATA_GIB_HORA
        print(u'    %-32s %11s GiB -> %10s h = %5s anos'
              % (rot, brf(g, 0), brf(h, 0), brf(h / 8760.0, 1)))
    print(u'  O Cenario C nao perde no preco: perde no prazo. Servir um mes de')
    print(u'  consultas exigiria reidratar por %s anos -- numa conta so.'
          % brf(hot_set_gib / REIDRATA_GIB_HORA / 8760.0, 1))
    print(u'')

    print(u'CONTRAPONTO ON-PREMISES (decisoes 1.5 e 0.9 -- SO CapEx)')
    bruto_no = gib(NO_HDD_N * NO_HDD_TB)
    print(u'  no de referencia: Supermicro ASG-2015S-E1CR24L-01-G2')
    print(u'  %d discos de %d TB decimais = %s TB brutos = %s GiB por no'
          % (NO_HDD_N, NO_HDD_TB, brf(NO_HDD_N * NO_HDD_TB, 0), brf(bruto_no, 0)))
    print(u'  preco publicado: US$ %s por no' % brf(NO_PRECO))
    print(u'  base a cobrir: %s GiB' % brf(BASE_GIB, 0))
    print(u'')
    print(u'  %-36s %4s %14s %10s %10s'
          % ('esquema de redundancia', 'nos', 'CapEx', 'equil.B', 'equil.res'))
    for rot, ef in ESQUEMAS:
        nos, capex, util = onprem(ef)
        m1 = equilibrio_meses(capex, tot[1])
        m2 = equilibrio_meses(capex, tot_res)
        print(u'  %-36s %4d %14s %7s mes %7s mes'
              % (rot, nos, brf(capex), brf(m1, 1), brf(m2, 1)))
    print(u'')
    print(u'  Leitura: "equil.B" e em quantos meses a fatura do Cenario B')
    print(u'  acumula o CapEx do on-premises. Depois desse ponto, comprar')
    print(u'  hardware teria saido mais barato -- SE o hardware nao custasse')
    print(u'  mais nada, que e exatamente o que a decisao 0.9 assumiu.')
    print(u'')
    print(u'  A ASSIMETRIA, escrita ao lado do resultado: ficaram de fora')
    print(u'  energia, refrigeracao, espaco, rede, pessoal, troca de disco ao')
    print(u'  longo dos %d anos, software de armazenamento distribuido e a' % VIDA_UTIL_ANOS)
    print(u'  migracao inicial dos 3,5 PB. Todos esses custos caem do lado')
    print(u'  ON-PREMISES. Logo os meses acima sao um PISO: o ponto de')
    print(u'  equilibrio real so pode ser mais tarde, nunca mais cedo.')
    print(u'  Nenhum deles foi estimado -- estimar sem fonte violaria a regra 1.')
    print(u'')
    print(u'  E nenhum destes esquemas iguala o ZRS: o ZRS espalha por tres')
    print(u'  zonas com energia e rede independentes, e as tres linhas acima')
    print(u'  sao de UM sitio. Igualar exigiria tres sitios -- custo de')
    print(u'  instalacao que a 0.9 poe fora da conta.')
    print(u'')
    for rot, ef in ESQUEMAS:
        nos, capex, util = onprem(ef)
        print(u'  %-36s util %s GiB (%s%% da base)'
              % (rot, brf(util, 0), brf(util / BASE_GIB * 100, 0)))
    print(u'')
    nos_c, _, _ = onprem(ESQUEMAS[1][1])   # caso central: 8+2, decisao 1.8
    print(u'  Computacao que vem junto no caso central (%d nos): %d nucleos e'
          % (nos_c, nos_c * NO_NUCLEOS))
    print(u'  %s TiB de RAM. Armazenamento e processamento ficam no MESMO no,'
          % brf(nos_c * NO_RAM_GIB / 1024.0, 1))
    print(u'  o que dispensa comprar uma camada de computacao a parte.')
    print(u'')
    print(u'  Custo da nuvem ao longo da vida util de %d anos (Cenario B):'
          % VIDA_UTIL_ANOS)
    print(u'    pay-as-you-go .... US$ %s' % brf(tot[1] * 12 * VIDA_UTIL_ANOS))
    print(u'    sob reserva 3 anos US$ %s' % brf(tot_res * 12 * VIDA_UTIL_ANOS))
    print(u'')

    print(u'SENSIBILIDADE -- uma premissa por vez, sobre o Cenario B')
    base_b = tot[1]
    t = []   # (rotulo, total, origem da premissa)

    def variante(rot, origem, **campos):
        d = cenario_b()
        d.update(campos)
        t.append((rot, sum(d.values()), origem))

    # --- 1.3: o fator processado/varrido -----------------------------------
    for f in (1, 6):
        variante(u'processado/varrido: %dx (usa 2x)' % f, u'1.3',
                 Processamento=VARRIDO_TB * f * PROC_TB)

    # --- 0.5: retencao ------------------------------------------------------
    for ret in (36, 96):
        fator = ret / float(RETENCAO_MESES)
        arm = hot(vol['Hot'] * fator)
        for c in ('Cool', 'Cold', 'Archive'):
            arm += vol[c] * fator * ARMAZENA[c]
        variante(u'retencao: %d meses (usa %d)' % (ret, RETENCAO_MESES), u'0.5',
                 Armazenamento=arm)

    # --- 0.5: volume varrido ------------------------------------------------
    for v in (175, 700):
        d = cenario_b()
        d['Processamento'] = v * FATOR_PROCESSADO * PROC_TB
        d['Transacoes'] = (d['Transacoes'] - ops(leituras_mes, LEITURA['Hot'])
                           + ops(gib(v) / TAM_OBJ_GIB, LEITURA['Hot']))
        t.append((u'varredura: %d TB/mes (usa %d)' % (v, VARRIDO_TB),
                  sum(d.values()), u'0.5'))

    # --- 0.5: egress --------------------------------------------------------
    variante(u'egress: 50 TB/mes (usa 5)', u'0.5',
             Egress=(50000 - EGRESS_FRANQUIA_GB) * EGRESS_1A_FAIXA)

    # --- 0.7: ciclo de vida sem a Archive -----------------------------------
    arm = hot(BASE_GIB * 0.05)
    for c, f in (('Cool', 0.15), ('Cold', 0.60), ('Archive', 0.20)):
        arm += BASE_GIB * f * ARMAZENA[c]
    variante(u'ciclo de vida com 20% em Archive (usa 40%)', u'0.7',
             Armazenamento=arm)

    # --- 0.6: o eixo de redundancia ----------------------------------------
    for red in ('LRS', 'GZRS'):
        variante(u'redundancia: %s (usa ZRS; Archive em %s)'
                 % (red, ARCHIVE_REAL[red]), u'0.6',
                 Armazenamento=arm_redundancia(red))

    # --- 1.2: Smart tier ----------------------------------------------------
    arm = hot(BASE_GIB * SMART_DISTRIB['Hot'])
    for c in ('Cool', 'Cold'):
        arm += BASE_GIB * SMART_DISTRIB[c] * ARMAZENA[c]
    variante(u'Smart tier no lugar do ciclo manual', u'1.2', Armazenamento=arm)

    # --- 1.4: dedicated pool no lugar do serverless -------------------------
    variante(u'dedicated DW1000c 24x7 (usa serverless)', u'1.4',
             Processamento=DEDICADO_24X7)
    variante(u'dedicated DW1000c 176 h/mes (usa serverless)', u'1.4',
             Processamento=DEDICADO_COMERCIAL)

    # --- 0.5 / 1.1: tamanho do objeto --------------------------------------
    for rot, tam in ((u'32 MiB', 0.03125), (u'64 KiB', 64 / 1048576.0)):
        escala = TAM_OBJ_GIB / tam
        variante(u'objeto de %s (usa 256 MiB): %sx mais operacoes'
                 % (rot, brf(escala, 0)), u'0.5 e 1.1',
                 Transacoes=cenario_b()['Transacoes'] * escala)

    # --- 0.3: reserva de 3 anos --------------------------------------------
    variante(u'reserva de capacidade de 3 anos', u'0.3',
             Armazenamento=sob_reserva(vol))

    # --- 2d.5: a unidade nao declarada do TB do serverless ------------------
    variante(u'TB do serverless binario (nao declarado na fonte)', u'2d.5',
             Processamento=VARRIDO_TB * 1e12 / 2 ** 40 * FATOR_PROCESSADO * PROC_TB)

    t.sort(key=lambda x: abs(x[1] - base_b), reverse=True)
    print(u'  ordenada pelo tamanho do efeito -- e esta ordem que responde')
    print(u'  "qual premissa, se errada, muda mais o total".')
    print(u'')
    print(u'  %-52s %12s %9s  %s' % ('premissa testada', 'total/mes', 'efeito', 'origem'))
    for rot, v, origem in t:
        print(u'  %-52s %12s %8s%%  %s'
              % (rot, brf(v), brf((v / base_b - 1) * 100, 1), origem))
    print(u'')
    print(u'  Cenario B, caso central ............................. %s' % brf(base_b))
    print(u'')

    print(u'NUMEROS QUE A PROSA DA 6.6 CITA')
    print(u'  transacoes do B como fracao da conta ... %s%%'
          % brf(cen[1][1]['Transacoes'] / tot[1] * 100, 2))
    print(u'  processamento a 1x .................... %s'
          % brf(VARRIDO_TB * 1 * PROC_TB))
    print(u'  processamento a 2x (caso central) ..... %s' % brf(processamento))
    print(u'  processamento a 6x .................... %s'
          % brf(VARRIDO_TB * 6 * PROC_TB))
    print(u'  dedicated DW1000c 24x7 ................ %s' % brf(DEDICADO_24X7))
    print(u'  dedicated DW1000c 176 h/mes ........... %s' % brf(DEDICADO_COMERCIAL))
    print(u'')

    print(u'RECONCILIACAO DA SMART TIER COM O PRE-CALCULO DA DECISAO 1.2')
    arm_smart = hot(BASE_GIB * SMART_DISTRIB['Hot'])
    for c in ('Cool', 'Cold'):
        arm_smart += BASE_GIB * SMART_DISTRIB[c] * ARMAZENA[c]
    arm_b = cen[1][1]['Armazenamento']
    print(u'  armazenamento Smart tier ...... %s' % brf(arm_smart))
    print(u'  armazenamento Cenario B ....... %s' % brf(arm_b))
    print(u'  efeito sobre o armazenamento .. %s%%'
          % brf((arm_smart / arm_b - 1) * 100, 1))
    print(u'  a decisao 1.2 registrou 23.894 contra 19.917, ou +20%.')
    print(u'  O percentual bate; o valor absoluto diverge em %s, e essa'
          % brf(23894 - arm_smart))
    print(u'  diferenca NAO foi reconstruida. Fica declarada.')
