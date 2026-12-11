# Log de Post-Mortem — Trabalho 1 CBD

> **Preencha isto DURANTE o trabalho, não no final.**
> O enunciado exige (i) log dos prompts-chave, (ii) autoria individual
> (quem fez o quê, quem decidiu o quê e por quê) e (iii) os erros da IA com
> as respectivas correções e quem as fez. Reconstruir isso no último dia
> não fica crível: o log perde as datas, os erros somem e a autoria vira
> ficção.
>
> A seção Post-Mortem do `relatorio/main.tex` é montada a partir daqui.

---

## 1. Divisão de responsabilidades

| Integrante | Responsável por | Decisões que tomou e por quê |
|---|---|---|
| Daniel Rebouças de Sousa Barros | Inicialização do trabalho: estrutura do repositório, esqueleto do relatório em LaTeX, montagem do ambiente dos slides e definição do fluxo de coleta de dados. O modelo deste repositório foi replicado nos demais trabalhos do grupo. Condução das sessões com IA e revisão do que ela produziu. | **Relatório em arquivo único.** A IA entregou o relatório dividido em vários `.tex`; optou por consolidar em um `main.tex` só, no formato de relatório que já usava, por familiaridade — a estrutura em múltiplos arquivos introduziria um padrão desconhecido no meio do prazo.<br><br>**Todas as páginas em retrato.** Recusou as páginas em paisagem que a IA havia usado para acomodar tabelas largas; as tabelas foram divididas em duas partes ligadas pela primeira coluna.<br><br>**Slidev em vez de Marp.** Questionou a recomendação inicial e escolheu o Slidev, por causa da revelação incremental, dos diagramas em Mermaid e do modo apresentador — recursos úteis na apresentação e no debate.<br><br>**Tema `academic` e tipografia Lato.** Escolheu a Lato após comparar cinco famílias renderizadas lado a lado; critério: títulos cabendo em uma linha e legibilidade a distância.<br><br>**Descarte da primeira rodada de pesquisa.** Ver seção 5. |
| Hugo Leandro Antunes | Geração e revisão de textos, a partir do ROADMAP. | Comentários sobre escopo e tamanho do trabalho. |
| Jeson Wen Chen | Geração e revisão de textos, a partir do ROADMAP. Revisão na reta final da entrega. | Sugestões sobre como tornar os entregáveis mais fluidos e didáticos. |
| João Batista Brasil Junior | Geração e revisão de textos, a partir do ROADMAP. | Participou das decisões de ferramentas e das decisões visuais, como a aparência dos slides. |
| Pedro Cintra Silveira | Geração e revisão de textos, a partir do ROADMAP. | Participou das decisões de ferramentas e sugeriu melhorias no workflow de pesquisa. |

> Preenchido pelo Daniel em 11/09, a partir do que lembrava da participação de
> cada um. A coluna de decisões registra **o que** cada um decidiu ou sugeriu;
> o **por quê** individual não foi registrado no momento em que aconteceu, ao
> contrário das decisões do Daniel acima. Vale pedir a cada um antes da
> apresentação, se houver tempo.

Transcrito para `relatorio/main.tex` (Tabela 8) e para o slide "Divisão de
responsabilidades" em `slides/slides.md`. Se esta tabela mudar, os dois
precisam mudar junto.

---

## 2. Decisões do grupo (não delegadas à IA)

Registre aqui toda escolha que exigiu julgamento humano. Exemplos do tipo
de decisão que conta:

- Qual varejista/país/moeda vira referência de preço, e por quê.
- Por que cada produto foi escolhido para representar sua linha na tabela.
- Se o preço/KB usa a média ou o menor valor da faixa.
- Como tratar HBA, que não é uma interface.
- O que fazer quando o datasheet não traz Access Time.

| Data | Quem decidiu | Decisão | Justificativa |
|---|---|---|---|
| 05/09 | Daniel | **Preço em USD, mercado dos EUA, varejo on-line.** E **KB = 1.000 bytes (base 10)** no cálculo do preço/KB, com conversão explícita na linha de RAM. | *Moeda:* a Discussão 2 atualiza a Tabela 16.1, que está em dólar — trocar a moeda destruiria a comparação com 2014, que é a afirmação mais forte que a tabela pode produzir. E a nota `**` da própria tabela declara *"Costs are based on commodity online marketplaces"* (p. 545): adotar varejo on-line é herdar a metodologia da fonte, não uma escolha arbitrária do grupo.<br><br>*Unidade:* fabricantes de disco e SSD medem capacidade em base 10 (1 KB = 1.000 bytes), enquanto o sistema operacional exibe em base 2 (1 KiB = 1.024 bytes) — é por isso que um drive novo de 500 GB aparece como ~465 GB no Windows. Como se paga pela capacidade **anunciada**, o denominador do preço/KB é base 10. **Exceção na RAM**, que é genuinamente comercializada em base 2: 16 GB anunciados são 16 GiB = 17,18 × 10⁹ bytes. Sem converter, o preço/KB dessa linha sai ~7% errado — e o descasamento cresce com o prefixo, chegando a ~10% na escala de TB. |

> Demais convenções de coleta (banda de pico, tratamento do leitor, access time,
> classificação das interfaces) estão em `pesquisa/DECISOES.md`, com as
> justificativas. Não se repetem aqui.

---

## 3. Log de prompts-chave

Não é preciso colar tudo — só os prompts que moldaram o resultado.

### Prompt 1
- **Data:** 01/09/2026
- **Quem:** Daniel
- **Ferramenta:** Claude
- **Objetivo:** Facilitar o início do trabalho
- **Prompt:**

(como durou algumas iterações, vou deixar claro qual foi o objetivo dessa sessão)

```

O objetivo da sessão é inicializar tudo que for necessário para o trabalho. Portanto, quero criar:

- Uma pasta que se tornará o repositório do trabalho.
- Uma pasta relatorio, onde o grupo irá escrever o relatório em LaTeX.
- Uma pasta slides, onde o grupo irá desenvolver os slides usando Slidev, via Markdown. 

[Envio da proposta do trabalho copiada do AVA em anexo]

  ```
- **O que voltou:** Basicamente, o que foi pedido. A maior diferença foi que o relatório Markdown veio num formato
indesejado, com diversos arquivos .tex formando o relatório em vez de um único main.tex, que era a preferência
pessoal do grupo por familiaridade. Além disso, alguns aspectos visuais da primeira versão dos slides não agradaram,
como a fonte.

- **O que o grupo fez com isso:** Continuou discutindo com a IA e resolveu esses pequenos problemas. Ao fim dessa rápida sessão,
o trabalho poderia ser iniciado com mais facilidade.

### Prompt 2
- **Data:** 05/09/2026
- **Quem:** Daniel
- **Ferramenta:** Claude, em **sessão separada**, sem acesso ao contexto de quem
  produziu os dados
- **Objetivo:** conferência independente da Tabela 1 — abrir cada fonte citada,
  refazer toda a aritmética do zero e listar divergências
- **Prompt:** texto integral em `pesquisa/prompts/prompt-conferencia.md`

  Três escolhas deliberadas de redação, todas para evitar que o verificador
  confirmasse o que já estava escrito: (i) **não mencionar nenhum achado** nem
  quais conclusões o grupo considerava importantes — verificador que sabe o
  resultado esperado tende a encontrá-lo; (ii) exigir que a aritmética fosse
  **refeita do zero**, já que conferir a conta contra a premissa que a gerou não
  verifica nada; (iii) pedir que ele **avaliasse as convenções** do
  `DECISOES.md`, e não apenas checasse se a tabela as seguia — foi nesse item
  que apareceram as lacunas mais graves.

- **O que voltou:** `pesquisa/conferencia/conferencia.md`, com **8 números publicados
  errados**, 2 células sem fonte válida, 6 lacunas de método e 1 achado novo (a
  saída da Pioneer da categoria de drives ópticos). Nenhum **dado bruto** foi
  contestado: preços e especificações conferiram.
- **O que o grupo fez com isso:** refez a aritmética contestada de forma
  independente antes de aceitar — os 8 confirmaram. Todos corrigidos; a
  explicação do erro do livro foi retirada; as 3 lacunas de argumentação viraram
  as decisões 0.10(a), 0.10(b), 0.11 e 0.12. Uma única divergência ficou
  **contestada em parte** (nº C4: a estrutura do argumento procede, mas a
  leitura de "preço de lista" na página do varejista não pôde ser refutada nem
  confirmada e segue pendente de nova verificação).

### Prompt 3
- **Data:** 06/09/2026
- **Quem:** Daniel
- **Ferramenta:** Claude, em **sessão separada**, sem acesso ao contexto de quem
  produziu os dados
- **Objetivo:** conferência independente da Tabela 2 — refazer do zero as
  conversões de unidade e os descontos de codificação de linha das 31 linhas
- **Prompt:** texto integral em `pesquisa/prompts/prompt-conferencia-t2.md`
- **O que voltou:** `pesquisa/conferencia/conferencia-t2.md`, com **6
  divergências** e **1 número errado em cerca de 25 células recalculadas** — o
  32GFC, publicado com codificação 256b/257b e 3.492,6 MB/s.
- **O que o grupo fez com isso:** *(a preencher por quem conduziu — as
  correções estão aplicadas e registradas como erros nº 11 e nº 12)*

### Prompt 4
- **Data:** 07/09/2026
- **Quem:** Daniel
- **Ferramenta:** Claude, em **sessão nova**, sem contexto das anteriores — o
  prompt é curto de propósito e manda o repositório carregar o contexto
- **Objetivo:** escrever a Discussão 1 (*Fundamentos*) e, como tarefa separada,
  confrontar a seção 12.2 do Silberschatz com a Tabela 2
- **Prompt:** texto integral em `pesquisa/prompts/prompt-etapa-3.md`

  Cinco escolhas deliberadas de redação: (i) **ordem de leitura imposta** ---
  `ROADMAP`, `PROPOSTA`, `README`, `DECISOES`, `main.tex` ---, em vez de deixar
  a sessão escolher por onde entrar; (ii) **exclusão do Garcia-Molina** ---
  a bibliografia já adotada (Elmasri e Silberschatz) bastava e já estava
  atrelada à tabela que é o tema do trabalho; o arquivo também não estava no
  repositório; (iii) uma **regra de precedência
  explícita** --- *a tabela vence* --- valendo inclusive contra os dois livros,
  que são de 2016 e 2020, enquanto várias grandezas das tabelas são de 2026;
  (iv) o tamanho declarado como **teto e não cota**; (v) a tarefa extra
  entregue com a instrução de **não corrigir nada**, porque *divergência
  encontrada é achado, não problema*.
- **O que voltou:** as cinco subseções, em cerca de 4 páginas; **sete
  divergências** entre o §12.2 e a Tabela 2, registradas em
  `pesquisa/rascunhos/etapa-3-divergencias-12-2.md`; e dois achados laterais ---
  a entrada de Elmasri no `ref.bib` apontava para a tradução brasileira enquanto
  todas as páginas citadas são da edição em inglês, e a linha *Tape jukebox* da
  Tabela 16.1 é o Sun SL8500, descrito por Elmasri na p. 556.
- **O que o grupo fez com isso:** aprovou as recomendações em bloco. Três
  divergências viraram texto no relatório (o erro de unidade do Silberschatz, a
  mistura de convenções na mesma frase e o recorte de interfaces do livro), duas
  viraram correção na Tabela 7 (nota de recorte e legenda da coluna
  *publicado*), duas ficaram de reserva para o debate e para a Etapa 4. A
  entrada do `ref.bib` foi trocada para a edição em inglês. Compilado no
  Overleaf sem erro.

### Prompt 5
- **Data:** 08/09/2026
- **Quem:** Daniel
- **Ferramenta:** Claude, em **sessão nova**, sem contexto das anteriores --- o
  prompt é curto de propósito e manda o repositório carregar o contexto (mesmo
  recurso do Prompt 4)
- **Objetivo:** Etapa 5 --- os dois itens de "Análises das tabelas": conferir
  se a análise da Tabela 16.1 já estava feita e, se não, escrevê-la; escrever a
  análise da tabela de interfaces, que faltava de fato
- **Prompt:** texto integral em `pesquisa/prompts/prompt-etapa-5.md`

  Quatro escolhas deliberadas de redação: (i) **os dois itens tratados como
  estados diferentes**, mandando conferir o primeiro contra o `ROADMAP.md`
  antes de escrever qualquer coisa nova, em vez de presumir que os dois
  faltavam; (ii) **três trechos já publicados apontados por nome** --- as duas
  subseções que já levantam achados sobre as tabelas e a subseção 4.5 --- como
  o que a análise da interfaces **não pode repetir**, com o teste explícito
  *"isso já está em Observações? Se estiver, sai"*; (iii) **tamanho sem teto**,
  ao contrário de etapas anteriores, com instrução de reportar quantas páginas
  deu; (iv) **dois pontos de parada obrigatórios**, um por item, em vez de uma
  entrega única no fim.
- **O que voltou:** o item 1 estava de fato completo (`\subsection{Análise das
  tabelas}` já cobria as duas perguntas do `ROADMAP.md`) --- só foi marcado,
  nada novo escrito; uma segunda caixa do próprio `ROADMAP.md` (Fase B da
  Etapa 1) também foi encontrada feita e não marcada, e corrigida de
  passagem. O item 2 foi escrito em quatro parágrafos, apoiado em duas páginas
  do Silberschatz (p.~562 e p.~575, nunca citadas antes) e um achado novo no
  Elmasri (p.~551): a mesma equivalência equivocada entre SATA e NL-SAS que o
  enunciado do trabalho reproduz.
- **O que o grupo fez com isso:** Daniel aceitou o texto da análise sem pedir
  ajuste e aceitou tratar o achado do NL-SAS/Elmasri como um terceiro erro de
  livro em `Considerações e dúvidas em aberto`, ao lado dos outros dois. Os
  dois textos foram transcritos para o `main.tex`; a compilação de sintaxe
  (fora do repositório, `babel` em inglês) deu 0 erros e 0 referências
  indefinidas, 90 overfull/underfull (igual à Etapa 4) e 36 páginas. Daniel
  compilou depois, no ambiente dele, em português, confirmando 36 páginas ---
  a contagem oficial da etapa.

### Prompt 6
- **Data:** 08/09/2026
- **Quem:** Daniel
- **Ferramenta:** Claude, em **sessão nova**, sem contexto das anteriores --- o
  prompt é curto de propósito e manda o repositório carregar o contexto (mesmo
  recurso dos Prompts 4 e 5)
- **Objetivo:** Etapa 6 --- as cinco "molduras" do relatório (Metodologia,
  Considerações, Conclusão, Introdução, Resumo), na ordem de dependência, não
  na ordem do documento
- **Prompt:** texto integral em `pesquisa/prompts/prompt-etapa-6.md`

  Escolhas deliberadas de redação: (i) **ordem de escrita invertida em
  relação ao documento** --- Metodologia, Considerações, Conclusão,
  Introdução, Resumo, nessa ordem, para que a Introdução não prometesse o
  que a Conclusão ainda não tivesse fechado; (ii) **dois pontos de decisão
  explícitos apontados de antemão** --- se as decisões 0.13–0.17 (método da
  Tabela 2) mereciam linha própria em §1.1, e se faltava algum achado das
  Etapas 1/3 em Considerações --- em vez de deixar a sessão decidir sozinha;
  (iii) **proibição de bibliografia nova e de número calculado**, com
  instrução de parar e avisar em vez de escrever, caso surgisse essa
  necessidade; (iv) **parada obrigatória ao fim de cada um dos cinco itens**,
  reportando o que foi escrito/conferido, em que se apoiou, e o que
  precisava de decisão; (v) armadilha nomeada de antemão --- **frase de
  efeito sem número atrás**, o oposto do risco das Etapas 3/4.
- **O que voltou:** rascunho completo em `pesquisa/rascunhos/etapa-6.md`,
  com os cinco itens conferidos/escritos e parada em cada um. No item 1,
  recomendação de consolidar só as decisões 0.13, 0.14 e 0.17 em §1.1 (0.8,
  0.12, 0.15 e 0.16 ficam só onde já estavam, pelo precedente de 0.2 e 0.9 na
  Tabela 1). No item 2, um achado da Etapa 3 que tinha ficado de fora do
  `main.tex` --- o "1,6 a 12 GB/s" que Silberschatz atribui ao Fibre Channel
  (p.~562--563) é o 128GFC, agregação de quatro pistas, não uma geração de
  pista única mais rápida. Item 3 (Conclusão) escrito do zero, cinco
  `\paragraph` juntando os cinco fios pedidos, fechando com síntese para o
  Gerente de Armazenamento. Item 4 (Introdução) escrito depois da Conclusão,
  com uma observação lateral --- Garcia-Molina, indicado na ementa, nunca
  foi citado em nenhuma seção --- e uma sugestão de nota de rodapé sobre
  isso. Item 5 (Resumo), um parágrafo comprimindo os mesmos
  cinco fios da Conclusão.
- **O que o grupo fez com isso:** Daniel aceitou os cinco itens, cada um
  depois de uma pergunta pontual: aceitou a recomendação de escopo do item 1
  (só 0.13/0.14/0.17); aceitou o parágrafo do achado do Fibre Channel no
  item 2; aceitou a Conclusão como estava; **recusou** a nota de rodapé
  sobre o Garcia-Molina no item 4 --- não é lacuna: a bibliografia já adotada
  bastava e já estava atrelada à tabela que é o tema do trabalho, então não
  havia nota a fazer; fica registrado aqui, não no PDF entregue; aceitou o Resumo. Os cinco
  itens foram transcritos para o `main.tex` numa passagem só, depois do
  aceite de todos. Compilação de sintaxe com `tectonic`, desta vez **direto
  no repositório e em português** --- pela primeira vez desde a Etapa 4 o
  bloqueio de rede para `relay.fullyjustified.net` não se repetiu: 0 erros,
  0 referências e citações indefinidas. Contagem de páginas não obtida neste
  ambiente (sem ferramenta de leitura de PDF instalada); depende da
  conferência do Daniel.

### Prompt 7
- **Data:** 09/09/2026
- **Quem:** Daniel
- **Ferramenta:** Claude, em **sessão nova**, sem contexto das anteriores — o
  prompt é curto de propósito e manda o repositório carregar o contexto (mesmo
  recurso dos Prompts 4, 5 e 6)
- **Objetivo:** Etapa 7 — derivar os slides do relatório já fechado (não
  escritos em paralelo), sem número ou achado que não estivesse já no
  `main.tex`
- **Prompt:** texto integral em `pesquisa/prompts/prompt-etapa-7.md`

  Escolhas deliberadas de redação: (i) **o esqueleto de 19 slides declarado
  não fechado**, apesar de já existir, por ter sido rascunhado antes do
  relatório existir — comparar contra o `main.tex` pronto e reestruturar
  (remover, juntar, adicionar, reordenar) fazia parte legítima da etapa, sem
  precisar de aprovação prévia para isso; (ii) **duas restrições do Daniel
  postas antes de qualquer conteúdo** — fotos de dispositivo de fora, e um
  teto de 15 segundos de leitura por slide que domina toda escolha, inclusive
  sobre reestruturar em vez de alargar o limite; (iii) **parada a cada slide
  de conteúdo preenchido**, mostrando texto e nota de apresentador juntos, em
  vez de uma entrega única no fim; (iv) **DRE não verificável vira parada
  obrigatória**, não suposição — os de Hugo, Jeson, João e Pedro estavam como
  placeholder.
- **O que voltou:** o esqueleto de 19 slides comparado contra o relatório
  fechado; faltava a seção "Impacto no Gerente de Armazenamento" (o eixo do
  trabalho) e o limite de 15s forçou separar achados em slides individuais —
  ficou em 31 slides, 5 seções (decisão registrada em
  `pesquisa/rascunhos/etapa-7.md`). Tabela 16.1 reduzida a 4 colunas/7 linhas
  e a de interfaces a 5 colunas/7 de 31 linhas, para leitura a distância. DRE
  de Jeson, João e Pedro confirmados pelo Daniel antes de entrar na capa.
  `npm run export` rodado no ambiente de nuvem (31 páginas, sem erro) —
  localmente o download do Chromium do Playwright segue bloqueado pelo
  allowlist de rede do dispositivo.
- **O que o grupo fez com isso:** Daniel revisou o PDF exportado e apontou
  quatro problemas de formatação — fonte caindo para a genérica do sistema
  (bloqueio de rede a `fonts.googleapis.com`), capa cortando conteúdo,
  maioria dos slides sem centralização vertical, e imagem minúscula em dois
  slides — nenhum deles de conteúdo. Corrigidos numa segunda rodada, desta
  vez com auditoria completa das 31 páginas em vez da amostragem (~5-6
  slides) usada na primeira revisão; a auditoria completa também achou, sem
  o Daniel ter pedido, um estouro de rodapé nas notas das duas tabelas do
  deck, corrigido antes de reportar.

---

## 4. Erros da IA e correções

**Regra do grupo: nenhum número entra nas tabelas sem link para datasheet do
fabricante ou página de varejo, com data de acesso.** Toda vez que essa regra
pegar um erro, ele vira uma linha aqui.

**Formato: no máximo duas frases por célula.** Uma para o erro (com o número
errado), uma para a correção. Sem narrativa. O raciocínio completo, quando
existir, mora em `pesquisa/DECISOES.md` e é referenciado. Se um erro merece
prosa, ele não é uma linha desta tabela — é um parágrafo em §5, e só entra lá
se revelar um **padrão**, não um caso isolado.

| # | Data | Onde (seção/tabela) | Erro gerado pela IA | Correção aplicada | Fonte que sustentou a correção | Quem corrigiu |
|---|---|---|---|---|---|---|
| 1 | 01/09 | Estrutura da Tabela 16.1 | A IA montou a tabela por suposição, sem consultar o livro: criou linhas para registradores e caches L1/L2/L3, que não existem no original; omitiu a linha "Tape jukebox", que existe; e tratou Capacity e Commodity Prices como valores únicos, quando o original usa faixas. | Estrutura refeita a partir da fonte. A tabela original passou a ser reproduzida no relatório, para deixar explícito o que foi atualizado. | Elmasri & Navathe, 7ª ed., Tabela 16.1, p. 545 | Daniel (forneceu o livro e pediu a conferência contra a fonte) |
| 2 | 05/09 | Decisão 0.7 — *Access time* | Propôs derivar o access time da RAM por `2000 × CL ÷ f`, que calcula CAS latency, não access time: daria 10 ns contra os 30 ns do livro, sugerindo uma melhora de 3× inexistente (a latência real em DDR5 é 70–90 ns). | RAM passou a herdar o valor de 2014 (†); derivação mantida só no disco magnético. | JEDEC DDR5 (definição de CL) × Elmasri, cap. 16 | Daniel |
| 3 | 05/09 | Bloco 1a — linha *USB stick* | Indicou o Kingston DataTraveler Max como produto da linha sem verificar disponibilidade; está fora de linha (0 resultados na Newegg, "No Longer Available" na B&H, sem estoque em Walmart e Staples, ausente do site da Kingston). A segunda indicação, SanDisk SDCZ880, também estava descontinuada. | Adotado o SanDisk **SDCZ890** (USB-C), geração corrente da mesma família, com 1.000/900 MB/s contra 420/380 MB/s do SDCZ880. | Páginas de B&H, Newegg, Walmart, Staples e do fabricante, consultadas em 05/09 | Daniel |
| 4 | 05/09 | Decisão 0.2 — coluna *preço/KB* | Assumiu que o SKU de maior capacidade tem o melhor preço/KB. A coleta refutou em 2 de 3 linhas: na RAM o melhor é o **menor** SKU; no SSD é o 2 TB, com o 8 TB 66% mais caro por KB. | Regra passou a ser **melhor $/KB da linha**, exigindo o cálculo de todos os SKUs. | Preços Newegg e DatacenterDisk, 05/09 | Daniel |
| 5 | 06/09 | Tabela 1, linha *Tape jukebox* | Leu num resumo de página que o Qualstar Q80 "tem 3 drives" e publicou banda agregada de 1.200 MB/s; a listagem diz *"can **take up to** 3 drives"* — capacidade, não inclusão. A aritmética denuncia: um drive avulso custa $23.509, logo três não cabem numa biblioteca de $32.327. | Célula passou a publicar **400 MB/s por drive**, com nota de que a fonte não declara quantos acompanham. | Listagem BackupWorks, releitura direta em 06/09 | Daniel (conferência independente) |
| 6 | 06/09 | *Considerações* — erro de banda do livro | Propôs que o `1,2 PB/s` da Tabela 16.1 viesse de `1,2 GB/s`, a banda de uma biblioteca LTO-10, e apresentou a coincidência como "forte". **O LTO-10 é de 2025 e a tabela descreve 2014** — nenhuma checagem de data foi feita. | Explicação **retirada**; a origem do erro passa a ser declarada indeterminada. O erro em si, verificado contra o PDF, permanece. | Data de lançamento do LTO-10 (lto.org) × p. 545 do livro | Daniel (conferência independente) |
| 7 | 06/09 | Tabela 1 nota ■, `pesquisa/coleta/coleta-1b.md` e decisão 0.9 — **três arquivos** | Afirmou dispersão de "2,8× no mesmo SKU" de HDD comparando $843,99 com $2.250,00; os dois preços são de **part numbers diferentes** (32 TB e 30 TB) e a razão é 2,67×. | Passou a medir dentro de cada SKU: **1,88×** no ST30000NM004K e 1,52× no ST32000NM004K. O argumento do choque de oferta sobrevive, menor. | Páginas CDW, ServerSupply e Best Buy, reconferidas | Daniel (conferência independente) |
| 8 | 06/09 | `coleta-1a/1b/1c.md`, decisão 0.2 — 5 valores derivados | Cinco números derivados errados: RAM "19% mais cara" (é 10,6% — usou o SKU de 64 GB, não o de maior capacidade); "12 cartuchos = 350 TB" (são 360); disco "4,8× e 7,6× mais barato" (usou o preço em backorder que a 0.9 rejeita; são 2,14× e 3,37×); "quatro ordens de grandeza" (são 3.003×); "o tempo triplicou" (2,73×). | Todos recalculados e corrigidos. Nenhum dado bruto estava errado — só a aritmética derivada deles. | Recálculo independente a partir dos dados brutos | Daniel (conferência independente) |
| 9 | 06/09 | Decisão 0.9 — justificativa | Afirmou que o 9100 PRO de 2 TB tinha preço de lista de **$679,99** contra $399,99 de venda, "41% de diferença", e construiu a decisão 0.9 sobre esse caso; a reconferência da mesma URL não encontra $679,99 — a página mostra um cluster de vendedores de $396,00 a $406,65. | A justificativa foi refeita: a regra operante não é "venda × lista" e sim **menor oferta com estoque entre sellers**. A decisão em si permanece; o exemplo que a motivava foi retirado. | Reconferência direta da página da Newegg em 06/09 | Daniel (conferência independente) |
| 10 | 06/09 | Tabela 1, linha *Optical*, BW leitura | Publicou 54 MB/s (12x) atribuindo à Pioneer; a Pioneer **não publica taxa de leitura** para nenhum formato. Os 12x vinham da ficha de um varejista e se referiam a BD-ROM SL prensado, não à BDXL M-DISC gravável da linha. | Célula passou a declarar **"não publicado"**, somando-se ao padrão de grandezas que a Tabela 16.1 pedia e que ninguém publica hoje. | Página oficial Pioneer do BDR-X13U-S | Daniel (conferência independente) |

| 11 | 06/09 | Tabela 2, linha *Fibre Channel* | Publicou codificação **256b/257b** no 32GFC e pós-codificação de 3.492,6 MB/s, transcrito de fonte secundária que simplifica; o código de linha é **64b/66b** e o 256/257 é transcodificação para a FEC. | Valor corrigido para **3.400,0 MB/s**; a correção fez as seis gerações baterem em 16/17 exatamente, o que virou achado. | FCIA, *64GFC FAQ* | Daniel (conferência independente) |
| 12 | 06/09 | Tabela 2, linha *SATA Express*, portabilidade | Declarou hot-plug "não encontrado" e o rótulo como não derivável; **o dado estava no infobox da mesma página** já aberta para ano, pistas e taxas da linha — a busca foi feita em outro lugar em vez de reler a fonte. | Hot-plug **sim**, com a fraqueza da fonte declarada; rótulo passou a **Média**. | Infobox do artigo *SATA Express* | Daniel (conferência independente) |
| 13 | 07/09 | `§ Análise das tabelas` × Tabela 3, linha *Magnetic Disk* | A prosa afirma "o de 32 TB a 285 MB/s de hoje, em 31,2 horas", mas a Tabela 3 publica **275 MB/s**, do SKU de 30 TB — o leitor não reproduz as 31,2 h a partir de tabela nenhuma. | SKU nomeado na prosa e as duas taxas declaradas na nota da Tabela 3 (275 no 30 TB, 285 no 32 TB); os Fundamentos usam o par publicado, 30 TB / 275 MB/s / 30,3 h. | `pesquisa/coleta/coleta-1b.md`, que traz as quatro capacidades com a taxa de cada uma | Daniel *(a confirmar — correção aplicada durante a Etapa 3, ainda não revista)* |
| 14 | 08/09 | Rascunho da Etapa 5 — `Análise` da tabela de interfaces | Ao comparar PCIe com SAS-3 (1.200 MB/s pós-codificação), afirmei que "a família PCIe inteira" entregava várias vezes mais por pista; o PCIe Gen 3 (984,6 MB/s por pista) é na verdade **mais lento** que o SAS-3 nessa métrica — só o Gen 5 supera. | Comparação restrita à geração PCIe 5.0 (3.938,5 MB/s por pista, mais do triplo do SAS-3), a única que sustenta a frase. | Tabela~`tab:interfaces_b`, já publicada no `main.tex` | Eu mesmo (Claude), antes de apresentar o rascunho a Daniel |
| 15 | 08/09 | Etapa 6.1, Passe 3 — `Hierarquia de memória` | Ao converter o parágrafo de tópico para prosa, a reescrita apagou os dois-pontos finais de "...única linha da tabela que não acompanhou o movimento", dos quais a frase seguinte ("corrigido pela inflação...") dependia gramaticalmente. | Dois-pontos restaurados antes de seguir para a próxima seção do passe. | Releitura do trecho aplicado em `main.tex` | Eu mesmo (Claude), antes de reportar o Passe 3 a Daniel |
| 16 | 09/09 | `slides/slides.md` — formatação geral (fonte, capa, espaçamento, imagens) | Fontes Lato/EB Garamond/Fira Code caíam para a fonte genérica do sistema (falha silenciosa ao buscar `fonts.googleapis.com`/`gstatic.com`, bloqueados pelo allowlist de rede); a capa cortava conteúdo com os 5 autores; a maioria dos slides não centralizava verticalmente; a imagem de "Hierarquia de memória" saía minúscula. | Fontes trocadas para pacotes auto-hospedados (`@fontsource/*`); `h1` da capa reduzido e espaçamento apertado; CSS global de centralização vertical no layout `default`; imagem trocada para `layout: figure`. | Nenhuma — correção de implementação, sem número ou dado envolvido | Daniel apontou na revisão do PDF; Eu mesmo (Claude) corrigi |
| 17 | 09/09 | `slides/slides.md` — rodapé das Tabelas 16.1 e Interfaces | As notas de rodapé (`Footnotes`/`Footnote`) estouravam a margem esquerda do slide (`white-space: nowrap` + alinhamento à direita do tema), cortando a primeira palavra e o número sobrescrito da Tabela 16.1. | CSS global permitindo quebra de linha normal e alinhamento à esquerda, com o mesmo espaçamento horizontal do resto do slide. | Nenhuma — correção de implementação | Eu mesmo (Claude), antes de apresentar o PDF revisado ao Daniel |

### Erros a vigiar nesta tarefa específica

Marque quando encontrar — são os mais prováveis:

- [ ] Preço inventado, desatualizado ou de outro mercado
- [x] Specs misturadas entre modelos parecidos do mesmo fabricante — *erro nº 9: taxa de BD-ROM SL prensado atribuída à BDXL M-DISC gravável*
- [ ] Largura de banda sequencial apresentada como se fosse IOPS aleatório
- [ ] Confusão MB/s × Mb/s (fator 8) em interfaces de rede e Fibre Channel
- [ ] Confusão KB (1000) × KiB (1024)
- [x] Ano ou versão errada de um padrão (USB, SAS, SATA, FC) — *erro nº 6: produto de 2025 usado para explicar uma tabela de 2014*
- [ ] SATA Express tratado como tecnologia corrente
- [ ] M.2 tratado como protocolo, e não como fator de forma
- [ ] Desempenho de pico (cache SLC) apresentado como sustentado
- [ ] Referência bibliográfica inexistente ou com dados errados
- [ ] Número de tabela ou seção do livro citado errado

---

## 5. Lições aprendidas

Uma observação sobre o *padrão* dos erros vale mais do que a lista deles.
Em que tipo de tarefa a IA foi confiável? Em que tipo ela falhou de forma
sistemática? Onde a verificação humana precisou ser mais densa?

### 01/09 — Fonte antes de estrutura

A regra "nenhum número sem fonte" estava sendo aplicada aos *dados*, mas não à
*estrutura* da tabela. O erro nº 1 veio daí: a forma da Tabela 16.1 foi
suposta, não conferida. A regra passou a valer também para o formato.

### 01/09 — Escopo do uso de IA

Uma rodada em que a IA levantou produtos, preços e conclusões foi **descartada
pelo grupo**. O material era utilizável, mas passou a determinar o recorte da
análise antes de o grupo ter estudado o assunto — deixando o trabalho parecido
com o raciocínio da ferramenta, e não com o do grupo. Decidiu-se refazer a
pesquisa, mantendo da rodada anterior apenas a estrutura dos documentos e a
conferência contra o livro.

<!-- Completar: quem tomou a decisão, quando, e o que mudou na prática depois. -->
### 05/09 — Conferir a fonte não é só verificação defensiva

A Tabela 16.1 foi lida direto no livro (p. 545) para confirmar a moeda. Além
disso, a leitura trouxe duas coisas que ninguém tinha considerado:

1. A nota de rodapé `**` declara *"Costs are based on commodity online
   marketplaces"* — o que transformou a escolha da fonte de preço numa herança
   metodológica citável, em vez de uma decisão arbitrária do grupo.
2. A linha *Tape jukebox* traz `Max Bandwidth` até **1,2 PB/sec**, implausível
   por ordens de grandeza. Um erro na fonte primária, visível só para quem lê a
   fonte.

Estende a lição de 01/09: conferir a fonte não serve só para pegar erro da IA —
é onde aparece material que a IA não tinha como oferecer.

### 06/09 — As duas tabelas falharam em camadas opostas

A conferência da Tabela 2 recalculou do zero as ~25 células numéricas das 31
linhas e **todas bateram**. O único número errado não veio de conta errada:
veio de um **dado de entrada** errado — um rótulo de codificação copiado de
uma fonte que simplifica.

É o inverso exato do padrão da Tabela 1, onde nenhum dado bruto estava errado
e todos os oito erros estavam na camada derivada.

| | Tabela 1 | Tabela 2 |
|---|---|---|
| Dado bruto | correto | **um rótulo errado** |
| Camada derivada | **8 erros** | correta |

A leitura útil não é "melhorou": é que **cada tabela falha onde é mais frágil**.
A Tabela 1 dependia de aritmética sobre dados de mercado, e errou na
aritmética. A Tabela 2 depende de ler corretamente o que cada norma publica, e
errou na leitura — numa linha que se apoiava em fonte secundária, que é
justamente onde a Tabela 2 é mais exposta.

Duas consequências práticas. Primeira: **a verificação tem de mirar na
fragilidade específica da tarefa**, não repetir o roteiro da anterior — foi por
isso que o prompt de conferência da Tabela 2 pediu para determinar *o que a
fonte está publicando*, e foi esse item que pegou o erro. Segunda, e mais
barata: **uma célula que usa uma categoria não registrada nas decisões é
suspeita por construção.** O 256b/257b não constava da tabela de codificações
da 0.13, e isso, sozinho, deveria ter disparado a conferência antes de
publicar. A regra virou guarda escrita na própria 0.13.

### 06/09 — Onde os erros estavam, e onde não estavam

A conferência independente encontrou 8 números publicados errados numa tabela
de sete linhas. O padrão importa mais que a contagem:

**Nenhum dado bruto estava errado.** Preços, capacidades, taxas de datasheet,
datas de lançamento — o verificador reconferiu praticamente tudo e confirmou.
A coleta e o registro foram confiáveis.

**Todos os erros estavam na camada derivada:** razões, arredondamentos,
comparações, e a prosa que resume os números. Ou seja, exatamente **a camada
que vai para o relatório** e que sustenta os argumentos.

A consequência prática é desconfortável: **revisar os dados brutos não teria
pego nenhum desses erros.** Conferir se o preço do SSD está certo não revela que
a razão calculada a partir dele está. A verificação precisa refazer as contas,
não checar as fontes.

Dois dos erros (nº 5 e nº 6) têm a mesma origem: aceitar a paráfrase de um
resumo de página em vez de ir ao texto da fonte, e parar de checar quando o
resultado agradou. O nº 6 é o caso puro — uma coincidência numérica lisonjeira
que sobreviveu à revisão porque era um bom achado, e que uma única pergunta
("em que ano saiu o LTO-10?") desmontava.

### 07/09 — A convenção que evita um erro também detecta erros alheios

A decisão 0.13 --- publicar **duas** colunas de taxa, sinalização e
pós-codificação --- foi tomada por um motivo defensivo: impedir que o grupo
confundisse bits com bytes. Ela acabou servindo duas vezes para outra coisa,
nenhuma delas prevista quando foi tomada.

**Primeiro, contra o próprio grupo.** O 32GFC foi publicado com codificação
256b/257b (erro nº 11). O sintoma não foi a aritmética: foi uma célula usar uma
categoria de codificação que a tabela da decisão não listava.

**Depois, contra o órgão normalizador.** O *speedmap* oficial da FCIA lista 200
MB/s no 1GFC, o dobro do que este trabalho publica, e **em nenhum lugar do
documento diz que soma os dois sentidos do enlace**. A prova de que soma saiu da
coluna de sinalização: 200 MB/s são mais que os 132,8 MB/s que um sentido
transporta antes de qualquer codificação, e portanto não podem ser um sentido.
Sem a segunda coluna, a única saída seria acreditar numa explicação plausível
sem fonte --- que é exatamente o erro nº 6.

O padrão vale além do caso: **erro de ordem de grandeza é o mais fácil de
cometer e o mais fácil de pegar, desde que exista uma segunda grandeza no mesmo
registro para confrontar.** Uma tabela com uma coluna de taxa não tem contra o
que checar; com duas, a checagem é de graça e permanente.

A leitura direta das fontes primárias confirma a primeira metade da frase. Os
**dois** livros da bibliografia trazem um erro de ordem de grandeza na mesma
matéria: o `1,2 PB/s` da linha *Tape jukebox* em Elmasri, e o SATA 3.0 descrito
como *"6 gigabytes per second"* em Silberschatz (p. 562) --- este último
desmentido pela própria frase que o contém, que dá em seguida os 600 MB/s
corretos. Nenhum dos dois exigiu fonte externa para ser detectado; os dois
exigiram ler o número em vez de aceitá-lo.

### 09/09 — Amostra não pega defeito sistêmico

A primeira entrega dos slides (31 páginas) foi revisada por amostragem —
cerca de 5 a 6 slides — e não expôs um problema de fonte e espaçamento que se
repetia por boa parte do deck: só apareceu quando o Daniel abriu o PDF
inteiro. A segunda rodada trocou o método para auditoria completa, uma
página de cada vez, e essa mesma auditoria — sem o Daniel ter pedido — achou
um segundo bug (estouro de rodapé nas duas tabelas) que a amostragem também
deixaria passar.

A lição generaliza a de 07/09: **quando o defeito pode vir de um componente
ou template compartilhado por muitos slides ou células, amostragem não
basta — o defeito só aparece na fração não amostrada.** Amostragem serve
para achado pontual, não para regressão de estilo que se propaga.

### 10/09 --- Estrutura de arquivos como continuidade, não burocracia

Um sistema de arquivos com responsabilidade bem definida foi decisão
consciente, não subproduto do LaTeX ou do Git. Num trabalho colaborativo que
precisa registrar decisões e interações com IA, o `ROADMAP.md` cumpriu duas
funções: manter o grupo orientado sobre o que faltava, e permitir que
qualquer integrante retomasse de onde outro parou só lendo o arquivo --- sem
depender de quem tinha feito o quê estar disponível para explicar.

Isso poderia ter sido feito de outras formas --- *issues* do GitHub, por
exemplo. A escolha por um arquivo versionado no próprio repositório foi
porque facilitava manter o histórico: cada decisão e cada resposta de IA
ficam no mesmo lugar e na mesma revisão do repositório que o conteúdo que
produziram, em vez de espalhadas entre o código e uma ferramenta à parte.
