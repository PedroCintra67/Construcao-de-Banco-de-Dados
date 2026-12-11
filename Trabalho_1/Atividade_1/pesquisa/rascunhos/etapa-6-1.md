# Etapa 6.1 — Rascunho e lista de mudanças

> Edição de forma, não de conteúdo. Nada entra no `main.tex` antes do aceite
> do Daniel. Aceite pode ser por passe inteiro.

---

## Passe 1 — Leitura corrida (item 1)

Leitura de ponta a ponta do `relatorio/main.tex` (2.286 linhas, ~40 páginas),
antes de `ROADMAP.md`, `PROPOSTA.md`, `pesquisa/README.md` e `pesquisa/DECISOES.md`,
como o prompt pediu. **Nada foi editado nesta etapa** — só listagem.

### 1. Comentários `% >>>` que sobraram de etapas anteriores

Seis blocos, todos instruções para quem escrevia, não para o leitor:

| Linha | Conteúdo | Situação |
|---|---|---|
| 527–530 | `EIXO DO TRABALHO. O enunciado não pede um estudo sobre hardware...` | Nota de planejamento da Etapa 4, já executada — a seção que ela anuncia está inteira escrita logo abaixo. |
| 1449–1452 | `As convenções e ressalvas de método NÃO se repetem aqui...` | Idem — lembrete de escopo já respeitado pelo texto que segue. |
| 1760–1761 | `Os ACHADOS já estão em "Observações sobre as tabelas"...` | Idem. |
| 2083 | `As decisões que NÃO foram delegadas à IA.` | Dentro do Post-Mortem, ainda vazio (Etapa 8 não fechada) — aqui é rótulo de seção a preencher, não sobra. |
| 2051–2055 | Bloco `SEÇÃO OBRIGATÓRIA PELO ENUNCIADO...` | Mesma situação — instrução de preenchimento do Post-Mortem, section ainda placeholder. |

O próprio `ROADMAP.md` já lista "Buscar `% >>>` no `main.tex` — nada pode
sobrar" como item da **Etapa 8** (fechamento), não desta etapa. Registro os
seis aqui para que a varredura final seja copiar-colar desta lista, mas **não
apago nada agora** — os dois do Post-Mortem (2051–2055 e 2083) ainda cumprem
função de instrução até a Etapa 8; os quatro da Etapas 3–5 (527, 1449, 1760)
já não têm função e podem sair neste próprio passe, se o Daniel preferir.

Há também o comentário de duas linhas em 276–279, que **não é sobra** — é
feedback ativo do Daniel, com a própria decisão de não mexer registrada dentro
dele mesmo ("essa é a decisão"). Fica exatamente como está; não é candidato a
remoção nesta etapa. A parte sobre imagem de hierarquia de memória alimenta o
item 8 (propor imagens) mais abaixo.

### 2. Referência a tabela que o leitor ainda não viu

A ordem de exposição declarada na Introdução (linhas 170–179) é: Fundamentos
→ Impacto no Gerente de Armazenamento → Atualização da Tabela 16.1 →
Interfaces → Conclusão. Isso significa que **Fundamentos e Impacto citam
`Tabela~\ref{tab:atual_a}`, `tab:atual_b`, `tab:interfaces_a/b` com números
específicos** (ex.: "138 vezes", "3,4 vezes", linha 305–310) **antes de essas
tabelas aparecerem no documento** — elas só são impressas na Seção 4
(`sec:tabela`, linha ~1024) e na Seção 5 (`sec:interfaces`, linha ~1455).

Isso é comum em texto acadêmico (o `\ref` do LaTeX resolve o número certo
onde quer que a tabela flutue, e `hyperref` já está ativo, então o link
funciona em PDF), mas do ponto de vista de quem lê em sequência, sem pular
para procurar a tabela, "Tabela 3" aparece com um valor citado quatro seções
antes de a Tabela 3 existir na página. Não editei nada aqui — é uma decisão
estrutural (mudar a ordem das seções, ou aceitar como está por ser prática
comum em relatório técnico) que cabe ao Daniel, não a este passe.

### 3. Tensões de terminologia encontradas nesta leitura (detalhamento no Passe 2)

Não editado agora — só o registro do que a busca (`grep`) confirmou, para
already ter a lista pronta quando o Passe 2 começar:

- **SGBD (24 ocorrências) × SBD (16 ocorrências).** O título e a Introdução
  usam "SBD" (linguagem do próprio enunciado — "Gerente de Armazenamento do
  SBD"); o corpo do texto (Fundamentos, Impacto) usa quase sempre "SGBD". As
  duas siglas têm sentido técnico distinto em português (SBD = Sistema de
  Banco de Dados; SGBD = Sistema Gerenciador de Banco de Dados, o software).
  O texto nunca declara que está usando as duas de propósito, uma para citar
  o enunciado e outra como termo técnico corrente — parece herança de sessões
  diferentes, não escolha deliberada.
- **"Access time" (inglês) × "tempo de acesso" (português).** 18 ocorrências
  de "tempo de acesso" contra 7 de "access time". Duas dessas 7 são a
  reprodução fiel da tabela original do livro (linhas 1131, e o comentário de
  preâmbulo na linha 68) — aí o inglês está certo, é citação. Mas as outras
  cinco (1165, 1171, 1183, 1384, 1728) são **do texto e da tabela que este
  trabalho produziu**, não do livro — aí a mistura com "tempo de acesso" é
  inconsistência real, inclusive dentro do cabeçalho da própria
  Tabela~\ref{tab:atual_a}.
- **"Banda" (19) × "largura de banda" (6).** Não achei "taxa de
  transferência" nenhuma vez (0 ocorrências) — o par que o `ROADMAP.md`
  antecipava como exemplo não se confirmou no texto final; o par real é
  banda/largura de banda.
- **"BW" (abreviação em inglês) nos cabeçalhos da Tabela~\ref{tab:atual_b}**
  (linhas 1229, 1230, 1237: "Max BW leitura", "Max BW escrita", "BW leitura",
  "BW escrita") — única aparição de "BW" no documento inteiro; não é usada em
  nenhum outro lugar do texto corrido, que sempre escreve "banda" por
  extenso.
- **IOPS sempre como sigla pura** (linhas 672, 677, 1387), nunca com a
  expansão nem mesmo na primeira aparição — ao contrário do parágrafo da
  linha 407–411, que descreve o mesmo conceito só em português ("operações
  aleatórias por segundo"), sem nunca introduzir a sigla que passa a ser
  usada depois.

### 4. Termos técnicos sem definição clara na primeira aparição (detalhamento no Passe 5)

- **IOPS** — ver acima.
- **8b/10b, 128b/130b, 128b/132b, 64b/66b** — usados repetidamente a partir da
  Tabela~\ref{tab:interfaces_b} e do parágrafo "Por que duas colunas de taxa"
  (linha 1696), mas o próprio formato da notação (quantos bits de dado por
  quantos bits transmitidos) nunca é explicado — só o percentual de
  sobrecarga que cada um custa.
- **MTTF / MTTR** — a fórmula `MTTF² / (2 × MTTR)` aparece (linha 505) com
  "tempo médio até a falha" no título do parágrafo (cobre o MTTF
  implicitamente) e "tempo de reparo" na frase anterior (cobre o MTTR), mas as
  duas siglas em si nunca são escritas por extenso nem em português nem em
  inglês.
- **TRIM** — aparece no título da subseção (linha 701) antes de ser explicado
  no corpo (linha 744); a explicação existe, só não é o primeiro lugar onde a
  palavra aparece. Caso mais leve que os três acima.

### 5. Nada de errado na cola entre seções escritas em sessões diferentes

Conferi as quatro transições entre blocos escritos em etapas diferentes
(Fundamentos→Impacto, Impacto→Tabela, Tabela→Interfaces, Interfaces→
Conclusão): todas são quebra de `\section`, sem frase perdida ou reference
duplicada. O estilo de prosa também ficou uniforme ao longo do texto inteiro
— não achei parágrafo com "voz" perceptivelmente diferente do resto.

### 6. Achado fora dos 11 itens do prompt

Achei o par de citações de Silberschatz p.~562 usado em dois pontos diferentes
do texto por dois motivos diferentes: uma vez para ilustrar por que a tabela
de interfaces tem duas colunas de taxa (linha 1701–1707, "o livro mistura MB
de SATA com Gb de SAS na mesma frase"), outra vez em "Considerações e dúvidas
em aberto" para apontar um erro de unidade dentro da própria frase sobre SATA
3.0 (linha 1968–1978). Não é duplicação — são dois problemas distintos na
mesma página do livro —, mas nenhum dos dois pontos remete ao outro. Não é
item que peça corte (item 6); é candidato a um `\S` cruzado, se o Daniel
achar que ajuda o leitor a perceber que são achados irmãos.

---

## O que precisa de decisão do Daniel antes do Passe 2

1. **Os quatro `% >>>` já obsoletos (527, 1449, 1760)** — apago agora, junto
   com o início do Passe 2, ou só na varredura final da Etapa 8, como o
   `ROADMAP.md` já previa?
2. **SGBD × SBD** — unificar em "SGBD" no corpo (mais corrente na disciplina)
   e reservar "SBD" só para citação literal do enunciado, com uma frase única
   na Metodologia explicando a escolha? Ou manter os dois como estão, por
   serem tecnicamente distintos?
3. **A ordem de exposição (Fundamentos/Impacto antes das tabelas que citam)**
   — mantém, por ser prática comum em relatório técnico e o `hyperref` já
   deixar o link clicável, ou vale uma frase de aviso ao leitor logo na
   Introdução avisando que os números citados aparecem tabulados mais à
   frente?

Assim que a decisão vier, começo o Passe 2 (terminologia consistente),
cobrindo os quatro pontos do item 3 acima, um documento inteiro por vez, como
pede o método desta etapa.

---

## Decisões do Daniel (resposta ao Passe 1) e execução

> "Apague os obsoletos. Unifique em um termo só. Vamos manter a ordem atual."

Executado direto no `relatorio/main.tex` (não passou por rascunho antes —
são as três ações que o próprio Passe 1 já deixava prontas para aplicar):

1. **`% >>>` obsoletos apagados** — linhas 527–530, 1449–1452 e 1760–1761 (10
   linhas). Os dois que ainda cumprem função no Post-Mortem vazio (o bloco
   "SEÇÃO OBRIGATÓRIA PELO ENUNCIADO" e "As decisões que NÃO foram delegadas
   à IA") ficaram, como o próprio `ROADMAP.md` já previa para a Etapa 8.
2. **SGBD/SBD unificados em SGBD.** 15 ocorrências de "SBD" (título das duas
   seções incluídas: "Fundamentos ... para SGBD" e "Impacto no Gerente de
   Armazenamento do SGBD") viraram "SGBD". Acrescentado um parágrafo novo,
   **"Nomenclatura"**, na Seção~Metodologia (antes de "Delimitações"),
   explicando que o enunciado usa "SBD" e este relatório padroniza em
   "SGBD" — as duas ocorrências de "SBD" que sobram no texto agora são
   exatamente essa citação literal do enunciado, dentro do parágrafo que
   explica a escolha.
3. **Ordem de exposição mantida** — nenhuma mudança estrutural.

**Conferência:** `diff` contra a cópia anterior mostra exatamente 49 linhas
alteradas (15 substituições de SBD→SGBD, 1 parágrafo novo de 9 linhas, 10
linhas de comentário removidas) — nada além disso. Compilação de sintaxe
fora do repositório (`babel` em inglês, mesmo recurso das etapas
anteriores, pela mesma razão de rede já registrada no `ROADMAP.md`): **0
erros, 0 referências e citações indefinidas, 40 páginas** (mesma contagem
de antes), **91 overfull/underfull** (era 90 na Etapa 6 — a diferença de 1
é o parágrafo novo, dentro do ruído já existente).

Passe 1 encerrado. Começando o Passe 2 (terminologia consistente) a partir
das outras tensões já mapeadas no Passe 1 (access time × tempo de acesso;
banda × largura de banda; BW isolado; IOPS sem expansão na 1ª aparição —
este último também alimenta o Passe 5).

---

## Passe 2 — Terminologia consistente (item 2)

Busca e padronização, sem reescrever conteúdo, como pede o método.

### Mudado

1. **"Access time" (inglês) → "Tempo de acesso"**, nas 5 ocorrências que são
   texto e tabela deste próprio trabalho (cabeçalho da
   Tabela~\ref{tab:atual_a} nas duas páginas, a nota de rodapé do disco
   magnético, e duas menções em prosa na Seção~\ref{sec:analise_tabelas} e em
   \S\ref{sec:interfaces}). **Mantido em inglês** só onde é citação fiel da
   Tabela 16.1 original (\ref{tab:original}) — ali "Access Time" é o
   cabeçalho do livro, não deste trabalho.
2. **"BW" (abreviação em inglês, isolada) → "banda"**, nos três cabeçalhos da
   Tabela~\ref{tab:atual_b} ("Max BW leitura/escrita" → "Banda máx.
   leitura/escrita"; "BW leitura/escrita" → "Banda leitura/escrita"). Era a
   única aparição de "BW" no documento inteiro.

### Considerado e mantido como está

- **"Banda" (19 ocorrências) × "largura de banda" (6).** Não mudei. O padrão
  encontrado é o mesmo já usado para SGBD: a subseção da Metodologia define o
  termo por extenso ("Largura de banda.", como título de parágrafo, e na
  legenda das tabelas), e o corpo do texto usa a forma curta "banda" depois
  disso — uso corrente em português técnico de armazenamento, não confusão
  entre dois conceitos diferentes. Forçar "largura de banda" nas 19
  ocorrências seria reescrita de frase, não padronização de termo, e o
  método deste passe pede o contrário. Se o Daniel preferir a forma longa em
  todo lugar, é uma troca simples de aplicar depois.
- **"Taxa de transferência"** não aparece nenhuma vez no texto final — o par
  que o `ROADMAP.md` citava como exemplo não se confirmou; nada a fazer aqui.
- Conferi outros pares candidatos a inconsistência e nenhum se confirmou como
  problema: "USB stick" só aparece como rótulo de linha de tabela (herdado
  do livro, para manter a tabela comparável); "pen drive" é sempre a forma
  usada em prosa para a mesma linha — os dois nunca se misturam dentro do
  mesmo registro. "Flash drive" aparece só como classificação do próprio
  fabricante, citada entre aspas, distinguindo o produto adotado do "pen
  drive" tradicional — é uma distinção do texto, não uma sobra de
  vocabulário. "HDD" não é usado (sempre "disco magnético"); "buffer
  manager" é sempre em inglês, sem alternância com "gerenciador de buffer".

### Conferência

`diff` mostra 9 linhas alteradas (5 de "access time", 3 de "BW", 1
irrelevante — comentário de preâmbulo, não afeta o PDF). Compilação de
sintaxe (mesmo procedimento do Passe 1): **0 erros, 0 referências
indefinidas, 40 páginas, 94 overfull/underfull** (era 91 depois do Passe 1 —
o aumento de 3 é a troca de "Access time"/"BW" por palavras mais longas
dentro de colunas estreitas da Tabela~\ref{tab:atual_a}/\ref{tab:atual_b};
maior overfull encontrado foi de 10,2pt, irrelevante).

**O que precisa de decisão do Daniel:** só a de "banda" × "largura de banda"
acima, se quiser a forma longa em todo lugar em vez da curta. Do contrário,
Passe 2 encerrado, seguindo para o Passe 3 (tópico → prosa).

---

## Passe 3 — Tópico → prosa (item 3)

O documento tem só **5 blocos `itemize`** no total (busca exaustiva, não por
amostragem). Examinei os cinco:

| Linhas (antes do passe) | Conteúdo | Decisão |
|---|---|---|
| 142–157 | As três "Discussões" do enunciado (Introdução) | **Mantido como lista.** Cada item já é uma frase-título em negrito seguida de explicação --- o mesmo recurso retórico que o `\paragraph{Título.}` usa no documento inteiro, só que dentro de um `itemize`. Mapeia 1:1 para a estrutura oficial do enunciado (Discussão 1, 2, 3); virar prosa correria o risco de esconder essa correspondência. |
| **267–279** | Delimitações (Metodologia) | **Convertido em prosa.** Três itens curtos, sem o recurso de frase-título, cada um só um fato solto — o padrão exato que o Daniel descreveu como indesejado. Virou um parágrafo único, com "além disso" e "por fim" costurando os três fatos, sem juntar informação de itens diferentes nem inserir relação que o texto original não tinha. |
| 2015–2025 | Preços da tabela original que misturam mídia e sistema (fita, óptico, biblioteca) | **Mantido como lista.** Cada item já é parágrafo substancial (3 frases, com números específicos por categoria); a lista ajuda a comparar as três linhas lado a lado, que é o ponto do parágrafo. |
| 2249–2259 e 2263–2278 | Lacunas declaradas (Apêndice) | **Mantidos como lista.** É um registro de auditoria — fatos independentes, sem relação entre si, feitos para consulta pontual, não para leitura corrida. A própria natureza do Apêndice (README.md: "rastro de auditoria") pede lista, não prosa. |

Também rodei uma varredura nos `\paragraph{}` fora de `itemize` --- 133 no
total --- procurando por parágrafos anormalmente curtos (heurística: menos
de 40 palavras até a próxima linha em branco). Dois candidatos apareceram e
os dois eram falso-positivo: "Unidade de capacidade" (linha ~1109) é breve de
propósito, porque só remete à convenção já fechada na Metodologia, sem nada
novo a dizer; e "Duas categorias em retirada" (linha ~1414) só pareceu curto
porque a heurística parou no primeiro parágrafo de um bloco de vários
parágrafos sob o mesmo título --- o conteúdo real é longo. Nenhum dos dois
precisa de edição.

**Resultado do passe: 1 bloco convertido, de 5 candidatos.** Não é
subexecução --- é que só um dos cinco tinha o padrão que o item pede
("tópico com frase curta terminada em ponto"); os outros quatro já são texto
substancial em formato de lista, útil para o leitor pela própria natureza
do conteúdo (correspondência com o enunciado, comparação paralela, ou
registro de auditoria).

**Conferência:** `diff` mostra só o bloco de Delimitações alterado (13
linhas removidas, 8 acrescentadas — mesmo conteúdo, forma nova).
Compilação de sintaxe: **0 erros, 0 referências indefinidas, 40 páginas, 94
overfull/underfull** (igual ao Passe 2 — a mudança não mexeu em nenhuma
tabela).

---

## Passe 3 (continuação) — "todo parágrafo tem título em negrito"

O Daniel apontou que o problema não é (só) `itemize`: é o `\paragraph{Título
em negrito.}` usado sistematicamente, seção após seção, quebrando o texto
numa sequência de teses tituladas em vez de prosa conectada. Inventário
completo: **76 `\paragraph{}` no documento inteiro**, em **15 blocos de dois
ou mais seguidos** sob o mesmo `\subsection`/`\section`.

Separei os 15 em dois grupos e o Daniel confirmou a leitura:

**Mantidos (5 blocos, 34 parágrafos)** — cada um é referência/enumeração
declarada como tal no texto ("três regras", "quatro critérios") ou lista de
itens independentes (achados de tabela, erros de fonte) feita para consulta
pontual, não leitura corrida: Metodologia e delimitações (10), Critérios de
seleção (4), Cálculo do preço/KB (3), Análise das tabelas (9), Considerações
e dúvidas em aberto (6), mais 2 parágrafos avulsos que nunca fizeram parte de
nenhum bloco.

**Convertidos (11 blocos, 42 parágrafos no total, incluindo os 2 já feitos
antes desta conversa — Conclusão e a Análise de interfaces)** — seções que
são argumento único, um parágrafo alimentando o próximo: Hierarquia de
memória (2), Disco magnético (4), Memória flash e SSD (3), Mídias ópticas e
fita (2), RAID (3), Tamanho de página e geometria do dispositivo (4), Custo
de I/O aleatório e sequencial (4), Escrita em flash (3), Latência da
interface e da mídia (3), Onde fita e mídia óptica cabem (4).

**Método:** para 30 dos 32 parágrafos novos (fora Hierarquia de memória, já
tratada com reescrita manual), usei um script que localiza cada
`\paragraph{...}` com casamento de chaves correto (títulos como
"\textit{seek}" têm chaves aninhadas) e remove só o comando, mantendo o texto
do título como a primeira frase do próprio parágrafo — zero risco de alterar
qualquer palavra do resto do texto. Na maioria dos casos o título já era uma
frase completa (ex.: "O \textit{seek} deixou de ser publicado."), então o
resultado já lê como frase-tópico normal de parágrafo, sem crase de bullet
disfarçado.

**Três exceções na seção RAID** precisaram de reescrita manual: "Banda
efetiva.", "Penalidade de escrita." e "Tempo médio até a falha." eram
rótulos de duas ou três palavras, não frases --- exatamente o padrão que o
Daniel descreveu (fragmento curto, ponto final, sem verbo). Viraram "A banda
efetiva é o primeiro: distribuir blocos entre...", "A penalidade de escrita
é o segundo: onde há paridade...", "O tempo médio até a falha é o
terceiro: ...", amarrados aos "três parâmetros" que o primeiro parágrafo da
subseção já anuncia.

**Conferência:** compilação de sintaxe depois de todo o lote: **0 erros, 0
referências indefinidas, 94 overfull/underfull** (igual ao passe anterior),
**39 páginas** (era 40 --- a redução vem só do espaçamento que
`\paragraph{}` insere antes/depois; nenhum texto foi cortado, só
reformatado). Chaves do documento conferidas em par (1.195 abre, 1.195
fecha).

---

## Passe 4 — Cortar frases de efeito (item 4)

Extraí a última frase de todos os parágrafos de prosa do documento (104 no
total, tabelas e ambientes LaTeX excluídos da contagem) e depois busquei por
padrões clássicos de frase de efeito de IA: "não é X, é Y", "não é apenas/só
X, é Y", "isso não é X, é Y", "não é coincidência/acaso", "é aqui/aí que",
"vale notar/registrar". A contagem foi baixa para um documento de 40
páginas: 2 ocorrências de "não é X, é Y", 0 de "não é coincidência", 1 "é
aqui que", 1 "é aí que", 3 "vale notar/registrar" — e as poucas que existem
carregam um número ou uma conclusão específica, não são só efeito sonoro.

Revisando as 104 frases finais uma a uma, a maioria termina com um número,
uma referência cruzada ou uma conclusão que amarra o parágrafo — não achei
o padrão "frase que soa bem mas não acrescenta nada" com a frequência que
esperava. Dois casos claros, cortados:

1. "Os dois termos envelhecem de maneiras opostas, e é aí que está o
   interesse." (abertura de Disco magnético) → cortei "e é aí que está o
   interesse" --- editorializa sem acrescentar, a frase já se sustenta
   sozinha anunciando os dois parágrafos seguintes.
2. "...é a única das quatro camadas desta seção que não é uma propriedade
   do hardware. O SGBD escolhe." (Tamanho de página) → cortei "O SGBD
   escolhe." --- só repete, em três palavras, o que a frase anterior já
   tinha dito.

**Não cortei** frases parecidas que, olhando de novo, carregam
substância: "O Gerente de Armazenamento vive no sustentado, não no pico."
e "Comparar através das camadas... é comparar respostas a perguntas
diferentes." aparecem mais de uma vez no texto, mas como eco proposital de
uma mesma tese (não repetição acidental) — cortar uma das ocorrências
quebraria o link entre onde a ideia aparece e onde ela é usada de novo.

**Resultado: 2 cortes, ~9 palavras.** É pouco. Se você tiver em mente algum
trecho específico que soou "com cara de IA" ao ler o PDF, me diga onde —
minha varredura foi sistemática mas pode ter passado batido por algo que
salta aos olhos só na leitura corrida do documento inteiro.

**Conferência:** compilação de sintaxe --- 0 erros, 0 referências
indefinidas, 94 overfull/underfull, 39 páginas (sem mudança de página, corte
pequeno demais para mexer em quebra).

## Passe 5 — Termo técnico definido na primeira aparição

Conferidos todos os termos que o prompt lista (TRIM, WAL, FTL, IOPS, QD1,
8b/10b, MTTF/MTTR) mais um achado próprio (LBA), com uma varredura de todo o
`main.tex` para cada um.

**Sem problema, nenhuma ação:**
- **WAL** — não ocorre no texto.
- **FTL** — o conceito (*flash translation layer*) é sempre escrito por
  extenso, em itálico; a sigla nunca é usada isolada. Nada a corrigir.
- **TRIM** — aparece primeiro no título da subseção~\ref{sec:writeamp}, mas o
  corpo do texto, logo abaixo, explica o que o comando faz antes de usá-lo de
  novo (citação da especificação NVMe~1.0, que o define como o comando de
  desalocar um bloco). Título antecipando o termo que o corpo já define é
  prática normal; não é o mesmo problema de uma sigla usada e nunca
  explicada.

**Corrigidos (4 termos, 5 edições):**
- **IOPS** — usado três vezes (linhas então 672, 677, 1387), nunca definido
  como sigla, embora o conceito já estivesse em português corrido na
  subseção "Memória flash e SSD" (`operações aleatórias por segundo`). Na
  primeira aparição da sigla (Custo de I/O aleatório e sequencial), acrescido
  `de operações por segundo (I/O operations per second)` ao número já citado
  --- nenhum valor mudou, só o rótulo.
  - *Antes:* "publica IOPS aleatório em abundância --- 1,85 a 2,6 milhões ---, mas..."
  - *Depois:* "publica IOPS aleatório em abundância --- 1,85 a 2,6 milhões de operações por segundo (I/O operations per second) ---, mas..."
- **QD-1** — a sigla aparece dentro de uma citação traduzida do livro
  (`geralmente denotado como QD-1`); o parágrafo já usava "profundidade de
  fila" duas frases antes, mas nunca ligava as duas coisas explicitamente.
  Acrescentado `--- profundidade de fila 1 ---` logo antes da citação, sem
  tocar no texto citado.
- **MTTF/MTTR** — a fórmula $\mathrm{MTTF}^2/(2\times\mathrm{MTTR})$ aparece
  na seção de RAID; as duas grandezas já tinham sido escritas por extenso em
  português duas frases antes ("tempo médio até a falha", "tempo de reparo"),
  mas a ligação com a sigla em si não era explícita. Acrescentado
  `(mean time to failure e mean time to repair, respectivamente; p.~571)`
  logo após a fórmula.
- **8b/10b** (e a família 128b/132b, 128b/130b, 64b/66b) --- a notação
  aparece pela primeira vez dentro da Tabela~\ref{tab:interfaces_b}, sem
  explicação; a nota (a) da própria tabela promete que "a razão das duas
  colunas está explicada logo adiante", e a subseção "Observações sobre as
  tabelas" cumpre a promessa dando o custo percentual de cada código, mas
  nunca decodifica a notação em si. Acrescentada uma frase decodificando o
  padrão geral (`cada 8 bits de dado viram 10 bits transmitidos, e a
  diferença é a sobrecarga`) antes da primeira menção a custos --- cobre a
  família inteira com uma única frase, já que todas seguem a mesma
  convenção `Xb/Yb`.

**Achado extra (fora da lista do prompt): LBA.** Aparece uma vez, dentro de
uma citação da especificação NVMe~1.0 (`desalocar uma LBA para indicar que
ela não está mais em uso`), sem nunca ser expandida. Acrescentado
`--- logical block address, o endereço lógico do bloco ---` logo depois da
citação, sem alterar o texto citado. Se você achar que isso é jargão óbvio
demais para uma disciplina de bancos de dados (o conceito central da
disciplina é justamente o bloco), me diga e eu desfaço --- foi uma inclusão
por analogia com QD-1, não um item do prompt.

**Considerados e descartados por não serem o mesmo tipo de problema:** NAND
(nome do tipo de memória, usado como SSD ou HDD já são --- não é jargão de
especificação a decodificar) e PAM-4/NRZ (aparecem só no parágrafo que
justifica por que três gerações do Fibre Channel ficam fora da tabela
principal --- é uma nota lateral sobre modulação, não um termo que o
argumento central da seção depende de o leitor entender).

Verificação: 0 erros, 0 referências não definidas, 94 overfull/underfull
(igual ao Passe 4), 39 páginas (igual).

Resultado: 5 edições (4 termos do prompt + 1 achado extra, LBA). Nenhum
número, unidade ou citação de página mudou --- só glosas curtas acrescentadas
ao lado do termo.

## Passe 6 — Cortar trecho irrelevante

Reli o `main.tex` inteiro, do Resumo ao Apêndice A, procurando especificamente
por trechos que sobrevivem sem servir nem para quem corrige, nem para o grupo
aprender --- o critério do item 6.

**Resultado: nenhum corte.** Todo parágrafo do corpo do texto amarra a algum
número de tabela, alguma citação ou algum ponto que a Conclusão ou a
Seção~\ref{sec:impacto} retomam depois; não encontrei bloco solto, tangente
sem consequência, ou repetição vazia que os Passes 1--5 ainda não tivessem
capturado. Os trechos mais longos que cogitei cortar --- os quatro parágrafos
de "Considerações e dúvidas em aberto" que documentam erros achados nas
próprias fontes bibliográficas (SATA em unidade errada, Fibre Channel
generalizado além do que mede, NL-SAS confundido com SATA) --- na verdade
sustentam a justificativa de método da Seção~\ref{sec:interfaces} (por que a
tabela publica duas colunas de taxa, por que existe a coluna "camada"); cortar
qualquer um deles enfraqueceria esse argumento, não é gordura.

Os únicos blocos de texto que não aparecem no PDF (comentários LaTeX
`%` sobre imagem de hierarquia de memória e sobre excesso de citação de
página, no início da subseção "Hierarquia de memória") já foram objeto de uma
decisão sua registrada no próprio arquivo ("essa é a decisão"): ficam até a
revisão final. Não mexi.

**Um achado, não do tipo item 6, mas que a releitura completa expôs --- peço
sua decisão, não corrigi:**

A Seção~\ref{sec:fundamentos} (Disco magnético) usa o par **30 TB / 275 MB/s**
para calcular que o disco de hoje leva **30,3 horas** para ser percorrido por
inteiro (contra 11,1 h em 2014), e declara explicitamente que esse é "o
modelo de 30 TB, que é o adotado na razão preço/kilobyte". Já a Seção
"Análise das tabelas" (\S\ref{sec:analise_tabelas}), ao tratar do mesmo fato,
usa o outro SKU da mesma linha de produto --- **32 TB / 285 MB/s** --- e chega
a **31,2 horas**. As duas contas batem aritmeticamente (nenhuma tem erro de
cálculo) e ambos os SKUs são reais e vêm da mesma família de produto (a
Tabela~\ref{tab:atual_a} declara a faixa "24--32 TB"); a Conclusão já
reconhece a diferença ao escrever "de 11,1 para até 31,2 horas, **conforme o
modelo**". Mas um leitor que comparar as duas seções lado a lado, sem chegar
até a Conclusão, pode achar que é inconsistência, não duas leituras
igualmente válidas do mesmo produto. Três saídas possíveis: (a) deixar como
está, já que a Conclusão já resolve a ambiguidade; (b) alinhar as duas seções
no mesmo SKU (30 TB, já que é o adotado na razão preço/kilobyte); (c)
explicitar em "Análise das tabelas" que 31,2 h vem do SKU de maior
capacidade da mesma linha, não de um disco diferente. Isso é decisão de
conteúdo, não de forma --- por isso parei e não mudei nada.

Verificação: nenhuma edição feita neste passe, então não recompilei.

## Item 7 — Decidir sobre glossário

**Proposta: vale a pena, mas um glossário curto (lista de termos, não um
capítulo), e só depois de fechados os itens 8 a 11 desta etapa.** Nenhum
verbete foi escrito ainda --- esta seção é só a decisão e o lugar, como o
prompt pede.

**Por que vale a pena, mesmo com a definição inline já garantida (Passe 5).**
O ROADMAP já registrou a diferença de propósito: "glossário é para consulta
pontual; a definição inline é para quem lê do começo ao fim sem parar". Um
corretor que for direto à Seção~\ref{sec:interfaces} para conferir a tabela de
interfaces, sem ler a partir da Introdução, encontra SAS, NL-SAS, HBA, FCoE e
companhia sem ter visto onde cada um foi definido --- a definição existe, mas
página 22 na frente. Um glossário resolve exatamente esse modo de leitura, que
é comum em correção: não leitura corrida, e sim busca por seção.

**Por que curto, e não um capítulo de verbetes completos.** Reescrever a
definição de cada termo run corpo do glossário duplicaria o que o Passe 5 já
fez inline --- e duplicação é risco: se uma frase mudar na revisão final e a
outra não, as duas versões do mesmo termo passam a discordar, o tipo exato de
inconsistência que este trabalho tenta evitar (ver `DECISOES.md`). A forma
mais segura é uma **lista de siglas e termos**, uma linha por entrada:
sigla/termo por extenso, e a seção onde a definição completa está (por
`\S\ref{}`, sem repetir o texto). Isso é apontador, não conteúdo --- não há o
que discordar depois.

**Quantos termos, sem escrever nenhum ainda.** Uma contagem aproximada, só
para dimensionar: entre siglas de interface (SATA, SAS, SCSI, NVMe, PCIe,
M.2, U.2, HBA, iSCSI, FC, FCIP, FCoE, InfiniBand, NL-SAS) e termos de
conceito que o Passe 5 já definiu inline (IOPS, QD-1, MTTF/MTTR, TRIM, LBA,
TBW, 8b/10b e família), dá pouco mais de 20 entradas --- cabe em meia página,
uma tabela de duas colunas.

**Onde entraria.** Logo depois do sumário (`\tableofcontents`) e antes do
Resumo, como seção não numerada (`\subsection*` ou `\section*`, no mesmo
padrão de "Lacunas declaradas"), chamada algo como "Lista de siglas e
termos técnicos". Antes do Resumo, e não depois do Apêndice, porque quem
consulta o glossário faz isso **durante** a leitura de uma seção específica,
não ao final --- e um corretor abre o PDF pelo início, não pelo apêndice.

**Por que não fazer agora.** Um glossário construído antes dos itens 8
(imagens), 10 (teste de autonomia) e 11 (relatório final) corre o risco de
precisar ser refeito se qualquer um desses passes ainda mexer em texto que
o glossário aponta. Melhor deixar para o fim desta etapa, ou até para a
revisão final que o próprio `ROADMAP.md` já reserva para outros ajustes de
LaTeX.

Se você concordar com "sim, curto, lista de siglas, antes do Resumo, ao fim
da etapa", eu monto a lista de verbetes só depois do item 11. Se preferir
"não vale a pena" ou outro formato/posição, me diga e sigo para o item 8.

## Item 8 — Propor imagens (sem produzir)

Duas candidatas, pelo critério que você deu (imagem substitui texto
explicativo, não decora ao lado dele) --- nenhuma imagem produzida ainda,
só a proposta e a fonte de cada uma.

**1. Hierarquia de memória** --- já nomeada por você, no comentário que está
na subseção "Hierarquia de memória". Fonte: **não** copiar figura do livro
--- nem \cite{silberschatz2020} (p.~561) nem \cite{elmasri2016} (p.~542)
apresentam a hierarquia como diagrama pronto, os dois descrevem em texto
corrido/lista. Montar do zero, com os números que este trabalho já
publicou: duas escadas lado a lado, uma pela coluna preço/KB da
Tabela~\ref{tab:atual_b} (memória $\to$ SSD $\to$ disco $\to$ fita, saltos
de 138$\times$, 3,4$\times$, 6,5$\times$) e outra pelo tempo de acesso da
Tabela~\ref{tab:atual_a} (mesmos degraus, saltos de 1.667$\times$,
200$\times$, mil-a-oito-mil$\times$), para que o descompasso entre as duas
ordens fique visível de olho. Substituiria os dois parágrafos de "degraus"
da subseção (cerca de dez linhas de prosa com muito número seguido).

**2. Utilização da interface por geração, disco e SSD** --- fonte: gráfico de
barras gerado a partir das Tabelas~\ref{tab:atual_b} e \ref{tab:interfaces_b},
já publicadas neste trabalho (nenhuma fonte externa). Eixo horizontal =
geração de interface (SATA 1.0 a SAS-3 para o disco; PCIe 3.0/4.0/5.0 para
o SSD); eixo vertical = \% de utilização da banda da mídia sobre a banda da
interface, com a linha de 100\% marcada. Substituiria a sequência de seis
percentuais em prosa na subseção "Latência da interface e latência da
mídia" (183,3\%, 91,7\%, 22,9\%, 373,3\%, 186,6\%, 93,3\%) --- hoje o leitor
precisa somar seis frases numéricas para montar esse mesmo gráfico na
cabeça.

**Considerada e descartada:** gráfico de barras da Tabela~\ref{tab:variacao}
(variação de preço por GB, 2014--2026). A tabela já tem só quatro linhas e é
compacta; um gráfico ao lado dela decoraria, não substituiria nada --- não
passa no critério que você deu.

Nenhuma das duas foi produzida. Falta sua decisão: aprovar as duas, uma, ou
nenhuma, e quando (os itens 10 e 11 ainda não fecharam).

## Imagens aprovadas (Item 8) — comentários deixados no texto

Você aprovou as duas candidatas do Item 8 e disse que a produção fica para a
Etapa 6.2. Deixei um comentário `% >>>` curto em cada lugar, para marcar onde
elas entram e lembrar qual candidata é qual (referenciando este arquivo):

- Antes do parágrafo de "degraus" na subseção Hierarquia de memória
  (candidata 1: duas escadas, preço/KB x tempo de acesso).
- Antes do parágrafo de utilização de interface na subseção "Latência da
  interface e latência da mídia" (candidata 2: gráfico de barras de
  utilização por geração).

Nenhuma imagem foi produzida; os comentários não aparecem no PDF.

## Item 10 — Teste de autonomia

Reli só Resumo + Introdução (com a subseção Metodologia) + Conclusão, como se
fosse alguém do grupo sem tempo para o corpo do texto, e chequei se as três
partes sozinhas comunicam o que o trabalho encontrou.

**Passa, com duas lacunas de terminologia corrigidas.** Os cinco achados da
Conclusão batem com os cinco do Resumo (preço da memória, gargalo
disco/SSD, janela de RAID, fita, interfaces) e cobrem as três Discussões do
enunciado, cada um com número e citação --- nenhum exige abrir o corpo do
texto para fazer sentido. A Introdução não antecipa achado nenhum, o que é
esperado dela: define objeto, estrutura e ordem de dependência. SGBD já vem
expandido na própria subseção Metodologia, dentro da Introdução.

Duas lacunas achadas, e já corrigidas (mesmo tipo de edição do Passe 5 ---
glosa curta, nenhum número mudou):

- **"camada"** --- usada no Resumo (duas vezes) e na Conclusão como um eixo
  de comparação específico deste trabalho (a coluna que classifica cada
  interface por tipo), mas só é explicada no corpo, na Seção~\ref{sec:interfaces}
  --- fora do que o teste de autonomia cobre. Acrescentei uma glosa curta na
  segunda menção do Resumo: "camada (a que classe de componente a interface
  pertence: barramento, protocolo, fator de forma ou transporte em rede)".
- **WORM** --- usado na Conclusão sem explicação; a explicação completa
  ("write-once, read-many") está na subseção "Onde fita e mídia óptica ainda
  cabem", que também fica fora do recorte do teste. Acrescentei "--- mídia
  que, uma vez gravada, não aceita ser regravada ---" ao lado da primeira
  menção na Conclusão.

**Considerado e não corrigido:** "hot-plug", usado na Conclusão sem glosa
portuguesa ao lado (o corpo usa "troca a quente" com mais frequência). É um
termo bem mais reconhecível que WORM, então não mexi --- mas se você achar
que merece o mesmo tratamento, é uma edição de um minuto.

**Observação menor, não uma falha:** a ordem dos cinco achados no Resumo
(preço, latência/varredura, gargalo, fita, interfaces) não é a mesma ordem
da Conclusão (preço, gargalo, latência/varredura, fita, interfaces) --- os
pontos 2 e 3 trocam de posição entre as duas. Não atrapalha a leitura de
nenhuma das duas partes isoladamente, por isso não haveria motivo, na minha
avaliação, de alinhar as ordens --- mas registro para você decidir se quer
mexer.

Verificação: 0 erros, 0 referências não definidas, 94 overfull/underfull,
39 páginas --- idêntico ao Passe 5.

Falta só o item 11 (relatório consolidado de tudo que mudou).

## Item 11 — Relatório consolidado (padrões gerais, não ocorrência a ocorrência)

Visão de conjunto dos seis passes e dos itens 7--10. `main.tex` foi de 2286
para 2294 linhas e de 40 para 39 páginas (a queda vem do espaçamento próprio
de `\paragraph{}`, que o Passe 3 removeu em bloco --- não de perda de
conteúdo); overfull/underfull foi de 90 para 94; 0 erros e 0 referências não
definidas do início ao fim.

**Passe 1 --- leitura corrida.** Três `% >>>` de etapas anteriores, já
resolvidos, foram apagados; dois outros, que ainda servem de placeholder para
o Post-Mortem (Etapa 8, ainda não escrita), ficaram. A leitura também
revelou o padrão que motivou os Passes 2, 3 e 5: sigla em inglês misturada
com prosa em português, texto em tópico com título em negrito em vez de
prosa corrida, e termo técnico usado sem nunca ser explicado.

**Passe 2 --- terminologia consistente.** Um conceito, um nome: SBD (do
enunciado) unificado para SGBD, com parágrafo próprio de metodologia
explicando a escolha; "access time"/"BW" em inglês, que tinham sobrado em
tabelas e legendas, substituídos pelos termos em português já usados no
resto do texto. Nenhuma sigla do livro dentro de citação direta foi tocada.

**Passe 3 --- tópico → prosa.** O padrão real (bem mais amplo do que eu
tinha entendido de início) era o parágrafo com título em negrito
substituindo uma frase de transição. Convertidos para prosa corrida onde a
sequência de parágrafos contava um argumento (Conclusão, Análise das
interfaces, Hierarquia de memória, e nove subseções de Fundamentos/Impacto
--- cerca de 40 blocos ao todo); mantido como está onde a lista funciona
como referência de consulta pontual, não como argumento sequencial (RAID
restante, tabelas de convenções, Observações sobre as interfaces). Critério
e recorte foram validados com você antes da execução.

**Passe 4 --- cortar frases de efeito.** Poucas ocorrências genuínas (2, de
104 finais de parágrafo revisados); mantidos de propósito os ecos temáticos
que se repetem entre uma subseção e a Conclusão, por não serem
enchimento.

**Passe 5 --- termo técnico na primeira aparição.** IOPS, QD-1, MTTF/MTTR e
a família 8b/10b ganharam uma glosa curta ao lado da primeira menção, sem
mudar número ou citação de página; TRIM, FTL e WAL já estavam bem (ou nem
ocorrem). Um achado fora da lista do prompt (LBA) recebeu o mesmo
tratamento.

**Passe 6 --- cortar trecho irrelevante.** Nenhum corte: toda releitura
confirmou que o texto já estava enxuto dos passes anteriores. Rendeu, em
vez disso, uma pergunta em aberto (ainda sem sua resposta): duas seções
diferentes descrevem o tempo de varredura do disco atual com SKUs
diferentes da mesma linha de produto (30 TB/30,3 h contra 32 TB/31,2 h) ---
ambos corretos, mas pode ler como inconsistência para quem não chega à
Conclusão, que já reconhece a diferença.

**Item 7 --- glossário.** Decisão proposta e aprovada: lista curta de
siglas/termos (não um capítulo de verbetes), antes do Resumo. Construção
adiada para depois deste relatório, para não arriscar retrabalho.

**Item 8 --- imagens.** Duas candidatas aprovadas para a Etapa 6.2
(hierarquia de memória; utilização de interface por geração), com
comentário `% >>>` marcando o lugar de cada uma no `main.tex`. Nenhuma
imagem produzida nesta etapa.

**Item 9 --- excesso de citação de página.** Não mexido, como já decidido.

**Item 10 --- teste de autonomia.** Resumo + Introdução + Conclusão passam
sozinhos no teste; duas lacunas de terminologia ("camada", WORM) ganharam
glosa curta durante o próprio teste.

**Pendências que dependem de você, nesta ordem de prioridade:** (1) a
pergunta do Passe 6 sobre qual SKU do disco citar em cada seção; (2) se
"hot-plug" na Conclusão merece o mesmo tratamento de WORM; (3) quando montar
a lista de siglas do Item 7. Nenhuma delas bloqueia a etapa --- a Etapa 6.1
está, do lado do Claude, encerrada.

## Pós-Item 11 — decisões finais e construção do glossário

Suas três decisões sobre as pendências:
1. SKU do disco (Passe 6): opção (a) --- deixar como está. Nenhuma edição.
2. "hot-plug" na Conclusão: mantém em inglês, sem tradução ao lado. Nenhuma
   edição.
3. Glossário: montar agora, posicionado no início (antes do Resumo).

**Lista de siglas e termos técnicos construída** --- 22 entradas, tabela de
três colunas (sigla/termo, nome por extenso ou o que é, `\S\ref` para a
seção com a definição completa), como seção não numerada logo depois do
sumário e antes do Resumo. Cobre: as 12 siglas de interface mais usadas
(SATA, SAS, SCSI, PCIe, NVMe, HBA, iSCSI, FCIP, FCoE, NL-SAS, SAN, NAS) e os
termos já definidos inline no Passe 5 (RAID, MTTF/MTTR, IOPS, QD-1, TRIM,
LBA, TBW, WORM), mais dois de fora do vocabulário de hardware que também
aparecem sem expansão (CPI-U, ECC).

Deixei de fora, por disciplina de escopo (mínimo, não um capítulo):
InfiniBand (nome próprio, não sigla), M.2/U.2 (fatores de forma, não
siglas), e termos que só aparecem uma vez num aparte técnico (HAMR, PAM-4,
PAM-3, NRZ, AHCI, ACS-4, NFS, CIFS) --- se você achar que algum desses
merece entrar, é acréscimo de uma linha na tabela.

Verificação: 0 erros, 0 referências não definidas, 96 overfull/underfull
(subiu de 94 --- esperado, vem do ajuste de linha da nova tabela, não de
problema), **40 páginas** (subiu de 39 --- esperado, a lista ocupa uma
página inteira de material pré-textual nova).

Com isso, a Etapa 6.1 está encerrada, incluindo o item extra do glossário.
