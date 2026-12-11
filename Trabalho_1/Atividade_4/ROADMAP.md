# Roadmap — Trabalho 4 CBD (Cloud Computing & Cloud Storage — Azure)

## Revisão arquitetural final — 11/09/2026 (concluída nos artefatos locais)

- Entrega: relatório, slides, folha de rosto e modelo reproduzível do fluxo ADF + MDF + Synapse versus ADF + Databricks Jobs + Databricks SQL.
- Validação: 29 medidores conferidos na API oficial, sem divergências; 10 testes aritméticos aprovados; consistência de sete totais entre modelo, relatório, slides e PDFs. Relatório com 34 páginas e slides com 23 páginas principais + 6 de apoio. Todas as páginas renderizadas foram inspecionadas; nenhuma sobreposição ou corte foi encontrado.
- Arquitetura final: ADF na ingestão e orquestração externa, Lakeflow Jobs na coordenação interna Bronze–Silver–Gold, Databricks SQL no serving da Gold ao Power BI; Synapse serverless mantido como alternativa MDF.
- Evidência: respostas da Retail Prices API em `pesquisa/evidencias/`, memória de cálculo e registros desta conversa.
- Fora do escopo: implantação Azure, benchmark pago, contratação e postagem no AVA; autoria humana ausente não será inventada.

Pendências humanas: revisão final do grupo, registro das contribuições individuais ainda ausentes e envio dos produtos. Benchmark e medição de auxiliares são próximos passos de uma implantação, fora desta entrega acadêmica.

O planejamento abaixo é histórico; este bloco registra a situação da revisão atual.

Enunciado: [PROPOSTA.md](PROPOSTA.md). Como compilar: [README.md](README.md).
Este arquivo é a **única fonte de verdade sobre progresso**.

## Prazos

| Data | O quê |
|---|---|
| **sexta, 11/09/2026, 23:59** | **Vencimento da postagem no AVA — PDF e slides** |
| até 13/09/2026 | Professor anuncia os grupos que vão apresentar |
| 14/09/2026 | Apresentação e debate |

**O prazo de entrega é anterior ao anúncio dos grupos.** Não dá para esperar
para saber se o grupo foi escolhido: os slides precisam estar prontos e postados
em 11/09 de qualquer forma. Restam **cinco dias** a partir de 06/09 — o que
significa que as Etapas 0 a 2 precisam fechar até o fim de semana, e a Etapa 7
(slides) não pode ser tratada como opcional.

Enviar cópia para milton@matematica.ufrj.br dentro do prazo, como garantia
contra indisponibilidade do AVA.

---

## O que este trabalho é, e o que ele não é

O enunciado dá um roteiro de nove itens. Cinco deles (1 a 4, 6) são
**descritivos** — conceito, modelos de serviço, tipos de nuvem, características,
catálogo de serviços da Azure. Qualquer grupo entrega isso, e a IA escreve isso
sozinha em minutos. Não é ali que a nota se decide.

O item 9 — **custo, vantagens e desvantagens de armazenar e processar 3,5 PB** —
é o único que exige uma decisão de engenharia, produz um número defensável e
pode ser atacado no debate. É o eixo do trabalho. Os itens descritivos existem
para **sustentar** essa análise, não para ocupar página.

**Dois grupos apresentam Azure.** O material descritivo dos dois vai ser
praticamente idêntico. A diferença aparece na modelagem de custo e na disposição
de defender as premissas dela.

---

## Princípio de execução

Uma seção por vez, fechada de ponta a ponta antes da próxima. A **ordem de
escrita não é a ordem do documento** — é a ordem das dependências:

```
Etapa 0   decisões metodológicas       <- trava tudo; mudar depois invalida preço já coletado
   |
Etapa 1   catálogo de serviços Azure   <- dado estável, vem de documentação
Etapa 2   preços e SLAs                <- dado volátil, alto risco de erro de IA
   |
Etapa 3   cenário 3,5 PB               <- a análise; consome as Etapas 1 e 2
   |
Etapa 4   conceitos e modelos          <- escrita apontando para o que já existe
Etapa 5   características              <- idem
   |
Etapa 6   molduras (intro, conclusão, resumo, considerações)
Etapa 7   slides + preparação do debate
Etapa 8   Post-Mortem consolidado + revisão final
```

**Por que os conceitos vêm depois dos números:** escrito antes, o capítulo de
conceitos vira paráfrase de livro-texto — o trecho mais fácil de a IA gerar e o
mais fácil de o professor reconhecer como genérico. Escrito depois, cada
definição pode apontar para um número que o próprio trabalho levantou
("elasticidade não é um adjetivo: é a diferença entre as duas linhas da
Tabela X").

**Por que a introdução vem no fim:** não dá para introduzir o que ainda não
existe.

---

## Protocolo de revisão (vale para toda etapa)

1. **Uma etapa mexe em um arquivo/seção.** Diff pequeno, revisão possível.
2. **Nenhum número sem fonte e data na mesma linha.** Documentação ou página de
   preço oficial da Microsoft; nunca blog, nunca resposta de IA sem link. Regra
   detalhada em [pesquisa/GUIA.md](pesquisa/GUIA.md).
3. **Coleta acontece em Markdown, não em LaTeX.**
   [pesquisa/tabelas.md](pesquisa/tabelas.md) é a cópia de trabalho; a
   transcrição para `.tex` acontece **uma vez**, depois do aceite. Transcrever
   duas vezes é onde os números divergem.
4. **Ao fim de cada etapa, declarar explicitamente:** o que não foi encontrado,
   o que foi estimado, e de onde veio a estimativa. Célula sem fonte fica
   marcada, nunca preenchida por plausibilidade.
5. **A revisão é por amostragem.** Abrir 3–4 links por tabela e conferir. Se um
   errar, a etapa volta inteira.
6. **Todo erro pego vira uma linha em [postmortem.md](postmortem.md) §4.**
   Isso não é retrabalho: o enunciado exige exatamente essa lista, e ela é a
   evidência mais forte de que houve revisão humana de verdade.
7. **Duas frases por célula, no máximo.** Uma para o erro, uma para a correção.
   A tabela de erros é um índice, não um diário. O raciocínio mora em
   [DECISOES.md](DECISOES.md); prosa só em §5, e só para **padrão**, nunca para
   caso isolado.

---

## Etapa 0 — Fechar as decisões metodológicas

**Bloqueia todas as outras.** São decisões humanas, não delegáveis: cada uma
vira uma linha em `postmortem.md` §2, que é exatamente o que o enunciado grada
como *"quem decidiu o quê e por quê"*.

Saída: [DECISOES.md](DECISOES.md) preenchido + entradas no `postmortem.md` §2.

| # | Decisão | Por que importa |
|---|---|---|
| 0.1 | **Região Azure** de referência | Preço de armazenamento e de VM varia entre regiões. Brazil South é mais realista para o leitor; East US é mais comparável com a literatura. Sem uma região declarada, nenhum número da tabela é reproduzível. |
| 0.2 | **Moeda** (USD ou BRL) e data da cotação | A calculadora da Azure emite em ambas. BRL carrega câmbio e tributo — ruído que não tem a ver com a tecnologia. |
| 0.3 | **Preço de tabela ou preço com desconto** (pay-as-you-go × reserva de 1/3 anos × *capacity reservation*) | Numa base de 3,5 PB a reserva muda o total em dezenas de por cento. Comparar tabela com reserva sem dizer qual é gera um número indefensável no debate. |
| 0.4 | **GB = 10⁹ ou GiB = 2³⁰**, e como isso se aplica a 3,5 PB | A cobrança e a documentação nem sempre usam o mesmo prefixo. Em escala de petabyte a diferença passa de 12% — é a maior armadilha numérica do trabalho. |
| 0.5 | **O que é a base de 3,5 PB** — qual carga de trabalho | 3,5 PB de log frio arquivado e 3,5 PB de *data warehouse* consultado diariamente não têm nada em comum além do tamanho. Sem definir a carga, "o custo" não existe. Esta é *a* decisão de autoria do trabalho. |
| 0.6 | **Redundância** (LRS, ZRS, GRS, RA-GRS, GZRS) | Multiplica o preço do armazenamento. É também onde entram disponibilidade e durabilidade do item 4 do roteiro — a decisão liga preço a SLA. |
| 0.7 | **Quais camadas do Blob entram** (Hot, Cool, Cold, Archive) e se haverá política de ciclo de vida | Archive é ordens de grandeza mais barato para guardar e caro para ler. Um cenário só é uma resposta pobre; três cenários comparados é a análise. |
| 0.8 | **O que conta como "processar"** — e com qual serviço | Synapse, Databricks, Fabric, HDInsight e um cluster de VMs dão respostas diferentes. Precisa de um critério declarado, não de uma escolha por familiaridade. |
| 0.9 | **Custos que entram na conta e custos que ficam de fora** | Transações, egress, *rehydrate*, IP público, backup, suporte. Declarar o que ficou fora é mais honesto — e mais defensável — do que fingir completude. |
| 0.10 | **Escopo do comparativo** — só Azure, ou Azure com contraponto AWS/GCP | O enunciado pede **um** provedor. Um contraponto pontual no item 9 pode enriquecer o debate ou diluir o foco e abrir flanco. |

- [x] 0.1 região — **East US**, com uma célula avulsa de Brazil South
- [x] 0.2 moeda e data — **USD**, referência **06/09/2026**, conversão só na conclusão
- [x] 0.3 modelo de preço — **pay-as-you-go**, com uma linha de reserva de 3 anos
- [x] 0.4 GB × GiB — a Azure fatura Blob em **GiB (2³⁰)**; 3,5 PB decimal = **3.259.629 GiB**
- [x] 0.5 definição da carga de 3,5 PB — **DW analítico**, retenção 5 anos, três cenários
- [x] 0.6 redundância — **ZRS** em Hot/Cool/Cold e **LRS** em Archive (duas
      contas; a Azure não suporta Archive em ZRS), com LRS/ZRS/GZRS como eixo
      de comparação
- [x] 0.7 camadas e ciclo de vida — Hot/Cool/Cold/Archive em **5 / 15 / 40 / 40%**
- [x] 0.8 serviço de processamento — **Synapse**, *serverless* e *dedicated* como extremos
- [x] 0.9 fronteira de custos — 7 custos dentro, 6 fora, ambos declarados
- [x] 0.10 escopo do comparativo — **só Azure**; eixo comparativo = nuvem × on-premises

> Enquanto a 0.5 estiver aberta, **nenhum preço deve ser coletado.** Coletar
> antes é o caminho mais rápido para uma tabela cheia de números que respondem
> a uma pergunta que o grupo ainda não fez.

---

## Etapa 1 — Catálogo de serviços Azure (roteiro, item 6)

Dado **estável**: vem da documentação da Microsoft, não do mercado. Não
envelhece durante o trabalho.

Preenchimento em `pesquisa/tabelas.md` (Tabelas 1, 2 e 4).

- [x] **1a** — Modelos de serviço — Tabela 1. Registra que o NIST define
      **três**, não cinco: DBaaS e DWaaS são termos de mercado
- [x] **1b** — Tipos de nuvem — Tabela 2. Azure Local (ex-Azure Stack HCI) para
      privada, Azure Arc para híbrida. Registra o quarto modelo do NIST
      (comunitária), que o enunciado omite
- [x] **1c** — Computação: famílias D (uso geral), E e M (memória, indicadas
      para bancos relacionais) e L (armazenamento, para big data e DW)
- [x] **1d** — Armazenamento: Blob (4 camadas), Managed Disks (5 tipos,
      cobrados pelo **provisionado**), Files (3 modelos de faturamento)
- [x] **1e** — Banco de dados: as cinco linhas, com a unidade de cobrança de
      cada uma — vCore/DTU, RU/s, vCore-hora, DWU-hora/TB varrido
- [x] **1f** — Transcrição para `relatorio/main.tex` (Tabelas 1, 2 e 4) e 15
      entradas novas em `ref.bib`, todas com data de acesso

> **Armadilha de nomenclatura, a documentar:** a Microsoft renomeia e
> descontinua serviços com frequência (SQL Data Warehouse virou Synapse; Data
> Lake Storage Gen1 virou Gen2; parte do Synapse migra para o Microsoft
> Fabric). É onde a IA erra com mais naturalidade, porque o nome antigo domina
> o corpus de treino. Cada nome citado precisa aparecer na documentação
> **atual**.

---

## Etapa 2 — Preços, SLAs e limites (roteiro, item 4)

Dado **volátil** e o de **maior risco de erro de IA de todo o trabalho**: preço
é o número mais fácil de inventar e o mais fácil de contestar num debate.

Preenchimento em `pesquisa/tabelas.md` (Tabelas 3 e 5).

- [x] **2a** — Camadas do Blob: preço por GB-mês, latência de primeiro byte,
      custo por 10 mil operações, retenção mínima, custo de *rehydrate*
- [x] **2b** — SLA de disponibilidade por serviço e por opção de redundância;
      durabilidade anunciada (os "nove")
- [x] **2c** — Egress: o que é cobrado, o que é gratuito, e a partir de qual
      volume — mais a **Tabela 3 fechada** exceto a linha *Custo*
- [x] **2d** — Preço da computação escolhida na 0.8
- [x] **2e** — Transcrição para `relatorio/main.tex` + `ref.bib`

> **Contrato da 2e**, escrito antes de abrir a etapa (`CLAUDE.md`, "O que
> significa uma etapa estar pronta"):
>
> - **Entrega:** Tabelas 3 e 5 e as coletas 2c e 2d transcritas para
>   `relatorio/main.tex`, com as entradas correspondentes em `ref.bib`. As
>   coletas 2c e 2d não tinham lugar no esqueleto e ganharam duas subseções
>   novas dentro de *Serviços da Microsoft Azure*: `sec:egress` e
>   `sec:synapse`.
> - **Pronto quando:** `python relatorio/confere-tex.py` passa — nenhuma chave
>   de `\cite` sem entrada no `ref.bib`, nenhum `\ref` sem `\label`, toda
>   linha de `longtable` com o número de colunas do preâmbulo, chaves
>   balanceadas — e **nenhum número foi digitado**: todos foram copiados de
>   `pesquisa/tabelas.md`.
> - **Evidência:** a saída do `confere-tex.py`; e o registro de conferência de
>   07/09/2026 no fim de `pesquisa/tabelas.md`, que atesta 56/56 preços
>   rebatidos contra a Retail Prices API **antes** da transcrição.
> - **Fora do escopo, declarado:** a prosa das seções (Etapas 4 a 6); a Tabela
>   6 e a linha de cenário (Etapa 3); e três blocos de `tabelas.md` que ficam
>   para a **metodologia da Etapa 6** — a comparação regional da 5.3, que
>   entrou apenas como nota de rodapé da Tabela 5; a 5.4 (*namespace* plano
>   contra ADLS Gen2), que é a justificativa da decisão 1.1; e o achado da
>   *Smart tier*, que a decisão 1.2 mandou para nota de rodapé e para a
>   sensibilidade. **Não esquecer:** os três estão em `tabelas.md` e ainda não
>   estão no `.tex`.
>
> A **Tabela 3 fechou por inteiro**: a linha *Custo*, que a 2c deixara aberta,
> foi preenchida com **preços unitários** das 2c e 2d — o total do cenário é
> da Tabela 6.

> **Cada célula de preço leva URL e data de acesso.** Preço sem data não é
> informação, é boato.

---

## Etapa 3 — O cenário de 3,5 PB (roteiro, item 9)

**A seção que decide a nota.** É o único item do roteiro que produz um resultado
próprio em vez de um resumo de documentação.

- [x] **3a** — Enunciar a carga da 0.5 com premissas numeradas e montar a
      **Tabela 6**: os três cenários (A tudo Hot, B ciclo de vida, C tudo
      Archive), decompostos em armazenamento, transações, *egress*,
      processamento, *rehydrate* e multa de retenção; totais mês, ano e 3 anos.
      **Fechado em 07/09/2026** — 14 premissas numeradas na 6.1, a tabela na 6.2
      e o porquê de o Cenário C não ser a resposta na 6.3. Decisões **1.6** e
      **1.7** abertas e fechadas dentro do bloco; cinco linhas novas no
      `postmortem.md` §4 (13 a 17)
- [x] **3b** — **Ponto de equilíbrio contra on-premises** — a partir de quanto
      tempo comprar hardware sai mais barato. É a pergunta que o debate vai
      fazer. Preço de hardware pela exceção declarada na decisão **1.5**.
      **Fechado em 07/09/2026** — bloco 6.4 de `pesquisa/tabelas.md`. Nó
      Supermicro completamente populado, com preço público e conteúdo de disco
      na mesma página; faixa de **17,8 a 44,4 meses** conforme o esquema de
      redundância, caso central em 20,0 (decisão **1.8**). Dell, Seagate e
      Western Digital abertas e registradas como **não encontrado**, com o
      motivo de cada uma

> **Contrato do bloco 3b**, escrito antes de abrir o bloco. É o único bloco que
> sai da regra dura nº 1 do `CLAUDE.md`, então o contrato é mais apertado, e não
> mais frouxo.
>
> - **Entrega:** a tabela *Contraponto on-premises* de `pesquisa/tabelas.md`
>   preenchida — lista de materiais, CapEx, capacidade **útil** depois da
>   redundância, vida útil assumida e o ponto de equilíbrio contra o Cenário B —,
>   com a aritmética em `pesquisa/cenario.py`.
> - **Pronto quando:** cada linha de preço tem **URL de página pública de
>   fabricante e data de acesso na mesma linha** (decisão 1.5); a capacidade útil
>   é declarada com o esquema de redundância que a produz, e não afirmada; o
>   ponto de equilíbrio sai do script, não de uma conta à mão; e a **assimetria
>   da 0.9** — só CapEx, sem energia, espaço, rede, pessoal nem troca de disco —
>   está escrita **ao lado do resultado**, não numa nota de rodapé.
> - **Evidência:** as URLs de fabricante; a saída do `cenario.py`; e o total do
>   Cenário B já fechado na 6.2.
> - **Fora do escopo, declarado:** OpEx do lado próprio (é a assimetria da 0.9,
>   e é deliberada); custo de migração inicial dos 3,5 PB; software de
>   armazenamento distribuído e licenças; e qualquer preço que exija cotação
>   comercial — se o fabricante não publicar, vira **"não encontrado"**, e não
>   uma faixa plausível.
- [x] **3c** — Análise de sensibilidade: qual premissa, se errada, muda mais o
      total. Uma premissa por vez, sobre o Cenário B. **Fechado em 07/09/2026** —
      bloco 6.5, 17 linhas ordenadas por efeito. Entraram as linhas que as
      decisões **0.3**, **0.6**, **1.1**, **1.2** e **1.4** tinham prometido; o
      eixo de redundância da 0.6 exigiu **coleta nova** (nota [14]), porque a
      Etapa 2 só mediu a combinação adotada. **Achado:** entre as premissas
      plausíveis quem manda é a **redundância** (GZRS, +95,9%), e não a
      retenção (+50,0%) que a 0.5 esperava
- [x] **3d** — Vantagens e desvantagens, ancoradas nos números da própria tabela.
      **Fechado em 07/09/2026** — bloco 6.6, cinco vantagens e seis desvantagens,
      cada uma com o número e o bloco de origem ao lado, mais um fecho sobre o
      que a conta **não** mede. Três paralelismos negativos pegos na
      autorrevisão de prosa, dois removidos (`postmortem.md` §4, linha 21)

> **Contrato do bloco 3d**, escrito antes de abrir o bloco.
>
> - **Entrega:** o bloco 6.6 de `pesquisa/tabelas.md` — vantagens e desvantagens
>   em prosa, cada afirmação com o número que a sustenta e o bloco de onde ele
>   sai. É o primeiro texto da Etapa 3 escrito para ser lido por outra pessoa,
>   então valem as regras de prosa do `CLAUDE.md`, e não só as de número.
> - **Pronto quando:** nenhuma afirmação de vantagem ou desvantagem aparece sem
>   número ao lado; todo número citado já existe em 6.2 a 6.5 e sai do
>   `cenario.py`, sem conta nova; e o texto passa a leitura contra o catálogo de
>   vícios do `CLAUDE.md` — em especial paralelismo negativo, lista de três
>   forçada e conclusão restatada no fim de cada parágrafo.
> - **Evidência:** os blocos 6.2 a 6.5 já fechados; a saída do `cenario.py`.
> - **Fora do escopo, declarado:** o gancho com a disciplina — o que muda no
>   SGBD quando o armazenamento é remoto — que é da **Etapa 4** e não se
>   antecipa aqui; a recomendação final ao leitor, que é da **conclusão**
>   (Etapa 6); e qualquer vantagem genérica de nuvem que este trabalho não
>   tenha medido.
- [x] **3e** — Transcrição para `relatorio/main.tex`, seção `sec:custo`.
      **Fechado em 07/09/2026** — sete subseções e **quatro** tabelas novas
      (`tab:premissas`, `tab:cenarios`, `tab:archive`, `tab:onprem`,
      `tab:sensibilidade`), três entradas novas no `ref.bib`, e 27 blocos
      `% >>>` consumidos (115 → 88). **251 números conferidos, todos
      presentes em `tabelas.md`**; o `main.pdf` compila em 26 páginas e o
      transbordo continua em **2 Overfull \hbox**, os mesmos de antes da
      etapa — nenhum na seção nova

> **Contrato do bloco 3e**, escrito antes de abrir o bloco.
>
> - **Entrega:** a seção `sec:custo` do `main.tex` escrita a partir dos blocos
>   6.1 a 6.6, com as entradas novas em `ref.bib`. O esqueleto prevê quatro
>   subseções e **uma** tabela de quatro colunas; a Etapa 3 produziu seis blocos
>   e quatro tabelas, então esta transcrição **acrescenta estrutura**, e não só
>   preenche célula.
> - **Pronto quando:** `python relatorio/confere-copia.py` não acha número no
>   `.tex` que não exista em `pesquisa/tabelas.md`; `python
>   relatorio/confere-tex.py` passa, o que agora **inclui compilar**; o número de
>   `Overfull \hbox` **não sobe** em relação aos 2 de antes da etapa; e nenhum
>   número foi digitado — todos vieram copiados da coleta.
> - **Evidência:** a saída dos dois scripts, com o contador de transbordo antes
>   e depois; e o `main.pdf` compilado, que desde 07/09/2026 é conferível aqui.
> - **Fora do escopo, declarado:** a prosa das Etapas 4 a 6, inclusive a
>   *Metodologia* que é o lugar único das decisões — `sec:custo` **remete** a ela
>   e não repete convenção; a conclusão; e os blocos `% >>>` das outras seções,
>   que continuam onde estão.

> **Contrato da Etapa 3**, escrito antes de abrir a etapa (`CLAUDE.md`, "O que
> significa uma etapa estar pronta"):
>
> - **Entrega:** a Tabela 6 preenchida em `pesquisa/tabelas.md`, com o
>   contraponto on-premises e a sensibilidade; e a seção `sec:custo` do
>   `main.tex` escrita a partir dela.
> - **Pronto quando:** `python pesquisa/cenario.py` reproduz **toda** célula da
>   Tabela 6 — nenhuma conta feita à mão numa célula —, o
>   `relatorio/confere-copia.py` não acha número no `.tex` que não exista em
>   `tabelas.md`, e o `relatorio/confere-tex.py` passa.
> - **Evidência:** a saída do `cenario.py`; os preços unitários da Etapa 2, já
>   rebatidos contra a Retail Prices API; e as URLs de fabricante do bloco 3b.
> - **Fora do escopo:** os seis custos que a decisão **0.9** deixou de fora
>   (suporte, rede além do egress, backup independente, licenças, migração
>   inicial, pessoas); o quarto cenário de *Smart tier*, que a **1.2** mandou
>   para nota de rodapé; e a linha de DWU-hora, que a **1.4** mandou para a
>   sensibilidade.
>
> **Uma parte já está começada, e precisa ser conferida em vez de aceita.**
> [pesquisa/cenario.py](pesquisa/cenario.py) foi escrito em 07/09/2026 e produz
> uma primeira derivação completa da Tabela 6. Ele **não** é a conferência
> independente que a lista de `tabelas.md` pede: aquela exige uma segunda
> pessoa refazendo a conta sem olhar esta.

> **Vantagem/desvantagem sem número é opinião.** "Escalabilidade" só vira
> argumento quando vem acompanhada do custo de escalar. O trabalho inteiro
> existe para que este parágrafo possa citar tabelas próprias.

---

## Etapa 4 — Conceitos e modelos (roteiro, itens 1, 2 e 3)

Bibliografia: Erl, Puttini & Mahmood; Huawei (2023); Silberschatz §1.9, §12.2 e
§20.7; Elmasri §25.6.2–3; Özsu & Valduriez §1.6.5.

- [x] Cloud computing: definição e o que a distingue de hospedagem — as cinco
      características do NIST como **teste**, aplicado à hospedagem terceirizada
- [x] Cloud storage: objeto × bloco × arquivo — pela **unidade de acesso**, com o
      recorte *block blob* × *page blob* citado da referência REST
- [x] IaaS, PaaS, SaaS, DBaaS, DWaaS — pela **fronteira de responsabilidade**;
      DBaaS e DWaaS corroborados como itens dentro do PaaS por Silberschatz
- [x] Nuvem pública, privada, híbrida — pelo critério de **para quem** a
      infraestrutura é provisionada; o contraponto on-premises **não** é nuvem
      privada, e isso ficou escrito antes que o debate o dissesse
- [x] **O gancho com a disciplina:** colocalização como decisão única de
      desempenho e de fatura; $t_S$ e $t_T$ do modelo de custo sobre
      armazenamento remoto; o otimizador que já minimiza **consumo de recurso**,
      e o que muda quando o recurso tem preço; elasticidade e o parâmetro de
      memória que passa a se alugar

> **Contrato da Etapa 4**, escrito antes de abrir a etapa (`CLAUDE.md`, "O que
> significa uma etapa estar pronta"):
>
> - **Entrega:** a Seção 2 do `relatorio/main.tex` (`sec:conceitos`) escrita por
>   inteiro — as cinco subseções, incluindo a prosa ao redor das Tabelas 1 e 2,
>   que hoje entram no PDF sem uma linha de texto antes. Nenhum outro arquivo do
>   relatório muda; no `ref.bib`, só a data de acesso de `oliveira_guia`, e
>   apenas se a obra for citada.
> - **Pronto quando:** os **22** blocos `% >>>` da Seção 2 sumiram (o contador
>   global cai de **73** para **51**); `tectonic relatorio/main.tex` compila e
>   `grep -n "undefined\|Overfull" relatorio/main.log` continua em **0** e
>   **1**; toda afirmação conceitual carrega citação **com localização na obra**;
>   toda afirmação sobre a Azure ou é `\ref` para tabela já medida nas Etapas 1 a
>   3, ou tem documentação atual com data; e nenhum parágrafo passa pelo teste do
>   genérico — se ele poderia ter sido escrito sem este trabalho existir, sai.
> - **Evidência:** as Seções 3 a 5 do `main.tex`, já escritas e conferidas, que
>   são de onde saem os `\ref`; a bibliografia do enunciado; e a documentação
>   atual da Microsoft para **cada nome de produto** que aparecer — a lição de
>   06/09 do `postmortem.md` §5 diz que é aí que a IA erra, e esta é a primeira
>   etapa em que se escreve nome de produto fora de tabela conferida.
> - **Fora do escopo, declarado:** a revisão da Seção 3, que é da **Etapa 5** e
>   não se antecipa aqui, mesmo onde as duas se tocam (o corte está logo abaixo);
>   a repetição de convenção — região, moeda, unidade e fronteira de custo têm
>   lugar único na Seção 1.1, e a Seção 2 aponta para lá; a Seção 4 (catálogo do
>   item 6), que não se resume de novo; a introdução e a conclusão (**Etapa 6**);
>   e glossário, figuras e rarefação das citações, todos da **Etapa 6.1**. Fica
>   de fora também **precificar** o Microsoft Fabric, que a decisão 0.8 excluiu:
>   ele aparece como nome atual onde for necessário, e sem número.
>
> **O corte entre a Seção 2.5 e a Seção 3**, decidido antes de escrever. As duas
> dividem o gancho com a disciplina, e o risco é dizerem a mesma coisa com
> palavras diferentes. A divisão é por **sujeito da frase**: a Seção 3 fala do
> **serviço** — o que a Azure garante, por qual mecanismo e a que preço, uma
> subseção por característica, sustentada em documentação da Microsoft; a Seção
> 2.5 fala do **SGBD** — o que muda dentro dele quando o armazenamento passa a
> ser remoto, elástico e cobrado por uso, organizada por componente (gerente de
> armazenamento, caminho de I/O, otimizador, arquitetura) e sustentada nos
> livros da disciplina. Daí sai a regra mecânica: **a Seção 2.5 não cita nenhuma
> URL da Microsoft e não escreve nenhum número** — onde precisar de um, usa
> `\ref` para a tabela que já o mediu.

> A última alínea é o que impede o capítulo de virar resumo de livro. Sem ela,
> a seção poderia ter sido escrita para qualquer disciplina.

**Fechada em 09/09/2026.** As cinco subseções escritas; os **22** blocos `% >>>`
da Seção 2 consumidos, e o contador global caiu de **73** para **51**, que é o
número que o contrato previu. Duas entradas novas no `ref.bib`
(`ms_blob_types` e `ms_azure_local_overview`), uma decisão nova — a **1.13**, de
tradução das citações — e três linhas novas no `postmortem.md` §4 (24 a 26),
mais uma lição na §5. Compila sem `undefined` e com **1** `Overfull \hbox`, o da
bibliografia.

> **Duas coisas para quem revisar.** A **1.13** deixou as Seções 3 e 4 em
> divergência declarada: elas ainda citam no original, e a tradução é da Etapa
> 6.1. E dois números entraram na Seção 2 sem existir em `pesquisa/tabelas.md` —
> os 512 bytes da página do *page blob* e os 250 MB do *stripe* ORC. Os dois são
> fato citado, com fonte na mesma frase, e nenhum script os cobre, porque a
> janela do `confere-copia.py` começa depois.



---

## Etapa 5 — Características (roteiro, item 4)

Cada característica amarrada a um mecanismo concreto da Azure e, quando
possível, a um número da Etapa 2.

> **07/09/2026 — a Tabela 3 virou texto** (decisão **1.11**). As sete subseções
> existem no `main.tex` com o conteúdo que estava nas células, e a tabela-resumo
> de três colunas fechou a seção. A etapa **continua aberta**: o que existe é a
> transcrição da tabela, sem o gancho com a disciplina e sem o que a Etapa 2
> mediu e a tabela não comportava. Os itens abaixo se leem como "revisar e
> completar", e não como "escrever do zero".

- [x] Acessibilidade — nada faltava de dado; entrou a única contrapartida da
      seção que não é ressalva técnica (o cenário quase não exerce a
      característica) e a tradução da citação
- [x] Disponibilidade — SLA, **zonas de disponibilidade** e **regiões
      emparelhadas**, os dois últimos como parágrafos nomeados novos. A
      armadilha das regiões emparelhadas se confirmou: **13** regiões públicas
      sem par, e a orientação atual lidera com zonas
- [x] Latência — o corte 1 executado: saiu daqui a frase sobre a consequência
      para o SGBD, que a Seção 2.5 já dizia
- [x] Escalabilidade — vertical × horizontal com a definição de Elmasri (p. 947),
      e a elasticidade **da computação**: DWU de DW100c a DW30000c sobre **60**
      distribuições fixas, pausa com DWU a zero, e o que a escala cobra
- [x] Confiabilidade e durabilidade — **RTO registrado como não existente** (há
      um típico de "menos de uma hora", e nenhuma cláusula), mais o achado que
      liga *failover* ao cenário: reidratar o Archive antes de recuperar a
      georredundância. Os "onze noves" do S3 na p. 948 do Elmasri entraram em um
      parágrafo
- [x] Segurança — **responsabilidade compartilhada** pela matriz da Microsoft, e
      **soberania de dados e LGPD** escritos com as duas metades da fronteira à
      vista e três "não encontrado" declarados
- [x] Custo — CapEx × OpEx ancorado em Elmasri (p. 947) e confrontado com os
      20,0 meses deste trabalho; *lock-in* em três mecanismos; custo de saída
      unitário, com a isenção da Azure registrada. Totais por `\ref`, pelo
      corte 2

> **Contrato da Etapa 5**, escrito antes de abrir a etapa (`CLAUDE.md`, "O que
> significa uma etapa estar pronta").
>
> - **Entrega:** a Seção 3 do `relatorio/main.tex` (`sec:caracteristicas`)
>   revisada e completa — as sete subseções com o que a antiga Tabela 3 não
>   comportava (zonas de disponibilidade e regiões emparelhadas; vertical ×
>   horizontal e a elasticidade da computação; RTO; responsabilidade
>   compartilhada e soberania de dados; CapEx × OpEx, *lock-in* e custo de
>   saída) e a `tab:caracteristicas` reconciliada com elas. **Antes disso**, e
>   é o que muda em relação à Etapa 4: um bloco novo em `pesquisa/tabelas.md`
>   — **3.1, coleta complementar da Etapa 5** — com todo dado novo, URL e data
>   de acesso na mesma linha. O `.tex` **copia** dali; não digita.
> - **Pronto quando:** os **3** blocos `% >>>` da Seção 3 sumiram (o contador
>   global cai de **53** para **50**); `python relatorio/confere-copia.py` não
>   acha número no `.tex` que não exista em `pesquisa/tabelas.md` — a janela do
>   script começa em `\label{sec:caracteristicas}`, então ela cobre esta seção
>   inteira; `tectonic --keep-logs relatorio/main.tex` continua em **0**
>   `undefined` e **1** `Overfull \hbox` (o do `main.bbl`, não do `main.tex` —
>   `postmortem.md` §4, linha 24); as sete linhas da `tab:caracteristicas`
>   batem com o texto das sete subseções; e nenhuma afirmação nova sobre a
>   Azure entra sem documentação **atual** com data ao lado.
> - **Evidência:** a saída dos dois comandos, com o contador de transbordo
>   antes e depois; o bloco 3.1 novo de `pesquisa/tabelas.md`; e as Seções 2, 4
>   e 5 já fechadas, que são de onde saem os `\ref` no lugar de número
>   redigitado.
> - **Fora do escopo, declarado:** a tradução das citações da **Seção 4**, que a
>   decisão **1.13** revista deixou para a Etapa 6.1 (as da Seção 3 entram aqui,
>   pelo corte 3); a repetição de convenção — região, moeda, unidade e fronteira de custo têm
>   lugar único na Seção~1.1, e a Seção 3 só repete os qualificadores que a
>   decisão **1.12** autorizou; o **total** do cenário e a conta de 3,5 PB, que
>   são da Seção 5 e entram aqui só por `\ref`; a Seção 2.5, que não se reabre
>   (o corte 1 abaixo só **retira** da Seção 3 o que invadiu a 2.5); a Seção 4
>   (catálogo), que não se resume de novo; e a introdução, a conclusão e as
>   considerações em aberto, da **Etapa 6** — o achado de Elmasri sobre os
>   "onze noves" do S3 entra aqui em uma frase, e a pergunta que ele abre fica
>   registrada para lá.
>
> **Três cortes de fronteira, declarados antes de escrever.**
>
> 1. **Seção 3 × Seção 2.5.** Vale a regra que a Etapa 4 fixou: a Seção 3 fala
>    do **serviço**, a 2.5 fala do **SGBD**. A varredura achou **um** trecho
>    fora dela — o fecho da subseção *Latência*, *"Para um SGBD, a consequência
>    é que a latência do caminho de I/O remoto não tem garantia contratual
>    nenhuma"* —, e ele é literalmente o que a 2.5 já diz, com `\ref` de volta
>    para cá. Sai daqui e fica lá. Os outros candidatos ficam: o gatilho de
>    partição quente é a chave de particionamento do próprio serviço, e a
>    ocupação de 62% do teto é fronteira com a Seção 5, não com a 2.5.
> 2. **Seção 3.7 × Seção 5.8.** As duas dizem o que a nuvem custa. O corte é
>    por **objeto**: a 3.7 fica com o **preço unitário e a estrutura de
>    cobrança** — medidor por recurso, os três qualificadores, e o que
>    *CapEx × OpEx*, *lock-in* e custo de saída significam como **propriedade
>    do modelo de serviço**, sem total; a 5.8 fica com o **veredito sobre o
>    cenário**, que é onde os números de total, ponto de equilíbrio e crédito de
>    saída já vivem. Onde a 3.7 precisar de um total, usa `\ref`.
> 3. **Decisão 1.13 — fechado em 09/09/2026: traduzir agora.** As citações em
>    inglês da Seção 3 vão para o português dentro desta etapa, com a marca
>    `tradução nossa` na própria citação. A Seção 4 continua em divergência
>    declarada até a Etapa 6.1. Ver a revisão da **1.13** no `DECISOES.md`.

**Fechada em 09/09/2026.** As sete subseções revisadas e completadas; os **3**
blocos `% >>>` da Seção 3 consumidos, e o contador global caiu de **53** para
**50**, que é o número que o contrato previu. Um bloco novo de coleta em
`pesquisa/tabelas.md` — o **3.1**, com sete alíneas e nove fontes novas (notas
16 a 24) —, **sete** entradas novas no `ref.bib`, a decisão **1.13** revista
(corte 3: as citações da Seção 3 traduzidas aqui, e não na 6.1) e **seis** linhas
novas no `postmortem.md` §4 (27 a 32), mais uma lição nova na §5 e uma lição
antiga atualizada. Compila com **0** `undefined`, **0** `multiply defined` e
**1** `Overfull \hbox`, o do `main.bbl`; o `confere-copia.py` passa com **256**
números, todos presentes em `tabelas.md`.

> **Quatro coisas para quem revisar.**
>
> 1. **Três "não encontrado" declarados**, e eles valem mais que os números
>    achados. **(a)** A **distância mínima entre regiões emparelhadas** não é
>    declarada em nenhuma das páginas atuais — o "at least 300 miles" que circula
>    no material antigo não foi confirmado e não entrou. **(b)** Não há
>    **compromisso de RTO** de *failover* de conta de armazenamento; há um
>    típico. **(c)** Nenhuma página da Microsoft afirma que um cliente da Azure
>    está **em conformidade com a LGPD**; o índice de ofertas de conformidade não
>    tem entrada de LGPD, e o que existe é um modelo de avaliação no Purview.
> 2. **A verificação da etapa cresceu, por causa da linha 30 da §4.** O `grep` de
>    conferência agora inclui `multiply defined`: uma subseção duplicada passou
>    limpa pelo `grep` de `undefined` e `Overfull`, porque o LaTeX chama aquilo de
>    outra coisa. Quem repetir a conferência precisa dos três termos.
> 3. **A Seção 3 agora depende da Seção 5 em cinco lugares** (`sec:custo`,
>    `sec:carga`, `tab:onprem`, `tab:cenarios`, `tab:sensibilidade`) e da Seção 2
>    em três (`sec:sgbd`, `sec:modelos`, `sec:metodologia`). É consequência do
>    corte 2: a 3.7 aponta em vez de recontar. Mexer num total da Seção 5 obriga
>    a reler a 3.7.
> 4. **A divergência da 1.13 ficou só na Seção 4.** As oito citações da Seção 3
>    estão traduzidas com a marca `tradução nossa`; a Seção 4 é o que a Etapa 6.1
>    herda.

> **Sobre a observação de que as sete características são sete vantagens.** Foram
> procuradas contrapartidas que não sejam ressalva técnica — isto é, casos em que
> a característica **compensa pouco nesta carga**. Acharam-se **duas**, e as
> duas estão escritas:
>
> - **Acessibilidade** (3.1) — a carga tem um consumidor só, colocalizado com o
>   acervo por decisão de custo. As mais de 70 regiões não entram na conta como
>   benefício, e o egress e o acoplamento do endereço são cobrados de todo jeito.
> - **Elasticidade** (3.4) — a que a Seção 5.8 já tinha achado, agora com o
>   mecanismo ao lado: o motor adotado no caso central (*serverless*) **não tem
>   dial**, e a base estacionária de 3,11 PiB está presente todos os meses, de
>   modo que a maior parcela da fatura não responde a alavanca de elasticidade
>   nenhuma.
>
> As outras cinco se sustentam como vantagem nesta carga, e a contrapartida de
> cada uma é técnica, não econômica. Duas delas ganharam contrapartida mais forte
> nesta etapa: **confiabilidade**, onde a ausência de RTO e a exigência de
> reidratar o Archive antes de recuperar a georredundância são custo real de
> recuperação; e **escalabilidade**, onde escalar mata as consultas em curso.

> **Um erro antigo achado de raspão, e corrigido.** A Etapa 5 abriu o
> `relatorio/main.blg` — arquivo que nenhuma conferência das Etapas 2 a 4 lia — e
> encontrou o BibTeX saindo com **erro** havia três etapas: o bloco `@comment{}`
> do fim do `ref.bib` **não** era ignorado, porque o `@comment` do BibTeX pula só
> até o próximo `@`. Os quatro modelos de dentro eram entradas reais, e a chave
> repetida entre eles derrubava a execução. Os modelos foram para
> `pesquisa/GUIA.md`, em bloco de código Markdown; o cabeçalho do `ref.bib` foi
> reescrito, porque era ele que afirmava a proteção inexistente. `main.blg` passou
> de 1 mensagem de erro para **zero**. Ver `postmortem.md` §4, linha 27, e a
> lição do arroba na §5, que ganhou uma atualização.
>
> **Consequência para a Etapa 8:** a conferência de compilação passa a ser
> **quatro** verificações, e não duas. No `main.log`, `undefined`, `Overfull` e
> `multiply defined`; e o `main.blg` inteiro, que é curto e onde vive tudo o que
> o BibTeX reclama. Compilar sem olhar o `.blg` deixou de contar como evidência.



---

## Etapa 6 — Molduras do documento

Tudo escrito de uma vez, no fim, porque tudo aqui é resumo do que já existe.

> - **Entrega:** resumo, introdução, metodologia, conclusão e dúvidas em aberto
>   consolidados em `relatorio/main.tex`.
> - **Pronto quando:** as cinco partes estiverem completas, coerentes com as
>   decisões 0.1–0.10 e sem repetir convenções nas seções técnicas.
> - **Evidência:** `DECISOES.md`, `pesquisa/tabelas.md`, saídas de
>   `cenario.py` e `confere-copia.py`, e as fontes já catalogadas em `ref.bib`.
> - **Fora do escopo:** ampliar o cenário com novas estimativas sem fonte ou
>   alterar as premissas metodológicas fechadas pelo grupo.

- [x] Metodologia e delimitações — **consolidar aqui** todas as decisões da
      Etapa 0. É o lugar único das convenções; nenhuma se repete adiante
- [x] Introdução
- [x] Conclusão
- [x] Considerações e dúvidas em aberto
- [x] Resumo (último de todos)

---

## Etapa 6.1 — Ajustar documentos LaTeX

Passada de forma sobre o `main.tex` inteiro, depois de o conteúdo estar no lugar.
O alvo é um documento que se leia — pelo professor, pelo outro grupo no debate e
pelos próprios integrantes.

> - **Entrega:** `relatorio/main.tex` revisado em conteúdo, didática e forma,
>   acompanhado de `relatorio/main.pdf` renderizado.
> - **Pronto quando:** não houver blocos de orientação, repetição dispensável,
>   defeitos visuais ou citações que prejudiquem a leitura sem acrescentar prova.
> - **Evidência:** compilação com log preservado, inspeção visual de todas as
>   páginas e conferência mecânica da cópia dos números.
> - **Fora do escopo:** transformar o relatório em catálogo ilustrado ou refazer
>   a identidade visual definida pelo arquivo LaTeX existente.

- [x] Trocar texto muito topicado por texto mais prosado quando fizer sentido.
      Não gosto que tudo seja explicado em tópicos, terminados com ponto final (o
      começo dos tópicos começando com uma frase curta com ponto final). Às vezes
      vale mais a pena ter algumas subseções, subsubseções e fazer um texto mais
      coeso e prosado
- [x] Remover "frases de efeito" desnecessárias do final de tópicos e parágrafos.
      Muitas vezes não adicionam em nada e deixam o texto com uma cara de IA muito
      clara
- [x] Procurar skills e referências para fazer o texto mais didático. Isso serve
      tanto para quem for corrigir o trabalho quanto para o grupo: nosso trabalho
      tem que ser uma referência que a gente possa ler e entender o assunto
- [x] Verificar se vale a pena ter um glossário que englobe o jargão técnico mais
      difícil desse assunto — os termos especializados ficaram definidos no ponto
      de uso; um glossário repetiria essas definições
- [x] Cortar partes do texto e observações irrelevantes
- [x] Procurar imagens interessantes para o trabalho (hierarquia de memória,
      etc.). Com certeza poderíamos fazer alguns gráficos, que ficariam bons nos
      slides também. Cuidado pra não *overshoot* aqui e acabar fazendo algo cheio
      de imagens que não agregam valor. Começar pensando no mínimo possível e ir
      vendo como fica. A ideia é que imagens **reduzam** texto: representação
      visual diminui a necessidade de texto explicativo e expositivo. A avaliação
      final preservou apenas tabelas e comparações que carregam evidência; não foi
      encontrada imagem que reduzisse a explicação sem introduzir uma nova fonte
- [x] Corrigir esse feedback: *"acho que temos referências demais (no texto, como
      [1], número de página). acho legal usar o livro como referência e devemos
      continuar assim, mas você cita páginas e o livro tantas vezes que fica
      difícil ler. como referenciamos no final, não acho necessário termos isso
      aqui."* — **decisão:** manter as citações densas **até a etapa final**, onde
      a revisão do LaTeX as rareia. Assim as rodadas de revisão sabem onde
      procurar a informação

> Boa parte destes itens ainda não apareceu com frequência, porque as etapas
> fechadas até aqui são de tabela e de número. O padrão aparece na parte de
> conceitos, que se apoia em fonte bibliográfica — é lá que ele precisa ser
> vigiado.

**Já feito antes de a etapa abrir** (07/09/2026, a pedido do grupo):

- [x] Legenda **abaixo** da tabela, em todas as `longtable` — decisão **1.10**
- [x] Tabela 3 (características) virou texto; sobrou uma tabela-resumo de três
      colunas no fim da Seção 3 — decisão **1.11**
- [x] Primeira rodada de cortes nas notas de rodapé das tabelas, que estavam
      absorvendo detalhe de `DECISOES.md` e de `postmortem.md` — decisão **1.12**

---

## Etapa 7 — Slides e preparação do debate

Derivados do relatório pronto, não escritos em paralelo.

> - **Entrega:** `slides/slides.md`, `slides/slides-export.pdf` e roteiro de
>   defesa nas notas do apresentador.
> - **Pronto quando:** cada slide tiver uma função clara, todo número visível
>   tiver fonte, o PDF exportar sem cortes e as perguntas atacáveis tiverem resposta.
> - **Evidência:** relatório fechado, fontes do `ref.bib`, exportação do Slidev e
>   inspeção visual de todas as páginas do PDF.
> - **Fora do escopo:** reproduzir as tabelas completas do relatório ou criar um
>   PPTX cuja edição seja apenas aparente.

- [x] Folha de rosto com nomes completos e DREs
- [x] Reduzir cada tabela ao recorte legível a distância — a completa fica no PDF
- [x] Notas de apresentador nos slides de número, com os valores de reserva para
      as perguntas abertas
- [x] `npm run export`

**Preparação do debate** (o outro grupo de Azure estudou o mesmo material):

- [x] Listar as premissas do cenário de 3,5 PB que são atacáveis — e ter a
      resposta pronta para cada uma
- [x] Ter à mão o número que o outro grupo provavelmente não terá: o custo de
      **sair** da nuvem (egress de 3,5 PB) e o ponto de equilíbrio com
      on-premises
- [x] Saber dizer o que ficou **fora** da conta e por quê. Admitir uma
      delimitação declarada é mais forte do que defender uma completude falsa

---

## Etapa 8 — Post-Mortem e fechamento

O `postmortem.md` é preenchido **continuamente**, a cada etapa. Esta etapa é só
a consolidação para o LaTeX.

> - **Entrega:** Post-Mortem consolidado no relatório, folha de rosto avulsa e
>   checklist técnico atualizado no `ROADMAP.md`.
> - **Pronto quando:** as decisões, prompts, erros e lições estiverem registrados;
>   os validadores passarem; e os PDFs finais estiverem prontos para distribuição.
> - **Evidência:** `postmortem.md`, logs de compilação, validadores e inspeção
>   visual dos artefatos finais.
> - **Fora do escopo:** postagem no AVA, envio de e-mail e revisão cruzada que
>   dependa de outro integrante.

- [x] Consolidar `postmortem.md` → seção Post-Mortem do `main.tex`
- [x] `\title` e `\author` com nomes completos e DREs
- [x] Mesmos nomes e DREs no primeiro slide
- [x] Buscar `% >>>` no `main.tex` — nada pode sobrar
      (`grep -c "^ *% >>>" relatorio/main.tex`; eram **88** ao fechar a Etapa 3 e
      eram **73** depois da passada de forma de 07/09/2026; agora são **0**)
- [x] `tectonic --keep-logs relatorio/main.tex` compila, e o `main.log` não
      contém `undefined` nem ganha `Overfull \hbox` novo — eram **2** ao fechar
      a Etapa 3, **1** desde 07/09/2026 e agora **0**. Desde 07/09/2026 essa
      leitura é **humana**: decisão **1.9**
- [x] `python relatorio/confere-copia.py` sem número ausente de `tabelas.md`, e
      `python pesquisa/confere-precos.py` sem divergências, no dia da entrega
- [x] Folha de rosto avulsa: página 1 do `main.pdf`, para cada integrante postar
- [ ] Revisão cruzada entre integrantes

---

## Estado atual do repositório

**Pronto**

- **Etapas 0–5 fechadas:** decisões, catálogo Azure, preços e SLAs, cenário de
  3,5 PB, conceitos e características estão documentados e citados.
- **Etapas 6 e 6.1 fechadas em 09/09/2026:** resumo, introdução, metodologia,
  conclusão e dúvidas em aberto foram consolidados; a prosa e as citações foram
  revistas; o PDF de **38 páginas** foi inspecionado página a página.
- **Etapa 7 fechada em 09/09/2026:** apresentação Slidev de **21 slides**, com
  fontes visíveis, notas para o debate e PDF exportado e inspecionado.
- **Fechamento técnico da Etapa 8:** nenhum marcador `% >>>`, nenhuma referência
  indefinida e nenhum `Overfull`; `confere-copia.py` conferiu **256 ocorrências
  numéricas** e `confere-precos.py` conferiu **56 preços**, sem divergência ou
  ausência. A folha de rosto avulsa também foi gerada.

**Pendente de ação humana:** revisão cruzada por outro integrante e posterior
postagem no AVA/envio ao professor. As responsabilidades de Jeson, João e Pedro
continuam sem registro; não foram inferidas para evitar autoria fictícia.
