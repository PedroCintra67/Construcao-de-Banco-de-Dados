# Prompt de abertura da Etapa 2

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem (`postmortem.md` §3).

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T4`. As Etapas 0 e 1 estão
fechadas; agora é a **Etapa 2**.

Leia primeiro, nesta ordem: `ROADMAP.md` (o plano e os blocos 2a a 2e),
`PROPOSTA.md` (o enunciado), `DECISOES.md` (as dez convenções já fechadas) e
`pesquisa/GUIA.md` (regras de coleta, onde ficam as fontes oficiais e o registro
de fontes). `CLAUDE.md` tem as regras duras do repositório.

Tarefa: preencher as **Tabelas 3 e 5** de `pesquisa/tabelas.md` — características
e SLAs (Tabela 3) e camadas do Blob Storage (Tabela 5).

Método, o mesmo da Etapa 1:

- Coleta em Markdown. **Nada entra no LaTeX** antes do meu aceite. Quando
  entrar, acento é literal em UTF-8, não escape TeX — é a convenção do
  `main.tex` e do `ref.bib`. Não há distribuição TeX nesta máquina: o arquivo
  não compila aqui, a conferência é estática.
- Nenhum valor sem URL e data de acesso na mesma linha. Preço vem da página de
  preço oficial ou da calculadora; SLA e limite vêm da documentação. Blog não é
  fonte — no máximo pista para achar a fonte.
- Todo preço leva os três qualificadores: **região, camada/SKU e redundância**.
- Preencha o registro de fontes do `GUIA.md` **durante** a coleta.
- Ao fim de cada bloco (2a a 2e), **pare e reporte**: o que achou, o que não
  achou, e o que precisa de decisão minha.
- Erro que você mesmo pegar vira linha no `postmortem.md` §4, em no máximo duas
  frases.
- Não commite. Deixe staged.

Parte da 2b já foi coletada com fonte nas Etapas 0 e 1 — confira antes de
refazer: durabilidade por opção de redundância, SLA de leitura e escrita por
redundância (com o rebaixamento nas camadas frias), as quatro camadas do Blob,
retenção mínima de 30/90/180 dias e a incompatibilidade entre Archive e ZRS.

Atenção a uma armadilha: o preço por GB-mês do Blob cai em **faixas de volume**,
e os 3,5 PB caem inteiros na faixa mais alta. O número que a página exibe
primeiro é o da primeira faixa — usá-lo superestima a tabela inteira.

Uma observação, não uma instrução: ao consultar `azure.microsoft.com/pricing` na
Etapa 0, os valores voltaram como `$-`, porque a página monta os números por
JavaScript. Ache um caminho que devolva número de verdade e **me diga qual
usou**.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
