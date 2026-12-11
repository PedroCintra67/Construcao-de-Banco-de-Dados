# Coleta — bloco 2e (FireWire, iSCSI, FC, FCIP, FCoE, InfiniBand)

Coleta em 06/09/2026. Órgãos: **T11** (FC, FCoE), **IETF** (iSCSI, FCIP),
**IBTA** (InfiniBand), **IEEE 1394** (FireWire).
Convenções: 0.13, 0.14, 0.15, 0.17, 0.8/0.16.

**É o bloco da armadilha anunciada no prompt de abertura.** Ela não fica numa
conversão só: aparece de quatro formas diferentes, e as quatro estão abaixo.

---

## O achado do bloco: não existe uma convenção única para "a taxa de uma interface"

Quatro famílias, quatro convenções — todas de órgãos normalizadores sérios.

### 1. Fibre Channel — o nome não é a taxa, e há **quatro** números por linha

| Leitura | 1GFC | 32GFC |
|---|---|---|
| Nome ÷ 8 (ingênuo) | **125,0** | — |
| Baud ÷ 8 (sinalização) | **132,8** | 3.506,2 |
| × codificação (pós-cod.) | **106,2** | 3.400,0 |
| **Publicado pela FC** | **100** | 3.200 |

O número que a indústria publica é **pós-enquadramento** — depois de SOF/EOF,
cabeçalho, CRC e intervalo entre quadros. E o cálculo ingênuo (dividir o nome
por 8) **não dá nenhum dos três**. Quem lê "1GFC" e escreve 125 MB/s erra por
25% contra o valor publicado.

| Geração | Baud | Codificação | Sinalização | Pós-cod. | Publicado |
|---|---|---|---|---|---|
| 1GFC (1997) | 1,0625 Gbd | 8b/10b | 132,8 | 106,2 | **100** |
| 2GFC (2001) | 2,125 Gbd | 8b/10b | 265,6 | 212,5 | **200** |
| 4GFC (2005) | 4,25 Gbd | 8b/10b | 531,2 | 425,0 | **400** |
| 8GFC (2008) | 8,5 Gbd | 8b/10b | 1.062,5 | 850,0 | **800** |
| 16GFC (2011) | 14,025 Gbd | **64b/66b** | 1.753,1 | 1.700,0 | **1.600** |
| 32GFC (2016) | 28,05 Gbd | **64b/66b** ⊗ | 3.506,2 | **3.400,0** | **3.200** |

Note a mudança de codificação no meio da família: 8b/10b até o 8GFC,
64b/66b do 16GFC em diante. **A razão entre os nomes não é a razão entre as
taxas.**

⊗ **Corrigido em 06/09 pela conferência independente.** Esta tabela publicava
256b/257b como codificação do 32GFC, transcrito fielmente da Wikipedia (fonte
69) — mas a FCIA, na sua FAQ do 64GFC, é precisa: *"In 32GFC a RS(528,514)
was used and the extra parity bits needed came from transcoding the 64/66
data using a 256/257 transcoder."* O código de **linha** é 64b/66b; o 256/257
é um transcodificador que alimenta a FEC, não o análogo do 8b/10b. Pós-
codificação corrigida de 3.492,6 para **3.400,0 MB/s**.

### A regra de projeto que a correção revelou

Com o 32GFC corrigido, a razão `publicado ÷ pós-codificação` é **16/17 nas
seis gerações, sem exceção**:

| | 1GFC | 2GFC | 4GFC | 8GFC | 16GFC | 32GFC |
|---|---|---|---|---|---|---|
| Pós-cod. | 106,25 | 212,5 | 425 | 850 | 1.700 | 3.400 |
| Publicado | 100 | 200 | 400 | 800 | 1.600 | 3.200 |
| Razão | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 | 16/17 |

E 16/17 é o **inverso exato** do fator 17/16 que a FC usa no baud de toda a
família — 1,0625 = 17/16. Não é arredondamento nem coincidência: a FC escolhe
a taxa de baud justamente para que, depois da codificação **e** do
enquadramento, sobre um número redondo em MB/s.

Foi essa regularidade que denunciou o erro: com 256b/257b o 32GFC dava
3.492,6 × 16/17 = 3.286,7, que não bate com os 3.200 publicados; com 64b/66b
dá 3.400,0 × 16/17 = 3.200,0 exatos. **A família acusou sozinha a linha que
destoava.**

### 2. FireWire — publica o *payload*, não a linha. O inverso do USB

| | Sinalização (linha) | Pós-codificação (payload) |
|---|---|---|
| FireWire 400 | 400 Mbit/s nominal (393,216 real) | **49,152 MB/s** |
| FireWire 800 | ~983,04 Mbaud → 122,88 MB/s | **98,304 MB/s** |

O "800" do FireWire 800 são **786,432 Mbit/s de payload**, já descontado o
8b/10b; a linha corre a ~983 Mbaud. É exatamente o contrário do USB, cujo
"480 Mbit/s" é a linha. **Duas normas, duas convenções, o mesmo formato de
nome.**

O FireWire 400 usa codificação *data-strobe*, que não é de bloco: não há
imposto de codificação, e as duas colunas coincidem.

### 3. InfiniBand — publica as duas, e troca de codificação entre gerações

| Geração | Ano | Sinalização/pista | Codificação | Pós-cod./pista | ×4 |
|---|---|---|---|---|---|
| SDR | 2001 | 312,5 | 8b/10b | **250** | 1.000 |
| DDR ⊗ | 2005 | 625 | 8b/10b | **500** | 2.000 |
| QDR | 2007 | 1.250 | 8b/10b | **1.000** | 4.000 |
| FDR10 ⊗ | 2011 | 1.289,1 | 64b/66b | **1.250** | 5.000 |
| FDR | 2011 | 1.757,8 | 64b/66b | **1.705** | 6.820 |
| EDR | 2014 | 3.222,7 | 64b/66b | **3.125** | 12.500 |
| HDR | 2018 | 6.640,6 | PAM4 | **6.250** | 25.000 |
| NDR | 2022 | 13.281,2 | — | **12.500** | 50.000 |

⊗ **DDR e FDR10 acrescentadas em 06/09 pela conferência independente.** A
primeira versão desta tabela pulava de SDR para QDR e omitia FDR10, sem
declarar a omissão — e o relato do mesmo bloco dizia que a família "seria sete
linhas", número que só fecha contando-as. Não muda a faixa publicada (SDR é o
piso, NDR é o teto), mas era omissão silenciosa, que é o que o `GUIA.md`
manda evitar.

### 4. iSCSI, FCIP e FCoE — não têm taxa própria

Os três encapsulam armazenamento sobre rede: a taxa é a do Ethernet
subjacente. É a mesma situação do NVMe e do HBA no bloco 2d — **sete das 31
linhas da tabela não têm taxa própria**.

---

## InfiniBand resolve a coluna de latência — e transforma 30 vazios em achado

**É a única linha das 31 que publica latência como especificação:** latência
de adaptador de **5 µs no SDR caindo para menos de 0,6 µs no HDR**.

Isso converte a coluna vazia em resultado: **de 31 interfaces, exatamente uma
publica latência**, e é a única projetada para HPC, onde a latência *é* o
produto. Nas outras trinta, latência é tratada como consequência da
implementação, não como propriedade do padrão. É o mesmo padrão da coluna
*Access time* da Tabela 1, que ficou 100% herdada porque nenhum fabricante
publica mais aquela grandeza — e as duas observações se sustentam
mutuamente no relatório.

## Distância: como se escapa da maldição do cobre

O bloco 2c mostrou o alcance encolhendo conforme a taxa cresce, e o 2d
terminou a curva no PCIe, que não tem cabo. Este bloco mostra as **duas
saídas**:

| Saída | Como | Alcance |
|---|---|---|
| **Trocar de meio** | InfiniBand em fibra | **10 km** (contra 10 m em cobre) |
| **Trocar de camada** | iSCSI e FCIP são roteáveis em IP | **sem limite** — atravessam a Internet |
| *(sem saída)* | FCoE fica na camada 2 | domínio Ethernet sem perdas — datacenter |

**FCoE é o contra-exemplo que fecha o argumento.** Encapsula FC em Ethernet,
mas **não é roteável em IP** e *"não funciona através de redes IP roteadas
como a Internet"* — precisa de Ethernet sem perdas (DCB/PFC). Ficou na camada
2, então ficou no datacenter. Os três protocolos de rede da tabela mostram que
alcance se compra **trocando de camada**, não de velocidade.

## Portabilidade (0.14)

| Linha | Hot-plug | Conector externo | Rótulo |
|---|---|---|---|
| FireWire 400 / 800 | sim | sim | **Alta** |
| Fibre Channel | sim | sim | **Alta** |
| InfiniBand | sim | sim (QSFP) | **Alta** |
| iSCSI / FCIP / FCoE | herdam da rede | herdam | herdam |

## Camada (0.8) — o exemplo que a própria decisão citava

A 0.8 usou o iSCSI como caso de valor duplo: é **protocolo** (conjunto de
comandos SCSI) **e transporte sobre rede** (sobre TCP/IP). Confirmado na
coleta, e vale igual para FCIP e FCoE, que encapsulam FC sobre IP e sobre
Ethernet respectivamente. É o contraste com a 0.16: aqui o valor duplo é
identidade real, não tunelamento.

## Dados por linha

| Linha | Norma | Ano | Distância | Observação |
|---|---|---|---|---|
| FireWire 400 | IEEE 1394-1995 | 1995 | 4,5 m por salto; **72 m** encadeado; 63 dispositivos | data-strobe |
| FireWire 800 | IEEE 1394b-2002 | 2002 | 4,5 m cobre; **100 m** em óptica | 8b/10b |
| iSCSI | IETF RFC 7143 (e RFC 3720) | 2004 ▲ | roteável — sem limite | taxa do Ethernet |
| Fibre Channel | T11 | 1997–2016 | óptica; tabela por velocidade ▲ | ver as quatro leituras |
| FCIP | IETF RFC 3821 | 2004 ▲ | roteável — sem limite | túnel FC sobre IP |
| FCoE | T11 **FC-BB-5**, ANSI/INCITS 462-2010 | 2009 | camada 2 — datacenter | exige DCB/PFC |
| InfiniBand | IBTA | 2001–2022 | 10 m cobre; **10 km** óptica | publica latência |

## Pendências deste bloco

1. **Distância máxima do FC:** a fonte traz tabelas de alcance óptico por
   velocidade, não um valor único. Não publiquei número.
2. **Anos de iSCSI (RFC 3720, 2004) e FCIP (RFC 3821, 2004)** não conferidos
   contra os RFCs; vêm de conhecimento de referência, não de fonte aberta
   nesta coleta.
3. ~~**Fibre Channel e InfiniBand em uma linha cada.**~~ **Resolvido em
   06/09:** ficam em uma linha cada, e a tabela de gerações do FC acima é
   **promovida a tabela própria no relatório** (bloco 2f), como a Tabela 1 já
   faz com os custos fixos de entrada. Justificativa escrita na 0.15. O
   InfiniBand segue o mesmo tratamento.

