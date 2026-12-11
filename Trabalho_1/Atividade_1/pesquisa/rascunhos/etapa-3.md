# Etapa 3 — Fundamentos dos Sistemas de Armazenamento Físico para SBD

> Rascunho. **Nada entra no `relatorio/main.tex` antes do aceite.**
>
> O texto de cada subseção está em bloco LaTeX, pronto para recorte, porque a
> regra 3 do ROADMAP diz que transcrever duas vezes é onde os números divergem.
> Os comentários fora dos blocos são de trabalho e **não** vão para o relatório.

**Bibliografia efetivamente lida para esta etapa**

| Fonte | Recorte lido | Onde |
|---|---|---|
| Silberschatz, Korth & Sudarshan, 7ª ed. | cap. 12 inteiro, pp. 559–583 | PDF na raiz |
| Elmasri & Navathe, 7ª ed. (inglês) | §16.1, §16.2, §16.3, §16.10, §16.11 | PDF na raiz |
| Garcia-Molina, Ullman & Widom | **não lido — arquivo ausente** | — |

**Garcia-Molina não é citado em lugar nenhum deste rascunho**, nem por
capítulo, nem por página, nem por paráfrase. Quando o arquivo aparecer, o
capítulo 13 entra e o texto é revisitado.

**Convenção de citação usada nos blocos:** `\cite{silberschatz2020}` e
`\cite{elmasri2016}`, com a página no corpo do texto. Ver a pendência do
`ref.bib` registrada em `etapa-3-divergencias-12-2.md` (achado lateral 1): as
páginas citadas de Elmasri são da **edição em inglês**, e a entrada do `.bib`
descreve a tradução brasileira. Decisão pendente do grupo.

---

## 3.1 Hierarquia de memória

**Números usados e de onde vieram** (todos das tabelas já publicadas no
relatório, nenhum de cabeça):

| Afirmação | Conta | Origem |
|---|---|---|
| RAM → SSD, preço/KB | 2,7526e−5 ÷ 2,0000e−7 = **137,6×** | Tabela `tab:atual_b` |
| SSD → disco, preço/KB | 2,0000e−7 ÷ 5,9333e−8 = **3,37×** | Tabela `tab:atual_b` |
| Disco → fita, preço/KB | 5,9333e−8 ÷ 9,1667e−9 = **6,47×** | Tabela `tab:atual_b` |
| RAM → SSD, tempo de acesso | 50 µs ÷ 30 ns = **1.667×** | Tabela `tab:atual_a` |
| SSD → disco, tempo de acesso | 10 ms ÷ 50 µs = **200×** | Tabela `tab:atual_a` |
| Disco → fita, tempo de acesso | 10 s a 80 s ÷ 10 ms = **1.000× a 8.000×** | Tabela `tab:atual_a` |
| Razão SSD/disco em 2014 | 0,6000 ÷ 0,0625 = **9,6×** | Tabela `tab:variacao` |
| Razão SSD/disco em 2026 | 0,2000 ÷ 0,0593 = **3,37×** | Tabela `tab:variacao` |

```latex
\subsection{Hierarquia de memória}

Os dois livros da bibliografia descrevem o mesmo arranjo com vocabulários
diferentes. \cite{silberschatz2020} enumera os meios em ordem de velocidade e
custo --- cache, memória principal, memória flash, disco magnético, disco
óptico e fita (p.~561) ---, enquanto \cite{elmasri2016} agrupa os mesmos meios
em armazenamento primário, secundário e terciário (p.~542). A ordenação não é
convenção de didática: ela é forçada, porque um meio que fosse ao mesmo tempo
mais rápido e mais barato que outro tornaria o outro inútil (Silberschatz,
p.~561).

Duas fronteiras cortam essa escada, e as duas decidem coisas em um SBD.

A primeira é a \textbf{volatilidade}: da memória principal para cima o conteúdo
se perde na falta de energia; da memória flash para baixo, não (Silberschatz,
p.~562). É essa linha que a durabilidade de uma transação confirmada precisa
atravessar, e é por isso que o custo de confirmar não se mede em latência de
memória, e sim na latência de escrita do meio não volátil mais rápido
disponível.

A segunda é o \textbf{modo de acesso}: memória, flash e disco são de acesso
direto, e a fita é sequencial (Silberschatz, p.~561). Não é fronteira de grau:
nenhum ganho de taxa transforma fita em meio de acesso aleatório.

\paragraph{O que as tabelas acrescentam à figura do livro.}
A escada continua ordenada, mas os degraus mudaram de tamanho, e mudaram de
forma desigual. Pela coluna preço/kilobyte da Tabela~\ref{tab:atual_b}, o salto
da memória para o SSD é de cerca de 138 vezes, ao passo que do SSD para o disco
magnético é de 3,4 vezes e do disco para a fita, de 6,5. Pela coluna de tempo
de acesso da Tabela~\ref{tab:atual_a}, os degraus ficam em outros lugares:
1.667 vezes da memória ao SSD, 200 vezes do SSD ao disco e de mil a oito mil
vezes do disco à fita.

\textbf{As duas hierarquias não têm os degraus nos mesmos lugares}, e o par
SSD--disco é onde a diferença mais pesa. Em 2014, comprar a latência do SSD em
lugar da do disco custava 9,6 vezes mais por gigabyte, pelos valores da própria
Tabela 16.1; em 2026 custa 3,4 vezes, pelos valores da Tabela~\ref{tab:variacao}.
A vantagem de latência entre os dois não mudou --- continua em duas ordens de
grandeza ---, mas o preço dela caiu por um fator de quase três. É um argumento
quantitativo, e não de gosto, a favor de deslocar dados do disco para o flash.

\paragraph{A anomalia está no topo da escada.}
A memória principal é a única linha da tabela que não acompanhou o movimento:
corrigido pela inflação, seu preço por gigabyte subiu 4,8\% em doze anos
(Tabela~\ref{tab:variacao}), contra quedas de 33\% a 76\% nas demais linhas
comparáveis. Para o Gerente de Armazenamento a consequência é direta: aumentar
o \textit{buffer pool} deixou de ser a resposta barata para pressão de entrada
e saída, e o dimensionamento de memória voltou a competir por orçamento com o
próprio armazenamento. A Seção~\ref{sec:impacto} retoma o ponto
ao tratar da política de substituição de páginas.
```

**Aponta para:** Tabelas `tab:atual_a`, `tab:atual_b` e `tab:variacao`; e para
a decisão do Gerente de Armazenamento de dimensionar o *buffer pool*
(Seção `sec:impacto`).

**Não escrevi, de propósito:** a lista dos seis meios com uma descrição de cada
um. Isso é resumo de livro, é o que o prompt manda cortar, e o conteúdo já está
nas Tabelas 2 e 3 com números de 2026 em vez de adjetivos.

---

## 3.2 Disco magnético

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| Rotação a 7.200 rpm → meia volta | 60 ÷ 7.200 ÷ 2 = **4,1667 ms** |
| Faixa de rotação do livro | 5.400 a 15.000 rpm = 11,1 a 4,0 ms/volta — Silberschatz, p. 566 |
| Seek médio publicado | 4 a 10 ms (Silberschatz, p. 566); 3 a 8 ms em servidor (Elmasri, p. 552) |
| IOPS aleatório a 4 KB | 50 a 200 — Silberschatz, p. 567 |
| Varredura, livro (2014) | 8 TB ÷ 200 MB/s = **11,1 h** — `coleta-1b.md` |
| Varredura, Exos M 30 TB | 30 TB ÷ 275 MB/s = **30,3 h** — `coleta-1b.md`, SKU que a Tabela 3 publica |
| Fração da interface usada | 275 ÷ 600 = **45,8 %** do SATA 3.0 pós-codificação — Tabela `tab:interfaces_b` |

> **Atenção na transcrição:** uso o par **30 TB / 275 MB/s / 30,3 h**, que é o
> SKU efetivamente publicado na Tabela `tab:atual_b`. A `§ Análise das tabelas`
> hoje usa **32 TB / 285 MB/s / 31,2 h**, um par que não está em tabela nenhuma.
> Os dois estão certos em `coleta-1b.md`; o relatório é que fala com duas
> réguas. Ver o item pendente no fim deste arquivo.

```latex
\subsection{Disco magnético}

O disco magnético é o único dispositivo da hierarquia cujo tempo de resposta é
governado por movimento mecânico. Chegar a um setor exige posicionar o braço
sobre a trilha --- o \textit{seek} --- e esperar que o setor passe sob a cabeça
--- a latência rotacional; só então começa a transferência
(\cite{silberschatz2020}, p.~566; \cite{elmasri2016}, p.~552). Os dois termos
envelhecem de maneiras opostas, e é aí que está o interesse.

\paragraph{A latência rotacional não é um parâmetro de engenharia: é uma
divisão.}
A meia volta a 7.200 rpm dá 4,17 ms, e nada além da rotação pode mudar esse
número. A faixa que o livro publicava --- de 5.400 a 15.000 rpm, ou de 11,1 a
4,0 ms por volta (p.~566) --- é a mesma faixa de hoje, porque o mercado
estacionou nos mesmos regimes. O disco da Tabela~\ref{tab:atual_a} gira a
7.200 rpm e publica \textbf{4,16 ms}, valor idêntico ao que um disco de 2014 da
mesma classe publicaria.

\paragraph{O \textit{seek} deixou de ser publicado.}
O livro ensina o tempo de acesso como soma de duas parcelas e dá a ordem de
grandeza de cada uma --- 4 a 10 ms de \textit{seek} médio (p.~566). A Seagate
não publica \textit{seek} médio para o disco adotado, nem no \textit{datasheet}
nem no manual do produto, e tampouco o publicava na geração anterior da mesma
família. Por isso a célula da Tabela~\ref{tab:atual_a} traz o valor herdado de
2014, com a nota que declara os 4,16 ms disponíveis e a parcela que falta.

A consequência prática é mais séria do que uma lacuna de tabela. O modelo
clássico de custo de um otimizador de consultas é construído sobre a taxa de
entrada e saída aleatória --- 50 a 200 operações por segundo em blocos de
4~KB, segundo \cite{silberschatz2020} (p.~567) ---, e essa taxa é derivada do
tempo de acesso. \textbf{O modelo continua descrevendo o dispositivo, mas o
fabricante deixou de fornecer o insumo que o alimenta.} Quem quiser calibrá-lo
hoje precisa medir, não consultar.

\paragraph{O que mudou foi a capacidade, e ela mudou sozinha.}
Entre a tabela de 2014 e a de 2026, a capacidade da linha cresceu de 8 para
30~TB e a taxa sequencial de 200 para 275~MB/s --- valores do modelo de 30~TB,
que é o adotado na razão preço/kilobyte. A latência não se moveu. O
efeito aparece quando se pergunta quanto tempo leva percorrer o dispositivo
inteiro: passou de \textbf{11,1 para 30,3 horas}. Tudo que escala com essa
travessia --- cópia de segurança, verificação de consistência, varredura
completa de tabela e, sobretudo, reconstrução de arranjo redundante --- ficou
\textbf{2,7 vezes} mais caro por dispositivo, enquanto o acesso aleatório não
ficou nem um pouco mais barato.

\paragraph{No disco, a interface não é o gargalo.}
Os 275~MB/s de mídia ocupam 45,8\% dos 600~MB/s que o SATA 3.0 entrega depois
da codificação de linha (Tabela~\ref{tab:interfaces_b}). Há folga de mais de
duas vezes, e é por isso que trocar a interface de um disco magnético não
melhora nada. A Seção~\ref{sec:impacto} retoma essa comparação, que se inverte
completamente no SSD.
```

**Aponta para:** notas † e ‡ da Tabela `tab:atual_a`, a linha do SATA 3.0 da
Tabela `tab:interfaces_b`, e a decisão do Gerente de Armazenamento sobre custo
de I/O aleatório × sequencial (Seção `sec:impacto`).

**Não escrevi, de propósito:** pratos, trilhas, cilindros, ZBR, remapeamento de
setor defeituoso. É descrição de hardware e não muda parâmetro nenhum do SGBD.
Se alguém sentir falta, o lugar é uma frase, não um parágrafo.

---

## 3.3 Memória flash e SSD

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| Página NAND | 4.096 bytes, comumente — Silberschatz, p. 567 |
| Bloco de apagamento | 256 KB a 1 MB; 128 a 256 páginas — Silberschatz, p. 568 |
| Escrita de página / apagamento de bloco | ~100 µs / 2 a 5 ms — Silberschatz, p. 568 |
| Limite de apagamentos | 100.000 a 1.000.000 — Silberschatz, p. 568 |
| IOPS de referência do livro | >350.000 (NVMe PCIe, QD-32) — Silberschatz, p. 569 |
| IOPS do SSD adotado | 1,85 a 2,6 milhões — datasheet Samsung 9100 PRO |
| Teto da interface, PCIe 5.0 ×4 | 3.938,5 × 4 = **15.754 MB/s** — Tabela `tab:interfaces_b` + 0.17 |
| Fração da interface usada | 14.700 ÷ 15.754 = **93,3 %** |

```latex
\subsection{Memória flash e SSD}

A memória flash NAND tem uma assimetria que não existe em nenhum outro meio da
hierarquia: \textbf{lê e grava em uma unidade, mas apaga em outra, muito
maior}. \cite{silberschatz2020} dá as duas (p.~567--568): a página, de 4.096
bytes tipicamente, e o bloco de apagamento, de 256~KB a 1~MB, com 128 a 256
páginas dentro. Uma página gravada não pode ser sobrescrita; para reaproveitar
o espaço é preciso apagar o bloco inteiro, operação que custa de 2 a 5~ms
contra os 100~$\mu$s de uma gravação de página. E o número de apagamentos é
finito, entre 100 mil e 1 milhão por bloco.

Nada disso aparece para quem usa o dispositivo. Uma camada de tradução --- a
\textit{flash translation layer} --- remapeia páginas lógicas para físicas,
distribui o desgaste entre os blocos e recolhe o lixo em segundo plano. Acima
dela, nas palavras do próprio livro, o armazenamento flash \emph{parece
idêntico} ao disco magnético, com a mesma interface orientada a blocos
(p.~568).

\textbf{É essa identidade aparente que constitui a armadilha para um SBD:} o
SGBD vê a mesma interface de blocos que via no disco e pode seguir aplicando um
modelo de custo que já não descreve o dispositivo --- o acesso aleatório deixou
de ser caro, e a escrita ganhou um custo diferido que o modelo antigo não tem
onde representar. A Seção~\ref{sec:impacto} desenvolve as duas metades.

\paragraph{O vocabulário de desempenho mudou junto com a tecnologia.}
O livro ainda descreve SSD por tempo de acesso, mas já registra a transição:
mede desempenho em operações aleatórias por segundo, com profundidade de fila
declarada, e cita mais de 350 mil delas para um SSD NVMe (p.~569). O
\textit{datasheet} do produto da Tabela~\ref{tab:atual_a} publica de 1,85 a 2,6
\emph{milhões} de operações aleatórias por segundo --- e \textbf{nenhuma
latência}. Daí a célula de tempo de acesso ser herdada: a grandeza pedida em
2014 não foi substituída por outra maior, foi substituída por outra
\emph{coisa}.

\paragraph{A largura de banda publicada é de pico, e o pico não dura.}
Os 13.300~MB/s de escrita da Tabela~\ref{tab:atual_b} são obtidos enquanto o
cache de célula única do dispositivo absorve a rajada; esgotado o cache, a taxa
cai para uma fração disso. A distinção não é curiosidade de hardware:
\textit{checkpoint}, carga em massa, reconstrução de índice e descarga de
\textit{log} são precisamente escrita sequencial longa, isto é, exatamente a
carga que atravessa o cache e encontra o regime sustentado. \textbf{O Gerente de
Armazenamento vive no sustentado, não no pico.}

\paragraph{No SSD, a interface passou a ser o gargalo.}
A Tabela~\ref{tab:interfaces_b} publica 3.938,5~MB/s por pista para a quinta
geração do PCIe, depois da codificação de linha. Um SSD NVMe recebe quatro
pistas, o que dá 15.754~MB/s de teto; o dispositivo da Tabela~\ref{tab:atual_b}
lê a 14.700~MB/s, ou \textbf{93,3\% desse teto}. Contra os 45,8\% que o disco
magnético ocupa da sua interface, a inversão é completa: no disco sobra
interface, no SSD ela acabou. É por isso que cada geração de PCIe é seguida de
perto por uma geração de SSD, e é o ponto de partida da subseção que a
Seção~\ref{sec:impacto} dedica a onde a interface deixa de ser o gargalo e a
mídia passa a ser.
```

**Aponta para:** nota (a) da Tabela `tab:atual_b`, linha PCIe Gen 5 da Tabela
`tab:interfaces_b` com o ×4 previsto na decisão 0.17, e as subseções de
*write amplification* e de latência de interface (Seção `sec:impacto`).

---

## 3.4 Mídias ópticas e fita magnética

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| Fita é acesso sequencial | Silberschatz, p. 561 |
| Arquivamento por exigência legal | *"often for legal reasons"* — Silberschatz, p. 561 |
| Ordem de grandeza do acesso à fita | 10 a 80 s — Tabela `tab:atual_a`; LTO-6 ~80 s em Elmasri, p. 555 |
| Distância disco → fita | 10 ms → 10 s = **1.000×**; a 80 s, **8.000×** |
| Razão leitor / mídia, LTO-10 | 17.566 ÷ 275 = **63,9×** — nota (d) da Tabela `tab:atual_b` |
| Ponto de equilíbrio contra disco | **12 cartuchos, 360 TB** — `§ Análise das tabelas` |

```latex
\subsection{Mídias ópticas e fita magnética}

Disco óptico e fita ocupam o último degrau da hierarquia, o que
\cite{elmasri2016} chama de armazenamento terciário (p.~542). Dois traços os
separam de tudo que está acima, e nenhum dos dois é de grau.

O primeiro é o \textbf{modo de acesso}. A fita é sequencial: alcançar um bloco
exige percorrer os anteriores, e o tempo de acesso de 10 a 80 segundos da
Tabela~\ref{tab:atual_a} soma carregamento do cartucho, posicionamento
robotizado e enrolamento. São de mil a oito mil vezes o tempo de acesso do
disco magnético. Nenhuma política de cache ou de escalonamento move um
dispositivo assim para o caminho de uma consulta.

O segundo é a \textbf{estrutura de custo}. Em todos os outros meios,
dispositivo e mídia são a mesma coisa; aqui não são. A unidade que lê um
cartucho LTO-10 custa cerca de 64 vezes o preço do cartucho (nota~d da
Tabela~\ref{tab:atual_b}), e é por isso que a razão preço/kilobyte da linha de
fita, a mais baixa da tabela inteira, não significa o que parece: ela mede a
mídia, e mídia sem leitor não se lê. Tratando o leitor como custo fixo de entrada, a fita só fica mais barata
que o disco a partir de doze cartuchos, ou 360~TB --- resultado desenvolvido na
Seção~\ref{sec:analise_tabelas}.

\paragraph{O que essas mídias oferecem não é desempenho.}
É retenção. \cite{silberschatz2020} define dado de arquivo como o que precisa
ser guardado com segurança por longos períodos, \emph{frequentemente por razões
legais} (p.~561). Junto com isso vem uma propriedade que nenhum dispositivo
permanentemente conectado tem: a mídia removida do leitor está fisicamente
desconectada, e o que está desconectado não é alcançado por falha de
\textit{software}, erro de operação ou ataque. É por isso que a fita continua no
plano de recuperação de um SBD depois de ter saído de todos os outros lugares.

\paragraph{As duas categorias não estão na mesma situação.}
A fita segue em desenvolvimento ativo, com geração corrente e capacidade
crescente. O arquivamento óptico profissional, não: dois fabricantes de
referência saíram da categoria durante este levantamento, como detalha a
Seção~\ref{sec:analise_tabelas}. Para o Gerente de Armazenamento a leitura é
direta: entre os dois meios de arquivamento, apenas um tem trajetória de
produto, e é sobre ele que se planeja retenção de dez anos.
```

**Aponta para:** ponto de equilíbrio da Seção `sec:analise_tabelas`, nota (d) da
Tabela `tab:atual_b`, e a subseção *Onde fita e mídia óptica ainda cabem*
(Seção `sec:impacto`).

---

## 3.5 RAID

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| MTTF de arranjo de N discos | MTTF ÷ N — Silberschatz, p. 570 |
| Tempo médio até perda de dados, espelhado | MTTF² ÷ (2 × MTTR) — Silberschatz, p. 571 |
| Exemplo do livro | 100.000² ÷ (2 × 10) = **5,0 × 10⁸ h** |
| Mesmo cálculo com MTTR de 30,3 h | 100.000² ÷ (2 × 30,3) = **1,65 × 10⁸ h** |
| Queda | 5,0 ÷ 1,65 = **3,03×** |
| Escrita aleatória em paridade distribuída | 2 leituras + 2 escritas — Silberschatz, p. 577 |
| Espelhamento preferido para *log* | Silberschatz, p. 576 |

> A MTTR de 30,3 h não é chute: é o tempo de **ler** um membro de 30 TB a
> 275 MB/s, calculado em 3.2 a partir da Tabela `tab:atual_b`. É um piso — a
> reconstrução real lê todos os membros e concorre com a carga.

```latex
\subsection{RAID}

Um arranjo redundante de discos não é assunto desta seção por si mesmo, e sim
por três parâmetros que ele altera e que o Gerente de Armazenamento enxerga
diretamente. Os níveis são muitos e estão bem descritos em
\cite{silberschatz2020} (Seção 12.5) e \cite{elmasri2016} (Seção 16.10);
enumerá-los aqui não acrescentaria nada ao tema.

\paragraph{Banda efetiva.}
Distribuir blocos entre $n$ dispositivos multiplica a taxa sequencial agregada
e permite que requisições pequenas independentes sejam servidas em paralelo.
O ganho é de vazão, não de latência: um bloco isolado continua custando o tempo
de acesso de um disco. Espelhamento acrescenta o caso particular da leitura,
que pode ser servida por qualquer das cópias.

\paragraph{Penalidade de escrita.}
Onde há paridade, uma escrita aleatória de um bloco custa quatro operações ---
ler o bloco antigo e a paridade antiga, escrever os dois novos
(\cite{silberschatz2020}, p.~577). Escrita sequencial longa escapa da
penalidade, porque a paridade sai dos próprios blocos novos, sem leitura. A
consequência para um SBD é assimétrica e vale enunciar: o \textit{log} de
transações é escrita sequencial e não paga a penalidade, enquanto a descarga de
páginas sujas do \textit{buffer pool} é escrita aleatória e paga integralmente.
É por isso que o livro recomenda espelhamento para o \textit{log} (p.~576) e
paridade distribuída para dados de leitura predominante.

\paragraph{Tempo médio até a falha.}
Um arranjo de $N$ dispositivos falha $N$ vezes mais depressa que um dispositivo
(p.~570); a redundância converte essa taxa em um tempo médio até \emph{perda de
dados} que depende do tempo de reparo, pela relação
$\mathrm{MTTF}^2 / (2 \times \mathrm{MTTR})$ (p.~571). É aqui que os números
das tabelas deste trabalho entram no cálculo do livro.

O exemplo do livro adota tempo de reparo de 10 horas e chega a
$5{,}0 \times 10^{8}$ horas. Mas reconstruir um membro do arranjo exige, no
mínimo, lê-lo por inteiro, e um dispositivo de 30~TB a 275~MB/s
(Tabela~\ref{tab:atual_b}) leva 30,3 horas só nisso. Refazendo a mesma conta
com esse tempo de reparo, o resultado cai para $1{,}65 \times 10^{8}$ horas ---
\textbf{um terço}. Nada mudou na confiabilidade do dispositivo: mudou a
capacidade, e o tempo de reparo cresceu junto com ela.

As duas contas são diferentes --- uma compara gerações de disco, a outra
compara o tempo de reparo real com o que o livro supõe ---, mas têm a mesma
causa: a capacidade cresceu e a latência não acompanhou. A janela
durante a qual um arranjo fica sem redundância é hoje três vezes maior do que
era, pelo simples crescimento dos discos --- e é dentro dessa janela que uma
segunda falha causa perda. A escolha do nível de redundância, do número de
dispositivos por grupo e da existência de reserva imediata deixou de ser
decisão de custo e passou a ser decisão de exposição.
```

**Aponta para:** Tabela `tab:atual_b` (30 TB a 275 MB/s) e as decisões do
Gerente de Armazenamento sobre organização física e janela de manutenção
(Seção `sec:impacto`).

**Não enumerei os níveis 0 a 6**, conforme a decisão estrutural do
`DECISOES.md`. Os dois níveis citados aparecem por função — espelhamento para
*log*, paridade distribuída para leitura predominante —, sem número de nível no
corpo do texto.

---

## Alterações em seções JÁ ESCRITAS, aprovadas em bloco em 07/09

Ficam aqui e são transcritas junto com a Etapa 3, numa passagem só.

### (D1) Para `§ Considerações e dúvidas em aberto`

Entra **depois** do parágrafo *"Um valor implausível na tabela original"*, para
que os dois se leiam como um argumento só.

```latex
\paragraph{Um erro de unidade na outra fonte da bibliografia.}
O mesmo confronto com a fonte primária produziu um segundo achado, agora em
\cite{silberschatz2020}. Ao apresentar as interfaces de armazenamento, o livro
afirma que a terceira versão do SATA \emph{``nominally supports 6 gigabytes per
second, allowing data transfer speeds of up to 600 megabytes per second''}
(p.~562). A norma da SATA-IO especifica 6~gigabits por segundo, e o erro é
interno à própria frase: seis gigabytes por segundo não permitiriam uma taxa
útil de seiscentos megabytes por segundo, que é um décimo disso. A segunda
metade da frase está correta. \cite{elmasri2016} descreve a mesma evolução com
a unidade certa e expandida --- \emph{``from 1.5 Gbps (gigabits per second) to
6 Gbps''} (p.~551).

O registro não é reparo em fonte alheia, e sim justificativa de método. A
confusão entre bits e bytes é a armadilha declarada da
Seção~\ref{sec:interfaces}, e é por causa dela que a tabela de interfaces
publica duas colunas de taxa em vez de uma. Encontrá-la em um livro-texto de
referência, dentro de uma seção de duas páginas, é a medida de quão fácil ela
é de cometer.
```

### (D3) Para `§ Observações sobre as tabelas`, no bloco *Por que duas colunas de taxa*

Uma frase, acrescentada ao fim do parágrafo que já existe.

```latex
A mistura das duas convenções não é particularidade de página de fabricante:
\cite{silberschatz2020} publica, na mesma frase, o SATA em megabytes já
descontada a codificação e o SAS em gigabits de sinalização (p.~562).
```

### (D5) Para `§ Observações sobre as tabelas`, no bloco *Sete das 31 linhas não são interfaces*

Uma oração, acrescentada ao fim do parágrafo que já existe.

```latex
O recorte do enunciado também é bem mais largo que o da bibliografia que ele
indica: a seção que \cite{silberschatz2020} dedica a interfaces de
armazenamento nomeia sete --- SATA, SAS, NVMe, PCIe, iSCSI, Fibre Channel e
InfiniBand ---, e a lista de termos do capítulo registra cinco, das quais duas
são arquiteturas de rede.
```

### (Lateral 2) Para `§ Considerações e dúvidas em aberto`

Duas frases, acrescentadas ao parágrafo *"A tabela original mistura critérios de
precificação"*, como evidência.

```latex
A linha da biblioteca de fitas permite identificar a origem do critério. O
mesmo capítulo de \cite{elmasri2016} descreve uma biblioteca comercial com
\emph{``100,000 slots''} e capacidade de 2,1 exabytes (p.~556), que é
exatamente o teto de 2.100.000~TB publicado na tabela --- ou seja, aquela linha
foi preenchida com a capacidade de um \textbf{sistema} completo, e não de uma
mídia.
```

---

## Pendências desta etapa, para decisão

0. **Estado em 07/09: transcrito e compilado.** As cinco subseções e as quatro
   inserções estão no `relatorio/main.tex`. Compilei numa **cópia fora do
   repositório**, trocando `babel` de português para inglês, porque o TeX desta
   máquina não tem o português: **0 erros, 0 referências indefinidas, 0 citações
   indefinidas**, e o mesmo único *overfull* que a versão anterior já tinha ---
   ou seja, não introduzi nenhum. Isso valida a **sintaxe**, não a tipografia:
   com hifenização inglesa o texto quebra pior e ocupa mais linhas.

   **Tamanho medido:** os Fundamentos vão de meio da p. 5 a meio da p. 9, ou
   **cerca de 4 páginas** --- no teto. A primeira transcrição dava 4,5 e foi
   enxugada em oito trechos, dois deles por **redundância real** com seções já
   escritas: a contradição da frase do Elmasri sobre queda de custo (já está em
   `§ Análise das tabelas`) e o detalhamento das duas categorias em retirada
   (idem). Com hifenização portuguesa deve ficar um pouco abaixo.

1. **`§ Análise das tabelas` fala com duas réguas no disco.** A prosa usa
   32 TB a 285 MB/s (31,2 h); a Tabela `tab:atual_b` publica 275 MB/s, do SKU de
   30 TB (30,3 h). Os dois pares estão certos em `coleta-1b.md`; o leitor é que
   não reproduz as 31,2 h a partir de tabela nenhuma. **Correção mínima:** nomear
   o SKU na prosa e acrescentar a taxa do 32 TB à nota da tabela — uma oração e
   uma linha. **APLICADO em 07/09:** o SKU foi nomeado na prosa da análise e a
   nota da Tabela `tab:atual_b` passou a declarar as duas taxas (275 no 30 TB,
   285 no 32 TB). Registrado como erro nº 13 no `postmortem.md` §4, com a coluna
   *quem corrigiu* marcada como **a confirmar** --- a correção foi aplicada por
   julgamento meu, não pedida.
2. **As alterações do D2 e do D8** e a entrada `fcia_speedmap` entraram na
   mesma compilação de teste do item 0 e não produziram erro nem citação
   indefinida.
3. **Conferir a tipografia no Overleaf.** A contagem acima é com hifenização
   inglesa; a portuguesa muda as quebras. Confirmar que continua em zero
   *overfull* e dentro das quatro páginas.
