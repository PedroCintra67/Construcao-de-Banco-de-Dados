# Tabelas de coleta

Regras e fontes: ver `GUIA.md`. Nenhuma célula preenchida sem fonte e data.
Não encontrou o access time? Deixe em branco e marque `herdado` — o enunciado
autoriza manter o valor do livro.

---

## Tabela 1 — Atualização da Tabela 16.1  ✅ COLETA CONCLUÍDA (05/09/2026)

Dados brutos, fontes e cálculos: `coleta/coleta-1a.md`, `coleta/coleta-1b.md`, `coleta/coleta-1c.md`.
Convenções: `DECISOES.md`. Todos os preços em **USD**, varejo on-line dos EUA,
cotados em **05/09/2026**.

### Parte 1 — produto, capacidade e access time

| Tipo (rótulo do livro) | Produto comercial (SKU de referência) | Capacidade | Access time |
|---|---|---|---|
| Main Memory — RAM | Samsung DDR5 ECC RDIMM, família **M321R** (DDR5-4800) | 16 – 96 GB | 30 ns † |
| Flash Memory — SSD | Samsung **9100 PRO** (PCIe 5.0 ×4, NVMe 2.0) | 1 – 8 TB | 50 µs † |
| Flash Memory — USB stick | SanDisk **Extreme PRO USB-C** (SDCZ890) | 256 GB – 2 TB | 100 µs † |
| Magnetic Disk | Seagate **Exos M** (HAMR, 7200 RPM) | 24 – 32 TB | 10 ms † ‡ |
| Optical Storage | Verbatim **M-DISC BDXL** 100 GB + Pioneer BDR-X13U-S | 100 GB / disco | 180 ms † |
| Magnetic Tape | **LTO-10** — Quantum MR-L10MQN-01 | 30 TB nativo (75 TB a 2,5:1) | 10 – 80 s † |
| Tape jukebox | **Qualstar Q80 LTO-10** FH SAS, 80 slots | 2.400 TB nativos ✦ | 10 – 80 s † |

† Valor **herdado** da Tabela 16.1 de 2014, conforme o enunciado autoriza.
Vale para as sete linhas.

‡ A Seagate publica latência rotacional (4,16 ms) mas **não o seek médio**, de
modo que o access time completo não é derivável. Ver decisão 0.7.

### Parte 2 — banda, preço e preço/KB

| Tipo | BW leitura | BW escrita | Preço (faixa) | Preço/KB | SKU do cálculo |
|---|---|---|---|---|---|
| Main Memory — RAM | 38,4 GB/s (por módulo) ◆ | — | $472,90 – $3.139,49 | **2,7526 × 10⁻⁵** | 16 GB — **$472,90** |
| Flash Memory — SSD | 14.700 – 14.800 MB/s ★ | 13.300 – 13.400 MB/s ★ | $249,99 – $2.655,89 | **2,0000 × 10⁻⁷** | 2 TB — **$399,99** |
| Flash Memory — USB stick | 1.000 MB/s ★ | 900 MB/s ★ | $149,95 – $364,50 | **1,8225 × 10⁻⁷** | 2 TB — **$364,50** |
| Magnetic Disk | 275 MB/s (sustentada, OD) ◆ | — | $843,99 – $2.250,00 ■ | **5,9333 × 10⁻⁸** | 30 TB — **$1.779,99** |
| Optical Storage | **não publicado** ✧ | 27 MB/s (6x) | $12,70 – $14,99 / disco ● | **1,2704 × 10⁻⁷** | 100 GB — **$12,70** |
| Magnetic Tape | 400 MB/s (nativa) ◆ | — | $263,00 – $498,95 / cartucho ● | **9,1667 × 10⁻⁹** | 30 TB — **$275,00** |
| Tape jukebox | 400 MB/s por drive ✦ | — | $37.833,00 – $54.327,00 ▲ | **2,2636 × 10⁻⁸** | 2.400 TB — **$54.327,00** |

★ Valor de datasheet, **de pico** — não sustentado (decisão 0.5).

◆ Taxa **não segregada** entre leitura e escrita pelo fabricante.

■ O preço/KB usa o **menor preço com estoque** da família ($1.779,99 no 30 TB),
não o menor da faixa, que está em backorder (decisão 0.9).

● **Somente a mídia**; o leitor é custo fixo de entrada, fora da razão
(decisão 0.6). Ver a tabela de custos de entrada abaixo.

✧ A Pioneer **não publica velocidade de leitura** para nenhum formato.

✦ A fonte declara que o Q80 comporta *até* 3 drives, sem dizer quantos
acompanham — por isso a banda é publicada **por drive**. A mesma documentação
indica que habilitar a porta de I/O consome 10 slots; se aplicável, a
capacidade cai para 2.100 TB.

▲ Bibliotecas **carregadas** — chassi mais os cartuchos que produzem a
capacidade declarada. Vazio, o Q80 sai a $32.327 e 1,3470 × 10⁻⁸/KB.

### Unidades

- `KB = 1.000 bytes` (SI). **Exceção na RAM**, vendida em base 2: a capacidade
  é convertida para bytes decimais antes da divisão (decisão 0.3).
- `MB/s = 10⁶ bytes/s`, sempre em bytes, nunca em bits.
- `1x Blu-ray = 4,5 MB/s`.

### Custos fixos de entrada, fora da razão preço/KB

| Linha | Equipamento | Preço | Razão mídia/equipamento |
|---|---|---|---|
| Optical | Pioneer BDR-X13U-S | $230,00 | 1 : 18 |
| Magnetic Tape | SymplyPro LTO-10 Desktop SAS | $17.566,00 | 1 : 64 |

O ponto de equilíbrio da fita contra o disco está em `coleta/coleta-1c.md`.

### Lacunas declaradas

- Preço do SKU de 256 GB do SDCZ890 não obtido — não afeta o preço/KB, mas
  deixa o piso da faixa daquela linha em aberto.
- Preço do SDCZ890 de 2 TB vem de rastreador de preços, com data 04/09, um dia
  fora da janela. Fonte secundária.
- Gravador Blu-ray sem estoque nos varejistas consultados; o preço adotado é o
  do fabricante.
- Seek médio do disco magnético não publicado.
- Nº de drives que acompanham o Qualstar Q80, e se a porta de I/O consome
  slots na configuração cotada.

---

## Tabela 2 — Interfaces de conexão

**Coleta concluída** (Etapa 2 do `ROADMAP.md`), com as correções da
conferência independente aplicadas em 06/09 — ver `conferencia/conferencia-t2.md`.
Regras: `GUIA.md`. Dados brutos e derivações: `coleta/coleta-2a.md` (USB),
`coleta/coleta-2b.md` (ATA), `coleta/coleta-2c.md` (SCSI), `coleta/coleta-2d.md` (PCIe, NVMe,
fatores de forma) e `coleta/coleta-2e.md` (rede). **31 linhas**, pela 0.15 com o
desmembramento de M.2 e U.2.

Convenções: **0.13** (duas colunas de taxa), **0.14** (portabilidade derivada
de dois fatos de norma), **0.15** (uma revisão de especificação, uma linha),
**0.17** (taxa por pista, ×4 em Observações), **0.8/0.16** (camada;
tunelamento não gera valor duplo). Unidade herdada da 0.5:
`MB/s = 10⁶ bytes/s`.

### Parte 1 — identificação, camada e portabilidade

| Interface | Ano | Camada | Serial / Paralela | Hot-plug | Conector externo | Portabilidade |
|---|---|---|---|---|---|---|
| USB 1.x | 1996 / 1998 | Barramento local | Serial | sim | sim | **Alta** |
| USB 2.0 | 2000 | Barramento local | Serial | sim | sim | **Alta** |
| USB 3.0 | 2008 | Barramento local | Serial | sim | sim | **Alta** |
| USB 3.1 | 2013 | Barramento local | Serial | sim | sim | **Alta** |
| USB 3.2 | 2017 | Barramento local | Serial | sim | sim | **Alta** |
| USB4 v1.0 | 2019 | Barramento local | Serial | sim | sim | **Alta** |
| USB4 v2.0 | 2022 | Barramento local | Serial | sim | sim | **Alta** |
| SCSI (paralelo) | 1986 – 2002 | Barramento local | **Paralela** | não ✚ | sim | **Média** |
| SAS-1 | 2004 | Barramento local | Serial | sim | sim | **Alta** |
| SAS-2 | 2010 | Barramento local | Serial | sim | sim | **Alta** |
| SAS-3 | 2014 | Barramento local | Serial | sim | sim | **Alta** |
| SATA 1.0 | 2003 | Barramento local | Serial | sim | não | **Média** |
| SATA 2.0 | 2004 | Barramento local | Serial | sim | não | **Média** |
| SATA 3.0 | 2009 | Barramento local | Serial | sim | não | **Média** |
| NL-SAS | — | **Classe de dispositivo — não é interface** | Serial (usa SAS) | sim | sim | **Alta** |
| eSATA | 2004 | Fator de forma / conector | Serial | sim | sim | **Alta** |
| SATA Express | 2013 | Fator de forma / conector | Serial | sim ⊙ | não | **Média** |
| PCIe Gen 3 | 2010 | Barramento local | Serial | opcional ✧ | não | **Baixa** |
| PCIe Gen 4 | 2017 | Barramento local | Serial | opcional ✧ | não | **Baixa** |
| PCIe Gen 5 | 2019 | Barramento local | Serial | opcional ✧ | não | **Baixa** |
| NVMe | 2011 | **Protocolo / conjunto de comandos** | não se aplica | herda do fator de forma | herda | herda |
| M.2 | 2013 | **Fator de forma** | Serial (o que carregar) | não ✥ | não | **Baixa** |
| U.2 | 2015 | **Fator de forma / conector** | Serial (o que carregar) | sim | não | **Média** |
| FireWire 400 | 1995 | Barramento local | Serial | sim | sim | **Alta** |
| FireWire 800 | 2002 | Barramento local | Serial | sim | sim | **Alta** |
| HBA | — | **Adaptador — não é interface** | não se aplica | herda do transporte | herda | herda |
| iSCSI | 2004 ▲ | **Protocolo + transporte sobre rede** ✤ | Serial (herda da rede) | sim | sim | **Alta** |
| Fibre Channel | 1997 – 2016 | Transporte sobre rede | Serial | sim | sim | **Alta** |
| FCIP | 2004 ▲ | **Protocolo + transporte sobre rede** ✤ | Serial (herda da rede) | sim | sim | **Alta** |
| FCoE | 2009 | **Protocolo + transporte sobre rede** ✤ | Serial (herda da rede) | sim | sim | **Alta** |
| InfiniBand | 2001 – 2022 | Transporte sobre rede | Serial | sim | sim (QSFP) | **Alta** |

Portabilidade é **derivada**, nunca coletada: `Alta` = hot-plug **e** conector
externo previstos na norma; `Média` = só hot-plug; `Baixa` = nenhum dos dois
(decisão 0.14).

### Parte 2 — taxas, alcance e fonte

| Interface | Taxa de sinalização ◆ | Taxa pós-codificação ◆ | Latência | Distância máx. | Observações | Fonte | Data |
|---|---|---|---|---|---|---|---|
| USB 1.x | 1,5 MB/s (12 Mbit/s, Full Speed) | 1,5 MB/s | não encontrada ‡ | 5 m/segmento (3 m em Low Speed); ~30 m com 5 hubs em cascata | Low Speed = 0,1875 MB/s. NRZI com bit stuffing, sem codificação de bloco. A 1.1 corrige bugs de hub, com taxa idêntica. | USB-IF | 06/09 |
| USB 2.0 | 60 MB/s (480 Mbit/s) | 60 MB/s | não encontrada ‡ | 5 m/segmento; ~30 m com 5 hubs em cascata | Teto de transferência *bulk* = 13 × 512 B ÷ 125 µs = **53,248 MB/s** — overhead de protocolo, não de codificação de linha. | USB-IF | 06/09 |
| USB 3.0 | 625 MB/s (5 Gbit/s) | **500 MB/s** (8b/10b) | não encontrada ‡ | não fixada pela norma ● — ~3 m em cobre passivo AWG 26 | Renomeado depois para 3.1 Gen 1 e 3.2 Gen 1×1: mesmo silício, três nomes. | USB-IF + Wikipedia ▲ | 06/09 |
| USB 3.1 | 1.250 MB/s (10 Gbit/s) | **1.212,1 MB/s** (128b/132b) | não encontrada ‡ | não fixada pela norma ● | Renomeado depois para 3.2 Gen 2×1. Aqui o imposto de codificação cai de 20% para ~3%. | USB-IF + Wikipedia ▲ | 06/09 |
| USB 3.2 | 2.500 MB/s (20 Gbit/s) | **2.424,2 MB/s** (128b/132b) | não encontrada ‡ | não fixada pela norma ● | Gen 2×2 — duas pistas de 10 Gbit/s. A revisão também define **Gen 1×2** (duas pistas de 5 Gbit/s, 8b/10b, 800 MB/s pós-codificação), modo que a **USB-IF excluiu das diretrizes de marketing em fev/2019** — definido na norma e desencorajado pelo próprio órgão. Por 0.15, modo não gera linha. | USB-IF + Wikipedia ▲ | 06/09 |
| USB4 v1.0 | 5.000 MB/s (40 Gbit/s) | **4.848,5 MB/s** (128b/132b) | não encontrada ‡ | ≤ 0,8 m em cabo passivo | Gen 3×2. O modo Gen 2×2 (20 Gbit/s, 64b/66b) dá os mesmos 2.424,2 MB/s do USB 3.2, com cabo passivo ≤ 1 m e ativo < 5 m. Tunela PCIe e DisplayPort — sem camada dupla (0.16). | USB-IF + Wikipedia ▲ | 06/09 |
| USB4 v2.0 | 10.000 MB/s (80 Gbit/s) ⚠ | **não encontrado** | não encontrada ‡ | ≤ 0,8 m em cabo passivo (reaproveita o cabo Gen 3); cabo ativo de 80 Gbit/s definido na v2.0 | PAM-3 (11b/7t). Admite modo assimétrico de 120/40 Gbit/s. | USB-IF (comunicado v2.0) | 06/09 |
| SCSI (paralelo) | — ✜ | **5 – 320 MB/s** ✜ | não encontrada ‡ | **25 m** (HVD) / 12 m (LVD) / 3 m (SE) | Única linha paralela da tabela. Publica taxa nativamente em MB/s — barramento de 8/16 bits, sem codificação de linha, e as duas colunas colapsam. Barramento **compartilhado**, 8 ou 16 dispositivos, contra ponto a ponto do SATA e do SAS. Uma linha por exceção declarada à 0.15: SCSI-1 (1986, 5 MB/s) a Ultra-320 (2002, 320 MB/s), 64× em dezesseis anos. | T10 (94-230r2) + Wikipedia ▲ | 06/09 |
| SAS-1 | 375 MB/s (3,0 Gbit/s) | **300 MB/s** (8b/10b) | não encontrada ‡ | 10 m (cobre passivo) | Norma define conectores externos (SFF-8088 e, no SAS-3, SFF-8644) — é o que põe SAS em portabilidade Alta. | Wikipedia ▲ | 06/09 |
| SAS-2 | 750 MB/s (6,0 Gbit/s) | **600 MB/s** (8b/10b) | não encontrada ‡ | 10 m ▲ | Mesma taxa pós-codificação do SATA 3.0, com **dez vezes o alcance** — mesma velocidade, requisitos elétricos diferentes. | Wikipedia ▲ | 06/09 |
| SAS-3 | 1.500 MB/s (12,0 Gbit/s) | **1.200 MB/s** (8b/10b) | não encontrada ‡ | 10 m ▲ | Último SAS com 8b/10b: o SAS-4 (2019, 22,5 Gbit/s, fora do enunciado) troca por 128b/150b e chega a 2.400 MB/s — valor publicado que a fórmula da 0.13 reproduz exatamente. | Wikipedia ▲ | 06/09 |
| SATA 1.0 | 187,5 MB/s (1,5 Gbit/s) | **150 MB/s** (8b/10b) | não encontrada ‡ | 1 m (cabo interno) ▲ | Revisão 1.0a. | SATA-IO + Wikipedia ▲ | 06/09 |
| SATA 2.0 | 375 MB/s (3,0 Gbit/s) | **300 MB/s** (8b/10b) | não encontrada ‡ | 1 m ▲ | Retrocompatível com 1,5 Gbit/s. | SATA-IO + Wikipedia ▲ | 06/09 |
| SATA 3.0 | 750 MB/s (6,0 Gbit/s) | **600 MB/s** (8b/10b) ★ | não encontrada ‡ | 1 m ▲ | Hosts de 6 Gbit/s negociam para baixo com dispositivos de 3 e 1,5 Gbit/s. A SATA-IO observa que a carga útil real fica abaixo dos 600 MB/s por handshaking de protocolo — overhead de protocolo, não de codificação. | SATA-IO (FAQ rev. 3.0) | 06/09 |
| NL-SAS | herda da geração SAS | herda da geração SAS | não encontrada ‡ | 10 m | **O enunciado erra ao tratá-la como sinônimo de SATA.** É disco com interface **SAS** e cabeça, mídia e rotação de SATA enterprise — interface e mídia são coisas diferentes. Não é interface: é classe de dispositivo. | Wikipedia ▲ | 06/09 |
| eSATA | 187,5 – 375 MB/s (1,5 e 3,0 Gbit/s) | **150 – 300 MB/s** (8b/10b) | não encontrada ‡ | **2 m**, cabo blindado | Mesma eletrônica e mesmas taxas do SATA interno; muda o conector — 5.000 ciclos de inserção contra 50 do interno. Implementações a 6 Gbit/s existem no mercado, mas não constam da página consultada da SATA-IO. | SATA-IO (página eSATA) | 06/09 |
| SATA Express | 1.250 – 2.000 MB/s (2 pistas PCIe 2.0 / 3.0) | **1.000 – 1.969 MB/s** (8b/10b / 128b/130b) | não encontrada ‡ | não encontrada | **Obsoleta** (0.8) — nunca chegou a volume comercial, superada por M.2 e NVMe. A taxa é de **PCIe, não de SATA**: a linha depende do bloco 2d e precisa acompanhá-lo. | Wikipedia ▲ | 06/09 |
| PCIe Gen 3 | 1.000 MB/s por pista (8 GT/s) | **984,6 MB/s** por pista (128b/130b) | não encontrada ‡ | não fixada ◘ — interconexão de placa, sem cabo na norma base | ×4 = **3.938,5 MB/s** (0.17). Imposto de codificação de apenas 1,54%, contra 20% do 8b/10b. | Wikipedia ▲ | 06/09 |
| PCIe Gen 4 | 2.000 MB/s por pista (16 GT/s) | **1.969,2 MB/s** por pista (128b/130b) | não encontrada ‡ | não fixada ◘ | ×4 = **7.876,9 MB/s** (0.17). | Wikipedia ▲ | 06/09 |
| PCIe Gen 5 | 4.000 MB/s por pista (32 GT/s) | **3.938,5 MB/s** por pista (128b/130b) | não encontrada ‡ | não fixada ◘ | ×4 = **15.753,8 MB/s** (0.17). Interface mais rápida da tabela — e a única que não sai da placa-mãe. | Wikipedia ▲ | 06/09 |
| NVMe | **sem taxa própria** ✱ | **sem taxa própria** ✱ | não encontrada ‡ | herda do PCIe | Protocolo, não barramento: corre sobre PCIe. A norma define **até 64K filas de E/S, cada uma com até 64K comandos**, e se posiciona explicitamente além do AHCI. É o número que a Etapa 4 usa: com 65.535 filas, paralelismo de E/S deixa de ser recurso escasso. | **NVM Express 1.0 (primária)** | 06/09 |
| M.2 | **sem taxa própria** ✱ | **sem taxa própria** ✱ | não encontrada ‡ | interno à placa | Fator de forma, não protocolo (0.8). Carrega SATA 3.0, PCIe-AHCI ou PCIe-NVMe, em até 4 pistas — a taxa é de quem ele carrega. Preso por **um parafuso** à placa. | Wikipedia ▲ | 06/09 |
| U.2 | **sem taxa própria** ✱ | **sem taxa própria** ✱ | não encontrada ‡ | baia de disco, interno ao gabinete | Antes SFF-8639, renomeado em 2015. Carrega NVMe sobre PCIe (até 4 pistas) e também SAS e SATA. **Mesmo barramento e mesmo protocolo do M.2, e portabilidade diferente** — quem decide é o conector. | Wikipedia ▲ | 06/09 |
| FireWire 400 | 50 MB/s (400 Mbit/s nominal) ✦ | **49,152 MB/s** (393,216 Mbit/s reais) | não encontrada ‡ | 4,5 m por salto; **72 m** encadeado, até 63 dispositivos | IEEE 1394-1995. Codificação *data-strobe*, que não é de bloco: sem imposto de codificação, e as duas colunas coincidem. | Wikipedia ▲ | 06/09 |
| FireWire 800 | 122,88 MB/s (~983 Mbaud de linha) ✦ | **98,304 MB/s** (786,432 Mbit/s) | não encontrada ‡ | 4,5 m em cobre; **100 m** em óptica | IEEE 1394b-2002, 8b/10b. **O "800" é o payload, não a linha** — inverso da convenção do USB, cujo "480 Mbit/s" é a linha. | Wikipedia ▲ | 06/09 |
| HBA | **sem taxa própria** ✱ | **sem taxa própria** ✱ | não encontrada ‡ | herda do transporte | Adaptador, não interface: placa que liga o barramento do hospedeiro a um transporte de armazenamento (SAS, FC, iSCSI). Todas as grandezas são as do transporte adaptado. | — | 06/09 |
| iSCSI | **sem taxa própria** ✱ | **sem taxa própria** ✱ | não encontrada ‡ | **sem limite** — roteável em IP | IETF RFC 7143 (antes RFC 3720). Taxa é a do Ethernet subjacente. É o caso de valor duplo de camada que a 0.8 já citava: protocolo SCSI **e** transporte, sobre TCP/IP. | IETF ▲ | 06/09 |
| Fibre Channel | 132,8 – 3.506,2 MB/s (1,0625 – 28,05 Gbaud) ✦ | **106,2 – 3.400,0 MB/s** (8b/10b até 8GFC, 64b/66b no 16 e 32GFC) | não encontrada ‡ | óptica; alcance publicado por velocidade, sem valor único ▲ | 1GFC (1997) a 32GFC (2016). **A FC publica 100 – 3.200 MB/s, que é pós-enquadramento** (SOF/EOF, cabeçalho, CRC, intervalo). O cálculo ingênuo — nome ÷ 8 — daria 125 MB/s no 1GFC, que não é nenhuma das três leituras. **As seis gerações batem em 16/17 exatamente** entre pós-codificação e publicado ⊞. | **T11 / FCIA (primária)** + Wikipedia ▲ | 06/09 |
| FCIP | **sem taxa própria** ✱ | **sem taxa própria** ✱ | não encontrada ‡ | **sem limite** — roteável em IP | IETF RFC 3821. Túnel de FC sobre IP, para ligar SANs por WAN. | IETF ▲ | 06/09 |
| FCoE | **sem taxa própria** ✱ | **sem taxa própria** ✱ | não encontrada ‡ | **datacenter** — domínio Ethernet sem perdas | T11 **FC-BB-5** (2009), ANSI/INCITS 462-2010. **Não é roteável em IP** e "não funciona através de redes IP roteadas como a Internet"; exige Ethernet sem perdas (DCB/PFC). É o contra-exemplo que mostra que alcance se compra trocando de camada. | Wikipedia ▲ | 06/09 |
| InfiniBand | 312,5 – 13.281,2 MB/s por pista ✦ | **250 – 12.500 MB/s** por pista (8b/10b → 64b/66b → PAM4) | **5 µs (SDR) a < 0,6 µs (HDR)** ✪ | **10 m** em cobre; **10 km** em óptica | SDR (2001) a NDR (2022). ×4 = **1.000 – 50.000 MB/s** (0.17). **Única linha das 31 que publica latência como especificação.** | Wikipedia ▲ | 06/09 |

◆ **Sinalização** = valor da norma em bit/s ÷ 8. **Pós-codificação** =
sinalização × razão da codificação de linha (8b/10b → ×0,8; 128b/132b e
64b/66b → ×32/33 — as duas razões são idênticas). Decisão 0.13; unidade da
0.5. A distância entre as duas colunas é o imposto que a interface paga para
o receptor recuperar o relógio a partir do próprio sinal.

‡ A USB-IF **não publica grandeza de latência de link**, ao contrário de
Fibre Channel e InfiniBand. O que existe é o intervalo de agendamento (frame
de 1 ms em Low/Full Speed, microframe de 125 µs em High Speed) — granularidade
de polling, não tempo de acesso — por isso fica em nota e não preenche a
célula. Preenchê-la com isso repetiria o erro nº 2 do `postmortem.md`.

● A especificação USB 3.x **não fixa** comprimento máximo de cabo. Os ~3 m
citados a 5 Gbit/s são prática de fabricante (atenuação em cobre AWG 26). Para
10 e 20 Gbit/s o limite prático encolhe, mas não foi encontrada fonte que o
fixe — não estimado.

⚠ Não foi possível determinar se os 80 Gbit/s do anúncio são taxa de
sinalização ou taxa **já codificada**: com PAM-3 a 11b/7t e ~25,6 GBd por
pista, `25,6 × 11/7 ≈ 40,2 Gbit/s` por pista sugere a segunda hipótese. Se for
o caso, os 10.000 MB/s são um **teto**, não a sinalização. Ver 0.13.

★ Valor publicado **pela própria SATA-IO**. Repare na inversão de
**procedência** entre as duas colunas: nas linhas de SATA a norma publica o valor
**pós-codificação** (600 MB/s) e a sinalização (750 MB/s) é derivação nossa;
nas linhas de USB é exatamente o contrário. A decisão 0.13 vale nos dois
casos, mas a coluna Fonte tem de dizer de onde vem cada célula.

✪ **Único valor de latência publicado em toda a tabela.** Latência de
adaptador, da própria especificação. As outras trinta linhas trazem "não
encontrada" — ver o relato do bloco 2e.

✤ Valor **duplo** de camada (0.8): protocolo **e** transporte sobre rede. É
identidade dupla real, não tunelamento — o que a 0.16 recusou ao USB4.

✦ Cuidado com o nome: nesta linha o rótulo da geração **não** é a taxa. Ver a
coluna Observações e `coleta/coleta-2e.md`.

✧ Hot-plug **opcional** na norma base do PCIe, que o descreve como
"*Optional (supported with ExpressCard, OCuLink, CFexpress or U.2)*" — quem
entrega a capacidade é o fator de forma, não o barramento. O rótulo segue a
leitura do slot puro.

✥ **Derivado, não lido.** A fonte não trata de hot-plug em M.2; o que ela
publica é que o módulo é preso por **um parafuso** à placa hospedeira, e
cartão parafusado não é trocável a quente. Registrado com o raciocínio à
vista, conforme a 0.7 exige de toda derivação.

◘ A norma do PCIe **não define distância de cabo**: é interconexão de placa —
trilha de PCB e conector. Variantes cabeadas (OCuLink, PCIe externo) são
especificações à parte. Nenhum número de trilha publicado aqui: os que
circulam vêm de guias de layout de fabricante, nenhum consultado.

✚ Hot-plug **não previsto na norma base**. O documento T10 94-230r2 existe
justamente porque "desenvolveu-se um requisito para dispositivos de Hot
Swap/Plugging que não foi plenamente atendido pela SCSI-3 SPI" — a própria
T10 declarando a lacuna. Backplanes com conector SCA-2 ofereciam troca a
quente, mas isso é recurso de gabinete, não do barramento.

✱ **Sem grandeza própria.** A linha não é um enlace: é protocolo, fator de
forma, adaptador, classe de dispositivo ou transporte encapsulado, e a taxa é
de quem ela carrega, adapta ou atravessa. **Sete das 31 linhas** estão nessa
condição, e a coluna *Camada* diz qual é o caso de cada uma. É o que a 0.8
previa ao separar camadas: a célula fica vazia **com explicação**, não por
lacuna de coleta.

✜ Barramento **paralelo**: a taxa é publicada nativamente em MB/s (8 ou 16
bits por vez), não há ÷8 a fazer, e **não há codificação de linha** — que é
conceito de enlace serial, existente para o receptor recuperar o clock do
próprio sinal. As duas colunas da 0.13 colapsam num valor só, e o colapso é
ele próprio a diferença arquitetural entre paralelo e serial.

⊙ **Fonte fraca, declarada.** O hot-plug do SATA Express aparece só no
infobox da Wikipedia ("*Hotplugging interface: Yes*"), sem citação e sem
sustentação no corpo do texto, e **não foi confirmado na norma da SATA-IO**.
Entra assim mesmo porque é a mesma fonte já usada nesta linha para ano,
pistas e taxas — aceitá-la para três campos e recusá-la no quarto seria
tratamento inconsistente. A conferência independente apontou a omissão.

⊞ **A razão entre pós-codificação e valor publicado é 16/17 nas seis
gerações**, sem exceção — e 16/17 é o inverso exato do fator 17/16 que a FC
usa no baud de toda a família (1,0625 = 17/16). Não é arredondamento: é regra
de projeto. A FC escolhe o baud de modo que, depois da codificação **e** do
enquadramento, sobre um número redondo em MB/s. Foi essa regularidade que
denunciou o erro corrigido em 06/09 — ver `conferencia/conferencia-t2.md`.

▲ Dado vindo de **fonte secundária** (fontes 52–54, 57, 60 e 61 do
`GUIA.md`), pendente de conferência contra a norma primária.

### Bloco 2a (USB) — relato

**Refeito em 06/09 sob as decisões 0.13 a 0.16.** A versão anterior tinha
quatro linhas; agora são sete, uma por revisão de especificação.

**Os dois defeitos da versão anterior foram corrigidos, não remendados:**

| Defeito | O que a decisão fez |
|---|---|
| Intervalo `4.848 – 10.000 MB/s` misturando pós-codificação com sinalização | A 0.13 separou as duas grandezas em colunas próprias; o intervalo deixou de existir |
| Distância de 5 m (modo de 20 Gbit/s) numa linha cuja taxa começava em 40 Gbit/s | A 0.15 desmembrou a linha; cada uma agora tem taxa e distância da mesma geração |

**O que a mudança tornou visível**, e não estava na versão anterior: o imposto
de codificação em cada geração (625 → 500 no USB 3.0, contra 1.250 → 1.212 no
3.1 — de 20% para 3%), e a renomeação da USB-IF, agora legível em três linhas
distintas em vez de comprimida numa nota.

**O que segue não encontrado:**
- Latência de link, nas sete linhas — ausência real, não busca incompleta.
- Taxa pós-codificação do USB4 v2.0 (eficiência do PAM-3).
- Limite prático de cabo a 10 e 20 Gbit/s.

**Pendências de fonte:** a codificação 128b/132b do USB4 Gen 3×2 vem de fonte
secundária, e as especificações completas da USB-IF (USB 3.2 Rev 1.1 e USB4
v2.0) não foram lidas na íntegra. Ambas registradas no `GUIA.md`.

**Este bloco é o gabarito dos blocos 2b a 2e:** estrutura de colunas, formato
das duas taxas e os dois fatos de portabilidade por linha seguem daqui.

### Bloco 2b (ATA) — relato

**SATA 1.0 / 2.0 / 3.0, eSATA e SATA Express.** Cinco linhas, com **fonte
primária de verdade** desta vez: a SATA-IO publica FAQ e página de ecossistema
com os números, ao contrário da USB-IF, cujas especificações exigem aceite de
licença.

**Dois achados que só apareceram porque as decisões novas estavam em vigor:**

1. **A SATA-IO publica o valor pós-codificação, não o ÷8.** O FAQ oficial diz
   que 6 Gb/s "resultam em 600 MB/s". Ou seja: o número que a coluna
   pós-codificação pede é o que o órgão normalizador publica, e os 750 MB/s da
   coluna de sinalização não são publicados por ninguém — são derivação nossa.
   É o inverso do USB. Sem as duas colunas da 0.13, uma das duas metades dessa
   observação teria sumido.
2. **A portabilidade discriminou pela primeira vez.** SATA interno e eSATA têm
   a mesma eletrônica, as mesmas taxas e o mesmo protocolo, e caem em rótulos
   diferentes — Média e Alta — porque só o conector muda, que é exatamente o
   que a 0.14 mede. E a SATA-IO dá o número que fecha o argumento: **5.000
   ciclos de inserção no conector externo contra 50 no interno.**

**Uma linha quase ficou sem rótulo — e a conferência mostrou que eu não tinha
procurado direito.** Publiquei o SATA Express como "não derivável" alegando
não ter achado o hot-plug. O dado estava no infobox da **mesma página** que eu
já havia aberto para ano, pistas e taxas daquela linha; fui procurar numa
busca separada em vez de reler a fonte. Corrigido em 06/09: hot-plug **sim**
(fonte fraca, declarada em ⊙), portabilidade **Média**.

**Dependência registrada:** a taxa do SATA Express é de PCIe, não de SATA.
Quando o bloco 2d fechar as taxas de PCIe Gen 2 e 3, esta linha tem de
acompanhar.

**O que segue não encontrado:** latência de link nas cinco linhas (já são doze
das trinta — o padrão começa a virar achado, como foi com a coluna *Access
time* da Tabela 1); hot-plug e distância do SATA Express; e a confirmação, em
fonte primária, de eSATA a 6 Gbit/s.

### Bloco 2c (SCSI) — relato

**SCSI paralelo, SAS-1/2/3 e NL-SAS.** Fonte primária no ponto que mais
importava: o documento **T10 94-230r2** resolve o hot-plug do SCSI paralelo
declarando, ele mesmo, que a norma base não o cobria.

**O achado do bloco — alcance encolhe conforme a taxa cresce.** Ordenando
tudo o que já está coletado, em cobre: SCSI paralelo HVD 25 m · LVD 12 m ·
SAS 10 m · USB 1.x/2.0 5 m · eSATA 2 m · SATA interno 1 m · USB4 0,8 m. **A
interface mais antiga e mais lenta da tabela tem 31× o alcance da mais nova e
mais rápida.** Não é acaso: atenuação cresce com frequência e com
comprimento, então banda alta em cobre se paga em distância. É o que explica,
antecipadamente, por que tudo do bloco 2e que precisa de alcance sai do cobre
ou sai do enlace local. Vai direto para a análise da tabela.

**A coleta corrigiu a decisão que a governava**, em dois pontos, ambos já
aplicados na 0.14:

| Problema | Correção |
|---|---|
| A regra não previa *sem hot-plug, com conector externo* — o caso do SCSI paralelo | Passa a valer **Média**, simétrico ao caso oposto |
| SAS estava como **Média** por intuição de implantação | A norma define hot-plug **e** conectores externos, então é **Alta** |

O segundo é o mais interessante: **o critério contrariou a intuição de quem o
escreveu**, que é a melhor evidência de que ele mede alguma coisa em vez de
confirmar impressões.

**Validação independente do método da 0.13.** O SAS-4 (fora do enunciado) roda
a 22,5 Gbit/s com 128b/150b, e a fonte publica 2.400 MB/s. A fórmula das duas
colunas dá `22,5 × 128/150 ÷ 8 × 1000 = 2.400` — **bate exatamente**, num
valor que não foi usado para construí-la.

**O enunciado erra na NL-SAS**, e dá para provar: ele a trata como sinônimo de
SATA, mas é disco de **interface SAS** com mídia e rotação de SATA
enterprise. É o segundo item que a coluna *Camada* desmonta, e o único em que
o enunciado está factualmente errado, não apenas impreciso.

**Não encontrado:** latência nas cinco linhas — já são **17 de 30**. Também o
desdobramento de alcance do SAS por geração, e a confirmação em fonte primária
do hot-plug via backplane SCA-2.

### Bloco 2d (PCIe, NVMe, fatores de forma) — relato

**Sete linhas, não seis.** Desmembrei "M.2 / U.2" em duas: são coisas
diferentes e a linha única carregaria **dois rótulos de portabilidade** — o
defeito exato que a 0.15 foi escrita para impedir. Não é revisão de
especificação, que é a letra da 0.15, mas é o motivo dela. **A tabela passa de
30 para 31 linhas.** Reverto se preferir.

**O achado do bloco: portabilidade é propriedade do fator de forma, não do
barramento.** Três linhas com o mesmo barramento (PCIe), as mesmas 4 pistas e
o mesmo protocolo (NVMe) recebem três rótulos:

| Linha | Hot-plug | Conector externo | Rótulo |
|---|---|---|---|
| PCIe em slot | opcional | não | **Baixa** |
| M.2 | não | não | **Baixa** |
| U.2 | **sim** | não | **Média** |

Quem decide não é velocidade, protocolo nem barramento — é o **conector**.
Fecha o argumento aberto no 2b, quando SATA interno e eSATA se separaram pela
mesma razão. A coluna está medindo o conector, e é ali que essa propriedade
mora.

**Quatro das sete linhas não são interfaces:** NVMe é protocolo, M.2 e U.2 são
fatores de forma, HBA é adaptador. É a maior concentração de erro de categoria
do enunciado, e a coluna *Camada* paga o investimento de uma vez só — as
células de taxa ficam vazias **com explicação**, em vez de parecerem lacuna.

**Segunda validação da 0.13.** A fonte publica 985, 1.969 e 3.938 MB/s por
pista e 3,938 / 7,877 / 15,754 GB/s em ×4; a fórmula reproduz os seis. Com o
SAS-4 do bloco 2c, são sete valores publicados devolvidos por uma mecânica que
não foi calibrada por eles.

**O imposto de codificação, agora legível de ponta a ponta:** 20,00% no
8b/10b (SATA, SAS), 3,03% no 128b/132b (USB 3.1+) e **1,54% no 128b/130b**
(PCIe). Treze vezes menos do PCIe para o SATA — progressão que, com uma coluna
de taxa só, não apareceria em lugar nenhum.

**E o PCIe fecha o achado do bloco 2c:** a curva de alcance encolhendo com a
taxa termina numa interface que **não tem cabo nenhum** na norma base. A mais
rápida da tabela é a única que não sai da placa-mãe.

**Matéria-prima para a Etapa 4:** o NVMe define até 64K filas de E/S com 64K
comandos cada, contra o modelo de fila única do AHCI. Com 65.535 filas, o
paralelismo de E/S deixa de ser recurso escasso — e as heurísticas de custo do
otimizador que penalizam acesso aleatório perdem parte da razão de ser.

**Não encontrado:** latência nas sete linhas (**24 de 31**); profundidade de
fila do AHCI em fonte primária, que é o contraste que o argumento acima pede;
e distância de trilha do PCIe.

### Bloco 2e (rede) — relato

**O bloco da armadilha, e ela não era uma só.** O prompt de abertura avisou que
FC, InfiniBand e Ethernet são especificados em gigabit contra a convenção em
bytes do trabalho. A coleta mostrou que o problema é maior: **não existe uma
convenção única para o que significa "a taxa de uma interface"**, e as quatro
famílias deste bloco usam quatro convenções diferentes — todas de órgãos
normalizadores sérios.

| Família | O que o nome significa |
|---|---|
| **USB** | a taxa **de linha** (480 Mbit/s é o que corre no fio) |
| **FireWire** | o **payload**, já descontada a codificação (o "800" são 786,432 Mbit/s de dados) |
| **Fibre Channel** | nenhum dos dois: o publicado é **pós-enquadramento**, e o nome ÷ 8 não bate com nada |
| **SATA / SAS** | a taxa de linha, mas a norma publica o valor **pós-codificação** |

**O caso do Fibre Channel é o mais didático da tabela inteira.** O 1GFC tem
quatro números possíveis: 125 MB/s (nome ÷ 8, ingênuo), 132,8 (baud ÷ 8,
sinalização), 106,2 (pós-8b/10b) e **100 (o que a FC publica, pós-enquadramento)**.
Quem lê o nome e divide por 8 erra em 25% contra o valor publicado. E a
codificação muda dentro da própria família — 8b/10b até o 8GFC, 64b/66b do
16GFC em diante — então **a razão entre os nomes não é a razão entre as
taxas**.

**Há uma regra de projeto por trás disso, e ela se revelou por acidente.** Nas
seis gerações, a razão entre pós-codificação e valor publicado é **16/17
exatamente** — e 16/17 é o inverso do fator 17/16 que a FC usa no baud de toda
a família (1,0625 = 17/16). A FC escolhe a taxa de baud justamente para que,
depois da codificação **e** do enquadramento, sobre um número redondo em MB/s.

Foi essa regularidade que denunciou o único número errado da tabela: a
conferência independente mostrou que o 32GFC, publicado com codificação
256b/257b, era a única geração que quebrava o padrão. Com o código de linha
correto (**64b/66b** — o 256/257 é transcodificação para a FEC, não código de
linha), a conta fecha em 3.200 MB/s exatos e as seis gerações passam a
obedecer à mesma razão. **A família acusou sozinha a linha que destoava.**

**A coluna de latência virou achado.** InfiniBand publica latência de
adaptador de 5 µs (SDR) a menos de 0,6 µs (HDR), e é a **única das 31 linhas
que publica latência como especificação**. Ou seja: de 31 interfaces, exatamente
uma trata latência como propriedade do padrão, e é a única desenhada para HPC,
onde latência *é* o produto. Nas outras trinta é consequência de implementação.
Isso espelha a coluna *Access time* da Tabela 1, que ficou inteiramente
herdada porque ninguém publica mais aquela grandeza — as duas observações se
sustentam.

**A história da distância fechou.** O 2c mostrou o alcance encolhendo conforme
a taxa cresce; o 2d terminou a curva no PCIe, que não tem cabo. Este bloco dá
as duas saídas — e o contra-exemplo:

| Saída | Alcance |
|---|---|
| Trocar de **meio**: InfiniBand em fibra | 10 km, contra 10 m em cobre |
| Trocar de **camada**: iSCSI e FCIP roteáveis em IP | sem limite |
| **FCoE**, que ficou na camada 2 | domínio Ethernet sem perdas — datacenter |

FCoE é o contra-exemplo que fecha o argumento: encapsula FC em Ethernet, mas
não é roteável em IP e exige Ethernet sem perdas. Ficou na camada 2, ficou no
datacenter. **Alcance se compra trocando de camada, não de velocidade.**

**Sete das 31 linhas não têm taxa própria:** NVMe, M.2, U.2, HBA (bloco 2d) e
agora iSCSI, FCIP e FCoE. A coluna *Camada* explica todas as sete.

**Decisão pendente:** Fibre Channel e InfiniBand ficaram em **uma linha cada**.
Pela letra da 0.15 seriam seis e sete. Publiquei faixas internamente
homogêneas — cada leitura aplica a codificação da sua geração —, o que não
viola a 0.13, mas desmembrar é decisão sua. Diferente do SCSI paralelo, aqui
não cabe o argumento da tecnologia morta: as duas são vivas.

**Não encontrado:** distância máxima única do FC (a fonte publica alcance
óptico por velocidade); anos exatos dos RFCs de iSCSI e FCIP.
