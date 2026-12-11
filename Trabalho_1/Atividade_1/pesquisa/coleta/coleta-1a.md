# Coleta — bloco 1a (RAM, SSD, USB stick)

Data da coleta: **05/09/2026**. Dados brutos, com fonte. O cálculo do
preço/KB está **pendente** das decisões abertas ao final deste arquivo.

---

## Linha 1 — Main Memory (RAM)

**Produto:** Samsung DDR5 ECC RDIMM, família **M321R**, DDR5-4800 (PC5-38400).

| SKU | Capacidade | Preço | $/GB |
|---|---|---|---|
| M321R2GA3BB6-CQK | 16 GB | $472,90 | $29,56 |
| M321R8GA0BB0-CQK | 64 GB | $2.245,00 | $35,08 |
| M321RYGA0BB0-CQK | 96 GB | $3.139,49 | $32,70 |

- **Faixa de capacidade da família (cotada):** 16–96 GB
- **Banda (por módulo):** 4800 MT/s × 8 bytes = **38,4 GB/s**
  *Nota de plataforma: em servidor de 12 canais, ≈ 460,8 GB/s agregados.*
- **Access time:** herdado † 30 ns (decisão 0.7)
- **Fonte de preço:** DatacenterDisk, tabela de $/GB de DDR5 ECC RDIMM,
  consultada em 05/09/2026 — https://datacenterdisk.com/server-ram/ddr5
  (a página declarava atualização de minutos antes da consulta)

### Faixa de mercado observada
$29,56 a $44,28 por GB, considerando todos os fabricantes listados
(Samsung, Kingston, Micron, SK hynix, A-Tech, NEMIX).

### ⚠ Efeito da decisão 0.3 nesta linha
96 GB anunciados são 96 **GiB** = 103.079.215.104 bytes.

| Cálculo | Preço/KB |
|---|---|
| Sem converter (96 × 10⁶ KB) | $3,2703 × 10⁻⁵ |
| **Convertendo (103.079.215 KB)** | **$3,0457 × 10⁻⁵** |

Diferença de **7,4%** — exatamente o erro que a exceção da RAM previne.

---

## Linha 2 — Flash Memory (SSD)

**Produto:** Samsung **9100 PRO**, PCIe 5.0 ×4, NVMe 2.0, M.2 2280, V-NAND TLC.

| SKU | Capacidade | Leitura seq. | Escrita seq. | Preço (venda) | Preço (lista) | $/GB (venda) |
|---|---|---|---|---|---|---|
| MZ-VAP1T0B/AM | 1 TB | 14.700 MB/s | 13.300 MB/s | $249,99 | $339,99 | $0,250 |
| MZ-VAP2T0B/AM | 2 TB | 14.700 MB/s | 13.400 MB/s | $399,99 | $679,99 | **$0,200** |
| MZ-VAP4T0B/AM | 4 TB | 14.800 MB/s | 13.400 MB/s | $1.175,00 | — | $0,294 |
| MZ-VAP8T0B/AM | 8 TB | 14.800 MB/s | 13.400 MB/s | $2.655,89 | $2.719,99 | $0,332 |

- **Access time:** herdado † 50 µs (decisão 0.7). O datasheet **não publica
  latência** — só IOPS aleatórios (1.850–2.200 KIOPS leitura, 2.600 KIOPS
  escrita). Confirma a premissa da decisão 0.7.
- **Banda:** valores de datasheet, rotulados **pico** (decisão 0.5). Medição
  do fabricante com FIO 3.33.
- **Fontes:**
  - Datasheet oficial Rev. 1.0 —
    https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_NVMe_SSD_9100_PRO_Datasheet_Rev.1.0.pdf
  - Preços Newegg, consultados em 05/09/2026:
    8 TB https://www.newegg.com/samsung-8tb-9100-pro-nvme-2-0/p/N82E16820147905 ·
    4 TB https://www.newegg.com/samsung-4tb-9100-pro-nvme-2-0/p/N82E16820147904 ·
    2 TB https://www.newegg.com/samsung-2tb-9100-pro-nvme-2-0/p/N82E16820147903 ·
    listagem geral https://www.newegg.com/p/pl?d=samsung+9100+pro

---

## Linha 3 — Flash Memory (USB stick)

**Produto:** SanDisk **Extreme PRO Flash Drive USB-C** — modelo **SDCZ890**,
USB 3.2 Gen 2.

| SKU | Capacidade | Leitura | Escrita | Preço | $/GB | Fonte do preço |
|---|---|---|---|---|---|---|
| SDCZ890-256G-G46 | 256 GB | 1.000 MB/s | 900 MB/s | não obtido | — | — |
| SDCZ890-512G-G46 | 512 GB | 1.000 MB/s | 900 MB/s | $149,95 | $0,2929 | Newegg, 05/09 |
| SDCZ890-1T00-G46 | 1 TB | 1.000 MB/s | 900 MB/s | $247,50 | $0,2475 | Newegg, 05/09 |
| SDCZ890-2T00-G46 | 2 TB | 1.000 MB/s | 900 MB/s | $364,50 | **$0,1822** | Amazon via PriceHistory, 04/09 |

- **Access time:** herdado † 100 µs (decisão 0.7)
- **Faixa de capacidade da linha:** 256 GB – 2 TB
- **Fontes:**
  - Página oficial SanDisk (produto ativo, 4 capacidades, taxas) —
    https://www.sandisk.com/products/usb-flash-drives/sandisk-extreme-pro-flash-drive-usb-c?sku=SDCZ890-1T00-G46
  - Newegg 1 TB — https://www.newegg.com/sandisk-extreme-pro-usb-c-1tb-usb-3-2-gen-2-black/p/0BD-000B-00Z38
  - Newegg 512 GB — https://www.newegg.com/sandisk-512gb-usb-3-2-gen-2-black/p/0BD-000B-00Z51
  - PriceHistory 2 TB (04/09/2026) — https://pricehistory.app/p/sandisk-2tb-extreme-pro-flash-drive-usb-7y3DQCSj

**Lacuna declarada:** o preço do SKU de 256 GB não foi obtido. Não afeta o
preço/KB, que usa o melhor da linha (2 TB), mas o limite inferior da faixa de
preço fica em aberto.

**Ressalva de fonte:** o preço do SKU de 2 TB vem de rastreador de preços
(PriceHistory), não da página do varejista, e é de **04/09** — um dia fora
do resto. Fonte secundária, marcada como tal.

### Duas escolhas descartadas antes desta

| Produto | Motivo do descarte | Evidência |
|---|---|---|
| Kingston DataTraveler Max | Fora de linha | B&H "No Longer Available"; 0 resultados na Newegg; fora de estoque em Walmart e Staples; ausente da linha corrente da Kingston |
| SanDisk Extreme PRO **SDCZ880** (USB-A) | Descontinuado | B&H marca "Discontinued"; Best Buy: "no longer available in new condition" ($287,45 registrado) |

Links no histórico de fontes. O SDCZ890 é a geração corrente da mesma família,
e **dobra** as taxas do SDCZ880: 1.000/900 MB/s contra 420/380 MB/s.

> **Achado, paralelo ao do óptico.** Foram necessárias três tentativas para
> achar um pen drive de alto desempenho ainda em linha. A categoria migrou
> para SSD com ponte USB — a própria SanDisk classifica o SDCZ880 como
> *"Solid State Flash Drive"*, e a SK hynix descreve a Tube T31 como
> *"stick type SSD with DRAM"*. O que restou como pen drive tradicional
> ficou em ~200 MB/s e em geral **não publica taxa de escrita**, justamente a
> coluna que o enunciado manda separar.

---

## Preço/KB — cálculo pela regra vigente

Regra (decisão 0.2, 2ª revisão): **melhor $/KB da linha de produto**, não o
maior SKU. As duas primeiras linhas mostram por que a mudança era necessária —
o melhor SKU cai em posições diferentes em cada uma.

| Linha | Melhor SKU | Preço/KB | Onde caiu o melhor |
|---|---|---|---|
| RAM (M321R) | **16 GB** | **$2,7526 × 10⁻⁵** | o **menor** da família |
| SSD (9100 PRO) | **2 TB** | **$2,0000 × 10⁻⁷** | o **segundo menor** de quatro |
| USB (SDCZ890) | **2 TB** | **$1,8225 × 10⁻⁷** | o **maior** da linha |

Em três linhas, três posições diferentes. Se a regra fosse "maior SKU", a RAM
sairia **10,6%** mais cara e o SSD **66%** mais caro do que a tecnologia de
fato oferece.

Detalhamento da RAM, com a conversão GiB da decisão 0.3 aplicada aos dois lados:

| SKU | Preço/KB | Razão vs. 16 GB |
|---|---|---|
| 16 GB — $472,90 | 2,75264 × 10⁻⁵ | — (adotado) |
| 64 GB — $2.245,00 | 3,26691 × 10⁻⁵ | 1,187× → 18,7% |
| **96 GB — $3.139,49** | **3,04571 × 10⁻⁵** | **1,106× → 10,6%** |

A regra descartada selecionaria o SKU de **maior capacidade** (96 GB), não o de
pior preço/KB (64 GB).

### Observação para a análise

O pen drive ficou **mais barato por KB que o SSD NVMe** ($1,82 × 10⁻⁷ contra
$2,00 × 10⁻⁷). Em 2014 a distância entre as duas linhas era muito maior. É
consequência da convergência tecnológica descrita acima: as duas linhas hoje
são NAND TLC com controlador, separadas pela interface, não pela mídia.

---

## O resultado da RAM, e a ressalva que ele exige

| | $/GB |
|---|---|
| Tabela 16.1 (2014), extremos da faixa | ~$20 a ~$25 |
| RDIMM DDR5 hoje (05/09/2026) | **$29,56 a $44,28** |

Em valores **nominais**, o preço por GB de memória **subiu** em doze anos.
Isso contradiz a afirmação do livro, na mesma página da tabela: *"Cost of
storage is generally going down at all levels of this hierarchy."*

**Mas a comparação nominal é insuficiente.** Corrigindo pela inflação
acumulada do dólar entre 2014 e 2026, os $20–25 de 2014 equivalem a algo
próximo de $27–34 de hoje. Em termos reais, portanto, o preço não subiu tanto
— ficou entre estável e moderadamente maior.

A conclusão defensável é a mais fraca e a mais sólida: **o preço por GB de RAM
não caiu em doze anos**, ao contrário de todas as outras linhas da tabela e ao
contrário do que o livro afirma. A causa é documentada: a demanda de data
center para IA absorveu a produção de DRAM.

Publicar a versão nominal sem a ressalva de inflação seria exagerar o achado —
e é o primeiro lugar onde um oponente de debate atacaria.
