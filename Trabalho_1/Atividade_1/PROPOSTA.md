# Proposta do Trabalho 1 — Construção de Bancos de Dados

> Transcrição do enunciado.
> Serve como fonte de verdade sobre **o que precisa ser produzido**.
> Regras de execução e ordem de trabalho: ver `ROADMAP.md`.

## Objeto do estudo

Realizar um estudo sobre **dispositivos de armazenamento físico para SBD, suas
interfaces e parâmetros para o "Gerente de Armazenamento do SBD"**.

O uso de assistentes de IA generativa é permitido e encorajado.

### Bibliografia indicada

| Fonte | Recorte |
|---|---|
| Silberschatz, Korth & Sudarshan | Capítulo 12 |
| Elmasri & Navathe, 7ª ed. | Capítulo 16 |
| Garcia-Molina, Ullman & Widom — *Database Systems: The Complete Book*, 2ª ed. | Capítulo 13 |
| Pesquisa na web e uso crítico de assistentes de IA | — |

---

## As três discussões obrigatórias

### Discussão 1 — Fundamentos dos Sistemas de Armazenamento Físico para SBD

### Discussão 2 — Atualização da Tabela 16.1

Atualizar a Tabela 16.1 (final da seção 16.1.1, Elmasri & Navathe, 7ª ed.),
com as seguintes modificações:

- **Trocar cada tipo de storage** por um exemplo **comercialmente disponível
  hoje**. Escolher dispositivos para os quais existam as informações das quatro
  colunas originais da tabela.
- **Atualizar `Capacity` e `Commodity Prices`** com as faixas atuais.
- **Dividir `Max Bandwidth` em duas colunas** — taxa de leitura e taxa de
  escrita — quando a informação estiver segregada.
- **Acrescentar uma coluna** com a razão **preço/kilobyte**.
- **`Access time`:** se não for encontrado, manter o valor da Tabela 16.1
  original.

### Discussão 3 — Tabela comparativa de interfaces de conexão

Elaborar uma tabela comparativa entre as **interfaces de conexão** que ligam os
dispositivos físicos de armazenamento ao sistema computacional.

Características a comparar — no mínimo:

- serial ou paralela
- latência
- taxa máxima de transferência
- portabilidade
- distância máxima (ou recomendada) entre o dispositivo e o sistema
- outros atributos que o grupo achar apropriado

Lista sugerida como base de estudo:

1. **USB** (1, 2, 3 e 4)
2. **SCSI** — Small Computer System Interface
3. **SATA** — Serial ATA (PC/AT Attachment), versões 1, 2 e 3. Também conhecida
   como NL-SAS
4. **NVMe e PCIe** para SSD, M.2 e U.2
5. **eSATA** — External SATA
6. **SATA Express**
7. **SAS** — Serial Attached SCSI, versões 1, 2 e 3
8. **iSCSI** — Internet SCSI
9. **FireWire**
10. **HBA** — Host Bus Adapter
11. **FC** — Fibre Channel e variantes: **FCIP** (FC over IP) e **FCoE**
    (FC over Ethernet)
12. **InfiniBand (IB)** — para HPC e processamento de IA/ML/DL/LLM

---

## Produtos a entregar

### 1. PDF do relatório — obrigatório

Contém o resultado do estudo. Pode conter resumo, introdução, desenvolvimento,
conclusão, observações, dúvidas, considerações e qualquer texto que o grupo
julgue conveniente para avaliação.

**Seção Post-Mortem — obrigatória.** Como se supõe o uso de assistentes de IA,
o documento deve conter, no mínimo:

| # | Exigência |
|---|---|
| i | **Log dos prompts-chave** utilizados |
| ii | **Demonstração da autoria dos participantes** — quem fez o quê, quem decidiu o quê e **por quê** |
| iii | **Quem corrigiu e otimizou o que a IA fez de errado** — listando quais foram os erros gerados e qual o acerto feito |

Todas as partes relacionadas ao uso da IA devem estar numa seção intitulada
**Post-Mortem**.

### 2. Slides da apresentação — obrigatório

### 3. Folha de rosto

Tanto o **PDF** quanto os **SLIDES** devem conter uma **folha de rosto** com a
lista de **nomes completos e DRE** de todos os integrantes do grupo.
