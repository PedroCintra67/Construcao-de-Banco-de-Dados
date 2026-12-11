# Etapa 5 — Análises das tabelas

> Rascunho. **Nada entra no `relatorio/main.tex` antes do aceite do Daniel.**
>
> Garcia-Molina não está no repositório e não é citado em lugar nenhum deste
> arquivo — nem capítulo, nem página, nem paráfrase.

**Bibliografia relida para esta etapa** — ambos os PDFs extraídos com
`pdftotext -layout` e conferidos linha a linha contra os marcadores de página
do próprio arquivo (cabeçalho `NNN Chapter ...` / `NN.N Título NNN`), o mesmo
método já usado nas etapas anteriores para confirmar número de página antes
de citar.

| Fonte | Recorte relido | Por quê |
|---|---|---|
| Silberschatz, 7ª ed. | §12.2 *Storage Interfaces*, p. 562 — já citada na Etapa 4, reaberta para o trecho sobre SAS ser "typically used only in servers" | Fundamenta o argumento sobre portabilidade do item 2 |
| Silberschatz, 7ª ed. | §12.5.4 *Hardware Issues*, p. 575 — trecho sobre *hot swapping* e MTTR, não citado em nenhuma etapa anterior | Idem — liga hot-swap a um motivo operacional, não só a uma característica de conector |
| Elmasri & Navathe, 7ª ed. | p. 551, mesmo parágrafo já citado na Etapa 3 (evolução do SATA, 1,5 a 6 Gbit/s) — relido em busca de contexto sobre SAS/NL-SAS | Achado novo: a frase seguinte do livro é a origem provável de uma imprecisão do próprio enunciado (ver item 2, achado a decidir) |

---

## Item 1 — Análise da Tabela 16.1 atualizada

**Conferido antes de escrever qualquer coisa nova, como o prompt de abertura pediu.**

O `\subsection{Análise das tabelas}` (`sec:analise_tabelas`, `main.tex`,
linhas ~1223–1369) já responde às duas perguntas que o `ROADMAP.md` coloca
para este item:

- **"O que mudou desde 2014"** — o parágrafo do choque de oferta, a
  Tabela `tab:variacao` (preço por GB nominal × corrigido pelo CPI-U, 2014
  contra 2026), o disco caindo pouco (5,1% nominal, 32,7% real), o *access
  time* integralmente herdado, a latência do disco parada em 4,16 ms
  enquanto o tempo de varredura triplicou, e as duas categorias em retirada
  (óptico profissional e *pen drive* de alto desempenho).
- **"O que a razão preço/KB revela que a tabela original não mostrava"** —
  exatamente o achado da RAM: em valores nominais o preço por GB subiu
  47,8%, o que já seria notável; é a correção pelo CPI-U aplicada sobre essa
  mesma razão que revela que, mesmo depois de descontada a inflação, o
  preço subiu 4,8% (classe servidor) ou 25,4% (classe consumo) — o oposto do
  que a fonte que este trabalho atualiza afirma na mesma página da tabela
  (*"cost of storage is generally going down at all levels of this
  hierarchy"*). A seção já registra isso, com as duas leituras (servidor e
  consumo) e a ressalva de que a própria regra do melhor caso (decisão 0.2)
  joga contra essa conclusão — o que a torna mais forte, não mais fraca.

Não encontrei nenhuma lacuna pontual: as duas perguntas do `ROADMAP.md` têm
parágrafo próprio, com número, tabela e fonte. **Não escrevi nada novo para
este item** — só marquei o checkbox e anotei a referência no `ROADMAP.md`.

---

## Item 2 — Análise da tabela de interfaces

### O que já está publicado em "Observações sobre as tabelas", e que não repito aqui

| Observação já publicada | Onde |
|---|---|
| Duas colunas de taxa (sinalização × pós-codificação); overhead de 20% (8b/10b) a 1,5% (128b/130b) | `Observações sobre as tabelas`, § *Por que duas colunas de taxa* |
| 7 das 31 linhas não são interfaces; coluna *camada* separa barramento, protocolo, fator de forma, adaptador e transporte de rede; NL-SAS não é sinônimo de SATA | idem, § *Sete das 31 linhas não são interfaces* |
| Só a InfiniBand publica latência como especificação normativa | idem, § *A latência é um resultado, não uma lacuna* |
| Portabilidade é propriedade do conector (SATA × eSATA; M.2 × U.2) | idem, § *Portabilidade é propriedade do conector* |
| Alcance encolhe com a taxa em cobre; InfiniBand vai à fibra; iSCSI/FCIP são roteáveis em IP; FCoE fica na camada 2 | idem, § *Alcance se compra trocando de camada* |
| Três ressalvas de fonte (USB4 v2.0, SATA Express, M.2) | idem, § *Três ressalvas de fonte* |
| Latência da interface × latência da mídia, para os dois dispositivos deste trabalho; utilização do SATA/PCIe pelo disco/SSD adotados; SAN/NAS/iSCSI/nuvem | `main.tex`, `\subsection{Latência da interface e latência da mídia}` (§4.5) — **não repito nenhum número desta subseção** |

O teste que apliquei em cada frase do rascunho abaixo foi o do prompt: *isso
já está numa dessas duas listas?* Se estivesse, saiu.

### O argumento

A ideia central: as observações acima, lidas separadamente, são fatos sobre
colunas. Lidas em conjunto, elas mostram que a tabela não descreve uma escala
única de "melhor para pior" — descreve três decisões que um comitê de
normalização toma ao definir uma interface (em que camada ela vive, quanto
entrega por fio, o que ela sacrifica em troca), e a comparação só faz
sentido dentro da mesma camada e para o mesmo objetivo de projeto.

Dois achados novos sustentam essa leitura, e os dois vieram de reabrir o
Silberschatz e o Elmasri, não de reler as próprias tabelas:

1. **Silberschatz, p. 562**, sobre por que o SAS existe: *"Disks typically
   support either the Serial ATA (SATA) interface, or the Serial Attached
   SCSI (SAS) interface; the SAS interface is typically used only in
   servers."* E **p. 575**, sobre por que hot-swap importa nesse mercado:
   *"Server hardware is often designed to permit hot swapping... Hot
   swapping reduces the mean time to repair, since replacement of a disk
   does not have to wait until a time when the system can be shut down. In
   fact, many critical systems today run on a 24 × 7 schedule."* Nenhuma das
   duas passagens tinha sido citada antes deste trabalho.
2. **Elmasri, p. 551** — o mesmo parágrafo já citado na Etapa 3 para a
   evolução de taxa do SATA continua: *"SATA is now called NL-SAS for
   nearline SAS."* Isto é uma imprecisão (NL-SAS é disco de mídia SATA com
   eletrônica e conjunto de comandos SAS — a decisão 0.8 já havia chegado a
   essa conclusão por outro caminho, sem atribuí-la a esta frase específica).
   O achado novo é a proveniência: esta é a **única** das duas fontes
   indicadas que sequer emprega o termo "NL-SAS", e a mesma equivalência
   equivocada — NL-SAS como "também conhecida" do SATA — está no enunciado
   do próprio trabalho. Não há como confirmar que uma vem da outra, mas o
   paralelo é exato.

Abaixo, o texto pronto para transcrição, na íntegra.

```latex
\subsection{Análise}

As seis observações anteriores tratam as Tabelas~\ref{tab:interfaces_a} e
\ref{tab:interfaces_b} como fatos isolados --- qual interface é mais rápida,
qual não é interface, qual não publica latência. Lidas em conjunto, porém,
elas não descrevem uma escala única de ``melhor para pior'': descrevem três
decisões independentes que um comitê de normalização toma ao definir uma
interface, e que a tabela, sem dizer isso explicitamente, separa em colunas
--- em que camada a interface vive, quanto entrega por fio depois de pagar a
codificação de linha, e o que sacrifica em troca: alcance, portabilidade, ou
as duas. Entender uma interface é saber em qual dessas perguntas ela foi
otimizada --- e a comparação só faz sentido dentro da mesma camada.

\paragraph{A camada não é uma correção de estilo, e o enunciado não é o único
lugar onde ela se perde.} NVMe, M.2, U.2, HBA, iSCSI, FCIP e FCoE ocupam sete
das 31 linhas porque o enunciado pediu, mas nenhum transmite um bit sozinho:
cada um herda taxa, alcance e portabilidade de algo que carrega ou adapta
(Tabela~\ref{tab:interfaces_b}, nota c). O caso mais instrutivo não é um
destes sete: é o NL-SAS, que esta tabela trata como classe de dispositivo, não
interface, e que o enunciado apresenta como sinônimo de SATA. A mesma
equivalência está na bibliografia deste próprio trabalho: ao descrever a
evolução do SATA, \cite{elmasri2016} afirma que ``SATA is now called NL-SAS
for nearline SAS'' (p.~551) --- a mesma fusão entre uma interface e uma
classificação de disco que a decisão de método deste trabalho já havia
rejeitado por outro caminho, ao estabelecer que NL-SAS é disco de mídia SATA
com eletrônica e conjunto de comandos SAS. Este trabalho não tem como
confirmar a origem exata da frase do enunciado, mas o paralelo é exato: entre
as duas fontes indicadas, \cite{elmasri2016} é a única que sequer emprega o
termo. Se a confusão vier daí, ela não nasceu de uma leitura descuidada do
enunciado --- nasceu de uma imprecisão publicada na própria referência que o
curso indica, e que a coluna \textit{camada} deste trabalho existe
precisamente para não repetir.

\paragraph{Portabilidade não é o imposto que a velocidade cobra --- é uma meta
que o comitê da norma decide antes de desenhar o resto.} A
Tabela~\ref{tab:interfaces_a} classifica as três gerações de SAS como
portabilidade \textit{Alta} mesmo depois de a SAS-3 chegar a 1.200~MB/s
pós-codificação (Tabela~\ref{tab:interfaces_b}) --- exatamente o dobro dos
600~MB/s do SATA 3.0 que a acompanha na mesma tabela --- e sem perder hot-plug
nem conector externo. É o SAS que \cite{silberschatz2020} descreve como
interface ``typically used only in servers'' (p.~562), e é para esse mercado
que o mesmo livro, poucas páginas adiante, explica por que hot-plug importa:
``hot swapping reduces the mean time to repair, since replacement of a disk
does not have to wait until a time when the system can be shut down''; muitos
sistemas críticos, lembra o livro, rodam ``24 $\times$ 7'', sem janela para
desligar (p.~575). O SAS manteve portabilidade Alta enquanto quadruplicava a
sinalização entre 2004 e 2014 (Tabela~\ref{tab:interfaces_b}) porque perder
hot-plug não era opção para o mercado que o define. A PCIe, que na geração
mais recente desta tabela entrega 3.938,5~MB/s por pista --- mais do triplo da
taxa da SAS-3, e isso antes de multiplicar pelo número de pistas de um
dispositivo real ---, nunca precisou prever conector externo nem troca a
quente (Tabela~\ref{tab:interfaces_a}): a norma não define sequer um cabo
(Tabela~\ref{tab:interfaces_b}), porque o alvo é o slot interno de uma máquina
que, ao contrário do servidor de armazenamento do parágrafo anterior, se
assume desligável para manutenção. As duas famílias não estão em pontos
diferentes da mesma escala de portabilidade --- estão respondendo a duas
perguntas diferentes, e o enunciado, ao empilhá-las na mesma coluna, sugere
uma escala que nenhuma das duas normas quis desenhar.

\paragraph{Codificação eficiente e alcance mais curto não são duas
observações separadas --- são duas respostas à mesma pressão, e a tabela
mostra qual família escolheu qual.} Nenhuma interface desta tabela combina
sinalização alta, alcance de vários metros em cobre \textbf{e} código de linha
caro ao mesmo tempo. Entre as famílias que ficaram no cobre, o padrão se
repete: quem preservou alcance de metros --- SCSI paralelo a 25~m, SAS a
10~m --- manteve o 8b/10b, de 20\% de sobrecarga; quem foi atrás de
sinalização muito mais alta --- a PCIe, a até 4.000~MB/s por pista --- reduziu
o alcance a um traço de placa sem cabo previsto na norma \textbf{e} trocou
para o 128b/130b, de apenas 1,5\%, porque a sobrecarga se multiplica por pista
e por até dezesseis pistas por dispositivo. As duas famílias que precisavam
das duas coisas ao mesmo tempo --- sinalização alta \textbf{e} alcance de
metros, não de centímetros --- não resolveram isso em cobre: a InfiniBand foi
à fibra óptica, a 10~km (Tabela~\ref{tab:interfaces_b}), e o iSCSI e o FCIP
abandonaram a própria noção de alcance de interface, encapsulando os mesmos
comandos dentro de um protocolo já roteável. O FCoE é o contraexemplo que
confirma a regra: herdou a onipresença do Ethernet, mas não a roteabilidade do
IP, e por isso ficou preso à camada 2 e ao datacenter --- prova de que ``ir
para a rede'' não é um privilégio único, depende de qual camada de rede,
especificamente.

\paragraph{A quarta coluna --- latência --- não entra nessa barganha, e é
isso que a torna um resultado, e não mais uma lacuna.} Codificação, alcance e
portabilidade são metas que um comitê distribui: alguma coisa sempre cede
para que outra suba. Latência de enlace não aparece nessa distribuição em
trinta das 31 linhas simplesmente porque nenhuma delas foi projetada para que
essa grandeza fosse pequena --- a única que foi, a InfiniBand, é também a
única que a publica como especificação. Um Gerente de Armazenamento que abre
esta tabela para escolher ou entender uma interface está, portanto, fazendo
duas perguntas em sequência, não uma: primeiro, em que camada e para que
mercado a interface foi desenhada --- servidor ou estação de trabalho, cabo
interno ou rede roteável ---, porque é isso que fixa o que ela sacrificou; só
depois, dentro da mesma camada, comparar sinalização, alcance e portabilidade
entre si. Comparar através das camadas, como o enunciado convida a fazer ao
listar HBA ao lado de USB, é comparar respostas a perguntas diferentes.
```

### O que precisa da sua decisão

1. **O achado do NL-SAS/Elmasri (p. 551) é novo** — não estava em nenhuma
   etapa anterior nem no `postmortem.md`. Deixei-o dentro do parágrafo sobre
   camada, como evidência do argumento, mas ele também poderia virar um
   terceiro erro de livro em `\section{Considerações e dúvidas em aberto}`,
   ao lado dos outros dois (`1,2 PB/s` do jukebox e o Gb/GB do SATA 3.0 em
   Silberschatz). Não escrevi esse parágrafo extra porque não foi pedido
   nesta etapa — decida se quer.
2. **Tamanho:** o texto acima tem ~800 palavras em 4 parágrafos. Não tentei
   compilar (a etapa de compilação, por instrução sua, é depois do aceite e
   da transcrição — nada entra no `main.tex` ainda). Por comparação de
   densidade com `\subsection{Análise das tabelas}` (~1.100 palavras, cerca
   de 1,5–2 páginas compiladas), estimo algo entre 1 e 1,5 página para este
   trecho, sem tabela nova.
3. **Erro que peguei em mim mesmo:** ao redigir, cheguei a comparar "a
   família PCIe inteira" contra o SAS-3 como se fosse sempre mais rápida por
   pista — o PCIe Gen 3 (984,6 MB/s) é na verdade mais lento que o SAS-3
   (1.200 MB/s) nessa métrica; só o Gen 5 (3.938,5 MB/s) sustenta a
   comparação. Corrigido antes de fechar o parágrafo; registrado como erro
   nº 14 no `postmortem.md` §4, porque a regra do grupo não faz exceção para
   erro pego antes de sair do rascunho.

### O que fiz e em que me apoiei (resumo)

- Reabri as duas fontes com `pdftotext -layout`, sem staging (o ambiente da
  nuvem tinha `pdftotext` disponível diretamente no seu computador via
  `device_bash`).
- Toda frase nova foi conferida contra a lista "não repito aqui" acima antes
  de entrar no texto.
- Nenhuma decisão fechada (`DECISOES.md` 0.1–0.17) foi reaberta ou
  contrariada; o achado do NL-SAS **usa** a decisão 0.8, não a revisita.
- `ROADMAP.md`: item 1 marcado `[x]`, com a referência à seção que já o
  cobre; item 2 continua `[ ]` até você aceitar este texto.
- `postmortem.md`: linha 14 adicionada em §4, no formato de duas frases já em
  uso.
