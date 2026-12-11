# Rascunho e decisões — Etapa 8 (Post-Mortem)

> Registro do que foi decidido nesta etapa, não pedido de permissão — mesmo
> padrão das etapas anteriores.

## Ordem seguida

1. `postmortem.md` atualizado primeiro com a Etapa 7 (Prompt 7 em §3; duas
   linhas novas em §4, nº 16 e 17; uma lição nova em §5, 09/09) — antes de
   tocar no `main.tex` ou no slide, como o prompt de abertura pedia.
2. Seção Post-Mortem do `main.tex` preenchida por subseção, na ordem do
   prompt.
3. Slide "Post-mortem: uso de IA" em `slides/slides.md`.

## Ponto de parada: autoria de Hugo, Jeson, João e Pedro

Ao chegar em `\subsection{Divisão de responsabilidades e autoria}`, a tabela
de `postmortem.md` §1 continuava só com a linha do Daniel preenchida — Hugo,
Jeson, João e Pedro em branco. Por instrução explícita do prompt de abertura,
não inventei contribuição para quem não está documentado. Tratamento:

- A tabela `tab:autoria` do `main.tex` foi ajustada para 5 linhas (uma por
  integrante) e a linha do Daniel foi preenchida a partir do que já estava
  em `postmortem.md` §1.
- As quatro linhas restantes ficaram em branco, com um bloco `% >>>` logo
  depois da tabela explicando o que falta e onde: preencher
  `postmortem.md` §1 primeiro (o que cada um fez, decidiu e por quê), e só
  depois transcrever para o `main.tex`.
- O resto da tarefa (itens 3 a 8 do prompt) não depende dessa tabela e foi
  concluído normalmente.

**Pedido ao Daniel:** preencher (ou repassar ao grupo para preencher) as
quatro linhas de `postmortem.md` §1 antes da entrega, e então transcrever
para `tab:autoria` — ou pedir para eu fazer isso na próxima sessão, uma vez
que o log estiver completo.

## Como os prompts foram condensados (item 5 do prompt)

Trocada a estrutura `\begin{lstlisting}...\end{lstlisting}` do esqueleto por
prosa: um `\subsubsection` por prompt, com três linhas fixas — **Objetivo**,
**Resposta obtida**, **Uso pelo grupo** — reescritas de forma mais curta que
`postmortem.md` §3, mantendo objetivo, resposta e uso fiéis ao que lá está
registrado. O texto integral de cada prompt permanece só em
`pesquisa/prompts/prompt-etapa-N.md` (e `prompt-conferencia*.md`), referenciado
na abertura da subseção — decisão de formatação, não pedido de aprovação.

## Como os erros foram agrupados (item 6 do prompt)

Os 17 erros individuais de `postmortem.md` §4 (15 originais + 2 novos desta
etapa) viraram 4 linhas em `tab:erros_ia`, seguindo os padrões que a própria
análise de `postmortem.md` §5 já identificava:

1. **Estrutura ou dado aceito sem checar a fonte primária/atual** — nº 1, 3,
   5, 6, 11, 12 (6 casos): estrutura suposta, produto descontinuado, resumo
   lido como texto exato, coincidência sem checar data, rótulo de fonte
   secundária, dado não relido na própria página.
2. **Erro na camada derivada** (aritmética, razão, comparação, prosa que
   resume números) — nº 2, 4, 7, 8, 9, 10, 13, 14 (8 casos): é o padrão que
   `postmortem.md` §5 (06/09, "onde os erros estavam") já nomeia — nenhum
   dado bruto errado, tudo na camada calculada/comparada.
3. **Bug de formatação/implementação nos slides, sem efeito em conteúdo** —
   nº 16 e 17 (2 casos), os dois da Etapa 7.
4. **Lapso de edição que quebra a gramática do texto** — nº 15 (1 caso),
   isolado por ser de natureza diferente dos demais (edição de prosa, não
   erro de conteúdo).

Cada linha resume o padrão em 1–2 frases por coluna, sem repetir os 17 casos
individualmente — o `postmortem.md` §4 continua sendo a fonte dos casos, datas
e links de fonte.

## Verificação

- `latexmk -pdf` rodado com sucesso (ambiente de nuvem, já que este
  dispositivo não tem `texlive-lang-portuguese` instalado e não há `sudo`
  disponível aqui para instalar — mesma limitação de ambiente já registrada
  nas Etapas 6 e 7). 46 páginas, 0 erros, 0 referências ou citações
  indefinidas; os únicos avisos são `Underfull \hbox` em URLs longas do
  Apêndice A, pré-existentes.
- `npm run export` dos slides: **não verificado nesta sessão.** Mesmo
  bloqueio de rede da Etapa 7 (`cdn.playwright.dev` fora do allowlist), desta
  vez também no ambiente de nuvem usado para compilar o `main.tex` — não é
  mais um recurso disponível como alternativa. Tentativa de usar o Chromium
  já pré-instalado nesse ambiente de nuvem (para não baixar nada) esbarrou em
  descompasso de versão: o `@slidev/cli` atual pede a revisão 1234 do
  `chrome-headless-shell` (`Chrome for Testing` 151.0.7922.34), e só a
  revisão 1194, com layout de pastas diferente, está pré-instalada lá — não
  dá para trocar sem arriscar quebrar o exportador. A mudança em si é só uma
  lista de marcadores e um comentário HTML no fim do arquivo, sintaxe já
  usada em todo o resto do `slides.md` (ver ``5. Conclusões''), então o risco
  de quebrar o `npm run export` é baixo — mas fica pendente de confirmação
  por quem tiver rede liberada para o Chromium (ou o Chromium já baixado
  localmente de uma vez anterior).
