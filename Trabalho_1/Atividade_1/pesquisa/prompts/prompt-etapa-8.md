# Prompt de abertura da Etapa 8

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem.

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T1`. O relatório
(`relatorio/main.tex`) está fechado até a Etapa 7 (slides derivados do
relatório pronto, revisados e corrigidos em duas rodadas de formatação).
Falta só a **Seção Post-Mortem** do relatório (`\section{Post-Mortem}`,
`\label{sec:postmortem}`, logo antes do `\appendix` — já tem o esqueleto das
subseções, marcado `% >>>` onde falta conteúdo) e o slide correspondente em
`slides/slides.md` ("Post-mortem: uso de IA", hoje um placeholder "Pendente —
depende da Etapa 8"). Esta é a **Etapa 8**, mas só a parte de Post-Mortem —
os outros itens do checklist da Etapa 8 no `ROADMAP.md` (revisão cruzada
entre integrantes, folha de rosto avulsa, busca por `% >>>` remanescente no
resto do documento) não fazem parte desta tarefa.

Leia primeiro: `postmortem.md` **inteiro** — é o log contínuo, preenchido
etapa a etapa, e a única fonte de conteúdo desta tarefa — e o esqueleto da
`\section{Post-Mortem}` no `main.tex`, que já define a estrutura mínima
exigida pelo enunciado: log dos prompts-chave, autoria (quem fez o quê, quem
decidiu o quê e por quê) e erros da IA com as respectivas correções. As três
têm que continuar identificáveis no resultado final, por mais que a seção
encolha.

**Antes de condensar: o log ainda está incompleto.** `postmortem.md` cobre
até a Etapa 6 no §3 (Prompt 6) e não tem nenhuma entrada sobre a Etapa 7
(slides) — nem no log de prompts, nem nos erros, nem nas lições. A Etapa 7
teve pelo menos dois episódios que pertencem ao log: (a) a primeira entrega
de slides foi verificada visualmente só por amostragem (~5-6 slides), o que
não pegou um problema sistêmico de espaçamento e fonte repetido por boa
parte do deck — o Daniel apontou isso depois de ver o PDF, e a segunda
rodada trocou o método para auditoria completa (as 31 páginas, uma a uma);
e (b) um bug real de estouro de rodapé nas duas tabelas do deck, achado e
corrigido antes de reportar ao Daniel. Acrescente essas entradas a
`postmortem.md` (um "Prompt 7" em §3, e o que couber em §4/§5, no mesmo
formato enxuto que já está lá) **antes** de escrever qualquer coisa no
`main.tex` ou no slide — senão a condensação desta etapa fica baseada num
log que já se sabe incompleto.

Duas coisas que o Daniel foi explícito sobre o que interessa aqui:

1. **A decisão que mais importa sobre o uso de IA foi a divisão inicial de
   responsabilidades** — quem ficou com quê, o `ROADMAP.md`, as decisões de
   estrutura do repositório. A partir daí, a maior parte do trabalho foi
   seguir o que já estava montado. Isso não é um detalhe a mais dentro de
   "Divisão de responsabilidades e autoria" — é o fio condutor da seção
   inteira, e deveria aparecer também em "Lições aprendidas", não só na
   tabela de autoria.
2. **A seção do relatório (e o slide) não são um espelho do `postmortem.md`.**
   Precisam ser bem mais curtos. Vale para as três partes:
   - **Erros da IA**: não transcreva as ~15 linhas da tabela de
     `postmortem.md` §4 uma a uma. Agrupe em **padrões** — o próprio §5 do
     `postmortem.md` já faz esse trabalho de análise (ex.: o erro mora na
     camada derivada, não no dado bruto; aceitar paráfrase de resumo em vez
     de ler a fonte primária; a mesma convenção que evita um erro do grupo
     também detecta erro do livro-texto) — use isso como base para um
     número pequeno de linhas na tabela `tab:erros_ia`, cada uma cobrindo
     vários casos, não um caso. Mesmo agrupado, resuma — não é para virar um
     parágrafo por padrão.
   - **Log de prompts-chave**: não precisa ser o texto literal dos prompts
     usados — o texto integral já está, à parte, em
     `pesquisa/prompts/prompt-etapa-N.md` e `prompt-conferencia*.md`, e o
     relatório pode remeter a eles para quem quiser a versão exata. Pode
     reescrever cada prompt de forma mais polida e concisa do que o
     original, contanto que objetivo, resposta obtida e uso que o grupo fez
     continuem fiéis ao que `postmortem.md` §3 já registra.
   - **Lições aprendidas**: mesma lógica — condensar as observações datadas
     de `postmortem.md` §5 em poucos parágrafos, não reproduzir cada uma.

Tarefa, nesta ordem:

1. Atualizar `postmortem.md` com a Etapa 7 (ver acima). Este passo vem antes
   de qualquer coisa no LaTeX ou no slide.
2. Preencher `\subsection{Divisão de responsabilidades e autoria}` — a
   tabela `tab:autoria` do `main.tex` só tem a linha do Daniel com conteúdo
   substancial em `postmortem.md` §1; as linhas de Hugo, Jeson, João e Pedro
   estão em branco lá também (e a tabela hoje só tem 4 linhas de dados para
   5 integrantes — ajustar a quantidade de linhas é decisão de formatação,
   não precisa perguntar). **Não invente contribuição para quem não está
   documentado**: se continuarem em branco no `postmortem.md` quando você
   chegar aqui, pare e peça ao Daniel (ou peça que ele repasse ao grupo)
   para preencher antes de escrever a tabela do relatório. Abra o texto
   desta subseção pela divisão inicial de papéis (ponto 1 acima) como o
   fato que organiza o resto, não como mais uma linha de tabela.
3. Preencher `\subsection{Decisões de projeto do grupo}` — as decisões que
   não foram delegadas à IA; `postmortem.md` §1 (linha do Daniel) e §2, mais
   `pesquisa/DECISOES.md`, já têm o conteúdo. É reunir a lista aqui sem
   repetir a justificativa inteira de cada uma — o `DECISOES.md` continua
   sendo a fonte citável para quem quiser o raciocínio completo.
4. Preencher `\subsection{Ferramentas de IA utilizadas}` — curto: qual
   ferramenta, para quê, em que regime (sessões novas sem contexto entre
   etapas, salvo onde `postmortem.md` registrar o contrário).
5. Preencher `\subsection{Log dos prompts-chave}` — um "Prompt N" por
   entrada de `postmortem.md` §3 (hoje 6, mais o novo do passo 1),
   condensado por prompt (ver ponto 2 acima). Pode manter a estrutura de
   `\begin{lstlisting}` para uma versão curta reescrita do prompt, ou trocar
   por prosa — decisão de formatação, não precisa perguntar.
6. Preencher `\subsection{Erros gerados pela IA e correções realizadas}` —
   tabela `tab:erros_ia`, por padrão agrupado (ver ponto 2 acima), não por
   caso individual.
7. Preencher `\subsection{Lições aprendidas}` — condensado, com a divisão de
   responsabilidades como fio condutor (ponto 1).
8. Escrever o slide "Post-mortem: uso de IA" em `slides/slides.md` (hoje um
   placeholder) com o mesmo padrão do resto do deck — limite de 15 segundos
   de leitura, uma ideia central, texto mínimo, negrito só no que importa. É
   o resumo do resumo: se só sobrar espaço para uma frase, é a divisão de
   responsabilidades inicial — o resto foi consequência dela. Se for
   genuinamente necessário mais de um slide para cobrir prompts + erros +
   autoria sem quebrar o limite de 15s, tudo bem — mas o padrão do resto do
   deck é evitar isso cortando conteúdo, não abrir exceção ao limite.

Método:
- Registrar a decisão de como agrupar os erros e como condensar os prompts
  em `pesquisa/rascunhos/etapa-8.md` — não é pedido de permissão, é
  documentação, como nas etapas anteriores.
- A única parada obrigatória é o ponto 2 (autoria de Hugo/Jeson/João/Pedro),
  se continuar em branco quando você chegar lá.
- Nenhum número ou achado técnico novo — esta seção é sobre o processo do
  grupo, não sobre o conteúdo das outras seções do relatório.
- Ao final, `npm run export` (dentro de `slides/`) para confirmar que o
  slide novo não quebra a exportação.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não
mude.
