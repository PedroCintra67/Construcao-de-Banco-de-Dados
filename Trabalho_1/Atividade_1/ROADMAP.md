# Roadmap — Trabalho 1 CBD

Enunciado: `PROPOSTA.md`. Como compilar: `README.md`.
Este arquivo é a **única fonte de verdade sobre progresso**.

---

## Princípio de execução

O trabalho é escrito **uma seção por vez**, cada seção fechada de ponta a ponta
antes da próxima. Mas a **ordem de escrita não é a ordem do documento** — é a
ordem das dependências:

```
Etapa 0   decisões metodológicas        ← trava tudo; se mudar depois, invalida dados já coletados
   ↓
Etapa 1   Tabela 16.1 atualizada        ← dado bruto, verificável, alto risco de erro de IA
Etapa 2   Tabela de interfaces          ← idem
   ↓
Etapa 3   Fundamentos                   ← escrita apontando para números que já existem
Etapa 4   Impacto no Gerente de Armaz.  ← a seção que amarra hardware ao tema da disciplina
Etapa 5   Análises das duas tabelas
   ↓
Etapa 6   Introdução, metodologia, conclusão, considerações, resumo
Etapa 7   Slides
Etapa 8   Post-Mortem consolidado + revisão final
```

**Por que a Introdução vem no fim:** não dá para introduzir o que ainda não
existe. Escrever "este trabalho demonstra que…" antes de coletar os dados é como
o texto acaba prometendo uma conclusão que os números não sustentam.

**Por que as tabelas vêm antes dos Fundamentos:** com as tabelas prontas, os
Fundamentos podem apontar para números reais ("os três órdens de grandeza entre
a linha 1 e a linha 4 da Tabela X são o que justifica…") em vez de recitar o
livro. É a diferença entre um capítulo copiado e uma análise.

---

## Protocolo de revisão (vale para toda etapa)

Cada etapa termina com um **entregável revisável isoladamente**. O contrato:

1. **Uma etapa mexe em um arquivo/seção.** Diff pequeno, revisão possível.
2. **Nenhum número sem fonte e data na mesma linha.** Datasheet do fabricante
   para especificação; página de varejo para preço. Regra já estabelecida em
   `pesquisa/GUIA.md`.
3. **Coleta acontece em Markdown, não em LaTeX.** `pesquisa/tabelas.md` é a
   cópia de trabalho. A transcrição para `.tex` acontece **uma vez**, depois do
   aceite. Transcrever duas vezes é onde os números divergem.
4. **Ao fim de cada etapa, é declarado explicitamente:** o que não foi
   encontrado, o que foi estimado, e de onde veio a estimativa. Célula sem fonte
   fica marcada, nunca preenchida por plausibilidade.
5. **A revisão é por amostragem, não exaustiva.** Abrir 3–4 links por tabela e
   conferir. Se um errar, a etapa volta inteira.
6. **Erro pego vira linha no `postmortem.md` §4.** Isso não é retrabalho — é
   produto: o enunciado exige exatamente essa lista, e ela é a evidência mais
   forte de que houve revisão humana de verdade.
7. **Duas frases por célula, no máximo** — uma para o erro, uma para a
   correção. A tabela de erros é um índice, não um diário. O raciocínio mora em
   `pesquisa/DECISOES.md`; prosa só em §5, e só para **padrão**, nunca para
   caso isolado. Sem essa disciplina o post-mortem fica ilegível na Etapa 5.

---

## Etapa 0 — Fechar as decisões metodológicas

**Bloqueia todas as outras.** São decisões humanas, não delegáveis: cada uma
vira uma linha no `postmortem.md` §2, que é justamente o que o enunciado grada
como "quem decidiu o quê e por quê".

Saída: `pesquisa/DECISOES.md` + entradas no `postmortem.md`.

| # | Decisão | Por que importa |
|---|---|---|
| 0.1 | **Moeda e mercado** de referência do preço | Preço em BRL carrega imposto de importação e câmbio, ruído que não tem nada a ver com a tecnologia. Preço em USD é mais comparável e tem datasheet/varejo mais estável — mas é menos concreto para o leitor. |
| 0.2 | **Qual ponto da faixa** vira o preço/KB — menor, mediana ou média | A coluna preço/KB é um número único derivado de uma faixa. Sem essa regra declarada, a coluna não é reproduzível. |
| 0.3 | **KB = 1000 ou 1024 bytes** | Muda o preço/KB em 2,4%. Fabricante anuncia capacidade em base 10; usar KiB no denominador com capacidade em base 10 no numerador é inconsistente. |
| 0.4 | **Data de corte das cotações** | Uma data única para todas as linhas. Sem isso, a tabela mistura preços de semanas diferentes e não é uma fotografia de nada. |
| 0.5 | **Banda de pico ou sustentada** | Em SSD a diferença é grande: o pico é o cache SLC esvaziando, o sustentado é o que o SBD realmente vê numa carga de escrita longa. Escolha com consequência direta no tema da disciplina. |
| 0.6 | **O preço da mídia inclui o leitor?** | Um cartucho LTO custa dezenas de dólares; o drive custa milhares. Um jukebox é outra ordem de grandeza. Sem essa regra, a linha "Magnetic Tape" e a linha "Tape jukebox" não são comparáveis entre si nem com as outras. |
| 0.7 | **O que é "Access time" para um SSD em 2026** | Datasheets modernos publicam IOPS e latência a QD1, não "access time". O enunciado autoriza herdar o valor de 2014 — mas herdar, estimar a partir de latência QD1, ou declarar não encontrado são três posturas diferentes, e a escolha precisa ser defendida. |
| 0.8 | **Como tratar itens que não são interfaces** | HBA é um adaptador, NVMe é um protocolo, M.2 e U.2 são fatores de forma. O enunciado lista os três junto com USB e SATA, que são barramentos. Ver Etapa 2. |

- [x] **0.1** USD / mercado EUA / varejo on-line — moeda confirmada no livro, p. 545
- [x] **0.2** preço/KB como número único, no SKU de maior capacidade; faixa em nota — *revisada*
- [x] **0.3** KB = 1.000 bytes, com conversão explícita na linha de RAM
- [x] **0.4** janela de cotação 05–07/09/2026, com regra de escape para linhas sem preço público
- [x] **0.5** datasheet rotulado como pico; nota de sustentado só no SSD; MB/s = 10⁶ bytes/s
- [x] **0.6** leitor como custo fixo de entrada, fora da razão; cálculo de ponto de equilíbrio
- [x] **0.7** derivar **só** no disco magnético; herdar (†) nas demais — *revisada*
- [x] **0.8** coluna "camada" na Tabela 2, com valor duplo (entra na parte 1 da tabela partida)

**Etapa 0 fechada.** Registro completo com justificativas em
`pesquisa/DECISOES.md`; replicadas no `postmortem.md` §2. As decisões 0.2 e 0.7
foram revisadas depois de auditoria, e os defeitos estão registrados como erros
nº 2 e nº 3 no `postmortem.md` §4.

**Restrição herdada da 0.2:** cada linha da Tabela 1 precisa ser uma linha de
produto identificada, com SKU e capacidade explícitos — não uma faixa de
mercado genérica.

---

## Etapa 1 — Tabela 16.1 atualizada (Discussão 2, coleta)

7 linhas × ~7 campos, cada célula com fonte e data. É o trecho com **maior
risco de erro de IA de todo o trabalho** — preço é o dado mais fácil de
inventar e o mais fácil de contestar num debate.

Preenchimento em `pesquisa/tabelas.md` (Tabela 1). Subdividido para caber numa
revisão de cada vez:

- [x] **1a** — RAM, SSD, USB stick → `pesquisa/coleta/coleta-1a.md`
- [x] **1b** — Disco magnético, óptico → `pesquisa/coleta/coleta-1b.md`
- [x] **1c** — Fita, jukebox → `pesquisa/coleta/coleta-1c.md`
- [x] **Consolidação** — Tabela 1 completa em `pesquisa/tabelas.md`
- [x] **Conferência independente** — sessão separada, prompt em
      `pesquisa/prompts/prompt-conferencia.md`, resultado em `pesquisa/conferencia/conferencia.md`
- [x] **Correção dos 8 números** apontados pela conferência
- [x] **Lacunas de argumentação** — decisões 0.10(a), 0.10(b), 0.11 e 0.12
- [x] **Registro de fontes** do `GUIA.md` preenchido (43 entradas)
- [x] **Post-mortem** — erros nº 5 a 9, Prompt 2 e lição de 06/09

- [x] **Coluna de preço em faixa nas 7 linhas** — enunciado atendido
- [x] **Índice de inflação com fonte** — CPI-U 236,736 → 333,918, fator 1,4105
- [x] **$/GB de DRAM em 2014 de fonte externa** — $7,0656/GB (base McCallum)
- [x] **Reverificação do "preço de lista" do SSD** — divergência C4 **concedida**
- [x] **Preço do SKU de 256 GB** — tentado, **não obtido**; lacuna declarada

### 1d — LaTeX, em duas fases

- [x] **Fase A — só as tabelas.** Tabelas 2 e 3 do relatório preenchidas
      (partes 1 e 2 da Tabela 16.1 atualizada); notas de rodapé comprimidas
      (†, ‡, § na parte 1; a–f na parte 2); linha de metodologia no rodapé;
      **Apêndice A** com o registro de fontes e as lacunas declaradas.
      Compila limpo, 11 páginas, zero *overfull*, zero referência indefinida.
      Preâmbulo: acrescentada só a quebra de URL longa (sem pacote novo).
- [ ] **Revisitar a regra do melhor caso (decisão 0.2)** — em aberto por
      escolha do grupo. A regra fica como está; se aparecer versão melhor,
      trocar. Encaminhamento atual: o viés não está na coluna e sim na
      comparação com 2014, e some ao confrontar **melhor caso contra melhor
      caso implícito do livro** — como já se fez na linha de RAM ($20/GB).
      Alternativas descartadas: mediana da família (exige definir o item
      típico) e faixa mín.–máx. (embaralha a comparação entre tecnologias).
- [x] **Fase B — o texto em volta.** `§ Critérios de seleção`,
      `§ Cálculo do preço/KB`, `§ Análise das tabelas` e
      `§1.1 Metodologia e delimitações`. É onde entram o choque de oferta, a
      comparação real com 2014 e as categorias em retirada. **Achado em
      08/09, ao conferir o item 1 da Etapa 5: já estava escrita no `main.tex`,
      só não tinha sido marcada aqui.**

> Regra da Fase B: o relatório **não é registro das decisões**. Convenção
> entra em uma frase na metodologia; versão descartada não entra.

Pendências menores, que não bloqueiam o 1d e estão declaradas nos arquivos:
quantos drives acompanham o Qualstar Q80; se a porta de I/O consome 10 slots;
preço do SDCZ890 de 256 GB; trocar a compilação de DRAM de 2014 pela série
primária de Stanford.

### Achados da Etapa 1, a levar para o relatório

0. **A RAM encareceu em termos reais, nas duas leituras.** Com CPI-U (fator
   1,4105): servidor × servidor, **+4,8% real**; consumo × consumo com âncora
   externa de 2014, **+25,4% real**. O sinal não inverte por categoria — a
   objeção de que invertia vinha de comparar 2026 de consumo contra 2014 de
   servidor. É a única linha da tabela que não caiu.
1. **Choque de oferta de 2026.** WD esgotada de HDD para o ano todo; HDD +46%
   desde set/2025; DDR5 de ~$100 para $399–479. O mesmo part number de Exos M
   varia **1,88×** conforme estoque. A tabela é uma fotografia tirada durante
   uma crise, e isso contradiz *"Cost of storage is generally going down at all
   levels of this hierarchy"*.
2. **A coluna Access time é 100% herdada.** Nenhum fabricante das sete
   categorias publica hoje a grandeza que a tabela de 2014 pedia. SSD publica
   IOPS; HDD publica latência rotacional, não seek.
3. **A latência rotacional do HDD não mudou desde 2014** (4,16 ms, 7200 RPM).
   Todo ganho veio de densidade e taxa sequencial.
4. **Ler um disco inteiro passou de 11,1 h para 31,2 h** — crescimento de
   2,73× a 2,81×. Janela de rebuild de RAID e backup escalam com isso.
5. **Duas categorias em retirada:** arquivamento óptico profissional — a Sony
   encerrou o ODA e o Blu-ray gravável, e a **Pioneer encerrou a
   comercialização de drives ópticos**, dois fabricantes de referência saindo —
   e o pen drive de alto desempenho, absorvido pelo SSD com ponte USB (três
   produtos descartados por estarem fora de linha antes de achar um ativo).
6. **O `1,2 PB/s` do livro é um erro confirmado**, verificado contra o PDF. A
   origem fica **declarada como indeterminada**: a tentativa de explicá-lo por
   salto de prefixo foi descartada por anacronismo (LTO-10 é de 2025; a tabela
   é de 2014).
7. **Só 3 das 7 linhas publicam banda segregada** entre leitura e escrita — o
   enunciado manda dividir a coluna *"quando disponível a informação
   segregada"*, e na maioria das categorias ela não está. Publicam separado:
   SSD, USB stick e óptico. Não publicam: RAM, disco, fita e jukebox.

---

## Etapa 2 — Tabela de interfaces (Discussão 3, coleta)

27 linhas, mas dado **estável**: vem de especificação (USB-IF, SATA-IO, PCI-SIG,
T10, T11, IBTA, IETF), não de mercado. Trabalho único, não envelhece.

- [x] **2a** — Família USB → `pesquisa/coleta/coleta-2a.md` (7 linhas, pela 0.15)
- [x] **2b** — Família ATA: SATA 1/2/3, eSATA, SATA Express → `pesquisa/coleta/coleta-2b.md`
- [x] **2c** — Família SCSI: SCSI paralelo, SAS 1/2/3, NL-SAS → `pesquisa/coleta/coleta-2c.md`
- [x] **2d** — PCIe Gen 3/4/5, NVMe, M.2, U.2, HBA → `pesquisa/coleta/coleta-2d.md` (M.2 e U.2 desmembrados: 31 linhas)
- [x] **2e** — Transporte sobre rede: iSCSI, FC, FCIP, FCoE, InfiniBand, FireWire → `pesquisa/coleta/coleta-2e.md`
- [x] **Conferência independente da Tabela 2** — prompt em
      `pesquisa/prompts/prompt-conferencia-t2.md`, resultado em `pesquisa/conferencia/conferencia-t2.md`.
      6 divergências, 1 número errado em ~25 células recalculadas. Todas as
      correções aplicadas; erros nº 11 e 12 no post-mortem.
- [x] **2f** — Transcrição para `relatorio/main.tex` + `ref.bib`. Tabela 2 em
      duas partes (Tabelas 5 e 6), 31 linhas cada, mesma ordem; tabela das
      gerações do FC (Tabela 7) promovida conforme a 2ª exceção da 0.15;
      17 notas de rodapé; 10 especificações no `ref.bib`, citadas no texto;
      fontes e lacunas da Tabela 2 no Apêndice A. **Compila limpo: 23 páginas,
      zero erro, zero *overfull*, zero referência indefinida.**

> **Decisões fechadas em 06/09, durante a etapa:** 0.13 (duas colunas de
> taxa — sinalização e pós-codificação), 0.14 (portabilidade derivada de
> hot-plug + conector externo), 0.15 (uma revisão de especificação, uma
> linha — a tabela passa de 27 para 30) e 0.16 (tunelamento não gera camada
> dupla). Justificativas em `pesquisa/DECISOES.md`.

> **Decisão de autoria embutida aqui (ligada à 0.8):** a lista do enunciado
> mistura camadas. Uma coluna extra **"camada"** — barramento / protocolo /
> fator de forma / conector / transporte sobre rede — torna a tabela honesta e
> mostra que o grupo percebeu algo que o próprio enunciado não separa. É
> diferencial de nota e munição de debate. NL-SAS, listado no enunciado como
> sinônimo de SATA, também merece nota: é disco SATA com eletrônica SAS, não a
> mesma coisa.

---

## Etapa 3 — Fundamentos (Discussão 1)

Bibliografia: Silberschatz cap. 12, Elmasri cap. 16, Garcia-Molina cap. 13.
Escrito **depois** das tabelas, referenciando-as.

**Garcia-Molina não está no repositório e não foi citado em lugar nenhum.**
Quando o arquivo aparecer, o capítulo 13 entra e o texto é revisitado.

- [x] Hierarquia de memória
- [x] Disco magnético
- [x] Memória flash e SSD
- [x] Mídias ópticas e fita magnética
- [x] RAID — **curto e instrumental**: efeito na banda efetiva, penalidade de
      escrita e MTTF. Não enumerar níveis 0 a 6; isso é enchimento e não fala do
      Gerente de Armazenamento.
- [x] **Tarefa extra — Silberschatz §12.2 × Tabela 2.** Sete divergências, em
      `pesquisa/rascunhos/etapa-3-divergencias-12-2.md`. Recomendações aprovadas
      em bloco em 07/09.
- [x] **Transcrição para o `main.tex`**, numa passagem só: as cinco subseções
      mais quatro inserções em seções já escritas (D1, D3, D5 e a identificação
      do jukebox).
- [x] **Compilação de sintaxe**, em cópia fora do repositório, com `babel`
      trocado para inglês: 0 erros, 0 referências e citações indefinidas, e o
      mesmo único *overfull* que a versão anterior já tinha.
- [x] **Conferido no Overleaf** em 07/09: compila sem erro.
- [x] **Post-mortem da etapa:** Prompt 4 no §3 e a lição de 07/09 no §5; erro
      nº 13 no §4, com a coluna *quem corrigiu* ainda por confirmar.
- [ ] **Lacuna encontrada no §3 do post-mortem:** o prompt da conferência da
      Tabela 2 (06/09) nunca tinha sido registrado. Entrou como Prompt 3 com a
      parte factual preenchida; falta a linha *o que o grupo fez com isso*.

> Os Fundamentos medem **cerca de 4 páginas**, no teto. A primeira versão dava
> 4,5 e foi enxugada, inclusive cortando duas redundâncias com a
> `§ Análise das tabelas`.

### Achados da Etapa 3, a levar para a Etapa 8

1. **Silberschatz publica a taxa do SATA 3.0 em gigabytes onde a norma diz
   gigabits** (p. 562), e o erro é interno à própria frase. É a armadilha do
   fator 8 que motivou a decisão 0.13, cometida pelo livro-texto de referência.
   Elmasri, na p. 551, acerta.
2. **O teto de Fibre Channel do livro (12 GB/s) é o 128GFC, que são quatro
   pistas de 32GFC** — agregação de enlace, não geração mais rápida. Confirmado
   no *speedmap* da FCIA; a Tabela 7 ganhou nota de recorte.
3. **A coluna *Publicado* da Tabela 7 estava com a legenda errada.** A FCIA
   divulga o dobro (full-duplex); nossos números, por sentido, estão certos — e
   a prova saiu da coluna de sinalização, que existe por causa da 0.13. Segunda
   vez que aquela decisão paga.
4. **A linha *Tape jukebox* da Tabela 16.1 é o Sun SL8500**, descrito por
   Elmasri na p. 556 com "100,000 slots" e 2,1 exabytes. Identifica a origem da
   capacidade — e ela é de sistema, o que reforça a 0.11. **Não explica o
   `1,2 PB/s`**, que segue de origem indeterminada.
5. **O §12.2 nomeia sete interfaces**, e a lista de termos do capítulo, cinco.
   Dez itens do enunciado não aparecem lá. Dá fonte à coluna *camada*.

---

## Etapa 4 — Impacto no Gerente de Armazenamento do SBD

**A seção mais importante do trabalho.** O enunciado não pede "um estudo sobre
hardware de armazenamento" --- pede sobre *parâmetros para o Gerente de
Armazenamento do SBD*. A maioria dos grupos vai entregar um levantamento de
hardware e esquecer o SGBD. É aqui que se ganha ou se perde a diferença.

Amarras feitas, cada uma ligando um número das tabelas a uma decisão do SGBD:

- [x] Tamanho de bloco/página × geometria do dispositivo (setor 512e/4Kn, página
      e bloco de apagamento do NAND) --- transcrito, § 4.1, `\label{sec:pagina}`
- [x] Custo de I/O aleatório × sequencial e o que sobra do modelo clássico de
      otimizador quando o dispositivo é SSD --- transcrito, § 4.2,
      `\label{sec:custoio}`
- [x] Write amplification, TRIM e o efeito de escrita de log/WAL em flash ---
      transcrito, § 4.3, `\label{sec:writeamp}`
- [x] Buffer manager e política de substituição diante da hierarquia atualizada
      --- transcrito, § 4.4
- [x] Latência da interface (Etapa 2) × latência da mídia (Etapa 1) --- em que
      ponto a interface deixa de ser o gargalo --- transcrito, § 4.5
- [x] Onde fita e óptico ainda cabem: arquivamento, retenção, air gap ---
      transcrito, § 4.6

**Tarefa extra realizada antes da 4.1** (não prevista neste Roadmap original):
a mesma grandeza de bloco/página levantada em quatro granularidades e quatro
fontes (SGBD, disco, setor físico, NAND), com divergências entre fontes
explicitamente não reconciliadas, em `pesquisa/rascunhos/etapa-4.md`, seção
"Tarefa extra". Quatro decisões de terminologia/citação tomadas pelo Daniel em
08/09 (todas a opção recomendada) registradas na mesma seção.

- [x] **Pendências consolidadas em 08/09** --- 18 itens ao final das seis
      subseções em `pesquisa/rascunhos/etapa-4.md`. Os 13 de lacuna de fonte
      ficam registrados como limitação, sem ação. Os 5 pedidos de aval sobre
      prática de redação/citação foram decididos pela IA a pedido do Daniel
      (mantidos como estavam, exceto o 4.1, que virou nota de rodapé) --- ver
      "Decisões tomadas por mim sobre as 5 pendências" em
      `pesquisa/rascunhos/etapa-4.md`. Nenhuma das 5 foi considerada erro
      factual; nenhuma entrou no `postmortem.md`.
- [x] **Rótulos LaTeX**: `sec:pagina`, `sec:writeamp`, `sec:custoio` (criados
      pelos rascunhos desta etapa) e `sec:impacto` (bug pré-existente,
      anterior a esta etapa) --- os quatro adicionados ao `main.tex` na
      transcrição de 08/09.
- [x] Transcrição para o `main.tex` --- feita em 08/09, as seis subseções no
      lugar dos seis `% >>>`
- [x] Compilação de sintaxe --- **tentativa com `tectonic` pedida pelo
      Daniel não funcionou neste ambiente**: o binário foi baixado e roda,
      mas o "bundle" do TeX Live que o tectonic busca on-demand
      (`relay.fullyjustified.net`) está fora da lista de domínios liberados
      para rede neste ambiente de nuvem (mesmo bloqueio que já impediu
      instalar o pacote de idioma português via CTAN). Comando a rodar por
      fora, onde a rede não tem essa restrição: `tectonic relatorio/main.tex`.
      Como alternativa, compilei com `latexmk`/`pdflatex`, em cópia fora do
      repositório, `babel` trocado para inglês (mesmo recurso da Etapa 3):
      **0 erros, 0 referências e citações indefinidas** (as quatro que
      faltavam foram resolvidas pelos rótulos acima), 90 avisos de
      *overfull*/*underfull* --- a mesma contagem da versão anterior, ou
      seja, a Seção 4 não introduziu problema novo de formatação. **34
      páginas.**
- [ ] Conferido no Overleaf --- ou, preferencialmente, com `tectonic` local,
      onde a rede alcança `relay.fullyjustified.net` sem a restrição deste
      ambiente
- [ ] Post-mortem da etapa

> **Contagem de página, 08/09**: compilação da Seção 4 já transcrita, fora do
> repositório, `babel` em inglês pela mesma razão da Etapa 3 (falta o pacote
> de idioma português neste ambiente, sem rede para instalá-lo) --- **34
> páginas**, contra **27** da versão anterior (placeholders vazios): a Seção
> 4 acrescenta cerca de **7 páginas**. Ainda não é a contagem oficial --- o
> `babel` em inglês muda quebra de linha e hifenização frente ao português.
> Contagem oficial na compilação real do Daniel, em português (Overleaf ou
> `tectonic` local).

---

## Etapa 5 — Análises das tabelas

- [x] Análise da Tabela 16.1 atualizada — o que mudou desde 2014, e o que a
      razão preço/KB revela que a tabela original não mostrava. **Conferido em
      08/09: já está feita.** É o `\subsection{Análise das tabelas}`
      (`sec:analise_tabelas`, `main.tex`, linhas ~1223–1369) — cobre o choque
      de oferta, a Tabela~`tab:variacao` (variação nominal × real 2014–2026),
      o achado da RAM em termos reais (o que a razão preço/KB revela e a
      tabela original, em nominal, não mostrava), a queda pequena do disco, o
      *access time* integralmente herdado, a latência do disco parada frente
      ao tempo de varredura triplicado, as duas categorias em retirada, o
      ponto de equilíbrio da fita e a raridade da banda segregada. Nada de
      pontual faltando; nenhum texto novo escrito para este item.
- [x] Análise da tabela de interfaces — aceita e transcrita em 08/09 para
      `\subsection{Análise}` (`main.tex`, dentro de `sec:interfaces`).
      Rascunho de origem em `pesquisa/rascunhos/etapa-5.md`. Achado do
      NL-SAS/Elmasri (p.~551) também aceito como terceiro erro de livro,
      acrescentado a `\section{Considerações e dúvidas em aberto}`, logo após
      o erro de unidade do SATA 3.0 em Silberschatz.
- [x] Compilação de sintaxe --- cópia fora do repositório, `babel` em inglês
      (mesmo recurso das Etapas 3 e 4): **0 erros, 0 referências e citações
      indefinidas**, 90 overfull/underfull (mesma contagem da Etapa 4 --- a
      Etapa 5 não introduziu problema novo de formatação). **36 páginas**,
      contra 34 antes desta etapa.
- [x] Conferido --- Daniel compilou localmente em português; `main.pdf` no
      repositório bate com a compilação de sintaxe desta etapa: **36
      páginas**.
- [x] Post-mortem da etapa --- Prompt 5 em §3, erro nº 14 já em §4.

**Etapa 5 fechada.**

---

## Etapa 6 — Molduras do documento

Tudo escrito de uma vez, no fim, porque tudo aqui é resumo do que já existe.

- [x] Metodologia e delimitações — parágrafo novo consolidando 0.13, 0.14 e
      0.17 (convenções transversais da Tabela 2), logo após "Tempo de
      acesso". 0.8, 0.12, 0.15 e 0.16 ficam só onde já estavam (mesmo
      precedente de 0.2 e 0.9 para a Tabela 1) — decisão do Daniel, 08/09.
- [x] Considerações e dúvidas em aberto — quarto parágrafo, o achado nº 2 da
      Etapa 3 que tinha ficado de fora (Silberschatz, "1,6 a 12 GB/s" no
      Fibre Channel = 128GFC, agregação de 4 pistas, não geração mais
      rápida). Os outros quatro achados já estavam.
- [x] Conclusão — escrita do zero, cinco `\paragraph` juntando RAM em termos
      reais, inversão do gargalo disco×SSD, latência parada × varredura
      triplicada (efeito no RAID), ponto de equilíbrio da fita, e a leitura
      de camada/portabilidade/alcance das interfaces (Etapa 5), fechando
      com síntese para o Gerente de Armazenamento. Nenhum número novo.
- [x] Introdução — escrita depois da Conclusão. Objeto de estudo, as três
      Discussões da `PROPOSTA.md` e a ordem de exposição do relatório, sem
      adiantar resultado. Nota de rodapé sobre o Garcia-Molina não citado
      **decidida fora do texto** — lacuna registrada só nos arquivos
      internos do repositório.
- [x] Resumo (último de todos) — um parágrafo, ~230 palavras, comprimindo os
      mesmos cinco fios da Conclusão.

Rascunho completo em `pesquisa/rascunhos/etapa-6.md`, com a conferência de
cada item contra o texto já existente e os pontos que precisaram de decisão
do Daniel. Transcrito para o `main.tex` em 08/09, numa passagem só, depois
do aceite dos cinco itens.

**Contagem de páginas acrescentadas** (estimativa, compilação de sintaxe
ainda por rodar): Metodologia < 1/2 página; Considerações ~1/4 página;
Conclusão ~1 página; Introdução ~1/2–3/4 página; Resumo < 1/2 página —
**total de ~2,5 a 3 páginas**, contra as 36 da Etapa 5. Contagem oficial
sai só da compilação real do Daniel, em português.

**Compilação de sintaxe --- 08/09.** Pela primeira vez desde a Etapa 4,
`tectonic` funcionou neste ambiente (o bloqueio de rede para
`relay.fullyjustified.net`, registrado nas Etapas 3 e 4, não se repetiu
hoje): `tectonic relatorio/main.tex`, direto no repositório, sem precisar de
cópia externa nem de trocar o `babel` para inglês --- ou seja, a primeira
compilação de sintaxe desta etapa em **português**, no mesmo `babel` do
documento final. **0 erros, 0 referências e citações indefinidas** (única
linha de "erro" no log é um aviso de `Fontconfig` do sistema, sem relação
com o LaTeX), mesma quantidade de avisos de *overfull*/*underfull* na faixa
já observada nas etapas anteriores. Não foi possível extrair a contagem de
páginas neste ambiente (sem `pdfinfo`/`mutool`/`qpdf`/Python instalados, e o
PDF gerado usa fluxos comprimidos que impedem contar via `grep`) --- a
contagem oficial segue dependendo da compilação do Daniel.

**Etapa 6 fechada**, pendente de: conferência do Daniel (idealmente com
`tectonic` local, contagem de páginas) e post-mortem da etapa (Prompt 6 em
`postmortem.md` §3).

## Etapa 6.1 — Ajustar documentos LaTeX

- [x] Trocar texto muito topicado por texto mais prosado quando fizer sentido. Não gosto que tudo seja explicado em tópicos, terminados com ponto final (o começo dos tópicos começando com uma frase curta com ponto final). Às vezes vale mais a pena ter algumas subseções, subsubseções e fazer um texto mais coeso e prosado. 
- [x] Remover "frases de efeito" desnecessárias do final de tópicos parágrafos. Muitas vezes, não adicionam em nada e deixam o texto com uma cara de IA muito clara
- [x] Procurar skills e referências para fazer o texto mais didático. Isso serve tanto para quem for corrigir o trabalho quanto para o meu grupo. Nosso trabalho tem que ser uma referência que a gente possa ler e entender o assunto.
      **Absorvido pelos Passes 2, 3 e 5 e pelo teste de autonomia** — não foi
      uma ação isolada, ver rascunho.
- [x] Verificar se vale a pena ter um glossário que englobe o jargão técnico mais difícil desse assunto.
      **Sim** — lista de siglas e termos construída, antes do Resumo.
- [x] Cortar partes do texto e observações irrelevantes.
      Releitura completa não achou nada para cortar — texto já enxuto dos
      passes anteriores.
- [x] Procurar imagens interessantes para o trabalho (hierarquia de memória, etc.). Com certeza poderíamos fazer alguns gráficos, que ficariam bons nos slides, também. Cuidado pra não overshoot aqui e acabar fazendo algo cheio de imagens que não agregam valor. Vamos começar pensando no mínimo possível, e ir vendo como vai ficando. A ideia é que imagens nos ajudem a reduzir o texto, já que representações visuais diminuiriam a necessidade de texto explicativo e expositivo.
      Duas candidatas propostas e aprovadas; produção vai para a **Etapa
      6.2** (abaixo).
- [x] Corrigir esse feedback: "acho que temos referências demais (no texto, como [1], número de página). acho legal usar o livro como referência e devemos continuar assim, mas você cita páginas e o livro tantas vezes que fica difícil ler. como referenciamos no final, não acho necessário termos isso aqui. 
% pensando bem, podemos manter isso até a etapa final (onde eu dou uma revisada no latex, etc.). assim as rodadas de revisão sabem onde procurar info. essa é a decisão."
      **Decisão já tomada, sem ação agora** — ver nota acima; não mexer nas
      citações nesta etapa.

**Itens sugeridos pelo Claude em 08/09, a pedido do Daniel ("outras melhorias
de texto") — mesmo critério dos sete acima: servir a quem vai ler o trabalho
para aprender, não só a quem vai corrigi-lo.**

- [x] **Leitura corrida, do início ao fim, antes de qualquer edição.** Não é
      para conferir número — é para achar o que só aparece lendo em
      sequência: transição que não flui entre seções escritas em sessões
      diferentes, referência para uma seção que o leitor ainda não viu,
      comentário `% >>>` que sobrou de etapa anterior. Serve de mapa para os
      itens seguintes; não editar durante esta leitura, só listar.
- [x] **Terminologia consistente.** O mesmo conceito herdou nomes diferentes
      de etapas/sessões diferentes ao longo do texto (ex.: "tempo de
      acesso" e "access time"; "banda", "largura de banda" e "taxa de
      transferência"). Escolher um nome por conceito e aplicar do início ao
      fim — busca simples, não reescrita de conteúdo.
- [x] **Termo técnico definido na primeira aparição**, mesmo que o glossário
      do item acima exista — TRIM, WAL, FTL, IOPS, QD1, 8b/10b, MTTF/MTTR e
      afins. Glossário é para consulta pontual; a definição inline é para
      quem lê do começo ao fim sem parar.
- [x] **Teste de autonomia do Resumo + Introdução + Conclusão.** Alguém do
      grupo que só tiver tempo para essas três partes precisa sair sabendo o
      que o trabalho encontrou, sem abrir o corpo do texto. Se não sair, é
      sinal de que uma das três está fazendo o trabalho de outra seção (ou
      nenhuma das três está fazendo o dela).

Rascunho completo, passe por passe, em `pesquisa/rascunhos/etapa-6-1.md`,
com exemplos de antes/depois e o relatório consolidado (Item 11).

**Compilação --- verificação final.** 0 erros, 0 referências indefinidas,
96 avisos de *overfull*/*underfull*, **40 páginas** (era 40 no início da
etapa; caiu para 39 depois do Passe 3, que removeu espaçamento de
`\paragraph{}`; voltou a 40 com a lista de siglas, uma página nova de
material pré-textual).

**Decisões do Daniel ao fechar a etapa:**
- SKU do disco citado com números diferentes em Fundamentos (30 TB) e
  Análise das tabelas (32 TB) --- mantido como está; a Conclusão já
  resolve a ambiguidade para quem lê o documento inteiro.
- "hot-plug" na Conclusão, sem tradução ao lado --- mantido em inglês.

**Etapa 6.1 fechada.** Nenhuma pendência aberta.

## Etapa 6.2 — Imagens

Duas imagens aprovadas na Etapa 6.1 (Item 8), pelo critério do Daniel:
imagem substitui texto explicativo, não decora ao lado dele. O lugar de
cada uma já está marcado no `main.tex` com um comentário
`% >>> IMAGEM (Etapa 6.2)`.

- [x] **Hierarquia de memória** --- duas escadas lado a lado: preço/KB
      (Tabela~atual\_b) e tempo de acesso (Tabela~atual\_a), mostrando o
      descompasso de degraus entre as duas ordens (138$\times$/3,4$\times$/
      6,5$\times$ contra 1.667$\times$/200$\times$/mil-a-oito-mil$\times$).
      Substitui os dois parágrafos de "degraus" da subseção Hierarquia de
      memória. Fonte: dados já publicados neste trabalho --- **não** copiar
      figura do livro, nenhum dos dois apresenta a hierarquia como diagrama
      pronto. Feita no Claude Design (pirâmides de altura igual, o
      multiplicador vem só do rótulo), fundo branco puro, EB Garamond +
      Lato (fonte dos slides).
- [x] **Utilização da interface por geração** (disco e SSD) --- gráfico de
      barras, eixo horizontal = geração de interface (SATA 1.0 a SAS-3;
      PCIe 3.0/4.0/5.0), eixo vertical = \% de utilização da banda da mídia
      sobre a banda da interface, linha de 100\% marcada. Substitui a
      sequência de seis percentuais em prosa na subseção "Latência da
      interface e latência da mídia". Fonte: Tabelas~atual\_b e
      interfaces\_b, já publicadas. Mesmo tratamento visual da imagem
      anterior (fundo branco, EB Garamond + Lato).
- [x] Inseridas em `main.tex` nos dois pontos marcados (`fig:hierarquia`,
      `fig:interfaces`), com o texto que cada imagem substitui cortado
      conforme o proposto no rascunho, e os comentários `% >>> IMAGEM
      (Etapa 6.2)` removidos.
- [ ] Recompilar (ambiente do Daniel, `tectonic`) e reportar erros,
      referências indefinidas, *overfull*/*underfull* e contagem de
      páginas --- mesmo protocolo de verificação da Etapa 6.1. Um problema
      de ambiente (resíduo de `.aux`/`.toc` de uma compilação anterior
      quebrada, causando erro de babel `language 'nil'`) já foi
      diagnosticado e corrigido em 09/09; falta o relatório final desses
      números para fechar a etapa.

Critério completo de escolha, fontes descartadas e o porquê, em
`pesquisa/rascunhos/etapa-6-1.md`, Item 8. Rascunho desta etapa vai em
`pesquisa/rascunhos/etapa-6-2.md`.

## Etapa 7 — Slides

Derivados do relatório pronto, não escritos em paralelo. O esqueleto original
tinha 19 slides, rascunhado antes de o relatório existir; comparado contra o
`main.tex` fechado, faltava a seção "Impacto no Gerente de Armazenamento"
(o eixo do trabalho) e o limite de 15s/slide do Daniel forçou separar cada
achado em um slide só. Ficou em 31 slides, 5 seções. Decisão completa em
`pesquisa/rascunhos/etapa-7.md`.

- [x] Folha de rosto com nomes e DREs — copiados do `\author` do `main.tex`
      (fechado); DREs de Jeson/João/Pedro confirmados corretos pelo Daniel
- [x] Reduzir cada tabela ao recorte que se lê a distância — Tabela 16.1 em
      4 colunas (7 linhas); Interfaces em 5 colunas (7 de 31 linhas)
- [x] Notas de apresentador — em todo slide de conteúdo, não só nos de tabela
- [x] Slide "Post-mortem: uso de IA" — escrito na Etapa 8, depois da Seção
      Post-Mortem do `main.tex` estar preenchida (ver Etapa 8)
- [x] `npm run export` — confirmado sem erro (31 páginas); rodado no ambiente
      de nuvem porque este dispositivo bloqueia o download do Chromium do
      Playwright (`cdn.playwright.dev` fora do allowlist de rede) — falta
      `npx playwright install chromium` funcionar aqui, ou liberar a rede,
      pra rodar localmente
- [x] Correções de formatação apontadas pelo Daniel na revisão do PDF —
      fonte (Lato/EB Garamond/Fira Code caíam pra fonte genérica por bloqueio
      de rede a `fonts.googleapis.com`, corrigido com `@fontsource/*`
      auto-hospedado), espaçamento vertical (layout `default` não
      centralizava), capa cortando conteúdo, e imagem minúscula em
      "Hierarquia de memória"/"O gargalo é do par" (trocado pra
      `layout: figure`). Detalhe completo em
      `pesquisa/rascunhos/etapa-7.md` (seção "Segunda rodada").

---

## Etapa 8 — Post-Mortem e fechamento

O `postmortem.md` é preenchido **continuamente**, a cada etapa. Esta etapa é só
a consolidação para o LaTeX.

- [x] Consolidar `postmortem.md` → seção Post-Mortem do `main.tex` e slide
      "Post-mortem: uso de IA" --- prompt de abertura em
      `pesquisa/prompts/prompt-etapa-8.md`. A exceção desta etapa (tabela
      `tab:autoria` só com a linha do Daniel, porque a instrução era não
      inventar) **foi fechada na Etapa 10**: o Daniel escreveu a divisão em
      11/09 e ela está nos três lugares --- `postmortem.md` §1, `tab:autoria`
      do `main.tex` e o slide "Divisão de responsabilidades". `main.tex`
      recompilado (ambiente de nuvem, 46 páginas, 0 erros/referências
      indefinidas --- este dispositivo segue sem `texlive-lang-portuguese`
      instalado, sem `sudo` disponível para corrigir). `npm run export` dos
      slides **não verificado**: o bloqueio de rede a `cdn.playwright.dev` da
      Etapa 7 se repetiu também no ambiente de nuvem desta vez (detalhe em
      `pesquisa/rascunhos/etapa-8.md`).
- [x] `\title` e `\author` com nomes completos e DREs
- [x] Mesmos nomes e DREs no primeiro slide — DREs de Jeson/João/Pedro
      confirmados pelo Daniel na Etapa 7
- [x] Buscar `% >>>` no `main.tex` — nada pode sobrar (zero desde a Etapa 10)
- [ ] Folha de rosto avulsa: página 1 do `main.pdf`
- [ ] Revisão cruzada entre integrantes

---

## Etapa 9 — Revisão final do relatório

Origem: revisão externa do relatório (sessão sem contexto do repositório,
10/09) + triagem feita com o Daniel na mesma data. **Princípio: cortar e
corrigir, nunca acrescentar** — as duas exceções estão declaradas em 9.6 e
dependem de decisão.

Ordem de execução: 9.1 antes de tudo (é a única que mexe em conclusão),
depois 9.2 (mecânico, sem risco), depois 9.3 (o grosso do trabalho), 9.4 por
último.

### 9.1 Coerência da linha da RAM — **decidido: converter os dois lados**

O `main.tex` publica dois valores para o mesmo preço/GB de memória:
`27,526` na Tabela 3 (linha 1317) e na Figura 1, contra `29,556` na Tabela 4
(linha 1386), sem nota que explique. A Tabela 3 e a Figura seguem a regra de
§1.1 (RAM convertida de base 2); a Tabela 4 não.

As duas convenções consistentes dão **alta real**. Só a leitura misturada
— 2026 convertido contra 2014 anunciado — produz queda, e é essa que o
documento hoje deixa disponível para um leitor adversário:

| Convenção | 2014 | 2014 corrigido | 2026 | Variação real |
|---|---|---|---|---|
| Convertida dos dois lados (1 TB de 2014 = 1 TiB) | 18,190 | 25,657 | 27,526 | **+7,3%** |
| Anunciada dos dois lados (Tab. 4 hoje) | 20,000 | 28,210 | 29,556 | +4,8% |
| Misturada (Tab. 4 contra Tab. 3) | 20,000 | 28,210 | 27,526 | −2,4% |

A diferença entre +7,3% e +4,8% é só resíduo de prefixo binário
(GiB/GB = 1,0737; TiB/TB = 1,0995).

- [x] Tabela 4, linha 1386: `20,000` → `18,190`; `28,210` → `25,657`;
      `29,556` → `27,526`; `+4,8%` → `+7,3%`
- [x] Nota da Tabela 4: declarar que a linha da RAM aplica a conversão de
      base 2 de §1.1 **nos dois lados** (o "1 TB" de 2014 lido como 1 TiB =
      1.099,5 GB) e registrar que, sob capacidade anunciada dos dois lados,
      o resultado é +4,8% — **nenhuma convenção consistente produz queda**.
      É o que blinda o achado no debate.
- [x] §2.1 (linha ~388): "subiu 4,8%" → 7,3%
- [x] §4.4 (linha ~1400): "4,8% em doze anos; em valores nominais, 47,8%"
      → 7,3% e 51,3%
- [x] Tabela 3, linha 1317: anotação `16 GB --- $472,90` → `16 GiB (17,18
      GB) --- $472,90`. Hoje 472,90 ÷ 16 **não** reproduz 27,526 — é o que
      um avaliador usaria para dizer que a célula está errada.
- [x] **Não tocar:** coluna preço/GB da Tabela 3 e Figura 1 (`×138` segue
      correto). Decisão do Daniel, e a opção escolhida a preserva.
- [x] Conferir arrasto: `pesquisa/conferencia/conferencia.md` linha 395
      (traz 29,5563) e `slides/` (buscar 4,8%)
- [ ] Decidir se vira linha nova em `postmortem.md` §4 (é inconsistência do
      documento, não erro de dado — a tabela de lá é de erros da IA)

### 9.2 Erros pontuais — mecânico, sem risco

- [x] Linhas 648, 741 e 819: `A Seção~\ref{sec:impacto}` está **dentro** da
      Seção 3 — a seção referencia a si mesma. Trocar por referência à
      subseção certa (write amplification / buffer manager) ou eliminar a
      frase junto com 9.3
- [x] Linha 918: `93,3%` creditado à `tab:interfaces_a`, que não tem coluna
      de taxa. O número sai do cruzamento Tabela 3 × Tabela 6; o lugar
      natural é a Figura 2
- [x] "31 interfaces" → "31 linhas"/"31 itens" nas linhas 160 (Resumo), 972,
      1766 e 2524 — hoje contradiz §5.2 ("sete das 31 linhas não são
      interfaces"), que é achado do próprio trabalho. Conferir cada contexto
      antes de trocar
- [x] §8.2, linha 2151: "no cálculo do preço por KB" — o documento publica
      em GB desde §4.2. Alinhar
- [x] Conferir se a nota da Tabela 3 (275 MB/s no 30 TB, 285 no 32 TB) já
      cobre a coexistência de 30,3 h em §2.2 e 31,2 h em §4.5. Se cobrir,
      nada a fazer

### 9.3 Redução de volume — **decidido: agressivo**

Alvo: 46 páginas → ~40, sem perder conteúdo.

- [x] **Frases de roteamento** (corte mais barato, maior efeito): 14
      ocorrências de `A Seção~\ref{...}` + "retoma o ponto" / "já
      registrado" / "como a Seção X mostrou". Eram andaime enquanto o texto
      era escrito por etapas; no documento fechado o leitor não precisa
- [x] **Introdução:** a ordem de exposição é declarada três vezes (bullets,
      "A ordem de exposição segue...", "Este relatório segue, portanto, a
      ordem:"). Fica uma
- [x] **Conclusão:** recapitula §2–§5 quase integralmente, em duas páginas,
      com o Resumo fazendo o mesmo movimento na p. 4. Reduzir a uma
- [x] **§5.2 × §5.3:** NL-SAS, camada, alcance vs. codificação e
      latência-como-resultado aparecem nas duas, e NL-SAS reaparece em §7.
      É o assunto mais repetido do relatório
- [x] **§7 × §8.6:** os quatro erros de livro-texto aparecem duas vezes.
      Escolher um lugar e cruzar com referência
- [x] **Números que circulam demais:** 45,8%/93,3% (§2.2, §2.3, §3.5, §6);
      30,3 h (§2.2, §2.5, §3.6, §6); 12 cartuchos/360 TB (§2.4, §3.6, §4.5,
      §6). Cada retorno se justifica sozinho; somados, dão eco

### 9.4 Log dos prompts — **decidido: excerto no corpo, não apêndice**

Fecha o item (i) do Post-Mortem no literal sem as 8–10 páginas de apêndice
integral (~1 a 1,5 página).

- [x] Definir `promptstyle` no preâmbulo, derivado do `mystyle` já existente
      (linhas 42–64, hoje **carregado e nunca usado**): sem `numbers=left`,
      `basicstyle=\ttfamily\scriptsize`, e mapa `literate` para acentuados
      — `listings` + `inputenc utf8` engasga em acento
- [x] Um bloco por prompt na §8.4, ≤ 8 linhas, cortes marcados com `[...]`
- [x] Abertura da §8.4 declara: são **excertos literais**, não paráfrase, e
      o texto integral está em `pesquisa/prompts/`
- [x] Prompt 1 não tem texto literal (o `postmortem.md` registra que foram
      várias iterações e o que existe é declaração de objetivo). Rotular
      como tal, não maquiar de excerto

### 9.5 Fora de escopo — decidido **não fazer**

| Item | Por quê |
|---|---|
| Coluna preço/KB na Tabela 3 | Decisão do Daniel: mantida só a justificativa de §4.2. O ajuste de §8.2 (9.2) tira a contradição interna que sobrava |
| Trocar dispositivos por causa do *access time* | A defesa é o próprio enunciado: a cláusula "se não for encontrado, manter o valor da Tabela 16.1" está no mesmo bloco da cláusula de seleção e seria letra morta se a seleção fosse estrita. §1.1 e §4.4 já registram. **Zero edição** — o que falta é a resposta falada para o debate |
| Apêndice com os 17 erros | Decisão do Daniel. A Tabela 9 agrupada por padrão permanece como está |

### 9.6 Acréscimos em aberto — dependem de decisão

Os dois únicos itens que **aumentam** o texto. Ambos pequenos.

- [ ] **Garcia-Molina em §1.1 Delimitações** — uma frase dizendo que a
      bibliografia foi restrita às duas obras atreladas à tabela atualizada.
      Hoje a justificativa existe só na §8.4 (Prompt 4), onde o avaliador
      pode não chegar
- [ ] **Ligação Discussão 2 → 3** — tabelinha de sete linhas mapeando cada
      dispositivo adotado à interface que usa (RAM→canal DDR5, SSD→PCIe
      5.0×4/NVMe, pen drive→USB 3.2, disco→SATA 3.0, óptico→USB do gravador,
      LTO-10→SAS, Q80→SAS/FC). Hoje a ligação existe só para dois
      dispositivos (§3.5), e o enunciado formula a Discussão 3 exatamente
      como "interfaces entre os dispositivos citados anteriormente e o
      sistema computacional"

### 9.7 Verificação de fechamento

- [x] `latexmk` limpo: **0 erros, 0 referências ou citações indefinidas**;
      1 *overfull hbox* de 15 pt na tabela de siglas, pré-existente
- [x] `grep` por resíduo: `4,8`, `29,556`, `28,210`, `20,000`, "31 interfaces"
      --- nenhuma ocorrência
- [x] Contagem de páginas antes e depois
- [x] Nenhum `% >>>` novo: seguiam os 5 do bloco único de `tab:autoria`,
      removidos na Etapa 10 quando a tabela foi preenchida

### 9.8 Segunda rodada de corte --- revisão de deleção (10/09)

Origem: segunda revisão externa, focada em deleção. Triagem com o Daniel:
executados os níveis A (menos o Apêndice A, que ele descartou por não ser
corpo) e B; nível C não executado.

**Feito**

- [x] §8.6, primeiro parágrafo apagado --- repetição literal da abertura de
      §8.1 (``a maior parte do trabalho de cada etapa foi seguir o que já
      estava montado, não redecidir a cada passo'', nas duas), mais a terceira
      aparição do descarte da primeira rodada de pesquisa
- [x] §3.2 --- parágrafo do $f^\ast$ condensado (22 → 13 linhas). O resultado
      (janela 1,5× a 4× mais larga no SSD) e a origem da calibração continuam
      declarados; saiu a tabela de valores intermediários. Os dois parágrafos
      sobre o disco sem $t_S$ e o SSD a QD-256, que são achado do grupo,
      **mantidos**
- [x] §3.4 --- os dois parágrafos de resenha (LRU/MRU/*toss-immediate*/Hot
      Set/Domain Separation) fundidos em um (31 → 21 linhas). Não apagados: são
      a premissa do argumento de preço que vem logo depois
- [x] §3.6 --- reduzida aos dois pontos do trabalho, a restauração em 20,8 h
      contra 30,3 h de reconstrução e o WORM como imutabilidade de hardware
      (75 → 54 linhas); saiu a sobreposição com §2.4 e §2.5
- [x] §3.1 --- divergência entre os livros sobre bloco de SO reduzida ao fato
      (é achado, não digressão) e nota do 128 × 4.096 encurtada

**Rejeitado, com motivo**

| Proposta | Por quê |
|---|---|
| Apagar os blocos de §1.1 (convenções de interface, preço/GB) | Desfaria decisão do Daniel de 08/09, registrada em `pesquisa/rascunhos/etapa-6.md` item 1, tomada com o **mesmo critério** que o revisor invoca --- e que já excluiu 0.15 e 0.16 por ele. O parágrafo de preço em §1.1 já é ponteiro para §4.2 |
| Reduzir o fecho de §2.2 a um ponteiro | As 30,3 h (30 TB, 275 MB/s) e as 31,2 h (32 TB, 285 MB/s) **não são a mesma conta**. O ponteiro apontaria para outro número, e §2.5 e §3.6 dependem das 30,3. É o erro nº 13 do post-mortem tentando voltar |
| Reduzir a regra 16/17 a uma frase de nota | 9 linhas pelo achado que denunciou o erro do 32GFC na conferência interna |
| Cortar dois dos quatro achados de §7 | Rende ~0,3 página e desmancha o conjunto ``quatro erros na bibliografia da disciplina'' |

**Resultado medido**

| | Total | Corpo (§1--§7) |
|---|---|---|
| Antes de toda a Etapa 9 | 46 | 29 |
| Depois de 9.1--9.4 | 47 | 29 |
| Depois de 9.8 | **46** | **28** |

**Taxa de conversão medida: ~55 linhas de fonte por página.** Duas rodadas
confirmam: 55 linhas cortadas renderam 0 página; 57 linhas renderam 1. Corte
abaixo desse limiar não move a contagem, e a densidade por página do corpo
(medida no PDF) não tem espaço em branco a recuperar --- as páginas menos
cheias são as de tabela e figura. Levar o corpo de 28 para ~24 exige ~220
linhas, ou seja, apagar subseção inteira. Não executado.

**Resultado (10/09, compilado no ambiente de nuvem com `latexmk`):**

| Versão | Páginas |
|---|---|
| Antes da Etapa 9 | 46 |
| Com 9.1 a 9.3 (só os cortes) | 46 |
| Com 9.4 (excertos de prompt) | **47** |

**O corte não moveu a contagem.** Foram ~55 linhas de fonte a menos
(≈0,8 página de prosa), abaixo do limiar para eliminar uma página inteira; os
sete excertos de prompt somaram ~2. Onde as páginas realmente estão, pelo
`main.toc`:

| Seção | Páginas |
|---|---|
| Capa, sumário e siglas | 3 |
| 1 Introdução | 2 |
| 2 Fundamentos | 4 |
| 3 Impacto no Gerente de Armazenamento | **8** |
| 4 Atualização da Tabela 16.1 | 6 |
| 5 Comparação entre interfaces | 6 |
| 6 Conclusão | 2 |
| 7 Considerações e dúvidas em aberto | 1 |
| 8 Post-Mortem | 7 |
| A Registro de fontes | 7 |

Chegar a ~40 páginas exige cortar parágrafo ou subseção inteira em §3, §8 ou
no Apêndice A --- não mais frases avulsas. **Decisão do Daniel, não
executada.**

---

## Enxugamento proposto para o `main.tex`

Sugestões feitas cedo (antes da Etapa 3); status na Etapa 8:

| Seção | Proposta | Status |
|---|---|---|
| 2.6 *Ressalvas metodológicas* | **Fundir** com *Metodologia e delimitações* (§1.1) | **Feito** — não existe mais como subseção própria; o conteúdo está em §1.1. |
| *RAID* | **Manter, curto** | **Feito, e resumido de novo na Etapa 8** — já não enumerava níveis desde a Etapa 6; na Etapa 8, por haver outro trabalho da turma dedicado a RAID na mesma data, a explicação de mecânica geral (banda efetiva, penalidade de escrita) foi condensada, mantendo o que é contribuição própria deste trabalho: a assimetria log/*buffer pool* e o achado numérico do tempo de reconstrução (Tabela 3), que a Seção 3 usa depois. |
| *Impacto no Gerente de Armazenamento* | **Promover** a seção própria (hoje é subseção de Fundamentos) | **Feito** — é `\section` própria (Seção 3) desde a Etapa 4, não subseção de Fundamentos. |
| *Considerações e dúvidas em aberto* | **Manter** | **Feito** — seção própria, sem cortes. |
| *Resumo* | **Manter** | **Feito** — `\section*{Resumo}`, um parágrafo. |

---

## Etapa 10 — Comentários do Daniel e terceira rodada de corte (11/09)

Origem: comentários inseridos direto no `main.tex` como `%`, resolvidos em
quatro rodadas numa sessão de IA, com a política de cada padrão decidida pelo
Daniel antes de qualquer edição. **Princípio mantido: reduzir, nunca
acrescentar.**

**Baseline.** A contagem de 46 páginas registrada na Etapa 9 já estava
desatualizada quando esta etapa começou: o `main.tex` em `HEAD` (`aa71018`,
*unslopify*) media **39 páginas / 13.706 palavras / 2.100 linhas**. É esse o
ponto de partida das medições abaixo.

### 10.1 Política de citação — decidido: agressiva

- [x] `\cite{}` e `p.~X` só em três situações: citação literal entre aspas,
      fórmula ou número específico do livro (MTTF²/(2·MTTR), `b·t_T + S·t_S`,
      *f**, Exercício 12.1) e confronto com a fonte (§7). Fora disso,
      afirmação direta.
- [x] Removida a voz narrativa sobre a bibliografia --- "o livro ensina",
      "nas palavras do próprio livro", "o próprio Silberschatz avisa disso",
      "pela calibração do próprio livro".
- [x] Removidos os dois parágrafos que só comparavam os vocabulários dos dois
      livros (abertura da §1 e da §2.1). Não afirmavam nada do trabalho.
- **Medido:** 45 → 21 linhas com `p.~X`.

### 10.2 Citações em português — decidido: traduzir todas

- [x] Nove citações literais em inglês traduzidas. Nas duas da §7 que **são**
      o achado (gigabyte/gigabit e SATA→NL-SAS), o erro sobrevive à tradução,
      então o original não precisou ficar ao lado.
- [x] Expressões soltas traduzidas: *commodity online marketplaces*,
      *commercially available popular units*, *cost of storage is generally
      going down at all levels of this hierarchy*.
- [x] §1.1 declara que as citações da bibliografia são tradução do grupo.

### 10.3 Antecipação de tabela

- [x] A §2 não usa mais número que só aparece na §4. Os 45,8%/93,3% ficaram
      concentrados na §3.4, onde está a Figura 2; a razão SSD/disco
      (9,6× → 3,4×) foi para a §4.5. Antes, cada um circulava em três lugares.

### 10.4 Cortes por seção

- [x] **§1.1 Metodologia** — 8 → 6 parágrafos. As convenções da tabela de
      interfaces migraram para dentro da §5, onde o vocabulário de norma faz
      sentido; "sistema vs. mídia" virou ponteiro para a §7, que tem a
      evidência.
- [x] **§3.1 Página, setor e bloco** — 5 → 4 parágrafos, 8 → 2 citações.
      Saíram o parágrafo de abertura (existia para introduzir a citação em
      inglês) e a comparação fonte-a-fonte das faixas de bloco do SO. Ficaram
      as duas refs que *são* o achado: os livros publicarem "setor de 512
      bytes" contra o 512e do disco adotado.
- [x] **§3.2 Custo de I/O** — 5 → 4 parágrafos, 11 → 4 refs de página, 6 → 0
      citações diretas. Saiu o enquadramento bibliográfico do 1º parágrafo,
      saíram as fórmulas de seleção da Figura 15.3 (o caminho longo até o
      *f**) e saiu o parágrafo do *buffer manager* (LRU / MRU /
      *toss-immediate* / Hot Set / Domain Separation), que era catálogo de
      políticas sem contato com nenhum número deste trabalho. **Reverte em
      parte a decisão de 9.8**, que o havia fundido em vez de apagar.
- [x] **§3.3 Escrita em flash** — citação da spec NVMe e as duas do livro
      sobre o *log* viraram paráfrase.
- [x] **§3.4 Além do dispositivo local** — saiu a enumeração SAN/NAS/iSCSI
      (a coluna *camada* da Tabela 5 já separa isso) e o parágrafo do WORM
      encolheu. Era a maior subseção de prosa do relatório.
- [x] **§4.1 e §4.2** — ~35% menores. A "segunda regra" do preço/GB repetia a
      convenção de unidades de §1.1; o 1/64 do leitor LTO-10 estava em §4.2 e
      §4.5.
- [x] **§4.5 Análise das tabelas** — 9 → 7 parágrafos. "Nenhum fabricante
      publica o tempo de acesso" e "a banda raramente vem segregada" eram o
      mesmo achado dito duas vezes (o segundo parágrafo dizia isso
      explicitamente); o contraexemplo ao Elmasri foi absorvido pelo parágrafo
      da memória, que é o achado que ele comenta.
- [x] **§5.2 Análise** — saiu a ressalva das três células de fonte fraca
      (duplicava as Lacunas declaradas do Apêndice A), saiu o parágrafo final
      que repetia a tese das três decisões, e saiu a digressão da regularidade
      16/17 do Fibre Channel. **Reverte a rejeição registrada em 9.8**: o
      parágrafo terminava em autoelogio sobre a revisão interna, e o achado
      que ele guardava (dividir o nome por 8 erra 25%) está preservado no
      parágrafo anterior. Com a remoção do resumo final, a seção passava a
      fechar no caso M.2/U.2 --- os dois últimos parágrafos foram invertidos
      para que feche na latência, que é o gancho da Conclusão.
- [x] **§6 Conclusão** — saíram os números já publicados na §4.5 (4,16 ms,
      11,1 → 31,2 h) e a frase sobre retenção, que repetia a §3.4.

### 10.5 Padrões de escrita

- [x] **Enumeração anunciada** — "Três convenções valem", "Duas regras
      completam", "Três arquiteturas evitam" removidas; os itens começam
      direto. Mantido "Duas fronteiras cortam essa escada" (são duas mesmo, e
      a contagem informa) e o "quatro critérios" da §4.1, dobrado para dentro
      do primeiro item.
- [x] **Paralelismo negativo** ("não é X, é Y") — os cinco restantes
      invertidos para afirmação.
- [x] **Metacomentário sobre o próprio método dentro da análise** — "por
      serem parte do resultado" (2×) e "o registro é a justificativa do
      método" removidos. Mantido "o agrupamento é em si um resultado" na §8.5,
      onde falar do método é o objeto da seção.
- [x] **Travessões** — 81 → 32 na prosa corrida. Os que ficaram são o
      travessão único que introduz consequência no fim da frase; saíram os
      apostos duplos no meio, que viraram parênteses, vírgulas ou dois-pontos.
- [x] Uso frouxo de "coisas" corrigido nos dois pontos em que aparecia.

### 10.6 Correções de conteúdo

- [x] **§1, erro de fato:** "o que é mais rápido custa mais e **perde menos**
      ao faltar energia" --- é o contrário; o mais rápido é o volátil.
      Reescrito para "custa mais por byte e é mais volátil".
- [x] §5.2: concordância ("imposto que a velocidade cobre" → "cobra"),
      introduzida na própria passada de travessões e corrigida antes do fecho.
- [x] "conferência" → "revisão" em todo o Post-Mortem, **exceto** dentro dos
      `lstlisting`, que são transcrição literal de prompt.
- [x] `tab:autoria` preenchida para os cinco integrantes; `postmortem.md` §1
      idem (a tabela de lá estava malformada, com três linhas vazias para
      quatro pessoas); slide novo "Divisão de responsabilidades" no
      `slides.md`, com a nota do slide de Post-mortem atualizada.

### 10.7 Resultado medido

| | Páginas | Palavras | Linhas de fonte |
|---|---|---|---|
| `HEAD` (`aa71018`) | 39 | 13.706 | 2.100 |
| Depois de 10.1--10.3 | 37 | 12.411 | 1.982 |
| Depois de 10.4 | 36 | 12.125 | 1.953 |
| Depois de 10.5--10.6 | **36** | **11.563** | **1.901** |

**−15,6% em palavras, −3 páginas.** Confirma de novo a taxa de ~55 linhas de
fonte por página medida em 9.8: as últimas duas rodadas cortaram ~50 linhas e
não moveram a contagem. O que ainda segura as 36 páginas são as tabelas, o
Apêndice A (7 páginas) e o Post-Mortem (7) --- não a prosa.

### 10.8 Não executado

| Item | Por quê |
|---|---|
| Apagar a Lista de siglas | Custa uma página inteira, mas o Daniel optou por manter: é conveniência real para quem abre o relatório numa seção específica |
| Limpeza de preâmbulo (`subfigure`, `amssymb`, macro `\todoc`, todos sem uso) | Proposto e não selecionado; não muda página nenhuma |
| Condensar o Apêndice A | 64 URLs em ~4 páginas, mas é a base de evidência do trabalho inteiro; um relatório que rastreia cada célula não deveria economizar justo aí |
| Garcia-Molina (item 9.6) | Continua em aberto --- indicado na ementa e nunca citado. A decisão de restringir a bibliografia está registrada na §8.4 (Prompt 4), onde o avaliador pode não chegar |

### 10.9 Verificação de fechamento

- [x] `latexmk` limpo: **0 erros, 0 referências ou citações indefinidas**,
      2 *overfull hbox* (URLs do Apêndice A, pré-existentes)
- [x] Zero `%` de comentário do Daniel restante no `main.tex`; zero `% >>>`
- [x] `grep` de higiene: espaço duplo, pontuação solta, parêntese vazio ---
      nenhuma ocorrência real
- [ ] **`main.pdf` recompilado** --- pendente. O `slides-export.pdf` já foi
      refeito pelo Daniel em 11/09.

---

## Estado atual do repositório

> Última atualização: Etapa 10 (11/09). Etapas 0 a 10 fechadas; o que falta
> é uma lista curta de itens pontuais, não etapas inteiras — ver "Falta"
> abaixo. As contagens de página das Etapas 8 e 9 (46--47 páginas) estão
> superadas: ver 10.7.

**Pronto**

- `relatorio/main.tex` — arquivo único, compila limpo, **36 páginas, 11.563
  palavras, 0 erros, 0 referências indefinidas**. Corpo inteiro escrito:
  Introdução, Fundamentos, Impacto no Gerente de Armazenamento, as duas
  tabelas atualizadas com suas análises, Comparação entre interfaces,
  Conclusão, Achados nas fontes e Post-Mortem. Três rodadas de corte
  aplicadas (Etapas 9 e 10); nenhum `% >>>` e nenhum comentário de revisão
  sobra no fonte. Compilação verificada no ambiente de nuvem --- nem este
  dispositivo nem o ambiente têm `texlive-lang-portuguese`, e o proxy bloqueia
  a instalação, então a verificação roda numa cópia com `babel` inglês: pega
  erro de LaTeX e referência indefinida, **não** pega quebra de linha nem
  hifenização.
- `relatorio/main.pdf` — **desatualizado** (ver "Falta"). O build é feito
  localmente, com XeLaTeX.
- `slides/` --- Slidev, tema academic, **32 slides**: os 31 da Etapa 7, mais
  "Como organizamos o repositório" (Etapa 8) e "Divisão de responsabilidades"
  (Etapa 10). `slides-export.pdf` refeito em 11/09, já com o slide novo.
- `pesquisa/` --- `tabelas.md`, `DECISOES.md` (0.1 a 0.18) e `GUIA.md`
  fechados; `coleta/` e `conferencia/` com o rastro completo das duas
  tabelas; `prompts/` com o prompt integral de cada etapa (1 a 8);
  `rascunhos/` com a decisão registrada de cada etapa, incluindo a 8.
- `postmortem.md` --- log com 7 prompts em §3 (falta o da Etapa 4, ver
  "Falta"), 17 erros catalogados em §4, lições datadas em §5. **§1 (autoria)
  preenchida para os cinco integrantes** em 11/09.
- Folha de rosto no `main.pdf` e nos slides, com nomes e DREs reais --- falta
  só extrair a versão avulsa (ver "Falta").

**Falta** --- itens pontuais, não etapas:

- **Recompilar o `main.pdf`.** É o único entregável fora de data: o PDF no
  repositório é anterior à Etapa 10.
- **O "por quê" individual de Hugo, Jeson, João e Pedro.** A divisão de
  responsabilidades está registrada nos três lugares, mas a coluna de
  decisões diz *o que* cada um decidiu ou sugeriu, não *por quê* --- ao
  contrário das decisões do Daniel, registradas no momento em que
  aconteceram. O enunciado pede os dois. Vale pedir a cada um antes da
  apresentação.
- **Melhorias pontuais nos slides**, para a apresentação ficar melhor --- a
  decidir quais, quando chegar a hora.
- **Folha de rosto avulsa** --- página 1 do `main.pdf` (`qpdf`/`pdftk`), só
  depois do PDF final fechado.
- **Revisão cruzada entre integrantes.**
- **Garcia-Molina** (item 9.6, nunca decidido) --- indicado na ementa do
  enunciado e não citado nenhuma vez no relatório. Está documentado como
  decisão consciente na §8.4, mas é a primeira coisa que aparece se o
  professor cruzar a ementa com as referências.
- Duas lacunas pequenas em `postmortem.md`, não fechadas por ora a pedido do
  Daniel: a linha "o que o grupo fez com isso" do Prompt 3 (§3) ainda é um
  placeholder; e a Etapa 4 (Impacto no Gerente de Armazenamento) nunca ganhou
  uma entrada de Prompt em §3, apesar de ter
  `pesquisa/prompts/prompt-etapa-4.md` dedicado.
