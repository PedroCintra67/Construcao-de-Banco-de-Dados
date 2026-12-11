> Encerramento da revisão local (11/09/2026): relatório de 34 páginas, 23 slides principais + 6 de apoio e folha de rosto avulsa. Dez testes do modelo aprovados; 29 medidores sem divergência na conferência oficial; sete totais confrontados entre fontes e PDFs. Todas as páginas foram renderizadas e inspecionadas, incluindo os cálculos de capacidade, operações, serving SQL e sensibilidade. Codex executou estas verificações; a validação humana final continua sem registro.

# Log de Post-Mortem — Trabalho 4 CBD

## Revisão de 10/09/2026 — conversa Hugo / Codex

Hugo solicitou a reestruturação didática e a comparação ADF versus ADF + Databricks;
confirmou lotes diários em oito horas, 3,5 PB tratados mais extras e revisão dos slides.
Codex executa pesquisa, cálculos e redação. Validação humana final desta versão ainda
não foi registrada. Nenhuma atividade é atribuída aos integrantes sem evidência.

Prompts-chave efetivos desta conversa (excertos literais):

1. Hugo: “Quero que o texto seja mais fluído e com caráter mais adequado para um trabalho de graduação.”
2. Hugo: “Quero que você adicione uma seção extra explicando como esses dados chegariam lá e faça uma análise de custo adicional considerando Data Factory vs. Azure Databricks, explicando todos os cálculos para o fluxo.”
3. Hugo: “Apenas deixe claro como o Data Factory será utilizado em conjunto ao databricks, seria apenas para ingestão? Quero que você siga os melhores padrões para nos basearmos em um estudo relevante”.
4. Hugo: “PLEASE IMPLEMENT THIS PLAN”, seguido do plano completo aprovado na conversa.

Erros encontrados na versão anterior, identificados por Codex em 10/09/2026:

| Local | Erro | Correção realizada nesta revisão | Executor / revisão humana |
|---|---|---|---|
| Cenário B | Tratava cópia Cold ZRS para outra conta LRS como simples troca de camada. | Separar recuperação Cold, leitura, escrita e execução da transferência. | Codex / pendente |
| Infraestrutura própria | Nove nós para 8+2 com domínio de falha por nó. | Mínimo de dez nós e comparação limitada de aquisição. | Codex / pendente |
| Rede e Synapse | Texto e tabelas divergiam sobre tráfego entre zonas e fator de processamento. | Gratuidade interzona documentada; 700 TB processados no cenário central. | Codex / pendente |
| Archive e saída integral | Extrapolações eram apresentadas como prazos e preços gerais. | Qualificar reidratação e não apresentar preço acima da faixa pública como cotação. | Codex / pendente |
| Post-Mortem | Resumo de assuntos substituía prompts e omitia responsáveis. | Incluir excertos efetivos e separar execução por IA de autoria humana. | Codex / pendente |
| Coleta nesta revisão | Aspas numa chamada Python via PowerShell produziram SyntaxError, antes de qualquer gravação. | Manter a coleta no script versionado, sem strings aninhadas no shell. | Codex / pendente |

> **Preencha isto DURANTE o trabalho, não no final.**
>
> O enunciado exige, na seção Post-Mortem do relatório: (i) log dos
> prompts-chave, (ii) autoria individual — quem fez o quê, quem decidiu o quê e
> **por quê** — e (iii) os erros gerados pela IA com as respectivas correções e
> quem as fez.
>
> Reconstruir isso no último dia não fica crível: o log perde as datas, os erros
> somem e a autoria vira ficção. A seção Post-Mortem do `relatorio/main.tex` é
> montada a partir daqui.

## Convenções deste arquivo

1. **Todo erro da IA que for pego vira imediatamente uma linha na tabela §4.**
   Não é retrabalho — é produto. A lista de erros é o que o enunciado grada, e é
   a evidência mais forte de que houve revisão humana de verdade.
2. **No máximo duas frases por célula.** Uma para o erro, com o número ou o nome
   errado; uma para a correção. Sem narrativa. A tabela é um índice.
3. **Erro que merece prosa não é linha da tabela** — é um parágrafo em §5, e só
   entra lá se revelar um **padrão**, não um caso isolado.
4. **Toda decisão do grupo vira uma linha em §2**, com a justificativa. O
   raciocínio longo mora em [DECISOES.md](DECISOES.md); aqui vai a versão curta.
5. **Prompt que mudou o rumo do trabalho vira entrada em §3.** Não é preciso
   colar tudo — só os que moldaram o resultado.
6. **Data em toda linha.** Sem data, a cronologia se perde e o log deixa de ser
   um log.

---

## 1. Divisão de responsabilidades

| Integrante | Responsável por | Decisões que tomou e por quê |
|---|---|---|
| Daniel Rebouças de Sousa Barros — DRE 123273542 | Etapa 0 — decisões metodológicas; Etapa 1 — catálogo de serviços Azure | Todas as decisões 0.1 a 0.10; raciocínio completo em [DECISOES.md](DECISOES.md) |
| Hugo Leandro Antunes — DRE 123143543 | Etapas 6–8 — revisão final do relatório, da pesquisa, dos slides e da preparação para a banca com apoio do Codex | Definiu a banca acadêmica como público e autorizou a revisão integral e a execução autônoma do roadmap em 09/09/2026 |
| Jeson Wen Chen — DRE 123051893 | | |
| João Batista Brasil Junior — DRE 121091172 | | |
| Pedro Cintra Silveira — DRE 123419342 | | |

---

## 2. Decisões do grupo (não delegadas à IA)

Registre aqui toda escolha que exigiu julgamento humano. O tipo de decisão que
conta neste trabalho:

- Qual região e qual moeda viram referência de preço, e por quê.
- **O que é a base de 3,5 PB** — a carga de trabalho assumida. É a decisão que
  mais define o resultado do item 9 do roteiro.
- Se o custo usa preço de tabela ou preço reservado.
- Qual serviço representa o "processar", e por que não os outros.
- O que entrou na conta de custo e o que ficou deliberadamente de fora.

| Data | Quem decidiu | Decisão | Justificativa |
|---|---|---|---|
| 06/09/2026 | Daniel Barros | **0.1** — East US como região de referência, com uma célula avulsa de Brazil South | Preço conferível sem trocar filtro na página da Microsoft; a célula avulsa recupera o argumento de latência e LGPD sem duplicar a coleta. |
| 06/09/2026 | Daniel Barros | **0.2** — USD nas tabelas, uma conversão para BRL na conclusão, referência 06/09/2026 | BRL carrega câmbio e tributo, duas variáveis alheias à tecnologia estudada. |
| 06/09/2026 | Daniel Barros | **0.3** — Pay-as-you-go como base, com uma linha de reserva de 3 anos na Tabela 6 | Preço de tabela é conferível e é o teto; a linha de reserva fecha o ataque "na prática ninguém paga isso". |
| 06/09/2026 | Daniel Barros | **0.4** — 3,5 PB lido como decimal e convertido uma vez para 3.259.629 GiB | A Azure fatura Blob em GiB (2³⁰); a leitura binária daria 12,59% a mais. |
| 06/09/2026 | Daniel Barros | **0.5** — A base é um *data warehouse* analítico com retenção de 5 anos, em três cenários | É o objeto da disciplina, e na leitura de arquivo morto o verbo "processar" do item 9 ficaria sem resposta. |
| 06/09/2026 | Daniel Barros | **0.6** — ZRS para Hot/Cool/Cold e LRS para Archive, em duas contas; LRS/ZRS/GZRS como eixo de comparação (revista no mesmo dia, ver §4 linha 2) | Um DW analítico é reconstruível a partir dos sistemas fonte, então a durabilidade que importa é contra falha de infraestrutura; a conta separada é imposição da Azure, que não suporta Archive em ZRS. |
| 06/09/2026 | Daniel Barros | **0.7** — Ciclo de vida Hot/Cool/Cold/Archive em 5 / 15 / 40 / 40% | A distribuição cai da ingestão fixada na 0.5; o custo de *rehydrate* dos 40% em Archive é a resposta ao cenário "tudo Archive". |
| 06/09/2026 | Daniel Barros | **0.8** — Synapse Analytics, com *serverless* e *dedicated* como os dois extremos da faixa de computação | É o serviço nomeado pelo enunciado e o que tem preço público, limites documentados e reserva. |
| 06/09/2026 | Daniel Barros | **0.9** — Sete custos dentro da conta, seis fora, as duas listas declaradas | Delimitação declarada é defensável; completude fingida cai no primeiro contraexemplo do debate. |
| 06/09/2026 | Daniel Barros | **0.10** — Só Azure; o eixo comparativo é nuvem × on-premises | O enunciado pede um provedor, e contra outro grupo de Azure o que rende é profundidade, não largura. |
| 07/09/2026 | Daniel Barros | **1.1** — *Hierarchical namespace* ligado: a conta é ADLS Gen2, não Blob de namespace plano | A carga da 0.5 (Parquet/Delta lido pelo Synapse) **é** ADLS Gen2 na prática, e o preço não decide: +US$ 4,94/mês no Cenário B, 0,025% da conta. É a mesma conta GPv2 com um sinalizador |
| 07/09/2026 | Daniel Barros | **1.2** — *Smart tier* entra como nota de rodapé e linha de sensibilidade, não como quarto cenário | Perde por 20% (US$ 23.894 contra US$ 19.917) por não suportar Archive. O valor do achado está na citação, não numa coluna que gastaria a Etapa 3 para confirmar o previsto |
| 07/09/2026 | Daniel Barros | **1.3** — Fator "processado ÷ varrido" do *serverless* fixado em **2×**, com 1× e 6× na sensibilidade | O medidor cobra *data processed*, não varredura; 1× supõe *pushdown* perfeito e 6× é o `SELECT *` da documentação. A faixa declarada vale mais no debate que um número solto |
| 07/09/2026 | Daniel Barros | **1.4** — Só *serverless* no caso central; o *dedicated pool* vira linha de sensibilidade | 20.000 consultas/mês são ~27 por hora — ciclo baixo demais para pagar *cluster* ocioso, e a 0.3 já fixou *pay-as-you-go* |
| 07/09/2026 | Daniel Barros | **1.5** — Preço de hardware pode vir de página de fabricante, com URL e data; exceção declarada à regra nº 1 | A regra existe contra número sem fonte, não para privilegiar a Microsoft. Sem ela, o ponto de equilíbrio — a munição de debate — seria impossível |
| 07/09/2026 | Daniel Barros | **1.6** — O Cenário C reidrata o *hot set* inteiro todo mês, sem cache entre meses (US$ 14.971,21); a variante com cache fica citada, não adotada | O C existe como **piso**, e um piso que mantém cache online é o Cenário B com outro nome. Com a conta corrigida o C passa a ser o mais barato: o argumento contra "tudo Archive" deixa de ser preço e passa a ser prazo |
| 07/09/2026 | Daniel Barros | **1.7** — A linha de reserva de 3 anos aplica a taxa do bloco de 1 PiB ao volume inteiro de cada camada, com a ressalva escrita | A linha dá ordem de grandeza do compromisso plurianual, não é cotação de compra. O número a defender é o −22,3% do total, e não o −38% da manchete: a Cold não tem SKU de reserva em East US |
| 07/09/2026 | Daniel Barros | **1.8** — Código de apagamento 8+2 como caso central do contraponto on-premises: 9 nós, US$ 476.587,80, equilíbrio em 20,0 meses | O RAID-6 daria 17,8 meses mas não sobrevive à perda de um nó, e o Cenário B sobrevive à perda de uma zona; a replicação 3× tolera o mesmo que o 8+2 gastando 2,4× mais hardware. A faixa de 17,8 a 44,4 meses fica na tabela |
| 07/09/2026 | Daniel Barros | **1.9** — Remover o `relatorio/confere-tex.py`; a conferência estrutural do LaTeX volta a ser humana, na revisão cruzada | Três das quatro checagens eram `grep` sobre arquivos que a compilação já gera, e `\cite`/`\ref` quebrados aparecem no PDF como **[?]** e **??**. Fica a ressalva de que o Tectonic sai com código 0 num documento quebrado: compilar deixa de ser evidência, e o PDF precisa ser aberto |
| 07/09/2026 | Daniel Barros | **1.10** — Legenda **abaixo** da tabela nas treze `longtable` | Preferência do grupo, e coerência com as duas tabelas do Post-Mortem, que já tinham a legenda embaixo. O `\caption` migra para o `\endlastfoot`; a numeração não muda |
| 07/09/2026 | Daniel Barros | **1.11** — A Tabela 3 (características) vira sete subseções de texto, com tabela-resumo de três colunas no fim da Seção 3 | O conteúdo das células era prosa, e tabela é para valor que se compara na vertical. O resumo guarda o que de fato se lê em coluna: o número que ancora cada característica e a contrapartida |
| 07/09/2026 | Daniel Barros | **1.12** — A nota de rodapé de tabela guarda qualificadores, o que é preciso para ler a tabela e as ressalvas; metodologia de coleta e nota de nomenclatura saem | A proposta não pede esse detalhe no entregável, e o que saiu não era procedência — era relato de como a procedência foi obtida. Fonte e data continuam em toda linha numérica |
| 09/09/2026 | Daniel Barros | **1.13** — Trecho citado de fonte em inglês vai traduzido no corpo, com a marca `tradução nossa` dentro da citação | O idioma do trabalho é o português, e uma citação de quatro linhas em inglês trava a leitura de quem corrige e de quem debate; a marca declara que o texto entre aspas foi tocado, e a página ao lado permite conferir. As Seções 3 e 4 ficam em divergência declarada até a Etapa 6.1 |
| 09/09/2026 | Daniel Barros | **1.13 revista** — as citações da Seção 3 são traduzidas dentro da Etapa 5; só a Seção 4 continua em divergência declarada até a 6.1 | A Etapa 5 reescreve esses parágrafos de qualquer forma; adiar custaria abri-los uma segunda vez, com risco de a 6.1 mexer em prosa já fechada. A Seção 4 não se abre nesta etapa, então para ela a espera não cobra nada |

> As justificativas completas ficam em [DECISOES.md](DECISOES.md). Aqui vai uma
> frase por decisão. Não se repetem nos dois lugares em versão longa.

---

## 3. Log de prompts-chave

### Prompt 1
- **Data:** 06/09/2026
- **Quem:**
- **Ferramenta:** Claude (Claude Code)
- **Objetivo:** Inicializar o repositório do trabalho — estrutura de pastas,
  esqueleto do relatório em LaTeX, ambiente dos slides e os documentos de
  convenção (roadmap, decisões, post-mortem, guia de coleta).
- **Prompt:**

  ```
  Use o repositório CBD-T1 como molde. O objetivo dessa sessão é: fazer todas
  as inicializações, criar placeholders (slides meio vazios, documentos apenas
  com nomes das seções e capa, sem conteúdo), criar os arquivos markdown
  importantes para o desenvolvimento, criar estrutura de pastas.
  A ideia é fazer um ambiente bom para pesquisa e desenvolvimento com IA, então
  os arquivos devem estabelecer as convenções.
  Arquivos markdown que quero que tenha: ROADMAP, PROPOSTA, postmortem,
  DECISOES, README.
  [envio da proposta do trabalho copiada do AVA em anexo]
  O tema do meu grupo é AZURE.
  ```

- **O que voltou:** O esqueleto completo do repositório, sem conteúdo de
  pesquisa: relatório em LaTeX de arquivo único com as seis tabelas vazias,
  slides em Slidev, e os cinco documentos de convenção pedidos.
- **O que o grupo fez com isso:** Serviu de base para a sessão seguinte; a Etapa 0 foi fechada sobre a estrutura gerada, sem alterá-la.

### Prompt 2
- **Data:** 06/09/2026
- **Quem:** Daniel Rebouças de Sousa Barros
- **Ferramenta:** Claude (Claude Code)
- **Objetivo:** Fechar a Etapa 0 — pesquisar o que faltava para decidir e discutir
  as dez decisões metodológicas.
- **Prompt:**

  ```
  Leia os arquivos de documentação desse repo. Estou querendo fechar a etapa 0
  (decisões metodológicas), mas preciso da sua ajuda na pesquisa e discussão.
  Assuma que eu não sei muito sobre cloud (muito menos Azure) — seja didático e
  construa a intuição.
  [posições preliminares: 0.1 East US, 0.2 USD com data de hoje, 0.3 preço de
  tabela, 0.5 data warehouse, 0.10 só Azure; pedido de contexto e pesquisa para
  0.4, 0.6, 0.7, 0.8 e 0.9]
  ```

- **O que voltou:** Recomendação para cada uma das dez decisões e quatro fatos
  conferidos em fonte primária: a Azure fatura Blob em GiB (2³⁰); o Synapse não
  foi descontinuado, mas a documentação já recomenda o Fabric para cargas novas;
  a durabilidade em "noves" é ≥11 / ≥12 / ≥16 conforme LRS / ZRS / GRS; e o
  limite de 240 TB comprimidos do *dedicated SQL pool* é do Gen1, não do Gen2.
- **O que o grupo fez com isso:** Aceitou as dez recomendações e fechou a Etapa 0.
  A pesquisa de GiB virou a decisão 0.4; a de durabilidade virou a linha 1 da §4
  e uma correção no `CLAUDE.md` e no `pesquisa/GUIA.md`.

### Prompt 3
- **Data:** 07/09/2026
- **Quem:** Daniel Rebouças de Sousa Barros
- **Ferramenta:** Claude (Claude Code)
- **Objetivo:** Abrir a Etapa 2 — preencher as Tabelas 3 (características e SLAs)
  e 5 (camadas do Blob Storage), que são as de maior risco de erro do trabalho.
- **Prompt:**

  ```
  Continuação de um trabalho em D:\projects\CBD\CBD-T4. As Etapas 0 e 1 estão
  fechadas; agora é a Etapa 2. Leia primeiro, nesta ordem: ROADMAP.md,
  PROPOSTA.md, DECISOES.md e pesquisa/GUIA.md. CLAUDE.md tem as regras duras.
  Tarefa: preencher as Tabelas 3 e 5 de pesquisa/tabelas.md.
  [método: coleta em Markdown, nada no LaTeX antes do aceite; nenhum valor sem
  URL e data na mesma linha; todo preço com região, camada/SKU e redundância;
  preencher o registro de fontes do GUIA durante a coleta; parar e reportar ao
  fim de cada bloco 2a–2e; erro pego vira linha no postmortem §4; não commitar]
  Parte da 2b já foi coletada nas Etapas 0 e 1 — confira antes de refazer.
  Atenção a uma armadilha: o preço por GB-mês do Blob cai em faixas de volume, e
  os 3,5 PB caem inteiros na faixa mais alta.
  Uma observação, não uma instrução: ao consultar azure.microsoft.com/pricing na
  Etapa 0, os valores voltaram como $-, porque a página monta os números por
  JavaScript. Ache um caminho que devolva número de verdade e me diga qual usou.
  Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
  ```

- **O que voltou:** O caminho pedido para o `$-` — a **Azure Retail Prices REST
  API** (`prices.azure.com`), oficial, documentada e sem autenticação, que devolve
  a tarifa faturada e a faixa de volume no campo `tierMinimumUnits`. Com ela, a
  Tabela 5 inteira; e três achados que a página não daria: a faixa de volume é
  **graduada** e existe **só na camada Hot**; reidratar o Archive tem teto de
  **10 GiB/hora por conta**; e a documentação já lista uma quinta camada,
  *Smart tier*.
- **O que o grupo fez com isso:** A armadilha enunciada no próprio prompt estava
  errada e foi corrigida contra a fonte — virou as linhas 3 e 4 da §4. O caminho
  da API ficou registrado no `pesquisa/GUIA.md` como o padrão de coleta de preço
  das Etapas 2 e 3.

---

### Prompt 4
- **Data:** 07/09/2026
- **Quem:** Daniel Rebouças de Sousa Barros
- **Ferramenta:** Claude (Claude Code)
- **Objetivo:** Abrir a Etapa 3 — a Tabela 6, que é a seção que decide a nota.
  Texto integral em [pesquisa/prompts/prompt-etapa-3.md](pesquisa/prompts/prompt-etapa-3.md);
  curto de propósito, porque o repositório é que carrega o contexto.
- **O que o prompt fez de diferente dos anteriores:** três coisas. **(i)** Proibiu
  recotar preço — os 56 da Etapa 2 são insumo, não trabalho a refazer. **(ii)**
  Mandou que **toda conta nova viva em `pesquisa/cenario.py`**, e que a Tabela 6
  seja transcrita da saída, o que estende a regra "número não se digita duas vezes"
  da transcrição para a aritmética. **(iii)** Entregou uma parte **já pronta** —
  o `cenario.py` — com a instrução de **conferir, não aceitar**, e com o aviso de
  que ler o script não é a conferência independente que a lista de `tabelas.md`
  pede. Listou seis armadilhas, todas com custo já pago no trabalho.
- **O que voltou:** A conta foi refeita por um caminho diferente — simulação de 60
  coortes mensais, deixando a distribuição da 0.7 emergir da política em vez de
  aplicá-la como constante. **Cenários A e B bateram ao centavo; o C não.** As
  divergências viraram as linhas 13 a 15 da §4. Duas descobertas fora do previsto:
  a reserva de capacidade que a decisão 0.3 prometeu **existe** e a Etapa 2 não a
  tinha coletado (linha 16), e a nota de consequência da própria 0.3 sobre quais
  camadas têm reserva está **trocada nas duas metades**.
- **O que o grupo fez com isso:** Fechou as decisões **1.6** e **1.7**. A 1.6 é a
  que mais pesa: com a conta corrigida o Cenário C passa a ser o **mais barato**, e
  o argumento contra "bastava jogar tudo no Archive" teve de ser reconstruído sobre
  a **vazão de reidratação**, não sobre o preço. A observação do prompt sobre o
  maior número da etapa ser uma **ausência** virou linha explícita de zero na
  Tabela 6, com o contrafactual de US$ 21.185,00/mês ao lado.

### Prompt 5
- **Data:** 09/09/2026
- **Quem:** Hugo Leandro Antunes
- **Ferramenta:** Codex (Deep Research)
- **Objetivo:** Revisar o repositório inteiro, sobretudo o `ROADMAP.md`, e avançar
  pesquisa, documentação e apresentação até versões finais para banca acadêmica.
- **Prompt:**

  ```
  Quero que você reveja o repositório como um todo, sobretudo o ROADMAP.md e
  progrida com o plano de desenvolvimento da pesquisa, documentação e
  apresentação. Qualquer dúvida que talvez seja crítica, me pergunte e siga as
  melhores práticas de pesquisa e apresentação para termos um trabalho robusto.
  ```

- **O que voltou:** Auditoria das fontes e dos validadores, consolidação das
  molduras do relatório, revisão atual das páginas oficiais da Microsoft e uma
  apresentação derivada da análise quantitativa.
- **O que o grupo fez com isso:** Confirmou banca acadêmica como público e
  autorizou revisar e executar o roadmap com pesquisa, texto e slides finais.

---

## 4. Erros da IA e correções

**Regra do grupo: nenhum número entra numa tabela sem link para a documentação
ou para a página de preço oficial da Microsoft, com data de acesso.** Toda vez
que essa regra pegar um erro, ele vira uma linha aqui.

| # | Data | Onde (seção/tabela) | Erro gerado pela IA | Correção aplicada | Fonte que sustentou a correção | Quem corrigiu |
|---|---|---|---|---|---|---|
| 1 | 06/09/2026 | `CLAUDE.md` e `pesquisa/GUIA.md`, armadilhas | O alerta gerado na sessão 1 afirmava que "onze noves" é número da AWS para o S3 e não deveria ser atribuído à Azure. | A Microsoft anuncia ≥ 11 noves para LRS, ≥ 12 para ZRS e ≥ 16 para GRS; o alerta foi reescrito para exigir a redundância citada ao lado do número. | learn.microsoft.com/en-us/azure/storage/common/storage-redundancy (acesso 06/09/2026) | Daniel Barros |
| 2 | 06/09/2026 | `DECISOES.md` 0.6 e 0.7 | A IA recomendou "ZRS fixo em todos os cenários" sem conferir que a camada Archive não é suportada em contas ZRS, GZRS ou RA-GZRS. | Cenário B passou a usar duas contas — ZRS para Hot/Cool/Cold, LRS para Archive; o Cenário C fica necessariamente LRS ou GRS. | learn.microsoft.com/en-us/azure/storage/common/storage-redundancy (acesso 06/09/2026) | Daniel Barros |
| 3 | 07/09/2026 | `DECISOES.md` 0.3, nota de consequência; premissa da Tabela 5 | A nota gerada na Etapa 0 afirma que "3,5 PB cai **inteiro** na faixa de volume 'acima de 500 TB'". | A cobrança por faixa é **graduada** — a página rotula a faixa do meio como *"Next 450 TB"*, e cada faixa é cobrada ao seu próprio preço. | azure.microsoft.com/en-us/pricing/details/storage/blobs/ (rótulos) e prices.azure.com, campo `tierMinimumUnits` (acesso 07/09/2026) | Daniel Barros |
| 4 | 07/09/2026 | Tabela 5, coluna de preço por GB-mês | Assumido, por analogia com a camada Hot, que as quatro camadas teriam faixas de volume. | Só a **Hot** tem faixas; Cool, Cold e Archive têm preço único — a API devolve uma só entrada (`tierMinimumUnits = 0`) para as três. | prices.azure.com, medidores `Cool/Cold/Archive ... Data Stored` (acesso 07/09/2026) | Daniel Barros |
| 5 | 07/09/2026 | `DECISOES.md` 0.5, tabela de premissas, linha "Escritas por mês" | A derivação gerada na Etapa 0 saiu da base binária para dividir — 58,33 TB decimais por objetos de 256 MB decimais — e chegou a "≈ 228 mil operações". | Refeita sem sair da base que a decisão 0.4 fixa: 3.259.629 GiB ÷ 60 ÷ 0,25 GiB = **217.309** (4,9% abaixo); o tamanho do objeto, até então escondido numa célula "derivada", virou premissa declarada. | A própria decisão 0.4 (*"impede numerador e denominador de acabarem em bases diferentes"*) e a 0.5 (*"a aritmética das linhas derivadas é refeita de forma independente na Etapa 3"*) | Daniel Barros |
| 6 | 07/09/2026 | Tabela 3, linha *Disponibilidade* | O SLA das camadas frias foi coletado da **tabela-resumo da documentação**, que é resumo e não contrato — e dá 99% para leitura em Cool/Cold. | Conferido contra o SLA contratual, que **diverge**: concede crédito para leitura em LRS/ZRS/GRS/GZRS abaixo de **99,9%**, não de 99%. Adotado o número conservador (99%) e a divergência declarada na tabela. | SLA consolidado (set. 2026), seção *Storage Accounts*, contra learn.microsoft.com/en-us/azure/storage/common/storage-redundancy (acesso 07/09/2026) | Daniel Barros |
| 7 | 07/09/2026 | `pesquisa/GUIA.md`, "Onde estão as fontes" | A linha mandava buscar SLA na *"Página de SLA da Microsoft, por produto"*. | Essa página não existe mais: a URL que a **própria documentação atual da Microsoft ainda cita** responde 301 para um índice de licenciamento, e o SLA virou um `.docx` consolidado mensal. Linha do GUIA reescrita com o caminho novo. | azure.microsoft.com/support/legal/sla/storage/v1_5/ → 301 → microsoft.com/licensing/docs/view/Service-Level-Agreements-SLA-for-Online-Services (acesso 07/09/2026) | Daniel Barros |
| 8 | 07/09/2026 | Coleta 2c, faixas de *egress* | Ao abrir a 2c, a unidade das faixas de banda foi tratada por analogia com a Tabela 5, onde a página do Blob declara **GiB**. | A página de banda declara o contrário, em texto: ***"Note: 1 TB = 1,000 GB"***. Adotada a leitura **decimal**; a discrepância com os `tierMinimumUnits` binários que a API devolve para o roteamento MGN está declarada na 2c.5, e vale US$ 10,44/mês no cenário. | Página de preços de banda e Retail Prices API — notas [1] e [2] da 2c | Claude Code |
| 9 | 07/09/2026 | Tabela 3, linha *Escalabilidade* | Ao escrever o teto de 5 PiB por conta, a base foi tratada como se continuasse crescendo 54.327 GiB/mês sobre os 3,11 PiB — o que estouraria a conta em ~3 anos. | A 0.5 deriva o crescimento **da retenção**, então a base é **estacionária** em 3,11 PiB: o que entra é o que sai da janela de 5 anos. O teto só é alcançado se a retenção subir a ~8 anos. | `DECISOES.md` 0.5, tabela de premissas | Claude Code |
| 10 | 07/09/2026 | Coleta 2d, *serverless SQL pool* | A premissa da 0.5 trata "350 TB varridos" como se fosse o que o medidor cobra. | O medidor cobra ***data processed***, que soma leitura + resultados intermediários trafegados **não comprimidos** + escrita de `CETAS`; o exemplo da própria documentação chega a **6×** o volume lido. Faixa de 1× a 6× declarada na 2d.4 e mandada para a sensibilidade da Etapa 3; a unidade do TB fica como **não encontrado** (exposição de 9,1%). | *Cost management for serverless SQL pool* — nota [3] da 2d | Claude Code |
| 11 | 07/09/2026 | `relatorio/ref.bib`, cabeçalho | Na transcrição da 2e, o script de inserção procurou o bloco `@comment{` para colar as referências antes dele — e casou com a **menção a `@comment{...}` dentro do comentário explicativo do topo**, partindo a frase ao meio. | Âncora trocada por `\n@comment{\n`, que só casa em coluna zero, e o arquivo refeito a partir da cópia de segurança. Daí nasceu o `relatorio/confere-tex.py`: substituição cega em arquivo de entrega precisa de conferência mecânica depois. | O próprio `ref.bib`, linha 7 | Claude Code |
| 12 | 07/09/2026 | Tabela 5, bloco 5.4, linha "Cenário B operações" | O pré-cálculo de operações do Cenário B (US$ 2,09/mês) contou só **escrita de ingestão e leitura**, e omitiu as **transições de ciclo de vida** — mudar a camada de um blob custa uma operação de escrita na camada de destino. | Refeito em `pesquisa/cenario.py` com as três transições mensais (Hot→Cool, Cool→Cold, Cold→Archive): **US$ 13,71/mês**, 6,6× o valor anterior. Como comparação entre *namespaces* a 5.4 continua válida; como total de operações, estava incompleta, e agora diz isso. | Documentação de camadas de acesso e a própria política da decisão 0.7 | Claude Code |
| 13 | 07/09/2026 | `pesquisa/cenario.py`, Cenário C | A reidratação foi cobrada sobre o **volume varrido** (325.963 GiB) em vez do **dado distinto** (o *hot set*, 162.981 GiB): o mesmo objeto é lido duas vezes por mês, mas sai do Archive uma vez só. | Recuperação e armazenamento da cópia online passaram a incidir sobre o *hot set*. O Cenário C cai de US$ 22.723,19 para **US$ 14.971,21/mês**, e o argumento contra "bastava jogar tudo no Archive" deixa de ser preço e passa a ser **prazo**. | A decisão 0.5 (*hot set* de 5% da base; 350 TB varridos = 2× o *hot set*) e a saída do próprio script, que já imprimia `varrido / hot set = 2,00x` | Claude Code |
| 14 | 07/09/2026 | `pesquisa/cenario.py`, Cenário C, linha de transações | As **escritas das cópias reidratadas** na camada online foram omitidas — o mesmo esquecimento da linha 12, agora no Cenário C. | Somadas as 651.926 escritas em Hot: as transações do C sobem de US$ 2,83 para **US$ 8,76/mês**. | Reidratar por cópia cria um blob novo, e criar blob é operação de escrita — `access-tiers-overview` e `archive-rehydrate-overview` (acesso 07/09/2026) | Claude Code |
| 15 | 07/09/2026 | `pesquisa/cenario.py`, teto de vazão do *rehydrate* | O teto de **10 GiB/h por conta** foi aplicado ao lado do preço da recuperação **padrão** (0,02/GiB) — mas a documentação declara esse teto para a recuperação **prioritária**, que custa 0,10/GiB. | O preço continua o da padrão; a vazão passa a ser declarada como o teto da opção **prioritária** (a que se paga para ser rápida), e a vazão agregada da padrão vira **não encontrado**. | learn.microsoft.com/en-us/azure/storage/blobs/archive-rehydrate-overview — *"can be rehydrated per hour with priority retrieval"* (acesso 07/09/2026) | Claude Code |
| 16 | 07/09/2026 | `DECISOES.md` 0.3, nota de consequência | A nota afirma que a reserva de capacidade **não existe para a camada Archive** e que é limitada a algumas regiões na **Cold**. | Está trocado nas duas metades: em East US a API devolve reserva para **Hot, Cool e Archive**, e **nenhum SKU Cold**. A decisão 0.3 em si não muda; a linha de reserva da Tabela 6 é que passa a deixar a Cold — 40% da base — a *pay-as-you-go*. | prices.azure.com, `productName eq 'Storage Reserved Capacity'`, `armRegionName eq 'eastus'` (acesso 07/09/2026) | Claude Code |
| 17 | 07/09/2026 | Tabela 5, bloco 5.4, e a nota da 2c.1 | O pré-cálculo do armazenamento do Cenário B (US$ 19.921,88) arredondou o volume de **cada camada** para GiB inteiro antes de multiplicar. | Sem o arredondamento intermediário dá **US$ 19.921,90**. São dois centavos, mas os dois números conviviam no repositório; a Tabela 6 é a autoritativa e a 5.4 ganhou nota dizendo de onde vem a diferença. | A decisão 0.4, que converte a base **uma vez só** e não manda arredondar por camada | Claude Code |
| 18 | 07/09/2026 | Tabela 6, bloco 6.4, preço do nó Supermicro | Um índice de busca devolveu **US$ 51.106,77** para o part number `ASG-2015S-E1CR24L-01-G2` — número plausível, do fabricante certo, para o produto certo, e que teria entrado na tabela sem levantar suspeita. | Adotado **US$ 52.954,20**, que é o que **duas páginas da própria loja** mostraram na data de acesso. Índice de busca não é página de preço: a decisão 1.5 exige a página do fabricante, e a diferença de US$ 1.847,43 por nó move o CapEx em US$ 16.626,87. | store.supermicro.com, páginas `systems/storage-servers.html` e `systems/gold-series.html` (acesso 07/09/2026) | Claude Code |
| 19 | 07/09/2026 | `relatorio/confere-tex.py`, reescrita para o Tectonic | Ao reescrever o script, o regex de entradas do `ref.bib` deixou de exigir **coluna zero** e passou a contar 42 entradas em vez de 38: pegou os quatro `@misc` de exemplo que vivem **dentro** do bloco `@comment{}` e a menção a `@comment{...}` no comentário do topo — que virou uma "chave" chamada `...}`. | Âncora `^` restaurada. **É a mesma armadilha da linha 11**, no mesmo arquivo, oito linhas depois — o que a promoveu de caso isolado a padrão, e virou entrada na §5. | O próprio `ref.bib`, linhas 7 e 462–487, e a contagem do script anterior | Claude Code |
| 20 | 07/09/2026 | Tabela 6, bloco 6.5, linha da *Smart tier* | O pré-cálculo da decisão **1.2** registrou US$ 23.894/mês de armazenamento sob *Smart tier*; o modelo da 6.5, refeito do zero, dá **US$ 23.846,49**. | O **percentual bate** (+19,7% contra os +20% registrados) e a conclusão da 1.2 se sustenta, mas os **US$ 47,51** de diferença absoluta **não foram reconstruídos** — nem por arredondamento de volume, nem por *namespace* plano. Declarado na 6.5 em vez de acomodado; não dá para dizer qual dos dois está certo. | `pesquisa/cenario.py`, bloco de reconciliação, contra `DECISOES.md` § 1.2 | Claude Code |
| 21 | 07/09/2026 | Tabela 6, bloco 6.6, prosa de vantagens e desvantagens | O primeiro rascunho trouxe **três** construções de paralelismo negativo — *"nenhuma delas é X: são Y"*, *"depende de X, e não de Y"*, *"um piso, não uma medida"* —, que é o tique nº 1 do catálogo de vícios do `CLAUDE.md`. | Duas removidas por **subtração**, sem troca de palavra por sinônimo; ficou a que carrega conteúdo, o contraste utilização × tamanho da base, que é o achado da decisão 0.8. Um caso isolado pode estar certo; três no mesmo texto são o cheiro que o catálogo descreve. | `CLAUDE.md`, seção *Como escrever* | Claude Code |
| 22 | 07/09/2026 | `relatorio/main.tex`, transcrição da 3e | O texto das quatro tabelas novas foi gerado por *heredoc* do shell (`cat <<'TEX'`), que **colapsou toda barra dupla em barra simples**: os 70 terminadores de linha `\\` do LaTeX viraram `\`, e a compilação morreu com *"Misplaced \noalign"*. | `main.tex` restaurado da cópia de segurança e os quatro pedaços consertados por script — em LaTeX nenhuma linha termina em barra ímpar, então a regra é inequívoca. O restante do conteúdo (`\%`, `$\div$`, `$\times$`) passou intacto, o que localizou o dano. Daí em diante, conteúdo com barra passou a ser escrito em arquivo, nunca por *heredoc*. | A própria falha do `tectonic`, e a comparação com as tabelas da Etapa 2e, que tinham `\\` correto | Claude Code |
| 23 | 07/09/2026 | `ROADMAP.md`, remoção do `confere-tex.py` | Um dia depois da linha 22, o script de edição em Python foi de novo escrito por *heredoc*, e o padrão de busca `\\ref` colapsou para `\ref` — que em Python **é um escape válido** e virou um retorno de carro invisível. | O `assert` do próprio script pegou; a partir daí todo script passou a ser escrito direto em arquivo. `\c` e `\h` são escapes inválidos e sobreviveram, o que explica por que só o `\ref` falhou e tornou o defeito quase invisível. | A própria falha, reproduzida em `od -c` sobre um *heredoc* de teste | Claude Code |
| 24 | 09/09/2026 | `ROADMAP.md`, estado do repositório e Etapa 8 | A IA leu no `main.log` *“Overfull \hbox … in paragraph at lines 314--321”*, abriu o `main.tex` nessas linhas, achou a Tabela 1 e declarou que o registro “na bibliografia” estava errado — chegou a corrigir as duas menções do roadmap. | Naquele trecho do log a numeração é do **`main.bbl`**, e não do `main.tex`: o transbordo é a URL longa da referência de aposentadoria do MySQL *Single Server*. O registro original estava certo e o roadmap foi revertido. | O contexto do próprio `main.log` duas linhas abaixo, que imprime a URL transbordada, e o fato de o número de linha não se mover depois de inserir 60 linhas antes dele | Claude Code |
| 25 | 09/09/2026 | Conferência da Etapa 4, subseções 2.1 e 2.2 | Após cada compilação rodou-se `grep` no `relatorio/main.log` e reportou-se “0 undefined, 1 Overfull” — mas `tectonic` sem `--keep-logs` **não reescreve o `.log`**, e o arquivo lido era o de 07/09. Três conferências seguidas foram feitas sobre um log velho. | Recompilado com `tectonic --keep-logs`, que é a forma que o `ROADMAP.md` já mandava usar na Etapa 8. O resultado real coincide (0 e 1, o transbordo na Tabela 1), mas a coincidência é sorte: o log antigo teria passado igual com o documento quebrado. | A própria saída do `tectonic` (*“Skipped writing 4 intermediate files”*) e a data do `main.log`, de 07/09 | Claude Code |
| 26 | 09/09/2026 | `relatorio/main.tex`, Seção 2 inteira | O primeiro rascunho das cinco subseções trouxe **cinco** construções de paralelismo negativo — *“é a operação, não o byte”*, *“não é de fornecedor nem de camada de preço: é de semântica de escrita”*, *“infraestrutura própria, e não nuvem privada”*, mais duas. | Três removidas por **subtração**, sem troca de palavra por sinônimo. Ficaram as duas que carregam a tese da subseção: *“analítico, e não transacional”* e *“para quem a infraestrutura é provisionada, e não onde ela fica”*. É a **segunda** ocorrência do mesmo tique; ver §5. | `CLAUDE.md`, seção *Como escrever*, e a linha 21 desta tabela | Claude Code |
| 27 | 09/09/2026 | `relatorio/ref.bib`, bloco `@comment{}` do fim | O `main.blg` acusava *“Repeated entry---line 524”* para `azure_blob_pricing`: o BibTeX **não ignorava** o bloco de modelos. O `@comment` pula só até o **próximo `@`**, e os quatro `@misc{}` de dentro eram lidos como entradas reais — a premissa contrária estava escrita no cabeçalho do próprio arquivo e na lição da §5. | Modelos movidos para `pesquisa/GUIA.md`, em bloco de código Markdown, e o bloco `@comment{}` removido do `ref.bib`; o cabeçalho foi reescrito para dizer o que o BibTeX faz de verdade. O `main.blg` passou de 1 mensagem de erro para **zero**. Na remoção, `index('@comment{')` casou primeiro com a **menção** do cabeçalho — a armadilha da §5 outra vez —, e o `assert` de coluna zero pegou. | O `relatorio/main.blg`, que nenhuma conferência das Etapas 2 a 4 abria — elas grepam `undefined` e `Overfull` no `.log` | Claude Code |
| 28 | 09/09/2026 | `relatorio/main.tex`, Seção 3.2, parágrafo das zonas | Um `replace` cego de `Capítulo~` por `Seção~` sobre o rascunho deixou *“entram na conta **do** Seção”*, com a concordância quebrada. | Corrigido para *“da Seção”* na leitura seguinte. É a terceira vez que substituição cega morde neste repositório — ver as linhas 11 e 23 e a lição da §5 —, e a defesa continua sendo reler o trecho substituído em vez de confiar no `assert` de que a troca ocorreu. | A releitura do próprio arquivo depois da edição | Claude Code |
| 29 | 09/09/2026 | Edição da Seção 3.2 por script | Terceira ocorrência do defeito das linhas 22 e 23: um script Python escrito por *heredoc* teve as barras duplas colapsadas, e `\\textbf` virou `\textbf` — onde `\t` é escape válido, virou **tabulação**, e o `assert` do próprio script falhou. | Nada foi gravado, porque a escrita vinha depois do `assert`. As três edições foram refeitas com a ferramenta de edição pontual, que não passa por *shell*. As substituições anteriores da mesma sessão sobreviveram só porque `\s`, `\l` e `\c` são escapes **inválidos** e o Python os preserva — é sorte, e foi conferido depois (nenhuma tabulação no `main.tex`). | O `SyntaxWarning` do próprio Python (*"invalid escape sequence"*) e a busca por tabulação no `main.tex` | Claude Code |
| 30 | 09/09/2026 | `relatorio/main.tex`, Seções 3.5 e 3.6 | Um erro de índice na substituição (o `rindex` exigia que o padrão terminasse **antes** do limite, e caiu na subseção anterior) **duplicou a subseção de Segurança inteira**, com o rótulo `sec:seguranca` definido duas vezes. | A sobra de 27 linhas foi removida depois de conferir as duas bordas. O que preocupa não é o erro: é que a conferência prescrita — `grep` de `undefined` e `Overfull` no `.log` — **passou limpa**, porque o aviso do LaTeX diz *"multiply defined"*. O `grep` de conferência passou a incluir esse termo. | `LaTeX Warning: Label 'sec:seguranca' multiply defined`, no `main.log`, encontrado só ao procurar por ele de propósito | Claude Code |
| 31 | 09/09/2026 | Remoção do bloco `% >>>` da Seção 3 | Quarta ocorrência do defeito de *heredoc* (linhas 22, 23 e 29): o padrão de busca `\\ref` colapsou para `\ref`, que em Python **é** o escape de retorno de carro, e o texto procurado deixou de existir. | O `assert` pegou antes de gravar, e a remoção foi feita pela ferramenta de edição pontual. É a mesma causa da linha 23, com o mesmo `\ref` — o que confirma que a lição não estava aplicada, e não que era desconhecida. Ver §5. | O próprio `AssertionError`, e a contagem de blocos que continuou em 53 | Claude Code |
| 32 | 09/09/2026 | `relatorio/main.tex`, Seção 3, prosa das sete subseções | Terceira ocorrência do tique nº 1 do `CLAUDE.md`: o rascunho trouxe **cinco** paralelismos negativos, três deles escritos nesta etapa — *"é meta de engenharia, e não item de SLA"*, *"é assunto da Seção 2.5, e não se repete aqui"* e *"descrita pela Microsoft, e não negociada caso a caso"*. | Dois removidos por **subtração** na primeira releitura e mais dois na varredura final, todos os quatro sem troca por sinônimo. Ficaram os três que carregam a tese da subseção — o alcance do protocolo, a meta de engenharia contra o item de SLA, e a redundância contra o erro humano. Ver §5. | Varredura por padrão sobre a janela da Seção 3, contra o catálogo de vícios do `CLAUDE.md` | Claude Code |
| 33 | 09/09/2026 | `pesquisa/confere-precos.py`, reconferência final | A reconferência foi iniciada como se a Retail Prices API respondesse de forma estável a uma sequência de consultas. | A API respondeu **HTTP 429 Too Many Requests**. O script passou a respeitar `Retry-After`, repetir falhas transitórias e espaçar páginas; depois conferiu os **56 preços**, sem divergência ou ausência. | Saída do próprio script em 09/09/2026 | Codex |
| 34 | 11/09/2026 | Arquitetura e custos finais do T4 | O desenho anterior mantinha Synapse depois do Databricks e atribuía ao ADF a coordenação detalhada de todas as tarefas, criando uma passagem adicional e responsabilidades sobrepostas. | ADF ficou com ingestão e dependências externas; Lakeflow Jobs, com o DAG Bronze–Silver–Gold; Databricks SQL, com serving ao Power BI. Synapse foi preservado como alternativa MDF. Custos e sensibilidades foram recalculados por medidores distintos. | Microsoft Learn, *Azure Databricks modern analytics architecture*, *SQL warehouse sizing* e Azure Retail Prices API (acesso 10–11/09/2026) | Codex |

### Erros a vigiar nesta tarefa específica

Marque quando encontrar — são os mais prováveis num trabalho sobre nuvem:

- [ ] Preço por GB desatualizado, ou de outra região, apresentado sem região
- [ ] Preço de camada trocado entre Hot, Cool, Cold e Archive
- [x] Custo de transação, de *rehydrate* ou de egress simplesmente omitido da
      conta — a 2c virou o risco do avesso: o egress dos 350 TB/mês **não
      existe**, porque processamento e dado estão na mesma região. Omitir essa
      ausência esconderia US$ 21.185/mês de economia
- [ ] Confusão GB (10⁹) × GiB (2³⁰) — em escala de PB o erro passa de 12%
- [ ] Confusão MB/s × Mb/s (fator 8) em números de rede e de largura de banda
- [x] SLA inventado, ou SLA de um serviço atribuído a outro — não houve invento,
      mas o resumo da documentação **diverge** do SLA contratual nas camadas frias;
      ver §4, linha 6
- [x] "Onze noves" de durabilidade citados para a Azure sem conferir a fonte —
      a Azure de fato anuncia ≥ 11 noves, mas **só para LRS**; ver §4, linha 1
- [x] Redundância (LRS/ZRS/GRS/RA-GRS/GZRS) trocada, ou SLA da errada — ou
      combinada com uma camada que não a suporta; ver §4, linha 2
- [x] Nome de serviço descontinuado ou renomeado: SQL Data Warehouse × Synapse,
      Data Lake Storage Gen1 × Gen2, Synapse × Microsoft Fabric — três casos
      encontrados na Etapa 1, todos pegos antes de entrar na tabela; ver §5
- [ ] Limite de conta, de container ou de tamanho de blob citado de memória
- [ ] Serviço da AWS ou da GCP descrito com nome da Azure (ou o contrário)
- [x] Aritmética do cenário de 3,5 PB feita "de cabeça" e não conferida — a
      Etapa 3 refez a conta por um caminho diferente (simulação de 60 coortes
      mensais, em vez das frações 5/15/40/40 aplicadas como constante). Os
      Cenários A e B bateram ao centavo; o C não bateu, e a divergência virou
      as linhas 13 e 14 da §4
- [ ] Desconto de reserva aplicado a um serviço que não oferece reserva
- [ ] Referência bibliográfica inexistente, ou com ano/edição errados
- [ ] URL de documentação que não abre, ou que aponta para versão antiga

---

## 5. Lições aprendidas

Uma observação sobre o *padrão* dos erros vale mais do que a lista deles. Em que
tipo de tarefa a IA foi confiável? Em que tipo ela falhou de forma sistemática?
Onde a verificação humana precisou ser mais densa?

Uma entrada por lição, com data no título. Só entra aqui o que se repetiu —
caso isolado fica na tabela §4.

### 06/09/2026 — A IA erra o nome do produto, não o conceito

Nas Etapas 0 e 1 a descrição **conceitual** saiu confiável: o que é IaaS, como
funciona redundância de zona, o que uma camada de acesso troca por quê. O risco
concentrou-se inteiramente em **nome e estado atual de produto**. Dos nove
serviços do catálogo, três estavam desatualizados em relação ao que o senso
comum registra — e o corpus de treino de um modelo é senso comum congelado:

- *Azure Database for PostgreSQL — Single Server*, aposentado em 28/03/2025;
- *Azure Database for MySQL — Single Server*, aposentado em 16/09/2024;
- *Azure Stack HCI*, renomeado para **Azure Local** em nov. 2024.

O padrão tem explicação simples: o nome antigo circulou por anos e domina o
material de treino, enquanto o conceito por trás dele não mudou. Some-se o caso
já registrado na §4, linha 2 — uma combinação **impossível** (camada Archive com
redundância ZRS) recomendada com segurança —, e o contorno fica claro: a IA é
confiável sobre *como as coisas funcionam* e não confiável sobre *como se
chamam hoje e o que se combina com o quê*.

**Consequência adotada para o resto do trabalho:** conceito pode ser redigido
primeiro e revisado depois; **nome de produto, limite numérico e combinação de
opções são conferidos na documentação antes de entrarem no texto**. Foi o que
evitou os três erros acima — nenhum chegou à tabela, e é por isso que não têm
linha na §4: não houve erro a corrigir, houve erro a prevenir.

### 07/09/2026 — O arroba do `ref.bib` mordeu quatro vezes

A §4 tem duas linhas com a mesma causa e o mesmo arquivo: a **11**, na Etapa 2e,
quando uma substituição cega casou com a menção a `@comment{...}` dentro do
comentário do topo e partiu uma frase ao meio; e a **19**, na Etapa 3, quando o
regex de contagem de entradas deixou de exigir coluna zero e passou a contar como
referência os quatro modelos que moram **dentro** do bloco `@comment{}` — mais uma
"chave" chamada `...}`.

Caso isolado fica na tabela; o que se repete vira lição, e a lição aqui não é
sobre BibTeX. É que **um arquivo que contém exemplos de si mesmo é uma armadilha
permanente para busca textual**. O `ref.bib` guardava modelos de entrada num
bloco supostamente ignorado, e explicava isso num comentário que também citava a
sintaxe. Qualquer regex ingênuo sobre esse arquivo encontrava as duas coisas.
A defesa que funcionou todas as vezes foi a mesma — **ancorar na coluna zero** — e
o que fez a segunda ser pega em minutos foi ter um número anterior para comparar:
38 virou 42, e a diferença exigiu explicação.

**Atualização de 09/09/2026, e ela muda a lição.** A mordida seguinte foi a
**27**: o BibTeX nunca ignorou aquele bloco. O `@comment` pula só até o
**próximo `@`**, de modo que os quatro modelos eram entradas de verdade, e a
chave repetida entre eles fazia o BibTeX sair com **erro** em toda compilação —
por três etapas seguidas, sem ninguém ver, porque a conferência prescrita lê o
`main.log` e o erro estava no `main.blg`. O que estava errado, portanto, não era
só o regex de quem buscava: era a **premissa escrita no cabeçalho do arquivo**,
que afirmava a proteção que não existia. Os modelos foram para
`pesquisa/GUIA.md`, em bloco de código Markdown, e o `ref.bib` deixou de conter
exemplos de si mesmo — que é a única correção que fecha a classe inteira em vez
de um caso. A quarta mordida veio na própria remoção, segundos depois:
`index('@comment{')` casou com a **menção** do cabeçalho, e não com o bloco. O
`assert` de coluna zero pegou.

Fica um corolário mais forte do que "ancore na coluna zero": **um comentário que
descreve uma proteção não é a proteção**. Enquanto a afirmação do cabeçalho não
foi checada contra o comportamento real da ferramenta, ela funcionou como
documentação que induzia ao erro em vez de evitá-lo.

Vale além do `ref.bib`: o `main.tex` tem o mesmo formato, e o contador de blocos
`% >>>` caiu de 117 para 115 pela mesma razão — as linhas 13 e 15 **citam** a
convenção para explicá-la, e nunca serão preenchidas. Contá-las tornava
inalcançável o alvo da Etapa 8, que é chegar a zero.

### 09/09/2026 — O paralelismo negativo volta na mesma taxa, em qualquer assunto

A §4 tem três linhas com o mesmo diagnóstico e nenhuma relação de conteúdo: a
**21**, na prosa de vantagens e desvantagens da Etapa 3, que é texto sobre preço;
a **26**, na Seção 2 da Etapa 4, que é texto sobre definições; e a **32**, na
Seção 3 da Etapa 5, que é texto sobre mecanismo e SLA. Nas três o primeiro
rascunho saiu com construções *"não é X, é Y"* em quantidade — três, cinco e
cinco —, e nas três a autorrevisão contra o catálogo do `CLAUDE.md` removeu a
maioria por subtração e manteve as que carregam tese.

O que se repetiu não foi o erro: foi a **taxa**. Mudar de assunto, de fonte e de
seção não mudou a frequência com que o tique aparece, o que sugere que ele é
propriedade do gerador e não do tema. A terceira ocorrência acrescenta um dado:
saber do tique **durante** a escrita não o evitou — na Etapa 5 a revisão foi
feita duas vezes, e a segunda passada ainda achou dois casos que a primeira,
consciente do problema, tinha deixado passar. A consequência prática é que a revisão de
prosa não pode ser feita "quando parecer necessário": ela é uma passada
obrigatória ao fim de cada bloco de texto, com o catálogo aberto, do mesmo jeito
que preço passa pelo `confere-precos.py`.

Vale a ressalva que impede o remédio de virar doença: nas duas vezes a correção
certa foi **cortar**, e nas duas vezes algumas construções ficaram. Um contraste
que carrega a tese da subseção é conteúdo; três num parágrafo são maneirismo. O
catálogo do `CLAUDE.md` diz exatamente isso, e é por isso que ele fala em cheiro
e não em busca-e-substitui.

### 09/09/2026 — Escrever script por *heredoc* é o defeito mais reincidente do repositório

Quatro linhas da §4 têm a mesma causa mecânica: a **22** (a transcrição da
Etapa 3e, que colapsou 70 terminadores `\\` de LaTeX e matou a compilação), a
**23** (o `\ref` que virou retorno de carro num script de edição), a **29** (o
`\textbf` que virou tabulação, na Etapa 5) e a **31** (o mesmo `\ref` da 23,
outra vez). A correção registrada na 23 já era a regra certa — *"a partir daí
todo script passou a ser escrito direto em arquivo"* —, e ela foi violada duas
vezes na mesma sessão. A lição, portanto, não é sobre `heredoc`.

É sobre **por que essa classe de defeito reincide mesmo depois de diagnosticada**:
ela é silenciosa por construção. Em Python, `\s`, `\l` e `\c` são escapes
**inválidos** e sobrevivem intactos ao colapso; `\t`, `\r` e `\n` são **válidos**
e viram tabulação, retorno de carro e nova linha. Uma edição que casa `\subsection`
funciona; a linha seguinte, que casa `\textbf` ou `\ref`, falha. O código não
muda de forma, o hábito não recebe punição consistente, e a regra parece
excessiva até a vez em que morde.

A defesa que funcionou nas quatro vezes não foi a memória da regra: foi o
**`assert` antes da escrita**. Nas linhas 29 e 31 nada chegou ao disco, porque a
verificação vinha antes de gravar; na 22 a compilação já estava quebrada quando
o problema apareceu. A regra prática que fica é a combinação das duas: conteúdo
com barra invertida vai para arquivo e é lido de lá, **e** toda substituição
afirma que achou o alvo antes de escrever. A primeira metade evita o defeito; a
segunda é o que garante que ele apareça na hora, e não no PDF.

Vale generalizar para além da barra invertida. A linha **30** da mesma etapa é
outro caso de "verificação que não cobre o que se supunha": duplicou uma
subseção inteira e o `grep` de `undefined` e `Overfull` passou limpo, porque o
LaTeX chama aquilo de *multiply defined*. Um teste que só procura o erro que já
aconteceu antes não é um teste; é um registro do último susto.

### `[data]` — `[título da lição]`
