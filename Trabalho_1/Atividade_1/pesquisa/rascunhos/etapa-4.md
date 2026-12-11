# Etapa 4 — Impacto no Gerente de Armazenamento do SBD

> Rascunho. **Nada entra no `relatorio/main.tex` antes do aceite.**
>
> Garcia-Molina não está no repositório e não é citado em lugar nenhum deste
> arquivo — nem capítulo, nem página, nem paráfrase.

**Bibliografia lida até aqui, para esta etapa**

| Fonte | Recorte lido | Como |
|---|---|---|
| Silberschatz, Korth & Sudarshan, 7ª ed. | cap. 12 (Physical Storage Systems), pp. 559–585 — já lido na Etapa 3; releitura dirigida a tamanho de setor/bloco/página nesta passagem | PDF na raiz, texto extraído com `pdftotext` e conferido página a página |
| Silberschatz, Korth & Sudarshan, 7ª ed. | cap. 13 (Data Storage Structures), §13.2 File Organization, p. 588 — **fora do capítulo indicado na Proposta (12)** | idem — ver pendência de decisão abaixo |
| Elmasri & Navathe, 7ª ed. (inglês) | cap. 16 (Disk Storage...), §16.1–16.2, pp. 543–551 — já lido na Etapa 3; releitura dirigida a setor/bloco | idem |
| Elmasri & Navathe, 7ª ed. (inglês) | cap. 17 (Indexing Structures...), §17.1, p. 605, nota de rodapé 5 — **fora do capítulo indicado na Proposta (16)** | idem — mesma pendência |
| Garcia-Molina, Ullman & Widom | não lido — arquivo ausente | — |

**Fontes de produto (não bibliografia do enunciado), consultadas para a tarefa
extra**, no mesmo padrão do `GUIA.md` — fabricante, com data de acesso:

| # | O que buscava | Fonte | Data | Serviu? |
|---|---|---|---|---|
| 79 | Formato de setor (512e/4Kn) dos modelos 30 e 32 TB adotados na Tabela 1 | Seagate Exos M SATA Product Manual, Rev. D, ago/2025 (o mesmo manual já citado no Apêndice A para capacidades e ausência de seek médio) — Tabela 3 (p. 8), §2.2.1 (p. 9), Tabela 26 (p. 36) | 08/09 | ✅ ambos os modelos vêm de fábrica em 512e, convertíveis para 4Kn por comando ACS-4 |
| 80 | Tamanho de página/bloco de apagamento NAND do SSD adotado (Samsung 9100 PRO) | *datasheet* já citado no Apêndice A (mesma fonte da linha 5 do registro de fontes) | 08/09 | ⛔ não publica nenhuma grandeza de geometria interna |
| 81 | Tamanho de bloco lógico (LBA) do mesmo SSD | idem | 08/09 | ⛔ não publica |

---

## Tarefa extra — a mesma grandeza em quatro granularidades, quatro fontes

Pedido: levantar o que cada fonte publica para a unidade de armazenamento e
transferência em cada camada — bloco/página do SGBD, bloco de disco visto pelo
SO, setor físico do disco magnético e página/bloco de apagamento do NAND —
sem reconciliar. Segue o levantamento, célula por célula.

### 1. Bloco/página do SGBD (camada lógica, acima do SO)

| Fonte | Onde | O que diz, literalmente |
|---|---|---|
| Silberschatz, p. 588 (cap. 13, §13.2 File Organization) | "Most databases use block sizes of 4 to 8 kilobytes by default, but many databases allow the block size to be specified when a database instance is created." | Genérico — não nomeia produto |
| Elmasri, p. 605, nota de rodapé 5 (cap. 17, §17.1, ligada ao Exemplo 1 que usa B = 4.096 bytes) | "Most DBMS vendors, including Oracle, are using 4K or 4,096 bytes as a standard block/page size." | Nomeia Oracle |

**Nenhuma das duas passagens está no capítulo que a Proposta indica** —
Silberschatz cap. 12 e Elmasri cap. 16. As duas ficam no capítulo seguinte de
cada livro (13 e 17, respectivamente), que trata de organização de arquivos e
indexação. **Decisão pendente:** manter essas duas citações fora do recorte
formal da bibliografia, ou tratá-las como extensão natural do mesmo capítulo
de armazenamento físico? Ver "Decisões a tomar" no fim.

**A citação de Elmasri nomeia um SGBD específico (Oracle) com um número.**
É exatamente a armadilha nº 2 do prompt de abertura: não verifiquei o valor
real e atual do tamanho de bloco padrão da Oracle — nem em documentação da
Oracle, nem em nenhuma outra fonte —, porque isso extrapolaria o que os dois
livros da bibliografia publicam. **Não escrevi essa comparação em lugar
nenhum.** Se você quiser que eu verifique o dado da Oracle com fonte primária
e data, é uma busca à parte; do jeito que está, a citação abaixo é apenas *o
que o livro afirma*, não uma verificação.

### 2. Bloco de disco (unidade de E/S entre disco e memória, definida pelo SO na formatação — o "disk block" que os dois livros distinguem do setor)

| Fonte | Onde | O que diz, literalmente |
|---|---|---|
| Silberschatz, p. 566 (cap. 12) | "A disk block is a logical unit of storage allocation and retrieval, and block sizes today typically range from 4 to 16 kilobytes. [...] The term page is often used to refer to blocks, although in a few contexts (such as flash memory) they refer to different things." | 4–16 KB |
| Elmasri, p. 550 (cap. 16) | "The division of a track into equal-sized disk blocks (or pages) is set by the operating system during disk formatting (or initialization). Block size is fixed during initialization and cannot be changed dynamically. Typical disk block sizes range from 512 to 8192 bytes." | 512 B – 8 KB |

**As duas faixas quase não se sobrepõem.** Silberschatz vai de 4 a 16 KB;
Elmasri vai de 512 bytes a 8 KB. A interseção é só a faixa 4–8 KB — o mesmo
intervalo, aliás, que os dois livros dão para o bloco do SGBD no item 1. Os
dois trechos concordam em uma coisa: essa grandeza é decidida pelo sistema
operacional (ou pelo SGBD, no caso do bloco lógico), não é uma propriedade
física fixa do disco — ao contrário do setor, abaixo.

### 3. Setor físico do disco magnético

| Fonte | Onde | O que diz, literalmente |
|---|---|---|
| Silberschatz, p. 564 (cap. 12) | "A sector is the smallest unit of information that can be read from or written to the disk. Sector sizes are typically 512 bytes, and current generation disks have between 2 billion and 24 billion sectors." | 512 B |
| Elmasri, p. 549 (cap. 16) | "A common sector size is 512 bytes." | 512 B |

**Os dois livros concordam entre si — e nenhum dos dois menciona 4Kn nem
Advanced Format.** Nenhuma ocorrência de "512e", "4Kn" ou "Advanced Format" em
nenhum dos dois PDFs (busquei o termo exato nos dois arquivos inteiros).
Confrontado com a mídia realmente adotada na Tabela 1 — Seagate Exos M, 30 e
32 TB —, o achado é direto:

> **A Tabela 1 usa um disco cujo setor físico já não é o que os dois livros
> descrevem.** O manual do produto Seagate (Rev. D, ago/2025 — mesma fonte já
> citada no Apêndice A para as capacidades e para a ausência de tempo de
> busca) declara: *"Default configuration is 512E"*; *"Bytes per logical
> sector: 512 (Default)"*; **"Bytes per physical sector: 4096"**; e que o
> disco *"supports either 512E or 4KN logical sector size formats"*, com
> conversão dinâmica pelo comando `SET SECTOR CONFIGURATION EXT` (ACS-4).
>
> Ou seja: o setor **físico** do disco da própria Tabela 1 já é de 4.096
> bytes — não os 512 bytes que os dois livros da bibliografia publicam sem
> ressalva. O que continua em 512 bytes é só o setor **lógico**, mantido por
> padrão de fábrica para compatibilidade com sistemas antigos (o "e" de 512e
> é justamente *emulated*). Um SGBD, um sistema de arquivos ou um firmware de
> RAID escrito supondo que 512 bytes é a unidade atômica de escrita do
> hardware está, neste disco específico, escrevendo em uma unidade lógica
> emulada sobre uma unidade física oito vezes maior — e uma escrita menor que
> 4.096 bytes físicos vira, por trás do 512e, uma leitura-modificação-escrita
> do bloco físico inteiro.

**Isto não está em nenhum dos dois livros.** É um achado que só apareceu ao
cruzar a bibliografia com o produto real da Tabela 1, e é exatamente o tipo
de coisa que a armadilha 1 do prompt de abertura avisa: a memória de
treinamento sobre "setor de disco = 512 bytes" é anterior à mudança para
Advanced Format (que já tem mais de dez anos no mercado, mas nenhum dos dois
livros da bibliografia — de 2020 e 2016 — a registra) e é ainda mais anterior
ao disco de 2026 que a Tabela 1 usa.

### 4. Página e bloco de apagamento do NAND

| Fonte | Onde | O que diz, literalmente |
|---|---|---|
| Silberschatz, p. 567 (cap. 12, §12.4 Flash Memory) | "Reading from NAND flash requires an entire page of data, which is very commonly 4096 bytes, to be fetched from NAND flash into main memory. Pages in a NAND flash are thus similar to sectors in a magnetic disk." | página: 4.096 B |
| Silberschatz, p. 568 (cap. 12) | "A write to a page of flash memory typically takes about 100 microseconds. However, once written, a page of flash memory cannot be directly overwritten. [...] The erase operation must be performed on a group of pages, called an erase block [...] An erase block [...] is typically 256 kilobytes to 1 megabyte, and contains around 128 to 256 pages." | bloco de apagamento: 256 KB – 1 MB, 128–256 páginas |
| Elmasri, p. 544 (cap. 16, "Flash Memory") | "The advantage of flash memory is the fast access speed; the disadvantage is that an entire block must be erased and written over simultaneously." | **sem número** — só a propriedade qualitativa |

**Assimetria entre os dois livros:** só Silberschatz dá bytes. Elmasri
registra a mesma propriedade (apagar em bloco, não em unidade de escrita) mas
não quantifica página nem bloco de apagamento em lugar nenhum do capítulo 16.

**E, como no seek do disco (Etapa 3), o produto real não publica a grandeza.**
Busquei "page size", "block size", "sector size", "512", "4096", "4K" e "LBA"
no *datasheet* do Samsung 9100 PRO — a mesma fonte primária já citada no
Apêndice A — e nenhum termo aparece. O fabricante não declara nem o tamanho de
página NAND nem o de bloco de apagamento do SSD que a Tabela 1 usa: exatamente
o mesmo padrão que a Etapa 3 já registrou para o tempo de busca do disco
magnético — abstraído pela camada de tradução, não publicado por quem
fabrica.

### Resumo do levantamento, sem reconciliar

| Grandeza | Silberschatz | Elmasri | Produto real da Tabela 1 |
|---|---|---|---|
| Bloco/página do SGBD | 4–8 KB (genérico) | 4 KB / 4.096 B (nomeia Oracle) | não se aplica — é parâmetro de SGBD, não do dispositivo |
| Bloco de disco (SO) | 4–16 KB | 512 B – 8 KB | não verificado — nenhuma das duas fontes de produto (Seagate, Samsung) trata do "block size" do SO |
| Setor físico do disco | 512 B | 512 B | **4.096 B físico / 512 B lógico (512e), no Exos M** |
| Página NAND | 4.096 B | sem número | não publicado (9100 PRO) |
| Bloco de apagamento NAND | 256 KB – 1 MB (128–256 páginas) | sem número | não publicado (9100 PRO) |

Quatro coisas ficam evidentes, e nenhuma delas eu decidi sozinho como o
relatório deve tratar:

1. As duas faixas de "bloco de disco" dos livros (item 2) quase não se
   sobrepõem entre si.
2. A única passagem que nomeia um SGBD específico com um número (Oracle,
   Elmasri) está fora do capítulo indicado pela Proposta, e eu não verifiquei
   se o número ainda é real.
3. O único ponto em que os dois livros concordam entre si — o setor físico de
   512 bytes — é o ponto em que os dois **discordam do disco real da Tabela
   1**, que já é 4Kn por baixo do 512e.
4. Nem o disco nem o SSD adotados publicam a granularidade interna que os
   livros descrevem em abstrato (bloco de disco de um lado, página/bloco de
   apagamento do outro) — a única exceção é o próprio setor do disco, que o
   manual da Seagate publica com uma clareza que nenhuma outra grandeza desta
   tabela tem.

---

## Decisões a tomar antes de eu escrever a prosa da subseção 4.1

1. **Citar Silberschatz p. 588 e Elmasri p. 605, que estão fora dos capítulos
   indicados pela Proposta (12 e 16)?** Os dois pertencem ao capítulo
   imediatamente seguinte de cada livro, sobre organização de arquivos e
   indexação — mesmo assunto de armazenamento físico, capítulo adjacente. Sem
   eles, não há como amarrar "bloco/página do SGBD" a nenhuma citação da
   bibliografia indicada; a alternativa seria escrever a subseção só com os
   três outros níveis (bloco do SO, setor, NAND) e a Tabela 1.
2. **O que fazer com a citação de Oracle no Elmasri?** Três posturas
   possíveis: (a) citar como está, deixando claro que é *o livro que afirma
   isso*, sem verificação própria; (b) verificar o valor atual com
   documentação oficial, no padrão do `GUIA.md` (fonte com data); (c) não
   citar essa frase e usar só o número genérico do Silberschatz. A opção (a)
   é a mais barata e a mais alinhada ao restante do trabalho, que já cita os
   dois livros lado a lado quando divergem (caso do fator 8 do SATA, já no
   `main.tex`); mas expõe o relatório a repetir um número de produto que pode
   estar errado, só que agora a "IA" seria o livro-texto, não este trabalho.
3. **Usar a terminologia "512e / 4Kn" no relatório**, mesmo que nenhum dos
   dois livros da bibliografia a use? Ela vem inteiramente da fonte de
   produto (Seagate), não da bibliografia. É o mesmo tipo de situação da
   Etapa 3 com a coluna de *access time* — a fonte primária do produto fala
   uma língua mais nova que o livro-texto —, mas lá o livro pelo menos
   nomeava a grandeza (access time); aqui o livro nem sabe que a distinção
   physical/logical sector existe.
4. **Tamanho da subseção 4.1.** Com os quatro níveis, a divergência entre
   livros no bloco de disco, e o achado do 512e/4Kn, dá para uma subseção
   consistente sem enchimento. Mas ela pode crescer se eu tentar cobrir os
   quatro níveis com o mesmo grau de detalhe — prefere que eu hierarquize
   (setor físico e bloco do SGBD em primeiro plano, por serem os dois pontos
   com número real e decisão de SGBD associada; bloco do SO e geometria NAND
   em segundo plano, por não terem produto que os confirme)?

---

## Decisões tomadas por você (08/09)

1. Citar Silberschatz p. 588 **e** Elmasri p. 605, mesmo fora dos capítulos
   indicados na Proposta.
2. Citar a frase sobre a Oracle **como está**, atribuída ao livro, sem
   verificação própria do valor real.
3. Usar "512e" e "4Kn", com o manual da Seagate como fonte.
4. Hierarquizar: setor físico e bloco do SGBD em primeiro plano; bloco do SO
   e geometria NAND em segundo plano.

Com isso, a prosa da subseção 4.1 segue abaixo.

---

## 4.1 Tamanho de página e geometria do dispositivo

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| Bloco do SGBD | 4–8 KB — Silberschatz, p. 588 |
| Bloco do SGBD, citando Oracle | 4 KB / 4.096 B — Elmasri, p. 605, nota 5 |
| Setor físico do Exos M (adotado na Tabela `tab:atual_a`) | 4.096 B — Seagate Exos M SATA Product Manual, Rev. D, Tabela 3 (p. 8) |
| Setor lógico do mesmo disco, padrão de fábrica | 512 B (512e) — idem, capa e §2.2.1 (p. 9) |
| Página do SGBD (8 KB) ÷ setor físico (4.096 B) | 8.192 ÷ 4.096 = **2 setores físicos** |
| Página do SGBD (4 KB) ÷ setor físico (4.096 B) | 4.096 ÷ 4.096 = **1 setor físico**, alinhamento exato |
| Página NAND | 4.096 B, "very commonly" — Silberschatz, p. 567 |
| Bloco de apagamento NAND | 256 KB a 1 MB, 128 a 256 páginas — Silberschatz, p. 568 |
| Conferência da faixa do bloco de apagamento | 256 páginas × 4.096 B = 1.048.576 B = 1 MB (fecha); 128 páginas × 4.096 B = 524.288 B = 512 KB (**não fecha** com o piso de 256 KB que o mesmo parágrafo dá) |

> A última linha é uma observação minha, não um erro que eu tenha corrigido em
> lugar nenhum: os dois extremos que Silberschatz dá para o bloco de
> apagamento (256 KB e 1 MB) e para a contagem de páginas (128 e 256) só se
> casam um a um se a página não for sempre 4.096 bytes — o que o próprio texto
> já sinaliza com "very commonly" (não "always"). Não escrevi isso na prosa
> abaixo; fica registrado aqui para você decidir se vale uma nota de rodapé ou
> se é detalhe fino demais para a seção.

```latex
\subsection{Tamanho de página e geometria do dispositivo}

A palavra que descreve a unidade de armazenamento muda de tamanho a cada
camada que se desce, e o próprio \cite{silberschatz2020} avisa disso ao
tratar do disco magnético: \emph{``the term page is often used to refer to
blocks, although in a few contexts (such as flash memory) they refer to
different things''} (p.~566). Quatro camadas usam a mesma palavra para coisas
de tamanho diferente, e cada uma delas é uma decisão de alguém --- do
fabricante, do sistema operacional ou do SGBD.

\paragraph{A página do SGBD é a única decidida por software.}
\cite{silberschatz2020} situa o padrão entre 4 e 8~KB, mas deixa explícito que
a maioria dos bancos permite configurar o valor na criação da instância
(p.~588). \cite{elmasri2016} converge para o mesmo patamar por outro caminho:
ao montar um exemplo de índice, adota bloco de 4.096 bytes e justifica em nota
que \emph{``most DBMS vendors, including Oracle, are using 4K or 4,096 bytes
as a standard block/page size''} (p.~605). As duas fontes concordam no valor
--- 4 a 8~KB --- e concordam em outra coisa, menos óbvia: é a única das quatro
camadas desta seção que não é uma propriedade do hardware. O SGBD escolhe.

\paragraph{Por baixo da escolha, uma geometria que os dois livros ainda não
descrevem.}
Os dois manuais do produto adotado na linha de disco magnético da
Tabela~\ref{tab:atual_a} --- o Seagate Exos M --- declaram que o disco sai de
fábrica em \textbf{512e}: setor lógico de 512 bytes, mantido por
compatibilidade com sistemas antigos, sobre um \textbf{setor físico de 4.096
bytes}, com suporte a converter para 4Kn nativo por comando da norma ACS-4.
Nem \cite{silberschatz2020} (p.~564) nem \cite{elmasri2016} (p.~549) mencionam
essa distinção: os dois publicam ``setor de 512 bytes'' sem ressalva, o que já
não descreve o disco físico da própria Tabela~\ref{tab:atual_a} --- só a
camada de emulação que ele mantém por trás.

A consequência para o Gerente de Armazenamento é direta, e a aritmética fecha
sozinha: uma página de banco de 8~KB corresponde a exatamente dois setores
físicos de 4.096 bytes; uma página de 4~KB, a exatamente um. Enquanto o SGBD
escreve nesses múltiplos, cada escrita lógica é uma escrita física inteira, sem
sobra. O risco fica do lado de quem ainda escreve supondo que 512 bytes ---
o setor \emph{lógico}, que é o valor publicado pelos dois livros --- é a
unidade atômica real do dispositivo: uma escrita menor que 4.096 bytes, ou
desalinhada em relação a esse limite, obriga o firmware do disco a uma
leitura-modificação-escrita do setor físico inteiro por trás do 512e, sem que
o SGBD veja isso em lugar nenhum de sua própria contabilidade de E/S.

\paragraph{O SO herda o mesmo nome, com números que não batem entre os
livros.}
Entre o setor físico e a página do SGBD existe ainda o bloco de disco que o
sistema operacional define na formatação. Aqui os dois livros da bibliografia
divergem entre si: \cite{silberschatz2020} dá de 4 a 16~KB (p.~566);
\cite{elmasri2016} dá de 512 bytes a 8~KB (p.~550). As duas faixas só se
sobrepõem entre 4 e 8~KB --- o mesmo intervalo em que as duas fontes
convergem para a página do SGBD. Não é o hardware que impõe essa grandeza:
é software decidindo sobre software, e por isso a faixa varia mais entre
fontes do que a do setor físico, que é a única propriedade puramente mecânica
das quatro.

\paragraph{Do outro lado da hierarquia, a mesma pergunta sobre o NAND não tem
resposta do fabricante.}
\cite{silberschatz2020} descreve a página de leitura e escrita do NAND como
``very commonly 4.096 bytes'' --- coincidentemente, o mesmo valor do setor
físico do disco magnético --- e o bloco de apagamento, a unidade maior que
precisa ser liberada inteira antes de qualquer regravação, como algo entre
256~KB e 1~MB, contendo de 128 a 256 páginas (p.~567--568).\footnote{Os
dois extremos só fecham com a página de 4.096~B tomados isoladamente: 256
páginas $\times$ 4.096~B = 1~MB (fecha), mas 128 páginas $\times$ 4.096~B =
512~KB, não os 256~KB que o mesmo parágrafo também dá. Observação deste
trabalho, não do livro, que já qualifica a página como \textit{``very
commonly''} 4.096~B --- não \textit{``always''}.} \cite{elmasri2016}
registra a mesma propriedade qualitativa --- ``an entire block must be erased
and written over simultaneously'' --- sem publicar nenhum valor em bytes
(p.~544). Nenhuma das duas grandezas foi possível confirmar no
\textit{datasheet} do SSD adotado na Tabela~\ref{tab:atual_b}: a mesma
ausência que a Seção~\ref{sec:fundamentos} já registrou para o tempo de busca
do disco magnético se repete aqui, na geometria interna do flash, e pela
mesma razão --- a camada de tradução existe justamente para que o SGBD não
precise, nem consiga, enxergar essa geometria. A Seção~\ref{sec:impacto}
retoma o ponto ao tratar de \textit{write amplification}: a página de banco
mede quilobytes, o bloco de apagamento mede centenas de quilobytes a
megabytes, e é dessa razão de tamanhos --- não da largura de banda --- que
nasce o custo diferido de toda escrita em flash.
```

**Aponta para:** linha do Seagate Exos M na Tabela `tab:atual_a`, e as
subseções de *write amplification* (4.3) e de buffer manager (4.4) —
retomam, respectivamente, o bloco de apagamento NAND e a escolha de tamanho
de página do SGBD.

**Não escrevi, de propósito:** RAID e alinhamento de faixa (*stripe
alignment*) — é assunto que pertence à subseção do RAID em Fundamentos, já
fechada, e traria uma quinta grandeza (tamanho de faixa) que não estava no
pedido desta subseção.

**Pendências que restaram**

1. Não verifiquei se o setor lógico de 512 bytes é realmente a suposição
   presente em algum SGBD real e citável (ex.: um sistema de arquivos ou
   banco que documente exigir alinhamento de 512 bytes) — a frase acima fica
   no nível do princípio geral (512e existe para compatibilidade com quem
   assume 512 bytes), sem nomear um produto. Se quiser um caso concreto e
   citável, é uma busca à parte, e cai na mesma armadilha 2 do prompt de
   abertura se eu não documentar a fonte.
2. Não fechei se a observação sobre a matemática do bloco de apagamento
   (256~KB × 128 páginas não fecha com 4.096~B) entra como nota de rodapé, ou
   fica de fora.
3. Contagem de páginas: com as duas anteriores (Etapa 3, ~4 páginas) e o
   tamanho desta subseção sozinha, ainda não tenho uma estimativa de página
   para a Seção 4 inteira — só a 4.1 está escrita. Posso reportar isso quando
   as seis estiverem prontas, ou a cada duas ou três, como preferir.

---

## 4.2 Custo de I/O aleatório e sequencial

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| Fórmula do modelo clássico de custo | $b \cdot t_T + S \cdot t_S$ (blocos transferidos × tempo de transferência, mais acessos aleatórios × tempo de acesso) — Silberschatz, p. 692 |
| Elmasri não separa aleatório de sequencial no modelo clássico | "the cost of transferring... data blocks"; "some cost functions consider a single factor only — disk access" — Elmasri, p. 711–712 |
| Calibração do livro, HDD "de alto desempenho", 2018 | $t_S = 4$ ms, $t_T = 0,1$ ms (bloco de 4 KB, 40 MB/s) — Silberschatz, p. 692–693 |
| Calibração do livro, SSD SATA, 2018 | $t_S = 90\ \mu$s, $t_T = 10\ \mu$s → ≈10.000 IOPS aleatório de 4 KB; 400 MB/s sequencial — Silberschatz, p. 693 |
| Calibração do livro, SSD PCIe 3.0×4, 2018 | $t_S = 20$–$60\ \mu$s, $t_T = 2\ \mu$s → 15.000–50.000 IOPS; ≈2 GB/s sequencial — Silberschatz, p. 693 |
| Fração de seletividade de equilíbrio $f^\ast = t_T / (t_S + t_T)$ (abaixo dela, índice não-chave é mais barato que varredura; acima, o inverso) | HDD: $0,1/4,1 = 2,44\%$ • SSD SATA: $10/100 = 10,00\%$ • SSD PCIe: $2/22 = 9,09\%$ a $2/62 = 3,23\%$ |
| Custo do acesso via índice secundário não-chave (algoritmo A4) | $(h_i + n)(t_S + t_T)$, "could become even worse than linear search if a large number of records are retrieved" — Silberschatz, p. 696–697 |
| "*Hack*" do PostgreSQL para custo de página aleatória (o livro nomeia o produto, "as of 2018") | assume 1/10 do custo real, para modelar 90% de acerto em cache — Silberschatz, p. 694 |
| SSD adotado (Samsung 9100 PRO), IOPS aleatório publicado | 1,85–2,6 milhões, medidos a QD 256 / 32 *threads* — *datasheet*, consultado 08/09 |
| Disco adotado (Seagate Exos M) | não publica seek médio nem IOPS — já registrado na Etapa 3 e na subseção 4.1 |

```latex
\subsection{Custo de I/O aleatório e sequencial}

Dos dois livros da bibliografia, só um precifica o acesso aleatório
separadamente do sequencial. \cite{silberschatz2020} define o custo de uma
operação como $b \cdot t_T + S \cdot t_S$ --- $b$ blocos transferidos, cada um
ao custo $t_T$, mais $S$ acessos aleatórios, cada um ao custo $t_S$ de busca e
latência rotacional (p.~692). \cite{elmasri2016} chega a um modelo mais
simples: define o custo de acesso a armazenamento secundário como o de
``transferir blocos de dados'' e observa que, na prática, ``algumas funções de
custo consideram um único fator --- o acesso a disco'' (p.~711--712), sem
separar formalmente o preço de uma leitura sequencial do de uma leitura
aleatória. A pergunta desta subseção --- o que sobra do modelo clássico
quando o dispositivo é um SSD --- só faz sentido para o primeiro modelo:
não há seek para reprecificar onde a fórmula nunca precificou seek à parte.

\paragraph{No modelo que separa os dois custos, a escolha do otimizador é
literalmente essa razão.}
A Figura 15.3 de \cite{silberschatz2020} lista os algoritmos de seleção lado a
lado: a varredura completa custa $t_S + b_r \cdot t_T$ --- uma busca inicial,
depois só transferência sequencial ---, enquanto o acesso por índice
secundário não-chave, quando devolve $n$ registros espalhados pelo arquivo,
custa $(h_i + n)(t_S + t_T)$: uma busca \emph{por registro} (p.~696). O
próprio livro nomeia a consequência: esse custo ``poderia se tornar pior que
o da busca linear, se um grande número de registros for recuperado'' (p.~697).
O otimizador decide entre os dois pelo mesmo cálculo que decide qualquer coisa
nesta seção --- quantos acessos aleatórios cabem antes que o custo acumulado
de $t_S$ ultrapasse o de simplesmente varrer o arquivo sequencialmente.

\paragraph{Calibrando essa régua com os números que o próprio livro fornece,
o ponto de troca se desloca --- mas não desaparece.}
O ponto de equilíbrio entre varrer e usar índice é a fração de blocos que o
índice pode devolver antes de empatar com a varredura:
$f^\ast = t_T / (t_S + t_T)$. Com a calibração de 2018 do próprio
\cite{silberschatz2020} (p.~693): num disco magnético de alto desempenho
($t_S = 4$~ms, $t_T = 0,1$~ms), $f^\ast \approx 2,4\%$ --- um índice só compensa
se devolver menos de um quarenta avos da tabela. Num SSD SATA
($t_S = 90\ \mu$s, $t_T = 10\ \mu$s), $f^\ast = 10,0\%$; num SSD PCIe
3.0$\times$4 ($t_S$ entre 20 e 60~$\mu$s, $t_T = 2\ \mu$s), $f^\ast$ fica entre
9,1\% e 3,2\%, dependendo do modelo. \textbf{A janela em que vale a pena usar
o índice fica de uma vez e meia a quatro vezes mais larga no SSD do que no
disco} --- uma mudança real, e favorável ao índice, mas está longe de ser a
ordem de grandeza que a diferença de tempo de acesso entre os dois
dispositivos (Tabela~\ref{tab:atual_a}) sugeriria à primeira vista: o próprio
$t_T$ também caiu, e caiu por um fator parecido com o de $t_S$, de modo que a
\emph{razão} entre os dois se move menos do que qualquer um dos dois termos
sozinho.

\paragraph{Calibrar essa régua para os dispositivos que este trabalho
realmente adotou não é tão simples quanto ler um \textit{datasheet}.}
O disco da Tabela~\ref{tab:atual_a} não publica $t_S$ --- é a mesma lacuna já
registrada na Seção~\ref{sec:fundamentos} e na subseção~\ref{sec:pagina}: sem
medir, o Gerente de Armazenamento não tem como calibrar a fórmula para esse
disco específico. \cite{silberschatz2020} antecipa exatamente essa situação:
recomenda que o SGBD ``realize buscas e transferências de bloco de teste para
estimar $t_S$ e $t_T$ para sistemas e dispositivos específicos, como parte do
processo de instalação'' (p.~693), e que, quando isso não é automático, o
valor fique configurável.

O SSD adotado tem o problema oposto: o \textit{datasheet} publica IOPS
aleatório em abundância --- 1,85 a 2,6 milhões ---, mas a uma profundidade de
fila de 256 e 32 \textit{threads} simultâneas. Não é o número que a fórmula
$t_S$ pede. O próprio \cite{silberschatz2020} faz essa distinção: o $t_S$ do
modelo vem do desempenho \textbf{sem paralelismo}, ``geralmente denotado como
QD-1''; o número de milhões de IOPS que os fabricantes anunciam é medido com
``32 a 64 requisições paralelas'' e o livro é explícito ao afastar esse número
do seu próprio modelo --- ``não exploramos requisições paralelas em nosso
modelo de custo, já que consideramos apenas algoritmos de processamento de
consulta sequenciais'' (p.~693, nota 3). Ou seja: o número que o fabricante do
SSD da Tabela~\ref{tab:atual_b} publica é precisamente o tipo de número que o
próprio modelo clássico se recusa a usar. Um Gerente de Armazenamento que
tentasse calibrar $t_S$ a partir do \textit{datasheet} estaria, sem perceber,
alimentando a fórmula com um regime de acesso --- centenas de requisições
concorrentes --- que ela não foi desenhada para descrever.

\paragraph{Onde o modelo é reconhecidamente pessimista, sistemas reais já o
corrigem à mão.}
O próprio livro cita o PostgreSQL como exemplo (``as of 2018''): para
compensar o fato de que boa parte das leituras aleatórias na prática encontra
a página já em memória, o SGBD assume que o custo de uma leitura aleatória é
um décimo do custo real, modelando um acerto de \textit{cache} de 90\%
(p.~694). É um remendo declarado sobre um modelo que, tomado ao pé da letra,
superestimaria o custo de qualquer plano que reutilize páginas quentes --- e
é o primeiro sinal, nesta seção, de que o tamanho do \textit{buffer pool} e a
política de substituição pesam tanto quanto o dispositivo físico na conta que
o otimizador faz. A Seção~\ref{sec:impacto} retoma o ponto na subseção sobre
o \textit{buffer manager}.
```

**Aponta para:** Figura 15.3 / algoritmos A1 e A4 de \cite{silberschatz2020},
citação já usada para a ausência de seek do disco (subseção 4.1), e a
subseção do *buffer manager* (4.4), que herda o gancho do PostgreSQL.

**Não escrevi, de propósito:** os algoritmos A2, A3, A5, A6 da Figura 15.3
(índice em chave, comparação) e as fórmulas de junção (*nested-loop*, *hash
join*) que também usam $t_S$/$t_T$ — o ponto (o otimizador troca de estratégia
comparando acessos aleatórios contra sequenciais) já fica estabelecido com A1
e A4, e listar as demais seria enumeração sem acrescentar amarração nova a
número de tabela nenhum.

**Pendências que restaram**

1. Os números de calibração ($t_S$, $t_T$) são os do **livro**, de 2018 —
   não há como recalculá-los para os dispositivos de 2026 da Tabela 1, porque
   nem o disco nem o SSD adotados publicam a grandeza de que a fórmula precisa
   (seek médio de um lado, IOPS a QD-1 do outro). O texto acima é explícito
   sobre isso, mas quis registrar aqui: **não escrevi que "o SSD de 2026
   teria $f^\ast$ de tanto"** — isso seria estimar por plausibilidade, que o
   `GUIA.md` proíbe.
2. Não verifiquei se o `random_page_cost` do PostgreSQL ainda vale 1/10 hoje,
   nem em que versão — citei exatamente como o livro apresenta, sem checar a
   documentação atual do produto, seguindo a mesma linha da decisão sobre a
   Oracle na subseção 4.1.
3. `\label{sec:pagina}` usado no texto acima para referenciar a subseção 4.1
   ainda não existe no `main.tex` — a Seção 4 no arquivo atual não tem
   `\label` nas subseções, só na seção. Preciso adicionar esse rótulo (e
   possivelmente um por subseção) na hora da transcrição, ou trocar a
   referência cruzada por uma menção textual ("a subseção anterior").

---

## 4.3 Escrita em flash: amplificação de escrita, TRIM e o log

**Nota antes dos números:** nem "*write amplification*" nem "TRIM" aparecem em
nenhum dos dois livros da bibliografia — confirmei buscando os dois termos
(e as variantes "garbage collection", "over-provisioning", "*write-ahead*")
nos dois PDFs inteiros. O que os dois livros descrevem é a peça mecânica que
produz o fenômeno (a assimetria página/bloco de apagamento, já usada na
subseção 4.1) e, separadamente, o padrão de escrita do log (`WAL`, com nome e
sigla nos dois livros). A ponte entre as duas coisas — que o padrão de
escrita do log é favorável à mídia flash e o da página de dados é
desfavorável, e por quanto — é amarração deste trabalho, não do livro. Achei
uma fonte primária melhor que eu esperava para o TRIM: a própria especificação
NVMe 1.0, já citada no Apêndice A como `nvme10`, define o equivalente NVMe
(*Deallocate*) e cita o TRIM da ATA e o UNMAP do SCSI por nome, na seção 1.6.6.

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| Página NAND (leitura/escrita) | 4.096 B, "very commonly" — Silberschatz, p. 567 (já usado na 4.1) |
| Escrita de página / apagamento de bloco | ≈100 µs / 2–5 ms — Silberschatz, p. 568 (já usado na 4.1) |
| Bloco de apagamento | 256 KB a 1 MB, 128–256 páginas — Silberschatz, p. 568 (já usado na 4.1) |
| Amplificação de escrita, pior caso (bloco de apagamento ÷ página) | 262.144 ÷ 4.096 = **64×** • 1.048.576 ÷ 4.096 = **256×** |
| Limite de apagamentos por bloco | 100.000 a 1.000.000 — Silberschatz, p. 568 |
| *Flash translation layer*, remapeamento e coleta de lixo | Silberschatz, p. 568 |
| Log é arquivo sequencial só de anexação (*append-only*) | Elmasri, p. 816–817 (§22.1.3) |
| Regra WAL (forçar log antes do dado) | Silberschatz, p. 926 (§19.5.1); Elmasri, p. 817–818 (§22.1.3) |
| Registros de log são agrupados e descarregados em blocos inteiros | Silberschatz, p. 927 (§19.5.1) — *"the system outputs an entire block of log records, if there are enough log records... to fill a block"* |
| *Steal*/*no-steal*, *force*/*no-force* — o que decide quando uma página suja vai a disco | Elmasri, p. 816–817 |
| *Deallocate* (equivalente NVMe do TRIM) | "similar to the Trim command in the ATA standard and the Unmap command in the SCSI standard" — NVMe 1.0, §1.6.6 (p. 12), comando descrito em §6.6 (p. 91) — já citado como `nvme10` |
| SSD adotado (9100 PRO): recursos declarados | "TRIM (Required OS support), Garbage Collection, S.M.A.R.T" — *datasheet*, seção de recursos, consultado 08/09 |
| SSD adotado, resistência declarada (TBW) | 2 TB: 1.200 TB • 8 TB: 4.800 TB — ambos sob garantia de 5 anos, "o que ocorrer primeiro" — *datasheet*, consultado 08/09 |
| TBW ÷ capacidade nativa | 1.200 ÷ 2 = **600×** • 4.800 ÷ 8 = **600×** — a mesma razão nos dois modelos |

```latex
\subsection{Escrita em flash: amplificação de escrita, TRIM e o log}

Nenhum dos dois livros da bibliografia nomeia o fenômeno que esta subseção
trata, mas os dois já forneceram, na Seção~\ref{sec:fundamentos}, a peça que o
produz: uma página NAND se escreve em uma unidade --- muito comumente 4.096
bytes --- e só se apaga em outra, de 256~KB a 1~MB, contendo de 128 a 256
páginas (\cite{silberschatz2020}, p.~567--568). Como uma página gravada não
pode ser sobrescrita, todo dado que o SGBD considera uma ``atualização'' é,
por baixo, uma gravação em página nova mais a marcação da antiga como
inválida; a página velha só é fisicamente liberada quando o bloco inteiro que
a contém é apagado --- o que, no pior caso, obriga a copiar para outro lugar
todas as páginas ainda válidas daquele bloco antes de apagá-lo. A razão entre
o tamanho do bloco de apagamento e o da página --- entre 64 e 256 vezes, pelos
próprios números do livro --- é o teto do que se costuma chamar de
\textit{write amplification}: quanto o dispositivo precisa reescrever
fisicamente para cada byte que o SGBD escreveu logicamente.

\paragraph{O log está do lado bom dessa conta; a página de dados, do lado
ruim.}
\cite{elmasri2016} descreve o log como ``simplesmente um arquivo em disco
sequencial, só de anexação'' (p.~816), e \cite{silberschatz2020} acrescenta um
detalhe que importa para a mídia: o sistema não grava um registro de log por
vez, e sim ``descarrega um bloco inteiro de registros de log, quando há
registros suficientes em memória para preencher um bloco'' (p.~927). Escrita
sequencial, em blocos cheios, é exatamente o padrão que minimiza a razão de
amplificação --- se o tamanho do bloco de log for múltiplo do tamanho da
página NAND, cada descarga do log ocupa páginas inteiras, sem sobra para
apagar depois.

A descarga de uma página de dados suja do \textit{buffer pool} é o oposto:
aleatória, e do ponto de vista do SGBD, uma atualização \textit{in loco}. As
regras que decidem quando essa escrita acontece --- \textit{steal}, que
permite escrever a página antes do fim da transação, e \textit{force}, que
exige escrevê-la já no \textit{commit} (\cite{elmasri2016}, p.~816--817) ---
são regras pensadas para o custo de um disco magnético, em que a única
pergunta é quantos acessos aleatórios a política gera. Em flash, a mesma
política também decide \textbf{quanto de amplificação de escrita} o SGBD
empurra para o dispositivo: quanto mais cedo e mais fragmentada a escrita de
páginas sujas --- o efeito de um regime \textit{steal} agressivo ---, mais
páginas parcialmente válidas ficam espalhadas pelos blocos de apagamento, e
mais trabalho de coleta de lixo o controlador precisa fazer depois.

\paragraph{TRIM existe para impedir que o pior caso vire rotina.}
Um bloco de apagamento cheio de páginas que o SGBD já considera mortas ---
uma tabela truncada, um segmento de log reciclado, linhas apagadas e ainda não
compactadas --- é invisível para o controlador flash até que algum comando
diga o contrário. A especificação NVMe~1.0 (\cite{nvme10}, já citada no
Apêndice~\ref{ap:fontes}) define esse comando: o host pode \textit{``desalocar
uma LBA para indicar que ela não está mais em uso''}, e a própria norma situa
o comando ao lado dos equivalentes das outras interfaces --- \textit{``similar
to the Trim command in the ATA standard and the Unmap command in the SCSI
standard''} (§1.6.6). O \textit{datasheet} do SSD adotado na
Tabela~\ref{tab:atual_b} lista TRIM e coleta de lixo lado a lado entre os
recursos suportados, nas duas capacidades consultadas. Sem TRIM, uma página
logicamente morta continua parecendo válida para o controlador, que a copia
como se fosse dado vivo sempre que precisa liberar o bloco que a contém ---
o pior caso de amplificação deixa de ser exceção e passa a acontecer a cada
ciclo de coleta de lixo.

\paragraph{A amplificação de escrita tem um orçamento publicado, e ele é
finito.}
O mesmo \textit{datasheet} declara a resistência do SSD adotado em TBW ---
\textit{terabytes written}, o volume total que o fabricante garante que o
dispositivo suporta escrever: 1.200~TB no modelo de 2~TB e 4.800~TB no de
8~TB, sob garantia de cinco anos ou esse volume, o que vier primeiro. As duas
capacidades dão a mesma razão --- \textbf{600 vezes a capacidade nativa do
dispositivo}. Esse número não mede bytes que o SGBD escreve: mede bytes que a
mídia física precisa gravar, depois de toda amplificação. Um regime de
\textit{checkpoint} e de descarga de páginas sujas que amplifique por um fator
de dez consome o orçamento de TBW dez vezes mais depressa do que a contagem
ingênua de ``bytes que meu banco escreveu'' sugeriria --- e é uma decisão do
Gerente de Armazenamento, não uma propriedade fixa do dispositivo, quanto
desse fator de dez é log sequencial bem alinhado e quanto é página de dados
espalhada. A Seção~\ref{sec:impacto} retoma a decisão de \textit{steal} e
\textit{force} na subseção sobre o \textit{buffer manager}.
```

**Aponta para:** subseção 4.1 (geometria NAND), 4.2 (o custo de acesso
aleatório que a política *steal*/*force* também movimenta no disco magnético)
e 4.4 (*buffer manager*, que decide a política de fato).

**Não escrevi, de propósito:** o algoritmo interno de coleta de lixo do
controlador (seleção de vítima, *hot/cold data separation*) — nenhuma das
fontes deste trabalho o descreve em detalhe suficiente para citar com
segurança, e entrar nele seria especular sobre o firmware de um produto
específico sem fonte.

**Pendências que restaram**

1. **A amplificação de 64×–256× é o teto teórico**, derivado só da geometria
   (bloco ÷ página) que o Silberschatz publica — não é uma medição do SSD
   real da Tabela 1, que não publica esse dado (mesma lacuna já registrada na
   4.1). Fui explícito no texto que é "pelo próprios números do livro", mas
   quero seu aval: é honesto apresentar esse teto como ilustração da ordem de
   grandeza do fenômeno, sem afirmar que é o valor real observado?
2. **"*Write amplification"* e "TRIM" ficaram sem tradução** no texto acima
   (mantive em inglês, como o resto do trabalho já faz com termos técnicos
   como *buffer pool*, *checkpoint*). Confirma que é o padrão certo?
3. Não achei fonte para o tamanho real do bloco de log do produto SGBD — a
   frase sobre "múltiplo do tamanho da página NAND" fica no nível de
   princípio (se X, então Y), sem afirmar que algum SGBD real faz isso. Isso
   evita a armadilha 2, mas deixa o parágrafo um pouco mais hipotético do que
   os outros desta seção.

---

## 4.4 Buffer manager e a hierarquia atualizada

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| Definição de *buffer manager*, LRU como padrão herdado do SO | Silberschatz, p. 604–605 |
| Exemplo *join*: *toss-immediate* na relação externa, MRU na interna | Silberschatz, p. 607–608 |
| "a surprisingly large number of database systems use LRU, despite that strategy's faults" | Silberschatz, p. 609 |
| Influência do controle de concorrência e da recuperação de falhas sobre a política de substituição | Silberschatz, p. 609 |
| *Buffer manager*, *pin-count*, *dirty bit*, LRU / *Clock* / FIFO | Elmasri, p. 557–559 |
| "LRU and clock policies are not the best policies for database applications if they require sequential scans of data and the file cannot fit into the buffer" | Elmasri, p. 559 |
| *Domain Separation*, GRU, *Hot Set Method*, DBMIN (políticas específicas de SGBD) | Elmasri, p. 756–757 |
| SSD como camada de *buffer*/*cache* para o disco magnético, ou como camada de armazenamento à parte | Silberschatz, **Exercício 12.1**, p. 582 — apresentado como exercício ao leitor, não como recomendação do texto |
| RAM → SSD, razão de preço/KB | **138×** — já publicado em `main.tex`, § Hierarquia de memória, a partir da Tabela `tab:atual_b` |
| RAM → SSD, razão de tempo de acesso | **1.667×** — já publicado em `main.tex`, a partir da Tabela `tab:atual_a` (as duas células são herdadas de 2014, † — nenhuma foi verificada de novo nesta subseção) |
| Variação real do preço da RAM, 2014→2026 | **+4,8%** (servidor × servidor) a **+25,4%** (consumo × consumo) — já publicado, Tabela `tab:variacao` |
| Variação real do preço do SSD, 2014→2026 | **−76,4%** — já publicado, Tabela `tab:variacao` |

```latex
\subsection{Buffer manager e a hierarquia atualizada}

O \textit{buffer manager} decide o que fica em memória e o que volta para o
armazenamento persistente quando o espaço acaba, e o algoritmo padrão que ele
herda do sistema operacional é o \textit{least recently used} (LRU): descartar
o bloco que faz mais tempo não é referenciado (\cite{silberschatz2020},
p.~605; \cite{elmasri2016}, p.~559). Os dois livros concordam que, para um
SGBD, LRU sozinho não basta --- e os dois chegam à mesma exceção pelo mesmo
exemplo. Num \textit{nested-loop join}, a relação percorrida no laço interno é
lida por inteiro uma vez para cada tupla da relação externa: o bloco lido há
mais tempo é, paradoxalmente, o próximo a ser reutilizado.
\cite{silberschatz2020} chama a estratégia correta de \textit{most recently
used} (MRU) para a relação interna e de \textit{toss-immediate} para a
externa, cujos blocos podem ser descartados assim que processados (p.~607--
608); \cite{elmasri2016} descreve a mesma ideia sob outro nome, o
\textit{Hot Set Method}: manter fixo em memória o conjunto de páginas que uma
consulta vai revisitar, sem deixar o LRU genérico substituí-las no meio do
caminho (p.~757). É o mesmo argumento --- o SGBD sabe, antes de executar, quais
blocos vai reler, e uma política que ignora isso desperdiça memória que já
está paga.

Nenhum dos dois livros, porém, condena o LRU sem ressalva: \cite{silberschatz2020}
observa que ``um número surpreendentemente grande de sistemas de banco de
dados usa LRU, apesar das falhas dessa estratégia'' (p.~609) --- o que sugere
que o custo de implementar e manter uma política mais sofisticada nem sempre
compensa o ganho, decisão que cada projeto de SGBD faz por si.
\cite{elmasri2016} descreve ainda um refinamento estrutural, a
\textit{Domain Separation}: dividir o \textit{cache} do SGBD em domínios
separados por tipo de página --- índice, dado, \textbf{log} ---, cada um com
sua própria fatia de \textit{buffer} e sua própria política local (p.~756--
757). É a mesma lógica que a subseção~\ref{sec:writeamp} já aplicou à escrita:
páginas de log e páginas de dado têm padrões de acesso opostos, e um
\textit{buffer} único, tratado por uma política única, apaga essa diferença.

\paragraph{A tabela de preços muda o que vale a pena proteger, e por quê.}
Toda essa engenharia de política de substituição pressupõe que o recurso que
ela está economizando --- memória principal --- é caro o bastante para
merecer o cuidado. A hierarquia que a Tabela~\ref{tab:atual_b} atualiza diz
que ele ficou \textbf{mais} caro, não menos: em termos reais, o preço por
gigabyte da RAM subiu entre 4,8\% (comparação de classe servidor) e 25,4\%
(comparação de classe consumo) em doze anos, enquanto o do SSD caiu 76,4\% no
mesmo período (Tabela~\ref{tab:variacao}). A distância de preço entre os dois
--- que já era grande em 2014 --- passou de um fator a outro: hoje a memória
custa cerca de \textbf{138 vezes} mais por kilobyte que o SSD
(Tabela~\ref{tab:atual_b}), contra a vantagem de tempo de acesso que a mesma
tabela ainda publica como herdada de 2014, de \textbf{1.667 vezes}
(Tabela~\ref{tab:atual_a}, \S\ref{sec:fundamentos}) --- um número que nenhum
fabricante confirmou de novo, mas que, mesmo tomado ao pé da letra, já não
justifica sozinho o mesmo tipo de investimento irrestrito em RAM que fazia
sentido quando a memória ficava mais barata a cada ano.

É exatamente a pergunta que \cite{silberschatz2020} deixa em aberto como
exercício, sem responder no texto: usar SSD como uma camada de armazenamento
à parte, com relações inteiras alocadas nela, ou como \textit{buffer}/
\textit{cache} do disco magnético, mantendo os blocos mais acessados na
camada flash e os raramente acessados no disco (Exercício 12.1, p.~582). Este
trabalho não tem como responder por um caso genérico --- a resposta certa
depende da carga, como o próprio exercício pede para o leitor discutir ---,
mas a Tabela~\ref{tab:variacao} muda o peso dos dois lados da decisão: o
custo de errar para o lado de ``mais RAM'' subiu, e o custo de errar para o
lado de ``mais SSD como camada intermediária'' caiu, na direção oposta à que
valia em 2014. Um Gerente de Armazenamento que só reavaliar o dimensionamento
de memória quando a fatura de hardware chegar está, nesse intervalo, tomando
uma decisão de política de substituição por omissão --- e é essa omissão que
esta subseção nomeia.
```

**Aponta para:** Tabelas `tab:atual_a`, `tab:atual_b` e `tab:variacao`;
subseção 4.3 (escrita em flash, para a *Domain Separation* de páginas de log);
e o parágrafo já publicado em § Hierarquia de memória (3.1), que promete
explicitamente esta retomada ("A Seção~\ref{sec:impacto} retoma o ponto ao
tratar da política de substituição de páginas").

**Não escrevi, de propósito:** o algoritmo *Clock* em detalhe (a descrição já
suficiente para o argumento vem do contraste LRU/MRU) e o DBMIN por inteiro —
citei-o de passagem, mas descrevê-lo por completo (modelo QLSM, conjuntos de
localidade por instância de arquivo) alongaria a subseção sem acrescentar
amarração nova a número de tabela nenhum.

**Pendências que restaram**

1. O parágrafo final se apoia no Exercício 12.1 do Silberschatz, que é
   **uma pergunta feita ao leitor, não uma afirmação do livro**. Fui
   explícito sobre isso no texto ("apresentado como exercício, não como
   recomendação"), mas quero seu aval de que citar um exercício dessa forma —
   como ponto de partida para uma análise nossa, não como autoridade do
   livro — é uma prática que você aceita para o relatório.
2. Os números de razão RAM/SSD (138× preço, 1.667× tempo de acesso) já
   estavam publicados no `main.tex` antes desta etapa; eu os reproduzo aqui
   sem recalcular. Se a Fase B de enxugamento da Etapa 1 (pendente no
   `ROADMAP.md`) mudar qualquer um desses dois números, esta subseção precisa
   ser revisada junto.
3. Não encontrei, em nenhuma das fontes deste trabalho, um caso real e
   citável de SGBD que implemente SSD como camada de *buffer* intermediária
   (o que o enunciado do Exercício 12.1 chama de segunda alternativa) — o
   parágrafo fica no nível da pergunta que o livro faz, não de uma resposta
   verificada. Mesma armadilha 2 das subseções anteriores.

---

## 4.5 Latência da interface e latência da mídia

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| Disco adotado ocupa 45,8% da banda do SATA 3.0 (600 MB/s) | já publicado, `main.tex` § Fundamentos 3.2, Tabela `tab:atual_b` × `tab:interfaces_b` |
| SSD adotado ocupa 93,3% do teto do PCIe 5.0×4 (15.754 MB/s) | já publicado, `main.tex` § Fundamentos 3.3, mesmas tabelas |
| Bandas de todas as gerações SATA/SAS: 150 / 300 / 600 / 1.200 MB/s | Tabela `tab:interfaces_b`, já publicada |
| Bandas de todas as gerações PCIe ×4: 3.938,4 / 7.876,8 / 15.754 MB/s | Tabela `tab:interfaces_b` (984,6 / 1.969,2 / 3.938,5 MB/s por pista × 4), cálculo próprio desta subseção |
| Utilização do disco (275 MB/s reais) contra cada geração SATA/SAS | 183,3% / 91,7% / 45,8% / 22,9% — cálculo próprio |
| Utilização do SSD (14.700 MB/s reais) contra cada geração PCIe | 373,3% / 186,6% / 93,3% — cálculo próprio |
| Datas SATA 2.0 (2004) e PCIe Gen 5 (2019) | já publicado, Tabela `tab:interfaces_a` |
| "Cloud storage has a very high latency of tens to hundreds of milliseconds, if the data are not co-located with the database..." | Silberschatz, p. 563 |
| Fibre Channel 1,6–12 GB/s; InfiniBand "very low latency high-bandwidth network communication" (sem número) | Silberschatz, p. 562–563 |
| InfiniBand, latência normativa 5 µs (SDR) a <0,6 µs (HDR) | já publicado, Tabela `tab:interfaces_b`, \cite{ibta_roadmap} |
| "Das 31 interfaces, só a InfiniBand publica latência como especificação" | já publicado, `main.tex` |
| $t_S$ de calibração do livro: HDD 4 ms; SSD SATA 90 µs; SSD PCIe 20–60 µs | já usado na subseção 4.2, Silberschatz, p. 692–693 |
| SAN (definição, Fibre Channel) | Elmasri, p. 588–589 |
| NAS (definição, NFS/CIFS) | Elmasri, p. 589–590 |
| iSCSI (definição, SCSI sobre IP) | Elmasri, p. 590–591 |

```latex
\subsection{Latência da interface e latência da mídia}

A Seção~\ref{sec:fundamentos} já respondeu essa pergunta para os dois
dispositivos que este trabalho adotou: o disco ocupa 45,8\% da banda que o
SATA 3.0 entrega depois da codificação de linha, com folga de mais da
metade; o SSD ocupa 93,3\% do teto do PCIe 5.0$\times$4, quase saturado
(Tabela~\ref{tab:atual_b} $\times$ Tabela~\ref{tab:interfaces_b}). Repetir
essas duas contas não acrescentaria nada. O que falta responder é se esses
dois números são uma propriedade do disco e do SSD, ou uma propriedade da
geração de interface específica que este trabalho citou para cada um --- e o
que muda quando a resposta é a segunda.

\paragraph{A mesma mídia, contra toda a família de interfaces que já
existiu para ela, atravessa a fronteira interface/mídia várias vezes.}
A Tabela~\ref{tab:interfaces_b} publica quatro gerações de barramento local
para disco: SATA 1.0 (150~MB/s), SATA 2.0/SAS-1 (300~MB/s), SATA
3.0/SAS-2 (600~MB/s) e SAS-3 (1.200~MB/s), todas já depois da codificação de
linha. Contra os 275~MB/s reais do disco adotado (Tabela~\ref{tab:atual_b}),
a utilização vai de \textbf{183,3\%} no SATA 1.0 --- a interface entrega
menos do que a mídia poderia sustentar; é ela quem limita --- a
\textbf{22,9\%} no SAS-3, onde a interface sobra quase inteira. A mesma
conta no SSD, contra as três gerações de PCIe$\times$4 (984,6, 1.969,2 e
3.938,5~MB/s por pista, Tabela~\ref{tab:interfaces_b}, vezes quatro pistas):
\textbf{373,3\%} no PCIe 3.0, \textbf{186,6\%} no PCIe 4.0, e só no PCIe
5.0 --- a geração que este trabalho efetivamente adotou --- a mídia se
aproxima do teto (93,3\%, já publicado). O gargalo não é uma propriedade do
disco ou do SSD; é uma propriedade do par dispositivo-interface, e o mesmo
disco, ou o mesmo SSD, pode estar de qualquer lado dessa fronteira
dependendo só de qual geração o Gerente de Armazenamento herdou do hardware
já instalado. É por isso que um SATA 2.0/SAS-1 de 2004 emparelhado com o
disco moderno (91,7\% de utilização) aperta a interface quase tanto quanto o
PCIe 5.0 de 2019 emparelhado com o SSD moderno (93,3\%, Tabela
\ref{tab:interfaces_a}) --- quinze anos de diferença entre as duas gerações
quase não aparecem no aperto que cada uma impõe à sua mídia.

\paragraph{O ``vice-versa'' do enunciado desta subseção não está nas
gerações de uma mesma família --- está na troca de camada.}
Até aqui, interface e mídia trocam de papel de gargalo sem que a ordem de
grandeza da latência mude: são todas interfaces locais, de barramento,
cuja sobrecarga de protocolo se mede em micro ou nanossegundos. Sair do
barramento local para uma rede muda a escala inteira.
\cite{silberschatz2020} é explícito: ``armazenamento em nuvem tem uma
latência muito alta, de dezenas a centenas de milissegundos, se os dados
não estiverem colocados junto ao banco de dados, e por isso não é ideal
como armazenamento subjacente para bancos de dados'' (p.~563). Já a
extremidade baixa dessa faixa --- dez milissegundos --- é 2,5 vezes o
$t_S$ de 4~ms que a subseção~\ref{sec:custoio} usa para o disco magnético
(\cite{silberschatz2020}, p.~692--693); a extremidade alta, algumas
centenas de milissegundos, passa de 50 vezes esse mesmo $t_S$. Uma mídia
perfeitamente comum, do outro lado de
uma chamada de API, fica encoberta por uma interface de rede cuja latência
sozinha já supera o pior caso de acesso aleatório de qualquer dispositivo
físico que este trabalho tabulou.

\cite{elmasri2016} descreve três arquiteturas de rede que evitam justamente
essa armadilha, mantendo os dados fisicamente próximos em vez de ``na
nuvem'': a rede de área de armazenamento (SAN), em que discos remotos
aparecem para o servidor como se fossem locais, tipicamente sobre Fibre
Channel (p.~588--589); o armazenamento em anexo à rede (NAS), que troca a
aparência de disco local pela de sistema de arquivos de rede sobre NFS ou
CIFS (p.~589--590); e o iSCSI, que encapsula os mesmos comandos SCSI dentro
de pacotes IP, trocando o cabeamento dedicado do Fibre Channel por Ethernet
já existente (p.~590--591). Já na mesma página da citação sobre a nuvem,
\cite{silberschatz2020} registra que o Fibre Channel sustenta de 1,6 a
12~GB/s dependendo da versão, e que a InfiniBand ``provê comunicação de
rede de baixíssima latência e alta banda'' (p.~562--563) --- sem publicar o
número, que a Tabela~\ref{tab:interfaces_b} deste trabalho fornece: de
5~$\mu$s (SDR) a menos de 0,6~$\mu$s (HDR) (\cite{ibta_roadmap}). Isso fica
\textbf{abaixo} do próprio $t_S$ de um SSD (20 a 90~$\mu$s,
\cite{silberschatz2020}, p.~693, já usado na subseção~\ref{sec:custoio}) em
qualquer combinação das duas faixas --- de pouco mais de quatro vezes menor
(SDR contra o $t_S$ mais baixo) a mais de cem vezes menor (HDR contra o
mais alto) --- ou seja, numa rede InfiniBand bem
dimensionada a interface não é o gargalo em nenhum dos dois sentidos: ela
soma menos latência do que a própria mídia, local, já custa sozinha. É o
``vice-versa'' que o enunciado desta seção pedia: existe interface de rede
cuja latência ultrapassa em muito a de qualquer mídia física deste
trabalho, e existe interface de rede cuja latência fica abaixo dela --- e a
diferença entre as duas não é o tipo de mídia do outro lado, é qual dessas
arquiteturas o Gerente de Armazenamento escolheu.

\paragraph{Isso muda o que ``interface'' significa quando a mídia sai do
barramento local.}
Nas subseções anteriores, interface era um número de banda fixo, publicado
por geração (Tabela~\ref{tab:interfaces_b}) --- e, como \S\ref{sec:interfaces}
já registra, das 31 interfaces catalogadas por este trabalho só a InfiniBand
publica latência como especificação normativa; para as demais, incluindo
Fibre Channel e iSCSI, nenhuma das duas bibliografias nem os \textit{datasheets}
consultados publicam esse número. Quando a mídia sai do barramento local
para uma rede, interface deixa de ser só banda e passa a ser também uma
escolha de topologia --- SAN, NAS, iSCSI, nuvem --- cuja latência varia por
até quatro ordens de grandeza entre as opções que os dois livros descrevem.
Um Gerente de Armazenamento que decide mover uma relação do disco local
para armazenamento em rede está escolhendo, na prática, em qual desses dois
regimes ele vai operar: um em que a interface segue sendo irrelevante para
a latência --- o caso InfiniBand ---, ou um em que ela passa a dominar a
latência total por uma a duas ordens de grandeza sobre a própria mídia --- o
caso nuvem sem colocation, que \cite{silberschatz2020} recomenda evitar como
armazenamento primário exatamente por essa razão.
```

**Aponta para:** Tabelas `tab:atual_b`, `tab:interfaces_a` e `tab:interfaces_b`;
os parágrafos já publicados de § Fundamentos 3.2/3.3 (que esta subseção
generaliza em vez de repetir); a subseção 4.2 (calibração de $t_S$) e o
parágrafo já publicado sobre "das 31 interfaces, só a InfiniBand publica
latência" (§ Interfaces, \cite{ibta_roadmap}).

**Não escrevi, de propósito:** o mecanismo interno do FCoE (Elmasri, p.~591,
já resumido nas fontes de produto anteriores só de passagem) e o *automated
storage tiering*/*object-based storage* que fecham a seção 16.11 do Elmasri
(p.~591 em diante) --- nenhum dos dois amarra a número de tabela nenhum
deste trabalho, e a subseção já usa SAN/NAS/iSCSI só como o contraponto
qualitativo à nuvem, não como um catálogo de arquiteturas de rede.

**Pendências que restaram**

1. `\ref{sec:custoio}` (para a subseção 4.2) segue o mesmo padrão já
   registrado como pendência na 4.2 e na 4.4 (`sec:pagina`, `sec:writeamp`):
   nenhum desses rótulos existe ainda no `main.tex`. As três referências
   cruzadas precisam de `\label{}` adicionados nas subseções 4.1--4.3 na
   hora da transcrição, ou precisam ser trocadas por menção textual.
2. Os 4~ms de $t_S$ do HDD e os 20--90~$\mu$s do SSD, usados aqui como
   régua de comparação para a latência da nuvem, são a mesma calibração de
   2018 do livro já registrada como pendência na subseção 4.2 (não são
   medidos dos dispositivos de 2026 da Tabela 1) --- reaproveito o número,
   não repito a pendência, mas ela se propaga para esta subseção também.
   Decidi que reaproveitar faz sentido aqui, e não é só preguiça de não ter
   o número certo, por dois motivos: primeiro, o argumento do parágrafo é de
   ordem de grandeza (ms de rede contra $\mu$s/ms de mídia local), e a
   distância física entre busca mecânica e leitura de NAND não mudou de
   ordem de grandeza entre 2018 e 2026 --- um disco magnético continua
   limitado pela rotação do prato, um SSD continua limitado pelo tempo de
   leitura da NAND; segundo, nenhuma tabela de 2026 deste trabalho publica
   $t_S$ para contradizer o livro (é lacuna, não conflito), então a
   armadilha 1 --- tabela vence o livro quando os dois discordam --- não se
   aplica: não há dado de tabela para vencer.
3. Não encontrei, em nenhuma das duas bibliografias, um número de latência
   publicado para iSCSI ou Fibre Channel isoladamente (só a banda do FC, e
   nenhum número para iSCSI) --- por isso o argumento do último parágrafo
   compara só os dois extremos (InfiniBand e nuvem) e descreve SAN/NAS/iSCSI
   apenas qualitativamente, sem tentar posicioná-los numericamente entre os
   dois extremos. Fica registrado como lacuna, não preenchido por
   estimativa.

---

## 4.6 Onde fita e mídia óptica ainda cabem

**Números usados e de onde vieram**

| Afirmação | Conta / fonte |
|---|---|
| Tape/óptico já publicados: acesso 1.000–8.000× mais lento que o disco; ponto de equilíbrio de custo em 12 cartuchos/360 TB; retenção legal e "physicamente desconectada" | já publicado, `main.tex`, `\subsection{Mídias ópticas e fita magnética}` — **não repito aqui** |
| Disco adotado: 30 TB, 275 MB/s (razão preço/KB); RAID rebuild do mesmo disco leva 30,3 h | já publicado, `main.tex` § RAID, Tabela `tab:atual_b` |
| Fita adotada: LTO-10, 30 TB nativo, 400 MB/s (não segregado leitura/escrita) | já publicado, `main.tex`, Tabela `tab:atual_a`/`tab:atual_b` |
| Restauração de um *dump* de 30 TB a partir de fita LTO-10, a 400 MB/s | 20,8 horas — cálculo próprio desta subseção |
| "Stable storage": réplica em múltiplas mídias não-voláteis, falhas independentes | Silberschatz, p. 804 |
| "Offline, or archival, stable storage may consist of multiple tape copies of data stored in physically secure locations" | Silberschatz, p. 829 (resumo Cap. 17) e p. 949 (resumo Cap. 19, quase idêntico) |
| Procedimento de *dump* (19.6): copiar todo o banco para *stable storage* periodicamente, tipicamente fita; recuperação de perda de armazenamento não-volátil usa o *dump* mais recente + log | Silberschatz, p. 930 |
| "Archival dump" (termo) | Silberschatz, p. 931 |
| WORM: mídia gravável uma vez, não regravável | já publicado, `main.tex` (cita Silberschatz p. 561 e, nesta subseção, Elmasri p. 544) |
| Qualstar Q80 (biblioteca adotada), fonte não declara nº de drives simultâneos | já publicado, `main.tex`, nota § da Tabela `tab:atual_a` |

```latex
\subsection{Onde fita e mídia óptica ainda cabem}

A Seção~\ref{sec:tabela} já respondeu a pergunta de \emph{custo} de
arquivamento --- a fita compensa o disco a partir de 360~TB --- e a
Seção~\ref{sec:fundamentos} já respondeu a pergunta de \emph{acesso} --- de mil
a oito mil vezes mais lenta, o que a exclui de qualquer papel que dependa de
latência. Falta responder a pergunta que o Gerente de Armazenamento faz por
último, não por primeiro: quando o disco já falhou por completo --- não um
membro do RAID, o RAID inteiro --- o que garante que os dados voltam, e quanto
tempo isso leva?

\paragraph{RAID e fita resolvem falhas de naturezas diferentes, e o livro
separa os dois casos por nome.} \cite{silberschatz2020} distingue armazenamento
não-volátil, que ``sobrevive a \textit{crashes} do sistema''
mas pode ser perdido por falhas como pane de disco, de armazenamento
\textit{estável}, cuja perda é ``teoricamente impossível'', aproximada ao
``replicar a informação em várias mídias de armazenamento não-volátil ---
geralmente disco --- com modos de falha independentes'' (p.~804). O RAID já
tratado na Seção~\ref{sec:fundamentos} é essa aproximação para o caso online:
protege contra a falha de um dispositivo, não contra a perda simultânea do
arranjo inteiro --- incêndio, inundação, ou um sequestro de dados que criptografa
todo volume montado. Para esse caso, o livro é explícito: ``armazenamento
estável \textit{off-line}, ou de arquivo, pode consistir de múltiplas cópias em
fita guardadas em locais fisicamente seguros'' --- a mesma frase aparece, quase
idêntica, no resumo de dois capítulos diferentes (p.~829 e p.~949). É a
propriedade que nenhuma mídia permanentemente conectada tem, já apontada pela
Seção~\ref{sec:fundamentos}: o argumento aqui é técnico, não só físico --- é
o próprio livro que classifica a fita retirada do drive como uma categoria
distinta de armazenamento, ao lado de volátil e não-volátil, não como uma
variação mais lenta do disco.

\paragraph{O mecanismo que usa essa fita tem nome e procedimento no livro: o
\textit{dump}.} A Seção 19.6 de \cite{silberschatz2020} descreve o
procedimento para o caso em que o próprio armazenamento não-volátil se perde:
copiar periodicamente o conteúdo inteiro do banco para armazenamento estável
--- ``para uma ou mais fitas magnéticas'' ---, de modo que, se blocos físicos
se perderem, o sistema restaure a partir da cópia mais recente e reaplique o
log a partir dali (p.~930); a cópia resultante é chamada \textit{archival
dump} (p.~931). Não é um sinônimo elegante para \textit{backup}: é o
procedimento específico que dá conteúdo à definição de armazenamento estável
do parágrafo anterior, e é a fita, não o disco, quem o recebe.

\paragraph{Quanto tempo esse \textit{dump} leva para voltar --- com os números
que este próprio trabalho já publicou.} A Seção~\ref{sec:fundamentos} calcula
que reconstruir um disco de 30~TB dentro de um RAID, a 275~MB/s
(Tabela~\ref{tab:atual_b}), leva 30,3~horas. Restaurar o mesmo volume a partir
de um \textit{archival dump} em fita LTO-10, na banda de 400~MB/s que a mesma
Tabela~\ref{tab:atual_b} publica para essa linha, leva \textbf{20,8~horas} ---
mais rápido, não mais lento, que a reconstrução do RAID. É um resultado que
contraria a intuição que a própria Seção~\ref{sec:fundamentos} constrói ao
comparar tempo de \emph{acesso} (onde a fita perde por três ou quatro ordens
de grandeza): a restauração de um \textit{dump} inteiro é leitura sequencial
do início ao fim, o regime em que a fita nunca foi ruim --- só o acesso
aleatório é que a exclui do caminho online. A biblioteca Qualstar Q80 adotada
na Tabela~\ref{tab:atual_a} poderia encurtar ainda mais esse tempo lendo
vários cartuchos em paralelo, mas a fonte não declara quantos drives a
acompanham (nota~$\S$ da mesma tabela), e este trabalho não estima esse
número.

\paragraph{Retenção legal ganha, com o \textit{dump} e o WORM juntos, uma
segunda camada que a Seção~\ref{sec:fundamentos} não precisou nomear.} Aquela
seção já cita \cite{silberschatz2020} sobre dado de arquivo guardado
``frequentemente por razões legais'' (p.~561) e sobre a mídia desconectada
escapar de falha de \textit{software}, erro de operação e ataque. Falta uma
distinção: desconexão física impede acesso remoto, mas não impede que a
própria mídia seja regravada enquanto estiver montada. É aí que entra o WORM
--- \cite{elmasri2016} descreve CD-R e DVD-R/DVD+R como mídia ``\textit{write-once,
read-many}'', que permite escrever uma vez e ler qualquer número de vezes
``sem possibilidade de apagar'' (p.~544). A imutabilidade do WORM é imposta
pelo hardware da mídia, não por permissão de sistema operacional ou de SGBD:
nem um administrador comprometido, nem um \textit{ransomware} com acesso de
escrita ao volume montado, conseguem alterar um bloco já gravado --- o disco e
o SSD desta tabela não oferecem essa garantia em nenhuma circunstância,
porque toda célula de ambos é regravável por definição. É essa combinação ---
cópia fisicamente separada, mais mídia que se recusa a ser sobrescrita mesmo
se atacada --- que retenção legal, no sentido estrito de preservar um registro
contra alteração posterior, pede; nenhuma das outras cinco linhas da
Tabela~\ref{tab:atual_a} oferece as duas propriedades ao mesmo tempo.
```

**Aponta para:** § Fundamentos (subseção "Mídias ópticas e fita magnética",
que esta subseção não repete) e § RAID (as 30,3~horas de reconstrução, usadas
aqui como régua de comparação); Tabelas `tab:atual_a` e `tab:atual_b`.

**Não escrevi, de propósito:** o procedimento completo de \textit{fuzzy dump}
que \cite{silberschatz2020} descreve logo depois do procedimento básico de
\textit{dump} (permite transações ativas durante a cópia) --- é uma variação
de engenharia do mesmo mecanismo, sem outro número de tabela para amarrar; e
o funcionamento interno do \textit{Optical Disc Archive} da Sony ou de
formatos WORM concorrentes --- a subseção já publicada em § Fundamentos cobre
a saída de mercado desse produto, e repetir aqui não acrescentaria número
novo.

**Pendências que restaram**

1. `\ref{sec:impacto}` é citado várias vezes no `main.tex` **já existente**
   (antes desta etapa), inclusive na própria Seção "Análise das tabelas", mas
   `\section{Impacto no Gerente de Armazenamento do SBD}` (linha 440) não tem
   `\label{sec:impacto}` --- ou seja, toda referência cruzada a esta seção no
   documento atual já compila como "??". Não é uma pendência que eu introduzi
   nesta etapa, mas encontrei-a ao conferir os rótulos, e ela precisa entrar
   na mesma limpeza de `\label{}` da transcrição (junto com `sec:pagina`,
   `sec:writeamp`, `sec:custoio`, que são as que eu mesmo criei como referência
   nesta etapa).
2. A comparação de 20,8~h (fita) contra 30,3~h (RAID) usa a banda de leitura
   publicada da fita (400~MB/s) como se fosse sustentada do início ao fim de
   um cartucho inteiro --- o \textit{datasheet} da LTO-10 não teria como
   confirmar isso para 30~TB contínuos, e a nota \textsuperscript{d} da
   Tabela~\ref{tab:atual_b} já registra que a banda da fita não vem segregada
   por leitura/escrita. Tratei a banda publicada como teto, não como medição
   de restauração completa --- deixo isso explícito para você decidir se
   precisa de mais ressalva no texto.
3. Não verifiquei se o procedimento de \textit{dump}/\textit{archival dump}
   do Silberschatz é o que algum SGBD real chama de \texttt{pg\_basebackup},
   RMAN ou equivalente --- fica no nível de conceito do livro, sem nomear
   produto, pela mesma razão da armadilha 2 das subseções anteriores.
4. A frase sobre administrador comprometido e \textit{ransomware} não
   \textit{resistirem} ao WORM é raciocínio meu, não afirmação de nenhum dos
   dois livros --- decorre direto da definição de mídia gravável uma única
   vez (p.~544), mas nenhuma fonte deste trabalho menciona ataque ou
   administrador malicioso nesse contexto. Deixei o raciocínio no corpo do
   texto porque me pareceu uma consequência lógica direta da definição, não
   uma afirmação nova sem lastro --- mas quero seu aval para essa forma de
   argumentar (fato citado + inferência lógica minha, explícita) continuar
   sendo aceitável no relatório, ou se prefere que eu marque esse tipo de
   frase de outra forma.

---

## Decisões tomadas por mim sobre as 5 pendências de estilo/citação (08/09)

Daniel pediu para eu decidir e documentar de forma direta, sem levar de volta
para aprovação item a item.

1. **4.1 — discrepância 128×4.096B ≠ 256KB no bloco de apagamento.** Virou
   nota de rodapé no `\subsection` acima. É um fato interno ao livro, curto
   de explicar, e mostra leitura crítica da fonte sem desviar a prosa
   principal.
2. **4.3 — teto de 64×–256× de *write amplification* como ordem de
   grandeza.** Mantido como está. O texto já é explícito que é derivado da
   geometria do livro, não medição do SSD real; não há nada a esconder aí.
3. **4.3 — *write amplification* e TRIM sem tradução.** Mantido. É o mesmo
   padrão já usado no resto do trabalho para *buffer pool*/*checkpoint*;
   inconsistente seria traduzir só esses dois.
4. **4.4 — Exercício 12.1 como ponto de partida de análise própria.**
   Mantido como está, com a ressalva já explícita no texto ("apresentado
   como exercício, não como recomendação").
5. **4.6 — inferência sobre WORM/ransomware/administrador comprometido.**
   Mantida, com o mesmo padrão de disclosure já usado em "cálculo próprio"
   nas subseções anteriores: fato citado + raciocínio meu, marcado como tal.

**Nenhuma das cinco entrou no `postmortem.md`** — são decisões editoriais
(o que manter, como apresentar), não erros factuais ou de sourcing que a IA
tenha cometido e corrigido. O critério do `postmortem.md` §4 é este segundo
caso, e nenhuma das cinco se encaixa nele.
