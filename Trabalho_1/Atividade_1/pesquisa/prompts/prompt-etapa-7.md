# Prompt de abertura da Etapa 7

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem.

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T1`. O relatório
(`relatorio/main.tex`) está fechado até a Etapa 6.2 (as duas imagens já
inseridas, compilação conferida por `tectonic`). Agora é a **Etapa 7**, que
deriva os slides do relatório pronto — não é escrito em paralelo, e nenhum
número, achado ou conclusão pode aparecer aqui que não esteja já no
`main.tex`.

Leia primeiro: `ROADMAP.md` (seção "Etapa 7"), `pesquisa/DECISOES.md`
(nenhuma decisão se reabre) e o próprio `relatorio/main.tex` — é a única
fonte de conteúdo (Introdução, Conclusão, as quatro tabelas, achados de
"Considerações e dúvidas em aberto"). Já existe um esqueleto em
`slides/slides.md` (Slidev, tema academic, 19 slides estruturais, fontes já
definidas — EB Garamond/Lato/Fira Code, pesos 300/400/700, os mesmos das
duas imagens da Etapa 6.2) — mas essa estrutura de 19 slides **não é uma
decisão fechada**. Foi rascunhada bem antes de o relatório existir, sem
conteúdo final para testar contra. Use como ponto de partida, não como
contrato: decidir se essa estrutura ainda serve para o relatório pronto —
se sobra slide, se falta, se a ordem ainda faz sentido — é parte legítima
desta etapa. Só registre a decisão (o que manteve, o que mudou e por quê)
no rascunho — não precisa perguntar antes de ajustar a estrutura, perguntar
é só para as decisões de conteúdo apontadas abaixo.

Duas restrições do Daniel para esta etapa, 09/09:

1. **Fotos de dispositivo (SSD/HD/pendrive/fita) ficam de fora.** Pedido
   novo, discutido no rascunho da Etapa 6.2 (seção 4) mas adiado — não
   buscar, não incluir, não repropor agora.
2. **Cada slide precisa ser lido e compreendido pela plateia em no máximo
   15 segundos.** Isto domina toda escolha de conteúdo — é mais apertado
   que "resumido": uma ideia por slide, texto mínimo (fragmento em vez de
   frase completa sempre que o fragmento já comunica), e **o ponto central
   do slide visualmente óbvio antes de qualquer leitura atenta** — negrito
   ou destaque de cor no número/conclusão que importa, não no texto
   inteiro. Se o conteúdo não cabe no limite, a resposta é cortar
   conteúdo ou reestruturar o slide/a sequência (o esqueleto está aberto,
   ver acima) — nunca alargar o limite.

Tarefa, nesta ordem:

1. Comparar o esqueleto de 19 slides contra o relatório pronto — a
   estrutura ainda cobre o que o `main.tex` conta, na ordem que faz
   sentido pra quem assiste, dentro do limite de 15 segundos por slide?
   Ajustar (remover, juntar, adicionar, reordenar slide) o que for preciso
   e registrar a decisão no rascunho antes de preencher conteúdo — não é
   pedido de permissão, é documentação.
2. Preencher os slides de conteúdo (todo "Título do slide" e as duas
   tabelas) com material do `main.tex`, sob o limite de 15 segundos por
   slide e usando negrito para deixar óbvio o ponto de cada um.
3. Reduzir cada tabela ao recorte que se lê a distância — a tabela
   completa (Tabela 16.1 e Tabela de interfaces) já está no PDF do
   relatório, não precisa se repetir aqui. Os comentários deixados no
   esqueleto sugerem 4–5 colunas e 6–8 interfaces; apertar mais se o
   limite de 15 segundos pedir.
4. Escrever a nota de apresentador (comentário HTML no fim de cada slide
   de conteúdo) — **curta por definição**: um lembrete do que falar,
   não um texto para ler em voz alta durante a apresentação. É a cola que
   o Daniel e o grupo olham de relance no palco, não um roteiro.
5. Folha de rosto (primeiro slide): os nomes já estão certos, mas o DRE de
   Hugo, Jeson, João e Pedro ainda é placeholder (`000000000`) — não
   inventar; parar e pedir os números reais ao Daniel.
6. Ao final, `npm run export` (dentro de `slides/`) e confirmar que gerou
   sem erro.

Método:
- Cada slide de conteúdo preenchido é uma parada: mostrar o texto do slide
  e a nota de apresentador juntos antes de passar para o próximo — mais
  fácil corrigir um de cada vez do que desfazer o pacote inteiro no fim.
- Nenhuma bibliografia nova, nenhum número calculado que não esteja já
  publicado nas tabelas do relatório.
- Rascunho e decisões desta etapa em `pesquisa/rascunhos/etapa-7.md`.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não
mude.
