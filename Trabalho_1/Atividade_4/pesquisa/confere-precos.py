"""Reconferência somente de leitura de todos os medidores usados no modelo atual.

Não altera snapshots. Em divergência, coletar novamente e revisar os resultados.
"""
from concurrent.futures import ThreadPoolExecutor
import json,time,urllib.request
import modelo_fluxo as m

def fetch(url):
    items=[]
    while url:
        for attempt in range(5):
            try:
                with urllib.request.urlopen(url,timeout=60) as response:d=json.load(response)
                break
            except Exception:
                if attempt==4:raise
                time.sleep(2**attempt)
        items.extend(d['Items']);url=d.get('NextPageLink')
    return items

def verify(group):
    url,expected=group
    live=fetch(url)
    errors=[]
    for e in expected:
        values={i['retailPrice'] for i in live if (i['productName'],i['skuName'],i['meterName'],i['tierMinimumUnits'])==(e['product'],e['sku'],e['meter'],e['tier'])}
        if values!={e['price']}:errors.append((e['meter'],e['price'],sorted(values)))
    return len(expected),errors

if __name__=='__main__':
    groups={}
    for item in m.USED:groups.setdefault(item['url'],[]).append(item)
    total=0;errors=[]
    with ThreadPoolExecutor(max_workers=3) as pool:
        for count,issues in pool.map(verify,groups.items()):total+=count;errors+=issues
    print(f'{total} medidores conferidos na API pública. Divergências: {len(errors)}.')
    for error in errors:print(error)
    raise SystemExit(bool(errors))
