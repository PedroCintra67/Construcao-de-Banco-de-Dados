# Coleta — bloco 1c (fita magnética, tape jukebox)

Data da coleta: **05/09/2026**.

---

## Linha 6 — Magnetic Tape

**Produto:** **LTO-10** (Ultrium 10), geração corrente, lançada em 2025.

### Especificação (fonte primária: consórcio LTO)

| Item | Valor |
|---|---|
| Capacidade nativa | **30 TB** (também 40 TB numa variante) |
| Capacidade comprimida | 75 TB (100 TB na de 40 TB), a 2,5:1 |
| Taxa nativa | **400 MB/s** |
| Taxa comprimida | 1.200 MB/s (a 2,5:1, com FC 32 Gb) |
| Trilhas de dados | 15.104 (+68,5% sobre LTO-9) |
| Mídia | ferrita de bário dopada com estrôncio |
| Interface máxima | FC 32 Gb; também SAS 12 Gb |
| Compatibilidade | **sem retrocompatibilidade** com gerações anteriores |

https://www.lto.org/lto-10/

> **Discrepância a registrar:** o consórcio anunciou a especificação LTO-10
> prevendo até 40 TB nativos; o produto majoritariamente entregue é de 30 TB.
> Ambos existem no mercado.

### Cartuchos (mídia)

| SKU | Nativo | Preço | $/TB | $/KB | Estoque |
|---|---|---|---|---|---|
| **Quantum MR-L10MQN-01** | 30 TB | **$275,00** (lista $449) | $9,17 | **9,1667 × 10⁻⁹** | ✅ em estoque |
| HPE / IBM (variantes) | 30 TB | $263 – $295 | $8,77 – $9,83 | 8,77–9,83 × 10⁻⁹ | — |
| FujiFilm | 40 TB | $498,95 | $12,47 | 1,2474 × 10⁻⁸ | — |

https://www.backupworks.com/Quantum-LTO-10-Tape-Media.aspx

**Adotado:** Quantum MR-L10MQN-01 — SKU específico, preço confirmado, em
estoque. O cartucho de 40 TB é **pior** por KB que o de 30 TB.

### Drive: o custo fixo de entrada (decisão 0.6)

| Modelo | Interface | Preço |
|---|---|---|
| **SymplyPro LTO-10 Desktop SAS** | SAS 12 Gb | **$17.566** (mais barato) |
| SymplyPro LTO-10 Rackmount SAS | SAS 8644 | $19.518 |
| Qualstar Q-Series LTO-10 SAS | SAS 8644 | $23.509 |
| MagStor LTO-10 MAX | SAS | $23.999,99 |

https://www.backupworks.com/LTO-10-Tape-Drives.aspx ·
https://ltoworld.com/products/magstor-lto-10-30tb-full-height-sas-desktop-tape-drive-max-taa

**Um cartucho custa $275; o drive que o lê custa 64× isso.** É a razão pela
qual a decisão 0.6 existe.

### 🔑 Ponto de equilíbrio contra o disco

> A partir de quantos cartuchos o custo total (drive + N mídias) por TB fica
> abaixo do custo por TB do disco magnético?

| Referência de disco | $/TB do disco | Equilíbrio |
|---|---|---|
| Exos M 30 TB, **em estoque** ($1.779,99) | $59,33 | **12 cartuchos — 360 TB** |
| Exos M 32 TB, backorder ($843,99) | $26,37 | **35 cartuchos — 1,05 PB** |

Os pontos de indiferença exatos caem em N = 11,67 e N = 34,04. Os inteiros
acima são os primeiros em que a fita fica **efetivamente** mais barata — com 34
cartuchos ela ainda está marginalmente acima do disco ($26,39/TB contra
$26,37/TB).

**Enquadramento obrigatório (decisão 0.6):** isto responde *"a partir de que
volume a fita fica mais barata que o disco **para arquivamento**"* — não *"a
fita vence o disco"*. Separa as duas tecnologias cerca de seis ordens de
grandeza de access time.

**Observação:** o ponto de equilíbrio é altamente sensível ao preço do disco,
que está ele próprio inflado pelo choque de oferta. Sob preço de disco
normalizado, a fita só compensa a partir de ~1 PB. É uma conclusão mais
honesta do que um número único.

### Access time
Herdado † **10 s – 80 s**. Nenhum fabricante publica *load-to-ready*
nas fontes consultadas.

---

## Linha 7 — Tape jukebox

### Opção A — Quantum Scalar i3, LTO-9

| Item | Valor |
|---|---|
| Configuração | 25 slots + 1 drive IBM LTO-9 SAS meia-altura |
| Preço | **$11.495** (lista $19.335) — *"Now Shipping"* |
| Chassi sem drives | $3.759 (lista $5.630) |
| Capacidade nativa | 25 × 18 TB = **450 TB** |
| Banda agregada | 400 MB/s (1 drive) |
| Escala | 25 a 800 slots, 1 a 24 drives |
| Cartucho LTO-9 (Quantum MR-L9MQN-01, 18 TB) | $101,75 (lista $225), em estoque |

https://www.backupworks.com/Quantum-Scalar-i3-LTO-9.aspx ·
https://www.quantum.com/en/products/tape-storage/scalar-i3/ ·
https://www.backupworks.com/Quantum-LTO-9-Tape-media-MR-L9MQN-01.aspx

| | Preço | $/TB | $/KB |
|---|---|---|---|
| Vazio | $11.495,00 | $25,54 | 2,5544 × 10⁻⁸ |
| Cheio (+25 cartuchos) | $14.038,75 | $31,20 | 3,1197 × 10⁻⁸ |

### Opção B — Qualstar Q80, LTO-10

| Item | Valor |
|---|---|
| Configuração | 80 slots; **até 3** drives LTO-10 FH SAS na unidade base |
| Preço | **$32.327** (lista $35.267) — ✅ **em estoque** |
| Capacidade nativa | 80 × 30 TB = **2.400 TB** ✦ |
| Banda | **400 MB/s por drive**; nº de drives inclusos não declarado ✦ |

https://www.backupworks.com/LTO-10-Tape-Drives.aspx

| Configuração | Preço | Capacidade | $/TB | $/KB |
|---|---|---|---|---|
| Q80 vazio | $32.327,00 | 2.400 TB | $13,47 | 1,3470 × 10⁻⁸ |
| **Q80 cheio** (+80 cartuchos) | **$54.327,00** | 2.400 TB | $22,64 | **2,2636 × 10⁻⁸** |
| Q40 vazio | $26.833,00 | 1.200 TB | $22,36 | 2,2361 × 10⁻⁸ |
| Q40 cheio (+40 cartuchos) | $37.833,00 | 1.200 TB | $31,53 | 3,1528 × 10⁻⁸ |

A faixa de preço da linha, com as bibliotecas carregadas, é **$37.833 –
$54.327**. Pela regra da decisão 0.2 o **Q80 é o adotado**: 2,2636 × 10⁻⁸/KB
contra 3,1528 × 10⁻⁸ do Q40 — o slot adicional dilui o custo do chassi.

> ✦ **Correção.** Uma versão anterior deste arquivo afirmava que o Q80 vem
> **com 3 drives** e publicava banda agregada de 1.200 MB/s. A listagem diz
> *"can take **up to** 3 LTO-10 Full Height Drives in the base unit"* —
> capacidade, não inclusão. A aritmética confirma: um drive Qualstar LTO-10 FH
> SAS avulso custa **$23.509** na mesma página, de modo que três drives
> custariam $70.527 dentro de uma biblioteca de $32.327. Nenhuma fonte declara
> quantos acompanham, então publica-se a taxa **por drive**.
>
> A documentação da Qualstar também indica que habilitar a porta de I/O consome
> **10 slots**. Se aplicável à configuração cotada, a capacidade nativa cai para
> 2.100 TB e o preço/KB carregado sobe ~14%. Não confirmado.

---

## O erro `1,2 PB/sec` da Tabela 16.1 — sem explicação sustentada

A linha *Tape jukebox* do livro declara `Max Bandwidth` de
**250 MB/sec – 1,2 PB/sec**. O limite superior é implausível por ordens de
grandeza: 1,2 PB/s são 1,2 × 10⁶ GB/s, e um drive LTO da época sustentava
~250 MB/s, de modo que seriam necessários **milhões de drives** em paralelo.
**O erro é real e está confirmado contra o PDF do livro.**

> **Hipótese descartada (05/09).** Uma versão anterior deste arquivo propunha
> que o `1,2 PB/s` viesse de `1,2 GB/s`, com salto de prefixo, apoiando-se na
> banda agregada de 1.200 MB/s que se atribuía ao Qualstar Q80. A hipótese cai
> por dois motivos independentes:
>
> 1. **A base numérica não existe.** Os 1.200 MB/s vinham dos "3 drives" do
>    Q80, que a fonte não sustenta (ver ✦ acima).
> 2. **Anacronismo.** O LTO-10 foi lançado em **2025**; a Tabela 16.1 descreve
>    o mercado de **2014**. Nenhum autor escrevendo em 2014 poderia estar
>    olhando para a banda de uma biblioteca LTO-10.
>
> Em termos de 2014 a coincidência é banal: o próprio livro dá 250 MB/s por
> drive, e 4 ou 5 drives produzem "1,2 GB/s". Um valor que quase qualquer
> configuração gera não é evidência de origem.

O achado do **erro** vale por si e deve constar em "Considerações e dúvidas em
aberto". A **explicação** não deve ser publicada: sem errata do editor, a
origem é indeterminada.

---

## Hierarquia por preço/KB — as sete linhas

| Linha | Melhor $/KB | Produto |
|---|---|---|
| RAM | 2,7526 × 10⁻⁵ | RDIMM Samsung 16 GB |
| SSD | 2,0000 × 10⁻⁷ | 9100 PRO 2 TB |
| USB stick | 1,8225 × 10⁻⁷ | SDCZ890 2 TB |
| Óptico (mídia) | 1,2704 × 10⁻⁷ | M-DISC BDXL 100 GB |
| Disco magnético | 5,9333 × 10⁻⁸ | Exos M 30 TB (em estoque) |
| Jukebox | 1,347 – 3,120 × 10⁻⁸ | conforme opção e critério |
| **Fita (mídia)** | **9,1667 × 10⁻⁹** | LTO-10 30 TB |

A hierarquia é monotônica e coerente: da RAM à fita são **cerca de 3.000×**
— três ordens e meia de grandeza (10³·⁴⁸), não quatro. A fita é ~6,5× mais
barata por KB que o disco — mas só depois de pagar $17.566 de entrada.
