# Silberschatz §12.2 *Storage Interfaces* × Tabela 2 do relatório

> Tarefa extra da Etapa 3. A Tabela 2 foi montada a partir dos órgãos
> normalizadores, **sem consultar o livro**. Esta é a leitura do §12.2 feita
> depois, para confrontar as duas.
>
> **Nada foi corrigido.** Cada item abaixo é um achado com encaminhamento
> proposto; a decisão é do grupo. Material para a Etapa 8 e para a seção
> *Considerações e dúvidas em aberto*.

Fonte: Silberschatz, Korth & Sudarshan, *Database System Concepts*, 7ª ed.,
seção 12.2, **pp. 562–563** (PDF pp. 591–592). Lida em 07/09.

A seção inteira tem **dois parágrafos e meio**. Ela cobre: SATA, SAS, NVMe/PCIe,
SAN (com iSCSI, Fibre Channel e InfiniBand), NAS e armazenamento em nuvem.

---

## Resumo

| # | Tipo | Gravidade |
|---|---|---|
| D1 | O livro publica a taxa do SATA 3.0 em **gigabytes** onde a norma diz gigabits | **Divergência de fato** |
| D2 | O livro atribui ao Fibre Channel a faixa **1,6 – 12 GB/s**; a Tabela 2 publica 0,106 – 3,4 GB/s | **Divergência de faixa** |
| D3 | O livro publica SATA em bytes pós-codificação e SAS em bits de sinalização, na mesma frase | Corroboração da 0.13 |
| D4 | O livro chama SAS de interface "usada só em servidores"; a 0.14 classificou portabilidade **Alta** | Tensão de leitura, não de fato |
| D5 | O conjunto de interfaces do livro é muito menor que o do enunciado | Corroboração da 0.8 |
| D6 | NAS e nuvem estão no §12.2 e não estão na Tabela 2 | Lacuna de escopo |
| D7 | Grafia *Fiber Channel* no livro; *Fibre Channel* na norma | Cosmético |
| D8 | A coluna *Publicado* da Tabela 7 pode estar medindo **por sentido** o que a FCIA divulga **full-duplex** | **Legenda a corrigir** (achado novo) |

---

## Recomendações (07/09) — o que fazer com cada uma

> **APROVADAS EM BLOCO em 07/09.** O D8 foi conferido e aplicado; a nota de
> recorte do D2 também. As três que viram prosa (D1, D3, D5) e o lateral 2
> ficam neste rascunho e são transcritas junto com a Etapa 3, numa passagem só,
> pela regra 3 do ROADMAP.

Resumo executivo: **das sete divergências, três viram texto no relatório, uma
exige correção de uma legenda, duas ficam de reserva e uma não gera nada.**
Nenhuma altera célula de tabela.

| # | Recomendação | Custo | Onde entra |
|---|---|---|---|
| D1 | **Escrever.** Um parágrafo. | ~6 linhas | *Considerações e dúvidas em aberto* |
| D2 | **Declarar o recorte em nota.** Não estender a Tabela 7. | 2 linhas | Nota da Tabela `tab:fc_geracoes` |
| **D8** | **Corrigir a legenda da coluna \textit{Publicado}** da Tabela 7 — **depende de conferência** | 1 linha | Legenda da Tabela `tab:fc_geracoes` |
| D3 | **Escrever.** Uma frase, com a citação literal. | 3 linhas | *Observações sobre as tabelas* |
| D5 | **Escrever.** Uma oração acrescentada ao parágrafo que já existe. | 2 linhas | *Observações sobre as tabelas* |
| D4 | **Não escrever.** Guardar para nota de apresentador. | 0 | Etapa 7 |
| D6 | **Não escrever na Etapa 3.** A latência de nuvem serve à Etapa 4. | 0 | Etapa 4 |
| D7 | **Nada.** | 0 | — |
| Lat.\ 1 | **Feito em 07/09** — `ref.bib` trocado para a edição em inglês. | — | `relatorio/ref.bib` |
| Lat.\ 2 | **Escrever.** Duas frases, só a parte confirmada. | 3 linhas | *Considerações e dúvidas em aberto* |

**Princípio que separou as três primeiras das demais:** entra no relatório o que
**dá fonte a uma afirmação que o trabalho já faz por conta própria**. D1, D3 e
D5 fazem isso — cada uma põe um livro-texto de referência atrás de uma decisão
que hoje se sustenta só na autoridade do grupo. D4 e D6 não dão fonte a nada;
custam espaço num texto que tem teto de páginas.

**O que explicitamente NÃO recomendo:** transformar isto numa lista de erros dos
livros. O relatório já aponta dois problemas na Tabela 16.1 (o `1,2 PB/s` e a
mistura de critérios de preço). Somar o erro de unidade do Silberschatz dá três,
e três é o limite antes de o tom virar exibição. Por isso D1 entra **junto** com
os outros dois, no mesmo lugar e como um argumento só — *a leitura crítica da
fonte primária foi método, e o método pegou coisa nos dois livros* —, e não
como um terceiro item de uma lista de deslizes.

---

## D1 — SATA 3.0: "6 gigabytes per second"

**O que o livro diz** (p. 562, transcrição literal):

> *"The SATA-3 version of SATA nominally supports 6 gigabytes per second,
> allowing data transfer speeds of up to 600 megabytes per second, while SAS
> version 3 supports data transfer rates of 12 gigabits per second."*

**O que a Tabela 2 publica** (linha SATA 3.0): sinalização **750 MB/s**
(6 Gbit/s ÷ 8), pós-codificação **600 MB/s** (8b/10b), fonte SATA-IO
`sataio_rev30`.

**A divergência.** A norma da SATA-IO especifica **6 Gbit/s**, não 6 GB/s.
O livro erra por um fator de 8 — e o erro é **interno à própria frase**: se
fossem 6 gigabytes por segundo, a taxa útil não poderia ser 600 megabytes por
segundo, que é um décimo disso. A segunda metade da frase está certa; a
primeira, não.

Vale registrar o que isto significa para este trabalho. A confusão MB/s × Mb/s
é o item que o `postmortem.md` §4 lista como *"o erro mais provável da
Tabela 2"*, e é a razão declarada da decisão 0.13. **O livro-texto de
referência comete exatamente esse erro**, e o comete numa seção de duas
páginas. O outro livro da bibliografia não comete: Elmasri & Navathe escrevem
*"SATA transfer speeds underwent an evolution from 2002 to 2008, going from
1.5 Gbps (gigabits per second) to 6 Gbps"* (p. 551), com a unidade correta e
expandida entre parênteses.

**Encaminhamento proposto:** não mexer na Tabela 2 — a norma vence. Registrar o
caso em *Considerações e dúvidas em aberto*, ao lado do `1,2 PB/s` do jukebox.
São dois erros de ordem de grandeza, um em cada livro da bibliografia, os dois
achados por confronto com a fonte primária. É o argumento mais forte que o
trabalho tem a favor do próprio método.

## D2 — Fibre Channel: "1.6 to 12 gigabytes per second"

**O que o livro diz** (p. 563):

> *"Fiber Channel FC, which supports transfer rates of 1.6 to 12 gigabytes per
> second, depending on the version"*

**O que a Tabela 2 publica** (linha Fibre Channel): sinalização
**132,8 – 3.506,2 MB/s**; pós-codificação **106,2 – 3.400,0 MB/s**. A Tabela 7
abre as seis gerações, de **1GFC (1997)** a **32GFC (2016)**, com valores
publicados pela FC de **100 a 3.200 MB/s**.

**A divergência é dos dois lados da faixa.**

| | Piso | Teto |
|---|---|---|
| Livro | 1,6 GB/s | 12 GB/s |
| Tabela 2 / Tabela 7 (publicado pela FC) | 0,1 GB/s | 3,2 GB/s |

O piso do livro (1.600 MB/s) é exatamente o valor publicado do **16GFC**, e o
teto (12.000 MB/s) fica próximo dos 12.800 MB/s do **128GFC**. Ou seja: o livro
descreve a família a partir do 16GFC e vai até uma geração que a Tabela 7 não
alcança, enquanto a Tabela 7 começa no 1GFC e para no 32GFC.

**Confirmado em 07/09 contra a fonte primária.** O *FCIA Official Speedmap*
(v21, 01/12/2016) fecha a inferência:

| Nomeação | Taxa de linha | Codificação | Pistas | Throughput por sentido |
|---|---|---|---|---|
| 16GFC | 14,025 Gbaud | NRZ | 1 | 1.600 MB/s |
| 32GFC | 28,05 Gbaud | NRZ | 1 | 3.200 MB/s |
| **64GFC** | 28,9 Gbaud | **PAM-4** | 1 | **6.400 MB/s** |
| **128GFC** | **4 × 28,05 Gbaud** | NRZ | **4** | **12.800 MB/s** |
| 256GFC | 4 × 28,9 Gbaud | PAM-4 | 4 | 25.600 MB/s |

Fonte: <https://fibrechannel.org/wp-content/uploads/2015/10/FCIA_SPEEDMAP_v21.pdf>,
consultado em 07/09.

Portanto: o piso do livro (1,6 GB/s) é o **16GFC** e o teto (12 GB/s) são os
12.800 MB/s do **128GFC**, arredondados para baixo. A inferência estava certa,
e agora tem fonte.

**Mas o achado mudou de forma ao ser confirmado, e para melhor.** O 128GFC
**não é uma geração mais rápida: são quatro pistas de 32GFC em paralelo**
(4 × 28,05 Gbaud, mesma codificação NRZ). Ou seja, o teto que o livro publica
como se fosse uma velocidade de interface é uma **agregação de enlace**, e a
única geração de pista única que a Tabela 7 realmente não cobre é o **64GFC**,
que é de 2018--2019 --- posterior ao recorte de 2016 com que a família foi
montada.

Isto aproxima o caso da decisão **0.17** (taxa por pista, não por enlace) sem
ser idêntico a ele: no PCIe a largura do enlace é escolha de configuração,
enquanto no 128GFC as quatro pistas fazem parte da definição da variante. Não é
o mesmo caso e **não proponho aplicar a 0.17 aqui**; proponho apenas dizer o que
a tabela cobre.

**Recomendação: opção (b) --- declarar o recorte, não estender a tabela.**

Redação sugerida para a nota da Tabela~\ref{tab:fc_geracoes}:

> As seis gerações acima são as de **pista única com codificação NRZ**, de 1GFC
> a 32GFC. A família prossegue com o 64GFC (pista única, PAM-4, 6.400 MB/s) e
> com o 128GFC e o 256GFC, que são **agregações de quatro pistas** das duas
> gerações anteriores e portanto não acrescentam taxa por pista.

Três razões para não estender:

1. Estender obrigaria a recalcular a regularidade de $16/17$ nas gerações novas,
   e a PAM-4 do 64GFC muda a relação entre baud e bits por símbolo --- é
   exatamente onde a regra pode quebrar. Recoleta em etapa fechada, para um
   ganho de duas linhas.
2. A afirmação do relatório já é **escopada**: *"nas seis gerações"*. Ela não
   fica falsa por existirem outras; fica incompleta se ninguém disser quais são.
3. Duas linhas de nota respondem à única pergunta que a extensão responderia
   --- *"e o 64GFC?"* --- e ainda revelam que o teto do livro é enlace agregado,
   que é uma informação melhor do que a linha adicional daria.

**Opção descartada: não declarar nada.** A faixa do livro é a primeira coisa que
um arguidor com o Silberschatz na mão confronta com a nossa.

## D8 — A coluna *Publicado* da Tabela 7 pode estar medindo outra coisa

**Achado novo, aberto na conferência do D2.** O speedmap da FCIA lista, na
coluna de throughput, **200 MB/s para o 1GFC** e 3.200 MB/s para o 16GFC ---
exatamente o **dobro** dos valores que a nossa Tabela 7 publica na coluna
*Publicado* (100 e 1.600).

A explicação quase certa é que **o speedmap conta os dois sentidos** (o Fibre
Channel é full-duplex, e 200 = 2 × 100), enquanto a nossa coluna traz o valor
por sentido. Nesse caso **nenhum número nosso está errado**: a regularidade de
$16/17$ só fecha por sentido ($106{,}25 \div 100 = 1{,}0625$), e por sentido é
a leitura comparável com todas as outras linhas da Tabela 2.

**O que está impreciso é a legenda**, que hoje diz que a coluna traz *"o valor
que a própria Fibre Channel divulga"*. O que a FCIA divulga no seu documento
oficial de referência é o número dobrado.

**Recomendação: trocar a legenda, e só depois de conferir.** Redação sugerida:

> A coluna *publicado* é o \textit{throughput} **por sentido**, já descontado o
> enquadramento. O \textit{speedmap} oficial da FCIA publica o dobro desses
> valores, por somar os dois sentidos do enlace full-duplex.

### Conferido em 07/09 — e a prova não precisou da FCIA

Abri o *speedmap*. O cabeçalho da coluna é literalmente **"Throughput
(Mbytes/s)"**, e **nenhuma nota de rodapé do documento diz \textit{full
duplex}, \textit{both directions} ou \textit{per direction}**. As únicas notas
são sobre datas estimadas e sobre taxa de linha equivalente. Ou seja: a
explicação "é full-duplex" **não está escrita na fonte**, e escrevê-la como se
estivesse repetiria o erro nº 6.

**Mas a prova está na nossa própria tabela, e é aritmética, não interpretação.**
A taxa de sinalização do 1GFC é **132,8 MB/s** (1,0625 Gbaud ÷ 8) --- é a
coluna que já publicamos. Os 200 MB/s do speedmap são **maiores que a taxa de
sinalização de um sentido**, o que é impossível antes de qualquer codificação.
Logo os 200 não podem ser um sentido. O mesmo teste passa no 16GFC: sinalização
1.753,1 MB/s, speedmap 3.200. E a razão é exatamente 2 em todas as gerações.

| Geração | Sinalização, 1 sentido (nossa) | Speedmap FCIA | Razão |
|---|---|---|---|
| 1GFC | 132,8 | 200 | 2,00 × o publicado |
| 16GFC | 1.753,1 | 3.200 | 2,00 × o publicado |
| 32GFC | 3.506,2 | 6.400 | 2,00 × o publicado |

**Conclusão:** os valores da Tabela 7 estão certos; a legenda estava imprecisa.
E a demonstração de que estão certos sai da coluna de sinalização --- que existe
por causa da decisão 0.13. **A decisão de publicar duas colunas de taxa acabou
de pagar pela segunda vez**, agora contra a própria FCIA. (A primeira foi o
32GFC, erro nº 11.)

### Aplicado no `main.tex` em 07/09

1. **Legenda da Tabela~\ref{tab:fc_geracoes}** reescrita: a coluna passa a ser
   declarada como \textit{throughput} **por sentido**, com o speedmap e a prova
   dos 132,8 MB/s na própria legenda.
2. **Frase do 1GFC** no parágrafo seguinte: *"100 MB/s, que é o que a Fibre
   Channel publica"* → *"100 MB/s **por sentido**, que é o valor de referência
   da Fibre Channel"*.
3. **Parágrafo novo** *"O recorte desta tabela"* (D2), com 64GFC, 128GFC e
   256GFC e a razão de ficarem fora: nenhuma acrescenta taxa por pista.
4. **Apêndice A** ganhou a linha do speedmap, e o `ref.bib` a entrada
   `fcia_speedmap`.

**Falta compilar.** Não consigo validar aqui: o TeX da máquina não tem o babel
português. As quatro alterações são texto puro, sem comando novo, mas o
`fcia_speedmap` é citação nova e exige rodar o BibTeX.

## D3 — Duas unidades na mesma frase (corrobora a 0.13)

Na frase de D1, o livro publica o SATA em **megabytes pós-codificação**
(600 MB/s) e o SAS, três palavras adiante, em **gigabits de sinalização**
(12 Gbit/s). É o mesmo par de interfaces, o mesmo parágrafo, duas convenções.

A decisão 0.13 justifica as duas colunas de taxa dizendo que *"a SATA-IO
divulga os 600 MB/s do SATA 3.0 (…) e no USB a procedência é a inversa"*.
O §12.2 é uma segunda testemunha, e mais forte, porque a inversão acontece
**dentro de uma frase**.

**Encaminhamento:** vale uma frase em *Observações sobre as tabelas*, na
Seção de interfaces, como evidência de que a mistura de convenções não é
particularidade dos sites de fabricante.

## D4 — SAS "usada só em servidores" × portabilidade Alta

**Livro** (p. 562): *"Disks typically support either the Serial ATA (SATA)
interface, or the Serial Attached SCSI (SAS) interface; the SAS interface is
typically used only in servers."*

**Tabela 2:** SAS-1/2/3 com hot-plug **sim**, conector externo **sim**,
portabilidade **Alta**.

Não é divergência de fato: o livro fala de **onde o SAS é implantado**, e a
coluna mede **o que a norma prevê**. Mas o registro da decisão 0.14 diz que o
SAS estava classificado como Média *"por intuição de implantação (SAS é coisa
de dentro do servidor)"*. O livro escreve essa intuição em letra de fôrma.

**Encaminhamento:** meia frase na nota da coluna de portabilidade, se couber:
que o rótulo é derivado da norma e pode contrariar a implantação típica, e que
o SAS é o caso. Fortalece a 0.14 em vez de enfraquecê-la — mostra que o
critério foi aplicado contra a intuição de fonte reconhecida, não só contra a
nossa.

## D5 — O livro reconhece bem menos "interfaces" que o enunciado

Interfaces que o §12.2 nomeia: **SATA, SAS, NVMe, PCIe, iSCSI, Fibre Channel,
InfiniBand** — sete. Os *Review Terms* do capítulo (p. 581) listam sob
*Storage interfaces* apenas **SATA, SAS, NVMe, SAN e NAS** — cinco, das quais
duas são arquiteturas de rede, não interfaces.

Não aparecem no §12.2: **USB, FireWire, eSATA, SATA Express, M.2, U.2, HBA,
SCSI paralelo, FCIP, FCoE** — dez dos itens que o enunciado manda comparar.
(USB aparece no §12.1, mas como formato de pen drive, não como interface de
armazenamento de SBD.)

**Encaminhamento:** é munição direta para a coluna *camada* (decisão 0.8) e
para o parágrafo *"Sete das 31 linhas não são interfaces"*. O argumento ganha
uma fonte: não é só o grupo que acha que a lista do enunciado mistura coisas —
o livro-texto de referência trata como interface de armazenamento um conjunto
bem menor e mais homogêneo.

## D6 — NAS e nuvem estão no §12.2 e não estão na Tabela 2

O §12.2 dedica seu último parágrafo a **NAS** (interface de sistema de
arquivos, com NFS e CIFS) e a **armazenamento em nuvem**, ao qual atribui
*"latency of tens to hundreds of milliseconds"* e sobre o qual conclui que
**não é adequado como armazenamento subjacente de banco de dados**. Elmasri
cobre o mesmo terreno no §16.11.

A Tabela 2 não tem linha para nenhum dos dois. Isso é **coerente com o
enunciado**, que não os lista, e coerente com a coluna *camada*: NAS opera em
arquivo, não em bloco, e a nuvem é serviço, não interface.

**Não é erro — é escopo.** Registro aqui porque é a pergunta óbvia de quem
conferir a Tabela 2 contra o §12.2 lado a lado, e porque a latência da nuvem
(dezenas a centenas de ms) é o **único número de latência publicado por
qualquer das duas fontes fora da InfiniBand** — a Tabela 2 declara "não
publicada" em 30 das 31 linhas. Cabe uma frase.

**Encaminhamento:** decidir se entra uma nota de escopo na Seção de interfaces
dizendo por que NAS e nuvem ficam de fora. Custo: duas linhas. Benefício:
fecha uma pergunta de debate.

## D7 — *Fiber* × *Fibre*

O livro grafa **"Fiber Channel"** (p. 563, duas ocorrências); Elmasri também
(§16.11.1). O nome do padrão, pelo T11 e pela FCIA, é **"Fibre Channel"** — a
grafia britânica foi escolhida deliberadamente para desassociar o padrão da
fibra óptica, já que o FC também roda em cobre. A Tabela 2 usa a grafia
correta.

**Encaminhamento:** nenhum. Registrado só para que ninguém "corrija" a nossa
grafia para a do livro.

---

## O que NÃO divergiu

Confirmações do §12.2 que batem com a Tabela 2, e que vale ter à mão num
debate:

- **SAS-3 = 12 Gbit/s** — bate com a sinalização de 1.500 MB/s da Tabela 2.
- **NVMe é interface lógica, tipicamente sobre PCIe** — bate com a camada
  *Protocolo / conjunto de comandos* e com a célula "herda do PCIe".
- **iSCSI leva comandos SCSI sobre rede IP** — bate com a camada dupla
  *Protocolo + transporte em rede* (decisão 0.8) e com "sem limite — roteável
  em IP".
- **InfiniBand descrita por latência** (*"very low latency"*), não por taxa —
  bate com o achado de que a InfiniBand é a única das 31 linhas que publica
  latência como especificação.
- **SATA 3.0 = 600 MB/s úteis** — bate com a coluna de pós-codificação.

---

## Achado lateral, fora do §12.2

Duas coisas apareceram na leitura e não são desta seção. Registro para não se
perderem:

1. **`ref.bib` descreve a edição errada de Elmasri.** A entrada `elmasri2016`
   diz *"Sistemas de Banco de Dados", Pearson, São Paulo* — a **tradução
   brasileira**. Mas todas as páginas citadas no relatório (p. 545 da
   Tabela 16.1, p. 551, p. 555) são do **PDF em inglês**,
   *Fundamentals of Database Systems*, 7ª ed. A paginação das duas edições não
   é a mesma.

   **RESOLVIDO em 07/09, por decisão do grupo:** a entrada passou a ser
   *Fundamentals of Database Systems*, 7ª ed., Pearson, Hoboken NJ, 2016 --- a
   edição efetivamente lida. Um comentário no `ref.bib` registra por que, para
   que ninguém a troque de volta.

2. **A linha *Tape jukebox* da Tabela 16.1 é o Sun/StorageTek SL8500.** O §16.2.4
   de Elmasri, na mesma dezena de páginas da tabela, descreve o SL8500 com
   *"100,000 slots (…) 2.1 exabytes"* — que é exatamente o teto de capacidade
   `2.100.000 TB` da linha. Isso **identifica o produto por trás da linha**, o
   que nenhuma nota do livro faz.

   **Não explica o `1,2 PB/s`.** O mesmo parágrafo declara *"up to 640 drives"*
   (10 bibliotecas × 64 unidades) e a unidade mais rápida que o capítulo cita é
   a T10000D, a 252 MB/s: 640 × 252 MB/s = 161,3 GB/s, ou **1/7.440 do valor
   publicado**. A decisão de declarar a origem do erro como **indeterminada**
   fica de pé; não a reabro.

   Fecha, porém, a outra metade da linha: a **capacidade** tem origem
   identificada, e é de **sistema**, não de mídia — o que reforça a decisão 0.11.
   *Ressalva:* os 2,1 EB do próprio livro não fecham com os números que ele
   mesmo dá (100.000 compartimentos × 2,5 TB do LTO-6 = 250 PB; × 8,5 TB da
   T10000D = 850 PB). A coincidência com a Tabela 16.1 é exata; a aritmética do
   livro, não. Registro sem investigar — é assunto da Etapa 8, não da 3.
