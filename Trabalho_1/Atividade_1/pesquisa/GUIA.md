# Guia de coleta

## Regra

Nenhum número entra numa tabela sem a fonte e a data ao lado.
Especificação vem de datasheet do fabricante; preço vem de página de varejo.
No site do fabricante, procure "Product Brief" ou "Product Specification" —
a página de loja costuma trazer número de marketing.
Não achou? Escreve "não encontrado" — o enunciado autoriza herdar o access
time da Tabela 16.1 nesse caso.

## Decidir antes de coletar

Moeda e mercado · qual preço da faixa · KB (1000) ou KiB (1024) ·
data de corte das cotações · banda de pico ou sustentada ·
preço da mídia inclui o leitor?

Registrar quem decidiu e por quê no `postmortem.md`.

## Onde estão as especificações

| Interface | Órgão |
|---|---|
| USB | USB-IF — USB Implementers Forum |
| SATA, eSATA, SATA Express | SATA-IO — Serial ATA International Organization |
| PCIe | PCI-SIG |
| NVMe, NVMe-oF | NVM Express, Inc. |
| SCSI, SAS | Comitê T10 (INCITS) |
| Fibre Channel, FCoE | Comitê T11 (INCITS) |
| iSCSI | IETF — RFC 7143 e correlatas |
| FireWire | IEEE 1394 |
| InfiniBand | IBTA — InfiniBand Trade Association |
| LTO | LTO Program / Ultrium |

Várias dessas normas são pagas ou exigem associação. Onde for preciso usar
documentação de fabricante ou fonte secundária, declarar na metodologia.

## Armadilhas de unidade

MB/s × Mb/s (fator 8) · KB × KiB · capacidade de fita nativa × comprimida
(2,5:1) · taxa bruta × taxa após codificação de linha (8b/10b, 128b/130b) ·
banda sequencial × IOPS aleatório · pico com cache SLC × sustentado.

## Registro de fontes

Consultas de 05/09/2026, salvo indicação. Coluna "Serviu?": ✅ o dado entrou no
trabalho · ⛔ o dado **descartou** um candidato · ◐ serviu parcialmente.

### Fonte primária — o livro

| # | O que buscava | URL / referência | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 1 | Tabela 16.1 original: moeda, notas de rodapé, valores de 2014 | `EN_Fundamentals_of_Database_Systems.pdf`, p. 545 (PDF 576) | 05/09 | Daniel | ✅ confirmou USD, a nota *"commodity online marketplaces"*, o critério *"popular units"* e o erro de banda do jukebox |

### Linha 1 — RAM

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 2 | Preço de DDR5 ECC RDIMM por SKU | https://datacenterdisk.com/server-ram/ddr5 | 05/09 | Daniel | ✅ três SKUs Samsung. **Fonte secundária** — é rastreador, não varejista |
| 3 | Contexto da crise de DRAM | https://www.newegg.com/insider/ddr5-price-crisis-buying-guide-2026/ | 05/09 | Daniel | ✅ $100 → $399–479; também dá o $/GB de consumo usado na contra-leitura |
| 4 | Memória de servidor sob demanda de IA | https://www.networkworld.com/article/4093752/server-memory-prices-could-double-by-2026-as-ai-demand-strains-supply.html | 05/09 | Daniel | ✅ contexto |

### Linha 2 — SSD

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 5 | Especificação por capacidade do 9100 PRO | https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_NVMe_SSD_9100_PRO_Datasheet_Rev.1.0.pdf | 05/09 | Daniel | ✅ leitura/escrita por SKU; **confirmou que não há latência publicada, só IOPS** |
| 6 | Preço 8 TB | https://www.newegg.com/samsung-8tb-9100-pro-nvme-2-0/p/N82E16820147905 | 05/09 | Daniel | ✅ |
| 7 | Preço 4 TB | https://www.newegg.com/samsung-4tb-9100-pro-nvme-2-0/p/N82E16820147904 | 05/09 | Daniel | ✅ |
| 8 | Preço 2 TB (SKU do cálculo) | https://www.newegg.com/samsung-2tb-9100-pro-nvme-2-0/p/N82E16820147903 | 05/09 | Daniel | ◐ preço obtido; a leitura "lista $679,99" **não foi reproduzida** na conferência de 06/09 |
| 9 | Preços de todas as capacidades | https://www.newegg.com/p/pl?d=samsung+9100+pro | 05/09 | Daniel | ✅ |

### Linha 3 — USB stick (duas escolhas descartadas antes da adotada)

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 10 | Especificação do Kingston DataTraveler Max | https://www.kingston.com/datasheets/DTMAX_en.pdf | 05/09 | Daniel | ◐ spec obtida; produto depois descartado |
| 11 | Disponibilidade do DT Max | https://www.bhphotovideo.com/c/product/1714130-REG/kingston_dtmaxa_1tb_1tb_datatraveler_max_usb.html | 05/09 | Daniel | ⛔ *"No Longer Available"* |
| 12 | Disponibilidade do DT Max | https://www.newegg.com/p/pl?d=datatraveler+max | 05/09 | Daniel | ⛔ **0 resultados** |
| 13 | Disponibilidade do DT Max | https://www.walmart.com/ip/The-Kingston-DataTraveler-Max-512GB-USB-3-2-Gen-2-Flash-Drive-DTMAXA-512GB/1654856616 | 05/09 | Daniel | ⛔ fora de estoque nas três capacidades |
| 14 | Disponibilidade do DT Max | https://www.staples.com/kingston-datatraveler-max-512gb-usb-3-2-type-a-flash-drive-red-dtmaxa-512gb/product_TS16698525 | 05/09 | Daniel | ⛔ fora de estoque |
| 15 | DT Max na linha corrente da Kingston | https://kingston.com/en/usb-flash-drives/datatraveler-max-usb-c-flash-drive?capacity=1tb | 05/09 | Daniel | ⛔ **ausente** do catálogo de 1 TB |
| 16 | Disponibilidade do SanDisk SDCZ880 (2ª tentativa) | https://www.bhphotovideo.com/c/product/1631294-REG/sandisk_sdcz880_1t00_a46_1tb_cruzer_extreme_pro.html | 05/09 | Daniel | ⛔ marcado *"Discontinued"* |
| 17 | Disponibilidade do SDCZ880 | https://www.bestbuy.com/product/sandisk-extreme-pro-1tb-usb-3-2-gen-1-type-a-flash-drive-1-tb-usb-3-2-gen-1-type-a-420-mb-s-read-speed-380-unknown/JXJ62C9WQH | 05/09 | Daniel | ⛔ *"no longer available in new condition"* |
| 18 | Produto ativo da família (3ª tentativa) | https://www.sandisk.com/products/usb-flash-drives/sandisk-extreme-pro-flash-drive-usb-c?sku=SDCZ890-1T00-G46 | 05/09 | Daniel | ✅ **SDCZ890 ativo**, 4 capacidades, 1.000/900 MB/s |
| 19 | Preço 1 TB | https://www.newegg.com/sandisk-extreme-pro-usb-c-1tb-usb-3-2-gen-2-black/p/0BD-000B-00Z38 | 05/09 | Daniel | ✅ |
| 20 | Preço 512 GB | https://www.newegg.com/sandisk-512gb-usb-3-2-gen-2-black/p/0BD-000B-00Z51 | 05/09 | Daniel | ✅ |
| 21 | Preço 2 TB (SKU do cálculo) | https://pricehistory.app/p/sandisk-2tb-extreme-pro-flash-drive-usb-7y3DQCSj | 04/09 | Daniel | ◐ **fonte secundária**, um dia fora da janela |

### Linha 4 — Disco magnético

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 22 | Especificação do Exos M | https://www.seagate.com/content/dam/seagate/en/content-fragments/products/datasheets/exos-m-v2/exos-m-v2-DS2045-3-2506-en_US.pdf | 05/09 | Daniel | ◐ cobre **só 30 e 28 TB** |
| 23 | Seek médio e as 4 capacidades | https://www.seagate.com/content/dam/seagate/assets/support/internal-hard-drives/enterprise-hard-drives/exos-m/_shared/files/Seagate_Exos_M_SATA_Product_Manual_32-30-28-24TB_210048100D.pdf | 05/09 | Daniel | ✅ as 4 capacidades e 4,16 ms; **seek médio não publicado** |
| 24 | Controle: o Exos X18 publica seek? | https://www.seagate.com/www-content/product-content/enterprise-hdd-fam/exos-x18/_shared/en-us/docs/100865854a.pdf | 05/09 | Daniel | ✅ **também não publica** — confirma que é prática da linha |
| 25 | Preço 30 TB (adotado) | https://www.newegg.com/seagate-exos-m-st30000nm004k-30tb-hard-drive-for-enterprise-storage-7200-rpm/p/N82E16822185114 | 05/09 | Daniel | ✅ menor preço com estoque; vendedor terceiro (*Core X*) |
| 26 | Preço 32 TB | https://www.cdw.com/product/seagate-exos-m-hard-drive-enterprise-32-tb-sata-6gb-s/9025430 | 05/09 | Daniel | ✅ backorder |
| 27 | Preço 30 TB | https://www.bestbuy.com/product/seagate-exos-m-30tb-internal-hard-drive/J37C5H5T8F/sku/12320170 | 05/09 | Daniel | ✅ sem estoque |
| 28 | Preço 32 TB | https://www.bestbuy.com/product/seagate-exos-m-32tb-internal-hard-drive/BG2Q5FSVPH/sku/12218551 | 05/09 | Daniel | ✅ sem estoque |
| 29 | Preço 30 TB | https://www.serversupply.com/HARD%20DRIVES/SATA-6GBPS/30TB-7200RPM/SEAGATE/ST30000NM004K_401880.htm | 05/09 | Daniel | ✅ novo, em estoque |
| 30 | Contexto de escassez de HDD | https://www.tomshardware.com/pc-components/hdds/western-digital-is-already-sold-out-of-hard-drives-for-all-of-2026-chief-says-some-long-term-agreements-for-2027-and-2028-already-in-place | 05/09 | Daniel | ✅ +46% desde set/2025; WD esgotada |

### Linha 5 — Óptico

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 31 | Especificação da mídia M-DISC BDXL | https://www.verbatim.com/en/m-disc/products/98914-m-disc-bdxl-100gb-6x-with-branded-surface-25pk-spindle | 05/09 | Daniel | ✅ 100 GB, 6x, ISO/IEC 16963 |
| 32 | Preço da mídia | https://www.bhphotovideo.com/c/product/1193057-REG/verbatim_98914_bdxl_100gb_4x_m_disc.html | 05/09 | Daniel | ✅ $317,61 / 25un, em estoque |
| 33 | Preço e taxas do gravador | https://usa.pioneer/products/bdr-x13u-s | 06/09 | Daniel | ✅ $230,00; 8x em BD-R TL; **não publica leitura**; **Pioneer encerrou a venda de drives ópticos** |
| 34 | Disponibilidade do gravador | https://www.walmart.com/ip/Pioneer-BDR-X13U-S-USB-3-2-Gen1-External-Blu-Ray-BD-DVD-CD-Writer-Black/2653385118 | 05/09 | Daniel | ◐ $259,93, **sem estoque** |
| 35 | Situação do arquivamento óptico profissional | https://en.wikipedia.org/wiki/Optical_Disc_Archive | 05/09 | Daniel | ✅ Sony descontinuou o ODA (2023/2024) |
| 36 | Saída da Sony do Blu-ray gravável | https://www.techspot.com/news/103709-sony-killing-off-recordable-blu-ray-bidding-farewell.html | 05/09 | Daniel | ✅ |

### Linhas 6 e 7 — Fita e jukebox

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 37 | Especificação LTO-10 | https://www.lto.org/lto-10/ | 05/09 | Daniel | ✅ 30/40 TB, 400 MB/s nativa, sem retrocompatibilidade |
| 38 | Preço do cartucho LTO-10 | https://www.backupworks.com/Quantum-LTO-10-Tape-Media.aspx | 05/09 | Daniel | ✅ $275,00, em estoque |
| 39 | Preço de drives LTO-10 e bibliotecas | https://www.backupworks.com/LTO-10-Tape-Drives.aspx | 05/09 e 06/09 | Daniel | ✅ drive avulso $17.566–$26.466; Qualstar Q80. **Releitura em 06/09 corrigiu "3 drives inclusos" para "até 3"** |
| 40 | Preço de drive LTO-10 | https://ltoworld.com/products/magstor-lto-10-30tb-full-height-sas-desktop-tape-drive-max-taa | 05/09 | Daniel | ✅ |
| 41 | Preço do cartucho LTO-9 | https://www.backupworks.com/Quantum-LTO-9-Tape-media-MR-L9MQN-01.aspx | 05/09 | Daniel | ✅ $101,75 |
| 42 | Preço e configuração do Scalar i3 | https://www.backupworks.com/Quantum-Scalar-i3-LTO-9.aspx | 05/09 | Daniel | ◐ candidato **não adotado**; serviu para a aritmética que refutou os "3 drives" do Q80 |
| 43 | Escala do Scalar i3 | https://www.quantum.com/en/products/tape-storage/scalar-i3/ | 05/09 | Daniel | ✅ 25–800 slots, 1–24 drives |

### Discussão 3 — bloco 2a (Família USB)

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 51 | Histórico de versões e taxas USB 1.x/2.0 | https://www.usb.org/document-library/usb-20-specification | 06/09 | Daniel | ✅ confirma 480 Mbit/s High Speed |
| 52 | Consolidação de datas/taxas de todas as gerações USB | https://en.wikipedia.org/wiki/USB | 06/09 | Daniel | ✅ **fonte secundária** — tabela de versões, cita USB-IF |
| 53 | Datas de lançamento USB 1.0/1.1 | https://knowledge.cambrionix.com/Content/Articles/USB/Overview-of-USB-Versions.htm | 06/09 | Daniel | ◐ apoio, fonte secundária |
| 54 | Encoding e taxa útil das gerações SuperSpeed (3.0/3.1/3.2) | https://en.wikipedia.org/wiki/USB_3.0 | 06/09 | Daniel | ✅ **fonte secundária** — inclui a tabela de nomenclatura USB 3.2 (Gen1×1/2×1/2×2); pendente de conferência contra o PDF primário da USB-IF |
| 55 | Anúncio oficial do USB4 Version 2.0 (80 Gbps, PAM-3) | https://usb.org/sites/default/files/2022-10/USB-IF%20USB%2080Gbps%20Announcement_FINAL_v2.pdf | 06/09 | Daniel | ✅ confirma PAM-3, compatibilidade, sem detalhar eficiência de codificação |
| 56 | Página oficial da especificação USB4 v2.0 | https://www.usb.org/document-library/usb4r-specification-v20 | 06/09 | Daniel | ◐ referência — PDF completo não baixado (exige aceite de licença) |
| 57 | Modos, cabos e datas do USB4 (v1.0 e v2.0) | https://en.wikipedia.org/wiki/USB4 | 06/09 | Daniel | ✅ **fonte secundária** — tabela de modos e comprimento de cabo por tipo |

### Discussão 3 — bloco 2b (Família ATA)

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 58 | Taxa e throughput do SATA rev. 3.0 | https://sata-io.org/sites/default/files/documents/SATA-Revision-3.0-FAQ-FINAL.pdf | 06/09 | Daniel | ✅ **fonte primária (SATA-IO)** — publica 6 Gb/s → 600 MB/s e a ressalva de handshaking; retrocompatibilidade com 3 e 1,5 Gb/s |
| 59 | Distância, conector e taxas do eSATA | https://sata-io.org/developers/sata-ecosystem/esata | 06/09 | Daniel | ✅ **fonte primária (SATA-IO)** — 2 m, hot-plug, Gen1m/Gen2m, 5.000 × 50 ciclos de inserção |
| 60 | Datas das revisões, 8b/10b e cabo interno | https://en.wikipedia.org/wiki/SATA | 06/09 | Daniel | ✅ **secundária** — 2003/2004/2009, 150/300/600 MB/s, cabo interno de 1 m |
| 61 | Configuração e status comercial do SATA Express | https://en.wikipedia.org/wiki/SATA_Express | 06/09 | Daniel | ✅ **secundária** — 2013 (rev. 3.2), 2 pistas PCIe, 1.000 e 1.969 MB/s, abandono em favor de M.2/NVMe |

### Discussão 3 — bloco 2c (Família SCSI)

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 62 | Hot-plug é previsto na norma do SCSI paralelo? | https://www.t10.org/ftp/t10/document.94/94-230r2.pdf | 06/09 | Daniel | ✅ **fonte primária (T10)** — declara que o hot swap "não foi plenamente atendido pela SCSI-3 SPI"; fecha a célula de hot-plug com a própria norma admitindo a lacuna |
| 63 | Gerações SAS, codificação, alcance, conectores e definição de NL-SAS | https://en.wikipedia.org/wiki/Serial_Attached_SCSI | 06/09 | Daniel | ✅ **secundária** — 3/6/12 Gbit/s em 8b/10b, 10 m, SFF-8088 e SFF-8644, NL-SAS como interface SAS com mídia SATA; SAS-4 a 2.400 MB/s validou a fórmula da 0.13 |
| 64 | Variantes, larguras, clocks e alcances do SCSI paralelo | https://en.wikipedia.org/wiki/Parallel_SCSI | 06/09 | Daniel | ✅ **secundária** — SCSI-1 (1986, 5 MB/s) a Ultra-320 (2002, 320 MB/s); SE 3 m, LVD 12 m, HVD 25 m |

### Discussão 3 — bloco 2d (PCIe, NVMe, fatores de forma)

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 65 | Filas do NVMe e data da revisão 1.0 | https://nvmexpress.org/wp-content/uploads/NVM-Express-1_0-Gold.pdf | 06/09 | Daniel | ✅ **fonte primária (NVM Express)** — ratificada em 01/03/2011; até 64K filas de E/S com 64K comandos cada; posiciona-se explicitamente além do AHCI |
| 66 | Gerações PCIe, codificação, taxa por pista e hot-plug | https://en.wikipedia.org/wiki/PCI_Express | 06/09 | Daniel | ✅ **secundária** — 8/16/32 GT/s em 128b/130b, 985/1.969/3.938 MB/s por pista, hot-plug "opcional"; validou a fórmula da 0.13 em seis valores |
| 67 | O que é U.2, hot-plug e protocolos que carrega | https://en.wikipedia.org/wiki/U.2 | 06/09 | Daniel | ✅ **secundária** — SFF-8639 renomeado em jun/2015, até 4 pistas PCIe, hot-swap, carrega NVMe, SAS e SATA |
| 68 | O que é M.2, montagem e barramentos que carrega | https://en.wikipedia.org/wiki/M.2 | 06/09 | Daniel | ✅ **secundária** — 01/11/2013 (ex-NGFF), preso por um parafuso, carrega SATA/PCIe-AHCI/PCIe-NVMe; **não trata de hot-plug** (daí a derivação marcada) |

### Discussão 3 — bloco 2e (FireWire, iSCSI, FC, FCIP, FCoE, InfiniBand)

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 69 | Gerações do FC: baud, codificação e throughput publicado | https://en.wikipedia.org/wiki/Fibre_Channel | 06/09 | Daniel | ✅ **secundária** — 1GFC a 32GFC com baud, 8b/10b → 64b/66b → 256b/257b e MB/s publicado; base do achado das quatro leituras |
| 70 | Gerações, codificação, latência e alcance do InfiniBand | https://en.wikipedia.org/wiki/InfiniBand | 06/09 | Daniel | ✅ **secundária** — SDR a NDR; **latência de adaptador de 5 µs a < 0,6 µs**, único valor de latência da tabela; 10 m cobre / 10 km óptica |
| 71 | FireWire 400 e 800: codificação, taxas reais e alcance | https://en.wikipedia.org/wiki/IEEE_1394 | 06/09 | Daniel | ✅ **secundária** — 393,216 e 786,432 Mbit/s reais, data-strobe × 8b/10b, 4,5 m/salto e 72 m encadeado; revela que o nome é o payload, não a linha |
| 72 | FCoE: norma, ano e roteabilidade | https://en.wikipedia.org/wiki/Fibre_Channel_over_Ethernet | 06/09 | Daniel | ✅ **secundária** — T11 FC-BB-5 (2009), ANSI/INCITS 462-2010; **não roteável em IP**, exige DCB/PFC |

### Conferência independente da Tabela 2 (06/09) — fontes que ela trouxe

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 73 | Codificação de linha real do 32GFC | https://fibrechannel.org/64gfc-faq/ | 06/09 | Daniel | ✅ **fonte primária (FCIA)** — o código de linha é 64b/66b; o 256/257 é transcodificador que alimenta a RS(528,514). **Refutou** os 3.492,6 MB/s publicados; valor corrigido para 3.400,0 |
| 74 | Confirmação dos 3.200 MB/s publicados no 32GFC | https://fibrechannel.org/32gfc-long-live-fibre-channel/ | 06/09 | Daniel | ✅ **primária (FCIA)** — fecha o padrão 16/17 nas seis gerações |
| 75 | Data do RFC do iSCSI | https://datatracker.ietf.org/doc/html/rfc3720 | 06/09 | Daniel | ✅ **primária (IETF)** — abril de 2004; confirma o "2004" publicado |
| 76 | Data do RFC do FCIP | https://datatracker.ietf.org/doc/html/rfc3821 | 06/09 | Daniel | ✅ **primária (IETF)** — julho de 2004; confirma o "2004" publicado |
| 77 | Hot-plug do SATA Express | https://en.wikipedia.org/wiki/SATA_Express | 06/09 | Daniel | ◐ **secundária fraca** — infobox diz "Hotplugging interface: Yes", sem citação e sem apoio no corpo; estava na página já aberta e não fora relida |
| 78 | Geração DDR do InfiniBand | https://www.infinibandta.org/infiniband-roadmap-charting-speeds-for-future-needs/ | 06/09 | Daniel | ✅ DDR e FDR10 são gerações próprias, omitidas na primeira versão da coleta |

### Fontes acrescentadas em 06/09

| # | O que buscava | URL | Data | Quem | Serviu? |
|---|---|---|---|---|---|
| 44 | Índice CPI-U para corrigir 2014 → 2026 | https://www.usinflationcalculator.com/inflation/consumer-price-index-and-annual-percent-changes-from-1913-to-2008/ | 06/09 | Daniel | ✅ 236,736 (média 2014) e 333,918 (jul/2026); fator 1,4105 |
| 45 | $/GB de DRAM em 2014, externo ao livro | https://raw.githubusercontent.com/fromknowware/memory-index/main/research/ram-prices.md | 06/09 | Daniel | ✅ $7,0656/GB em 2014. **Fonte secundária** — compilação de McCallum, hblok.net e TrendForce |
| 46 | Dataset primário de preços de memória | https://dam.stanford.edu/memory-prices.html | 06/09 | Daniel | ◐ metodologia confirmada; valores por ano só no CSV, não obtidos |
| 47 | Reverificar o "preço de lista" do SSD de 2 TB | https://www.newegg.com/samsung-2tb-9100-pro-nvme-2-0/p/N82E16820147903 | 06/09 | Daniel | ✅ **refutou** o $679,99; a página mostra cluster de sellers ($396,00–$406,65) |
| 48 | Preço da mídia óptica em embalagem menor | https://www.bhphotovideo.com/c/product/1193056-REG/verbatim_98913_bdxl_100gb_4x_m_disc.html | 06/09 | Daniel | ✅ $74,95 / 5un = $14,99/disco — dá o teto da faixa |
| 49 | Preço do Exos M de 28 TB | https://www.bestbuy.com/product/seagate-exos-m-28tb-internal-hard-drive/J37C5H5TG3/sku/10141462 | 06/09 | Daniel | ✅ $1.119,99, indisponível |
| 50 | Preço do SDCZ890 de 256 GB | https://www.sandisk.com/products/usb-flash-drives/sandisk-extreme-pro-flash-drive-usb-c?sku=SDCZ890-256G-G46 | 06/09 | Daniel | ⛔ **preço não obtido** — a página serve o valor por script |

### Pendências de fonte

| O que falta | Onde pesa |
|---|---|
| ~~Índice de inflação do dólar 2014→2026~~ | ✅ resolvido — CPI-U, fator 1,4105 (fonte 44) |
| ~~$/GB de DRAM em 2014, de fonte externa~~ | ✅ resolvido — $7,0656/GB (fonte 45) |
| Valores anuais do dataset primário de Stanford | Trocar a fonte 45 (compilação) pela série original |
| Quantos drives acompanham o Qualstar Q80 | Banda da linha 7 |
| Se a porta de I/O do Q80 consome 10 slots | Capacidade da linha 7 (2.400 vs 2.100 TB) |
| Preço do SKU de 256 GB do SDCZ890 | Piso da faixa da linha 3 — **tentado em 06/09, não obtido** (fonte 50) |
| Taxa útil pós-codificação do USB4 v2.0 (80 Gbit/s, PAM-3) | Célula "Taxa máxima" da linha USB4, Tabela 2 — só a taxa de sinalização (10.000 MB/s brutos) está confirmada |
| Conferência do PDF primário da USB-IF para USB 3.2 e USB4 (só fonte secundária usada até aqui) | Bloco 2a inteiro, Tabela 2 |
| ~~Hot-plug do SATA Express~~ | ✅ **resolvido** — fonte 77, secundária fraca, declarada em ⊙; rótulo passou a Média |
| Distância máxima do SATA Express | Célula vazia, Tabela 2 |
| eSATA a 6 Gbit/s em fonte primária | A linha publica 150–300 MB/s; a SATA-IO só nomeia Gen1m/Gen2m |
| Comprimento do cabo SATA interno em fonte primária | O 1 m vem de fonte secundária |
| Alcance do SAS desdobrado por geração | Os 10 m são valor geral; o limite passivo do SAS-3 deve ser menor |
| Hot-plug do SCSI paralelo via backplane SCA-2, em fonte primária | Nota da linha SCSI paralelo |
| Anos de aprovação de SAS-2 e SAS-3 | 2010/2014 de fonte secundária; outras citam 2009/2013 |
| Profundidade de fila do AHCI (1 fila × 32 comandos) em fonte primária | ◐ **corroborada em secundária** pela conferência (a página da SATA-IO devolveu 403); segue aberta em primária. É o contraste que sustenta o argumento do NVMe na Etapa 4 |
| Distância de trilha do PCIe | Só existe em guia de layout de fabricante; nenhum consultado |
| Anos de PCIe Gen 3/4/5 contra o anúncio da PCI-SIG | ◐ **corroborados em secundária** pela conferência (2010, 2017, 2019 batem); segue aberta em primária |
| Distância máxima única do Fibre Channel | A fonte publica alcance óptico por velocidade, não um valor |
| ~~Anos dos RFCs de iSCSI (3720) e FCIP (3821)~~ | ✅ **resolvido em fonte primária** — fontes 75 e 76 |
