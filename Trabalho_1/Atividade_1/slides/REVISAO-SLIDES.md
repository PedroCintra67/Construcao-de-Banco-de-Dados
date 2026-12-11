# Revisão dos slides — sugestões e recomendações

> Base: `slides/slides.md` (33 slides, export de 12/09), `relatorio/main.tex`, `PROPOSTA.md`.
> Três eixos: (A) o que os slides deixam de dizer, (B) condensação 33 → 22, (C) padrão visual.
>
> **Status.** A seção C está **aplicada** em `slides.md` e `style.css` (12/09), exceto
> C4 (títulos em afirmação — o grupo preferiu manter os genéricos) e C9 (depende da
> decisão de B0). As seções A e B seguem pendentes.

---

## A. Conteúdo: o que falta nos slides (e o enunciado pede)

### A1. A Tabela 16.1 do slide 18 não mostra as modificações que o enunciado pediu
O enunciado da Discussão 2 pede quatro coisas: (a) trocar cada tipo por um **produto
comercialmente disponível hoje**, (b) atualizar capacidade e preço, (c) **dividir a banda
em leitura e escrita**, (d) acrescentar **preço/kilobyte**.

O slide mostra Tipo | Capacidade | Tempo de acesso | Preço/GB. Falta a coluna de produto
— que é o núcleo de (a) — e a banda segregada (c). O relatório tem tudo (`tab:atual_a` e
`tab:atual_b`); hoje o nome do produto está só na nota de apresentador ("está no Apêndice A").

**Recomendação.** Colunas: `Tipo | Produto (2026) | Capacidade | Banda L / E | Preço/GB`.
O tempo de acesso sai para uma nota — ele é um *achado* e já tem slide próprio.
Cabe: a tabela está a 0,76em e sobra ~1/3 da altura do slide. Acrescentar em
`citation-inline`: "preço/GB = preço/KB × 10⁶ — conversão exata, mesma base decimal",
para deixar visível que (d) foi atendido.

### A2. A tabela de interfaces (slide 23) omite dois atributos mínimos exigidos
O enunciado lista: serial ou paralela, latência, taxa máxima, **portabilidade**, distância.
O slide traz Camada | Taxa pós-cod. | Latência | Alcance. Faltam **serial/paralela** e
**portabilidade** — e portabilidade é justamente a contribuição mais interessante do grupo
(derivada de dois fatos de norma: prever troca a quente e prever conector externo).

**Recomendação.** Sete colunas, cortando "Alcance" para uma expressão curta
(`1 m`, `10 m`, `10 km óptica`, `roteável em IP`):
`Interface | Camada | Ser/Par | Taxa pós-cod. | Latência | Portab. | Alcance`.

### A3. Falta um slide de método e delimitação
Os slides afirmam +7,3%, −76,4%, 138×, 30,3 h sem nunca dizer de onde vêm nem o que
limitam. O relatório é escrupuloso nisso (§2.1): 7 produtos e 31 linhas, **amostra
documentada e não censo**, coleta em 05–07/09/2026, USD varejo EUA, GB = 10⁹, RAM
convertida de base 2, regra do "melhor preço da linha", leitor de mídia como custo fixo
fora da razão, CPI-U fator 1,4105.

É o que uma banca cobra e é o que blinda todos os números seguintes.
**Recomendação.** Um slide compacto depois do Roteiro, quatro blocos:
`Fonte` / `Unidades` / `Regra do preço` / `Comparação com 2014`. Custa 1 slide e paga por 10.

### A4. O choque de oferta está fora dos slides — e é o contra-argumento mais provável
"A tabela é uma fotografia tirada durante um choque de oferta": WD esgotada de HDD para
2026, disco +46% desde set/2025, DDR5 32 GB de ~US$100 para ~US$400, e o melhor dado de
todos — **88% de diferença entre o maior e o menor preço do mesmo código de produto** de
disco. Hoje isso é só nota de apresentador.

Se o achado central é "a RAM subiu", o slide precisa dizer por quê e com que ressalva, ou a
primeira pergunta derruba o achado. A defesa já está pronta no relatório: com memória de
consumo dos dois lados a alta real é de **25,4%**, ainda maior.

**Recomendação.** Um bloco "Ressalva" ao lado dos quatro percentuais no slide de preços.

### A5. A conclusão tem 4 blocos, mas o relatório conclui 5 — e falta a Discussão 3 inteira
A quinta conclusão do relatório é: *nenhuma interface é melhor que outra fora do contexto
que a define — camada, taxa pós-codificação, e o que se sacrifica*. O slide 29 não a tem.
Um deck que responde três discussões obrigatórias não pode fechar sem a terceira.

**Recomendação.** 5 blocos (grid 3+2, ou 4 + um destaque largo).

### A6. Nenhum exemplo concreto de erro da IA
O enunciado exige, item (iii), "quais foram os erros gerados e qual o acerto feito". O slide
31 dá contagens (7 sessões, 17 erros, amostragem → auditoria) e **nenhum caso**.

**Recomendação.** Trocar um dos quatro blocos por um erro nomeado + a correção. Melhor
candidato: o que motivou abandonar a amostragem ("deixou passar um problema no primeiro
deck de slides") — dito com o quê exatamente era.

### A7. "Taxa pós-cod." aparece na tabela sem nunca ser explicada
E a explicação é um dos melhores números do trabalho: 8b/10b = **20%** de imposto no
SATA/SAS, 128b/132b = **3%** no USB, 128b/130b = **1,5%** no PCIe — treze vezes menos de uma
ponta à outra da tabela. Mais o motivo de existirem duas colunas: a SATA-IO publica
*depois* da codificação, o USB-IF publica *antes*, e o Silberschatz mistura as duas
convenções na mesma frase (p. 562).

Hoje o slide 24 resume isso como "bases diferentes", que não ensina nada.
**Recomendação.** Três linhas para essa progressão no bloco `Taxa` do slide fundido 24+25.

### A8. Duas coisas pequenas que valem meio slide cada
- **eSATA × SATA:** mesma eletrônica, mesmo protocolo, mesmas taxas; **5.000 ciclos de
  inserção contra 50**. Cinquenta ciclos são, sozinhos, prova de que aquele conector não foi
  projetado para ser removido. É a prova mais curta de que a tabela do enunciado reúne
  coisas de naturezas diferentes.
- **Nuvem:** dezenas a centenas de ms — o piso já é 2,5× o t_S do disco. Ao lado dos 0,6 µs
  da InfiniBand, são **quatro ordens de grandeza dentro da mesma categoria "rede"**. Isso
  transforma o slide 26 de curiosidade sobre InfiniBand em "local × rede é decisão de
  arquitetura, não de tipo de mídia".

### A9. Inconsistência numérica no slide 6
O slide diz "varredura passou de 11,1 h para **30,3 h** (×2,7)". O relatório faz essa mesma
comparação como 11,1 h → **31,2 h** (×2,8), com o disco de 32 TB a 285 MB/s (§5.5); os
30,3 h vêm do *outro* cálculo, do disco de 30 TB a 275 MB/s (§4.4 e §4.6). Os dois valores
existem, mas o slide emparelha o "antes" de um com o "depois" do outro.

**Recomendação.** Usar 11,1 h → 31,2 h (×2,8) no slide 6, e manter 30,3 h só onde o assunto
é RAID/restauração — que é a base do MTTR e dos 20,8 h da fita.

### A10. Rótulo da linha InfiniBand (slide 23)
A linha se chama "InfiniBand (HDR)" mas a latência "5 a <0,6 µs" é a faixa da família
inteira (SDR → HDR), e os 12.500 MB/s/pista são o teto da família.
**Recomendação.** Chamar de "InfiniBand", como no relatório, ou escrever "<0,6 µs (HDR)".

---

## B. Condensação: 33 → 22 slides

Diagnóstico: em todos os slides `default` sobra cerca de **35% da altura**. Altura livre não
é respiro — é slide a mais. E os cinco divisores de seção são 15% do deck sem carregar
informação nenhuma.

### B0. Os cinco divisores: cortar, e devolver a orientação em outro lugar
Eles existem para dizer "entramos na parte 3". Fazem isso por três segundos e desaparecem —
quem se perdeu *no meio* da seção 3 não tem a quem recorrer. É exatamente o problema de
"os slides guiarem o espectador".

**Recomendação:**
- Cortar os 5 divisores (−5).
- **Localizador permanente** no topo de cada slide de conteúdo: `3 · Tabela 16.1 atualizada`,
  ~0,7rem, cinza, acima do H1. Custo zero de espaço; resolve a orientação *durante* a seção.
- Manter o Roteiro (redesenhado, B1) como único mapa.

**Variante conservadora,** se o grupo quiser respiro nas viradas grandes: manter só 2
divisores (Tabela 16.1 e Interfaces) e transformá-los no Roteiro com o item corrente
destacado — o divisor passa a mostrar *onde você está*, não só a anunciar. (−3)

### B1. Roteiro (slide 2): tirar o mermaid
Cinco caixas ligadas por flechas não dizem nada que "1, 2, 3, 4, 5" não diga, e renderiza
com fonte menor que a legenda do slide. Pior: o roteiro tem 5 itens, o enunciado tem 3
discussões, e o slide não faz a ponte.

**Recomendação.** Cinco colunas numeradas (grid de 5), número grande em `--c-navy`, título,
e — a parte que falta — a qual discussão cada uma responde:
`1 Fundamentos + 2 Impacto → Discussão 1` · `3 Tabela 16.1 → Discussão 2` ·
`4 Interfaces → Discussão 3` · `5 Conclusões`.
Manter os blocos Dado / Conta / Achado, que são bons. Dá ao professor, no slide 2, a
confirmação de que as três discussões estão cobertas.

### B2. Fundir 5 + 19 (RAM / preço por GB) — −1
O "+7,3%" aparece em quatro slides (4, 5, 14, 19) e dois deles dizem a mesma coisa: 5
("RAM: a única que não ficou mais barata") e 19 ("Preço por GB: três caem, uma sobe") são o
mesmo achado com a mesma tabela por trás. Um slide: quatro percentuais em `four-cols cases`,
a citação do Elmasri no `takeaway`, e a ressalva do choque de oferta (A4) + a regra do melhor
caso em `citation-inline`. O slide 14 (buffer pool) **fica** — ele é a consequência.

### B3. Fundir 7 + 11 → "A mesma palavra, quatro camadas" — −1
É como o próprio relatório abre §4.1: "a mesma palavra nomeia unidades de tamanho diferente
em quatro camadas, e só a primeira é decidida por software do banco". Isso é uma tabela, não
um fluxo:

| Camada | Unidade | Tamanho | Quem decide | O SGBD vê? |
|---|---|---|---|---|
| SGBD | página | 4–8 KB | o DBA, na criação | sim |
| SO | bloco | — | o SO | parcial |
| Disco | setor físico | 4.096 B (512e) | o fabricante | **não** |
| SSD / NAND | página / bloco de apagamento | ~4 KB / 64–256× | ninguém publica | **não** |

Com o takeaway já escrito ("o custo do desalinhamento é pago dentro do disco e é invisível
para o SGBD"). Mata o pior mermaid e é mais forte que qualquer um dos dois slides isolados.

### B4. Fundir 12 + 20 → "O dado que deixou de existir" — −1
Mesmo achado em duas seções: um pelo lado da tabela, outro pelo lado do otimizador. Duas
colunas — *o que a Tabela 16.1 pedia* / *o vocabulário que a substituiu* — e embaixo a
consequência: `f* = t_T/(t_S + t_T)`, janela 1,5–4× mais larga no SSD, e **o PostgreSQL
assumindo leitura aleatória a 1/10 do custo real**. Esse último detalhe (hoje só no
relatório) mostra que sistemas reais já corrigem o modelo à mão — vale o espaço.

### B5. Fundir 8 + 16 → "RAID: a janela de exposição triplicou" — −1
Os dois usam o mesmo 30,3 h e são o mesmo assunto: o que acontece quando algo se perde. E a
frase fica melhor junta — o MTTF do conjunto cai a 1/3 **e** restaurar da fita (20,8 h) é
mais rápido que reconstruir o arranjo (30,3 h). Mover o slide fundido para §2 (Impacto):
é decisão, não fundamento.

### B6. Fundir 24 + 25 → "Três decisões, não uma escala" — −1
O 24 é a moldura e o 25 é a prova dela; separados, um fica abstrato e o outro fica sem
moldura. Os três blocos (Camada / Taxa / Sacrifício) no topo, e abaixo o par SAS × PCIe em
`two-cols evidence`, reduzido a duas linhas cada. Encaixar aqui a progressão de codificação
de A7 no bloco `Taxa`.

### B7. Fundir 9 + 21 → "Fita e óptico: preço, retenção e ponto de equilíbrio" — −1
Mantém a tabela de três mídias (que é boa), acrescenta o break-even (12 cartuchos ≈ 360 TB;
drive a 64× o cartucho) como dois `stat` ao lado, e mata o terceiro mermaid — que é um
encadeamento de argumento, não um fluxo de processo. Acrescentar o **WORM** em uma linha: num
BD-R a imutabilidade é do hardware da mídia, não de permissão de SO ou de SGBD — nem um
administrador comprometido reescreve um bloco já gravado. É o argumento mais forte desse
slide e hoje não está nele.

### B8. Fundir 30 + 32 → "Como trabalhamos" — −1
A árvore de diretórios pode encolher à metade (o que importa é `pesquisa/` ter subpastas por
responsabilidade) e a tabela dos cinco integrantes cabe ao lado. A alternativa cogitada
(Issues do GitHub) vira uma linha de `citation-inline`. O slide 31 (post-mortem) fica
separado — é o que o enunciado cobra, e é onde entra A6.

### B9. Slide final
"Obrigado / Perguntas?" em branco é o slide que fica **mais tempo na tela** em toda a
apresentação — justamente durante as perguntas. Manter o "Obrigado" grande, e abaixo as
cinco conclusões em uma linha cada, bem pequenas. Durante o Q&A o grupo responde apontando.

### Ordem proposta (22 slides, equilíbrio 4-4-3-4-4)

| # | Slide | Origem |
|---|---|---|
| 1 | Capa | 1 |
| 2 | Roteiro (5 numeradas + mapa das 3 discussões) | 2, redesenhado (B1) |
| 3 | **Método e delimitações** | novo (A3) |
| 4 | Os degraus não andaram juntos (hierarquia, fig + stats) | 4 (C2, C4) |
| 5 | A mesma palavra, quatro camadas | 7 + 11 (B3) |
| 6 | Disco: latência parada, varredura triplicou | 6 (número corrigido, A9) |
| 7 | Fita e óptico: preço, retenção, ponto de equilíbrio | 9 + 21 (B7) |
| 8 | Escrita em flash: o custo que fica pra depois | 13 |
| 9 | Buffer pool ficou mais caro que nunca | 14 |
| 10 | O gargalo é do par, não do dispositivo (fig + stats) | 15 (C2) |
| 11 | RAID: a janela de exposição triplicou | 8 + 16 (B5) |
| 12 | Tabela 16.1 — 2026 (com produto e banda L/E) | 18 (A1) |
| 13 | Preço por GB: três caem, uma sobe (+ ressalva) | 5 + 19 (B2, A4) |
| 14 | O dado que deixou de existir | 12 + 20 (B4) |
| 15 | Tabela comparativa de interfaces (7 colunas) | 23 (A2) |
| 16 | Três decisões, não uma escala | 24 + 25 (B6, A7) |
| 17 | Latência: o único eixo que não é barganha | 26 + nuvem (A8) |
| 18 | Erros que a checagem encontrou nos livros-texto | 27 |
| 19 | Conclusões (5 blocos) | 29 (A5, C7) |
| 20 | Como trabalhamos | 30 + 32 (B8) |
| 21 | Post-mortem: uso de IA (com um erro concreto) | 31 (A6) |
| 22 | Obrigado + as 5 conclusões em miniatura | 33 (B9) |

**Não fundir:** 4, 13, 14, 15, 18, 23, 26, 27, 29, 31. São dez slides que carregam um
argumento cada e não têm par natural.

---

## C. Padrão visual: onde vale e onde não vale

### C1. Os três mermaid: nenhum dos três vale
Um flowchart se paga quando há ramificação, ciclo ou ordem não óbvia.
- **Slide 2** é uma lista ordenada desenhada em caixas.
- **Slide 21** é um encadeamento de argumento em linha reta — quatro caixas, zero decisão.
- **Slide 7** é o único com ramificação de verdade (FTL → página / bloco), mas o que importa
  ali não é o caminho: é a **razão entre dois tamanhos**, que a tabela mostra e o diagrama
  esconde.

Nos três, o mermaid também quebra o padrão tipográfico: caixas lilás do tema default, sem
nenhuma cor do `:root`, e fonte menor que qualquer outro texto do deck.

**Recomendação: zero mermaid.** Nenhum precisa de substituto gráfico — dois viram grid de
blocos (B1, B7) e um vira tabela (B3).

### C2. Os dois gráficos (4 e 15) valem — e valem mais com os números fora deles
São os únicos elementos visuais que fazem trabalho que texto não faz (pirâmide com os
múltiplos entre camadas; barras atravessando a linha de 100%). Mas os números-âncora estão
*dentro* da figura e, nos slides, só nas notas de apresentador — quem não decodificar o
gráfico não leva número nenhum.

**Recomendação.** Dois ou três `stat` ao lado ou abaixo da figura:
- slide 4: `×138` (preço RAM → SSD) e `×1.667` (tempo);
- slide 15: `45,8%` (disco em SATA 3.0) e `93,3%` (SSD em PCIe 5.0×4).

A `figureCaption` continua explicando o eixo.

### C3. O `takeaway` laranja é o melhor elemento do deck — manter em todos
É o que faz os slides guiarem sozinhos. Duas ressalvas: (a) passando de duas linhas ele
deixa de ser frase-chave e vira parágrafo — slides 9 e 13 estão no limite; manter o corte em
~150 caracteres; (b) nos slides fundidos ele sobe para o meio do slide, o que está certo:
é onde o olho vai.

### C4. Títulos: padronizar em afirmação
"RAM: a única que não ficou mais barata" ensina; "Tabela comparativa" não. Vale trocar:
- `Tabela comparativa` → **`Nenhuma é melhor fora do contexto`**
- `Hierarquia de memória` → **`Os degraus não andaram juntos`** (e o takeaway atual, que diz
  isso, cede lugar aos números de C2)
- `Fita como recuperação` → resolvido pela fusão B5
- `Tabela 16.1 — 2026` e `Conclusões` → **manter**: aqui o tópico se justifica (referência ao
  enunciado; sinalização de fim)

### C5. Posição vertical do título: ancorar
É o defeito visual mais visível hoje, e não tem nada a ver com conteúdo. Com
`justify-content: center`, o H1 muda de altura conforme o volume do slide: y≈60 nos slides
com figura ou tabela grande (4, 15, 18), y≈130 nos de tabela média (9, 11), y≈190 nos de
pouco texto (5, 13, 20, 26). Ao avançar, **o título pula meia tela**.

**Recomendação.** Trocar o centramento por topo fixo nos `default` —
`justify-content: flex-start; padding-top: 2.2rem`, a mesma regra que já existe para
`.default.h-full` — e deixar o conteúdo crescer para baixo. Com a condensação, o vazio que o
centramento disfarçava deixa de existir.

### C6. Título dos blocos (o pedido explícito)
Hoje o rótulo de bloco é só `<b>` herdando `.compact` (0,92rem) — portanto **menor** que o
corpo dos slides sem `.compact` (1,02em) e sem nenhuma distinção de cor. Ele organiza a
leitura de 11 slides do deck e é o menor texto deles.

```css
.two-cols   > div > b:first-child,
.three-cols > div > b:first-child,
.four-cols  > div > b:first-child {
  display: block;
  font-size: 1.12rem;
  line-height: 1.25;
  color: var(--c-navy);
  margin-bottom: 0.35rem;
}
```

Conferir a cascata em `.cases`, cujas regras `nth-child` sobrescrevem `color` de propósito.
Resolve os slides 5, 6, 13, 14, 16, 19, 20, 24, 26, 29 e 31 de uma vez.

### C7. Slide 29 é o mais importante do deck e está com a tipografia mais fraca
**Recomendação.** Uma classe `.conclusions` que **não** usa `.compact`: rótulo em
1,3rem/700/navy, corpo em 1,02rem, `row-gap: 1.4rem`, e os 5 blocos (A5) em grid 3+2. Com o
título do bloco maior, o slide passa a ser legível do fundo da sala — que é onde ele precisa
ser.

### C8. Ajustes menores de escala
- `.source` a 0,62rem é ilegível projetado; **0,72rem** continua discreto. `.citation-inline`
  idem.
- Tabelas a 0,76em podem ir a **0,82em** — sobra largura e altura nos slides 9, 11, 18, 23, 27.

### C9. Divisores, se forem mantidos (variante conservadora de B0)
Hoje são H1 sozinho no meio-esquerda com 90% do slide vazio. Se ficarem, que carreguem o
Roteiro com o item corrente em `--c-navy` e os outros em cinza — mesmo padrão visual, e
passam a orientar em vez de só anunciar.

---

## Prioridade

| Ordem | O que | Por quê |
|---|---|---|
| 1 | A1, A2 | Requisitos explícitos do enunciado que hoje não aparecem nos slides |
| 2 | A5, A6 | Fecham a Discussão 3 e o item (iii) do Post-Mortem |
| 3 | C5, C6, C7 | Três regras de CSS; efeito imediato em 11 slides |
| 4 | B0, B1, C1 | Tiram 5 slides mortos e os 3 mermaid; melhoram a orientação |
| 5 | B2–B8 | Condensação propriamente dita |
| 6 | A3, A4, A9 | Método, ressalva do choque de oferta, número do slide 6 |
| 7 | A7, A8, C2, C4 | Refinamentos de conteúdo e título |
