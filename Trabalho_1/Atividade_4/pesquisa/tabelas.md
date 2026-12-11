# Memória de cálculo vigente — 11/09/2026

Histórico em `historico/`. Tarifas: Azure Retail Prices API, East US, USD, Consumption. Snapshots completos, consultas e datas UTC em `evidencias/`. Quantidades e tempos: hipóteses do modelo `modelo_fluxo.py`, não medições.

Subtotais não incluem auxiliares desconhecidos (D_MDF e D_DB), rede privada, suporte, pessoal, BI, tributos e extração nas fontes. Provisão de discos Databricks é hipótese de orçamento, não inventário padrão.

## Tarifas

| Componente | Valor | Origem |
|---|---:|---|
| copy | 0,25 | Modelo + API oficial, 10/09/2026 |
| orchestration | 1,00 | Modelo + API oficial, 10/09/2026 |
| internal | 0,01 | Modelo + API oficial, 10/09/2026 |
| external | 0,00 | Modelo + API oficial, 10/09/2026 |
| monitor | 0,25 | Modelo + API oficial, 10/09/2026 |
| entities | 0,50 | Modelo + API oficial, 10/09/2026 |
| mdf | 0,27 | Modelo + API oficial, 10/09/2026 |
| dbu | 0,30 | Modelo + API oficial, 10/09/2026 |
| dbsql | 0,70 | Modelo + API oficial, 10/09/2026 |
| vm | 0,74 | Modelo + API oficial, 10/09/2026 |
| p10 | 19,71 | Modelo + API oficial, 10/09/2026 |
| p20 | 73,22 | Modelo + API oficial, 10/09/2026 |
| synapse_sql | 5,00 | Modelo + API oficial, 10/09/2026 |
| egress | 0,09 | Modelo + API oficial, 10/09/2026 |

## Armazenamento

| Componente | Valor | Origem |
|---|---:|---|
| Cool | 0,02 | Modelo + API oficial, 10/09/2026 |
| Cold | 0,00 | Modelo + API oficial, 10/09/2026 |
| Archive | 0,00 | Modelo + API oficial, 10/09/2026 |

## Unidades

| Componente | Valor | Origem |
|---|---:|---|
| base_gib | 3.259.629,01 | Modelo + API oficial, 10/09/2026 |
| ingestion_tb | 58,33 | Modelo + API oficial, 10/09/2026 |
| daily_tb | 1,94 | Modelo + API oficial, 10/09/2026 |
| raw_retained_gib | 25.352,67 | Modelo + API oficial, 10/09/2026 |
| intermediate_gib | 1.810,91 | Modelo + API oficial, 10/09/2026 |

## Serving principal — Databricks SQL

| Componente | Valor | Origem |
|---|---:|---|
| Databricks SQL serverless (Medium, 24 DBU/h) | 3.024,00 | Modelo + API oficial, 10/09/2026 |
| Saída de resultados | 426,30 | Modelo + API oficial, 10/09/2026 |

## Serving alternativo — Synapse

| Componente | Valor | Origem |
|---|---:|---|
| Synapse serverless (700 TB processados) | 3.500,00 | Modelo + API oficial, 10/09/2026 |
| Saída de resultados | 426,30 | Modelo + API oficial, 10/09/2026 |

## Sensibilidade da camada SQL

| Componente | Valor | Origem |
|---|---:|---|
| Databricks SQL — 3 h/dia | 1.938,30 | Modelo + API oficial, 10/09/2026 |
| Databricks SQL — 6 h/dia | 3.450,30 | Modelo + API oficial, 10/09/2026 |
| Databricks SQL — 12 h/dia | 6.474,30 | Modelo + API oficial, 10/09/2026 |
| Synapse serverless — 700 TB/mês | 3.926,30 | Modelo + API oficial, 10/09/2026 |

## A — tudo Hot

| Componente | Valor | Origem |
|---|---:|---|
| Acervo | 78.519,53 | Modelo + API oficial, 10/09/2026 |
| Operações | 156,14 | Modelo + API oficial, 10/09/2026 |
| Databricks SQL serverless (Medium, 24 DBU/h) | 3.024,00 | Modelo + API oficial, 10/09/2026 |
| Saída de resultados | 426,30 | Modelo + API oficial, 10/09/2026 |
| Subtotal | 82.125,97 | Modelo + API oficial, 10/09/2026 |

## B — ciclo de vida

| Componente | Valor | Origem |
|---|---:|---|
| Acervo | 19.921,90 | Modelo + API oficial, 10/09/2026 |
| Operações | 529,04 | Modelo + API oficial, 10/09/2026 |
| Recuperação Cold para cópia | 1.629,81 | Modelo + API oficial, 10/09/2026 |
| Execução da cópia entre contas | 240,00 | Modelo + API oficial, 10/09/2026 |
| Databricks SQL serverless (Medium, 24 DBU/h) | 3.024,00 | Modelo + API oficial, 10/09/2026 |
| Saída de resultados | 426,30 | Modelo + API oficial, 10/09/2026 |
| Subtotal | 25.771,05 | Modelo + API oficial, 10/09/2026 |

## C — Archive + cópia mensal

| Componente | Valor | Origem |
|---|---:|---|
| Acervo | 7.352,77 | Modelo + API oficial, 10/09/2026 |
| Operações | 568,59 | Modelo + API oficial, 10/09/2026 |
| Reidratação padrão | 3.683,38 | Modelo + API oficial, 10/09/2026 |
| Databricks SQL serverless (Medium, 24 DBU/h) | 3.024,00 | Modelo + API oficial, 10/09/2026 |
| Saída de resultados | 426,30 | Modelo + API oficial, 10/09/2026 |
| Subtotal | 15.055,04 | Modelo + API oficial, 10/09/2026 |

## Fluxo common

| Componente | Valor | Origem |
|---|---:|---|
| Cópia de ingestão (64 DIU) | 720,00 | Modelo + API oficial, 10/09/2026 |
| Orquestração (20 unidades/lote) | 0,60 | Modelo + API oficial, 10/09/2026 |
| Controle (10 atividades de 1 min) | 0,03 | Modelo + API oficial, 10/09/2026 |
| Monitoramento (3000 registros) | 0,01 | Modelo + API oficial, 10/09/2026 |
| Operações ADF (1000 entidades) | 0,01 | Modelo + API oficial, 10/09/2026 |
| Armazenamento bruto e intermediário | 679,09 | Modelo + API oficial, 10/09/2026 |
| Operações adicionais do lake | 371,05 | Modelo + API oficial, 10/09/2026 |

## Fluxo mdf

| Componente | Valor | Origem |
|---|---:|---|
| Mapping Data Flows (80 vCore) | 3.934,80 | Modelo + API oficial, 10/09/2026 |

## Fluxo db

| Componente | Valor | Origem |
|---|---:|---|
| VMs (9 DS13 v2) | 1.200,42 | Modelo + API oficial, 10/09/2026 |
| DBUs (2 por nó/h) | 972,00 | Modelo + API oficial, 10/09/2026 |
| Provisão discos (9 P10 + 8 P20) | 188,17 | Modelo + API oficial, 10/09/2026 |
| Atividade externa ADF | 0,04 | Modelo + API oficial, 10/09/2026 |

## Consolidado

| Componente | Valor | Origem |
|---|---:|---|
| subtotal_mdf | 31.952,64 | Modelo + API oficial, 10/09/2026 |
| subtotal_db | 29.902,48 | Modelo + API oficial, 10/09/2026 |
| raw_day_tb | 3,89 | Modelo + API oficial, 10/09/2026 |
| copy_MBps | 720,16 | Modelo + API oficial, 10/09/2026 |
| transform_MBps | 187,87 | Modelo + API oficial, 10/09/2026 |

## Carga inicial

| Componente | Valor | Origem |
|---|---:|---|
| Lotes equivalentes | 1.800,00 | Modelo + API oficial, 10/09/2026 |
| Horas de cópia | 2.700,00 | Modelo + API oficial, 10/09/2026 |
| Horas de transformação | 10.800,00 | Modelo + API oficial, 10/09/2026 |
| Volume bruto (PB) | 7,00 | Modelo + API oficial, 10/09/2026 |
| Cópia | 43.200,00 | Modelo + API oficial, 10/09/2026 |
| Operações lake | 29.128,04 | Modelo + API oficial, 10/09/2026 |
| Orquestração e controle | 37,50 | Modelo + API oficial, 10/09/2026 |
| Transformação MDF | 236.088,00 | Modelo + API oficial, 10/09/2026 |
| VMs e DBUs | 130.345,20 | Modelo + API oficial, 10/09/2026 |
| Provisão discos Databricks | 11.290,44 | Modelo + API oficial, 10/09/2026 |
| Atividade externa ADF | 2,70 | Modelo + API oficial, 10/09/2026 |
| Parcial inicial MDF | 308.453,54 | Modelo + API oficial, 10/09/2026 |
| Parcial inicial Databricks | 214.003,88 | Modelo + API oficial, 10/09/2026 |

## Hardware

| Componente | Valor | Origem |
|---|---:|---|
| nodes | 10,00 | Modelo + API oficial, 10/09/2026 |
| capex | 529.542,00 | Modelo + API oficial, 10/09/2026 |
| equivalence_months | 20,55 | Modelo + API oficial, 10/09/2026 |

## Central (6 h)

| Componente | Valor | Origem |
|---|---:|---|
| MDF | 31.952,64 | Modelo + API oficial, 10/09/2026 |
| Databricks | 29.902,48 | Modelo + API oficial, 10/09/2026 |

## Transformação em 3 h

| Componente | Valor | Origem |
|---|---:|---|
| MDF | 29.985,24 | Modelo + API oficial, 10/09/2026 |
| Databricks | 28.722,16 | Modelo + API oficial, 10/09/2026 |

## Transformação em 12 h (fora da janela)

| Componente | Valor | Origem |
|---|---:|---|
| MDF | 35.887,44 | Modelo + API oficial, 10/09/2026 |
| Databricks | 32.263,12 | Modelo + API oficial, 10/09/2026 |

## Pico 3x sustentado, tempo linear

| Componente | Valor | Origem |
|---|---:|---|
| MDF | 43.034,63 | Modelo + API oficial, 10/09/2026 |
| Databricks | 37.983,01 | Modelo + API oficial, 10/09/2026 |

## Bruto 1x, mesma vazão

| Componente | Valor | Origem |
|---|---:|---|
| MDF | 29.274,41 | Modelo + API oficial, 10/09/2026 |
| Databricks | 28.003,53 | Modelo + API oficial, 10/09/2026 |

## Bruto 3x, mesma vazão

| Componente | Valor | Origem |
|---|---:|---|
| MDF | 34.641,81 | Modelo + API oficial, 10/09/2026 |
| Databricks | 31.838,84 | Modelo + API oficial, 10/09/2026 |

## Retenção bruta 30 dias

| Componente | Valor | Origem |
|---|---:|---|
| MDF | 34.035,19 | Modelo + API oficial, 10/09/2026 |
| Databricks | 31.985,02 | Modelo + API oficial, 10/09/2026 |

## Um lote reexecutado

| Componente | Valor | Origem |
|---|---:|---|
| MDF | 32.120,19 | Modelo + API oficial, 10/09/2026 |
| Databricks | 30.017,56 | Modelo + API oficial, 10/09/2026 |

## Fórmulas

- GiB = bytes/2^30; entrada mensal = 3,5 PB/60; lote = entrada mensal/30.
- Cópia = DIU × horas/lote × lotes × tarifa. MDF = vCores × horas × lotes × tarifa + D_MDF.
- Databricks = nós × horas × lotes × (VM/h + DBU/nó-h × tarifa/DBU-h) + discos + atividade externa ADF + D_DB.
- Databricks SQL central = 24 DBU/h (Medium serverless) × 6 h/dia × 30 dias × tarifa/DBU-h. Synapse alternativo = 700 TB processados × tarifa/TB.
- Discos: provisão 9 P10 + 8 P20; tarifa mensal/730 × horas arredondadas para cima × lotes.
- Requisições: leitura em unidades de 4 MiB; escrita em 4 MiB + commit por arquivo médio de 256 MiB. O conector pode emitir mais requisições.
- D_MDF: discos e armazenamento interno do Data Flow. D_DB: diferença para provisão de discos + armazenamento interno. Valores não medidos; não são zero.
- Carga inicial: 1800 lotes equivalentes; adicionar integral do volume armazenado por tempo de migração, implantação e extração. Não é orçamento fechado nem prazo garantido.

## Rastreabilidade dos medidores

| Arquivo | Produto / SKU / medidor / faixa | Tarifa | Fonte e acesso |
|---|---|---:|---|
| evidencias/adf.json | Azure Data Factory v2 / Cloud / Cloud Data Movement / 0 | 0.25 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Data+Factory+v2%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.256613+00:00 |
| evidencias/adf.json | Azure Data Factory v2 / Cloud / Cloud Orchestration Activity Run / 0 | 1.0 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Data+Factory+v2%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.256613+00:00 |
| evidencias/adf.json | Azure Data Factory v2 / Cloud / Cloud Pipeline Activity / 0 | 0.005 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Data+Factory+v2%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.256613+00:00 |
| evidencias/adf.json | Azure Data Factory v2 / Cloud / Cloud External Pipeline Activity / 0 | 0.00025 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Data+Factory+v2%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.256613+00:00 |
| evidencias/adf.json | Azure Data Factory v2 / Cloud / Cloud Monitoring Operations / 0 | 0.25 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Data+Factory+v2%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.256613+00:00 |
| evidencias/adf.json | Azure Data Factory v2 / Cloud / Cloud Read Write Operations / 0 | 0.5 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Data+Factory+v2%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.256613+00:00 |
| evidencias/adf.json | Azure Data Factory v2 Data Flow - General Purpose / vCore / vCore / 0 | 0.27325 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Data+Factory+v2%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.256613+00:00 |
| evidencias/databricks.json | Azure Databricks / Premium Jobs Compute / Premium Jobs Compute DBU / 0 | 0.3 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Databricks%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.117080+00:00 |
| evidencias/databricks.json | Azure Databricks Regional / Premium Serverless SQL / Premium Serverless SQL DBU / 0 | 0.7 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Databricks%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.117080+00:00 |
| evidencias/vm.json | Virtual Machines DSv2 Series / DS13 v2 / DS13 v2 / 0 | 0.741 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Virtual+Machines%27+and+armRegionName+eq+%27eastus%27+and+armSkuName+eq+%27Standard_DS13_v2%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:15.429490+00:00 |
| evidencias/premium-disks.json | Premium SSD Managed Disks / P10 LRS / P10 LRS Disk / 0 | 19.71 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27Premium+SSD+Managed+Disks%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:08:46.002948+00:00 |
| evidencias/premium-disks.json | Premium SSD Managed Disks / P20 LRS / P20 LRS Disk / 0 | 73.22 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27Premium+SSD+Managed+Disks%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:08:46.002948+00:00 |
| evidencias/synapse.json | Azure Synapse Analytics Serverless SQL Pool / Standard / Standard Data Processed / 0 | 5.0 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Synapse+Analytics%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.278268+00:00 |
| evidencias/bandwidth.json | Rtn Preference: MGN / Standard / Standard Data Transfer Out / 100 | 0.087 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Bandwidth%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.394949+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Cool ZRS / Cool ZRS Data Stored / 0 | 0.019 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Cold ZRS / Cold ZRS Data Stored / 0 | 0.004 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Archive LRS / Archive LRS Data Stored / 0 | 0.00099 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Hot ZRS / Hot ZRS Read Operations / 0 | 0.005 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Cool ZRS / Cool ZRS Read Operations / 0 | 0.013 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Cold ZRS / Cold ZRS Read Operations / 0 | 0.13 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Archive LRS / Archive LRS Read Operations / 0 | 6.5 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Hot ZRS / Hot ZRS Write Operations / 0 | 0.081 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Cool ZRS / Cool ZRS Write Operations / 0 | 0.13 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Cold ZRS / Cold ZRS Write Operations / 0 | 0.26 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Archive LRS / Archive LRS Write Operations / 0 | 0.13 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Cold ZRS / Cold ZRS Data Retrieval / 0 | 0.03 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Archive LRS / Archive LRS Data Retrieval / 0 | 0.02 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Hot ZRS / Hot ZRS Data Stored / 0 | 0.026 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Hot ZRS / Hot ZRS Data Stored / 51200 | 0.025 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
| evidencias/blob.json | General Block Blob v2 Hierarchical Namespace / Hot ZRS / Hot ZRS Data Stored / 512000 | 0.0239 | [API oficial](https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Storage%27+and+armRegionName+eq+%27eastus%27+and+productName+eq+%27General+Block+Blob+v2+Hierarchical+Namespace%27+and+priceType+eq+%27Consumption%27) — 2026-09-10T22:06:16.105727+00:00 |
