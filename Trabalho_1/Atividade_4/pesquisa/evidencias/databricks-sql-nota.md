# Evidência de preço e dimensionamento do Databricks SQL

Fontes oficiais consultadas em 11/09/2026:

- Azure Retail Prices API, East US, USD, Consumption: produto `Azure Databricks
  Regional`, SKU `Premium Serverless SQL`, medidor `Premium Serverless SQL DBU`,
  tarifa de **US$ 0,70 por DBU-hora**. A resposta completa está em
  `databricks.json`.
- Microsoft Learn, *Serverless DBU consumption by SKU*: um SQL Warehouse
  serverless **Medium consome 24 DBU/hora**.
- Microsoft Learn, *SQL warehouse settings for BI workloads*: para DirectQuery,
  recomenda warehouse serverless, início em Medium e auto-stop agressivo.

Hipótese central do estudo: um warehouse Medium, 6 horas ativas por dia durante
30 dias. Custo mensal: `24 DBU/h × 6 h/dia × 30 × US$ 0,70 = US$ 3.024,00`.
Esse valor é envelope de capacidade-tempo, não benchmark nem preço por TB.

URLs:

- https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&%24filter=serviceName+eq+%27Azure+Databricks%27+and+armRegionName+eq+%27eastus%27+and+priceType+eq+%27Consumption%27
- https://learn.microsoft.com/en-us/azure/databricks/resources/pricing
- https://learn.microsoft.com/en-us/azure/databricks/compute/sql-warehouse/bi-workload-settings

