> Revisão de 10/09/2026: o modelo vigente é `modelo_fluxo.py`, reproduzido por `cenario.py`. Consulte `tabelas.md`, `resultados.json` e `evidencias/`. O guia abaixo preserva o contexto da pesquisa anterior.

# Guia de coleta

## Regra

Nenhum número entra numa tabela sem a fonte e a data ao lado.

Preço vem da **página de preços oficial da Azure** ou da **calculadora**;
especificação, limite e SLA vêm da **documentação da Microsoft**. Blog, notícia
e resposta de assistente de IA sem link não são fonte — no máximo, pista para
achar a fonte.

Não achou? Escreve "não encontrado". Célula vazia é revisada; célula preenchida
por plausibilidade passa despercebida e explode no debate.

## Todo preço precisa de três qualificadores

Um preço de nuvem sem **região**, **camada/SKU** e **redundância** está errado
por construção — não é um número, é um número de marketing. Anote os três junto
com o valor, sempre.

## Decidir antes de coletar

Região · moeda e data de corte · preço de tabela ou reservado · GB ou GiB ·
**qual é a carga de trabalho dos 3,5 PB** · redundância · camadas · serviço de
processamento · o que fica fora da conta.

Estão em [../DECISOES.md](../DECISOES.md), **fechadas em 06/09/2026**. Os três
qualificadores desta coleta: região **East US**, redundância **ZRS** (**LRS** na
camada Archive, que não aceita ZRS), preço **pay-as-you-go** em **USD**.

## Onde estão as fontes

| O que | Onde |
|---|---|
| Preço de qualquer serviço | Página *Pricing* do serviço, em `azure.microsoft.com/pricing` |
| Cenário composto, com total | Azure Pricing Calculator |
| Comparação com on-premises | Azure TCO Calculator (usar com desconfiança: as premissas dela são do fornecedor) |
| SLA por serviço | **Não é mais página web.** É um `.docx` consolidado, mensal, com todos os serviços online: `microsoft.com/licensing/docs/view/Service-Level-Agreements-SLA-for-Online-Services`. A URL antiga por produto responde 301. Os limiares de crédito e o *Maximum Processing Time* **só existem lá** |
| Limites e quotas | *Azure subscription and service limits, quotas, and constraints*, na documentação |
| Redundância e durabilidade | Documentação do Azure Storage, seção de redundância |
| Camadas do Blob e ciclo de vida | Documentação do Blob Storage, *access tiers* |
| Regiões e regiões emparelhadas | Documentação de *regions and availability zones* |
| Conceitos, para citar em texto | Erl/Puttini/Mahmood; Huawei (2023); NIST SP 800-145 |
| Ancoragem na disciplina | Silberschatz §1.9, §12.2, §20.7; Elmasri §25.6.2–3; Özsu & Valduriez §1.6.5 |

Preço de nuvem muda sem aviso e sem histórico público. Por isso a **data de
acesso é obrigatória** e vale a pena guardar uma captura de tela ou o PDF de
exportação da calculadora — é o que sustenta o número se alguém contestar meses
depois.

## Armadilhas de unidade e de nome

- **GB (10⁹) × GiB (2³⁰)** — em escala de petabyte, mais de 12% de diferença.
- **MB/s × Mb/s** — fator 8, aparece em número de rede e de largura de banda.
- **Preço por GB-mês × preço por GB** — a cobrança é proporcional ao tempo.
- **Custo de transação × custo de armazenamento** — em carga com muitas
  operações pequenas, a transação pode dominar o total.
- **Egress** — cobrado por GB que sai da Azure; entrada costuma ser gratuita.
  Um cenário que ignora egress subestima o custo de sair da nuvem, que é
  justamente o argumento de *lock-in*.
- **Retenção mínima e *rehydrate*** — apagar um blob em Cool ou Archive antes do
  prazo mínimo cobra o restante do período; ler de Archive cobra e demora.
- **Camada × redundância** — são dois eixos independentes de preço, fáceis de
  colapsar num número só por engano.
- **Nome do serviço** — SQL Data Warehouse virou Synapse; Data Lake Storage Gen1
  virou Gen2; parte do Synapse migra para o Microsoft Fabric. Conferir na
  documentação atual, não na memória (nem na da IA).
- **Serviço ou provedor errado** — número de um provedor atribuído a outro. Em
  durabilidade, citar sempre a redundância junto: a Azure anuncia ≥ 11 noves
  (LRS), ≥ 12 (ZRS), ≥ 16 (GRS).

## Registro de fontes

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 1 | Etapa 1 — catálogo de serviços | as 12 URLs estão nas listas **Fontes** das Tabelas 1, 2 e 4 de [tabelas.md](tabelas.md) | 06/09/2026 | Daniel | sim |
| 2 | Etapa 2a — preço do Blob na página oficial | https://azure.microsoft.com/en-us/pricing/details/storage/blobs/ | 07/09/2026 | Daniel | **parcial** — toda célula de preço volta como `$-`: o HTML estático traz só o esqueleto da tabela, os valores são montados por JavaScript. Serviu para os **rótulos das faixas** de volume e para a declaração de unidade GiB |
| 3 | Etapa 2a — JSON que alimenta a página de preços | `azure.microsoft.com/api/v{2,3,4}/pricing/storage-blobs/calculator/` | 07/09/2026 | Daniel | **não** — 301 e depois 404 em todas as variações. O endpoint não existe mais e não aparece no HTML da página. Não repetir |
| 4 | Etapa 2a — preço do Blob com número de verdade | **Azure Retail Prices REST API** — https://prices.azure.com/api/retail/prices (doc: https://learn.microsoft.com/en-us/rest/api/cost-management/retail-prices/azure-retail-prices) | 07/09/2026 | Daniel | **sim** — é o caminho que funciona. Oficial, documentada, sem autenticação, e traz a faixa de volume em `tierMinimumUnits`. **Usar esta para todo preço das Etapas 2 e 3** |
| 5 | Etapa 2b — SLA de armazenamento por redundância | https://azure.microsoft.com/en-us/support/legal/sla/storage/v1_5/ | 07/09/2026 | Daniel | **não** — 301 para o índice de licenciamento. É a URL que a documentação **atual** da Microsoft ainda cita como fonte do SLA |
| 6 | Etapa 2b — SLA, texto contratual | `.../documents/download/OnlineSvcsConsolidatedSLA(WW)(English)(September_2026)(CR).docx` | 07/09/2026 | Daniel | **sim** — baixar o `.docx` e ler `word/document.xml`. É a **única** fonte dos limiares de crédito e do *Maximum Processing Time*. O índice HTML é montado por JavaScript; o arquivo baixa direto |
| 7 | Tabela 3 — linhas *Escalabilidade* e *Segurança* | https://learn.microsoft.com/en-us/azure/storage/common/scalability-targets-standard-account · .../blobs/scalability-targets · .../common/storage-service-encryption · .../blobs/security-recommendations | 07/09/2026 | Daniel | **sim** — as quatro entregam número. Da primeira sai o dado que a Etapa 3 vai ter de encarar: **5 PiB é o teto padrão de uma conta**, e o cenário ocupa 3,11 PiB |
| 8 | Etapa 2c — egress | https://azure.microsoft.com/en-us/pricing/details/bandwidth/ | 07/09/2026 | Daniel | **sim** — e, ao contrário da página do Blob, esta **traz os preços no HTML estático**, sem JavaScript. O FAQ dela tem três coisas que não estão em mais lugar nenhum: mesma região não cobra, egress grátis para quem sai da Azure, e isenção para cliente acadêmico EES |
| 9 | Etapa 2d — preço do Synapse | https://azure.microsoft.com/en-us/pricing/details/synapse-analytics/ | 07/09/2026 | Daniel | **não** para os valores — devolve `$-`, igual à do Blob. **Sim** para o texto: arredondamento de 1 MB, mínimo de 10 MB por consulta e a franquia de 1 milhão de operações de pipeline |
| 10 | Etapa 2d — o que o serverless cobra de verdade | https://learn.microsoft.com/en-us/azure/synapse-analytics/sql/data-processed | 07/09/2026 | Daniel | **sim, e é a fonte mais importante da 2d**. *Data processed* não é varredura: soma leitura + resultados intermediários **não comprimidos** + escrita. O exemplo da própria página chega a 6× o volume lido |

> Fonte que sustenta uma célula mora na lista **Fontes** da tabela dela, não
> aqui. Esta tabela é para busca que **não** virou célula — a que deu em nada, e
> que sem registro alguém repete.

---

## Modelos de entrada para o `ref.bib`

Estes modelos **moravam dentro do `relatorio/ref.bib`**, num bloco `@comment{}`,
até 09/09/2026. Vieram para cá porque o BibTeX não ignorava aquele bloco: o
`@comment` do BibTeX pula só até o **próximo `@`**, de modo que os quatro
`@misc{}` de dentro eram lidos como entradas de verdade — e um deles, de chave
repetida, fazia o BibTeX sair com erro em toda compilação. Ver `postmortem.md`
§4, linha 27. Aqui são texto em bloco de código, e nenhum parser de BibTeX
encosta neste arquivo.

**A data de acesso é obrigatória** pela metodologia do grupo. Para página de
preço, anotar também **região** e **moeda** no campo `note` — preço de nuvem
muda sem aviso e sem histórico público.

Para usar um modelo, copie o bloco correspondente e cole entre as entradas do
`ref.bib`, na coluna zero.

```bibtex
@misc{azure_blob_pricing,
  author       = {{Microsoft}},
  title        = {Azure Blob Storage pricing},
  year         = {2026},
  howpublished = {\url{https://azure.microsoft.com/pricing/details/storage/blobs/}},
  note         = {Região: [PREENCHER]. Moeda: [PREENCHER].
                  Acesso em: [PREENCHER]}
}

@misc{azure_storage_redundancy,
  author       = {{Microsoft}},
  title        = {Azure Storage redundancy},
  year         = {2026},
  howpublished = {\url{https://learn.microsoft.com/azure/storage/common/storage-redundancy}},
  note         = {Acesso em: [PREENCHER]}
}

@misc{azure_sla,
  author       = {{Microsoft}},
  title        = {Service Level Agreements -- [NOME DO SERVICO]},
  year         = {2026},
  howpublished = {\url{https://...}},
  note         = {Acesso em: [PREENCHER]}
}

@misc{azure_calculator,
  author       = {{Microsoft}},
  title        = {Azure Pricing Calculator -- estimativa do cenário [X]},
  year         = {2026},
  howpublished = {\url{https://azure.microsoft.com/pricing/calculator/}},
  note         = {Estimativa montada pelo grupo. Região: [PREENCHER].
                  Acesso em: [PREENCHER]}
}
```

> **Duas chaves destes modelos já existem no `ref.bib` preenchidas** —
> `azure_blob_pricing` e `azure_sla` virou `ms_sla_consolidado`. Ao colar,
> confira se a chave já está em uso: chave repetida é exatamente o erro que
> derrubou o BibTeX, e ele aparece no `relatorio/main.blg`, não no `main.log`.
