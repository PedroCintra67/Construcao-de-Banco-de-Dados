# Coleta — bloco 2d (PCIe Gen 3/4/5, NVMe, M.2, U.2, HBA)

Coleta em 06/09/2026. Órgãos: **PCI-SIG** (PCIe) e **NVM Express, Inc.** (NVMe).
Convenções: 0.13, 0.14, 0.15, 0.17 (taxa por pista), 0.8/0.16.

**Sete linhas, não seis** — ver a nota sobre desmembrar M.2 e U.2.

---

## PCIe — as três gerações (taxa por pista, decisão 0.17)

| Geração | Ano | Por pista | ÷8 → sinalização | Codificação | Pós-cod. | ×4 (Obs.) |
|---|---|---|---|---|---|---|
| PCIe Gen 3 | 2010 | 8 GT/s | 1.000 MB/s | 128b/130b | **984,6** | 3.938,5 |
| PCIe Gen 4 | 2017 | 16 GT/s | 2.000 MB/s | 128b/130b | **1.969,2** | 7.876,9 |
| PCIe Gen 5 | 2019 | 32 GT/s | 4.000 MB/s | 128b/130b | **3.938,5** | 15.753,8 |

**Segunda validação independente da 0.13.** A fonte publica 985, 1.969 e
3.938 MB/s por pista e 3,938 / 7,877 / 15,754 GB/s em ×4. Nossa fórmula
reproduz os seis valores. Somada à do SAS-4 no bloco 2c, são sete valores
publicados que a mecânica das duas colunas devolve sem ter sido calibrada
por eles.

### O imposto de codificação ao longo da tabela

| Codificação | Onde | Imposto |
|---|---|---|
| 8b/10b | SATA 1/2/3, SAS-1/2/3, USB 3.0 | **20,00%** |
| 128b/132b | USB 3.1, 3.2, USB4 Gen 2/3 | **3,03%** |
| **128b/130b** | **PCIe Gen 3+** | **1,54%** |

Treze vezes menos imposto do PCIe para o SATA. A coluna pós-codificação da
0.13 é o que torna isso legível — com uma coluna só, essa progressão não
apareceria em lugar nenhum da tabela.

### Distância — o PCIe é o fim da linha do achado do bloco 2c

O 2c mostrou o alcance encolhendo conforme a taxa cresce: 25 m no SCSI
paralelo, 0,8 m no USB4. **O PCIe é o ponto final dessa curva: a norma não
define distância de cabo porque PCIe é interconexão de placa** — trilha de
PCB e conector, não cabeamento. A interface mais rápida da tabela é a única
que não sai da placa-mãe.

Variantes cabeadas existem (OCuLink, PCIe externo), mas são especificações à
parte. Não publico número de trilha: os valores que circulam vêm de guias de
layout de fabricante, e não abri nenhum.

### Hot-plug no PCIe é **opcional**

A fonte diz: hot-plug é *"Optional (supported with ExpressCard, OCuLink,
CFexpress or U.2)"* — a norma base não obriga, e quem entrega a capacidade é
o fator de forma. Registro "opcional" na célula, e o rótulo de portabilidade
segue a leitura do slot puro: **Baixa**.

Isso prepara o achado do bloco, abaixo.

---

## NVMe — protocolo, não barramento

- **Ano:** revisão 1.0 ratificada em **1º de março de 2011**.
- **Camada:** protocolo / conjunto de comandos. **Sem taxa própria** — corre
  sobre PCIe, e a taxa é a das linhas de PCIe.
- **O número que interessa ao Gerente de Armazenamento:** a especificação
  suporta **até 64K filas de E/S, cada uma com até 64K comandos**
  (identificadores de 1 a 65535). O próprio texto se posiciona como *"um
  caminho otimizado de emissão e conclusão de comandos além dos mecanismos
  providos pelo AHCI"*.

Isso é matéria-prima direta da Etapa 4: o modelo clássico de otimizador de
consultas assume um dispositivo que serve uma requisição por vez. Com 65.535
filas, o paralelismo de E/S deixa de ser um recurso escasso, e as heurísticas
de custo que penalizam acesso aleatório perdem parte da razão de ser.

> **Pendência:** a profundidade de fila do AHCI (uma fila, 32 comandos), que é
> o contraste óbvio, **não foi confirmada em fonte primária** aqui — a
> especificação do NVMe cita o AHCI mas não publica os números dele. Buscar no
> lado SATA/AHCI antes de usar a comparação no relatório.

---

## M.2 e U.2 — desmembrados em duas linhas

O esqueleto trazia "M.2 / U.2" numa linha só. **Desmembrei**, e a razão é a
mesma da 0.15: são coisas diferentes, e a linha única carregaria **dois
rótulos de portabilidade distintos** — o defeito exato que a 0.15 foi escrita
para impedir. Não é revisão de especificação (a letra da 0.15), mas é o
motivo dela. **A tabela passa de 30 para 31 linhas.** Reverto se preferir.

| | M.2 | U.2 |
|---|---|---|
| Ano | 01/11/2013 (antes NGFF) | junho de 2015 (renomeação do SFF-8639) |
| Camada | Fator de forma | Fator de forma / conector |
| Montagem | **um parafuso** na placa hospedeira | baia de disco |
| Carrega | SATA 3.0, PCIe-AHCI, PCIe-NVMe | NVMe sobre PCIe, **e também SAS e SATA** |
| Pistas PCIe | até 4 | até 4 |
| Hot-plug | **não** (derivado — ver abaixo) | **sim** |
| Conector externo | não | não |
| **Portabilidade** | **Baixa** | **Média** |

**Hot-plug do M.2 é derivação, não valor lido.** A fonte não trata do assunto;
o que ela publica é que o módulo é preso por **um parafuso** à placa. Um
cartão parafusado não é trocável a quente, e a norma não prevê o contrário.
Registro "não" com o raciocínio à vista, em vez de deixar a célula vazia —
mas é derivado, e está marcado como tal.

## O achado do bloco: portabilidade é propriedade do fator de forma, não do barramento

Três linhas com **o mesmo barramento por baixo** (PCIe), a mesma quantidade de
pistas (4) e o mesmo protocolo (NVMe), e três rótulos diferentes:

| Linha | Hot-plug | Conector externo | Rótulo |
|---|---|---|---|
| PCIe em slot | opcional | não | **Baixa** |
| M.2 | não | não | **Baixa** |
| U.2 | **sim** | não | **Média** |

O que decide não é a velocidade, nem o protocolo, nem o barramento — é o
**conector**. Isso fecha o argumento que começou no bloco 2b, quando SATA
interno e eSATA se separaram pela mesma razão: mesma eletrônica, conector
diferente, rótulo diferente. **A coluna de portabilidade está medindo o
conector, e o conector é onde essa propriedade mora.**

---

## HBA — adaptador, não interface

Não tem ano de norma, não tem taxa própria, não tem distância própria. Um HBA
é a placa que adapta o barramento do hospedeiro a um transporte de
armazenamento — a taxa é a do transporte que ele adapta (SAS, FC, iSCSI). A
coluna *Camada* registra "Adaptador" e as demais ficam por herança.

## Quatro das sete linhas não são interfaces

NVMe (protocolo), M.2 (fator de forma), U.2 (fator de forma) e HBA
(adaptador). O enunciado lista os quatro lado a lado com PCIe, que é
barramento. **É a maior concentração de erro de categoria do enunciado**, e a
coluna *Camada* da 0.8 existe exatamente para isso — aqui ela paga o
investimento de uma vez só.

## Latência

**Não encontrada nas sete linhas.** Nem PCI-SIG nem NVM Express publicam
latência de link. São **24 das 31 linhas**. O bloco 2e decide se isso vira
achado ou lacuna: InfiniBand é a única interface da tabela que publica
latência como especificação.

## Pendências deste bloco

1. **Profundidade de fila do AHCI** (1 × 32) para o contraste com NVMe — não
   confirmada em fonte primária.
2. **Distância de trilha do PCIe** — só existe em guia de layout de
   fabricante; nenhum aberto, nenhum número publicado.
3. **Anos de PCIe Gen 3/4/5** (2010, 2017, 2019) vêm de fonte secundária;
   não conferidos contra o anúncio da PCI-SIG.

