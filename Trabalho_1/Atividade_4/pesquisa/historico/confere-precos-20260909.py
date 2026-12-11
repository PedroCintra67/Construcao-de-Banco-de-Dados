# -*- coding: utf-8 -*-
"""Reabre a Azure Retail Prices API e bate cada celula de preco de tabelas.md.

Uso:  python pesquisa/confere-precos.py

Nao precisa de autenticacao nem de biblioteca externa. A duracao varia conforme
o limite de requisicoes da API; respostas 429 e falhas 5xx sao repetidas.
Serve ao item "Amostragem de links reaberta e batida com o valor escrito" da
lista de conferencia de tabelas.md -- so que em vez de amostragem, todas.

Se um preco divergir, a saida diz qual celula, o que esta escrito e o que a API
devolve. Divergencia nao e necessariamente erro nosso: a Azure muda preco. O que
a regra do repositorio manda e reconferir a data de acesso e registrar em
postmortem.md secao 4.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = 'https://prices.azure.com/api/retail/prices'
API_VERSION = '2023-01-01-preview'
RETRYABLE_HTTP = {429, 500, 502, 503, 504}
MAX_RETRIES = 5
USER_AGENT = 'CBD-T4-UFRJ-price-verifier/1.0 (academic reproducibility)'


def fetch(filtro):
    """Devolve todos os itens do filtro OData, seguindo a paginacao."""
    itens = []
    url = BASE + '?' + urllib.parse.urlencode(
        {'api-version': API_VERSION, '$filter': filtro})
    while url:
        for tentativa in range(MAX_RETRIES):
            requisicao = urllib.request.Request(
                url, headers={'Accept': 'application/json',
                              'User-Agent': USER_AGENT})
            try:
                with urllib.request.urlopen(requisicao, timeout=90) as r:
                    d = json.load(r)
                break
            except urllib.error.HTTPError as erro:
                if (erro.code not in RETRYABLE_HTTP or
                        tentativa == MAX_RETRIES - 1):
                    raise
                cabecalho = erro.headers.get('Retry-After')
                try:
                    espera = float(cabecalho) if cabecalho else 2 ** tentativa
                except ValueError:
                    espera = 2 ** tentativa
                espera = min(30.0, max(1.0, espera))
                print('API respondeu HTTP %d; nova tentativa em %.0f s (%d/%d).'
                      % (erro.code, espera, tentativa + 2, MAX_RETRIES),
                      file=sys.stderr)
                time.sleep(espera)
        itens += d['Items']
        url = d.get('NextPageLink')
        time.sleep(1.0)
    return itens


def indexa(itens):
    """Chave: (regiao, produto, sku, medidor, piso da faixa)."""
    return {(i.get('armRegionName'), i.get('productName'), i.get('skuName'),
             i.get('meterName'), i.get('tierMinimumUnits')): i['retailPrice']
            for i in itens}


HNS = 'General Block Blob v2 Hierarchical Namespace'   # ADLS Gen2 -- decisao 1.1
FLAT = 'General Block Blob v2'                         # namespace plano -- so a 5.4
MGN = 'Rtn Preference: MGN'
SYN = 'Azure Synapse Analytics '

# Atencao ao nome do medidor na camada Archive: no produto HNS ele carrega a
# redundancia ("Archive LRS Read Operations"); no namespace plano, os medidores de
# operacao e de recuperacao NAO carregam ("Archive Read Operations"). Trocar um pelo
# outro devolve AUSENTE, nao um preco errado.

# (rotulo, valor escrito em tabelas.md, chave da API)
CASOS = [
    # ---- Tabela 5, produto ADLS Gen2 (decisao 1.1)
    ('T5  Hot ZRS armazenamento, 1a faixa',    0.026,   ('eastus', HNS, 'Hot ZRS', 'Hot ZRS Data Stored', 0.0)),
    ('T5  Hot ZRS armazenamento, 2a faixa',    0.025,   ('eastus', HNS, 'Hot ZRS', 'Hot ZRS Data Stored', 51200.0)),
    ('T5  Hot ZRS armazenamento, 3a faixa',    0.0239,  ('eastus', HNS, 'Hot ZRS', 'Hot ZRS Data Stored', 512000.0)),
    ('T5  Cool ZRS armazenamento',             0.019,   ('eastus', HNS, 'Cool ZRS', 'Cool ZRS Data Stored', 0.0)),
    ('T5  Cold ZRS armazenamento',             0.004,   ('eastus', HNS, 'Cold ZRS', 'Cold ZRS Data Stored', 0.0)),
    ('T5  Archive LRS armazenamento',          0.00099, ('eastus', HNS, 'Archive LRS', 'Archive LRS Data Stored', 0.0)),
    ('T5  Hot ZRS leitura / 10 mil',           0.005,   ('eastus', HNS, 'Hot ZRS', 'Hot ZRS Read Operations', 0.0)),
    ('T5  Hot ZRS escrita / 10 mil',           0.081,   ('eastus', HNS, 'Hot ZRS', 'Hot ZRS Write Operations', 0.0)),
    ('T5  Cool ZRS leitura / 10 mil',          0.013,   ('eastus', HNS, 'Cool ZRS', 'Cool ZRS Read Operations', 0.0)),
    ('T5  Cool ZRS escrita / 10 mil',          0.13,    ('eastus', HNS, 'Cool ZRS', 'Cool ZRS Write Operations', 0.0)),
    ('T5  Cold ZRS leitura / 10 mil',          0.13,    ('eastus', HNS, 'Cold ZRS', 'Cold ZRS Read Operations', 0.0)),
    ('T5  Cold ZRS escrita / 10 mil',          0.26,    ('eastus', HNS, 'Cold ZRS', 'Cold ZRS Write Operations', 0.0)),
    ('T5  Archive leitura padrao / 10 mil',    6.50,    ('eastus', HNS, 'Archive LRS', 'Archive LRS Read Operations', 0.0)),
    ('T5  Archive leitura alta prior. / 10 mil', 65.00, ('eastus', HNS, 'Archive LRS', 'Archive LRS Priority Read Operations', 0.0)),
    ('T5  Archive LRS escrita / 10 mil',       0.13,    ('eastus', HNS, 'Archive LRS', 'Archive LRS Write Operations', 0.0)),
    # ---- 5.1, custos de acesso
    ('5.1 Cool ZRS recuperacao / GiB',         0.01,    ('eastus', HNS, 'Cool ZRS', 'Cool ZRS Data Retrieval', 0.0)),
    ('5.1 Cold ZRS recuperacao / GiB',         0.03,    ('eastus', HNS, 'Cold ZRS', 'Cold ZRS Data Retrieval', 0.0)),
    ('5.1 Archive recuperacao padrao / GiB',   0.02,    ('eastus', HNS, 'Archive LRS', 'Archive LRS Data Retrieval', 0.0)),
    ('5.1 Archive recuperacao alta / GiB',     0.10,    ('eastus', HNS, 'Archive LRS', 'Archive LRS Priority Data Retrieval', 0.0)),
    ('5.1 Cool ZRS multa de retencao / GiB',   0.019,   ('eastus', HNS, 'Cool ZRS', 'Cool ZRS Early Delete', 0.0)),
    ('5.1 Cold ZRS multa de retencao / GiB',   0.004,   ('eastus', HNS, 'Cold ZRS', 'Cold ZRS Early Delete', 0.0)),
    ('5.1 Archive LRS multa / GiB',            0.00099, ('eastus', HNS, 'Archive LRS', 'Archive LRS Early Delete', 0.0)),
    ('5.1 Cold ZRS escrita de dados / GiB',    0.0,     ('eastus', HNS, 'Cold ZRS', 'Cold ZRS Data Write', 0.0)),
    # ---- 5.3, comparacao regional
    ('5.3 Hot ZRS Brazil South, 1a faixa',     0.0407,  ('brazilsouth', HNS, 'Hot ZRS', 'Hot ZRS Data Stored', 0.0)),
    ('5.3 Hot ZRS Brazil South, 3a faixa',     0.0374,  ('brazilsouth', HNS, 'Hot ZRS', 'Hot ZRS Data Stored', 512000.0)),
    ('5.3 Archive LRS Brazil South',           0.00362, ('brazilsouth', HNS, 'Archive LRS', 'Archive LRS Data Stored', 0.0)),
    # ---- 5.4, namespace plano: o produto que NAO usamos, medido para a comparacao
    ('5.4 plano Hot ZRS armaz. 2a faixa',      0.02496, ('eastus', FLAT, 'Hot ZRS', 'Hot ZRS Data Stored', 51200.0)),
    ('5.4 plano Hot ZRS armaz. 3a faixa',      0.02392, ('eastus', FLAT, 'Hot ZRS', 'Hot ZRS Data Stored', 512000.0)),
    ('5.4 plano Hot ZRS leitura / 10 mil',     0.004,   ('eastus', FLAT, 'Hot ZRS', 'Hot ZRS Read Operations', 0.0)),
    ('5.4 plano Hot ZRS escrita / 10 mil',     0.0625,  ('eastus', FLAT, 'Hot ZRS', 'Hot ZRS Write Operations', 0.0)),
    ('5.4 plano Cool ZRS leitura / 10 mil',    0.01,    ('eastus', FLAT, 'Cool ZRS', 'Cool ZRS Read Operations', 0.0)),
    ('5.4 plano Cool ZRS escrita / 10 mil',    0.10,    ('eastus', FLAT, 'Cool ZRS', 'Cool ZRS Write Operations', 0.0)),
    ('5.4 plano Cold ZRS leitura / 10 mil',    0.10,    ('eastus', FLAT, 'Cold ZRS', 'Cold ZRS Read Operations', 0.0)),
    ('5.4 plano Cold ZRS escrita / 10 mil',    0.20,    ('eastus', FLAT, 'Cold ZRS', 'Cold ZRS Write Operations', 0.0)),
    ('5.4 plano Archive leitura / 10 mil',     5.00,    ('eastus', FLAT, 'Archive LRS', 'Archive Read Operations', 0.0)),
    ('5.4 plano Archive leitura alta / 10 mil', 50.00,  ('eastus', FLAT, 'Archive LRS', 'Archive Priority Read Operations', 0.0)),
    ('5.4 plano Archive LRS escrita / 10 mil', 0.10,    ('eastus', FLAT, 'Archive LRS', 'Archive LRS Write Operations', 0.0)),
    ('5.4 plano Archive Brazil South',         0.0032,  ('brazilsouth', FLAT, 'Archive LRS', 'Archive LRS Data Stored', 0.0)),
    # ---- 2c, egress
    ('2c  entrada de dados, East US',          0.0,     ('eastus', MGN, 'Standard', 'Standard Data Transfer In', 0.0)),
    ('2c  saida internet, faixa 100 GB',       0.087,   ('eastus', MGN, 'Standard', 'Standard Data Transfer Out', 100.0)),
    ('2c  saida internet, 2a faixa',           0.083,   ('eastus', MGN, 'Standard', 'Standard Data Transfer Out', 10335.0)),
    ('2c  saida internet, 3a faixa',           0.07,    ('eastus', MGN, 'Standard', 'Standard Data Transfer Out', 51295.0)),
    ('2c  saida internet, 4a faixa',           0.05,    ('eastus', MGN, 'Standard', 'Standard Data Transfer Out', 153695.0)),
    ('2c  saida internet, Brazil South',       0.181,   ('brazilsouth', MGN, 'Standard', 'Standard Data Transfer Out', 100.0)),
    ('2c  inter-regiao, East US',              0.02,    ('eastus', MGN, 'Standard', 'Standard Inter-Region Data Transfer', 0.0)),
    ('2c  inter-regiao, Brazil South',         0.16,    ('brazilsouth', MGN, 'Standard', 'Standard Inter-Region Data Transfer', 0.0)),
    ('2c  entre zonas de disponibilidade',     0.01,    ('eastus', MGN, 'Standard', 'Standard Inter-Availability Zone Data Transfer Out', 0.0)),
    ('2c  replicacao geografica v2',           0.02,    ('eastus', 'Storage - Bandwidth', 'Geo-Replication v2', 'Geo-Replication v2 Data Transfer', 0.0)),
    # ---- 2d, Synapse
    ('2d  serverless, por TB processado',      5.00,    ('eastus', SYN + 'Serverless SQL Pool', 'Standard', 'Standard Data Processed', 0.0)),
    ('2d  dedicated DW100c, hora',             1.51,    ('eastus', SYN + 'Dedicated SQL Pool', 'DW100c', '100 DWUs', 0.0)),
    ('2d  dedicated DW1000c, hora',            15.10,   ('eastus', SYN + 'Dedicated SQL Pool', 'DW1000c', '100 DWUs', 0.0)),
    ('2d  dedicated DW3000c, hora',            45.30,   ('eastus', SYN + 'Dedicated SQL Pool', 'DW3000c', '100 DWUs', 0.0)),
    ('2d  dedicated DW30000c, hora',           453.00,  ('eastus', SYN + 'Dedicated SQL Pool', 'DW30000c', '100 DWUs', 0.0)),
    ('2d  armazenamento do pool, TB-mes',      23.00,   ('eastus', SYN + 'SQL Provisioned Storage', 'Standard', 'Standard Data Stored', 0.0)),
    ('2d  Spark mem-optimized, vCore-hora',    0.138,   ('eastus', SYN + 'Serverless Apache Spark Pool - Memory Optimized', 'vCore', 'vCore', 0.0)),
    ('2d  Data Explorer, vCore-hora',          0.219,   ('eastus', SYN + 'Data Explorer', '1 vCore', 'vCore', 0.0)),
]

CONSULTAS = [
    "serviceName eq 'Storage' and armRegionName eq 'eastus' and productName eq 'General Block Blob v2 Hierarchical Namespace' and priceType eq 'Consumption'",
    "serviceName eq 'Storage' and armRegionName eq 'brazilsouth' and productName eq 'General Block Blob v2 Hierarchical Namespace' and priceType eq 'Consumption'",
    "serviceName eq 'Storage' and armRegionName eq 'eastus' and productName eq 'General Block Blob v2' and priceType eq 'Consumption'",
    "serviceName eq 'Storage' and armRegionName eq 'brazilsouth' and productName eq 'General Block Blob v2' and priceType eq 'Consumption'",
    "serviceName eq 'Storage' and armRegionName eq 'eastus' and productName eq 'Storage - Bandwidth' and priceType eq 'Consumption'",
    "serviceName eq 'Bandwidth' and priceType eq 'Consumption'",
    "serviceName eq 'Azure Synapse Analytics' and armRegionName eq 'eastus' and priceType eq 'Consumption'",
]


def main():
    precos = {}
    for filtro in CONSULTAS:
        precos.update(indexa(fetch(filtro)))

    ok = divergentes = ausentes = 0
    for rotulo, escrito, chave in CASOS:
        if chave not in precos:
            print('AUSENTE   %-40s a chave nao existe mais na API: %s' % (rotulo, chave))
            ausentes += 1
        elif abs(precos[chave] - escrito) < 1e-9:
            ok += 1
        else:
            print('DIVERGE   %-40s escrito %s | API %s' % (rotulo, escrito, precos[chave]))
            divergentes += 1

    print('\n%d conferidos, %d divergentes, %d ausentes' % (ok, divergentes, ausentes))
    return 0 if (divergentes or ausentes) == 0 else 1


if __name__ == '__main__':
    raise SystemExit(main())
