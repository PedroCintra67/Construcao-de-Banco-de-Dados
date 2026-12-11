# Coleta — bloco 1b (disco magnético, óptico)

Data da coleta: **05/09/2026**.

---

## Linha 4 — Magnetic Disk

**Produto:** Seagate **Exos M** (HAMR), SATA 6 Gb/s, 7200 RPM, cache 512 MB.
Família de quatro capacidades.

### Especificação (fonte primária)

| Capacidade | Taxa sustentada (OD) | Latência média | Seek médio |
|---|---|---|---|
| 24 TB | 240 MB/s | 4,16 ms | **não publicado** |
| 28 TB | 270 MB/s | 4,16 ms | **não publicado** |
| 30 TB | 275 MB/s (262 MiB/s) | 4,16 ms | **não publicado** |
| 32 TB | 285 MB/s | 4,16 ms | **não publicado** |

IOPS aleatório 4K QD16: 170 leitura / 350 escrita. Potência 6,9 W ocioso,
9,5 W máx.

> **Atribuição:** o **datasheet** cobre apenas **30 TB e 28 TB**. As linhas de
> **32 TB e 24 TB** vêm do **Product Manual**, que cobre as quatro capacidades.

- Datasheet Exos M v2 (30 e 28 TB) —
  https://www.seagate.com/content/dam/seagate/en/content-fragments/products/datasheets/exos-m-v2/exos-m-v2-DS2045-3-2506-en_US.pdf
- Product Manual SATA 32/30/28/24 TB, Rev. D, ago/2025 (as quatro capacidades) —
  https://www.seagate.com/content/dam/seagate/assets/support/internal-hard-drives/enterprise-hard-drives/exos-m/_shared/files/Seagate_Exos_M_SATA_Product_Manual_32-30-28-24TB_210048100D.pdf

> **Nota:** a taxa sustentada é especificada na borda externa (*OD*). Na borda
> interna é menor — o disco é mais lento à medida que se enche. Declarar.

### ⚠ A derivação da decisão 0.7 não pode ser feita

O disco magnético era a **única** linha em que se pretendia derivar o access
time, por `seek médio + meia rotação`. **A Seagate não publica seek médio** —
nem no datasheet, nem no Product Manual.

Verificação adicional: o Product Manual do **Exos X18** (geração anterior, CMR,
não HAMR) **também não publica**. Portanto não é omissão recente nem específica
do HAMR; é prática consolidada nesta linha de produto.

O que a Seagate publica é a **latência média de 4,16 ms**, que é a meia rotação
a 7200 RPM (60 ÷ 7200 ÷ 2 = 4,16 ms) — ou seja, apenas **um** dos dois termos
da soma.

### ⚠ 4,16 ms é idêntico a 2014

7200 RPM é padrão da classe há mais de duas décadas. A componente rotacional
do access time **não mudou nada** desde a Tabela 16.1. Todo ganho de HDD no
período veio de densidade e de taxa sequencial, nenhum de latência.

### Consequência para a janela de leitura integral

| | Capacidade | Taxa | Tempo para ler o disco inteiro |
|---|---|---|---|
| Livro (2014) | 8 TB | 200 MB/s | **11,1 h** |
| Exos M | 30 TB | 275 MB/s | **30,3 h** |
| Exos M | 32 TB | 285 MB/s | **31,2 h** |

Capacidade cresceu 4×; taxa sequencial cresceu 1,4×. O tempo para varrer o
disco inteiro cresceu **2,73×** no SKU de 30 TB e **2,81×** no de 32 TB — quase
o triplo. É material direto para a seção do Gerente de
Armazenamento: janelas de *rebuild* de RAID, backup completo e verificação de
integridade escalam com esse número, não com a densidade.

### Preços observados (05/09/2026)

| SKU | Preço | $/TB | $/KB | Situação | Fonte |
|---|---|---|---|---|---|
| 32 TB ST32000NM004K | $843,99 | $26,37 | 2,6375 × 10⁻⁸ | **backorder** | CDW |
| 32 TB ST32000NM004K | $1.279,99 | $40,00 | 4,0000 × 10⁻⁸ | sem estoque | Best Buy |
| 30 TB ST30000NM004K | $1.199,99 | $40,00 | 4,0000 × 10⁻⁸ | sem estoque | Best Buy |
| 28 TB ST28000NM003K | $1.119,99 | $40,00 | 4,0000 × 10⁻⁸ | indisponível | Best Buy (06/09) |
| 30 TB ST30000NM004K | $1.779,99 | $59,33 | 5,9333 × 10⁻⁸ | **em estoque** | Newegg |
| 30 TB ST30000NM004K | $2.250,00 | $75,00 | 7,5000 × 10⁻⁸ | **em estoque, novo** | ServerSupply |

- CDW 32 TB — https://www.cdw.com/product/seagate-exos-m-hard-drive-enterprise-32-tb-sata-6gb-s/9025430
- Best Buy 32 TB — https://www.bestbuy.com/product/seagate-exos-m-32tb-internal-hard-drive/BG2Q5FSVPH/sku/12218551
- Best Buy 30 TB — https://www.bestbuy.com/product/seagate-exos-m-30tb-internal-hard-drive/J37C5H5T8F/sku/12320170
- Best Buy 28 TB — https://www.bestbuy.com/product/seagate-exos-m-28tb-internal-hard-drive/J37C5H5TG3/sku/10141462

> A Best Buy precifica as três capacidades a exatamente **$40,00/TB**, o que
> sugere tabela linear por capacidade e não preço de mercado.
- Newegg 30 TB — https://www.newegg.com/seagate-exos-m-st30000nm004k-30tb-hard-drive-for-enterprise-storage-7200-rpm/p/N82E16822185114
- ServerSupply 30 TB — https://www.serversupply.com/HARD%20DRIVES/SATA-6GBPS/30TB-7200RPM/SEAGATE/ST30000NM004K_401880.htm

**Dispersão correlacionada com disponibilidade**, medida corretamente **dentro
de cada SKU**:

| SKU | Menor | Maior | Razão |
|---|---|---|---|
| ST30000NM004K (30 TB) | $1.199,99 (sem estoque) | $2.250,00 (em estoque) | **1,88×** |
| ST32000NM004K (32 TB) | $843,99 (backorder) | $1.279,99 (sem estoque) | **1,52×** |
| Só entre listagens **com estoque** (30 TB) | $1.779,99 | $2.250,00 | 1,26× |

A razão extrema entre as duas pontas da tabela ($843,99 a $2.250,00) é **2,67×**,
mas atravessa **capacidades diferentes** — é diferença de produto, não dispersão
de preço, e não deve ser citada como tal.

Mesmo corrigida, 1,88× dentro do mesmo part number é dispersão anormal para
varejo, e o sentido se mantém: o preço baixo está indisponível, o alto está em
estoque. Ressalva: as listagens "com estoque" são de **terceiros em
marketplace** (*Core X*, 4,3 estrelas, 6 avaliações), o que introduz
variabilidade de vendedor além da variabilidade de mercado.

### ✅ Valores adotados para a tabela

- **Preço:** $1.779,99 (Exos M 30 TB, Newegg, menor preço **com estoque**),
  pela sub-regra de disponibilidade da decisão 0.9. Faixa completa
  $843,99–$2.250,00 em nota, com a situação de estoque de cada listagem.
- **Preço/KB:** **5,9333 × 10⁻⁸**
- **Access time:** herdado † **10 ms**, com nota declarando os **4,16 ms** de
  latência rotacional publicados — idênticos a 2014.
- **Banda:** 275 MB/s sustentada na borda externa (30 TB).

---

## Linha 5 — Optical Storage

**Mídia:** Verbatim **M-DISC BDXL 100 GB**, 6x, spindle de 25 (SKU 98914).
**Leitor/gravador:** Pioneer **BDR-X13U-S**, externo USB 3.2 Gen 1, com suporte
a M-DISC e BDXL.

### Especificação

| Item | Valor | Origem |
|---|---|---|
| Capacidade por disco | 100 GB | Verbatim |
| Velocidade de gravação da mídia | 6x = **27,0 MB/s** | Verbatim |
| Gravação BD-R TL (= BDXL) do drive | 8x = **36,0 MB/s** | Pioneer (oficial) |
| **Leitura** | **não publicada pelo fabricante** | Pioneer (oficial) |
| Vida útil projetada | várias centenas de anos (ISO/IEC 16963) | Verbatim |

Conversão adotada: **1x BD = 4,5 MB/s** (36 Mbit/s), declarada na metodologia.

> **Validação da constante:** os `72 MB/s` da Tabela 16.1 original são
> exatamente **16x** nessa conversão. Confirma que o livro usou a mesma
> referência e que a conversão está correta.

### Preço

| Item | Preço | Unitário | $/GB | $/KB |
|---|---|---|---|---|
| M-DISC BDXL 100 GB, **25un** (98914) | $317,61 | **$12,70/disco** | $0,1270 | **1,2704 × 10⁻⁷** |
| M-DISC BDXL 100 GB, **5un** (98913) | $74,95 | $14,99/disco | $0,1499 | 1,4990 × 10⁻⁷ |
| Pioneer BDR-X13U-S | **$230,00** (fabricante) | — | — | — |

- Verbatim 98914, especificação — https://www.verbatim.com/en/m-disc/products/98914-m-disc-bdxl-100gb-6x-with-branded-surface-25pk-spindle
- B&H, spindle 25un, em estoque — https://www.bhphotovideo.com/c/product/1193057-REG/verbatim_98914_bdxl_100gb_4x_m_disc.html
- B&H, caixa 5un, em estoque (06/09) — https://www.bhphotovideo.com/c/product/1193056-REG/verbatim_98913_bdxl_100gb_4x_m_disc.html
- Pioneer BDR-X13U-S, **página oficial do fabricante** ($230,00) — https://usa.pioneer/products/bdr-x13u-s
- Pioneer BDR-X13U-S, Walmart ($259,93, **sem estoque**) — https://www.walmart.com/ip/Pioneer-BDR-X13U-S-USB-3-2-Gen1-External-Blu-Ray-BD-DVD-CD-Writer-Black/2653385118
- Pioneer BDR-X13U-S, B&H (*"No Longer Available"*) — https://www.bhphotovideo.com/c/product/1744100-REG/pioneer_bdr_x13u_s_external_hh_bd_dvd_cd_writer.html

**Aplicação da decisão 0.6:** o preço/KB usa **apenas a mídia**, mantendo preço
e capacidade no mesmo denominador. O gravador é **custo fixo de entrada de
$230,00** (preço do fabricante, decisão 0.9), declarado na linha e não diluído
na razão.

**A Pioneer saiu da categoria.** A página oficial do BDR-X13U-S registra que a
empresa **encerrou a comercialização de drives ópticos**, mantendo apenas
garantia e suporte dos aparelhos já vendidos. Somado ao encerramento do Optical
Disc Archive e do Blu-ray gravável pela Sony, são **dois fabricantes de
referência saindo da categoria**. A linha óptica não é um preço que mudou — é
uma categoria sendo desmontada.

**Correção de fonte:** a velocidade de leitura de 54 MB/s (12x) publicada numa
versão anterior deste arquivo **não tem fonte do fabricante**. A Pioneer não
publica taxa de leitura para nenhum formato. Os 12x vinham da ficha de um
varejista e se referiam a **BD-ROM SL** — mídia prensada de camada simples, e
não a BDXL M-DISC gravável desta linha. A célula passa a declarar
"não publicado".

---

## Hierarquia por preço/KB, até aqui

| Linha | Melhor $/KB | Produto |
|---|---|---|
| RAM | 2,7526 × 10⁻⁵ | RDIMM 16 GB |
| SSD | 2,0000 × 10⁻⁷ | 9100 PRO 2 TB |
| USB stick | 1,8225 × 10⁻⁷ | SDCZ890 2 TB |
| **Óptico (mídia)** | **1,2704 × 10⁻⁷** | M-DISC BDXL |
| **Disco magnético** | **5,9333 × 10⁻⁸** | Exos M 30 TB, preço adotado |

Disco magnético é **2,14× mais barato por KB** que a mídia óptica, e **3,37×**
mais barato que o SSD.

> Uma versão anterior desta seção usava 2,6375 × 10⁻⁸ — o preço do 32 TB **em
> backorder**, que a sub-regra de disponibilidade da decisão 0.9 descarta e que
> a seção de valores adotados, logo acima, já rejeitava. Com aquele valor os
> múltiplos saíam **4,8×** e **7,6×**, o dobro dos corretos.

---

## O contexto de mercado, que virou a tese do trabalho

Não é só a RAM. **O armazenamento inteiro está sob aperto de oferta em 2026,
puxado por infraestrutura de IA.**

| Evidência | Fonte |
|---|---|
| Western Digital **esgotada de HDD para todo o ano de 2026**; CEO Irving Tan: *"we're pretty much sold out for calendar 2026"*. Acordos de longo prazo já fechados para 2027 e 2028 | Tom's Hardware |
| Preços de HDD **+46% desde setembro de 2025** | Tom's Hardware |
| Nuvem responde por **89% da receita** da WD; consumidor, 5% | Tom's Hardware |
| Kits DDR5 de 32 GB saíram de ~$100 para $399–$479; escassez global de DRAM, alívio previsto só em 2027 | Newegg Insider |
| Preços de memória de servidor com projeção de dobrar em 2026 | Network World |

- https://www.tomshardware.com/pc-components/hdds/western-digital-is-already-sold-out-of-hard-drives-for-all-of-2026-chief-says-some-long-term-agreements-for-2027-and-2028-already-in-place
- https://www.theregister.com/on-prem/2026/02/20/ai-blamed-again-as-hard-drives-are-sold-out-for-this-year/4285453
- https://www.newegg.com/insider/ddr5-price-crisis-buying-guide-2026/
- https://www.networkworld.com/article/4093752/server-memory-prices-could-double-by-2026-as-ai-demand-strains-supply.html

### Por que isso é a tese, e não uma nota de rodapé

O livro afirma, na mesma página da Tabela 16.1: *"Cost of storage is generally
going down at all levels of this hierarchy."*

A tabela de 2026 é uma **fotografia tirada durante um choque de oferta**. Isso
não invalida a atualização — mas a atualização deixa de ser "os preços caíram,
eis os novos números" e passa a ser uma pergunta mais interessante: **o que
acontece com o planejamento de armazenamento de um SBD quando a premissa de
custo declinante deixa de valer?**

A dispersão de **1,88× dentro do mesmo part number** de HDD, correlacionada com
estoque, é a evidência mais direta disso dentro dos nossos próprios dados.
