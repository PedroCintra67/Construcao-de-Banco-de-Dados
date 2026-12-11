---
theme: academic
title: Engenharia de dados na Azure — estudo de 3,5 PB
info: |
  Construção de Bancos de Dados — UFRJ. Revisão de 11/09/2026.
mdc: true
layout: cover
coverDate: ''
fonts:
  sans: 'Lato'
  serif: 'EB Garamond'
  mono: 'Fira Code'
  weights: '300,400,700'
  provider: 'none'
---

<style>
.slidev-layout.cover h1 { font-size: 2.65rem; line-height: 1.12; }
.slidev-layout.cover h1 + p { margin-top: 0.5rem !important; }
</style>

# Computação e armazenamento em nuvem

Microsoft Azure: acervo de 3,5 PB e fluxo de engenharia de dados

<div class="pt-6 text-sm leading-snug">
Daniel Rebouças de Sousa Barros - DRE 123273542<br />
Hugo Leandro Antunes - DRE 123143543<br />
Jeson Wen Chen - DRE 123051893<br />
João Batista Brasil Junior - DRE 121091172<br />
Pedro Cintra Silveira - DRE 123419342
</div>

<div class="pt-3 text-xs opacity-60 leading-snug">
Universidade Federal do Rio de Janeiro - Construção de Bancos de Dados<br />
Prof. Milton Ramirez - Setembro de 2026
</div>

<!-- Estudo acadêmico hipotético. Não houve implantação ou benchmark de petabytes. -->

---
layout: default
class: presenter-clean volume-layout
---

# O volume é o ponto de partida

**Como armazenar, preparar e consultar o histórico de uma empresa?**

<div class="scale-pair scale-trio">
<div>
<b>3,5 PB</b>
<span>de acervo tratado</span>
</div>
<div>
<b>5 anos</b>
<span>de retenção do histórico</span>
</div>
<div>
<b>Entrada diária</b>
<span>novos dados passam por regras de qualidade</span>
</div>
</div>

<div class="dimensioning-row">
<div><b>Armazenamento</b><span>Capacidade, redundância e retenção</span></div>
<div><b>Processamento</b><span>Janela diária e recursos temporários</span></div>
<div><b>Consulta</b><span>Desempenho para análise do histórico</span></div>
</div>

<div class="takeaway">
Preços documentados + hipóteses de consumo = estimativa condicional.
</div>

<Footnotes separator>
<Footnote :number="1">Azure Retail Prices API, East US, USD, 10/09/2026. Consumos: hipóteses do relatório.</Footnote>
</Footnotes>

<!--
Apresentação principal: slides 1 a 22. Os seis seguintes são apoio. Estoque de dados e fluxo de processamento são grandezas diferentes.
-->

---
layout: default
class: presenter-clean cloud-table
---

# O que significa computação em nuvem?

Recursos computacionais acessíveis pela rede e provisionados sob demanda.

| Característica | Exemplo no estudo | Efeito prático |
|---|---|---|
| Autoatendimento | Iniciar recursos sem comprar servidores | Menor espera para provisionar |
| Elasticidade | Encerrar computação depois do lote | Capacidade acompanha a demanda |
| Serviço medido | Pagar horas, operações e capacidade consumidas | Custo varia conforme o uso |
| Recursos compartilhados e acesso pela rede | Infraestrutura gerenciada pelo provedor | Escala além do ambiente local |

<div class="takeaway small">A equipe continua responsável pelos dados e pelas regras de acesso.</div>

<Footnotes separator>
<Footnote :number="1">NIST SP 800-145; Microsoft, Shared responsibility in the cloud.</Footnote>
</Footnotes>

<!--
Serviço medido não obriga um único modelo de cobrança. Elasticidade não significa capacidade infinita ou instantânea.
-->

---
layout: default
class: presenter-clean services-table
---

# Modelos de serviço

| Modelo | O que se contrata | Exemplo | Fica com o cliente |
|---|---|---|---|
| IaaS | Infraestrutura virtual | Azure Virtual Machines | Sistema, banco e dados |
| PaaS | Plataforma gerenciada | Azure App Service | Aplicação e dados |
| SaaS | Aplicação pronta | Microsoft 365 | Configuração e acessos |
| DBaaS | Banco de dados gerenciado | Azure SQL Database | Modelo, consultas e acessos |
| DWaaS | Serviço analítico | Azure Synapse Analytics | Pipelines, modelo e acessos |

<div class="takeaway small">DBaaS e DWaaS são especializações usuais de PaaS. O cliente ainda governa modelos, dados e acessos.</div>

<Footnotes separator>
<Footnote :number="1">NIST SP 800-145; documentação dos serviços Azure.</Footnote>
</Footnotes>

<!--
O cliente mantém modelagem, usuários, acesso e políticas de dados. A fronteira de administração muda entre os modelos.
-->

---
layout: default
class: presenter-clean deployment-layout
---

# Pública, privada e híbrida

<div class="deployment-cols">
<div>
<b>Pública</b>
<span>Recursos oferecidos pelo provedor a vários clientes</span>
<small>Ênfase</small>
<strong>Escala sob demanda</strong>
<small>Exemplo no estudo</small>
<em>Regiões Azure</em>
</div>
<div>
<b>Privada</b>
<span>Uso exclusivo de uma organização</span>
<small>Ênfase</small>
<strong>Controle do ambiente exclusivo</strong>
<small>Exemplo no estudo</small>
<em>Ambiente privado gerenciado</em>
</div>
<div>
<b>Híbrida</b>
<span>Integra ambientes distintos</span>
<small>Ênfase</small>
<strong>Integração entre sistemas locais e nuvem</strong>
<small>Exemplo no estudo</small>
<em>Sistemas locais com análise na Azure</em>
</div>
</div>

<div class="takeaway small">Comprar servidores não cria, por si só, uma nuvem privada.</div>

<Footnotes separator>
<Footnote :number="1">NIST SP 800-145; Microsoft, Azure Local e Azure Arc.</Footnote>
</Footnotes>

<!--
A localização física não define sozinha o modelo. Infraestrutura privada pode ser operada por terceiros.
-->

---
layout: default
class: presenter-clean study-table storage-table
---

# Três formas de armazenar

| Forma | Unidade de acesso | Serviço Azure | Uso típico |
|---|---|---|---|
| Blocos | Blocos endereçáveis | Managed Disks | Volumes de VMs e SGBDs |
| Arquivos | Arquivos e pastas compartilhadas | Azure Files | Compartilhamento via SMB ou NFS |
| Objetos | Chave e metadados | Blob Storage / ADLS Gen2 | Data lakes e retenção histórica |

<div class="takeaway small"><b>Parquet</b> organiza colunas; <b>particionamento</b> ajuda a selecionar apenas os arquivos necessários.</div>

<Footnotes separator>
<Footnote :number="1">Microsoft, Blob Storage introduction; Managed Disks; Azure Files; Synapse serverless.</Footnote>
</Footnotes>

<!--
ADLS Gen2 utiliza Blob com namespace hierárquico. Leitura de objetos pode acessar intervalos: não implica ler sempre o arquivo inteiro.
-->

---
layout: default
class: presenter-clean study-table tier-table
---

# Hot, Cool, Cold e Archive

| Camada | Leitura | Uso típico | Mínimo faturável |
|---|---|---|---|
| Hot | Imediata | Consulta frequente | Nenhum |
| Cool | Imediata | Consulta menos frequente | 30 dias |
| Cold | Imediata | Consulta rara | 90 dias |
| Archive | Após reidratação | Retenção histórica | 180 dias |

<div class="takeaway small">Archive exige <b>reidratação</b> antes da leitura. Camadas mais frias cobram mais para recuperar.</div>

<Footnotes separator>
<Footnote :number="1">Microsoft, Access tiers for blob data; acesso em 10/09/2026.</Footnote>
</Footnotes>

<!--
Mínimo é regra de cobrança. Saltar camadas é permitido; mudar cedo pode gerar cobrança proporcional ao tempo restante.
-->

---
layout: default
class: presenter-clean study-table redundancy-table
---

# Redundância: LRS, ZRS, GRS e GZRS

| Sigla | Nome | Onde ficam as cópias? |
|---|---|---|
| LRS | Locally Redundant Storage | Em um datacenter |
| ZRS | Zone Redundant Storage | Em zonas distintas da mesma região |
| GRS | Geo Redundant Storage | Cópias locais e réplica em outra região |
| GZRS | Geo Zone Redundant Storage | Cópias zonais e réplica em outra região |

<div class="takeaway small"><b>Camada de acesso:</b> frequência de uso. <b>Redundância:</b> proteção contra falhas.<br />Archive não aceita ZRS: o cenário misto usa duas contas.</div>

<Footnotes separator>
<Footnote :number="1">Microsoft, Azure Storage redundancy; acesso em 10/09/2026.</Footnote>
</Footnotes>

<!--
Região é localização geográfica; zona é conjunto separado de datacenters dentro dela. Replicação não substitui backup.
-->

---
layout: default
class: presenter-clean study-table decision-table
---

# Características que afetam a decisão

| Conceito | Pergunta prática | Como verificar |
|---|---|---|
| Disponibilidade | O serviço está utilizável? | SLA e métricas de erro |
| Durabilidade | Os dados serão preservados? | Redundância, backup e restauração |
| Latência e vazão | Quanto demora e quanto se transfere? | Teste com a carga esperada |
| Segurança | Quem acessa, altera ou exclui? | Identidade, criptografia e logs |
| Escalabilidade | O que limita o próximo aumento? | Quotas, partições e concorrência |

<div class="takeaway small">SLA mede condições do serviço. RPO e RTO definem a perda e o tempo de recuperação aceitáveis.</div>

<Footnotes separator>
<Footnote :number="1">Microsoft, Storage redundancy, Availability zones e Shared responsibility.</Footnote>
</Footnotes>

<!--
SLA define critérios e créditos; não garante ausência de falhas. RPO e RTO descrevem perda e tempo de recuperação admissíveis. Acesso remoto exige identidade, conectividade e governança.
-->

---
layout: default
class: presenter-clean study-table database-table
---

# Serviços de banco de dados na Azure

| Serviço | Papel | Uso mais aderente |
|---|---|---|
| SQL Database | Banco relacional gerenciado | Aplicações transacionais em SQL Server |
| PostgreSQL e MySQL Flexible Server | Bancos relacionais gerenciados | Compatibilidade com esses ecossistemas |
| Cosmos DB | Banco distribuído para aplicações | Baixa latência e distribuição global |
| Synapse Analytics | Consulta analítica por TB processado | SQL analítico sobre arquivos no lake |
| Databricks SQL | Serving SQL sobre tabelas Delta | Camada Gold e consumo por BI |

<div class="takeaway small">A recomendação serve a camada Gold pelo <b>Databricks SQL</b>; Synapse permanece alternativa.</div>

<Footnotes separator>
<Footnote :number="1">Documentação Microsoft dos serviços; Synapse serverless SQL pool.</Footnote>
</Footnotes>

<!--
O roteiro exige mencionar esses serviços, não contratar todos. Máquinas virtuais são alternativa para quem administra seu próprio SGBD.
-->

---
layout: default
---

# O caso de comércio eletrônico

| Grandeza | Hipótese |
|---|---|
| Fontes | Pedidos, clientes, produtos, eventos |
| Acervo tratado | 3,5 PB; retenção de 60 meses |
| Entrada tratada | 58,33 TB/mês ≈ 1,944 TB/dia |
| Entrada bruta | 2× a tratada ≈ 3,889 TB/dia |
| Extras | Bruto por 7 dias; intermediário por 1 dia |
| Janela | Lote diário completo em até 8 h |

<Footnotes separator>
<Footnote :number="1">Hipóteses do estudo aprovadas na revisão; memória de cálculo no relatório.</Footnote>
</Footnotes>

<!--
Pedidos, pagamentos, clientes, produtos e eventos. A fonte disponibiliza exportações; custos de extração fora da Azure não estão incluídos. Bruto 2× não é compressão medida.
-->

---
layout: default
---

# Arquitetura e serviços utilizados

<style scoped>
.flow { display: grid; grid-template-columns: repeat(6, 1fr auto) 1fr; align-items: stretch; margin: 1.3rem 0 0.6rem; }
.st { border-top: 4px solid var(--k); background: #f6f9fc; border-radius: 3px; padding: 0.6rem 0.28rem 0.55rem; display: flex; flex-direction: column; text-align: center; }
.st b { font-size: 0.88rem; color: var(--c-navy); line-height: 1.15; }
.st span { font-size: 0.72rem; color: #5b6b7d; line-height: 1.3; margin-top: 0.3rem; flex: 1; }
.st em { font-size: 0.62rem; font-style: normal; font-weight: 700; color: var(--k); margin-top: 0.45rem; text-transform: uppercase; letter-spacing: 0.03em; }
.ar { display: flex; align-items: center; color: #8aa0b6; font-size: 0.9rem; padding: 0 0.1rem; }
</style>

<div class="flow">
<div class="st" style="--k:#94a3b8"><b>Origem</b><span>sistemas da empresa</span><em>fora da conta</em></div>
<div class="ar">→</div>
<div class="st" style="--k:#286fb4"><b>Ingestão</b><span>Data Factory copia o lote diário</span><em>Preparo</em></div>
<div class="ar">→</div>
<div class="st" style="--k:#286fb4"><b>Bruto</b><span>ADLS Gen2, 7 dias de retenção</span><em>Preparo</em></div>
<div class="ar">→</div>
<div class="st" style="--k:#286fb4"><b>Transformação</b><span>Lakeflow Jobs: Bronze → Silver → Gold</span><em>Preparo</em></div>
<div class="ar">→</div>
<div class="st" style="--k:#142a4a"><b>Tratado</b><span>Delta + Unity Catalog, 3,5 PB</span><em>Acervo</em></div>
<div class="ar">→</div>
<div class="st" style="--k:#2c9fb3"><b>Consulta</b><span>Databricks SQL lê a camada Gold</span><em>Consulta</em></div>
<div class="ar">→</div>
<div class="st" style="--k:#d97a24"><b>Entrega</b><span>Power BI e resultados exportados</span><em>Saída</em></div>
</div>

<div class="takeaway small"><b>ADF coordena o lote externo; Lakeflow Jobs governa as tarefas internas</b> Bronze–Silver–Gold. Só a camada tratada vira acervo de 3,5 PB — o bruto vive sete dias.</div>

<Footnotes separator>
<Footnote :number="1">Arquitetura proposta; Microsoft, Azure Databricks modern analytics architecture.</Footnote>
</Footnotes>

<!--
Camadas de qualidade: bruto, validado, analítico. Bronze/Silver/Gold não são Hot/Cool/Archive. Não há três cópias integrais obrigatórias de 3,5 PB.
-->

---
layout: default
---

# Duas camadas de orquestração

| Data Factory — externa | Lakeflow Jobs — interna |
|---|---|
| Agenda, copia e mantém o watermark | Coordena tarefas Bronze–Silver–Gold |
| Resolve dependências entre serviços | Limpa, deduplica, relaciona e transforma |
| Dispara um Job e observa seu resultado | Retenta tarefas internas e publica Delta |
| Retenta o lote completo quando necessário | Retorna status, contagens e manifesto |

<div class="takeaway small"><b>ADF fora; Lakeflow Jobs dentro.</b> Um único agendamento evita controle duplicado.</div>

<Footnotes separator>
<Footnote :number="1">Microsoft, Transform data with Databricks Notebook e Azure Databricks Jobs.</Footnote>
</Footnotes>

<!--
Para Jobs clássico, o estudo usa atividade Notebook com nova computação de job e ponto de entrada versionado. Parâmetros: lote, intervalo, fonte, caminhos e versão de código. A atividade Job nativa tem orientação serverless e não fundamenta a conta clássica.
-->

---
layout: default
---

# Como evitar resultados incorretos

- Avançar o marcador de progresso somente após sucesso.
- Reexecutar um lote sem duplicar registros: **idempotência**.
- Capturar alterações, exclusões e dados atrasados.
- Validar esquema, chaves, rejeições e contagens.
- Publicar apenas resultados completos; retomar a etapa que falhou.
- Usar identidades de serviço, código versionado e alertas.

<div class="takeaway small">A janela de recuperação deve ser compatível com a retenção do bruto.</div>

<Footnotes separator>
<Footnote :number="1">Microsoft, Databricks developer best practices; desenho operacional proposto.</Footnote>
</Footnotes>

<!--
A retenção de sete dias depende da capacidade de reextração. A publicação Parquet exige controle de versões por manifesto; não é uma transação automática de banco.
-->

---
layout: default
---

# Acervo: o padrão de acesso define o preço

Nesta empresa, as consultas varrem **350 TB por mês**, quase só nos **três meses mais recentes**. Os outros 57 ficam por retenção.

<style scoped>
.ruler { display: flex; height: 3.6rem; margin: 1rem 0 1rem; border-radius: 3px; overflow: hidden; }
.ruler div { display: flex; flex-direction: column; align-items: center; justify-content: center; color: white; line-height: 1.15; }
.ruler b { font-size: 0.78rem; }
.ruler span { font-size: 0.68rem; opacity: 0.88; }
.ruler div:first-child b { font-size: 0.6rem; }
.ruler div:first-child span { font-size: 0.55rem; }
table { font-size: 16px; }
th, td { padding-top: 5px !important; padding-bottom: 5px !important; }
</style>

<div class="ruler">
<div style="width:5%;background:#d97a24"><b>Hot</b><span>3 m</span></div>
<div style="width:15%;background:#4a90c8"><b>Cool</b><span>9 m</span></div>
<div style="width:40%;background:#286fb4"><b>Cold</b><span>24 m</span></div>
<div style="width:40%;background:#142a4a"><b>Archive</b><span>24 m</span></div>
</div>

| Camada | Meses | Acervo | US$/GiB-mês | US$/mês |
|---|---|---:|---:|---:|
| Hot ZRS | 1 a 3 | 5% | por faixas | 4.126 |
| Cool ZRS | 4 a 12 | 15% | 0,019 | 9.290 |
| Cold ZRS | 13 a 36 | 40% | 0,004 | 5.215 |
| Archive LRS | 37 a 60 | 40% | 0,00099 | 1.291 |
| **Capacidade** | **60** | **100%** | | **19.922** |

<Footnotes separator>
<Footnote :number="1">Azure Retail Prices API, East US, 10/09/2026. A régua de camadas é hipótese do estudo.</Footnote>
</Footnotes>

---
layout: default
---

# Acervo: tudo em Hot custaria três vezes mais

<style scoped>
table { font-size: 16px; }
th, td { padding-top: 8px !important; padding-bottom: 8px !important; }
</style>

| Política de armazenamento | Acervo | Leituras e escritas | Mover e recuperar | SQL + saída | Total |
|---|---:|---:|---:|---:|---:|
| A — tudo em Hot | 78.520 | 156 | — | 3.450 | **82.126** |
| B — ciclo de vida | 19.922 | 529 | 1.870 | 3.450 | **25.771** |
| C — tudo em Archive | 7.353 | 569 | 3.683 | 3.450 | **15.055** |

Os **US$ 1.870** de *Mover e recuperar*: descer até Cold é só trocar a etiqueta do arquivo; entrar no Archive é uma **cópia de verdade**. Todo mês, 1/60 do acervo — 54.327 GiB — é lido por US$ 1.630 e regravado por US$ 240 de Data Factory.

<div class="takeaway small">C é o mais barato e <b>não é equivalente</b>: custa US$ 3.683 de reidratação e não oferece leitura SQL imediata. O estudo adota <b>B</b>.</div>

<Footnotes separator>
<Footnote :number="1">Azure Retail Prices API, East US, USD, 10/09/2026. Consumos: hipóteses do relatório.</Footnote>
</Footnotes>

---
layout: default
---

# Custos, divididos em 4 partes

<div class="text-sm opacity-70 -mt-1 mb-1">Caminho recomendado: ciclo de vida no armazenamento, ADF com Databricks no preparo, Databricks SQL na consulta.</div>

<style scoped>
.anat { display: grid; grid-template-columns: 10rem 1fr 5.5rem 3rem; row-gap: 0.5rem; column-gap: 0.8rem; align-items: center; font-size: 0.95rem; margin-top: 1rem; }
.anat .track { background: var(--c-soft); height: 1.1rem; border-radius: 2px; }
.anat .track i { display: block; height: 100%; border-radius: 2px; }
.anat .val { text-align: right; font-weight: 700; color: var(--c-navy); }
.anat .pct { text-align: right; color: #64748b; }
</style>

<div class="anat">
<span>Acervo parado</span><span class="track"><i style="width:74.6%;background:#142a4a"></i></span><span class="val">22.321</span><span class="pct">75%</span>
<span>Preparo diário</span><span class="track"><i style="width:13.8%;background:#286fb4"></i></span><span class="val">4.131</span><span class="pct">14%</span>
<span>Consulta SQL</span><span class="track"><i style="width:10.1%;background:#2c9fb3"></i></span><span class="val">3.024</span><span class="pct">10%</span>
<span>Saída para a internet</span><span class="track"><i style="width:1.4%;background:#d97a24"></i></span><span class="val">426</span><span class="pct">1%</span>
<span class="font-bold">Total por mês</span><span></span><span class="val">29.902</span><span class="pct">100%</span>
</div>

<div class="takeaway"><b>US$ 29,9 mil por mês.</b> O acervo, sozinho, é 3/4 disso; o restante é o que se gasta para utilizá-lo.</div>

<Footnotes separator>
<Footnote :number="1">Azure Retail Prices API, East US, USD, 10/09/2026. Consumos: hipóteses do relatório.</Footnote>
</Footnotes>

---
layout: default
---

# Preparo: a janela de oito horas dita a máquina

O lote é diário e precisa fechar antes do próximo, com o Gold pronto para o dia de trabalho. O estudo reserva **oito horas** (hipótese).

<style scoped>
table { font-size: 16px; }
th, td { padding-top: 7px !important; padding-bottom: 7px !important; }
</style>

| Etapa da janela diária | Configuração | US$/mês |
|---|---|---:|
| Ingestão — 1,5 h | 4 fontes × 16 DIU | 720 |
| Transformação — 6 h | 8 workers + 1 driver DS13 v2 | 2.172 |
| Validação e margem — 0,5 h | publicação somente após sucesso | — |
| Bruto e intermediário em Hot, discos e operações do lake | medidores auxiliares | 1.239 |
| **Preparo diário** | | **4.131** |

<div class="takeaway small">3,889 TB em 1,5 h pedem <b>720 MB/s</b>. As 64 DIU compram capacidade do lado da Azure; a vazão real depende também da origem e da conexão até ela.</div>

<Footnotes separator>
<Footnote :number="1">Microsoft, Integration Runtime performance e Databricks pricing; durações são hipóteses.</Footnote>
<Footnote>DIU (Data Integration Unit): unidade de capacidade do runtime de cópia do Data Factory — não equivale a GiB nem a núcleo de CPU. DS13 v2: tamanho de máquina virtual da Azure com 8 vCPUs e 56 GiB.</Footnote>
</Footnotes>

---
layout: default
---

# Serving SQL para o Power BI

| Alternativa | Hipótese central | USD/mês |
|---|---|---:|
| Synapse serverless | 700 TB × US$ 5/TB | 3.500,00 |
| Databricks SQL Medium | 24 DBU/h × 6 h/dia × 30 × US$ 0,70 | 3.024,00 |
| Saída para internet | (5.000 − 100) GB × US$ 0,087/GB | 426,30 |

<div class="takeaway small">Ponto de equilíbrio: <b>6,94 h ativas/dia</b>. Import, DirectQuery, concorrência e auto-stop mudam a conta.</div>

<Footnotes separator>
<Footnote :number="1">Microsoft Learn, SQL warehouse sizing e BI workload settings; Azure Retail Prices API.</Footnote>
</Footnotes>

<!--
Databricks SQL é a recomendação central porque mantém Gold, governança e serving no lakehouse. Não é universalmente mais barato: Medium a 3 h/dia custa US$ 1.512; a 12 h/dia, US$ 6.048. Licenças do Power BI não estão incluídas.
-->

---
layout: default
---

# A carga inicial é outro projeto

<style scoped>
table { font-size: 15px; }
th, td { padding-top: 5px !important; padding-bottom: 5px !important; }
</style>

| Conta | Resultado |
|---|---:|
| Lotes: 7.000 TB brutos ÷ 3,889 TB por lote | 1.800 |
| Cópia: 64 DIU × 1,5 h × 1.800 × US$ 0,25 | 43.200,00 |
| Operações: E(7 PB) + 2E(3,5 PB) + L(14 PB) | 29.128,04 |
| DB: 9 nós × 6 h × 1.800 × (0,741 + 2×0,30) | 130.345,20 |
| Discos DB: (9×19,71 + 8×73,22) × 10.800 h ÷ 730 | 11.290,44 |
| Total: 43.200 + 29.128,04 + 37,50 + 130.345,20 + 11.290,44 + 2,70 | **214.003,88** |

<div class="takeaway small">Adicionar armazenamento durante a migração, implantação e auxiliares.</div>

<Footnotes separator>
<Footnote :number="1">Azure Retail Prices API, East US, USD, 10/09/2026. Consumos: hipóteses do relatório.</Footnote>
</Footnotes>

<!--
Extrapolação da mesma configuração. Horas acumuladas não são prazo de migração paralela. Não inclui custo de extrair nas fontes. A carga inicial não é somada integralmente à mensalidade recorrente.
-->

---
layout: default
---

# O que pode mudar a conta?

- Tempo real de transformação e recursos auxiliares.
- Pico de 3×: a hipótese linear ultrapassa a janela diária.
- Mais dias de bruto retido: mais capacidade Hot.
- Dados atrasados e reprocessamento: mais leituras e trabalho.
- Complexidade das regras e experiência da equipe.

<div class="takeaway small"><b>Antes de contratar, um teste com dados reais:</b> qualidade, prazo e custo observado.</div>

<Footnotes separator>
<Footnote :number="1">Sensibilidade calculada no relatório; Microsoft, ADF performance e Databricks best practices.</Footnote>
</Footnotes>

<!--
MDF oferece desenho visual; Databricks favorece organização em código. A diferença numérica central é condicional. On-premises: dez nós 8+2 custam US$ 529.542, mas não equivalem a ZRS nem a um TCO completo.
-->

---
layout: default
---

# Alternativas: o mesmo trabalho por outro caminho

Na nuvem, serviços diferentes costumam chegar a resultados parecidos. O estudo escolheu um conjunto e o precificou de ponta a ponta; havia outro caminho igualmente capaz. A ingestão é Data Factory nos dois.

<style scoped>
table { font-size: 16px; }
th, td { padding-top: 8px !important; padding-bottom: 8px !important; }
</style>

| Etapa | O estudo usou | Caminho alternativo |
|---|---|---|
| Orquestração | ADF externo + Lakeflow Jobs interno | Data Factory sozinho |
| Transformação | Databricks Jobs | Mapping Data Flows |
| Saída | Delta + Unity Catalog | Parquet no ADLS |
| Consulta | Databricks SQL | Synapse serverless |
| **Custo mensal** | **US$ 29.902** | **US$ 31.953** |

<div class="takeaway small">Escolhemos um caminho e o precificamos. O outro entregaria o mesmo resultado, com <b>6,9%</b> de diferença na conta.</div>

<Footnotes separator>
<Footnote :number="1">Azure Retail Prices API, East US, USD, 10/09/2026. Subtotais do relatório, antes dos ajustes auxiliares.</Footnote>
</Footnotes>

---
layout: end
---

# Conclusão e uso crítico da IA

## O custo depende do acervo e do fluxo que o mantém útil

- Data Factory orquestra externamente; Lakeflow Jobs coordena as tarefas internas.
- Databricks SQL serve Gold ao Power BI; Synapse é a alternativa por TB.
- Armazenamento, preparo e consulta precisam aparecer separados na fatura.
- Os subtotais orientam um teste; não comprovam desempenho.
- Corrigimos cópia entre contas, dimensionamento 8+2 e extrapolações.

<div class="debate mt-6">Prompts, decisões e execução pela IA estão no Post-Mortem.</div>

<div class="pt-4 text-xs opacity-60">Contribuições individuais ausentes e validação humana final permanecem explícitas.</div>

<Footnotes separator>
<Footnote :number="1">Relatório, Post-Mortem e registros da revisão de 11/09/2026.</Footnote>
</Footnotes>

<!--
Fim da apresentação principal: 23 slides incluindo capa. Abrir para perguntas. Os seis slides seguintes são memória de cálculo e fontes, para apoio às perguntas.
-->

---
layout: default
---

# Apoio — volume e capacidade

<style scoped>
table { font-size: 17px; }
th, td { padding-top: 5px !important; padding-bottom: 5px !important; }
</style>

| Conta | USD/mês |
|---|---:|
| Volume: 3,5 × 10¹⁵ bytes ÷ 2³⁰ | 3.259.629,01 GiB |
| A Hot: 51.200×0,026 + 460.800×0,025 + 2.747.629,01×0,0239 | **78.519,53** |
| B Hot 5% + Cool 15% + Cold 40% + Archive 40% | 4.125,74 + 9.289,94 + 5.215,41 + 1.290,81 |
| B capacidade | **19.921,90** |
| C: Archive integral + cópia Hot de 5% | 3.227,03 + 4.125,74 = **7.352,77** |

<div class="takeaway small">As tarifas são por GiB-mês. Hot usa faixas graduadas; Cool, Cold e Archive usam tarifa única.</div>

<Footnotes separator>
<Footnote :number="1">Azure Retail Prices API, East US, 10/09/2026.</Footnote>
</Footnotes>

---
layout: default
---

# Apoio — operações e recuperação

<style scoped>
table { font-size: 17px; }
th, td { padding-top: 6px !important; padding-bottom: 6px !important; }
</style>

| Conta | USD/mês |
|---|---:|
| Leitura: volume GiB ÷ 0,00390625 GiB × tarifa ÷ 10.000 | conforme camada |
| Escrita: (volume ÷ 0,00390625 + volume ÷ 0,25) × tarifa ÷ 10.000 | conforme camada |
| B operações: ingestão 114,41 + consulta 41,72 + transições 8,48 + Cold 180,80 + Archive 183,63 | **529,04** |
| B recuperação Cold: 54.327,15 GiB × US$ 0,03/GiB | **1.629,81** |
| B cópia ADF: 32 DIU × 1 h × 30 × US$ 0,25 | **240,00** |
| C reidratação: 162.981,45×0,02 + (162.981,45÷0,25)×6,50÷10.000 | **3.683,38** |

<Footnotes separator>
<Footnote :number="1">Leitura em blocos de 4 MiB; escrita acrescenta um commit por arquivo médio de 256 MiB.</Footnote>
</Footnotes>

---
layout: default
---

# Apoio — despesas comuns do fluxo

<style scoped>
table { font-size: 16px; }
th, td { padding-top: 5px !important; padding-bottom: 5px !important; }
</style>

| Conta | USD/mês |
|---|---:|
| Ingestão: 64 DIU × 1,5 h × 30 × US$ 0,25 | 720,00 |
| Orquestração: 20 × 30 ÷ 1.000 × US$ 1,00 | 0,60 |
| Controle: 10 × 1 min × 30 ÷ 60 × US$ 0,005 | 0,025 |
| Monitoramento: 3.000 ÷ 50.000 × US$ 0,25 | 0,015 |
| Operações ADF: 1.000 ÷ 50.000 × US$ 0,50 | 0,010 |
| Hot extra: C_H(190.145,03 GiB) − C_H(162.981,45 GiB) | 679,09 |
| Lake: 30 × [E(3.621,81) + E(1.810,91) + L(7.243,62)] | 371,05 |
| **Subtotal comum** | **1.770,79** |

<Footnotes separator>
<Footnote :number="1">Azure Retail Prices API, East US, USD, 10/09/2026. Consumos: hipóteses do relatório.</Footnote>
</Footnotes>

<!--
E e L são as fórmulas de escrita e leitura definidas no slide anterior. Extras Hot agregam faixas na conta existente. Escrita final e arquivamento já estão no cenário B. Quantidade de atividades é hipótese.
-->

---
layout: default
---

# Apoio — complementos do Databricks

<style scoped>
table { font-size: 17px; }
th, td { padding-top: 7px !important; padding-bottom: 7px !important; }
</style>

| Conta | USD/mês |
|---|---:|
| Jobs: 1.200,42 em VMs + 972,00 em DBUs | **2.172,42** |
| Discos: (9×19,71 + 8×73,22) × 6 h × 30 ÷ 730 | **188,17** |
| Atividade ADF externa: 6 h × 30 × US$ 0,00025 | **0,045** |
| SQL Medium: 24 DBU/h × 6 h × 30 × US$ 0,70 | **3.024,00** |
| Equilíbrio: 3.500 ÷ (24×0,70) ÷ 30 | **6,94 h/dia** |

<div class="takeaway small">D_DB cobre a diferença entre a provisão e os auxiliares observados. O subtotal não considera D_DB igual a zero.</div>

<Footnotes separator>
<Footnote :number="1">Tarifas oficiais; horas e quantidade de discos são hipóteses do estudo.</Footnote>
</Footnotes>

---
layout: default
---

# Apoio — sensibilidade dos dois caminhos

<style scoped>
table { font-size: 15px; }
th, td { padding-top: 4px !important; padding-bottom: 4px !important; }
.takeaway { font-size: 14px; line-height: 1.25; }
</style>

Abertura dos dois caminhos do slide 22, hipótese a hipótese. MDF é o caminho alternativo: Data Factory orquestra e transforma, Synapse consulta. Nenhuma coluna inclui os auxiliares de disco e armazenamento interno, que não foram medidos e podem consumir a diferença de 6,9%.

| Hipótese | MDF | Databricks |
|---|---|---|
| Central (6 h) | 31.952,64 | 29.902,48 |
| Transformação em 3 h | 29.985,24 | 28.722,16 |
| Transformação em 12 h (fora da janela) | 35.887,44 | 32.263,12 |
| Pico 3x sustentado, tempo linear | 43.034,63 | 37.983,01 |
| Bruto 1x, mesma vazão | 29.274,41 | 28.003,53 |
| Bruto 3x, mesma vazão | 34.641,81 | 31.838,84 |
| Retenção bruta 30 dias | 34.035,19 | 31.985,02 |
| Um lote reexecutado | 32.120,19 | 30.017,56 |

<div class="takeaway small">Exemplo 3 h: MDF = 26.247,05 + 1.770,79 + 1.967,40 = 29.985,24. DB = 25.771,05 + 1.770,79 + 1.086,21 + 94,08 + 0,02 = 28.722,16.</div>

<Footnotes separator>
<Footnote :number="1">Azure Retail Prices API, East US, USD, 10/09/2026. Consumos: hipóteses do relatório.</Footnote>
</Footnotes>

<!--
Os valores são USD/mês e ainda recebem ajustes auxiliares. Pico 3× é sustentado no mês, isolando acervo constante. Duração linear é hipótese, não benchmark.
-->

---
layout: default
---

# Apoio — fontes para conferir o estudo

<div class="text-base leading-relaxed">

- NIST. *The NIST Definition of Cloud Computing*, SP 800-145.
- Microsoft Learn. *Access tiers for blob data* e *Azure Storage redundancy*.
- Microsoft Learn. *Transform data with Databricks Notebook*.
- Microsoft Learn. *Integration Runtime performance* e *Mapping data flows performance*.
- Microsoft Learn. *Databricks compute configuration* e *Developer best practices*.
- Microsoft Learn. *Azure Databricks modern analytics architecture*, *SQL warehouse sizing* e *BI workload settings*.
- Microsoft Azure. *Data Factory pricing*, *Databricks pricing* e *Retail Prices API*.

URLs completas, cotações, medidores e datas de acesso estão no relatório, junto da memória de cálculo reproduzível.

</div>

<Footnotes separator>
<Footnote :number="1">Documentação oficial Microsoft e NIST; consulta complementar em 10/09/2026.</Footnote>
</Footnotes>

<!--
O modelo pode ser reexecutado com python pesquisa/cenario.py. Não usar esta estimativa como proposta comercial sem medir durações e auxiliares.
-->
