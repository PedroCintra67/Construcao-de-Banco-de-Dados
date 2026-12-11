# Prompt de abertura da Etapa 6.2

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem.

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T1`. A Etapa 6.1 fechou:
`relatorio/main.tex` passou por seis passes de revisão de forma (não de
conteúdo) e ganhou uma lista de siglas antes do Resumo. Agora é a
**Etapa 6.2**, que produz as duas imagens que a Etapa 6.1 propôs e o Daniel
já aprovou (Item 8) — nenhuma foi construída ainda.

Leia primeiro: `ROADMAP.md` (seção "Etapa 6.2"), `pesquisa/DECISOES.md`
(nenhuma decisão se reabre) e `pesquisa/rascunhos/etapa-6-1.md` (seção
"Item 8 — Propor imagens"), que já define fonte, conteúdo e o trecho de
prosa que cada imagem substitui.

Tarefa: as duas imagens, nesta ordem — o lugar de cada uma já está marcado
no `main.tex` com um comentário `% >>> IMAGEM (Etapa 6.2)`:

1. **Hierarquia de memória** — duas escadas lado a lado (preço/KB e tempo
   de acesso), mostrando o descompasso de degraus entre as duas ordens.
   Dados já publicados nas Tabelas atual_a/atual_b — não copiar figura do
   livro.
2. **Utilização da interface por geração** — gráfico de barras, disco e
   SSD, com a linha de 100% marcada. Dados já publicados nas Tabelas
   atual_b e interfaces_b.

Método:
- Isto é conteúdo novo (imagem), mas nenhum número pode ser novo: tudo que
  aparecer nela tem que já estar publicado nas tabelas deste trabalho.
- Cada imagem substitui o trecho de prosa indicado no rascunho — cortar
  esse trecho (ou reduzi-lo a uma frase de transição) é parte da tarefa,
  não opcional. Comparar antes/depois de cortar: a régua é a mesma do
  critério do Daniel — imagem substitui texto, não decora ao lado dele.
- Rascunho, decisão de formato (ferramenta, PNG/SVG/TikZ) e prévia de cada
  imagem em `pesquisa/rascunhos/etapa-6-2.md`. Nada entra no `main.tex`
  antes do aceite do Daniel.
- Ao fim, recompilar e reportar: erros, referências indefinidas,
  overfull/underfull, contagem de páginas — mesmo protocolo da Etapa 6.1.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não
mude.
