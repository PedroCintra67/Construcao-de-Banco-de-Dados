# Decisões metodológicas — Etapa 0

Convenções fechadas **antes** da coleta. Mudar qualquer uma destas depois
invalida dado já coletado.

Estas decisões são replicadas no `postmortem.md` §2 (autoria) e consolidadas
na Seção *Metodologia e delimitações* do `relatorio/main.tex`, que é o lugar
único delas no relatório.

---

## Conferência da fonte (feita antes de decidir)

Tabela 16.1 lida diretamente em Elmasri & Navathe, 7ª ed., p. 545
(PDF p. 576), seção 16.1.1. Resultados:

- A reprodução da tabela original no `relatorio/main.tex` **bate linha por
  linha** com o livro, nas 7 linhas e nos 4 valores de cada. Nada a corrigir.
- **Moeda: dólar americano.** A coluna é `Commodity Prices (2014)`, com valores
  de `$100–$20K` a `$2.5K–$30K`.
- **Nota de rodapé `**` do livro:** *"Costs are based on commodity online
  marketplaces."* Ou seja, o preço original **não é MSRP do fabricante — é
  preço de varejo on-line.**
- **Nota de rodapé `*` do livro:** *"Capacities are based on commercially
  available popular units in 2014."* Ou seja, **unidades populares**, de
  mercado principal, não os extremos do catálogo.

---

## 0.1 — Moeda e mercado

**Decisão: dólar americano (USD), mercado dos EUA, preço de varejo on-line.**

Justificativa:

1. A Discussão 2 é uma **atualização** da Tabela 16.1, e a tabela original está
   em dólar. Trocar a moeda destruiria a comparação com 2014, que é a afirmação
   mais forte que essa tabela pode produzir.
2. O próprio livro declara na nota `**` que usou *commodity online
   marketplaces*. Adotar varejo on-line não é escolha arbitrária deste
   trabalho — é **herdar a metodologia da fonte que se está atualizando**, e
   isso é citável.
3. Várias linhas não têm varejo brasileiro com preço público (drive LTO,
   jukebox, SSD enterprise). Em BRL a tabela ficaria incompleta.

Limitação a declarar no relatório: o preço em USD não reflete o custo de
aquisição no Brasil, que carrega tributo de importação e câmbio — variáveis
alheias à tecnologia de armazenamento.

## 0.2 — Ponto da faixa que alimenta o preço/KB

**Decisão (2ª revisão, 05/09): a coluna traz um número único por linha, no SKU
com o MELHOR preço/KB da linha de produto.** A faixa completa vai em nota, e o
SKU usado é identificado ao lado do resultado.

Justificativa: a coluna existe para comparar tecnologias entre si, e o critério
justo é avaliar cada uma no ponto em que ela rende mais. É reprodutível e
dispensa julgamento sobre qual SKU seria "o típico".

> **1ª versão, descartada:** faixa calculada nos dois extremos. Falhava na
> ordem (menor preço ÷ menor capacidade dá o preço/KB **mais alto**), no
> pareamento (pressupõe linha de produto única) e no limite aberto (`$1M+` do
> jukebox).
>
> **2ª versão, descartada:** número único no **SKU de maior capacidade**.
> Assumia que o maior SKU tem o melhor preço/KB. **A coleta do bloco 1a
> refutou isso em duas das três linhas:**
>
> | Linha | Onde ficou o melhor $/KB |
> |---|---|
> | RAM (Samsung M321R) | no **menor** SKU da família (16 GB) |
> | SSD (Samsung 9100 PRO) | no **2 TB**, de quatro capacidades — o 8 TB é 66% mais caro por KB |
> | USB (SanDisk SDCZ890) | no **maior** SKU (2 TB) |
>
> Três linhas, três posições. A regra "maior SKU" teria reportado a RAM
> **10,6%** e o SSD **66%** mais caros do que a tecnologia oferece. (Uma versão
> anterior dizia 19% na RAM; aquele valor é o do SKU de 64 GB, que é o de pior
> preço/KB da família mas **não** o de maior capacidade, que é o que a regra
> descartada selecionaria.)

**Restrição que isto impõe à coleta:** cada linha exige **todos** os SKUs da
família com preço, não apenas um. O melhor só se conhece calculando todos.

## 0.3 — Unidade de kilobyte

**Decisão: KB = 1.000 bytes (SI).**

Justificativa: existem duas convenções em uso simultâneo, e elas discordam.

| Quem | Convenção |
|---|---|
| Fabricantes de disco e SSD | **base 10** — 1 KB = 1.000 bytes |
| Sistemas operacionais (Windows e outros) | **base 2** — 1 KiB = 1.024 bytes |

É daí que vem o efeito conhecido: um drive novo de 500 GB aparece como
**~465 GB** no sistema operacional. Não sumiu nada — são 500 × 10⁹ bytes
divididos por 2³⁰, que dá 465,66.

Como **se paga pela capacidade anunciada**, e ela é anunciada em base 10, o
denominador do preço/KB é base 10. Usar 1.024 no denominador com uma capacidade
base-10 no numerador misturaria as duas convenções dentro da mesma razão.

**Exceção obrigatória — linha de RAM.** Memória é a exceção do mercado: é
genuinamente comercializada em base 2. Um módulo anunciado como 16 GB são
16 GiB = 17,18 × 10⁹ bytes. A capacidade da RAM é **convertida para bytes
decimais antes da divisão**, sob pena de um erro de ~7% no preço/KB dessa
linha. O descasamento cresce com o prefixo: ~7% em GB, ~10% em TB. Registrar
em nota de rodapé.

## 0.4 — Data de corte das cotações

**Decisão: janela única de 05 a 07/09/2026 para todas as 7 linhas.**

Justificativa: preços colhidos em semanas diferentes não formam uma fotografia
de nada. Uma janela curta e única deixa a tabela datável e reproduzível.
A data entra no cabeçalho da coluna de preço, como no original ("2014").

**Regra de escape — linhas sem preço público.** Bibliotecas e jukeboxes de
fita não têm preço de varejo: são vendidos por cotação comercial. Suspeita-se
que o próprio livro esbarrou nisso, daí o limite aberto `$1M+`. Para linhas
nessa condição, na ordem: (1) preço de lista publicado por revendedor
autorizado; (2) fonte secundária (análise setorial, notícia), **marcada como
secundária**; (3) declarar preço indisponível e deixar o preço/KB vazio,
registrando a indisponibilidade como resultado. Nunca estimar por
plausibilidade.

## 0.5 — Largura de banda: pico ou sustentada

**Decisão: sequencial de datasheet, rotulado explicitamente como pico, nas 7
linhas. Nota de rodapé apenas na linha do SSD com o valor sustentado.**

Justificativa: o número sustentado quase nunca é publicado pelo fabricante;
exigi-lo deixaria a coluna impreenchível. Usar o datasheet mantém a coluna
homogênea (só fonte primária). O rótulo "pico" impede o erro de apresentar
rajada como estado estável.

A linha do SSD ganha a nota porque é onde o penhasco é dramático: o cache SLC
absorve a rajada e, esgotado, a taxa de escrita cai de milhares para centenas
de MB/s. Isso não é curiosidade de hardware — checkpoint, bulk load,
reconstrução de índice e descarga de WAL são exatamente escrita sequencial
longa. **O Gerente de Armazenamento vive no sustentado, não no pico.**
Desenvolver na Seção *Impacto no Gerente de Armazenamento*.

**Convenção de unidade que acompanha:** `MB/s = 10⁶ bytes/s`, sempre em bytes,
nunca em bits. Interfaces especificadas em gigabit (Fibre Channel, InfiniBand,
Ethernet para iSCSI/FCoE) são convertidas, e a conversão é declarada. O fator 8
é o erro mais provável da Tabela 2.

## 0.6 — O preço da mídia inclui o leitor?

**Decisão: preço e capacidade permanecem no mesmo denominador — o preço é o da
unidade cuja capacidade a linha mede. Cada linha declara se exige leitor
separado e quanto ele custa. Acrescenta-se um cálculo de ponto de equilíbrio.**

Justificativa: misturar mídia e leitor num único número quebra a razão
preço/KB, porque capacidade e preço passariam a medir coisas diferentes.
Mas omitir o leitor faz a fita aparecer como o storage mais barato existente —
e fita sem drive não se lê. Um cartucho LTO custa ordem de dezenas de dólares;
o drive que o lê custa milhares.

A saída honesta é manter a razão limpa e tratar o custo do leitor como o que
ele é: um **custo fixo de entrada**. Daí o cálculo:

> A partir de quantos cartuchos o custo total (drive + N mídias) por KB fica
> abaixo do custo por KB de disco magnético?

Esse ponto de equilíbrio é contribuição original do trabalho, responde
sozinho à pergunta óbvia de debate ("mas e o drive?") e explica por que fita
sobrevive em arquivamento e não em escala pequena.

**Aplicação ao jukebox (05/09):** a biblioteca entra **carregada** — chassi
com drives mais os cartuchos que produzem a capacidade declarada. É a única
forma de manter preço e capacidade no mesmo denominador. O livro parece ter
usado capacidade de slots com preço de biblioteca vazia, o que mistura os
denominadores; a diferença é registrada em nota.

**Enquadramento obrigatório.** O cálculo responde *"a partir de que volume a
fita fica mais barata que o disco **para arquivamento**"* — e não *"a fita
vence o disco"*. Fita e disco não são substitutos: separa-os cerca de seis
ordens de grandeza de access time. Comparar as duas por preço/KB sem essa
qualificação é a brecha mais óbvia para uma pergunta de debate.

## 0.7 — Access time

**Decisão (revisada em 05/09): derivar apenas na linha de disco magnético.
Todas as demais herdam o valor de 2014, marcadas com `\herdado{}` (†). Toda
derivação mostra a fórmula em nota.**

| Linha | Tratamento |
|---|---|
| Main Memory — RAM | Herdar (†) — ver ressalva abaixo |
| Flash Memory — SSD | Herdar (†) — datasheet publica IOPS e às vezes latência a QD1, que **não é** a mesma grandeza |
| Flash Memory — USB stick | Herdar (†) |
| **Magnetic Disk** | **Herdar (†)** + declarar o piso rotacional de 4,16 ms — ver abaixo |
| Optical Storage | Herdar (†) |
| Magnetic Tape | Herdar (†) — avaliar *load-to-ready*, quando publicado |
| Tape jukebox | Herdar (†) |

### A derivação do disco também caiu (05/09)

O disco magnético era a única linha que seria derivada. **A Seagate não publica
seek médio** — nem no datasheet do Exos M, nem no Product Manual. O Product
Manual do Exos X18 (geração anterior, CMR) também não publica, então é prática
consolidada da linha, não omissão recente do HAMR.

O que a Seagate publica é **latência média de 4,16 ms**, que é apenas a meia
rotação a 7200 RPM — um dos dois termos da soma. Publicá-la como *access time*
repetiria o erro da RAM: sugeriria queda de 10 ms para 4 ms, na direção
lisonjeira.

**Decisão:** a célula herda os 10 ms de 2014 (†), e uma **nota declara os
4,16 ms de latência rotacional publicados hoje** — que são **idênticos** aos de
2014, porque 7200 RPM é padrão da classe há mais de duas décadas. A lacuna vira
achado: todo ganho de HDD no período veio de densidade e taxa sequencial,
nenhum de latência.

**Resultado:** as sete linhas ficam herdadas. A coluna *Access time* passa a ser
inteiramente †, e isso é um resultado do trabalho — **nenhum fabricante das sete
categorias publica hoje a grandeza que a Tabela 16.1 pedia em 2014.**

### Ressalva sobre a RAM (versão anterior descartada)

A primeira versão desta decisão mandava derivar o access time da RAM por
`t = 2000 × CL ÷ f(MT/s)`. **A fórmula está errada para o fim pretendido:** ela
calcula *CAS latency* — o intervalo entre o strobe de coluna e a saída do dado,
com a linha já aberta. Não inclui ativação de linha (tRCD), precharge,
controlador de memória nem barramento.

Num DDR5-6000 CL30 a fórmula dá **10 ns**, contra os **30 ns** do livro. Isso
sugeriria que a latência de acesso à memória caiu três vezes desde 2014, o que
é falso: a latência ponta a ponta medida em sistemas DDR5 fica em torno de
70–90 ns, igual ou pior que na era DDR3, porque o ganho de frequência veio com
mais estágios e mais overhead de controlador. Os 30 ns do livro tampouco eram
CAS latency — um DDR3-1600 CL9 de 2014 dá 11,25 ns de CAS.

O erro tem uma propriedade que o torna pior que a média: **erra na direção
lisonjeira.** Produz um número com cara de progresso, entra na tabela sem
levantar suspeita e sustentaria uma frase de conclusão falsa.

Derivar `tRCD + CL` (~20 ns) e rotular honestamente como *latência de acesso à
coluna com linha fechada* seria defensável, mas continua sem controlador e sem
barramento, e deixaria de ser comparável com a linha que atualiza. **Herdar é a
posição honesta**, e o enunciado a autoriza explicitamente.

Registrado no `postmortem.md` §4.

## 0.8 — Itens do enunciado que não são interfaces

**Decisão: acrescentar coluna "camada" à Tabela 2, admitindo valor duplo.**

A lista do enunciado mistura níveis de abstração. A coluna torna isso explícito:

| Camada | Exemplos |
|---|---|
| Barramento local | PCIe, SATA, SAS, USB, FireWire, SCSI paralelo |
| Protocolo / conjunto de comandos | NVMe, SCSI, ATA, iSCSI |
| Fator de forma / conector | M.2, U.2, eSATA |
| Adaptador | HBA |
| Transporte sobre rede | iSCSI, FCIP, FCoE, InfiniBand, FC |

A coluna entra na **parte 1** da tabela partida. Itens que ocupam duas camadas
recebem as duas (iSCSI é protocolo **e** transporte sobre rede). Notas a
registrar:

- **NL-SAS não é sinônimo de SATA**, apesar de o enunciado sugerir. É disco de
  mídia SATA com eletrônica e conjunto de comandos SAS.
- **SATA Express** nunca chegou a volume comercial; foi superado por M.2 e U.2.
  Aparece na tabela porque o enunciado lista, marcada como obsoleta.
- **M.2 e U.2 não são protocolos.** São fatores de forma que podem carregar
  tanto SATA quanto NVMe sobre PCIe.

## 0.9 — Preço praticado ou preço de lista

**Decisão: preço de venda efetivamente praticado na data**, não o preço de
lista.

Justificativa: é o que se paga, e é a leitura fiel da nota `**` da tabela
original — *"costs are based on commodity online marketplaces"*. Marketplace
pratica preço de venda, não tabela.

> **Correção (06/09) — o caso que motivava esta decisão não existe.** Uma
> versão anterior afirmava que o 9100 PRO de 2 TB estava a $399,99 contra
> **$679,99 de lista**, "41% de diferença". A reconferência da mesma URL **não
> encontra $679,99 em lugar nenhum**. O que a página mostra é um cluster de
> ofertas de vendedores diferentes — $396,00 (MobileMonster), $398,85
> (DealsADay), $399,99 (Newegg), $406,65 (NothingButSavings) — com o valor da
> própria Newegg riscado como referência. **Numa listagem de marketplace os
> preços empilhados são sellers, não MSRP.**
>
> Consequência: a distinção "venda × lista" **não é a regra operante** desta
> família de páginas. A regra que de fato vale é a sub-regra de disponibilidade
> abaixo — *menor oferta com estoque entre os vendedores*. O preço adotado no
> SSD ($399,99) fica no topo de um cluster de 2,6% de amplitude, o que é
> irrelevante, mas foi adotado pelo motivo errado.

**Consequência:** a tabela fica mais volátil, o que eleva a importância da data
de corte (0.4). Registrar preço de lista junto, quando visível, para que o
leitor veja o desconto.

**Sub-regra de disponibilidade (05/09).** Quando o mesmo SKU aparece em vários
varejistas, vale o **menor preço com estoque**, não o menor preço listado. É
coerente com o critério de disponibilidade comercial que já levou ao descarte
de dois pen drives. A faixa completa, com a situação de estoque de cada
listagem, vai em nota.

Caso que motivou: o Exos M **ST30000NM004K** varia **1,88×** entre listagens —
de $1.199,99 sem estoque a $2.250,00 em estoque; o **ST32000NM004K** varia
1,52×. A dispersão é correlacionada com disponibilidade e é, ela própria,
evidência do choque de oferta de 2026.

> **Correção (06/09).** Uma versão anterior afirmava dispersão de **2,8× no
> mesmo SKU**, comparando $843,99 a $2.250,00. Os dois preços são de **SKUs
> diferentes** (32 TB e 30 TB) e a razão é 2,67×, não 2,8×. A dispersão dentro
> do mesmo part number é menor, mas continua anormal para varejo.

**Ressalva a declarar:** os preços "com estoque" adotados são, em boa parte, de
**terceiros em marketplace**, não do varejista. O critério é reprodutível, mas
herda a volatilidade do vendedor — parte da dispersão observada pode ser
diferença entre sellers, e não entre varejistas. Identificar o vendedor ao lado
do preço.

## 0.10 — Correção monetária na comparação com 2014

**Decisão: a tabela traz preço nominal; a correção pela inflação entra na
seção de análise.**

Justificativa: o livro publicou valores nominais de 2014, e manter nominal
preserva a comparação célula a célula com a fonte — que é o objeto da
Discussão 2. Mas comparar nominal de 2014 com nominal de 2026 sem ressalva
exagera qualquer variação, e é a primeira objeção que um debate levanta.

Onde isso pesa: o preço por GB de **RAM** hoje ($29,56–$44,28) é nominalmente
**maior** que o de 2014 (~$20–$25). Corrigido pela inflação do dólar no
período, os valores de 2014 equivalem a algo próximo de $27–$34, e o quadro
passa de "encareceu muito" para "entre estável e moderadamente maior".

A afirmação que o trabalho sustenta é a mais fraca e a mais sólida: **o preço
por GB de RAM não caiu em doze anos**, ao contrário de todas as outras linhas e
ao contrário do que o livro afirma na mesma página da tabela (*"Cost of storage
is generally going down at all levels of this hierarchy"*). A causa é
documentada: a demanda de data center para IA absorveu a produção de DRAM.

### Índice adotado (fechado em 06/09)

**CPI-U, média anual de 2014 = 236,736; julho de 2026 = 333,918.** Fator
acumulado **1,4105** — inflação de **41,1%** no período.

Fonte: série histórica do CPI-U —
https://www.usinflationcalculator.com/inflation/consumer-price-index-and-annual-percent-changes-from-1913-to-2008/

*(Uma estimativa anterior usava fator 1,36–1,38 sem fonte; o valor correto é
1,4105.)*

### O achado da RAM, nominal e real

| Base de 2014 | Em dólar de 2026 | Hoje (RDIMM, $29,56/GB) | Nominal | **Real** |
|---|---|---|---|---|
| $20,00/GB — melhor da faixa do livro | $28,21 | $29,56 | +47,8% | **+4,8%** |
| $25,00/GB — pior da faixa do livro | $35,26 | $29,56 | +18,2% | −16,2% |

**A comparação válida é a primeira**, por coerência com a decisão 0.2: a coluna
publica o **melhor** $/KB da linha em 2026, então tem de ser confrontada com o
**melhor** de 2014. Confrontá-la com o pior seria trocar de régua no meio.

**Em termos reais o preço da RAM subiu 4,8% em doze anos.** É muito menos que os
48% nominais, e a frase honesta continua sendo a mais fraca: **não caiu** — ao
contrário de todas as outras linhas.

### Duas premissas do achado da RAM que precisam estar escritas

**(a) O valor de 2014 depende de um pareamento que a decisão 0.2 rejeita.**

O livro publica, na linha de RAM, `4GB–1TB` e `$100–$20K`. Não publica nenhum
$/GB. Os "$20 a $25/GB" só existem fazendo `$100 ÷ 4 GB` e `$20.000 ÷ 1 TB` —
ou seja, **parear o preço mínimo com a capacidade mínima e o máximo com a
máxima**. É exatamente o método que a decisão 0.2 declarou inválido na sua 1ª
versão descartada.

Sem esse pareamento o livro não sustenta nenhum $/GB: as duas faixas são
independentes, e combiná-las livremente daria de $0,10/GB a $5.000/GB.
**A premissa é inevitável — não há dado de SKU em 2014 — mas precisa estar
declarada**, e com ela o reconhecimento de que a comparação é assimétrica: o
numerador de 2026 vem da regra nova, o denominador de 2014 da regra rejeitada.

*Providência cumprida (06/09).* Âncora externa obtida: **$7,0656/GB em 2014**,
de compilação baseada no dataset **McCallum** (jcmit.net), hblok.net e
TrendForce, na métrica *"varejo consumidor mais barato"* —
https://raw.githubusercontent.com/fromknowware/memory-index/main/research/ram-prices.md
(dataset primário em https://dam.stanford.edu/memory-prices.html). **Fonte
secundária**, é uma compilação, não a série original.

**O resultado sustenta a escolha de RDIMM.** O valor externo de 2014 é
$7,07/GB para consumo; o valor implícito no livro é $20/GB — **2,83× maior**,
no mesmo ano. Um livro cuja linha de RAM está três vezes acima do varejo
consumidor da época **não estava descrevendo memória de consumo**. É a
evidência que faltava para a premissa (b) abaixo.

**(b) O sinal do achado depende da categoria escolhida para representar a
linha em 2026.**

| Leitura de 2026 | $/GB | vs. ~$20/GB de 2014 |
|---|---|---|
| **RDIMM ECC de servidor** (adotado) | $29,56 | **+48%** |
| DDR5 de consumo (kit 32 GB a ~$400) | $12,50 | **−38%** |

A escolha de RDIMM é defensável, e a justificativa precisa estar **escrita**:

1. A faixa do livro vai até **1 TB**, que não existe fora de configuração de
   servidor. Se a linha de 2014 chega lá, ela não é de consumo.
2. Os próprios **$20–25/GB de 2014 são altos demais para DDR3 de consumo**
   daquele ano, cuja ordem era $8–10/GB. Isso é indício de que a faixa do livro
   já era de classe servidor. *(A verificar com fonte.)*
3. O trabalho é sobre o **Gerente de Armazenamento de um SBD**, cuja RAM é o
   *buffer pool* — memória ECC registrada, em servidor.
4. Disco, fita e jukebox já foram escolhidos em nível enterprise. RAM de
   consumo seria a única linha de mercado consumidor no topo da hierarquia.

**O sinal não inverte quando se compara como com como (06/09).** A tabela
acima confrontava um valor de 2026 de consumo contra um valor de 2014 do livro
— que a âncora externa mostrou **não ser** de consumo. Refazendo com bases
homogêneas:

| Comparação | 2014 | Em dólar de 2026 | 2026 | Nominal | **Real** |
|---|---|---|---|---|---|
| **Consumo × consumo** (âncora externa) | $7,07/GB | $9,97 | $12,50/GB | +76,9% | **+25,4%** |
| **Servidor × servidor** (livro × RDIMM) | $20,00/GB | $28,21 | $29,56/GB | +47,8% | **+4,8%** |

**As duas leituras sobem em termos reais.** A objeção de que "o sinal da tese
depende da categoria escolhida" se dissolve: ela vinha de comparar 2026 de
consumo contra 2014 de servidor. Com bases homogêneas, RAM encareceu em real
nos dois recortes — e mais no de consumo.

*Ressalva de método:* a âncora de 2014 é "DIMM de consumo mais barato do ano",
enquanto os $12,50/GB de hoje vêm de um kit DDR5-6000 CL30 **de mercado
principal**, não do mais barato disponível. As metodologias não são idênticas, e
o viés dessa diferença joga **contra** o achado — o mais barato de hoje seria
menor que $12,50. Declarar.

Os dois números devem ser publicados de qualquer forma: apresentar a leitura de
consumo e explicar a escolha é o que torna o achado defensável.

## 0.11 — Comparabilidade com 2014: onde vale e onde não vale

**Decisão: a comparação célula a célula com a Tabela 16.1 é declarada válida em
quatro linhas e inválida em três.**

| Linha | Comparação com 2014 | Motivo |
|---|---|---|
| RAM, SSD, USB stick, Magnetic Disk | **válida** | Livro e trabalho precificam o mesmo objeto: o dispositivo |
| Optical, Magnetic Tape, Tape jukebox | **inválida** | O livro precificou **sistema**; este trabalho precifica **mídia** (decisão 0.6) |

Evidência de que o livro precificou sistema nessas três linhas:

| Linha (2014) | Capacidade | Preço | $/GB implícito | Comentário |
|---|---|---|---|---|
| Magnetic Tape | 2,5–8,5 TB | $2.5K–$30K | $1,00 – $3,53 | Um cartucho LTO-6 custava ~$25 em 2014 — $0,01/GB. Cem vezes menos. |
| Optical Storage | 50–100 GB | $100 | $1,00 – $2,00 | $100 em 2014 compravam um gravador BD, não um disco |
| Tape jukebox | 25 TB – 2,1 EB | $3K – $1M+ | $0,12 – $0,000476 | Teto de catálogo sem o preço correspondente |

**Por que isto precisa estar declarado.** As decisões 0.1 e 0.10 se justificam
por **preservar** a comparação com 2014 — a 0.1 diz que trocar a moeda
"destruiria a comparação, que é a afirmação mais forte que essa tabela pode
produzir". Mas a decisão 0.6 já a destrói em três das sete linhas, e nenhuma
das três decisões mencionava as outras. Sem a declaração, o relatório
apresentaria a fita como tendo caído **109×** desde 2014, quando a maior parte
dessa queda é artefato de estar medindo mídia contra sistema.

**Isto não é um defeito do trabalho — é mais um achado sobre a fonte.** A
Tabela 16.1 mistura critérios de precificação entre linhas sem declarar, e este
trabalho, ao adotar um critério único e declará-lo, torna a inconsistência
visível. Entra em "Considerações e dúvidas em aberto" ao lado do erro de banda
do jukebox.

## 0.12 — Viés da regra do melhor caso, e por que ele favorece o rigor

A decisão 0.2 publica o **melhor $/KB** de uma família identificada; o livro
publica **faixas** de "unidades populares". Comparar melhor caso de 2026 contra
faixa de 2014 empurra sistematicamente na direção de *"ficou mais barato"*.

Nas linhas em que o trabalho conclui que o preço caiu, **parte da queda vem da
regra, não do mercado** — e isso precisa ser dito.

Mas na linha da RAM o viés **joga contra a tese**: a regra escolhe o SKU mais
barato da família, e ainda assim o resultado é mais caro que 2014. **O achado
principal sobrevive ao viés que o desfavorece**, e esse é um argumento forte a
favor dele, que vale declarar explicitamente.

**Pendência de conformidade:** o enunciado pede capacidade e preço atualizados
"com as **faixas** atuais". A coluna de preço da Tabela 1 traz faixa em 3 das 7
linhas (RAM, SSD, USB) e valor único nas outras 4 (disco, óptico, fita,
jukebox). O preço/KB único é coerente com a 0.2, mas a **coluna de preço
precisa virar faixa nas sete linhas** antes da entrega.

## 0.13 — Taxa de sinalização × taxa pós-codificação (Tabela 2)

**Decisão: a Tabela 2 publica duas colunas de taxa — sinalização (valor da
norma em bit/s, convertido por ÷8) e pós-codificação (descontado o overhead
da codificação de linha), com a codificação declarada.** Onde a eficiência
não for estabelecível em fonte, a pós-codificação recebe "não encontrado" e a
de sinalização permanece.

| Codificação | Onde | Overhead |
|---|---|---|
| 8b/10b | SATA 1/2/3, SAS-1/2, USB 3.0, PCIe Gen 1/2 | **20%** (razão 4/5) |
| 128b/132b e 64b/66b | USB 3.1/3.2, USB4 Gen 2 e 3 | **~3%** (razão 32/33) |
| 128b/130b | PCIe Gen 3+ e o que carrega PCIe (SATA Express, NVMe) | **~1,5%** (razão 64/65) |
| 64b/66b | Fibre Channel 16GFC e 32GFC, InfiniBand FDR+ | **~3%** (razão 32/33) |
| PAM-3 (11b/7t) | USB4 v2.0 | não estabelecido |

**Só o código de linha entra nesta conta.** Transcodificador e FEC são etapas
posteriores e **não** substituem a codificação de linha no cálculo. Se uma
fonte atribuir a uma interface um código que não aparece nesta tabela, isso é
sinal de alerta, não de categoria nova — confira antes de publicar.

> **Correção (06/09), pela conferência independente.** A linha do 32GFC
> publicava codificação **256b/257b** e pós-codificação de 3.492,6 MB/s,
> transcrito da Wikipedia. A FCIA é precisa: *"In 32GFC a RS(528,514) was used
> and the extra parity bits needed came from transcoding the 64/66 data using
> a 256/257 transcoder"* — o código de linha é **64b/66b**, e o 256/257 é
> transcodificação para alimentar a FEC. Valor corrigido para **3.400,0 MB/s**.
> O sintoma que deveria ter me alertado estava aqui: **256b/257b não constava
> desta tabela**, e uma célula usou uma categoria que nenhuma decisão havia
> registrado.

> **Correção (06/09).** A primeira versão desta tabela punha PCIe Gen 3+ na
> linha do 128b/132b. **PCIe usa 128b/130b**, que é razão diferente (64/65,
> ~1,5%, contra 32/33, ~3%). O erro teria produzido três células erradas no
> bloco 2d, todas para baixo. Pego ao montar o bloco 2b, antes de qualquer
> número de PCIe ser publicado.

Publicar só um dos dois quebra nas duas direções: só sinalização faria SATA
3.0 aparecer como 750 MB/s, contra os 600 MB/s que o mercado inteiro publica;
só pós-codificação esconde a origem do número e esvazia a célula onde a
eficiência não é publicada. É o análogo da 0.5 (pico × sustentado) nesta
tabela, e põe a armadilha do fator 8 lado a lado consigo mesma, onde ela fica
visível. Unidade herdada da 0.5: `MB/s = 10⁶ bytes/s`.

> **Caso que motivou (06/09).** A linha USB4 publicou `4.848 – 10.000 MB/s`
> como intervalo único, misturando pós-codificação (40 Gbit/s × 32/33 ÷ 8)
> com sinalização pura (80 Gbit/s ÷ 8) — a razão lida daria 2,06× em vez de
> 2,00×. Agravante: com PAM-3 a 11b/7t e ~25,6 GBd por pista, os 80 Gbit/s do
> anúncio podem já ser taxa codificada, e "não encontrado" na pós-codificação
> é a posição honesta nas duas hipóteses.

## 0.14 — O que "portabilidade" significa nesta tabela

**Decisão: portabilidade é conectar e desconectar sem parar o sistema e poder
levar o dispositivo, derivada de dois fatos de norma — hot-plug previsto?
conector externo previsto?**

| Hot-plug | Conector externo | Rótulo | Exemplos |
|---|---|---|---|
| sim | sim | **Alta** | USB, eSATA, **SAS**, FireWire, FC, iSCSI |
| sim | não | **Média** | SATA interno, U.2 |
| não | sim | **Média** | SCSI paralelo |
| não | não | **Baixa** | M.2, PCIe em slot |

> **Duas correções (06/09), ambas forçadas pela coleta do bloco 2c.**
>
> **A regra tinha um buraco:** a primeira versão não previa *sem hot-plug, com
> conector externo* — o caso do SCSI paralelo, que sai da caixa mas exige
> desligar. Passa a ser **Média**, pelo mesmo motivo do caso simétrico: um dos
> dois eixos satisfeito.
>
> **SAS estava no rótulo errado.** Fora classificado como Média por intuição
> de implantação (SAS "é coisa de dentro do servidor"). A norma define
> hot-plug **e** conectores externos (SFF-8088 e SFF-8644), então é **Alta**.
> Vale registrar que **o critério contrariou a intuição de quem o escreveu** —
> é a evidência mais forte de que ele mede alguma coisa, e não apenas confirma
> impressões.

O enunciado pede a coluna sem definir o termo, e as leituras concorrentes
(universalidade do padrão, interoperabilidade) discordam entre si e não têm
fonte primária — seriam a célula mais fácil de contestar no debate. Os dois
fatos adotados saem da especificação, e são a leitura que toca o tema da
disciplina: adicionar ou remover dispositivo sem parar o sistema é janela de
manutenção e disponibilidade. Popularidade do padrão vai para Observações.

**Restrição à coleta:** cada linha exige os **dois fatos com fonte**. O
rótulo é derivado, nunca coletado.

## 0.15 — Granularidade das linhas da Tabela 2

**Decisão: uma revisão de especificação, uma linha. Modo ou velocidade
definido dentro da mesma revisão vai para Observações e não gera linha.**

Aplicação: USB 3.0 / 3.1 / 3.2 viram três linhas e USB4 v1.0 / v2.0 duas;
USB 1.x continua uma (a 1.1 é correção de bugs com taxa idêntica) e o modo de
20 Gbit/s do USB4 v1.0 fica em nota, por produzir os mesmos 2.424 MB/s do
USB 3.2. **A tabela passa de 27 para 30 linhas.**

O esqueleto já aplicava a regra sem declará-la — SATA 1/2/3, SAS-1/2/3,
PCIe Gen 3/4/5 e FireWire 400/800 têm uma linha por geração. USB era a única
exceção, por leitura literal de "USB (1, 2, 3 e 4)" no enunciado, que também
escreve "SATA versões 1, 2 e 3" sem que o esqueleto fosse literal ali. Linha
que agrupa gerações força toda célula quantitativa a virar intervalo, e é aí
que os erros moram.

**Exceção única, declarada (06/09): SCSI paralelo.** A família tem seis
padrões (SCSI-1 de 1986 a Ultra-320 de 2002) e a regra daria a ela mais linhas
que a PCIe — a uma tecnologia morta. Fica **uma linha**, publicando as pontas
da família com as duas nomeadas. A regra existe para impedir célula de base
misturada em comparação viva; esta linha está na tabela para contraste
histórico, e o custo de seis linhas não se paga.

**Segunda exceção, declarada (06/09): Fibre Channel e InfiniBand.** Pela
letra da regra seriam seis e sete linhas, e a tabela iria a ~43 — inviável em
retrato. Ficam **uma linha cada**, publicando faixas internamente homogêneas
(cada leitura aplica a codificação da sua geração, o que não viola a 0.13), e
**a tabela de gerações do FC é promovida a tabela própria no relatório**,
como a Tabela 1 já faz com os custos fixos de entrada. O InfiniBand segue o
mesmo tratamento.

A justificativa é diferente da do SCSI paralelo: lá o argumento era tecnologia
morta; aqui é que o detalhe por geração **é o conteúdo mais interessante do
bloco** — a codificação muda no meio da família — e merece uma tabela onde
caiba, em vez de ser espremido numa célula de uma tabela de 43 linhas.
Desmembrar daria menos espaço ao que importa, não mais.

> **Registro:** a conferência independente apontou, com razão, que a versão
> anterior aplicava o *resultado* de uma exceção (uma linha) sem escrever a
> *justificativa* que uma exceção exige. Este parágrafo fecha isso.

> **Caso que motivou (06/09).** A linha única de USB4 publicava faixa de 40 a
> 80 Gbit/s e, ao lado, distância de "até ~5 m (cabo ativo)" — que é do modo
> de 20 Gbit/s, fora da faixa de taxa da própria linha. A linha descrevia um
> dispositivo que não existe.

## 0.16 — Camada dupla não se estende a tunelamento

**Decisão: a coluna *Camada* (0.8) descreve o que a interface é, não o que
ela transporta. Encapsular ou tunelar outro protocolo não gera segundo
valor.** USB4 fica como **Barramento local**, com o tunelamento de PCIe e
DisplayPort em Observações.

O valor duplo da 0.8 existe para identidade dupla genuína: iSCSI é conjunto
de comandos SCSI **e** transporte sobre TCP/IP. Se "carrega outro protocolo"
bastasse, PCIe (carrega NVMe) e Ethernet (carrega iSCSI e FCoE) também
teriam, e a coluna borraria exatamente onde deve separar. Registrada porque a
hipótese foi levantada na coleta do bloco 2a e descartada.

## 0.17 — Taxa por pista, não por enlace

**Decisão: interfaces cujo padrão especifica taxa por pista — PCIe e
InfiniBand — publicam o valor por pista nas colunas de taxa. A configuração
usual de enlace (×4) vai para Observações.**

Largura de enlace é escolha de configuração, não propriedade do padrão: a
mesma PCIe Gen 4 aparece em ×1, ×4, ×8 e ×16. Publicar ×4 na coluna
embutiria uma configuração na especificação e quebraria a comparação com as
interfaces cuja taxa não é por pista. O ×4 fica registrado porque é o que um
SSD NVMe realmente recebe, e a Seção *Impacto no Gerente de Armazenamento*
vai precisar dele.

---

## 0.18 --- Preco/kilobyte -> preco/gigabyte, em todo o documento (09/09, pos-Etapa 6.2)

**Decisao: a razao de preco, exigida pelo enunciado em "preco/kilobyte", passa
a ser exibida em "preco/gigabyte" em todo o `main.tex` --- tabela, prosa,
notas de rodape, formula e apendice de fontes --- por decisao do Daniel.**

Motivo: a imagem da Etapa 6.2 (hierarquia de memoria) deixou a unidade
preco/KB visivelmente dificil de ler (potencias de 10^-5 a 10^-9 nao dizem
nada de cabeca). Ao revisar, percebemos que o proprio relatorio ja era
inconsistente: a Tabela~variacao (comparacao 2014x2026) ja usa preco/GB,
enquanto a tabela atual_b usava preco/KB --- a troca resolve uma mistura que
ja existia, nao introduz uma nova.

A conversao e linear e exata (1 GB = 10^6 KB, mesma base decimal da Decisao
0.3 --- que **nao muda**: continua KB=1.000 bytes, so que agora expressa via
GB=10^9 bytes). Nenhuma razao, multiplo ou conclusao do trabalho muda --- so
a grandeza em que o numero aparece. Nenhum item selecionado como "melhor da
linha" (Decisao 0.2) muda, porque a escolha do melhor valor e invariante a
unidade.

**Risco assumido conscientemente:** o enunciado (`PROPOSTA.md`, Discussao 2)
pede a razao literalmente em "kilobyte". Trocar para gigabyte diverge da
letra do enunciado --- decisao do Daniel, ciente do risco, por considerar a
leitura em gigabyte substancialmente melhor para a analise. Um adendo foi
acrescentado ao `main.tex` (Secao `sec:calculo_preco`, logo apos a formula)
explicando a troca e remetendo a esta decisao, para constar na correcao.

**Escopo:** so o `main.tex` foi alterado (18 ocorrencias de "kilobyte" e as
ocorrencias correlatas de "KB" ligadas a razao de preco --- tabela, legendas,
notas de rodape, formula, apendice de fontes; as mencoes de KB alheias a essa
razao, como tamanho de pagina/bloco na secao de Fundamentos, nao foram
tocadas). Os arquivos de rascunho anteriores a esta data
(`pesquisa/rascunhos/*.md`, prompts) **nao foram atualizados** --- ficam como
registro historico do que foi decidido e feito ate aqui; o que vale dai em
diante e esta entrada.

---

## Decisões estruturais do relatório

Fechadas em 05/09, aplicadas ao `relatorio/main.tex`.

| Decisão | Justificativa |
|---|---|
| **Ordem de execução por dependência, não pela ordem do documento.** Tabelas coletadas primeiro; Introdução e Resumo escritos por último. | Escrever a Introdução antes de ter dados faz o texto prometer uma conclusão que os números podem não sustentar. Com as tabelas prontas, os Fundamentos apontam para valores reais em vez de recitar o livro. |
| **"Impacto no Gerente de Armazenamento" promovido de subseção a seção própria**, com seis subseções ligando números das tabelas a decisões do SGBD. | O enunciado não pede um estudo de hardware, e sim sobre *parâmetros para o Gerente de Armazenamento do SBD*. Como subseção no fim de Fundamentos, o eixo do tema ficava como apêndice. |
| **`Ressalvas metodológicas` (§2.6) fundida em `Metodologia e delimitações` (§1.1).** | Duas seções guardando as mesmas convenções de moeda e unidade divergem com o tempo. As tabelas agora remetem a um lugar único. |
| **RAID mantido, porém curto e instrumental** — banda efetiva, penalidade de escrita e MTTF; sem enumerar os níveis 0 a 6. | Está nos capítulos indicados, mas a enumeração de níveis é enchimento e não fala do Gerente de Armazenamento. |

---

## Achado a registrar em "Considerações e dúvidas em aberto"

A Tabela 16.1 original traz, na linha **Tape jukebox**, o valor de
`Max Bandwidth` = **250 MB/sec – 1,2 PB/sec**.

O limite superior é implausível por várias ordens de grandeza. 1,2 PB/s são
1,2 × 10⁶ GB/s; um drive LTO da época sustentava ~250 MB/s, de modo que seriam
necessários da ordem de **milhões de drives** operando em paralelo. Nenhum
jukebox comercial se aproxima disso. Verificado diretamente no PDF do livro,
p. 545.

**A origem do erro fica declarada como indeterminada.** Uma tentativa de
explicá-lo por salto de prefixo (GB → PB), apoiada na banda agregada de uma
biblioteca LTO-10, foi **descartada**: o LTO-10 é de 2025 e a tabela descreve
2014, e em termos de 2014 o valor "1,2 GB/s" é produzido por qualquer
configuração de 4 a 5 drives — o que não é evidência de origem. Ver
`coleta/coleta-1c.md`.

Vale como observação no relatório: mostra leitura crítica da fonte primária, e
não apenas sua reprodução. **Não corrigir a reprodução da tabela original** —
ela deve permanecer fiel ao livro; a ressalva vai no texto.
