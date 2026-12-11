# Prompt de abertura da Etapa 4

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem (`postmortem.md` §3).

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T4`. As Etapas 0 a 3 estão
fechadas; agora é a **Etapa 4**, a primeira que é só texto.

Leia primeiro, nesta ordem: `ROADMAP.md` (o plano, a Etapa 4 e a Etapa 6.1),
`PROPOSTA.md` (o enunciado e a bibliografia indicada), `DECISOES.md` (as 22
convenções fechadas — 0.1 a 0.10 e 1.1 a 1.12) e `relatorio/main.tex`, que é o
insumo desta etapa: as Seções 3, 4 e 5 já estão escritas, com preço, SLA e limite
medidos e citados. `CLAUDE.md` tem as regras duras do repositório, e a seção
**"Como escrever"** dele é a que mais pesa aqui.

Tarefa: escrever a **Seção 2** do `relatorio/main.tex` — `sec:conceitos`, "Cloud
Computing e Cloud Storage" —, que responde aos itens 1, 2 e 3 do roteiro. São
cinco subseções. Duas já têm tabela transcrita na Etapa 1 e precisam do texto ao
redor (Modelos de serviço, Tabela 1; Tipos de nuvem, Tabela 2); três estão
vazias:

- Definição e características essenciais
- Cloud storage: objeto, bloco e arquivo
- O que muda para o SGBD

Bibliografia da etapa, toda já em `relatorio/ref.bib`: Erl, Puttini & Mahmood
(`erl2013`), Huawei 2023 (`huawei2023`), NIST SP 800-145 (`nist800145`), e a
ancoragem na disciplina em Silberschatz §1.9, §12.2 e §20.7 (`silberschatz2020`),
Elmasri §25.6.2–3 (`elmasri2016`) e Özsu & Valduriez §1.6.5 (`ozsu2020`). A
entrada `oliveira_guia` está com `note = {Acesso em: [PREENCHER]}` — se for
citar, preencha.

Método:

- **Antes de escrever qualquer coisa**, as quatro linhas que o `CLAUDE.md` exige
  para abrir etapa — entrega, pronto quando, evidência, fora do escopo — na
  Etapa 4 do `ROADMAP.md`. Escritas antes, porque depois viram racionalização do
  que deu para fazer. Me mostre e espere o aceite.
- **Escreva direto no `.tex`.** Esta etapa não coleta número, então não passa por
  `pesquisa/tabelas.md`. Acento é literal em UTF-8, não escape TeX.
- **Uma subseção por vez. Pare e reporte** ao fim de cada uma: o que escreveu, o
  que citou, o que não achou na bibliografia e o que precisa de decisão minha.
  Não escreva as cinco de uma vez.
- **Número não se digita.** Se apontar para um valor das Seções 3 a 5, referencie
  a tabela com `\ref{}` e copie o número de `pesquisa/tabelas.md`. Cuidado: a
  janela do `relatorio/confere-copia.py` começa em `\label{sec:caracteristicas}`,
  então número redigitado na Seção 2 **não é pego por script nenhum**. Aqui a
  regra vale por disciplina, sem rede de proteção embaixo.
- Citação de livro leva a página. Manter as citações densas até a revisão final é
  decisão do grupo — ver o último item da Etapa 6.1.
- Tem Tectonic nesta máquina: `tectonic relatorio/main.tex`, da raiz. Código de
  saída 0 não quer dizer documento correto: depois de compilar,
  `grep -n "undefined\|Overfull" relatorio/main.log`. Hoje são **0** e **1**.
- Erro que você mesmo pegar vira linha no `postmortem.md` §4, em no máximo duas
  frases. Decisão de julgamento vira bloco no `DECISOES.md` e linha na §2.
- Não commite. Deixe staged.

O que se vigia nesta etapa é o **parágrafo genérico**: o que poderia ter sido
escrito para qualquer disciplina, sobre qualquer provedor, sem este trabalho ter
existido. O roadmap põe os conceitos depois dos números justamente para que cada
definição possa apontar para algo que já foi medido aqui.

Cinco armadilhas:

1. **A taxonomia do NIST tem três modelos de serviço e quatro de implantação.**
   DBaaS e DWaaS são termos de mercado, na prática especializações de PaaS; a
   nuvem comunitária ficou de fora por omissão declarada. As duas ressalvas já
   estão nas notas das Tabelas 1 e 2 — o texto não pode contradizê-las, nem
   repeti-las por inteiro.
2. **Armazenamento de objeto não substitui armazenamento de bloco.** É onde a
   subseção de cloud storage deixa de ser genérica: o Gerente de Armazenamento de
   um SGBD assume bloco endereçável e escrita in-place, e o *block blob* usado
   neste trabalho não oferece nenhum dos dois. Confira o recorte antes de
   escrever — *page blob* é outra história, e é o que está por trás dos discos
   não gerenciados. É também a razão de o cenário deste trabalho ser analítico
   em vez de OLTP.
3. **Nome de produto é o erro mais provável da IA aqui.** A lição de 06/09 no
   `postmortem.md` §5 tem o padrão: o conceito sai confiável, o nome sai velho.
   Data Lake Gen1 × Gen2, Synapse × Microsoft Fabric, Azure Stack HCI × Azure
   Local, *Single Server* aposentado em PostgreSQL e em MySQL. Confira na
   documentação atual antes de escrever, não depois.
4. **Elasticidade é o adjetivo mais fácil de aceitar sem prova.** Para uma base
   de 3,5 PB que está sempre presente, o argumento é mais fraco do que o
   marketing sugere, e a Seção 5 tem o número: uma fatura que não termina, contra
   um CapEx que a alcança em vinte meses. Dizer isso aqui é o que faz a Seção 5
   parecer esperada em vez de surpreendente.
5. **Convenção não se repete.** A Seção 1.1 é o lugar único de região, moeda,
   unidade e fronteira de custo, e a Seção 3 já abre com os qualificadores. A
   Seção 2 aponta para lá.

**Sobre a Etapa 5, que está meio adiantada.** A decisão **1.11** transformou a
antiga Tabela 3 em sete subseções de texto, e elas já existem na Seção 3. Essa
seção e a última subseção da sua — "O que muda para o SGBD" — dividem o mesmo
gancho com a disciplina. Decida o que fica em cada uma e me diga qual foi o
corte; o que não pode acontecer é as duas dizerem a mesma coisa com palavras
diferentes.

Uma observação, não uma instrução: a Seção 4 deste trabalho já mediu quanto custa
uma operação de leitura no Blob. O modelo de custo de um otimizador conta I/O em
tempo, e quando a página vem de armazenamento cobrado por operação ela passa a
ter preço também em dinheiro — o plano mais rápido deixa de ser
necessariamente o mais barato. Não sei até onde essa linha vai antes de virar
especulação. Ache o limite dela e me diga onde parou.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
