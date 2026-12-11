# Prompt de abertura da Etapa 3

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem.

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T1`. As Etapas 1 e 2 estão
fechadas: as duas tabelas de dados estão coletadas, conferidas por uma sessão
independente e transcritas para o LaTeX. Agora é a **Etapa 3**.

Leia primeiro, nesta ordem: `ROADMAP.md` (o plano e os blocos da Etapa 3),
`PROPOSTA.md` (o enunciado), `pesquisa/README.md` (o que é cada arquivo da
pesquisa), `pesquisa/DECISOES.md` (convenções fechadas — as 0.13 a 0.17 são da
Etapa 2 e valem também para o texto) e `relatorio/main.tex` (o que já está
escrito, e as tabelas que esta seção vai referenciar).

Tarefa: escrever a seção **Fundamentos dos Sistemas de Armazenamento Físico
para SBD** — a Discussão 1 do enunciado. Os pontos `% >>>` no `main.tex`
marcam onde cada subseção entra.

Método, o mesmo das etapas anteriores:

- **Dois dos três livros da bibliografia estão na raiz do projeto:**
  `Database System Concepts, Seventh Edition.pdf` (Silberschatz, cap. 12
  *Physical Storage Systems*, a partir da p. 559) e
  `EN_Fundamentals_of_Database_Systems.pdf` (Elmasri & Navathe, cap. 16).
  **Garcia-Molina não está.** Não o cite enquanto eu não fornecer o arquivo —
  nem capítulo, nem página, nem paráfrase atribuída. Referência citada de
  memória é erro, e está na lista de erros a vigiar do `postmortem.md`.
- **Leia os capítulos antes de escrever.** Não escreva de cabeça e depois
  procure a página que confirma.
- Rascunho em `pesquisa/rascunhos/etapa-3.md`. **Nada entra no LaTeX antes do
  meu aceite.**
- Esta seção existe para **sustentar a Etapa 4**, não para resumir livro. Cada
  subseção termina apontando para um número das tabelas ou para uma decisão
  que o Gerente de Armazenamento toma. Parágrafo que não faz nem uma coisa nem
  outra sai.
- **Tamanho:** de três a quatro páginas no PDF, para as cinco subseções
  juntas. É teto, não cota — subseção que se resolve em dois parágrafos fica
  com dois.
- RAID é **curto e instrumental**: efeito na banda efetiva, penalidade de
  escrita e MTTF. Não enumere os níveis 0 a 6 — é enchimento e não fala do SBD.
- Ao fim de cada subseção, **pare e reporte**: o que escreveu, em que se
  apoiou, e o que precisa de decisão minha.
- Erro que você mesmo pegar vira linha no `postmortem.md` §4, em no máximo
  duas frases.

**Uma tarefa extra, e ela pode dar trabalho.** A seção **12.2 do Silberschatz
chama-se "Storage Interfaces"** e cobre o mesmo assunto da nossa Tabela 2, que
foi montada a partir dos órgãos normalizadores, sem consultar o livro. Leia
essa seção e **reporte qualquer divergência** entre o que ela afirma e o que a
Tabela 2 publica. Não corrija nada por conta própria: se o livro divergir da
norma, quero decidir caso a caso. Divergência encontrada é achado, não
problema — e é material para a Etapa 8.

Atenção a uma armadilha: quase tudo que você sabe de cabeça sobre disco, flash
e hierarquia de memória é anterior aos números deste trabalho. Onde o valor
que você ia escrever divergir do que está nas tabelas do relatório, **a tabela
vence** — ela tem fonte e data, e passou por conferência independente. O mesmo
vale para os livros: os dois são de 2016 e 2020, e várias grandezas das
tabelas são de 2026.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
