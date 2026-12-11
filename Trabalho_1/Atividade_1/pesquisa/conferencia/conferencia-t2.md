# Conferência independente — Tabela 2

Conferência feita sem acesso às conclusões de rodadas anteriores. Fontes abertas
diretamente (USB-IF, SATA-IO, T10, PCI-SIG/Wikipedia, NVM Express, T11/FCIA,
IETF datatracker, IBTA/Wikipedia) e todas as conversões de sinalização →
pós-codificação recalculadas do zero em Python, a partir do valor bruto da
norma, sem consultar a fórmula ou o resultado já publicado em `tabelas.md`.

Resultado geral: a aritmética das 31 linhas bate — recalculei as ~25 células
numéricas de sinalização/pós-codificação de forma independente e todas
reproduzem exatamente os valores publicados (USB, SATA, SAS, PCIe, SATA
Express, InfiniBand SDR–EDR, e a validação cruzada do SAS-4). As citações de
T10 94-230r2, NVM Express 1.0, SATA-IO (FAQ 3.0 e página eSATA), PCI-SIG
(hot-plug opcional), FCoE (T11/ANSI) e as datas de M.2, SCSI paralelo e
FireWire também conferem palavra por palavra com a fonte. O que segue é só o
que não bateu.

---

## Divergências

### 1. Fibre Channel 32GFC: a codificação "256b/257b" não sustenta a célula de pós-codificação

**Onde está:** `tabelas.md`, Parte 2, linha Fibre Channel (nota ✦, tabela de
quatro leituras no `coleta/coleta-2e.md`, bloco "1. Fibre Channel").

**O que o arquivo afirma:** 32GFC usa codificação **256b/257b**; sinalização
3.506,2 MB/s (28,05 Gbd ÷ 8) × 256/257 = **pós-codificação 3.492,6 MB/s**.

**O que encontrei:** a Wikipedia (fonte 69, a mesma citada) de fato rotula
32GFC como "256b257b" na tabela de variantes — a transcrição da coleta é
fiel a ela. Mas a FCIA (Fibre Channel Industry Association, o próprio
consórcio por trás do padrão T11) descreve o mecanismo com mais precisão na
sua FAQ pública do 64GFC: 32GFC usa **64b/66b** para a codificação de linha,
com **FEC Reed-Solomon RS(528,514)** cuja obtenção dos bits de paridade passa
por "*um transcoder 256/257*" — ou seja, 256/257 é uma transformação de FEC
posterior ao 64b/66b, não o código de linha em si. A tabela de codificações da
própria `DECISOES.md` (0.13) nem lista "256b/257b" como opção — só 8b/10b,
128b/132b/64b/66b, 128b/130b e PAM-3 (não estabelecido) — então esta célula
usa uma categoria que nunca foi registrada como decisão.

Recalculando com 64b/66b (o código real, segundo a FCIA):
`3.506,25 × 64/66 = 3.400,0 MB/s`.

O teste decisivo é a própria tabela: nas outras cinco linhas da família FC, a
razão *publicado ÷ pós-codificação* é **exatamente 16/17** nas cinco (1GFC:
100/106,25; 2GFC: 200/212,5; 4GFC: 400/425; 8GFC: 800/850; 16GFC:
1.600/1.700 — as cinco batem em 0,941176...). Aplicando a mesma razão ao
32GFC: `3.400,0 × 16/17 = 3.200,0` — bate exatamente com os 3.200 MB/s que a
FC publica. Com o pós-cod de 3.492,6 (256/257) da tabela atual, a mesma conta
dá `3.492,6 × 16/17 = 3.286,7`, que **não** bate com os 3.200 publicados.

**Fonte usada:** FCIA, *64GFC FAQ* — https://fibrechannel.org/64gfc-faq/;
FCIA, *32GFC – Long Live Fibre Channel!* — https://fibrechannel.org/32gfc-long-live-fibre-channel/
(confirma os 3.200 MB/s publicados); recálculo próprio em Python.

**Argumento:** a célula de pós-codificação (3.492,6) foi obtida aplicando ao
32GFC um código de linha que a fonte primária do setor (FCIA) não atribui a
ele como codificação de linha — é uma etapa de FEC, não o análogo do 8b/10b
das outras linhas. O valor correto de pós-codificação, seguindo a definição
da própria 0.13 ("descontado o overhead da codificação de linha"), é
**3.400,0 MB/s** (64b/66b), não 3.492,6. A prova é interna à própria tabela:
o padrão 16/17 que as outras cinco gerações da família cumprem à risca só se
sustenta com 3.400,0, não com 3.492,6 — a linha do 32GFC é a única da família
que quebra um padrão que ela mesma estabeleceu nas cinco linhas anteriores.

---

### 2. Portabilidade do SATA Express marcada como "não derivável", mas a própria fonte citada resolve um dos dois fatos

**Onde está:** `tabelas.md`, Parte 1, linha SATA Express, coluna
Portabilidade (⊘); `coleta/coleta-2b.md`, bloco "Portabilidade (0.14)".

**O que o arquivo afirma:** hot-plug do SATA Express = "não encontrado";
como a 0.14 exige os dois fatos (hot-plug + conector externo) para derivar o
rótulo, e falta um, a portabilidade fica "não derivável", marcada ⊘.

**O que encontrei:** a Wikipedia — fonte 61 do `GUIA.md`, a mesma que forneceu
o restante dos dados desta linha (ano, configuração de pistas, taxas) — traz
no infobox do artigo *SATA Express*: **"Hotplugging interface: Yes"**. O
corpo do texto não desenvolve a afirmação (não há uma frase dedicada ao
tema), mas o campo está lá, no mesmo artigo já aberto para esta linha.

**Fonte usada:** https://en.wikipedia.org/wiki/SATA_Express (infobox).

**Argumento:** a régua do próprio enunciado ("nenhum número entra sem fonte")
não exige perfeição da fonte, exige que ela seja consultada por inteiro. O
infobox é a mesma classe de dado (Wikipedia, secundária) que sustenta ano,
pistas e taxa desta linha — não foi tratado como fonte válida só para
hot-plug. Se aceito com a devida ressalva de "infobox sem citação no corpo do
texto", o rótulo deixa de ser "não derivável" e passa a **Média** (hot-plug
sim, conector externo não — mesma combinação do SATA interno), por 0.14. No
mínimo, a lacuna declarada deveria registrar que o dado existe na fonte já
aberta, mesmo que fracamente sustentado, em vez de silenciá-lo como se a
consulta não tivesse encontrado nada.

---

### 3. A família InfiniBand omite a geração DDR sem declarar a omissão

**Onde está:** `coleta/coleta-2e.md`, bloco "3. InfiniBand — publica as duas, e
troca de codificação entre gerações" (tabela SDR/QDR/FDR/EDR/HDR/NDR);
`tabelas.md`, linha InfiniBand.

**O que o arquivo afirma:** a família tem seis leituras (SDR, QDR, FDR, EDR,
HDR, NDR), publicadas como uma única linha "internamente homogênea", com a
ressalva explícita, no relato do bloco: *"Pela letra da 0.15 seriam seis e
sete [linhas, para FC e InfiniBand respectivamente]"* — ou seja, a própria
coleta assume que a família InfiniBand tem **sete** gerações reais.

**O que encontrei:** a IBTA (a entidade normalizadora do InfiniBand, citada
como órgão desta família no `GUIA.md`) inclui **DDR** (Double Data Rate,
lançada por volta de 2005, 5 Gbit/s por pista, 8b/10b) como geração própria e
nomeada, entre SDR e QDR — confirmado também pela tabela de latência da
Wikipedia (fonte 70, a mesma já usada para as outras seis leituras), que
lista SDR, **DDR**, QDR, FDR10/FDR, EDR, HDR lado a lado. A tabela de
gerações do `coleta/coleta-2e.md` pula de SDR direto para QDR: a geração DDR não
aparece em lugar nenhum, nem nos dados, nem como exceção declarada.

**Fonte usada:** IBTA, *InfiniBand Roadmap* —
https://www.infinibandta.org/infiniband-roadmap-charting-speeds-for-future-needs/;
Wikipedia, *InfiniBand* — https://en.wikipedia.org/wiki/InfiniBand (tabela de
latência, coluna DDR).

**Argumento:** isto não muda o intervalo publicado (DDR, a 5 Gbit/s, cairia
entre SDR e QDR e não alteraria mínimo nem máximo da faixa), mas é uma
omissão de dado sem declaração — exatamente o que o `GUIA.md` pede para
evitar ("nenhum número entra... sem declarar"). O caso do SCSI paralelo, na
mesma tabela, mostra o padrão correto: publicar as pontas de uma família e
**declarar a exceção por nome**. Aqui a exceção não foi declarada — o relato
do próprio bloco chega a admitir que a família "seria sete linhas" pela letra
da 0.15, um número que só fecha contando a DDR, mas a tabela de dados do
mesmo bloco nunca a menciona. É inconsistência entre o que o relato sabe e o
que a coleta publica.

---

### 4. O cabeçalho da seção "Tabela 2" em `tabelas.md` está desatualizado e não bate com o estado real da coleta

**Onde está:** `tabelas.md`, abertura da seção "## Tabela 2 — Interfaces de
conexão", antes da Parte 1.

**O que o arquivo afirma:** *"Coleta em andamento (Etapa 2 do `ROADMAP.md`).
[...] Dados brutos e derivações: `coleta/coleta-2a.md` (USB) e `coleta/coleta-2b.md`
(ATA). **30 linhas** conforme a 0.15."*

**O que encontrei:** os cinco blocos de coleta (2a a 2e) estão completos, com
relato de fechamento em cada um; a tabela publicada tem **31 linhas** (contei
diretamente na Parte 1: 7 USB + 1 SCSI paralelo + 3 SAS + 3 SATA + 1 NL-SAS +
1 eSATA + 1 SATA Express + 3 PCIe + 1 NVMe + 1 M.2 + 1 U.2 + 2 FireWire + 1
HBA + 1 iSCSI + 1 FC + 1 FCIP + 1 FCoE + 1 InfiniBand = 31), e o próprio
`coleta/coleta-2d.md` registra explicitamente a mudança: *"A tabela passa de 30 para
31 linhas"* (pelo desmembramento M.2/U.2). A lista de convenções no mesmo
cabeçalho ("0.13 [...] 0.14 [...] 0.15 [...] 0.8/0.16") também não cita a
**0.17** (taxa por pista), que rege as notas de ×4 usadas nas linhas de PCIe
e InfiniBand da própria Parte 2.

**Fonte usada:** contagem direta das linhas da Parte 1 de `tabelas.md`;
`coleta/coleta-2d.md`, bloco "M.2 e U.2 — desmembrados em duas linhas".

**Argumento:** o texto de abertura da tabela ainda descreve um estado
intermediário (dois blocos coletados, contagem de 30) que os próprios
arquivos de coleta já superaram e documentam ter superado. Não afeta os
números das células, mas é uma inconsistência de coerência interna direta —
exatamente o tipo que o item 8 desta conferência pede para verificar entre a
tabela e os arquivos de coleta — e engana quem lê só o cabeçalho antes de
entrar nos blocos.

---

### 5. Granularidade inconsistente entre SCSI paralelo (uma linha, com exceção justificada) e Fibre Channel / InfiniBand (uma linha cada, sem a mesma justificativa)

**Onde está:** `DECISOES.md`, 0.15; `tabelas.md`, linhas SCSI paralelo, Fibre
Channel e InfiniBand; relato do bloco 2e em `coleta/coleta-2e.md`.

**O que o arquivo afirma:** a 0.15 estabelece "uma revisão de especificação,
uma linha", com **uma exceção declarada**: SCSI paralelo, porque é
"tecnologia morta" e desmembrá-la custaria seis linhas para uma família fora
de uso. USB, SATA e SAS, PCIe e FireWire seguem a regra à risca (uma linha
por geração). Fibre Channel e InfiniBand também ficam em uma linha cada, mas
o próprio relato do bloco 2e admite: *"Pela letra da 0.15 seriam seis e
sete... Diferente do SCSI paralelo, aqui não cabe o argumento da tecnologia
morta: as duas são vivas."*

**O que encontrei:** nada de novo aqui — é o próprio arquivo quem levanta o
problema e o deixa como "decisão pendente, seu critério" sem resolver.

**Fonte usada:** leitura direta de `coleta/coleta-2e.md` e `DECISOES.md` 0.15.

**Argumento:** isto não é uma lacuna de fonte, é uma inconsistência
metodológica não fechada. FC (1997–2016) e InfiniBand (2001–2022) têm
intervalos de geração comparáveis — em alguns casos mais longos — ao do USB
(1996–2022, sete linhas) e do SAS (2004–2014, três linhas), que foram
desmembrados sem hesitar. Manter FC e InfiniBand em uma linha cada, pelo
único motivo de que desmembrá-las "seria decisão sua" e ainda estarem "vivas"
(o que, pela lógica do próprio argumento, é razão para desmembrar, não para
não desmembrar), quebra a promessa de tratamento comparável entre tecnologias
comparáveis que a 0.15 e o item 9 desta conferência exigem. Ou a exceção do
SCSI paralelo se estende a FC/InfiniBand com uma justificativa equivalente
(e nenhuma foi escrita), ou as duas famílias deveriam ter sido desmembradas
como as demais — a tabela, hoje, não faz nem uma coisa nem outra
explicitamente: aplica o resultado da exceção (uma linha) sem aplicar o
requisito da exceção (justificá-la).

---

### 6. Modo USB 3.2 Gen 1×2 (10 Gbit/s, 8b/10b, duas pistas) não aparece em nenhuma Observação

**Onde está:** `tabelas.md` e `coleta/coleta-2a.md`, linha USB 3.2 (Observações: só
menciona "Gen 2×2 — duas pistas de 10 Gbit/s").

**O que o arquivo afirma:** a especificação USB 3.2 define os modos "Gen
1×1", "Gen 2×1" e "Gen 2×2" — e a linha da tabela cobre Gen 2×2 (20 Gbit/s,
128b/132b), com a Observação citando apenas esse modo.

**O que encontrei:** a especificação USB 3.2 também define o modo **Gen
1×2** — duas pistas de 5 Gbit/s cada, codificação 8b/10b, resultando em
10 Gbit/s brutos (800 MB/s pós-codificação) — um modo distinto do Gen 2×1
(uma pista de 10 Gbit/s, 128b/132b), embora ambos cheguem a taxas nominais
parecidas. A própria página consultada (fonte 54 do `GUIA.md`) lista Gen 1×2
ao lado de Gen 2×2 na tabela de nomenclatura da revisão 3.2.

**Fonte usada:** https://en.wikipedia.org/wiki/USB_3.0 (tabela de
nomenclatura USB 3.2).

**Argumento:** a 0.15 exige que "modo ou velocidade definido dentro da mesma
revisão vai para Observações e não gera linha" — e o bloco 2a cumpre essa
regra explicitamente para o USB4 v1.0 (nota do modo Gen 2×2 de 20 Gbit/s na
linha do USB4 v1.0). A mesma obrigação não foi cumprida para o Gen 1×2 dentro
da própria linha USB 3.2: é um modo real, da mesma revisão, com taxa e
codificação diferentes das publicadas na célula, e não há nota alguma sobre
ele. É uma aplicação inconsistente da própria regra dentro do mesmo bloco.

---

## Lacunas que consegui preencher

| Célula / pendência declarada | O que a coleta diz | O que encontrei | Fonte |
|---|---|---|---|
| Hot-plug do SATA Express (`coleta/coleta-2b.md`) | "não encontrado" → portabilidade ⊘ | Infobox da Wikipedia (mesma fonte já usada nesta linha) diz "Hotplugging interface: Yes" — ver divergência 2 | en.wikipedia.org/wiki/SATA_Express |
| Profundidade de fila do AHCI, 1×32 (`coleta/coleta-2d.md`, matéria-prima da Etapa 4) | "não confirmada em fonte primária" | Confirmado: "AHCI: One command queue; Up to 32 commands per queue" vs. NVMe "Up to 65535 queues; Up to 65536 commands per queue" — a comparação 1×32 contra 64K×64K está correta e pode ser citada | Wikipedia, *NVM Express* (a fonte primária da SATA-IO com a mesma comparação retornou erro 403 na consulta) |
| Anos dos RFCs de iSCSI e FCIP (`coleta/coleta-2e.md`, pendência) | "2004 ▲", não conferido contra os RFCs | Confirmado em fonte primária: RFC 3720 (iSCSI) = **abril de 2004**; RFC 3821 (FCIP) = **julho de 2004**. O "2004" já publicado está correto nos dois casos | IETF Datatracker — datatracker.ietf.org/doc/html/rfc3720 e /rfc3821 |
| Anos de PCIe Gen 3/4/5 vs. anúncio da PCI-SIG (`coleta/coleta-2d.md`, pendência) | "não conferidos contra o anúncio da PCI-SIG" | Wikipedia confirma 2010 (Gen3, nov/2010), 2017 (Gen4, jun/2017) e 2019 (Gen5, mai/2019) — datas já publicadas na tabela batem. Ainda não é a fonte primária (comunicado da PCI-SIG), mas fecha a data | en.wikipedia.org/wiki/PCI_Express |

---

## O que não consegui verificar

- **Distância máxima do SATA Express.** Não encontrei o dado nem na página da
  SATA-IO nem na Wikipedia (que também não traz o campo no infobox). A lacuna
  declarada em `coleta/coleta-2b.md` permanece.
- **Comprimento do cabo SATA interno (1 m) em fonte primária.** A página da
  SATA-IO consultada (ecossistema eSATA) não trata do cabo interno; não
  encontrei página primária da SATA-IO com esse número. Continua secundário.
- **eSATA a 6 Gbit/s em fonte primária.** Confirmei o inverso do que se
  buscava: a própria página da SATA-IO (fonte primária) só nomeia Gen1m e
  Gen2m (1,5 e 3,0 Gbit/s) — a lacuna está corretamente declarada, e minha
  tentativa de fechá-la em fonte primária também não encontrou 6 Gbit/s ali.
- **Alcance do SAS desdobrado por geração.** Wikipedia (SAS) repete o valor
  geral de 10 m sem desdobrar por SAS-1/2/3; não encontrei fonte que separe.
- **Taxa pós-codificação do USB4 v2.0.** Confirmei que a modulação é PAM-3
  com codificador 11b/7t (Synopsys, Keysight) e que a norma exige FEC
  Reed-Solomon adicional — mas nenhuma fonte publica o rendimento final em
  MB/s. Um cálculo aproximado (25,6 GBd × 11/7 ≈ 40,2 Gbit/s por pista × 2 =
  80,4 Gbit/s) sugere que os "80 Gbit/s" anunciados **já incluem** o ganho do
  PAM-3 — o que reforça a ressalva ⚠ já registrada na tabela (os 10.000 MB/s
  podem ser teto, não sinalização crua) — mas não permite calcular uma
  pós-codificação numérica defensável, ainda mais com a FEC adicional não
  quantificada. "Não encontrado" continua sendo a posição honesta aqui, mas
  o rótulo da coluna "Sinalização" para esta linha específica merece uma nota
  de que o número pode já estar contaminado pelo ganho de codificação — a
  tabela hoje não sinaliza essa dúvida na própria célula, só na nota ⚠ de
  rodapé.
- **Especificações completas da USB-IF (USB 3.2 Rev 1.1 e USB4 v2.0).** Não
  tentei burlar o aceite de licença do site da USB-IF — confirma o que o
  `GUIA.md` já declarava como pendência de fonte.
- **Distância máxima única do Fibre Channel e distância de trilha do PCIe.**
  Busquei e não encontrei valor único para nenhum dos dois — a fonte publica
  FC por velocidade, e trilha de PCIe só existe em guias de layout de
  fabricante não públicos. As lacunas declaradas se confirmam como reais.
- **Hot-plug do SCSI paralelo via backplane SCA-2 em fonte primária.** Não
  fui atrás de um datasheet de backplane SCA-2; a nota permanece sem
  confirmação primária, como o arquivo já registra.
