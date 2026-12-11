# Etapa 6 — Molduras do documento

> Rascunho. **Nada entra no `relatorio/main.tex` antes do aceite do Daniel.**
>
> Ordem de escrita, imposta pelo prompt de abertura: (1) Metodologia e
> delimitações, (2) Considerações e dúvidas em aberto, (3) Conclusão,
> (4) Introdução, (5) Resumo. Não é a ordem do documento.

---

## Item 1 — Metodologia e delimitações (§1.1)

**Conferido antes de escrever qualquer coisa nova**, como o prompt de
abertura pediu.

### O que já está lá

`main.tex`, linhas 110–185 (`\subsection{Metodologia e delimitações}`,
`sec:metodologia`). Cobre, cada uma em um `\paragraph`: origem dos dados
(0.9's critério de fonte primária embutido, sem citar o número da decisão),
moeda/mercado/data (0.1, 0.4), unidades (0.3), largura de banda (0.5), preço
por kilobyte (0.6, remete a §sec:calculo_preco), tempo de acesso (0.7),
comparação com 2014 (0.10, 0.11) e delimitações em itemize.

Isto é, a seção já consolida as decisões 0.1, 0.3, 0.4, 0.5, 0.6, 0.7, 0.10 e
0.11. Faltam **0.2** (mecânica do cálculo, mas essa mora em
§sec:calculo_preco, e §1.1 só remete para lá — mesmo padrão que 0.6 já usa),
**0.8** (coluna "camada" da Tabela 2), **0.9** (venda praticada, sub-regra de
disponibilidade), **0.12** (viés do melhor caso) e **0.13–0.17** (método da
Tabela 2).

### A pergunta do prompt: 0.13–0.17 merecem linha aqui também?

`DECISOES.md` (linhas 6–8) declara que as decisões "são consolidadas na
Seção *Metodologia e delimitações* do `relatorio/main.tex`, que é o **lugar
único** delas no relatório." Lido ao pé da letra, isso cobriria as 17.

Mas o que já está transcrito não segue essa letra à risca — e por um motivo
que se sustenta sozinho: **decisão que já tem seção própria, dedicada e mais
extensa, não repete resumo em §1.1.** É o padrão que already existe para a
Tabela 1:

- **0.2** (regra do melhor caso) não tem parágrafo em §1.1 — está inteira em
  §sec:calculo_preco, com o "Preço por kilobyte" de §1.1 apenas remetendo
  para lá numa frase.
- **0.9** (venda praticada, sub-regra de disponibilidade) também não tem
  parágrafo em §1.1 — vira nota `c` da Tabela~\ref{tab:atual_b} ("A razão usa
  o menor preço **com estoque**...").
- **0.12** (viés do melhor caso) está em §sec:analise_tabelas ("Vale notar
  que a regra de cálculo adotada trabalha *contra* esta conclusão...").

Ou seja: §1.1 hoje consolida as convenções **transversais**, que valem para
a leitura de mais de uma tabela ou que um leitor precisa ter em mente antes
de entrar em qualquer uma delas (moeda, unidade, o que é banda, o que é
tempo de acesso). As convenções que são **mecânica de uma única coluna, de
uma única tabela**, ficam onde a tabela as usa — em nota de rodapé ou na
subseção de análise correspondente.

Aplicando o mesmo critério às cinco da Tabela 2:

| Decisão | Transversal ou mecânica de coluna única? | Onde já está |
|---|---|---|
| 0.13 (sinalização × pós-codificação) | **Transversal** — é o mesmo tipo de escolha que 0.5 (pico × sustentado): decide o que uma coluna de taxa *significa* antes do leitor ver qualquer número, e sem ela o leitor não sabe por que a tabela tem duas colunas de taxa em vez de uma | Nota `a` da Tabela~\ref{tab:interfaces_b} + §Observações, "Por que duas colunas de taxa" |
| 0.14 (portabilidade = hot-plug + conector externo) | **Transversal** — mesmo papel que 0.6 (leitor como custo fixo): declara como uma coluna inteira foi *derivada*, não coletada, antes do leitor usar a coluna | Nota da Tabela~\ref{tab:interfaces_a} ("Portabilidade é derivada, não coletada...") |
| 0.17 (taxa por pista, não por enlace) | **Transversal** — decide a unidade de medida de uma coluna inteira, como 0.3 decide a unidade de capacidade | Nota `c` da Tabela~\ref{tab:interfaces_b} (implícita: "por pista" nas células de PCIe/InfiniBand) |
| 0.15 (granularidade: uma revisão, uma linha) | **Mecânica de construção da tabela** — decide quantas *linhas* existem, não o que uma célula significa. Paralelo exato de 0.2/§sec:criterios: "cada linha da tabela corresponde a uma família..." | Já tem prosa própria na abertura de §sec:interfaces ("As 31 linhas seguem... com uma linha por revisão de especificação") |
| 0.16 (camada dupla não se estende a tunelamento) | **Mecânica de uma única coluna já explicada por extenso** — a coluna *camada* em si é decisão 0.8, que também não está em §1.1 | §Observações, "Sete das 31 linhas não são interfaces" (o caso do NL-SAS ilustra a regra) |

**Recomendação: sim para 0.13, 0.14 e 0.17 — uma frase cada, num parágrafo
novo em §1.1; não para 0.15 e 0.16**, que ficam só em §sec:interfaces, pelo
mesmo motivo que 0.2 e 0.9 já não estão em §1.1.

Isso também resolve 0.8 e 0.12 pelo mesmo raciocínio: **0.8** (coluna
"camada") é estrutural à Tabela 2 (decide o que a tabela lista, não o que
uma célula significa) — fica só em §sec:interfaces, como 0.15. **0.12**
(viés do melhor caso) já é redundante com o texto de §sec:analise_tabelas —
fica só lá, como 0.9.

### Texto proposto (parágrafo novo, após "Tempo de acesso" e antes de
"Comparação com os valores de 2014")

```latex
\paragraph{Convenções específicas da Tabela de interfaces.}
A Seção~\ref{sec:interfaces} soma três convenções que a Tabela 16.1
atualizada não precisa. Toda taxa é publicada em duas colunas --- sinalização
e pós-codificação, com a codificação de linha declarada ao lado ---, porque
publicar uma só delas confundiria o fator 8 entre bit e byte com o custo do
código de linha, e as duas fontes de erro não se distinguem depois de
misturadas. Portabilidade é derivada de dois fatos de norma --- troca a
quente prevista e conector externo previsto ---, e não de impressão de
mercado sobre onde o produto costuma ser instalado. E onde o próprio padrão
especifica taxa por pista --- PCIe e InfiniBand ---, publica-se o valor por
pista: a largura de enlace usual é configuração, não propriedade da norma, e
misturá-la à taxa quebraria a comparação com as interfaces cuja taxa não é
por pista.
```

Reaproveita quase palavra por palavra o que já está nas notas e em
Observações — não introduz decisão nova nem cálculo novo, só resume as três
que se qualificam como transversais.

**O que precisa da sua decisão:** confirmar a leitura acima — três das cinco
(0.13, 0.14, 0.17) ganham a frase em §1.1; 0.8, 0.12, 0.15 e 0.16 continuam
só em §sec:interfaces / §sec:calculo_preco / §sec:analise_tabelas, pelo
precedente que 0.2 e 0.9 já estabeleceram para a Tabela 1. Se preferir as
cinco (ou as sete, incluindo 0.8 e 0.12) consolidadas, é só dizer — o texto
acima cresce em três frases, não em estrutura nova.

**Página:** o parágrafo acima soma cerca de 10 linhas de manuscrito, bem
abaixo de meia página compilada.

Nenhuma citação nova, nenhum número novo — só resumo do que as tabelas já
declaram.

**Decisão do Daniel (08/09):** aceita a leitura recomendada. Só 0.13, 0.14 e
0.17 ganham a frase em §1.1; 0.8, 0.12, 0.15 e 0.16 continuam só onde já
estão. Parágrafo acima pronto para transcrição, sem alteração.

---

## Item 2 — Considerações e dúvidas em aberto

**Conferido antes de escrever qualquer coisa nova.**

### O que já está lá

`main.tex`, `\section{Considerações e dúvidas em aberto}` (`sec:consideracoes`,
linhas ~1777–1862). Quatro blocos:

1. Um valor implausível na tabela original — o `1,2 PB/s` do *Tape jukebox*
   (achado nº 6 da Etapa 1).
2. Um erro de unidade em Silberschatz — SATA 3.0 em "gigabytes" onde a norma
   diz gigabits, p.~562 (achado nº 1 da Etapa 3).
3. Uma equivalência equivocada em Elmasri — "SATA is now called NL-SAS",
   p.~551 (achado da Etapa 5).
4. A tabela original mistura critérios de precificação — fita, óptico e
   biblioteca precificados como sistema, não mídia (decisão 0.11); inclui a
   identificação do Sun SL8500 na linha de biblioteca (achado nº 4 da
   Etapa 3, "100,000 slots" e 2,1 exabytes, p.~556).
5. Dúvidas que permaneceram em aberto — três lacunas (drives do Qualstar Q80,
   slots da porta de E/S, preço do SDCZ890 de 256 GB).

### Conferência contra os blocos "Achados" do `ROADMAP.md`

**Achados da Etapa 1 (itens 0 a 7):** todos os oito têm parágrafo em algum
lugar do relatório — mas nem todos em `sec:consideracoes`, porque nem todos
são "erro de livro" ou "dúvida aberta": a maioria é resultado de tabela
(achados 0, 1, 2, 3, 5, 7 estão em `sec:analise_tabelas`; o 4 está lá e
repetido em `sec:fundamentos`/RAID). Só o achado 6 (`1,2 PB/s`) é da
natureza de "Considerações", e já está. **Nenhuma lacuna.**

**Achados da Etapa 3 (itens 1 a 5):** quatro têm parágrafo — 1 (erro do
SATA), 4 (identificação do SL8500, dentro do bloco de mistura de critérios)
e 5 (recorte de sete/cinco interfaces do §12.2, já em `sec:interfaces` §
Observações, "Sete das 31 linhas não são interfaces"). **O achado 3**
(legenda errada da coluna *Publicado* da Tabela~\ref{tab:fc_geracoes}) também
está — é a própria legenda da tabela, corrigida na transcrição da Etapa 3
("A coluna \textit{publicado} é o \textit{throughput} \textbf{por sentido}
...").

**O achado 2 falta.** Texto do `ROADMAP.md`: "O teto de Fibre Channel do
livro (12 GB/s) é o 128GFC, que são quatro pistas de 32GFC --- agregação de
enlace, não geração mais rápida. Confirmado no *speedmap* da FCIA." O
`main.tex` cita o número do livro sem essa ressalva --- linha 822, dentro de
`\subsection{Latência da interface e latência da mídia}`: "\cite{silberschatz2020}
registra que o Fibre Channel sustenta de 1,6 a 12 GB/s dependendo da
versão" --- citação simples, sem nota crítica. A verificação contra o
*speedmap* já foi feita na Etapa 3 (é onde o achado nasceu); não há número
novo para calcular aqui, só transcrever o achado que ficou de fora.

Isto é exatamente o padrão dos outros três parágrafos desta seção: o grupo
já tinha a leitura crítica pronta, só não chegou ao `main.tex`. Proponho um
quarto parágrafo, no mesmo formato, logo depois do parágrafo do erro de
unidade do SATA (mesma fonte, mesma vizinhança de página no livro):

```latex
\paragraph{Uma faixa fácil de generalizar além do que ela mede.}
Na mesma passagem em que descreve o Fibre Channel, \cite{silberschatz2020}
registra que a interface ``sustenta de 1,6 a 12 GB/s dependendo da versão''
(p.~562--563). O teto de 12~GB/s só existe como \textbf{128GFC}, agregação de
quatro pistas de 32GFC --- confirmado contra o \textit{speedmap} oficial da
FCIA \cite{fcia_speedmap} --- e não como uma geração de pista única mais
rápida que as demais. É a mesma distinção que a
Tabela~\ref{tab:fc_geracoes} deste trabalho preserva ao restringir-se às seis
gerações de pista única (\S\ref{sec:interfaces}): lida sem essa ressalva, a
frase do livro convida à mesma confusão entre taxa por pista e taxa agregada
que a nota da coluna \textit{publicado} daquela mesma tabela já precisou
desfazer.
```

Reaproveita `\cite{fcia_speedmap}`, já citado no `ref.bib` (usado na nota da
Tabela~\ref{tab:fc_geracoes} e no Apêndice A). Nenhuma referência nova.

**O que precisa da sua decisão:** aceitar este quarto parágrafo (ou preferir
outra redação/posição). Ele muda a seção de "três erros de livro" para
"quatro", e o texto do parágrafo introdutório da seção não precisa mudar,
porque não há frase de contagem ("dois erros", "três") a atualizar --- a
seção já lista os achados em sequência, sem numerá-los por extenso.

**Página:** cerca de 8 linhas de manuscrito, bem abaixo de um quarto de
página compilada.

**Decisão do Daniel (08/09):** aceito como está.

---

## Item 3 — Conclusão

A única das cinco que falta escrever do zero. Junta cinco fios que já
atravessam o relatório --- nenhum número novo, só a soma do que as tabelas e
seções já publicaram, com aponta-mento explícito para onde cada afirmação
mora.

| Fio | Onde já está publicado |
|---|---|
| RAM que não caiu em termos reais | Tabela~`tab:variacao`, §sec:analise_tabelas; §sec:fundamentos ("A anomalia está no topo da escada"); §sec:impacto, subseção *Buffer manager* |
| Inversão do gargalo disco×SSD | §sec:fundamentos ("No disco, a interface não é o gargalo" / "No SSD, a interface passou a ser o gargalo"); §sec:impacto, subseção *Latência da interface e latência da mídia* |
| Latência do disco parada × tempo de varredura triplicado | §sec:fundamentos (Disco magnético); §sec:analise_tabelas; §sec:fundamentos (RAID, efeito no MTTF) |
| Ponto de equilíbrio da fita | §sec:calculo_preco; §sec:fundamentos (Mídias ópticas e fita); §sec:analise_tabelas; §sec:impacto (RAID × fita resolvem falhas diferentes; retenção legal com WORM) |
| Camada/portabilidade/alcance nas interfaces (Etapa 5) | §sec:interfaces, `\subsection{Análise}` (as três decisões independentes do comitê de normalização); §sec:impacto (InfiniBand × nuvem sem colocation) |

Texto proposto:

```latex
\section{Conclusão}
\label{sec:conclusao}

Doze anos separam a Tabela 16.1 original deste levantamento, e a hierarquia
de armazenamento que ela descreve não se moveu de um jeito só. É essa falta
de uniformidade --- não uma tendência única de queda de preço ou de ganho de
desempenho --- que este trabalho tem para entregar ao Gerente de
Armazenamento do SBD.

\paragraph{A memória parou de ser a resposta barata.}
Das quatro linhas em que a comparação com 2014 é legítima
(\S\ref{sec:metodologia}), três caíram de preço por gigabyte em termos reais
--- o SSD mais de três quartos --- e uma, a memória principal, subiu: 4,8\%
na leitura de classe servidor, 25,4\% na de consumo
(Tabela~\ref{tab:variacao}, \S\ref{sec:analise_tabelas}). É o oposto do que a
própria fonte deste trabalho afirma, na mesma página da tabela que atualiza.
A consequência já foi desenvolvida em \S\ref{sec:impacto}: aumentar o
\textit{buffer pool} deixou de ser a manobra barata para absorver pressão de
entrada e saída, e um Gerente de Armazenamento que só revisitar esse
dimensionamento quando a fatura de hardware chegar está, na prática,
escolhendo uma política de substituição por omissão.

\paragraph{O gargalo entre disco e SSD trocou de lado.}
No disco magnético adotado, a mídia ocupa 45,8\% da banda que o SATA 3.0
entrega depois da codificação de linha --- folga de mais do dobro; no SSD,
93,3\% do teto do PCIe 5.0$\times$4 --- quase saturado
(\S\ref{sec:fundamentos}, \S\ref{sec:impacto}). Repetida contra toda a
família de interfaces já existente para cada mídia, a mesma conta mostra que
o gargalo não é propriedade do dispositivo, e sim do par
dispositivo-interface (\S\ref{sec:impacto}): o mesmo disco fica de um lado
ou do outro dessa fronteira conforme a geração de barramento que o Gerente
de Armazenamento herdou do hardware já instalado. Trocar a interface de um
disco magnético não resolve nada; a mesma troca, num SSD, é exatamente o que
libera a geração seguinte de desempenho.

\paragraph{A latência do disco não andou; a janela de exposição do RAID,
sim.}
A latência rotacional do disco --- 4,16~ms --- é idêntica à de 2014, porque
a rotação de 7.200~rpm não mudou (\S\ref{sec:fundamentos}). O que cresceu
foi a capacidade, e com ela o tempo de percorrer o dispositivo inteiro: de
11,1 para até 31,2~horas, conforme o modelo (\S\ref{sec:analise_tabelas}).
Esse número não é curiosidade: é o tempo mínimo de reconstrução de um membro
de RAID, e a subseção de RAID (\S\ref{sec:fundamentos}) já mostrou o efeito
na fórmula clássica de tempo médio até perda de dados --- um terço do que o
exemplo do livro calcula, com o mesmo dispositivo e nada além da capacidade
maior. A escolha de nível de redundância e de reserva imediata deixou de ser
só decisão de custo; é decisão de por quanto tempo o arranjo fica exposto a
uma segunda falha.

\paragraph{A fita compensa a partir de um volume, não sempre.}
Tratando o leitor como custo fixo de entrada (\S\ref{sec:calculo_preco}), a
fita só fica mais barata que o disco magnético a partir de doze cartuchos,
ou 360~TB (\S\ref{sec:analise_tabelas}) --- e essa é a pergunta certa a
fazer, não ``fita ou disco'', que ignora seis ordens de grandeza de tempo de
acesso entre as duas (\S\ref{sec:fundamentos}). Onde a fita ganha não é
desempenho: é retenção que sobrevive à falha do próprio SBD, e a combinação
com WORM entrega uma garantia que nem o disco nem o SSD desta tabela
oferecem --- imutabilidade que nenhuma permissão de sistema revoga
(\S\ref{sec:impacto}). É, das seis subseções de \S\ref{sec:impacto}, a única
em que RAID e fita não competem: resolvem falhas de naturezas diferentes.

\paragraph{Nenhuma interface é melhor que outra fora do contexto que a
define.}
A comparação das 31 linhas das Tabelas~\ref{tab:interfaces_a} e
\ref{tab:interfaces_b} concluiu que elas não formam uma escala única de
``melhor para pior'': descrevem três decisões independentes de um comitê de
normalização --- em que camada a interface vive, quanto entrega por fio
depois da codificação de linha, e o que sacrifica em troca, alcance ou
portabilidade (\S\ref{sec:interfaces}). O SAS mantém portabilidade alta
mesmo depois de quadruplicar a sinalização porque perder hot-plug nunca foi
opção para o servidor que o define; a PCIe nunca precisou de conector
externo porque o slot que ela ocupa se assume desligável. Latência de
enlace, por sua vez, só é pequena onde foi projetada para ser --- a
InfiniBand --- e é exatamente aí que a interface deixa de pesar na decisão
entre disco local e armazenamento em rede (\S\ref{sec:impacto}): na nuvem
sem colocation, a mesma grandeza que em InfiniBand fica abaixo do próprio
tempo de acesso de um SSD passa a dominar a latência total por uma a duas
ordens de grandeza sobre a mídia. Comparar interfaces fora dessas perguntas
--- como o próprio enunciado convida a fazer ao listar HBA ao lado de USB
--- é comparar respostas a perguntas diferentes.

\paragraph{O que fica para o Gerente de Armazenamento.}
Os cinco pontos acima têm uma coisa em comum: cada um derruba uma suposição
que bastava em 2014 e que uma leitura rápida das tabelas de hoje ainda
sugeriria à primeira vista. Mais memória nem sempre é a resposta mais
barata; a mesma geração de interface pode sobrar de um lado da hierarquia e
faltar do outro; um disco maior não é só mais barato por gigabyte, é também
mais exposto durante a reconstrução; a fita mais barata por kilobyte da
tabela é a mais cara até um certo volume; e a interface ``melhor'' depende
de para que mercado ela foi desenhada, não de um único número de banda.
Nenhuma dessas cinco conclusões pede um dado novo --- todas já estavam nas
tabelas que este trabalho levantou; faltava só somá-las.
```

**Verificação de números contra o que já está publicado** (nenhum
recalculado, só conferido):

- 45,8\% / 93,3\% --- linhas 291, 344, 762–765, 776–784 do `main.tex`.
- 4,16 ms; 11,1→31,2 h (uso "até 31,2h" porque a Tabela 3 publica 275 MB/s
  no SKU de 30 TB, 30,3h, e 285 MB/s no de 32 TB, 31,2h --- ver nota da
  Tabela~`tab:atual_b` e erro nº 13 do postmortem; "até" cobre as duas sem
  inventar um terceiro número).
- "um terço" --- linha 427–429 (RAID, $1,65\times10^8$ h).
- "doze cartuchos, ou 360 TB" --- linha 1348–1349.
- "seis ordens de grandeza" --- linha 354 e 862.
- "quadruplicar a sinalização" (SAS 2004–2014) --- linha 1722.
- InfiniBand × nuvem, "uma a duas ordens de grandeza" --- linha 855–857.
- "quatro linhas... três caíram... uma subiu" --- Tabela~`tab:variacao`
  (linhas 1256–1259) e §sec:metodologia (linha 165–170, "válida para
  memória, SSD, pen drive e disco magnético").

**O que precisa da sua decisão:** aceitar o texto acima, ou pedir ajuste de
ênfase/redação/tamanho. Nenhuma citação bibliográfica nova, nenhuma tabela
nova, nenhum número calculado nesta etapa --- só síntese e referência
cruzada.

**Página:** ~700 palavras em 6 blocos (abertura + 5 `\paragraph`), densidade
comparável a `\subsection{Análise das tabelas}` (~1.100 palavras, 1,5–2
páginas) --- estimo cerca de 1 página compilada, um pouco menos.

**Decisão do Daniel (08/09):** aceito como está.

---

## Item 4 — Introdução

Escrita depois da Conclusão, como o prompt de abertura exige, para não
prometer o que a Conclusão ainda não tinha fechado. Apresenta o objeto de
estudo e as três discussões da `PROPOSTA.md`, sem adiantar resultado, e
sem repetir o que `\subsection{Metodologia e delimitações}` já cobre (moeda,
unidade, banda, tempo de acesso, comparação com 2014, delimitações) --- a
Introdução fala do **objeto** e da **estrutura** do relatório, não das
convenções de medição.

### Achado lateral: uma bibliografia indicada, não usada — decidido, fora do texto

`ROADMAP.md`, abertura da Etapa 3: "Garcia-Molina não está no repositório e
não foi citado em lugar nenhum. Quando o arquivo aparecer, o capítulo 13
entra." Isso nunca virou frase no `main.tex` --- busquei `Garcia-Molina` no
arquivo inteiro e não há ocorrência. A `PROPOSTA.md` lista três fontes
bibliográficas (Silberschatz, Elmasri, Garcia-Molina); o relatório só cita
duas. Propus uma nota de rodapé na descrição da Discussão 1 para tornar
isso explícito ao leitor; **Daniel decidiu deixar de fora do `main.tex`** —
a lacuna segue registrada só nos arquivos internos do repositório.

Texto proposto:

```latex
\section{Introdução}
\label{sec:introducao}

Um Sistema de Banco de Dados não escolhe onde guardar seus dados no vácuo:
aloca-os numa hierarquia de dispositivos físicos que \cite{silberschatz2020}
e \cite{elmasri2016} descrevem com vocabulários diferentes, mas ordenam pela
mesma lei --- o que é mais rápido custa mais e perde menos ao faltar
energia. Essa hierarquia, suas interfaces de conexão e o que as duas coisas
significam como parâmetro de decisão para o Gerente de Armazenamento do SBD
são o objeto deste trabalho.

O enunciado da disciplina organiza essa investigação em três discussões,
que este relatório aborda nesta ordem de exposição --- não na ordem em que
foram produzidas:

\begin{itemize}
\item \textbf{Discussão 1 --- Fundamentos dos sistemas de armazenamento
físico.} Revisita os capítulos de \cite{silberschatz2020} (12) e
\cite{elmasri2016} (16), apontando para os números que as Discussões 2 e 3
levantam, em vez de recitá-los.
\item \textbf{Discussão 2 --- Atualização da Tabela 16.1.} Substitui cada
linha da tabela original de \cite{elmasri2016} (p.~545) por um produto
comercialmente disponível hoje, com capacidade, tempo de acesso e preço
atuais, banda dividida entre leitura e escrita onde o fabricante segrega os
dois valores, e a razão preço por kilobyte exigida pelo enunciado.
\item \textbf{Discussão 3 --- Tabela comparativa de interfaces de conexão.}
Compara as interfaces listadas pelo enunciado --- de USB e SATA a Fibre
Channel e InfiniBand --- por serial ou paralela, latência, taxa máxima de
transferência, portabilidade, alcance e outros atributos que o grupo julgou
apropriados.
\end{itemize}

A ordem de exposição segue a ordem de dependência com que o trabalho foi
produzido, não a ordem das três discussões: as duas tabelas de dados
(Seções~\ref{sec:tabela} e \ref{sec:interfaces}) foram levantadas e
conferidas por sessão independente antes de qualquer texto de fundamentos
ser escrito, para que a Seção~\ref{sec:fundamentos} apontasse para números já
verificados em vez de recitar o livro. A Seção~\ref{sec:impacto} não é uma
quarta discussão --- é o eixo que amarra as outras três: o enunciado pede um
estudo sobre parâmetros para o Gerente de Armazenamento, não sobre hardware
isoladamente, e é essa seção que liga cada número das tabelas a uma decisão
concreta do SGBD.

Este relatório segue, portanto, a ordem: Fundamentos
(Seção~\ref{sec:fundamentos}), Impacto no Gerente de Armazenamento do SBD
(Seção~\ref{sec:impacto}), Atualização da Tabela 16.1
(Seção~\ref{sec:tabela}), Comparação entre interfaces de conexão
(Seção~\ref{sec:interfaces}), Conclusão (Seção~\ref{sec:conclusao}) e
Considerações e dúvidas em aberto (Seção~\ref{sec:consideracoes}), fechando
com o Post-Mortem exigido pelo enunciado (Seção~\ref{sec:postmortem}). As
convenções que sustentam as duas tabelas --- moeda, unidades, o que conta
como banda ou tempo de acesso --- estão reunidas de uma vez na próxima
subseção, para que o resto do texto não precise repeti-las.
```

**Conferência de fidelidade** contra `PROPOSTA.md`: as três discussões
citadas batem palavra a palavra com os títulos do enunciado (linhas 27–73);
a lista de atributos da Discussão 3 (serial/paralela, latência, taxa
máxima, portabilidade, distância) reproduz exatamente os cinco itens
mínimos do enunciado (linhas 49–56), mais "outros atributos" que o próprio
enunciado autoriza. Nenhum resultado antecipado --- as três discussões são
descritas pelo que pedem, não pelo que este trabalho encontrou.

**Decisão do Daniel (08/09):** texto aceito. A nota de rodapé sobre
Garcia-Molina **fica de fora** do `main.tex` --- a lacuna segue registrada
só nos arquivos internos (`ROADMAP.md`, `postmortem.md`), sem aparecer no
PDF entregue. Parágrafo da Discussão 1 no texto acima já ajustado (a frase
sobre o capítulo revisitado não perde nada com o corte, porque a nota era
aditiva, não parte da frase principal).

**Página:** ~370 palavras, bem mais curta que a Conclusão --- estimo entre
meia página e 3/4 de página compilada.

---

## Item 5 — Resumo

Último de todos, como o próprio `main.tex` já anota no lugar certo (linha
102–104: `\section*{Resumo}` seguido só de `% >>> Escrever por último.`).
Um parágrafo, como o `ROADMAP.md`/`README.md` fixam.

Diferente da Introdução, um Resumo **pode** antecipar resultado --- é
convenção do gênero (objetivo, método, achado principal, em um parágrafo) e
o `ROADMAP.md` não impõe a mesma restrição que impôs à Introdução. Por isso
este parágrafo cita os mesmos cinco fios da Conclusão, comprimidos, em vez
de só descrever o que foi feito.

Texto proposto:

```latex
\section*{Resumo}
\addcontentsline{toc}{section}{Resumo}

Este trabalho atualiza a Tabela 16.1 de \cite{elmasri2016} com dispositivos
de armazenamento comercialmente disponíveis em 2026, compara 31 interfaces
de conexão por camada, taxa, latência, portabilidade e alcance, e revisita
os fundamentos de armazenamento físico de \cite{silberschatz2020} e
\cite{elmasri2016} à luz desses números, com o objetivo de identificar
parâmetros para o Gerente de Armazenamento de um SBD. Doze anos depois da
tabela original, o preço por gigabyte caiu em três das quatro linhas
comparáveis --- o SSD mais de três quartos --- mas subiu, em termos reais,
na memória principal, contrariando a própria fonte que este trabalho
atualiza; a latência do disco magnético não mudou desde 2014, mas o tempo
para percorrê-lo por inteiro quase triplicou, com efeito direto sobre a
janela de reconstrução de arranjos redundantes; o gargalo entre mídia e
interface se inverteu entre disco e SSD; a fita magnética só compensa o
disco como meio de arquivamento a partir de um volume identificado; e as
interfaces de conexão, longe de formarem uma única escala de desempenho,
respondem a três decisões independentes de projeto --- camada, taxa e o
que se sacrifica em troca --- que só fazem sentido comparadas dentro do
mesmo contexto de mercado. O relatório fecha com as dúvidas que a coleta
deixou em aberto e com o Post-Mortem exigido pelo enunciado, registrando os
erros que a inteligência artificial produziu e como o grupo os corrigiu.
```

**Verificação:** as cinco afirmações centrais repetem, resumidas, os cinco
fios já aceitos na Conclusão (item 3 acima) --- nenhum número novo, nenhuma
citação nova. A frase de abertura ("atualiza... compara... revisita...")
espelha as três Discussões já descritas na Introdução (item 4), na mesma
ordem em que a `PROPOSTA.md` as lista, não na ordem de exposição do
relatório.

**O que precisa da sua decisão:** aceitar o texto, ou pedir ajuste de
tamanho/ênfase. É de fato um parágrafo só, ~230 palavras.

**Página:** ~230 palavras --- bem abaixo de meia página compilada, coerente
com "um parágrafo".

---

## Resumo de páginas por item, para fechar a etapa

| Item | Estimativa |
|---|---|
| 1. Metodologia — parágrafo novo (0.13/0.14/0.17) | < 1/2 página |
| 2. Considerações — quarto parágrafo (achado FC) | ~1/4 página |
| 3. Conclusão | ~1 página |
| 4. Introdução | ~1/2 a 3/4 página |
| 5. Resumo | < 1/2 página |
| **Total acrescentado** | **~2,5 a 3 páginas** |

Contagem oficial só sai da compilação real do Daniel, em português — mesma
ressalva das etapas anteriores (o `babel` em inglês, usado nas compilações
de sintaxe fora do repositório, muda quebra de linha e hifenização).

---

## Transcrição e compilação — 08/09

Os cinco itens, aceitos um a um, foram transcritos para o `relatorio/main.tex`
numa passagem só, nesta ordem: parágrafo em §1.1, quarto parágrafo em
Considerações, Conclusão inteira, prosa da Introdução (sem a nota do
Garcia-Molina, recusada), parágrafo do Resumo.

**Compilação de sintaxe:** `tectonic relatorio/main.tex`, direto no
repositório --- pela primeira vez desde a Etapa 4, o bloqueio de rede para
`relay.fullyjustified.net` não se repetiu neste ambiente, então a
compilação já saiu **em português**, sem precisar da cópia externa com
`babel` em inglês que as Etapas 3–5 tiveram que usar. Resultado: **0 erros,
0 referências e citações indefinidas**; mesma faixa de avisos
*overfull*/*underfull* das etapas anteriores. Não foi possível extrair a
contagem de páginas neste ambiente (sem `pdfinfo`/`mutool`/`qpdf`/Python
instalados, e o PDF final usa fluxos comprimidos que um `grep` não lê) ---
depende da conferência do Daniel, idealmente repetindo o mesmo comando
`tectonic` localmente para já obter a contagem oficial em português.

`ROADMAP.md` (Etapa 6) e `postmortem.md` (Prompt 6, §3) atualizados.
Nenhum erro próprio a registrar em §4 desta vez --- as poucas correções
feitas (referência `\ref{sec:interfaces}` trocada de "Tabela" para "Seção"
no rascunho do item 1) foram pegas antes de qualquer coisa entrar no
`main.tex`, dentro deste próprio rascunho.
