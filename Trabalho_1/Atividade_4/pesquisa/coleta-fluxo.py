"""Coleta pública reproduzível, sem credenciais, para a revisão de 10/09/2026."""
import concurrent.futures
import datetime
import json
from pathlib import Path
import time
import sys
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parent
FILTERS = {
    'premium-disks': "serviceName eq 'Storage' and armRegionName eq 'eastus' and productName eq 'Premium SSD Managed Disks' and priceType eq 'Consumption'",
    'adf': "serviceName eq 'Azure Data Factory v2' and armRegionName eq 'eastus' and priceType eq 'Consumption'",
    'databricks': "serviceName eq 'Azure Databricks' and armRegionName eq 'eastus' and priceType eq 'Consumption'",
    'vm': "serviceName eq 'Virtual Machines' and armRegionName eq 'eastus' and armSkuName eq 'Standard_DS13_v2' and priceType eq 'Consumption'",
    'disks': "serviceName eq 'Storage' and armRegionName eq 'eastus' and productName eq 'Standard SSD Managed Disks' and priceType eq 'Consumption'",
    'blob': "serviceName eq 'Storage' and armRegionName eq 'eastus' and productName eq 'General Block Blob v2 Hierarchical Namespace' and priceType eq 'Consumption'",
    'synapse': "serviceName eq 'Azure Synapse Analytics' and armRegionName eq 'eastus' and priceType eq 'Consumption'",
    'bandwidth': "serviceName eq 'Bandwidth' and armRegionName eq 'eastus' and priceType eq 'Consumption'",
}

def fetch(pair):
    key, filt = pair
    initial = 'https://prices.azure.com/api/retail/prices?' + urllib.parse.urlencode({'api-version':'2023-01-01-preview','$filter':filt})
    url, items = initial, []
    while url:
        for attempt in range(5):
            try:
                with urllib.request.urlopen(url, timeout=60) as r:
                    data = json.load(r)
                break
            except Exception:
                if attempt == 4:
                    raise
                time.sleep(2 ** attempt)
        items.extend(data['Items'])
        url = data.get('NextPageLink')
    result = {'accessed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(), 'url':initial,'filter':filt,'Items':items}
    (ROOT/'evidencias').mkdir(exist_ok=True)
    (ROOT/'evidencias'/f'{key}.json').write_text(json.dumps(result, ensure_ascii=False, indent=2),encoding='utf-8')
    return key, len(items)

if __name__ == '__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        selected = {k:v for k,v in FILTERS.items() if not sys.argv[1:] or k in sys.argv[1:]}
        for result in pool.map(fetch, selected.items()):
            print(result, flush=True)
