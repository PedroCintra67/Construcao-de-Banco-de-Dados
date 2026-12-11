# Conferência independente — Tabela 1

Sessão separada, sem acesso ao contexto de quem produziu os arquivos.
Conferidos: `tabelas.md` (Tabela 1), `coleta/coleta-1a.md`, `coleta/coleta-1b.md`,
`coleta/coleta-1c.md`, `DECISOES.md`, `GUIA.md`, a reprodução da Tabela 16.1 em
`relatorio/main.tex` e o PDF do livro no repositório.

**Data das verificações: 06/09/2026** — um dia depois da janela de coleta.
Toda aritmética foi refeita do zero a partir dos dados brutos, sem reusar os
resultados dos arquivos.

Este documento lista **apenas divergências**. O que foi conferido e bateu não
aparece aqui. Nenhum arquivo foi corrigido.

---

## A. Divergências que alteram um valor da Tabela 1

### A1. Jukebox — o Qualstar Q80 de $32.327 não vem com 3 drives

**Onde:** `tabelas.md` Tabela 1 Parte 1 e Parte 2 (linha *Tape jukebox*);
`coleta/coleta-1c.md` §Opção B.

**O que o arquivo afirma:** *"80 slots + 3 drives LTO-10 FH SAS — Preço
$32.327 — Banda agregada 3 × 400 = 1.200 MB/s"*. A Tabela 1 publica
`1.200 MB/s (3 drives)` na coluna de banda.

**O que encontrei (BackupWorks, 06/09/2026):** a mesma página descreve o
Q80 (Part# 900368-26-7, $32.327) como tendo **capacidade para** até 3 drives
LTO-10 full-height na unidade base, expansível a 18 — *"3 LTO-10 Full Height
Drives in the base unit"* no sentido de comportar, não de acompanhar. A
documentação da própria Qualstar diz que a unidade base **suporta 1–6 drives**
e **não especifica quantos vêm incluídos**.

**Fonte:** https://www.backupworks.com/LTO-10-Tape-Drives.aspx ·
https://www.backupworks.com/Qualstar-Q80-LTO-8-Tape-Library.aspx ·
https://www.qualstar-resources.com/qsr-q80.php

**Argumento.** Três evidências convergem contra a leitura de "3 drives
inclusos":

1. **Aritmética de preço.** Na mesma página, o drive Qualstar LTO-10 FH SAS
   avulso custa **$23.509**. Se o chassi de $32.327 trouxesse três, os drives
   sozinhos custariam $70.527 — o conjunto sairia por menos da metade do preço
   de uma de suas peças. Com **um** drive, sobram $8.818 para chassi 6U de 80
   slots e robô, que é plausível.
2. **Convenção de nomenclatura da própria família.** As SKUs Q80 de gerações
   anteriores são vendidas como *"Q80 Library with **1** LTO-7 SAS Drive"*
   (900368-03-6), *"Q80 Library with LTO-8 FC Drive"* (900368-10-1). O padrão
   da linha é uma SKU = chassi + 1 drive.
3. **Comparação interna do próprio arquivo.** O `coleta/coleta-1c.md` registra o
   Scalar i3 com **1** drive por $11.495 e o chassi vazio por $3.759 — delta de
   $7.736 por um drive LTO-9 HH. Aceitar $8.818 por chassi de 80 slots *mais
   três* drives LTO-10 FH exige explicar por que a mesma loja precifica um
   drive avulso a $23.509.

**Consequências, em cadeia:**

- A célula de banda do jukebox na Tabela 1 (**1.200 MB/s**) não tem fonte. Com
  um drive, o valor defensável é **400 MB/s**.
- O preço/KB **não muda**: $32.327 vazio e $54.327 carregado continuam válidos
  como preço da configuração vendida. O que cai é a descrição dela.
- **Derruba a hipótese de A4 abaixo**, que depende inteiramente do 1.200.
- Nota adicional: a documentação da Qualstar diz que habilitar a porta de I/O
  **reduz os slots utilizáveis em 10**. Se aplicável, a capacidade nativa cai
  de 2.400 TB para 2.100 TB, e o preço/KB carregado sobe ~14%. Não confirmei se
  a configuração cotada tem a porta habilitada.

### A2. SSD — o preço que produz o preço/KB não aparece na Tabela 1

**Onde:** `tabelas.md` Tabela 1 Parte 2, linha *Flash Memory — SSD*.

**O que o arquivo afirma:** `Preço (faixa) $249,99 – $2.655,89` ·
`Preço/KB 2,0000 × 10⁻⁷` · `SKU do cálculo: 2 TB`.

**O que encontrei:** o preço/KB de 2,0000 × 10⁻⁷ vem de **$399,99** (o 2 TB),
número que **não consta em nenhuma célula da Tabela 1**. A faixa publicada é
formada pelo 1 TB e pelo 8 TB. Refazendo: 399,99 ÷ 2×10⁹ KB = 1,99995 × 10⁻⁷.

**Argumento.** É a única das sete linhas em que o leitor não consegue reproduzir
o preço/KB a partir da própria tabela — na RAM o SKU do cálculo é o piso da
faixa ($472,90) e no pen drive é o teto ($364,50), ambos visíveis. A decisão 0.2
manda *"o SKU usado é identificado ao lado do resultado"*; a linha identifica a
capacidade, mas não o preço. Como a coluna preço/KB é a contribuição própria do
trabalho, é onde a rastreabilidade importa mais.

### A3. Óptico — a banda de leitura mistura drive e mídia, e não tem fonte

**Onde:** `tabelas.md` Tabela 1 Parte 2, linha *Optical Storage*:
`BW leitura 54 MB/s (12x)` · `BW escrita 27 MB/s (6x)`.

**O que encontrei (06/09/2026):**

- A **página oficial da Pioneer** para o BDR-X13U-S publica gravação de
  **14x em BD-R DL** e **8x em BD-R TL (que é a mídia BDXL de 100 GB)**.
  **Não publica velocidade de leitura** — nem BD-ROM, nem BDXL.
- A listagem do Walmart cita 16x em BD-R e *"até 6x em M-DISC (BD) SL"* —
  **SL**, camada simples, não a BDXL de 100 GB da linha.
- A Verbatim confirma a mídia 98914 como **6x**, 100 GB, spindle de 25.

**Fonte:** https://usa.pioneer/products/bdr-x13u-s ·
https://www.walmart.com/ip/.../2653385118 ·
https://www.verbatim.com/en/m-disc/products/98914-...

**Argumento.** Duas coisas distintas:

1. **Os 54 MB/s (12x) de leitura não têm fonte visível hoje.** O fabricante do
   drive não publica taxa de leitura em lugar nenhum, e o `coleta/coleta-1b.md`
   atribui o número à Pioneer sem link para a página que o traria. Contra a
   regra do `GUIA.md` ("nenhum número entra sem a fonte"), é a célula mais
   frágil da tabela.
2. **A linha descreve dois objetos diferentes.** Capacidade e preço são da
   **mídia BDXL de 100 GB**; a taxa de leitura seria do **drive**, e — se
   fosse 12x BD-ROM — de disco **SL prensado**, não de BDXL M-DISC gravável.
   Ler BDXL costuma ser mais lento que ler BD-ROM SL. O `coleta/coleta-1b.md` até
   registra a distinção na tabela de especificação ("Gravação BD-R SL do
   drive 16x", "Leitura BD-ROM SL do drive 12x") e depois promove o 12x à
   Tabela 1 sem a qualificação.

A taxa de **escrita** (27 MB/s, 6x da mídia) está correta e é conservadora:
a mídia a 6x é o gargalo, já que o drive suporta 8x em BD-R TL.

### A4. A explicação do erro `1,2 PB/sec` do livro perdeu a base — e é anacrônica

**Onde:** `coleta/coleta-1c.md` §"A provável explicação do erro da Tabela 16.1";
`DECISOES.md` §"Achado a registrar".

**O que o arquivo afirma:** que o `1,2 PB/sec` do livro provavelmente veio de
`1,2 GB/s`, a banda agregada real de uma biblioteca multi-drive — *"o número
1,2 é o mesmo, o prefixo saltou de GB para PB"* — e que *"a coincidência é
forte"*.

**O que encontrei:** confirmei no PDF do livro que a Tabela 16.1 traz
literalmente `250MB/sec–1.2PB/sec` e capacidade até `2,100,000TB`. O erro
existe. **A explicação é que não se sustenta**, por dois motivos independentes:

1. **A base numérica caiu.** Os 1.200 MB/s vêm dos "3 drives" do Q80, que
   a fonte não sustenta (A1). Sem eles, o número que produziria a coincidência
   não é um dado da coleta.
2. **Anacronismo.** O LTO-10 foi lançado em 2025; a Tabela 16.1 descreve o
   mercado de **2014**. Um autor escrevendo em 2014 não podia estar olhando
   para a banda agregada de uma biblioteca LTO-10. Para a hipótese funcionar,
   a coincidência teria de ser com hardware de 2014 — e ali ela é banal: o
   próprio livro dá 250 MB/s por drive, e **5 drives × 250 MB/s = 1,25 GB/s**.
   Qualquer contagem de drives entre 4 e 5 produz "1,2 GB/s". Um número que
   quase qualquer configuração produz não é evidência de origem.

**Argumento.** O achado do *erro* é sólido e vale por si. A *explicação* é
apresentada como "coincidência forte" quando é, na melhor das hipóteses, uma
coincidência com um produto que não existia na data da fonte. Como o próprio
arquivo diz que é "excelente material de debate", vale notar que é exatamente
aí que um oponente ataca: basta perguntar em que ano o LTO-10 foi lançado.

---

## B. Erros de aritmética e de leitura dos próprios dados

### B1. A dispersão do disco não é 2,8×, e não é "o mesmo SKU"

**Onde:** `tabelas.md` (nota ■), `coleta/coleta-1b.md` §Preços observados,
`DECISOES.md` §0.9 — **três lugares, mesma afirmação**.

**O que o arquivo afirma:** *"O mesmo SKU varia 2,8× entre varejistas: $843,99
em backorder a $2.250,00 em estoque"*; em 0.9, *"o Exos M **30 TB** varia 2,8×
… de $843,99 em backorder a $2.250,00 em estoque"*.

**O que encontrei:** confirmei os dois preços hoje —
CDW **$843,99**, *"Backordered Item"*, part **ST32000NM004K** (**32 TB**);
ServerSupply **$2.250,00**, *"Brand New With Mfg Warranty / In Stock"*, part
**ST30000NM004K** (**30 TB**).

- $2.250,00 ÷ $843,99 = **2,666×**, não 2,8×.
- E os dois extremos são **SKUs diferentes**, de capacidades diferentes.

Dispersão **dentro do mesmo SKU**, pelos dados do próprio arquivo:

| SKU | Menor | Maior | Razão |
|---|---|---|---|
| ST30000NM004K (30 TB) | $1.199,99 | $2.250,00 | **1,875×** |
| ST32000NM004K (32 TB) | $843,99 | $1.279,99 | **1,517×** |

**Fonte:** https://www.cdw.com/product/.../9025430 ·
https://www.serversupply.com/.../ST30000NM004K_401880.htm ·
Best Buy 32 TB $1.279,99 *"no longer available in new condition"* ·
Best Buy 30 TB $1.199,99, mesma condição.

**Argumento.** A dispersão é a evidência mais citada do trabalho — está na
tabela, na coleta, na justificativa da decisão 0.9 e (pelo `ROADMAP`) vai para
o relatório como prova do choque de oferta. Do jeito que está enunciada ela é
**falsa em duas dimensões**: o fator está inflado em 5% e a comparação não é
entre varejistas do mesmo produto, e sim entre produtos de capacidades
diferentes. Comparado corretamente, o argumento **não some** — 1,9× no mesmo
SKU ainda é dispersão anormal para varejo — mas encolhe, e passa a exigir
apenas as duas listagens da mesma SKU. Publicar "o mesmo SKU varia 2,8×" com
uma tabela logo abaixo que mostra dois part numbers distintos é o tipo de
inconsistência que um leitor atento encontra em trinta segundos.

### B2. "A RAM sairia 19% mais cara" pela regra do maior SKU — são 10,6%

**Onde:** `coleta/coleta-1a.md` §Preço/KB ("a RAM sairia 19% mais cara e o SSD 66%
mais caro"); `DECISOES.md` §0.2 (mesma frase).

**O que encontrei, refazendo:** sob a regra descartada ("SKU de maior
capacidade"), o SKU da RAM seria o de **96 GB**. Aplicando a conversão GiB que
a decisão 0.3 exige:

| SKU | Preço/KB (convertido) | Razão vs. 16 GB |
|---|---|---|
| 16 GB — $472,90 | 2,75264 × 10⁻⁵ | — (adotado) |
| 64 GB — $2.245,00 | 3,26691 × 10⁻⁵ | 1,187× → **18,7%** |
| **96 GB — $3.139,49** | **3,04571 × 10⁻⁵** | 1,106× → **10,6%** |

O SSD confere: 3,31986 × 10⁻⁷ ÷ 1,99995 × 10⁻⁷ = 1,660 → **66%** ✔

**Argumento.** Os 19% correspondem ao SKU de **64 GB** — o de *pior* preço/KB
da família — não ao de maior capacidade, que é o que a regra descartada
selecionaria. Alternativamente, 18,8% é o que sai comparando o 96 GB **sem** a
conversão GiB contra o 16 GB **com** a conversão, o que mistura as duas
convenções dentro da mesma razão — precisamente o que a decisão 0.3 proíbe.
Qualquer que tenha sido o caminho, o número não é o que a frase diz que é. O
argumento a favor da decisão 0.2 sobrevive (10,6% e 66% já bastam), mas um dos
dois números que o sustentam está errado, e ele está repetido no arquivo de
decisões, que é a peça que vai para a metodologia do relatório.

### B3. Ponto de equilíbrio: 12 cartuchos são 360 TB, não 350 TB

**Onde:** `tabelas.md` §Ponto de equilíbrio; `coleta/coleta-1c.md` §Ponto de
equilíbrio.

**O que o arquivo afirma:** contra disco em estoque ($59,33/TB),
*"≈ 12 cartuchos — 350 TB"*; contra backorder ($26,37/TB),
*"≈ 34 cartuchos — 1,02 PB"*.

**O que encontrei, resolvendo (17.566 + 275N) ÷ 30N = $/TB do disco:**

| Referência | N exato | Cartuchos (inteiro) | TB de N exato | TB do inteiro |
|---|---|---|---|---|
| $59,33/TB (em estoque) | 11,672 | **12** | 350,2 | **360** |
| $26,37/TB (backorder) | 34,027 | **35** | 1.020,8 | **1.050** |

**Argumento.** As duas linhas arredondam para lados opostos. Na primeira, o
número de cartuchos é arredondado para cima (11,67 → 12) mas a capacidade é
reportada do N **não** arredondado (350 TB); 12 cartuchos são 360 TB. Na
segunda, 34,03 é truncado para 34 — e com 34 cartuchos a fita ainda está
marginalmente **acima** do disco; o primeiro inteiro em que ela ganha é 35
(1,05 PB). O erro é pequeno em magnitude e não muda a conclusão qualitativa,
mas o ponto de equilíbrio é apresentado como *"contribuição original do
trabalho"* (decisão 0.6) — é o número do trabalho que mais convida a ser
recalculado por quem lê.

### B4. A hierarquia intermediária de `coleta/coleta-1b.md` usa o valor de disco que a decisão 0.9 rejeita

**Onde:** `coleta/coleta-1b.md` §"Hierarquia por preço/KB, até aqui".

**O que o arquivo afirma:** `Disco magnético — 2,6375 × 10⁻⁸ — Exos M 32 TB`,
e em seguida *"Disco magnético é **4,8×** mais barato por KB que a mídia óptica,
e **7,6×** mais barato que o SSD"*.

**O que encontrei:** 2,6375 × 10⁻⁸ é o preço do **32 TB em backorder no CDW** —
exatamente a listagem que a sub-regra de disponibilidade da decisão 0.9
descarta, e que o próprio `coleta/coleta-1b.md` descarta dez linhas acima
("✅ Valores adotados: Preço/KB 5,9333 × 10⁻⁸"). Com o valor adotado:

| Comparação | Com 2,6375 × 10⁻⁸ (rejeitado) | Com 5,9333 × 10⁻⁸ (adotado) |
|---|---|---|
| Disco vs. óptico | 4,82× | **2,14×** |
| Disco vs. SSD | 7,58× | **3,37×** |

A hierarquia final em `coleta/coleta-1c.md` usa corretamente 5,9333 × 10⁻⁸; a Tabela 1
também. A divergência é interna ao `coleta/coleta-1b.md` — mas é dele que saem os dois
múltiplos.

**Argumento.** Não é só inconsistência de rascunho: os fatores "4,8×" e "7,6×"
são **o dobro** dos que decorrem do número que a tabela publica. Se qualquer um
dos dois migrar para o texto do relatório, o relatório afirmará algo que a
própria Tabela 1 contradiz.

### B5. Da RAM à fita são ~3.000×, não "quatro ordens de grandeza"

**Onde:** `coleta/coleta-1c.md`, fecho da hierarquia final.

**O que encontrei:** 2,75264 × 10⁻⁵ ÷ 9,16667 × 10⁻⁹ = **3.003×**, ou seja
**10³·⁴⁸** — três ordens e meia. "Quatro ordens" só vale contando expoentes de
notação (10⁻⁵ → 10⁻⁹), o que arredonda para cima em ambas as pontas.

**Argumento.** É a frase de fecho da hierarquia, e provavelmente uma frase de
conclusão do relatório. Fatia de 3.000× já é um resultado forte; declarar
10.000× dá a um arguidor um cálculo de trinta segundos para desmontar. O par
correto e igualmente vistoso é *"três ordens de grandeza"* ou *"cerca de
3.000 vezes"*.

### B6. O tempo de varredura do disco não triplicou — cresceu 2,73×

**Onde:** `coleta/coleta-1b.md` §Consequência para a janela de leitura integral.

**O que o arquivo afirma:** *"O tempo para varrer o disco inteiro **triplicou**"*.

**O que encontrei:** os três tempos estão corretos (11,11 h · 30,30 h · 31,19 h).
A razão 30,30 ÷ 11,11 = **2,727×**. Com o SKU de 32 TB, 31,19 ÷ 11,11 = 2,807×.

**Argumento.** Divergência menor, mas é a passagem que o `ROADMAP` destina à
seção do Gerente de Armazenamento, onde o número vira argumento sobre janela de
*rebuild*. "Quase triplicou" é fiel e igualmente eficaz.

---

## C. Casos em que a fonte não sustenta a afirmação

### C1. A base de 2014 da RAM é construída pelo método que a decisão 0.2 descartou

**Onde:** `coleta/coleta-1a.md` §"O resultado da RAM"; `DECISOES.md` §0.10.

**O que o arquivo afirma:** *"Tabela 16.1 (2014), extremos da faixa: ~$20 a
~$25 [por GB]"*, contra $29,56–$44,28/GB hoje.

**O que encontrei no livro** (li a Tabela 16.1 no PDF do repositório, p. 545 /
PDF 576): a linha *Main Memory — RAM* traz **`4GB–1TB`** e
**`$100–$20K`**. Não há nenhuma coluna de $/GB. Os "$20 a $25" só aparecem
fazendo:

    $100  ÷ 4 GB    = $25,00/GB      (preço mínimo ÷ capacidade mínima)
    $20.000 ÷ 1.000 GB = $20,00/GB   (preço máximo ÷ capacidade máxima)

**Argumento.** Esse é exatamente o cálculo que a **decisão 0.2 declara inválido**
na sua "1ª versão descartada": *"falhava … no pareamento (pressupõe linha de
produto única)"*. O livro não diz que os $100 correspondem ao módulo de 4 GB nem
que os $20K correspondem a 1 TB; a nota `*` diz apenas que as capacidades são de
*unidades populares* e a nota `**` que os custos vêm de *marketplaces*. São duas
faixas independentes, e parear os extremos é uma suposição.

O trabalho, portanto, compara um numerador de 2026 apurado pela regra nova
(melhor $/KB de uma família) contra um denominador de 2014 apurado pela regra
que ele mesmo rejeitou. **A comparação central do achado principal não é
metodologicamente simétrica**, e a assimetria não está declarada em lugar nenhum.
Isso não torna o achado falso — torna-o não reproduzível pelo critério declarado.

### C2. O achado da RAM depende inteiramente da escolha de RDIMM ECC, e a própria fonte do arquivo oferece o contraexemplo

**Onde:** `coleta/coleta-1a.md`, `DECISOES.md` §0.10 — a tese do trabalho.

**O que o arquivo afirma:** *"o preço por GB de RAM não caiu em doze anos, ao
contrário de todas as outras linhas da tabela e ao contrário do que o livro
afirma"*.

**O que encontrei:**

- A linha de 2026 usa **DDR5 ECC RDIMM de servidor** ($29,56–$44,28/GB,
  DatacenterDisk, confirmado hoje: página com carimbo `2026-09-05T10:00:23Z`,
  os três SKUs Samsung com os preços exatos do arquivo, mediana declarada de
  $38,48/GB).
- A linha de 2014 do livro (`4GB–1TB`, `$100–$20K`) **não diz que categoria é**.
  Um módulo de 4 GB em 2014 é peça de desktop; 1 TB é configuração de servidor.
  A faixa evidentemente atravessa as duas categorias.
- **A própria fonte citada no `coleta/coleta-1b.md`** — Newegg Insider, *DDR5 price
  crisis*, 09/07/2026 — diz que kits de 32 GB *"once sold near the $100 mark now
  list around $400"*. Isso é **$12,50/GB no consumidor, hoje**, menos da metade
  do valor que a Tabela 1 adota, e **38% abaixo** dos $20/GB de 2014.

**Fonte:** https://datacenterdisk.com/server-ram/ddr5 ·
https://www.newegg.com/insider/ddr5-price-crisis-buying-guide-2026/ ·
Elmasri & Navathe, 7ª ed., Tabela 16.1, p. 545.

**Argumento.** A tese inverte de sinal conforme a categoria escolhida para
representar "Main Memory — RAM" em 2026:

| Leitura de 2026 | $/GB | vs. $20/GB de 2014 |
|---|---|---|
| RDIMM ECC de servidor (adotado) | $29,56 | **+48%** |
| DDR5 consumidor (fonte do próprio trabalho) | $12,50 | **−38%** |

O trabalho escolhe a leitura que sustenta o achado sem justificar por que
RDIMM ECC representa a linha de 2014 melhor que DDR5 de consumo. Há um argumento
razoável a favor (a Tabela 16.1 vai até 1 TB, o que só existe em servidor; um SBD
roda em servidor; ECC é a memória de banco de dados) — mas **ele não está
escrito**, e é a primeira coisa que um arguidor pede. Como o `DECISOES.md` §0.10
já se antecipa a uma objeção (a da inflação), a ausência desta, que é mais grave,
chama atenção.

Vale registrar a faca de dois gumes: os $25/GB de 2014 do livro são altos
demais para DDR3 de consumo daquele ano (a ordem era $8–10/GB), o que sugere que
a própria faixa do livro é de servidor — ou simplesmente ruim. Se for de
servidor, a escolha do trabalho está certa e **basta dizer isso, com a
evidência**. A divergência aqui é de argumentação ausente, não necessariamente
de número errado.

### C3. "Ao contrário de todas as outras linhas" é frágil justamente no disco

**Onde:** `coleta/coleta-1a.md` §"O resultado da RAM"; `DECISOES.md` §0.10.

**O que encontrei,** convertendo tudo para $/GB e usando o melhor valor de 2014
de cada linha do livro contra o valor adotado pelo trabalho em 2026:

| Linha | Melhor 2014 ($/GB) | 2026 adotado ($/GB) | Variação nominal |
|---|---|---|---|
| RAM | 20,00 | 29,5563 | **+47,8%** |
| SSD | 0,60 | 0,2000 | −66,7% |
| USB stick | 0,3906 | 0,1823 | −53,3% |
| **Disco magnético** | **0,0625** | **0,0593** | **−5,1%** |
| Óptico (mídia) | 1,00 | 0,1270 | −87,3% |
| Fita (mídia) | 1,00 | 0,0092 | −99,1% (ver D1) |
| Jukebox | 0,000476 | 0,0226 | +4.654% (ver D1) |

**Argumento.** A frase é literalmente verdadeira — o disco caiu — mas **5,1% em
doze anos** é indistinguível de estabilidade, e é consequência direta da
sub-regra "menor preço **com estoque**" da decisão 0.9: com o preço em backorder
a queda seria de 57,8%. Ou seja, o mesmo critério que produz a evidência da
dispersão (B1) é o que faz o disco parecer estagnado. Se o relatório apresentar
a RAM como o caso isolado, um arguidor com a tabela na mão pergunta por que o
disco, com o preço que o trabalho escolheu, também não caiu. **Isso não
enfraquece a tese — reforça**: são duas linhas paradas, não uma, e ambas são as
que a IA está consumindo. Mas exige a frase certa.

### C4. Na Newegg, "preço de venda" e "preço de lista" são vendedores diferentes

**Onde:** `coleta/coleta-1a.md` §Linha 2 (colunas *Preço (venda)* / *Preço (lista)*);
`DECISOES.md` §0.9, que se apoia nesse caso.

**O que o arquivo afirma:** que o 9100 PRO de 2 TB estava a **$399,99** contra
**$679,99 de lista** — *"41% de diferença. Adotar lista superestimaria o custo
real em toda a tabela."*

**O que encontrei (06/09/2026, mesmas URLs):**

- **2 TB:** preço corrente **$398,85** (vendedor *DealsADay*); a página
  apresenta **$399,99** como o preço da própria Newegg / MSRP. **Nenhum
  $679,99 visível.**
- **8 TB:** a página lista, lado a lado, **quatro vendedores** —
  EvoMicro $2.399,99 · 3C Expert $2.655,89 · BioStar $2.695,00 ·
  Newegg $2.719,99. O arquivo registrou $2.655,89 como "venda" e $2.719,99
  como "lista": são **duas ofertas concorrentes do mesmo marketplace**, não
  desconto sobre tabela.
- O mesmo padrão aparece no pen drive: 1 TB a $247,50 (3C Expert) com uma
  oferta paralela da Adorama a $239,99 + $7,85.

**Fonte:** https://www.newegg.com/samsung-2tb-9100-pro-nvme-2-0/p/N82E16820147903 ·
https://www.newegg.com/samsung-8tb-9100-pro-nvme-2-0/p/N82E16820147905 ·
https://www.newegg.com/sandisk-extreme-pro-usb-c-1tb-usb-3-2-gen-2-black/p/0BD-000B-00Z38

**Argumento.** A decisão 0.9 — *preço praticado, não preço de lista* — é
defensável e bem justificada pela nota `**` do livro. Mas o **caso que a motiva
parece ser uma leitura equivocada da página**: numa listagem de marketplace da
Newegg, os vários preços empilhados são *sellers*, e o mais alto costuma ser a
própria Newegg, não um MSRP. Duas consequências:

1. Os "$679,99 de lista" do 2 TB não são reproduzíveis hoje e não têm análogo
   estrutural na página. Se o preço adotado ($399,99) for na verdade a oferta da
   própria Newegg, então a Tabela 1 adotou, nessa linha, exatamente o preço mais
   alto da página — **o oposto do que a decisão 0.9 determina**.
2. A regra correta para essa família de páginas não é "venda vs. lista", é
   **"menor oferta com estoque entre os sellers"** — que é, aliás, a sub-regra de
   disponibilidade que a própria decisão 0.9 adota mais adiante para o disco. As
   duas metades da decisão 0.9 pedem coisas diferentes da mesma página.

Registro em separado que **hoje** o 8 TB está a $2.399,99, 9,6% abaixo do valor
da tabela — mas isso é movimento de preço, não divergência de método (ver E).

### C5. O preço da RAM vem de rastreador, mesma classe de fonte que foi marcada como secundária no pen drive

**Onde:** `coleta/coleta-1a.md` Linha 1 (fonte de preço) vs. Linha 3 (ressalva de fonte).

**O que encontrei:** o preço das três SKUs Samsung vem de **DatacenterDisk**, que
é um agregador/rastreador de preços — a página declara *"prices refresh every
4–5 hours"* e traz mediana de mercado, não carrinho. O trabalho marca
explicitamente o preço do pen drive de 2 TB como *"fonte secundária"* por vir do
**PriceHistory**, que é a mesma natureza de fonte. **A linha da RAM não recebe
essa marca**, nem na coleta nem na Tabela 1.

**Argumento.** A decisão 0.1 fixa *"preço de varejo on-line"* e a 0.4 estabelece
uma ordem de escape que manda **marcar como secundária** qualquer fonte que não
seja a página do varejista. O tratamento desigual é o problema: se PriceHistory
merece nota, DatacenterDisk merece a mesma — e a linha que depende dela é
justamente a que carrega a tese do trabalho. É o ponto onde um arguidor
perguntaria "de que loja é esse preço?" e a resposta seria "de nenhuma".

Registro a favor: os três preços **batem exatamente** com o que a página mostra
hoje, e o carimbo de atualização da página (05/09/2026 10:00 UTC) está dentro da
janela da decisão 0.4. O dado está certo; o que falta é o rótulo.

### C6. O datasheet Exos M citado não cobre as capacidades de 24 TB e 32 TB

**Onde:** `coleta/coleta-1b.md` §"Especificação (fonte primária)" — tabela de quatro
capacidades sob a rubrica de fonte primária; `tabelas.md` Parte 1, capacidade
`24 – 32 TB`.

**O que encontrei (06/09/2026):** o **datasheet** citado
(`exos-m-v2-DS2045-3-2506`) traz **apenas duas colunas: 30 TB e 28 TB**
(ST30000NM004K, 275 MB/s; ST28000NM003K, 270 MB/s). Não há coluna de 32 TB nem
de 24 TB. O **Product Manual** citado (Rev. D, ago/2025) cobre as quatro e
confirma 285 MB/s no 32 TB e 240 MB/s no 24 TB.

**Argumento.** Divergência de atribuição, não de dado: os números estão certos,
mas a tabela de especificação atribui as quatro linhas a uma "fonte primária"
listando dois documentos, e o primeiro deles sustenta só metade. Como o
`GUIA.md` manda preferir o *Product Specification* à página de loja, vale que
cada linha aponte o documento que de fato a contém. Vale também notar que o
datasheet **corrente** oferece 30/28 TB — a família cotada como "24–32 TB" pode
já não ser a que a Seagate está promovendo.

**Confirmações (não são divergências, registro porque são a espinha da decisão
0.7):** nenhum dos dois documentos publica seek médio, e o Product Manual do
**Exos X18** que o arquivo cita como controle também **não publica** — confirmei
diretamente no manual (Rev. D, 100865854d). A latência média de 4,16 ms está nos
três documentos. A afirmação central da decisão 0.7 se sustenta.

---

## D. Avaliação das convenções do `DECISOES.md`

As dez decisões são, no conjunto, mais rigorosas que o normal para este tipo de
trabalho: o motivo de cada uma está escrito, as versões descartadas ficaram
registradas com o dado que as refutou, e as convenções de unidade são as certas.
As objeções abaixo são de aplicação e de comparabilidade, não de mérito.

### D1. A decisão 0.6 é internamente correta e quebra a comparação com 2014 em três linhas

**A decisão:** preço e capacidade no mesmo denominador; o leitor entra como
custo fixo de entrada, fora da razão.

**Por que é correta:** manter mídia e leitor no mesmo quociente de fato quebra a
razão. O raciocínio está certo e a saída — ponto de equilíbrio — é boa.

**Onde produz resultado incomparável:** a Tabela 16.1 **não usou esse critério**.
Confirmando no livro:

| Linha (2014) | Capacidade | Preço | $/GB implícito |
|---|---|---|---|
| Magnetic Tape | 2,5–8,5 TB | **$2.5K–$30K** | $1,00 – $3,53 |
| Tape jukebox | 25 TB–2,1 EB | $3K–$1M+ | $0,12 – $0,000476 |
| Optical Storage | 50–100 GB | $100 | $1,00 – $2,00 |

Um cartucho LTO-6 de 2,5 TB custava algo como **$25** em 2014 — $0,01/GB. Os
`$2.5K–$30K` da linha de fita do livro **não podem ser preço de mídia**: são
preço de drive ou de sistema. Idem para os $100 do óptico, que em 2014 compravam
um gravador BD, não um disco.

**Consequência:** a linha de fita da tabela atualizada mostra $0,00917/GB contra
$1,00/GB do livro — uma "queda de 109×" que é, na maior parte, **artefato de
estar medindo outra coisa**. O jukebox exibe o efeito inverso e mais visível:
+4.654% "de alta", porque o teto de 2,1 EB do livro é capacidade de catálogo
sem o preço correspondente.

**O que isso implica:** a decisão 0.1 justifica a moeda dizendo que trocar
destruiria *"a comparação com 2014, que é a afirmação mais forte que essa tabela
pode produzir"*, e a 0.10 mantém preço nominal pelo mesmo motivo. Mas a decisão
0.6 já destrói essa comparação em três das sete linhas, e **nenhuma das três
decisões menciona a outra**. A saída é barata: declarar que a comparação
célula a célula com 2014 vale para RAM, SSD, USB e disco, e **não** vale para
óptico, fita e jukebox, porque o livro precificou sistema e este trabalho
precifica mídia. Dito assim, vira mais um achado sobre a fonte — que é o registro
em que o trabalho já é bom.

### D2. A decisão 0.2 (melhor $/KB) é assimétrica contra uma tabela de faixas

**A decisão:** um número único por linha, no SKU de melhor preço/KB.

**Mérito:** o argumento contra as versões anteriores está certo, e o dado que as
refutou (o melhor $/KB cai em posições diferentes em cada linha) é um bom achado.

**A objeção:** o livro publica **faixas** de "unidades populares", e o trabalho
publica o **melhor caso** de uma família escolhida. Comparar melhor caso de 2026
contra faixa de 2014 empurra sistematicamente na direção de "ficou mais barato".
Nas linhas onde o trabalho conclui "caiu", parte da queda é da regra, não do
mercado. Na linha da RAM o viés joga contra a tese — o achado sobrevive
justamente por ser conservador, e vale dizer isso no relatório, porque é um
argumento forte a favor dele.

**Observação de conformidade:** o comentário do `main.tex` registra que o
enunciado pede *"atualizar capacidade e preço com as FAIXAS atuais"*. A coluna
`Preço (faixa)` da Tabela 1 traz faixa em 3 das 7 linhas (RAM, SSD, USB) e
**valor único** nas outras 4 (disco, óptico, fita, jukebox). O preço/KB único é
coerente com a decisão 0.2 — mas a coluna de preço, que o enunciado pede em
faixa, está pela metade.

### D3. A sub-regra "menor preço com estoque" fica dependente de vendedor de marketplace

**A decisão (0.9):** vale o menor preço **com estoque**, não o menor listado.

**Mérito:** é a regra certa. Preço de item indisponível não é preço.

**A objeção prática:** os preços "com estoque" adotados são, em sua maioria, de
**terceiros em marketplace**, não do varejista: o Exos M 30 TB de $1.779,99 na
Newegg é vendido por *Core X* (4,3 estrelas, **6 avaliações**); o pen drive de
1 TB por *3C Expert*; o SSD de 8 TB por *3C Expert* (e hoje por *EvoMicro* mais
barato). Confirmei todos hoje. O critério é reprodutível, mas herda a
volatilidade e a idoneidade variável do seller — o que amplifica a dispersão que
o trabalho depois interpreta como sinal de mercado. Parte dos 1,9× de dispersão
do mesmo SKU (B1) pode ser diferença entre vendedores, não entre varejistas. Vale
uma linha declarando isso, junto com a identificação do seller.

### D4. Decisões que não têm reparo

- **0.3 (KB = 1.000, exceção da RAM em base 2):** correta, e a exceção é
  genuína. Refiz: o fator é 1,073741824 exatamente (2³⁰/10⁹), os 7,4% conferem,
  e o exemplo dos 500 GB → 465,66 GB está certo.
- **0.5 (banda de pico, rotulada):** correta, e a nota sobre o penhasco do cache
  SLC é o tipo de ressalva que raramente aparece. A convenção `MB/s = 10⁶ bytes`
  é a certa e a armadilha do fator 8 está identificada.
- **0.7 (herdar access time nas sete linhas):** a mais bem argumentada do
  conjunto. Verifiquei os dois pilares: o datasheet do 9100 PRO **não publica
  latência** (só IOPS: 1.850–2.200 KIOPS leitura, 2.600 KIOPS escrita — conferem)
  e a Seagate **não publica seek** nem no Exos M nem no Exos X18. A crítica à
  fórmula `2000 × CL ÷ f` está correta: ela dá CAS latency, não access time.
- **0.8:** as três observações técnicas estão certas — NL-SAS não é SATA, SATA
  Express não chegou a volume, M.2/U.2 são fatores de forma.
- **0.4:** a janela é coerente; a única cotação fora dela (pen drive 2 TB, 04/09)
  está declarada. Nota: o PriceHistory mostra **também uma leitura de 05/09 com o
  mesmo $364,50**, ou seja, dentro da janela — a ressalva pode ser dispensada
  citando essa leitura.

### D5. A decisão 0.10 depende de um índice que ainda não existe

A própria decisão reconhece: *"O índice de inflação usado precisa de fonte
própria, citada na metodologia."* Enquanto isso, a conversão de $20–25 (2014)
para $27–34 (2026) circula em dois arquivos como se estivesse fechada. Ela
implica um fator acumulado de **1,36–1,38**, que é plausível para o CPI-U
americano no período, mas **não verifiquei contra nenhuma série** e não há fonte
citada. É a peça que sustenta a diferença entre "encareceu 48%" e "ficou
estável", ou seja, entre duas conclusões diferentes sobre o achado principal.

---

## E. Mudanças de estado das fontes entre 05/09 e 06/09

Registro separado: são movimentos de mercado ou de página, não erros de coleta.
Relevantes porque a decisão 0.4 promete uma fotografia reproduzível.

| Item | No arquivo (05/09) | Hoje (06/09) | Observação |
|---|---|---|---|
| SSD 9100 PRO 8 TB | $2.655,89 (3C Expert) | **$2.399,99** (EvoMicro) | −9,6%; muda o teto da faixa da linha |
| SSD 9100 PRO 2 TB | $399,99 | **$398,85** (DealsADay) | estável; sem sinal do "lista $679,99" |
| Exos M 30 TB Newegg | $1.779,99, em estoque | **$1.779,99**, em estoque | inalterado ✔ |
| Exos M 32 TB CDW | $843,99, backorder | **$843,99**, *"Backordered Item"* | inalterado ✔ |
| Exos M 30 TB ServerSupply | $2.250,00, novo, em estoque | **$2.250,00**, *"Brand New… In Stock"* | inalterado ✔ |
| Verbatim 98914 (B&H) | $317,61 | **$317,61**, em estoque, **6x** | inalterado ✔ (a URL contém "4x", a ficha diz 6x) |
| Pioneer BDR-X13U-S | $259,93 Walmart, sem estoque | **$259,93**, *"Out of stock"* | a página **oficial da Pioneer** lista **$230,00** |
| Pioneer (fabricante) | — | **encerrou a venda de drives ópticos** (garantia mantida) | ver abaixo |
| MagStor LTO-10 MAX | $23.999,99 (ltoworld) | **$24.642** (BackupWorks, SAS-L10-MAX) | varejistas diferentes |
| Cartucho Quantum LTO-10 | $275,00 (lista $449), em estoque | **$275,00 / $449,00, In Stock: Yes** | inalterado ✔ |
| SymplyPro LTO-10 Desktop SAS | $17.566 | **$17.566** | inalterado ✔ |
| Scalar i3 LTO-9 | $11.495 (lista $19.335), 25 slots, 1 drive | **idem, "Now shipping"** | inalterado ✔ |
| RAM, três SKUs Samsung | $472,90 / $2.245,00 / $3.139,49 | **idênticos**, página carimbada 05/09 10:00 UTC | inalterado ✔ |

**O caso da Pioneer merece destaque.** A página oficial do BDR-X13U-S registra
que **o fabricante encerrou a comercialização de drives ópticos**, mantendo só
o suporte de garantia. Somado a B&H marcando *"No Longer Available"* e Walmart
*"Out of stock"*, a linha óptica da Tabela 1 depende de um leitor cujo
**fabricante saiu da categoria**. Isso é paralelo exato ao achado que o trabalho
já registra sobre pen drives (três tentativas até achar produto em linha) e é,
possivelmente, o achado mais interessante da linha óptica: não é que o preço
mudou, é que a categoria está sendo desmontada. A discrepância de preço
($230,00 no fabricante contra $259,93 num varejista sem estoque) é secundária,
mas contraria a decisão 0.9 se o valor do fabricante estiver disponível.

**Confirmações de especificação, todas sem divergência:** LTO-10 (30/40 TB
nativos, 75/100 TB a 2,5:1, 400 e 1.200 MB/s, 15.104 trilhas / +68,5%, BaFe
dopada com estrôncio, FC 32 Gb e SAS 12 Gb, sem retrocompatibilidade) ·
9100 PRO (14.700/13.300 no 1 TB, 14.700/13.400 no 2 TB, 14.800/13.400 no 4 e
8 TB; Rev. 1.0) · Exos M (275 MB/s OD no 30 TB, 4,16 ms, 7200 RPM, 512 MB,
170/350 IOPS, 6,9/9,5 W) · SDCZ890 (4 capacidades, 1.000/900 MB/s, USB 3.2
Gen 2; a SanDisk classifica o **SDCZ890** como *flash drive*) · Verbatim 98914
(100 GB, 6x, 25un, ISO/IEC 16963) · Tom's Hardware (Irving Tan, *"pretty much
sold out for calendar 2026"*, +46% desde set/2025, 89% nuvem / 5% consumidor;
publicado 16/02/2026) · Newegg Insider ($100 → ~$400, alívio só em 2027;
09/07/2026) · Network World (Counterpoint: RDIMM DDR5 de 64 GB podendo dobrar
até o fim de 2026; publicado **20/11/2025**).

**Reprodução da Tabela 16.1:** conferi as 7 linhas × 4 valores do
`relatorio/main.tex` contra o PDF do livro. **Batem exatamente**, inclusive
`250 MB/sec–1,2 PB/sec` e `25 TB–2.100.000 TB`. As duas notas de rodapé e a
frase *"Cost of storage is generally going down at all levels of this
hierarchy"* estão na mesma página (545). A afirmação do `DECISOES.md` sobre a
conferência da fonte se sustenta integralmente.

---

## F. O que não consegui verificar, e por quê

1. **O índice de inflação de 2014→2026.** Nenhuma fonte citada em nenhum
   arquivo. A conversão $20–25 → $27–34 implica fator 1,36–1,38; não conferi
   contra série do BLS nem de outra origem. É a peça que decide entre "a RAM
   encareceu 48%" e "a RAM ficou estável" (ver D5).

2. **Se a SKU 900368-26-7 do Q80 inclui 1 drive.** Estabeleci por três vias
   indiretas que **não inclui 3** (A1), o que basta para invalidar a banda de
   1.200 MB/s. Quantos exatamente vêm — 0 ou 1 — nenhuma das páginas diz. Só uma
   cotação da Qualstar ou do revendedor fecha isso.

3. **Se a porta de I/O do Q80 consome 10 slots na configuração cotada.** A
   documentação da Qualstar diz que pode consumir; a listagem de venda não diz se
   está habilitada. Afeta a capacidade nativa (2.400 vs. 2.100 TB) e o preço/KB
   do jukebox em ~14%.

4. **A taxa de leitura óptica de 54 MB/s (12x).** A Pioneer não publica
   velocidade de leitura em lugar nenhum que eu tenha alcançado, e a listagem do
   Walmart também não. Não consegui nem confirmar nem refutar — só constatar que
   não há fonte visível (A3).

5. **As especificações do SanDisk SDCZ880** (420/380 MB/s) e a afirmação de que
   *"a própria SanDisk classifica o SDCZ880 como Solid State Flash Drive"*. O
   produto está descontinuado e não achei a ficha oficial. Confirmei apenas que a
   SanDisk classifica o **SDCZ890** (o sucessor, adotado) como *flash drive*, não
   como SSD — o que é o oposto do que o argumento da convergência precisaria.
   O argumento pode continuar certo pelo SDCZ880; não pude checar.

6. **A descrição da SK hynix Tube T31 como *"stick type SSD with DRAM"*** e os
   descartes do Kingston DataTraveler Max e do SDCZ880 (as evidências de "No
   Longer Available", "Discontinued", 0 resultados na Newegg). O `coleta/coleta-1a.md`
   diz que os links estão "no histórico de fontes", mas a tabela de registro de
   fontes do `GUIA.md` **está vazia** — não há onde conferir.

7. **O preço da SKU de 256 GB do SDCZ890.** Lacuna já declarada pelo trabalho;
   não tentei preencher, já que o próprio arquivo a registra como aberta.

8. **A listagem do ltoworld.com para o MagStor LTO-10 MAX ($23.999,99).** Não
   abri a página; comparei apenas com o preço de outro varejista.

9. **O link do The Register** citado no bloco de contexto de mercado do
   `coleta/coleta-1b.md`. Não conferido — as quatro afirmações daquele bloco foram
   verificadas nas outras três fontes, todas confirmadas.

10. **O enunciado do trabalho.** Não está no repositório. Todas as observações
    sobre conformidade com o enunciado (a de faixas em D2, a autorização para
    herdar access time) se apoiam no que os próprios arquivos e os comentários
    do `main.tex` citam dele, não no texto original.

11. **Se os `$2.5K–$30K` da linha de fita do livro são mesmo preço de sistema.**
    A inferência de D1 vem da implausibilidade do valor como preço de mídia (um
    cartucho LTO-6 custava ~$25 em 2014, não $2.500) e não de uma errata. É
    argumento, não prova — mas é forte o bastante para que a comparação daquela
    linha com 2014 não seja publicada sem ressalva.

---

## Resumo do que muda um número publicado

| # | Onde | Está | Deveria ser / não tem fonte |
|---|---|---|---|
| A1 | Tabela 1, jukebox, banda | 1.200 MB/s (3 drives) | sem fonte; provável 400 MB/s (1 drive) |
| A3 | Tabela 1, óptico, BW leitura | 54 MB/s (12x) | sem fonte visível; e é do drive, não da mídia BDXL |
| B1 | Tabela 1 nota ■, coleta-1b, 0.9 | "o mesmo SKU varia 2,8×" | 2,67× e são **SKUs diferentes**; mesmo SKU: 1,88× |
| B2 | coleta-1a, DECISOES 0.2 | RAM 19% mais cara | 10,6% (o 96 GB); 19% é o 64 GB |
| B3 | Tabela 1, coleta-1c | 12 cartuchos — 350 TB | 12 cartuchos = 360 TB; e 34 → 35 na outra linha |
| B4 | coleta-1b, hierarquia | disco 2,6375 × 10⁻⁸; 4,8× e 7,6× | valor adotado é 5,9333 × 10⁻⁸ → 2,14× e 3,37× |
| B5 | coleta-1c, fecho | quatro ordens de grandeza | 3.003× (3,5 ordens) |
| B6 | coleta-1b | o tempo triplicou | 2,73× |

Nada foi corrigido. Nenhum arquivo além deste foi criado ou alterado.
