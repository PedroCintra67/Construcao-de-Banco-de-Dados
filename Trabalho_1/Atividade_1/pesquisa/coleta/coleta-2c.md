# Coleta — bloco 2c (Família SCSI: paralelo, SAS-1/2/3, NL-SAS)

Coleta em 06/09/2026. Órgão normalizador: **Comitê T10 (INCITS)**.
Convenções: 0.13, 0.14 (com as duas correções que esta coleta forçou), 0.15
(com a exceção do SCSI paralelo), 0.8/0.16.

---

## As cinco linhas

| # | Linha | Ano | Sinalização | ÷8 → MB/s | Codificação | Pós-cod. |
|---|---|---|---|---|---|---|
| 1 | SCSI paralelo | 1986 – 2002 | — (barramento paralelo) | — | **nenhuma** | **5 – 320** |
| 2 | SAS-1 | 2004 | 3,0 Gbit/s | 375 | 8b/10b | **300** |
| 3 | SAS-2 | 2010 | 6,0 Gbit/s | 750 | 8b/10b | **600** |
| 4 | SAS-3 | 2014 | 12,0 Gbit/s | 1.500 | 8b/10b | **1.200** |
| 5 | NL-SAS | — | herda da geração SAS do disco | — | — | herda |

Contas: `3×0,8÷8×1000 = 300` · `6×0,8÷8×1000 = 600` · `12×0,8÷8×1000 = 1.200`.

**Validação independente do método da 0.13.** O SAS-4 (2019, fora da tabela
porque o enunciado pede só 1/2/3) roda a 22,5 Gbit/s com codificação
**128b/150b**, e a fonte publica 2.400 MB/s. Nossa fórmula:
`22,5 × 128/150 ÷ 8 × 1000 = 2.400`. **Bate exatamente** — a mecânica das duas
colunas reproduz um valor publicado que não foi usado para construí-la.

## O SCSI paralelo não tem coluna de codificação — e isso é o ponto

É a **única linha paralela da tabela inteira**. Consequências que valem citar:

- A taxa é publicada nativamente **em MB/s**, não em bit/s: o barramento é
  byte-wide (8 ou 16 bits em paralelo), então não há ÷8 a fazer.
- **Não há codificação de linha.** As duas colunas da 0.13 colapsam num valor
  só. Codificação de linha é conceito de enlace serial — existe para o
  receptor recuperar o relógio do próprio sinal, e um barramento paralelo
  carrega o clock num fio separado.

Ou seja: a estrutura da tabela expõe sozinha a diferença arquitetural entre
paralelo e serial, sem precisar de prosa.

### Variantes da família (exceção declarada à 0.15 — uma linha só)

| Variante | Ano | Largura | Clock | Taxa |
|---|---|---|---|---|
| SCSI-1 | 1986 | 8 bits | 5 MHz | 5 MB/s |
| Fast SCSI | 1994 | 8 bits | 10 MHz | 10 MB/s |
| Ultra Wide SCSI | 1996 | 16 bits | 20 MHz | 40 MB/s |
| Ultra2 Wide | 1997 | 16 bits | 40 MHz | 80 MB/s |
| Ultra-160 | 1999 | 16 bits | 40 MHz DDR | 160 MB/s |
| **Ultra-320** | 2002 | 16 bits | 80 MHz DDR | **320 MB/s** |

A linha publica as pontas: **5 – 320 MB/s**, 64× em dezesseis anos.

## O achado do bloco: alcance encolhe conforme a taxa cresce

Ordenando o que já está coletado, em cobre:

| Interface | Alcance | Taxa pós-cod. |
|---|---|---|
| **SCSI paralelo (HVD)** | **25 m** | 320 MB/s |
| SCSI paralelo (LVD) | 12 m | 320 MB/s |
| SAS-1/2/3 | 10 m | 300 – 1.200 MB/s |
| USB 1.x / 2.0 | 5 m | 1,5 – 60 MB/s |
| eSATA | 2 m | 150 – 300 MB/s |
| SATA interno | 1 m | 150 – 600 MB/s |
| **USB4** | **0,8 m** | 4.848 MB/s |

A interface mais antiga e mais lenta da tabela tem **31× mais alcance** que a
mais nova e mais rápida. Não é coincidência: taxa alta em cobre exige
atenuação baixa, e atenuação cresce com frequência e comprimento. **O
progresso da banda foi pago em distância** — e é por isso que tudo que precisa
de alcance (FC, InfiniBand, iSCSI, no bloco 2e) sai do cobre ou sai do enlace
local. Material direto para a análise da tabela.

## Portabilidade (0.14) — a coleta corrigiu a própria decisão

| Linha | Hot-plug | Conector externo | Rótulo |
|---|---|---|---|
| SCSI paralelo | **não** | **sim** | **Média** |
| SAS-1/2/3 | **sim** | **sim** | **Alta** |
| NL-SAS | **sim** | **sim** | **Alta** (herda de SAS) |

Dois problemas apareceram aqui, os dois já corrigidos na 0.14:

1. **A regra não previa "sem hot-plug, com conector externo"** — exatamente o
   SCSI paralelo. Passou a valer **Média**, simétrico ao caso oposto.
2. **SAS estava classificado como Média por intuição de implantação.** A norma
   define hot-plug **e** conectores externos (SFF-8088, SFF-8644), então é
   **Alta**. O critério contrariou a intuição de quem o escreveu.

**Fonte primária do hot-plug do SCSI paralelo:** documento T10 94-230r2, que
existe justamente porque *"desenvolveu-se um requisito para dispositivos de
Hot Swap/Plugging que não foi plenamente atendido pela SCSI-3 SPI"*. Ou seja,
a norma base **não** cobre hot-plug; ele exigiu requisitos adicionais de
capacitância, ordem de contato do terra e terminação regulada. É a resposta
mais limpa que se podia querer: a própria T10 declarando a lacuna.

## NL-SAS — o enunciado está errado, e dá para provar

O enunciado lista SATA como *"também conhecida como NL-SAS"*. **Não é.**
NL-SAS é disco com **interface SAS** e com cabeça, mídia e rotação de disco
SATA enterprise. Interface e mídia são coisas diferentes, e o rótulo mistura
as duas.

Consequência para a tabela: **NL-SAS não é uma interface**, é uma classe de
dispositivo. A coluna *Camada* registra isso, e a linha herda as taxas e o
alcance da geração SAS que o disco implementa. É o segundo item do enunciado
que a coluna *Camada* desmonta, depois de HBA, M.2 e U.2 — e este é o único em
que o enunciado afirma algo factualmente incorreto, não apenas impreciso.

## Latência

**Não encontrada nas cinco linhas.** A T10 não publica grandeza de latência de
link. Já são **17 das 30 linhas** sem latência publicada.

## Pendências deste bloco

1. **Hot-plug do SCSI paralelo em enclosure SCA-2:** backplanes com conector
   SCA-2 ofereciam troca a quente na prática. Isso é recurso de gabinete, não
   da norma do barramento, e por isso a célula publica "não" — mas vale a nota,
   e não foi confirmado em fonte primária.
2. **Alcance do SAS por geração:** os 10 m são o valor geral publicado para
   SAS; não foi encontrado desdobramento por geração, e a física sugere que o
   limite passivo do SAS-3 (12 Gbit/s) seja menor que o do SAS-1.
3. **Anos do SAS-2 e SAS-3** (2010 e 2014) vêm de fonte secundária; outras
   fontes citam 2009 e 2013 para a aprovação do rascunho.

