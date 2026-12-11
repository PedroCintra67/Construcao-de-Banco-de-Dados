# Etapa 6.2 — Rascunho das imagens

> Rascunho, não aprovado. Nada deste arquivo entra em `main.tex` antes do
> aceite do Daniel. Refere-se às duas candidatas aprovadas no Item 8 de
> `pesquisa/rascunhos/etapa-6-1.md`. Nenhuma decisão fechada foi reaberta.

## 0. Duas perguntas que vieram junto com o pedido

**"Pegar a imagem do livro (mesmo não sendo a recomendação) seria uma boa?"**

Não — e não por causa da regra sozinha, mas porque neste caso específico ela
nem faz falta: nem `\cite{silberschatz2020}` (p.~561) nem `\cite{elmasri2016}`
(p.~542) trazem a hierarquia como diagrama pronto — os dois descrevem em
texto corrido/lista. Não existe uma figura "limpa" para tirar print; para
ter um diagrama, alguém (nós ou quem tirasse o print) teria que desenhar um do
zero de qualquer forma. E se existisse, ainda assim seria uma ilustração
genérica da hierarquia clássica — não mostraria o achado específico deste
trabalho (os degraus de preço e os de tempo de acesso não caem nos mesmos
lugares). Uma imagem genérica decoraria o parágrafo, não o substituiria — falha
o próprio critério do Daniel. O comentário antigo no `main.tex` ("você pode
pedir para eu tirar print do livro...", linha ~340) é anterior à decisão do
Item 8 e já foi superado por ela; deixei-o como está porque a Etapa 6.1
decidiu manter comentários assim até a etapa final de revisão do LaTeX — só
registrando aqui que ele não reflete mais o plano atual.

**"Como pretendo encontrar/criar essas imagens? Uso o plugin de design?"**

Não, para estas duas — pelo motivo abaixo. Recomendo **não** usar o plugin de
design (Claude Design) aqui: as duas imagens são visualizações de dados que
têm que bater exatamente com números já publicados nas Tabelas atual_a,
atual_b e interfaces_b — nada pode ser novo. Uma ferramenta de design é para
desenhar à mão (arrastar forma, digitar rótulo); isso é ótimo para mockup e
pôster, mas aqui vira risco: um degrau da escada ou uma barra posicionados a
olho podem divergir da tabela sem que ninguém perceba, e toda vez que um
número da tabela mudar (o que já aconteceu nesta pesquisa mais de uma vez) a
imagem precisaria ser redesenhada à mão de novo. Optei por gerar as duas
programaticamente (script Python/matplotlib, abaixo) a partir dos mesmos
números das tabelas — o script *é* a prova de que a imagem bate com a tabela,
e uma tabela que mudar só exige rodar o script de novo.

## 1. Decisão de ferramenta e formato

**Atualizado em 09/09 — o Daniel achou a primeira versão (matplotlib) abaixo
do nível visual esperado.** Refiz a Imagem 1 como duas pirâmides no plugin de
design (Claude Design), a pedido dele, com um prompt que trava todo número
(dados abaixo) — ver a prévia em anexo e o canvas publicado. A Imagem 2
continua pendente: o Daniel disse que ainda vai gerá-la no mesmo plugin.

- **Imagem 1 (hierarquia de memória) — plugin de design, duas pirâmides.
  Fechada em 09/09.** Aprovada visualmente; ajustei a unidade de preço (seção
  2) e, depois, a escala das duas pirâmides: os degraus eram proporcionais a
  log(razão), o que ficou bom na pirâmide de preço mas "esquisito" na de
  tempo (o menor multiplicador, ×1.667, caía bem no ápice — já naturalmente
  estreito — e quase desaparecia). Troquei para degraus de altura igual nas
  duas (o `×valor` de cada degrau continua exato, só a geometria não carrega
  mais nenhuma leitura quantitativa própria).
- **Imagem 2 (utilização de interface) — o Daniel fez no plugin de design.
  Fechada em 09/09.** Conferi célula a célula contra o `main.tex` (seção 3) —
  os sete percentuais e as sete bandas batem exatamente com o que já está
  publicado, nenhum número novo. Visual bom: linha de referência em 100%
  clara, mesma paleta azul/laranja da pirâmide.
- **Tipografia — padronizada nas duas em 09/09, a pedido do Daniel.** A
  Imagem 2 tinha vindo em Source Serif 4 + Source Sans 3, diferente do IBM
  Plex Sans que eu tinha usado sozinho na pirâmide. Perguntei qual padronizar;
  o Daniel preferiu usar a mesma fonte dos slides (`sans: Lato`,
  `serif: EB Garamond`, pesos 300/400/700) em vez de eu inventar uma terceira
  família — amarra o visual do relatório ao dos slides, não só as duas
  imagens entre si. Apliquei nas duas: título em EB Garamond (negrito),
  rótulos/valores em Lato. Pesos 600 (nomes/rótulos) que eu tinha usado no
  Plex Sans viraram 700, já que a Lato dos slides só declara 300/400/700.
  Exportei as duas via Playwright (PNG 3x/PDF, sem número recalculado, só
  re-renderizado) e substituí os arquivos antigos em
  `relatorio/img/hierarquia-memoria.{pdf,png}` e
  `relatorio/img/utilizacao-interface.{pdf,png}` (esta última era ainda a
  versão matplotlib). Apaguei o script matplotlib antigo da Imagem 2
  (`img2_interfaces.py`) — obsoleto. As duas imagens estão fechadas quanto ao
  conteúdo e ao visual; falta só o aceite para editar o `main.tex` (seção 5).

Alternativas descartadas: **TikZ/pgfplots nativo** (integraria melhor a
tipografia, mas custa pacote/tempo de compilação e não parecia compensar
antes do pedido de redesenho; pode voltar à mesa se o export do canvas não
ficar bom o bastante). **Print/foto do livro** — descartado, ver seção 0 e o
Item 8.

Se aprovado, meta é rodar `latexmk` de novo com os dois `\includegraphics`
apontando para `relatorio/img/hierarquia-memoria.*` e
`relatorio/img/utilizacao-interface.*` (a primeira ainda precisa do export
definitivo do canvas; a segunda já está pronta em PDF/PNG nesta pasta) —
**nenhuma referenciada em `main.tex` ainda**.

---

## 2. Imagem 1 — Hierarquia de memória (duas escadas)

**Prévia:** `hierarquia-memoria.png` (anexada no chat) /
`relatorio/img/hierarquia-memoria.{pdf,png}`

**Dados usados (conferidos célula a célula contra `main.tex`):**

| Camada | Preço/KB (Tabela atual_b) | Preço/GB (só na imagem) | Tempo de acesso (Tabela atual_a) |
|---|---|---|---|
| Memória (RAM) | $2{,}7526\times10^{-5}$ | US$ 27,526 | 30 ns |
| SSD | $2{,}0000\times10^{-7}$ | US$ 0,20000 | 50 µs |
| Disco magnético | $5{,}9333\times10^{-8}$ | US$ 0,059333 | 10 ms |
| Fita magnética | $9{,}1667\times10^{-9}$ | US$ 0,0091667 | 10–80 s (faixa herdada) |

**Mudança de unidade (pedido do Daniel, 09/09):** o preço/KB lia esquisito na
imagem (potências de $10^{-5}$ a $10^{-9}$ não dizem nada de cabeça). Troquei
o rótulo da pirâmide da esquerda para preço/GB — é a mesma célula da
Tabela~atual_b, só multiplicada por $10^{6}$ (1 GB = $10^{6}$ KB, na mesma
convenção decimal da Decisão 0.3). Não é número novo e não reabre a Decisão
0.3: aquela decisão fixa o que "1 KB" significa (1.000 bytes, não 1.024) para
a **tabela**; qual unidade a **imagem** exibe é só apresentação, e a razão
entre as células não muda (ainda ×138/×3,4/×6,5). A coluna do `main.tex`
continua em preço/KB, como o enunciado pede — só a imagem mudou. Já
republiquei a pirâmide da esquerda com os rótulos em US$/GB.

Múltiplos calculados a partir dessas mesmas células (não é número novo, é a
razão entre duas células já publicadas):
- Preço/KB: RAM→SSD = 137,6× (arred. 138×); SSD→Disco = 3,37× (arred. 3,4×);
  Disco→Fita = 6,47× (arred. 6,5×). Bate com o texto atual.
- Tempo de acesso: RAM→SSD = 1.666,7× (arred. 1.667×); SSD→Disco = 200×;
  Disco→Fita = 1.000× a 8.000× (por causa da faixa herdada de 10–80 s). Bate
  com o texto atual.

**Texto que a imagem substitui** (subseção "Hierarquia de memória", logo após
o comentário `% >>> IMAGEM`):

> *Antes (fica cortado):*
> "As tabelas deste trabalho acrescentam uma camada a essa figura: a escada
> continua ordenada, mas os degraus mudaram de tamanho, e mudaram de forma
> desigual. Pela coluna preço/kilobyte da Tabela atual_b, o salto da memória
> para o SSD é de cerca de 138 vezes, ao passo que do SSD para o disco
> magnético é de 3,4 vezes e do disco para a fita, de 6,5. Pela coluna de
> tempo de acesso da Tabela atual_a, os degraus ficam em outros lugares:
> 1.667 vezes da memória ao SSD, 200 vezes do SSD ao disco e de mil a oito
> mil vezes do disco à fita."
>
> *Depois (proposto):*
> "As tabelas deste trabalho acrescentam uma camada a essa figura: a escada
> continua ordenada, mas os degraus mudaram de tamanho, e mudaram de forma
> desigual (Figura~\ref{fig:hierarquia})."
> `[IMAGEM]`

O parágrafo seguinte ("As duas hierarquias não têm os degraus nos mesmos
lugares...") eu **não** cortaria — ele carrega um argumento que a imagem não
cobre (a comparação 2014×2026 do custo de trocar latência de disco por SSD,
9,6× caindo para 3,4×, com dados da Tabela 16.1 original e da Tabela
variacao, não das tabelas atuais). Cortá-lo perderia esse ponto. Isto é uma
proposta, não uma decisão — o Daniel pode preferir reduzir mais.

---

## 3. Imagem 2 — Utilização da interface por geração (disco e SSD)

**Prévia:** `utilizacao-interface.png` (anexada no chat) /
`relatorio/img/utilizacao-interface.{pdf,png}`

**Dados usados:**

| Geração (disco) | Banda pós-cod. (interfaces_b) | Utilização (275 MB/s reais, atual_b) |
|---|---|---|
| SATA 1.0 (2003) | 150 MB/s | 183,3% |
| SATA 2.0/SAS-1 (2004) | 300 MB/s | 91,7% |
| SATA 3.0/SAS-2 (2009) | 600 MB/s | 45,8% |
| SAS-3 (2014) | 1.200 MB/s | 22,9% |

| Geração (SSD) | Banda pós-cod. ×4 pistas (interfaces_b) | Utilização (14.700 MB/s reais, atual_b) |
|---|---|---|
| PCIe 3.0 (2010) | 3.938,4 MB/s | 373,3% |
| PCIe 4.0 (2017) | 7.876,8 MB/s | 186,6% |
| PCIe 5.0 (2019) | 15.754,0 MB/s | 93,3% |

Todos os seis (183,3/91,7/45,8/22,9 e 373,3/186,6/93,3) reproduzem exatamente
os percentuais já escritos no `main.tex` — conferido dividindo célula por
célula, nenhum recalculado de outra forma.

**Texto que a imagem substitui:**

> *Antes (fica cortado):*
> "A mesma mídia, contra toda a família de interfaces que já existiu para
> ela, atravessa a fronteira interface/mídia várias vezes. A Tabela
> interfaces_b publica quatro gerações de barramento local para disco: SATA
> 1.0 (150 MB/s), SATA 2.0/SAS-1 (300 MB/s), SATA 3.0/SAS-2 (600 MB/s) e
> SAS-3 (1.200 MB/s), todas já depois da codificação de linha. Contra os 275
> MB/s reais do disco adotado (Tabela atual_b), a utilização vai de 183,3%
> no SATA 1.0 — a interface entrega menos do que a mídia poderia sustentar;
> é ela quem limita — a 22,9% no SAS-3, onde a interface sobra quase
> inteira. A mesma conta no SSD, contra as três gerações de PCIe×4 (984,6,
> 1.969,2 e 3.938,5 MB/s por pista, Tabela interfaces_b, vezes quatro
> pistas): 373,3% no PCIe 3.0, 186,6% no PCIe 4.0, e só no PCIe 5.0 — a
> geração que este trabalho efetivamente adotou — a mídia se aproxima do
> teto (93,3%, já publicado)."
>
> *Depois (proposto):*
> "A mesma mídia, contra toda a família de interfaces que já existiu para
> ela, atravessa a fronteira interface/mídia várias vezes — e o resultado
> não é parecido de uma geração para a outra (Figura~\ref{fig:interfaces})."
> `[IMAGEM]`

O parágrafo seguinte ("O gargalo não é uma propriedade do disco ou do SSD...")
eu manteria — é a conclusão argumentativa (o gargalo é do par
dispositivo-interface, não do dispositivo isolado), não uma repetição de
números. Ele cita de novo 91,7% e 93,3%, que já aparecem na imagem; posso
cortar essas duas ocorrências pontuais se o Daniel achar redundante, mas
deixei como está por ora — são a evidência da frase, não enumeração solta.

---

## 4. Fora do escopo desta etapa — pedido novo do Daniel

Durante esta conversa o Daniel pediu também "imagens dos principais
dispositivos" (SSD, HD, pendrive, fita — não precisam ser os mesmos produtos
das tabelas, só uma referência visual). Isso **não é** uma das duas
candidatas aprovadas no Item 8 — é um pedido novo, então não produzi nada
ainda. Duas perguntas antes de buscar:

1. **Relatório ou slides?** No relatório vale o critério de sempre — imagem
   substitui texto explicativo, não decora ao lado dele — e uma foto
   genérica de "aqui está um SSD" não substitui nenhum trecho de prosa
   específico; arriscaria falhar o mesmo critério que descartou a foto do
   livro. Nos slides (Etapa 7) esse critério não vale da mesma forma —
   imagem ilustrativa é normal ali, e provavelmente é o lugar certo para
   isto.
2. **De onde tirar?** Não usaria print do datasheet nem foto de banco de
   imagens comercial sem licença clara. Proposta: fotos com licença aberta
   (Wikimedia Commons costuma ter boas fotos de HD aberto, placa de SSD,
   pendrive, cartucho LTO) ou material de imprensa do próprio fabricante
   citado nas tabelas (Seagate, Samsung), creditado. Também não é tarefa
   para o plugin de design — ele gera mockup/ilustração original, não busca
   foto real de produto existente.

Aguardando decisão do Daniel nos dois pontos antes de buscar.

---

## 5. O que falta para o aceite

- [x] Imagem 1 fechada (plugin de design, degraus de altura igual) e o
      arquivo já está em `relatorio/img/hierarquia-memoria.{pdf,png}`.
- [x] Imagem 2 fechada (plugin de design, dados conferidos contra `main.tex`)
      e o arquivo já está em `relatorio/img/utilizacao-interface.{pdf,png}`.
- [x] Tipografia padronizada nas duas (EB Garamond + Lato, fonte dos slides).
- [x] Daniel deu o aceite ("pode continuar") em 09/09. Inseridos os dois
      `\includegraphics` (`img/hierarquia-memoria.pdf` em
      `\label{fig:hierarquia}`, `img/utilizacao-interface.pdf` em
      `\label{fig:interfaces}`), com legenda própria em cada
      `\begin{figure}[H]`, no exato lugar dos dois marcadores
      `% >>> IMAGEM (Etapa 6.2)` (que foram removidos, seu trabalho estava
      feito). Cortado o texto conforme o "depois" proposto nas seções 2 e 3
      — nada além disso; o parágrafo seguinte de cada imagem (a comparação
      2014×2026 na hierarquia; a conclusão do gargalo dispositivo-interface
      na interface) ficou intacto, como planejado. Edição feita por
      substituição de string exata com backup prévio
      (`/tmp/main.tex.bak_preimg_final` no ambiente do device, fora do
      repositório).
- [x] Recompilação tentada: `latexmk -pdf` falha neste sandbox no mesmo
      ponto pré-existente de sempre (`! Package babel Error: Unknown option
      'portuguese'` — falta `hyph-pt.tex` no TeX deste ambiente), não
      relacionado às minhas edições. Conferi que chaves e
      `\begin{figure}`/`\end{figure}` batem (2/2, 1266/1266) e que o log não
      mostra nenhum erro novo além desse já conhecido. Não deu pra confirmar
      contagem de páginas/overfull/underfull por causa disso — precisa
      compilar no seu ambiente pra ter esse número oficial.
- [x] Fundo das duas imagens trocado de "off-white" (`#fbfbf9` / `#faf8f3`,
      cor padrão do canvas de design) para branco puro (`#ffffff`), a pedido
      do Daniel, pra não deixar uma faixa/tingimento visível ao redor da
      figura quando renderizada no LaTeX. Ajustado tanto o `background`
      quanto o `<rect>` de fundo do SVG (imagem 1) e o `background` do `div`
      raiz (imagem 2); na imagem 1 também troquei o `stroke="#fbfbf9"` das
      divisórias entre os degraus das pirâmides para `#ffffff` (esse traço
      existe só pra separar visualmente os degraus e precisa casar com o
      fundo). Nenhum dado ou rótulo mudou. Re-seedado, `--check` ok,
      republicado nos mesmos dois artifacts de sempre, reexportado
      PNG/PDF via Playwright (o quirk de PDF de 2 páginas em branco apareceu
      de novo só na imagem 1, corrigido com o mesmo trim de sempre) e
      substituído em `relatorio/img/hierarquia-memoria.{pdf,png}` e
      `relatorio/img/utilizacao-interface.{pdf,png}`.
- [ ] Daniel decide relatório vs. slides (e licença) para as fotos de
      dispositivo da seção 4 (fora do escopo desta etapa, ver seção 4).
