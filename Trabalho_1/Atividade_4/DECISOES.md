# Decisões metodológicas — Etapa 0

## Revisão 3 — 11/09/2026, avaliação arquitetural final

Em conflito com a revisão 2, prevalece a decisão 1.14: comparar arquiteturas de
ponta a ponta. O caminho MDF usa ADF + Mapping Data Flows + Synapse serverless;
o caminho recomendado usa ADF para orquestração externa, Lakeflow Jobs para a
orquestração interna e Databricks SQL para servir Gold ao Power BI. Custos de SQL
passam a seguir o medidor próprio de cada alternativa.

## Revisão 2 — 10/09/2026, solicitada e aprovada por Hugo nesta conversa

As decisões anteriores são preservadas como histórico; em conflito, prevalece esta revisão.
Comparar ADF com Mapping Data Flows versus ADF com Databricks Jobs clássico,
mantendo ingestão e orquestração ADF e consultas Synapse em ambas. Os 3,5 PB
são acervo tratado, com extras temporários separados. Lotes diários, 30 dias/mês,
retenção de 60 meses e janela de oito horas. A hipótese bruto/tratado é 2;
bruto dura sete dias e intermediário, um dia. Custos iniciais serão separados.
Tempos e hardware são cenários condicionais de dimensionamento, não benchmarks.
Reestruturar também slides e explicar termos básicos. Registrar apenas autoria
comprovada. Manter preços públicos East US em USD e atualizar a coleta.
Justificativa: tornar o estudo legível, reproduzível e comparar resultados equivalentes.

Convenções que precisam estar fechadas **antes** da coleta. Mudar qualquer uma
depois invalida dado já coletado.

Este arquivo é o **registro do raciocínio**. As decisões são replicadas, em uma
linha cada, em [postmortem.md](postmortem.md) §2 (autoria), e consolidadas na
seção *Metodologia e delimitações* do `relatorio/main.tex` — que é o lugar único
delas no relatório. Nunca se repetem em outras seções do texto.

## Como usar

Cada bloco abaixo já traz **por que a decisão importa** e **quais são as opções**.
Falta o que só o grupo pode preencher: a escolha, quem a tomou, quando, e a
justificativa.

Formato de cada bloco, depois de fechado:

```
**Decisão:** <a escolha, em uma frase>
**Quem / quando:** <nome> — <data>
**Justificativa:** <por quê; o que a alternativa custaria>
**Consequência:** <o que fica travado a partir daqui>
```

Uma decisão revisada **não é apagada**: o texto antigo é riscado e a revisão
entra embaixo, com a data. O histórico da revisão é evidência de revisão humana
— e o enunciado grada exatamente isso.

Estado: `[ ]` aberta · `[x]` fechada · `[~]` fechada e depois revisada.

---

## 0.1 — Região Azure de referência

**Por que importa.** Preço de armazenamento, de computação e de egress varia
entre regiões, e SLA de zonas não existe em toda região. Sem uma região
declarada, nenhum número da tabela é reproduzível por quem for conferir.

**Opções.** Brazil South (realista para o leitor, mais caro, menos comparável) ·
East US ou West Europe (referência mais comum na documentação e na literatura) ·
duas regiões, comparadas (mais trabalho, e vira argumento sobre soberania de
dados e LGPD).

- [x] **Decisão:** East US como região única de referência para todos os preços. Uma célula avulsa de Brazil South (Blob, camada Hot) é coletada à parte, como fator de comparação regional.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** As páginas de preço da Microsoft abrem em região dos EUA por padrão: quem for conferir um número abre o link e vê o mesmo valor sem mexer em filtro, e reprodutibilidade é o critério que mais importa num trabalho que será contestado em debate. East US é também a referência usada na literatura e nos benchmarks, e regiões dos EUA costumam ser o piso de preço — o que afasta de saída a acusação de ter escolhido a região cara para inflar o total. Brazil South seria mais realista para o leitor brasileiro, mas troca reprodutibilidade por realismo; a célula avulsa recupera o argumento de latência, soberania de dados e LGPD sem duplicar a coleta.
- **Consequência:** Toda tabela de preço declara `East US` — e não `East US 2`, que é outra região com outro preço. Confirmar na Etapa 2 que todas as opções de redundância citadas existem em East US, porque nem toda região oferece ZRS/GZRS.

---

## 0.2 — Moeda e data da cotação

**Por que importa.** A calculadora emite em USD e em BRL. O preço em BRL carrega
câmbio e tributo — variáveis alheias à tecnologia de armazenamento. Sem uma data
de corte única, a tabela mistura cotações de dias diferentes e não é uma
fotografia de nada.

**Opções.** USD com data única · BRL com data única e câmbio declarado · USD na
tabela e conversão para BRL só na conclusão.

- [x] **Decisão:** USD em todas as tabelas, sem conversão. Uma única conversão para BRL na conclusão, com a taxa PTAX do Banco Central e a data declaradas. Data de referência: 06/09/2026; cada célula carrega a data efetiva de acesso, e nenhuma é anterior à referência.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** O preço em BRL da Azure é USD multiplicado pelo câmbio definido pela Microsoft e pelo tributo — duas variáveis alheias à tecnologia de armazenamento, que é o objeto do estudo. USD é a unidade da fonte primária e a da literatura, o que mantém a tabela comparável. A conversão única na conclusão dá a ordem de grandeza ao leitor brasileiro pagando o custo do ruído cambial uma vez só, num lugar declarado. Quanto à data: preço de tabela em USD da Azure é estável por meses, então ela não está ali por volatilidade — está como evidência de procedência, registrando quando o grupo olhou.
- **Consequência:** Nenhum valor em BRL entra em tabela. Preço coletado depois de 09/09/2026 exige reconferência antes da transcrição para LaTeX.

---

## 0.3 — Preço de tabela ou preço com desconto

**Por que importa.** Em 3,5 PB, a diferença entre pay-as-you-go e reserva de
três anos é de dezenas de por cento. Comparar um cenário a preço de tabela com
outro a preço reservado, sem declarar, produz um total que não se sustenta no
debate.

**Opções.** Só pay-as-you-go (mais simples, mais caro, mais fácil de conferir) ·
só reservado (mais realista para uma base desse porte) · os dois, como faixa.

- [x] **Decisão:** Pay-as-you-go (preço de tabela) como base de todas as tabelas de preço. Uma linha adicional na Tabela 6 traz o total de três anos sob reserva de capacidade de três anos.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** Preço de tabela é o mais fácil de conferir e é o limite superior, o que impede a acusação de desconto otimista. Mas em 3,5 PB ninguém paga tabela na prática, e apresentar só a lista abre o ataque mais barato que existe — “na prática ninguém paga isso” —, que uma única linha fecha. A linha de reserva ainda rende um argumento próprio: uma reserva de três anos é economicamente a mesma forma de compromisso que comprar hardware, o que desfaz a dicotomia CapEx × OpEx justamente na escala deste trabalho, e alimenta o ponto de equilíbrio da Etapa 3.
- **Consequência:** ~~3,5 PB cai inteiro na faixa de volume “acima de 500 TB”: o preço de manchete da página é o da faixa “primeiros 50 TB” e é o número errado — armadilha nº 1 da Etapa 2.~~ Reserva de capacidade não existe para a camada Archive e é limitada a algumas regiões na camada Cold.
- **Correção de 07/09/2026, na Etapa 2a — fato, não decisão.** A frase riscada acima está errada em dois pontos, e a decisão 0.3 em si não muda. **(i)** A cobrança por faixa é **graduada**: a página rotula a faixa do meio como *“Next 450 TB/month”* — *next*, não *all* — e cada faixa é cobrada ao seu próprio preço. O volume **não** vai inteiro para a última faixa: em Hot, a conta é `51.200 × 0,026 + 460.800 × 0,024960 + 2.747.629 × 0,023920`. **(ii)** Só a camada **Hot** tem faixas de volume; Cool, Cold e Archive têm preço único. As faixas são medidas em **TiB** — os “50 TB” da página são 51.200 GiB. Fontes e números na Tabela 5 de [pesquisa/tabelas.md](pesquisa/tabelas.md), achado (a); registro em `postmortem.md` §4, linhas 3 e 4.

---

## 0.4 — GB (10⁹) ou GiB (2³⁰)

**Por que importa.** É a maior armadilha numérica do trabalho. Na escala de
petabyte, a diferença entre as duas bases passa de 12% — mais do que a diferença
entre duas camadas de preço próximas. Numerador e denominador precisam estar na
mesma base, e a base precisa ser a mesma que a Azure usa para faturar.

**A conferir na documentação, não por memória:** em que unidade a Azure fatura o
Blob, e em que unidade a documentação de limites declara capacidade.

**Opções.** Adotar a unidade de faturamento e converter os 3,5 PB uma vez, no
início · trabalhar em base 2 e converter o preço.

- [x] **Decisão:** Os 3,5 PB do enunciado são lidos como decimais (3,5 × 10¹⁵ bytes) e convertidos **uma única vez**, no início, para a unidade de faturamento da Azure: **3.259.629 GiB**.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** A página de preços do Blob Storage declara que o uso é calculado em GB binário, com 1 GB = 2³⁰ bytes, também chamado GiB. A leitura decimal do enunciado é a que o SI impõe a “PetaBytes” — não foi escrito “PebiBytes” — e é a menor das duas leituras, o que impede inflar a conta. A leitura binária daria 3.670.016 GiB, 12,59% a mais: mais do que a distância entre duas camadas vizinhas de preço. Converter uma vez, no início, é o que impede numerador e denominador de acabarem em bases diferentes no meio da Etapa 3.
- **Consequência:** 3.259.629 GiB é a quantidade faturável usada em todo o cenário. Registrar no relatório que base 2 **não** é convenção uniforme da Azure — o armazenamento local de VM é medido em TB decimal —, logo cada serviço exige a sua própria conferência de unidade.

---

## 0.5 — O que é a base de 3,5 PB

**A decisão de autoria mais importante do trabalho.** O enunciado pergunta o
custo de "armazenar e processar 3,5 PB", mas 3,5 PB de log arquivado que
ninguém lê e 3,5 PB de *data warehouse* consultado o dia inteiro não têm nada
em comum além do tamanho. Sem definir a carga, "o custo" não existe — e
qualquer número apresentado é atacável no debate com uma única pergunta.

**Premissas a fixar, cada uma com um número.** A base de trabalho é **GiB**: a
decisão 0.4 converte os 3,5 PB uma única vez, e daí em diante nenhuma linha volta
para TB decimal — é justamente o que a 0.4 existe para impedir.

| Premissa | Unidade | Valor | Origem |
|---|---|---|---|
| Natureza do dado (objetos, tabelas, arquivos) | — | tabelas colunares (Parquet/Delta) em *data lake* + camada de consulta SQL | premissa |
| **Tamanho do objeto** | GiB | **0,25** (= 256 MiB) | **premissa** — alvo convencional de arquivo em Parquet/Delta |
| Taxa de crescimento | GiB/mês | **54.327** (≡ 58,33 TB decimais/mês) | derivada: 3.259.629 ÷ 60 |
| Fração acessada por mês (*hot set*) | % | **5** (≈ **162.981 GiB**, últimos 3 meses) | derivada da 0.7 |
| Leituras por mês | operações e TB | dominadas pelas consultas analíticas: **350 TB** ⚠️ | derivada |
| Escritas por mês | operações | **54.327 ÷ 0,25 = 217.309** operações | derivada do crescimento e do tamanho do objeto |
| Egress para fora da Azure | TB/mês | **5** (BI e exportações; o processamento ocorre dentro da Azure) | premissa |
| Consultas analíticas por mês | nº e TB varridos | **20.000** consultas, **350 TB** varridos (10% da base) ⚠️ | premissa |
| Janela de retenção | anos | **5** | premissa |

> Apenas cinco linhas são escolha livre; as demais são derivadas. A aritmética
> das linhas derivadas é refeita de forma independente na Etapa 3, conforme o
> item de conferência de [pesquisa/tabelas.md](pesquisa/tabelas.md).

> ⚠️ **Pendente da Etapa 2d.** As duas linhas de 350 TB estão em TB **decimal**. O
> *serverless SQL pool* do Synapse cobra **por TB processado**, e se esse TB for
> binário a base volta a divergir — desta vez sobre a maior linha de custo variável
> do trabalho. Conferir a unidade na documentação **antes** de escrever qualquer
> número de processamento.

> **Revisão de 07/09/2026, na Etapa 2a — aritmética, não decisão.** ~~A linha de
> escritas dizia "58,33 TB em objetos de ~256 MB ≈ 228 mil operações".~~ A conta
> saía da base binária para dividir e voltava, o que a 0.4 proíbe: numerador em TB
> decimal, denominador em MB decimal, base do modelo em GiB. Refeita sem sair da
> base, dá **217.309** — 4,9% abaixo. E o **tamanho do objeto**, que estava
> escondido dentro de uma célula marcada como *derivada*, não é derivado de nada:
> virou premissa própria, o que eleva de quatro para cinco as linhas de escolha
> livre. A decisão 0.5 em si não muda; o que muda é a conta de apoio, e nenhum
> total se move (transações são 0,009% da fatura). Registro em `postmortem.md` §4,
> linha 5.

- [x] **Decisão:** A base é um **data warehouse analítico corporativo** (varejo/telecom: histórico transacional e eventos de navegação), com retenção de cinco anos, avaliado em três cenários contrastantes sobre a mesma base: **A — tudo Hot** (teto), **B — ciclo de vida** (a resposta do trabalho) e **C — tudo Archive** (piso).
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** 3,5 PB de log arquivado e 3,5 PB de data warehouse consultado não têm nada em comum além do tamanho, e “o custo” não existe sem a carga declarada. Escolhido o data warehouse porque: (i) é o objeto da disciplina — um DW é um banco de dados, um acervo de logs é um sistema de arquivos; (ii) amarra os itens 2 (DWaaS), 6 (Synapse) e 9 do roteiro numa história só, em vez de três seções desconexas; (iii) na leitura de arquivo morto “processar” é praticamente zero, e o item 9 tem dois verbos; (iv) habilita a bibliografia que o próprio enunciado indica (Silberschatz §20.7, Elmasri §25.6.2). A taxa de crescimento não foi arbitrada: é **derivada** da retenção (3.500 TB ÷ 60 meses = 58,33 TB/mês), o que reduz em um o número de premissas escolhidas livremente e faz a análise de sensibilidade recair naturalmente sobre a retenção. Os três cenários existem para que a leitura barata (arquivo morto) seja **precificada**, em vez de refutada por afirmação.
- **Consequência:** Nenhum preço é coletado antes deste bloco. A premissa de 350 TB varridos por mês é a que mais move o total e é a candidata nº 1 da análise de sensibilidade da Etapa 3 — tratada como recurso declarado, não como fragilidade escondida.

---

## 0.6 — Redundância

**Por que importa.** LRS, ZRS, GRS, RA-GRS e GZRS multiplicam o preço do
armazenamento por fatores diferentes, e cada uma vem com um SLA e uma
durabilidade anunciada diferentes. É o ponto do trabalho em que preço e o item 4
do roteiro (disponibilidade, confiabilidade) se encontram no mesmo número.

**Opções.** Uma opção fixa para todos os cenários (mais simples) · variar a
redundância como eixo de comparação (mostra a relação custo × durabilidade, que
é justamente o argumento de debate).

- [~] **Decisão:** ~~**ZRS** fixo em todos os cenários.~~ — **revisto em 06/09/2026, ainda na Etapa 0:** **ZRS** na conta que guarda Hot, Cool e Cold; a porção em **Archive** fica numa **segunda conta, LRS**. A documentação de redundância confirma que a camada Archive **não é suportada** em contas ZRS, GZRS ou RA-GZRS, e que a redundância é propriedade **da conta de armazenamento**, não do blob — logo a 0.6 original era incompatível com a 0.7. A redundância entra como eixo de comparação em **um único lugar**: três linhas (LRS, ZRS, GZRS) sobre a linha de armazenamento.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** LRS é o mais barato e o mais difícil de defender — perder um datacenter perde a base inteira, e escolhê-lo para melhorar o número é o primeiro ponto que o grupo adversário ataca. GZRS praticamente dobra a linha de armazenamento e é sobre-seguro para um DW analítico, que é **reconstruível** a partir dos sistemas fonte: a durabilidade que importa aqui é contra falha de infraestrutura, não contra perda regional. ZRS é o meio defensável. O eixo de comparação, restrito a três linhas, é a forma mais barata de fazer o item 4 do roteiro (disponibilidade, confiabilidade) parar de ser lista de adjetivos e virar número.
- **Consequência:** A durabilidade anunciada pela Microsoft — ≥ 11 noves (LRS), ≥ 12 (ZRS), ≥ 16 (GRS e GZRS) — é citada sempre **com a redundância ao lado**, com link. O Cenário B tem **duas contas e redundância mista**, declarada na tabela e não escondida. O Cenário C (tudo Archive) é necessariamente LRS ou GRS: **o cenário mais barato é também o de menor durabilidade**, e isso é argumento de debate, não detalhe de rodapé. A revisão não invalidou coleta — nenhum preço havia sido levantado.

---

## 0.7 — Camadas do Blob e política de ciclo de vida

**Por que importa.** Archive é ordens de grandeza mais barato para guardar e
caro para ler, com retenção mínima e custo de *rehydrate*. Um cenário único
responde pouco; dois ou três cenários contrastantes é o que transforma a
resposta do item 9 numa análise.

**Opções.** Tudo Hot (piso de simplicidade, teto de custo) · ciclo de vida
Hot→Cool→Archive (realista, mais trabalhoso de calcular) · tudo Archive (chão de
custo, e serve para mostrar o custo de leitura escondido).

- [x] **Decisão:** Política de ciclo de vida **Hot (0–3 meses) → Cool (4–12) → Cold (13–36) → Archive (37–60)**, distribuindo os 3.500 TB em 175 / 525 / 1.400 / 1.400 TB, ou 5 / 15 / 40 / 40%. O Cenário A mantém tudo em Hot; o Cenário C, tudo em Archive.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** Cada degrau de camada troca custo de guardar por custo de ler, e um cenário único não mostra essa troca — é o que separa uma resposta de uma análise. A distribuição não foi arbitrada: cai diretamente da ingestão de 58,33 TB/mês fixada na 0.5, e o *hot set* de 5% da 0.5 é exatamente o dos três primeiros meses. Premissas que se fecham entre si são muito mais difíceis de atacar do que oito números independentes.
- **Consequência:** 40% da base fica **offline** em Archive: a janela consultável do DW é de três anos, e os anos 4–5 são retenção de conformidade, reidratados sob demanda. O custo de *rehydrate* de 1,4 PB entra na conta e é a resposta ao argumento “bastava jogar tudo no Archive”. Retenção mínima (30 / 90 / 180 dias) é regra de **faturamento**, não restrição técnica: mover ou apagar antes do prazo cobra multa proporcional, então a política não pode saltar camadas antes do vencimento.

---

## 0.8 — O que conta como "processar", e com qual serviço

**Por que importa.** "Processar" 3,5 PB pode significar varrer tudo uma vez por
mês, servir consultas interativas, ou rodar ETL contínuo. E o serviço escolhido
muda tanto o preço quanto a unidade de cobrança — por TB varrido, por hora de
cluster, por unidade de capacidade reservada.

**Opções a considerar (e a conferir se ainda existem com esse nome).** Azure
Synapse Analytics · Azure Databricks · Microsoft Fabric · HDInsight · cluster de
VMs administrado pelo próprio grupo.

**Critério a declarar:** por que este serviço, e não os outros. "Foi o citado no
enunciado" é uma justificativa legítima — mas precisa estar escrita.

- [x] **Decisão:** **Azure Synapse Analytics**, usando os seus dois formatos de cobrança como os dois extremos da faixa de computação: *serverless SQL pool* (por TB varrido) sobre o dado frio e morno, e *dedicated SQL pool* (por DWU-hora) para o *hot set*. O Microsoft Fabric é mencionado como sucessor, mas **não é precificado**.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** É o serviço nomeado pelo enunciado como DWaaS **e** é o que reúne as três condições de uma conta reprodutível: página de preço pública, documentação de limites e oferta de reserva. Databricks e Fabric seriam escolhas defensáveis — o que a decisão exige é o critério declarado, não a exclusividade. Usar os dois formatos de cobrança expõe o achado central da seção: para a mesma carga de 350 TB/mês varridos, a conta por byte varrido e a de um cluster ligado 24 horas por dia diferem em **ordem de grandeza**, e qual delas é “o custo de processar” depende da utilização, não do tamanho da base. O Fabric não é precificado porque a unidade de capacidade (CU) não é diretamente comparável e dobraria o trabalho dentro do prazo.
- **Consequência:** Registrar no relatório que a documentação de limites do próprio *dedicated SQL pool* já abre recomendando o Fabric para cargas novas — é a armadilha de renomeação prevista no `CLAUDE.md`, flagrada com link. Registrar também que 3,5 PB só cabe no **Gen2**, cujo armazenamento columnstore é ilimitado; o limite de 240 TB comprimidos é do Gen1, e citá-lo para o Gen2 é erro.

---

## 0.9 — Fronteira de custos

**Por que importa.** A conta de nuvem tem mais linhas do que armazenamento e
computação: transações, egress, *rehydrate*, endereços IP, backup, plano de
suporte, licenças. Nenhum trabalho de uma semana modela tudo. Declarar o que
ficou de fora é mais defensável do que fingir completude — e é a diferença entre
uma delimitação e um esquecimento.

**A produzir:** duas listas, "entra na conta" e "fica de fora, e por quê".

- [x] **Decisão:** **Entra na conta:** armazenamento (GB-mês, por camada, na redundância da 0.6); operações e transações; *egress* para fora da Azure; processamento (serviço da 0.8); *rehydrate*; multa de retenção mínima; transferência de geo-replicação — esta última só se houver geo-redundância, o que com ZRS não ocorre. **Fica de fora:** plano de suporte; rede além do egress (ExpressRoute, VPN Gateway, IP público, balanceador); backup independente; licenças e Azure Hybrid Benefit; custo da migração inicial dos 3,5 PB; pessoas (engenharia de dados e operação); impostos e câmbio, já cobertos pela 0.2.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** Nenhum trabalho de uma semana modela a cauda longa de uma fatura de nuvem, e fingir completude é como se perde o debate: uma delimitação declarada é posição forte, um esquecimento descoberto pelo adversário é fatal. Cada exclusão tem motivo próprio — suporte é percentual da fatura e escolha comercial, não técnica; rede depende de uma topologia que o enunciado não especifica; licença não se aplica ao caminho PaaS escolhido; migração inicial e pessoas são custos reais, mas não estimáveis com fonte dentro do prazo.
- **Consequência:** A comparação com on-premises da Etapa 3 usa **apenas CapEx de hardware**, o que **favorece o on-premises** e torna o ponto de equilíbrio conservador — isso é declarado no relatório, não omitido. O custo de **sair** (egress de 3,5 PB de uma vez) é calculado à parte, como valor pontual, e não como linha mensal.

---

## 0.10 — Escopo do comparativo

**Por que importa.** O enunciado pede o estudo de **um** provedor. Um contraponto
pontual (o mesmo cenário de 3,5 PB precificado na AWS ou na GCP) enriquece o
debate — mas dobra a superfície de erro e pode diluir o foco. E há um grupo
adversário estudando exatamente a mesma Azure.

**Opções.** Só Azure · Azure com uma linha de contraponto na tabela do item 9 ·
Azure com seção comparativa própria.

- [x] **Decisão:** **Só Azure.** O eixo comparativo do trabalho é **nuvem × on-premises**, não Azure × AWS/GCP.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 06/09/2026
- **Justificativa:** O enunciado pede o estudo de **um** provedor, e coletar preço de um segundo dobraria a superfície da atividade de maior risco de erro de todo o trabalho, com cinco dias de prazo. O debate é contra um grupo que estudou exatamente a mesma Azure: contra ele, comparar com a AWS não rende nada — rende profundidade em Azure (a conversão para GiB, o custo de *rehydrate*, o ponto de equilíbrio). E o eixo nuvem × on-premises já é exigido pela Etapa 3 e está implícito no “vantagens e desvantagens” do item 9, então sai de graça.
- **Consequência:** Nenhum preço de outro provedor entra no relatório nem nos slides. Se algum for necessário como resposta de debate, é coletado **com fonte** em `pesquisa/tabelas.md` e fica fora do PDF — número de cabeça viola a regra dura nº 1 do repositório.

---

## 1.3 — O fator "processado ÷ varrido" do *serverless*

**Por que importa.** A premissa da 0.5 diz **350 TB varridos por mês**, e a coleta
2d mostrou que o medidor do *serverless SQL pool* **não cobra varredura**: cobra
*data processed*, que soma o dado lido, os resultados intermediários trafegados
**em formato não comprimido** e a escrita de `CETAS`. O exemplo da própria
documentação chega a **6×** o volume lido. Entre 1× e 6× a linha de processamento
varia de US$ 1.750 a US$ 10.500 por mês — mais do que qualquer outra premissa
isolada deste trabalho. É uma armadilha de **definição**, e não de unidade.

- [x] **Decisão:** Fator **2×** como caso central: **700 TB processados/mês**, ou **US$ 3.500,00**. As pontas **1×** e **6×** entram na análise de sensibilidade da Tabela 6, com o exemplo da documentação citado como teto.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** 1× pressupõe que toda consulta faz *pushdown* de predicado e projeção perfeitos sobre Parquet, ignorando que a leitura de metadados e o tráfego de resultados intermediários sempre somam alguma coisa — é a premissa mais atacável do trabalho, porque basta o outro grupo citar o exemplo dos 6 TB. 6× é o caso patológico (`SELECT *` devolvido inteiro), que num *data warehouse* com 20.000 consultas mensais de agregação não descreve o regime. 2× fica no meio, é declarado como premissa própria e vem acompanhado da faixa — e **a faixa declarada vale mais no debate do que um número solto**.
- **Consequência:** O processamento passa a ser **14,7%** do Cenário B, contra 7,3% se fosse 1×. A sensibilidade mostra que mover o fator de 2× para 6× encarece o total em **29,3%** — muito, mas **menos** do que subir a retenção de 5 para 8 anos (+50,0%). Isso confirma a aposta da 0.5: a premissa que mais move o total continua sendo a **retenção**, não a varredura. O contrapeso é citável: o *cost control* do *serverless* põe teto em TB por dia, semana e mês e **rejeita** a consulta que o estoure, então o risco do fator 6× é limitável por configuração — não é preciso descobri-lo na fatura.

---

## 1.4 — Qual motor do Synapse entra na Tabela 6

**Por que importa.** A decisão 0.8 fixou o **serviço**, não a **forma**. Os dois
motores do Synapse cobram de maneiras incomparáveis: o *serverless* cobra por byte
processado e não cobra nada quando ninguém consulta; o *dedicated pool* cobra por
hora ligada, com consulta ou sem. Para a mesma carga de 350 TB/mês os dois diferem
por **ordem de grandeza**, e a variável que produz a diferença não é o tamanho da
base — é a **utilização**.

- [x] **Decisão:** **Só *serverless*** no caso central dos três cenários. O *dedicated pool* entra como **linha de sensibilidade**, com DW1000c em dois regimes: 24×7 (US$ 11.023,00/mês) e horário comercial, 176 h/mês (US$ 2.657,60/mês).
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** As 20.000 consultas/mês da 0.5 dão cerca de **27 por hora** — ciclo de trabalho baixo demais para pagar *cluster* ocioso, e o *dedicated pool* cobra hora ligada, não hora usada. A escolha também é a coerente com a decisão 0.3, que fixou *pay-as-you-go* como base. E preserva o achado que a 0.8 queria expor: o contraste entre os dois motores aparece **na sensibilidade**, onde é argumento, em vez de virar o número de capa, onde seria uma premissa de utilização escondida dentro de um total.
- **Consequência:** A Tabela 6 não tem linha de DWU-hora nem de armazenamento de *pool* dedicado (US$ 23,00 por TB-mês, cobrado à parte do Blob) — ambos ficam registrados na `tab:synapse` e na sensibilidade. Quem no debate defender o *dedicated pool* está defendendo uma premissa de utilização, e a resposta é pedir o número de horas ligadas. A oferta de **reserva** (−37,0% em 1 ano, −65,0% em 3) só existe no dedicado: o *serverless* não tem o que reservar, e isso é uma desvantagem real do caminho escolhido, a declarar em vez de omitir.

---

## 1.5 — De onde sai o preço de hardware do contraponto *on-premises*

**Por que importa.** A regra dura nº 1 do `CLAUDE.md` exige que todo número venha de
documentação ou página de preço **oficial da Microsoft**. O ponto de equilíbrio
contra infraestrutura própria — que o `ROADMAP.md` prevê como a pergunta certa do
debate — precisa de preço de **hardware**, que a Microsoft não publica. A regra,
lida ao pé da letra, proibiria a seção inteira.

- [x] **Decisão:** **Exceção declarada, com o mesmo rigor e outra origem.** Preço de hardware pode vir de **página de preço pública de fabricante** (Dell, HPE, Supermicro ou equivalente), com **URL e data de acesso na mesma linha**, exatamente como qualquer outro número. Continua valendo tudo o mais: blog não é fonte, "preço de mercado" de cabeça não é fonte, e o que não for encontrado vira **"não encontrado"**.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** A regra nº 1 existe para impedir número plausível sem fonte, e não para privilegiar a Microsoft — o domínio dela na regra é consequência de o trabalho ser sobre Azure, não o princípio. Abandonar a comparação seria abrir mão justamente do número que o outro grupo provavelmente não terá, e que o `ROADMAP.md` já identificou como munição de debate. Faixa de estudo de TCO foi descartada como fonte primária por embutir premissas de terceiros que não dá para auditar em cinco dias — pode entrar como contraste, nunca como base.
- **Consequência:** A regra nº 1 do `CLAUDE.md` ganha a resssalva remetendo a este bloco. A comparação herda a delimitação da **0.9**, que manda usar **apenas CapEx de hardware** — sem energia, espaço, rede, pessoal nem substituição de disco. Isso **favorece o on-premises** e torna o ponto de equilíbrio deliberadamente **conservador**: se a nuvem ganhar nessa conta, ganha com folga. A assimetria precisa estar escrita ao lado do resultado, porque é o primeiro contra-ataque óbvio — e admiti-la antes vale mais do que ser pego nela.

---

## Decisões que surgirem depois

Decisão tomada fora da Etapa 0 entra aqui, numerada a partir de 1.1, com o mesmo
formato. Toda decisão registrada aqui precisa de uma linha correspondente em
`postmortem.md` §2 — é ali que ela conta ponto.

---

## 1.1 — Namespace do *data lake*: plano ou hierárquico (ADLS Gen2)

**Por que importa.** O enunciado nomeia "Azure Blob Storage", e a leitura literal
disso é a conta de **namespace plano**, onde "pasta" é só um prefixo no nome do blob.
Ligar o *hierarchical namespace* transforma a mesma conta em **Azure Data Lake
Storage Gen2**: diretório de verdade, com *rename* e *delete* atômicos, ACL POSIX e o
driver ABFS que Spark e Synapse usam. Não é outro produto nem outra conta — é a mesma
GPv2 com um sinalizador ligado na criação. Mas **muda a tabela de preços**, e a Etapa 3
precisa saber qual das duas está usando antes de somar qualquer coluna.

- [x] **Decisão:** **Ligar o *hierarchical namespace*** — a conta é **ADLS Gen2**. A Tabela 5 passa a ser cotada no produto `General Block Blob v2 Hierarchical Namespace`, e o namespace plano vira a célula de comparação da 5.4.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** A decisão 0.5 já fixou a carga como tabelas colunares Parquet/Delta consultadas pelo Synapse — e isso **é** ADLS Gen2 na prática: o conector do Synapse fala ABFS, e o *compaction* de Delta depende de *rename* de diretório, que num namespace plano é um laço de cópia objeto a objeto. Escolher o plano seria descrever uma arquitetura que ninguém implementaria para essa carga. O preço não foi o critério porque **não pesa**: sobre o Cenário B a diferença é de **+US$ 4,94/mês**, ou **0,025%** da conta — e no Cenário A o ADLS Gen2 chega a ser **US$ 36,52/mês mais barato**, porque a terceira faixa da Hot é ligeiramente menor. A objeção de que "o enunciado disse Blob Storage" se responde numa frase: ADLS Gen2 **é** Blob Storage, com um sinalizador — mesmo serviço, mesmo endpoint, mesmos medidores de capacidade.
- **Consequência:** As operações ficam de **25% a 30%** mais caras em todas as camadas, o que é irrelevante nesta carga (transações são ~0,01% da fatura) mas deixaria de ser numa carga de muitos objetos pequenos — registrar isso ao lado da análise de sensibilidade do tamanho do objeto. O ADLS Gen2 também **não suporta page blobs**, o que não afeta este trabalho. A Tabela 5 e o script `pesquisa/confere-precos.py` passam a citar o produto HNS; o namespace plano continua medido na 5.4, para que a comparação seja verificável e não afirmada.

---

## 1.2 — O que fazer com a *Smart tier*

**Por que importa.** A coleta da Etapa 2a encontrou uma **quinta camada**, já em
disponibilidade geral, que a maior parte do material sobre Azure ainda não cita: a
*Smart tier* move o objeto sozinha entre Hot, Cool e Cold conforme o acesso, sem
multa de retenção mínima e sem taxa de recuperação. É a alternativa automática à
política manual da decisão 0.7. Ignorá-la seria perder o achado; transformá-la em
quarto cenário custaria uma Etapa 3 inteira a mais.

- [x] **Decisão:** **Nota de rodapé no relatório, mais uma linha na análise de sensibilidade da Tabela 6.** Não vira coluna: os cenários continuam sendo **A**, **B** e **C**.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** O resultado já é conhecido e não é competitivo: **US$ 23.894/mês contra US$ 19.917** do Cenário B, **+20%** — e a razão é estrutural, não conjuntural: o piso da *Smart tier* é a **Cold**, porque ela **não suporta Archive**, que é quatro vezes mais barata. Uma coluna inteira na Tabela 6 gastaria a aritmética da Etapa 3 para chegar a uma conclusão que cabe em duas frases, com entrega em 11/09. O valor do achado está na **citação**, não na coluna: mostra documentação atual conferida, e é diferenciação direta contra o outro grupo que apresenta Azure.
- **Consequência:** A nota precisa dizer as três coisas que a tornam defensável no debate — que a *Smart tier* **existe e é GA**, que ela **dispensa** multa de retenção e taxa de recuperação (que são exatamente os custos escondidos da 0.7), e que mesmo assim **perde por 20%** por não alcançar a Archive. Se alguém no debate propuser "automatize com a Smart tier", a resposta já está escrita com número. Exige ZRS, GZRS ou RA-GZRS — compatível com a 0.6 nas camadas quentes, incompatível com o LRS da Archive, o que é outra forma de dizer a mesma limitação.

---

## 1.6 — Como o Cenário C reidrata (aberta — decisão do grupo)

**Por que importa.** É a única premissa da Etapa 3 que muda o **resultado de capa**,
e não só um total. Na aritmética que estava em `pesquisa/cenario.py` o Cenário C
custava US$ 22.723,19/mês e ficava a 95% do Cenário B — o que sustentava a frase
"tudo Archive não compensa". Refeita a conta, o C custa **US$ 14.971,21**, ou
**62,7%** do B: passa a ser o cenário mais barato, e o argumento contra ele deixa de
ser preço e passa a ser **prazo**. A conclusão do trabalho não muda; a razão dela
muda por inteiro, e é a razão que se defende no debate.

**As três escolhas embutidas**, cada uma com o seu número:

| Escolha | Adotada no caso central | Alternativa | Efeito |
|---|---|---|---|
| O que se reidrata | o dado **distinto** — o *hot set*, 162.981 GiB (P7) | o **volume varrido**, 325.963 GiB (P8) | +US$ 7.752/mês. É o erro da linha 13 do post-mortem, não uma opção: o objeto é lido duas vezes, mas sai do Archive uma vez |
| Como se reidrata | por **cópia** — o original fica em Archive | por **mudança de camada** | +US$ 645,41/mês de multa pró-rata: o *hot set* do C é o dado mais novo, e está em Archive há menos dos 180 dias de mínimo |
| Cache entre meses | **não há** — reidrata o *hot set* inteiro todo mês | reidrata só a coorte nova e segura a cópia os 3 meses da janela | **−16,4%**, US$ 12.512,10/mês |

Só a terceira linha é decisão em aberto. A primeira é correção de erro; a segunda é
a leitura que evita uma multa e está declarada na 6.3.

- [x] **Decisão:** **Caso central sem cache entre meses** — o Cenário C reidrata o
      *hot set* inteiro todo mês, a **US$ 14.971,21/mês**. A variante que reidrata só
      a coorte nova e segura a cópia online pelos três meses da janela
      (US$ 12.512,10, −16,4%) fica **citada na 6.3**, não adotada.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** O Cenário C existe como **piso**, e um piso que mantém camada
      de cache online é o Cenário B com outro nome — a comparação perderia o
      contraste que ela existe para produzir. A variante não é descartada: fica
      escrita com número, que é o que serve no debate se alguém propuser exatamente
      ela. E manter o caso central na leitura mais cara é coerente com a postura do
      resto do trabalho, onde a delimitação declarada vale mais do que o total
      otimista.
- **Consequência:** O argumento contra "bastava jogar tudo no Archive" **não é mais
      de preço** — o C é 37,3% mais barato que o B. Passa a ser de **prazo**, e a
      6.3 tem de carregar as duas ressalvas do teto de vazão: que os 10 GiB/h são da
      recuperação **prioritária**, e que o limite é **por conta**. Trocar de caso
      central depois é mudar `cenario_c(segura_copia=True)` e retranscrever a Tabela
      6 da saída; nenhum preço unitário é afetado.

---

## 1.7 — A linha de reserva de capacidade da Tabela 6 (aberta — decisão do grupo)

**Por que importa.** A decisão **0.3** prometeu "uma linha adicional na Tabela 6
[com] o total de três anos sob reserva de capacidade de três anos", mas a Etapa 2
não coletou esse preço — a linha estava prometida e sem insumo. A coleta foi feita
agora (nota [9] da Tabela 6) e trouxe dois fatos que **contradizem a nota de
consequência da própria 0.3**: existe reserva para a camada **Archive**, e **não
existe** nenhum SKU **Cold** em East US. A decisão 0.3 em si não muda — o que muda é
o alcance da linha que ela pediu.

**O que a reserva alcança**, e o que fica de fora: desconto de 38% em Hot e Cool e
22% em Archive, sobre o armazenamento apenas. A **Cold**, que é 40% da base do
Cenário B, fica a *pay-as-you-go* por não ter SKU; e o *serverless* não tem o que
reservar (decisão 1.4). Resultado: o total do Cenário B cai **22,3%** em três anos,
de US$ 859.028,78 para **US$ 667.774,55** — bem menos do que os 38% que a manchete
do desconto sugeriria.

**A simplificação que precisa de aceite.** A reserva é vendida em blocos de 100 TiB,
1 PiB e 10 PiB, com desconto crescente por bloco. A linha aplica a taxa do bloco de
**1 PiB** ao volume inteiro de cada camada, em vez de montar a combinação de blocos
que cobre cada volume e deixar o excedente a *pay-as-you-go*. Isso é **otimista para
a reserva** — blocos de 100 TiB descontam 34%, não 38% —, e a direção do erro está
declarada na nota [9].

- [x] **Decisão:** **Manter a simplificação**, com a ressalva escrita ao lado do
      número: a taxa do bloco de 1 PiB aplicada ao volume inteiro de cada camada, e
      a Cold a *pay-as-you-go* por não ter SKU em East US. Total de três anos do
      Cenário B sob reserva: **US$ 667.774,55**, −22,3%.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** A linha existe para dar a **ordem de grandeza** do compromisso
      plurianual — que é o que a 0.3 quis quando disse que uma reserva de três anos é
      economicamente a mesma forma de compromisso que comprar hardware. Não é uma
      cotação de compra, e montar a combinação de blocos gastaria a aritmética da
      etapa para mover um número que já está declarado como otimista. A ressalva
      escrita é mais barata que a precisão, e no debate ela é mais forte: quem
      apontar a simplificação encontra a nota antes de fazer a pergunta.
- **Consequência:** O número a defender no debate **não é o desconto de 38%** da
      manchete, e sim os **22,3%** do total — a diferença entre os dois é toda ela a
      Cold sem SKU e o *serverless* sem o que reservar. É o ponto que alimenta o
      contraponto *on-premises* do bloco 3b: o compromisso de três anos na nuvem
      desconta menos do que parece.

---

## 1.8 — Qual esquema de redundância é o caso central do contraponto on-premises (aberta — decisão do grupo)

**Por que importa.** É a premissa que mais move o resultado do bloco 3b — mais do
que o preço do hardware. O mesmo nó, o mesmo preço e a mesma base produzem um ponto
de equilíbrio de **17,8** ou de **44,4 meses** conforme o esquema, uma diferença de
2,5×. Deixar isso implícito dentro de uma expressão como "3,5 PB úteis" seria
esconder a premissa mais atacável do bloco dentro de uma palavra.

| Esquema | Nós | CapEx | Equilíbrio vs. B | O que tolera |
|---|---|---|---|---|
| RAID-6 no nó (22+2) | 8 | 423.633,60 | **17,8 meses** | 2 discos por nó — **não** tolera perder um nó |
| **Código de apagamento 8+2 entre nós** | 9 | 476.587,80 | **20,0 meses** | 2 nós inteiros |
| Replicação 3× | 20 | 1.059.084,00 | **44,4 meses** | 2 nós inteiros, com 3 cópias |

- [x] **Decisão:** **Código de apagamento 8+2 entre nós** como caso central — 9 nós,
      CapEx de **US$ 476.587,80**, ponto de equilíbrio em **20,0 meses** contra o
      Cenário B a *pay-as-you-go* e **25,7 meses** contra o mesmo cenário sob
      reserva. As outras duas linhas ficam na tabela como faixa.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** O RAID-6 não é comparável: um cluster de 8 nós guardando um
      único acervo não sobrevive à perda de um nó, e o Cenário B da nuvem sobrevive
      à perda de uma zona inteira — usá-lo como caso central seria comprar o número
      mais favorável ao on-premises com um domínio de falha que ninguém aceitaria.
      A replicação 3× tolera exatamente o mesmo que o 8+2 gastando 2,4× mais
      hardware, e nenhum projeto novo nesta escala a escolheria. O 8+2 é o que um
      sistema de armazenamento distribuído faz por padrão, e é o único dos três que
      se pode defender sem explicação adicional.
- **Consequência:** Nenhum esquema priced aqui iguala o ZRS, que espalha por três
      zonas com energia e rede independentes — as três linhas são de **um sítio**.
      A ressalva fica escrita na 6.4 ao lado do número, porque é o primeiro
      contra-ataque do debate. Trocar o caso central é trocar uma linha de
      `ESQUEMAS` em `pesquisa/cenario.py` e retranscrever a 6.4 da saída.

---

## 1.9 — Conferência estrutural do LaTeX: script ou revisão humana

**Por que importa.** O `relatorio/confere-tex.py` era a condição de término escrita
nos contratos das etapas 2e, 3d e 3e, e estava escrito também no checklist da
Etapa 8. Tirá-lo não é arrumar o repositório: muda o que "pronto" significa nas
cinco etapas que faltam.

O que o script cobria, e o que sobra sem ele:

| O que ele via | Sobra sem ele |
|---|---|
| `\cite` órfão — o Tectonic sai com **código 0** e cala | `grep undefined relatorio/main.log` |
| `\ref` órfão — o log **não nomeia** o rótulo | o mesmo `grep`, sem dizer qual rótulo |
| blocos `% >>>` pendentes | `grep -c "^ *% >>>" relatorio/main.tex` |
| `Overfull \hbox` — transbordo de coluna | `grep -c Overfull relatorio/main.log` |

- [x] **Decisão:** remover o `relatorio/confere-tex.py`. A conferência estrutural
      do LaTeX passa a ser **humana**, na revisão cruzada entre integrantes que a
      Etapa 8 já previa. Os dois scripts que restam — `confere-precos.py` e
      `confere-copia.py` — ficam, porque cobrem regras que nenhuma leitura pega:
      preço que mudou na API, e número redigitado em vez de copiado.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** Das quatro coisas que o script fazia, três eram `grep` sobre
      arquivos que a compilação já produz, e a quarta — nomear o `\ref` órfão —
      economiza uma busca no fonte. Cento e trinta linhas de Python para isso são
      cerimônia, e cerimônia num repositório pequeno cobra manutenção sem devolver
      confiança. `\cite` e `\ref` quebrados aparecem no PDF como **[?]** e
      **??**, que o revisor vê antes do avaliador.
- **Consequência:** O risco que fica é o silencioso: o Tectonic sai com código 0
      num documento com referência quebrada, então "compilou" deixa de ser
      evidência suficiente e o **PDF precisa ser aberto**. O contador de `% >>>`
      da Etapa 8 e o de `Overfull \hbox` passam a ser rodados à mão — os comandos
      estão no `README.md` e no checklist da Etapa 8, com os valores de referência
      do fim da Etapa 3: **88** blocos pendentes e **2** transbordos. Os contratos
      das etapas 2e, 3d e 3e continuam citando o script e **não foram reescritos**:
      eles registram o que foi prometido e cumprido na época, e reescrever contrato
      fechado depois do fato é exatamente a racionalização que o `CLAUDE.md` proíbe.

---

## 1.10 — Posição da legenda nas tabelas

**Por que importa.** São treze `longtable` no relatório, e a posição da legenda
é uniforme por decisão, não por acidente de quem escreveu cada uma.

- [x] **Decisão:** legenda **abaixo** da tabela, em todas as `longtable`. Na
      prática, o par `\caption` + `\label` sai do bloco de cabeçalho e entra no
      `\endlastfoot`, depois da nota de rodapé.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** preferência do grupo. É também a convenção da maior parte
      dos periódicos de computação, e mantém coerência com as duas tabelas do
      Post-Mortem, escritas em `table[H]`, que já tinham a legenda embaixo.
- **Consequência:** a numeração das tabelas não muda, porque o `\caption` é
      executado uma única vez, no rodapé da última página da tabela. Em tabela que
      quebra de página, a legenda aparece só no fim — quem procura o número da
      tabela numa página intermediária depende da linha de continuação, que já
      existia em oito das treze.

---

## 1.11 — A Tabela 3 (características) vira texto

**Por que importa.** O item 4 do roteiro pede sete características. Estavam numa
tabela de cinco colunas e sete linhas, que ocupava três páginas e obrigava a ler
prosa dentro de célula estreita.

- [x] **Decisão:** cada característica vira uma **subseção** da Seção 3, com o
      conteúdo das quatro células — como se mede, mecanismo na Azure, valor ou
      SLA, contrapartida — escrito em texto corrido. No fim da seção sobra uma
      tabela-resumo de **três colunas** (característica, valor de referência,
      contrapartida), uma linha por característica, que herda o rótulo
      `tab:caracteristicas`.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** o conteúdo era texto desde o começo. Célula de tabela é para
      valor que se compara na vertical; a tabela antiga comparava frases. A
      tabela-resumo preserva o que de fato se lê em coluna: o número que ancora
      cada característica e o que se paga por ele.
- **Consequência:** nenhum número saiu do documento, e a `confere-copia.py`
      continua passando (246 números, todos em `pesquisa/tabelas.md`). A janela
      de conferência do script passou a ancorar em `\label{sec:caracteristicas}`
      em vez de `\label{tab:caracteristicas}`, para cobrir também a prosa nova.
      A divergência entre a documentação e o SLA quanto à disponibilidade de
      leitura em Cool e Cold, que vivia na nota da tabela, virou um parágrafo
      nomeado na subseção de Disponibilidade.

---

## 1.12 — Nível de detalhe das notas de rodapé das tabelas

**Por que importa.** As notas em corpo miúdo sob cada tabela vinham crescendo, e
parte do que estava lá é registro de processo — como o preço foi coletado, qual
nome de medidor a API usa, por que a página continua citada. Isso é `DECISOES.md`
e `postmortem.md`, e a proposta do trabalho não pede esse detalhe no entregável.

- [x] **Decisão:** a nota de rodapé de tabela guarda três coisas, e só: os
      **qualificadores** (região, camada, redundância, moeda, data), o que é
      preciso para **ler a tabela** (unidade, como as faixas se somam, o que a
      coluna significa) e as **ressalvas** — "não encontrado", divergência entre
      fontes, premissa em vez de medição. Metodologia de coleta e nota de
      nomenclatura saem.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 07/09/2026
- **Justificativa:** a regra dura do `CLAUDE.md` é fonte e data em toda linha
      numérica, e ela sobrevive: a citação e a data ficam. O que saiu não era
      procedência, era relato de como a procedência foi obtida.
- **Consequência:** saíram do `.tex`, na primeira rodada:

  | Onde | O que saiu | Onde continua |
  |---|---|---|
  | Tabela 5 | "Como estes valores foram obtidos" — a página devolve `$-`, os valores vêm da API | virou uma frase nos qualificadores, com as duas citações |
  | Tabela 5 | "Por que a região é uma decisão de custo" — Brazil South a 0,040700 e 0,003620 | `pesquisa/tabelas.md`; os percentuais (+56,5% e +265,7%) seguem na Seção 3.7 |
  | Tabela 6 | "Em carga de muitas operações pequenas, a transação domina o total" | é a primeira linha da Tabela 13, de sensibilidade |
  | Tabela 6 | "Nota de medidor" — `Archive LRS Read Operations` × `Archive Read Operations` | `pesquisa/tabelas.md` (linhas 357 e 1126) e o `confere-precos.py`, que é quem consulta a API |
  | Tabela 7 | conferência da API contra o HTML estático da página de banda | `postmortem.md` §4 |
  | Tabela 8 | "Dois pontos de nomenclatura" — Fabric para cargas novas, 240 TB é do Gen1 | célula do Synapse na Tabela 4 e `postmortem.md` §3, Prompt 2 |
  | Tabela 10 | "Custo de sair, à parte" — os 178.685,00 | Seção 4.2.2 e a lista de desvantagens, onde já estava |
  | Tabela 4 | lista dos três nomes corrigidos | `postmortem.md` §5, lição de 06/09/2026, para onde a nota agora aponta |

  Nenhum número que sustenta uma conta saiu. A `confere-copia.py` passa com 246
  números, contra 251 antes, e todos continuam em `pesquisa/tabelas.md`.

---

## 1.13 — Citação de fonte em inglês: original ou tradução

**Por que importa.** O material deste trabalho é quase todo em inglês — a
documentação da Microsoft, o SLA, a SP 800-145 e os livros da disciplina. As
Seções 3 e 4 foram escritas com as citações no **original**, entre aspas e em
itálico. A Seção 2 abriu a questão porque as citações ali são longas: a
definição do NIST tem quatro linhas, e o leitor do relatório é uma banca em
português.

**Opções.** Original, que é literal e conferível letra a letra · tradução no
corpo com o original em nota de rodapé, que é o mais rigoroso e o mais pesado ·
tradução no corpo com a marca `tradução nossa` na citação, que é a prática
corrente em trabalho acadêmico brasileiro.

- [~] **Decisão:** trecho citado de fonte em inglês vai **traduzido no corpo**,
      entre aspas e em itálico, com a marca **`tradução nossa`** dentro da
      própria citação — `\cite[p.~993, tradução nossa]{silberschatz2020}`. O
      original não é reproduzido em nota de rodapé.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 09/09/2026
- **Justificativa:** o idioma do material é o português (`CLAUDE.md`,
      *Ferramentas*), e uma citação de quatro linhas em inglês no meio de um
      parágrafo em português trava a leitura de quem vai corrigir e de quem vai
      debater. A marca `tradução nossa` mantém a honestidade da citação: ela
      declara que o texto entre aspas foi tocado, e a página ao lado permite
      abrir a fonte e conferir. A nota de rodapé com o original seria mais
      completa, mas multiplicaria as notas numa seção que já tem oito citações.
- **Consequência:** vale para o `main.tex` inteiro, não só para a Seção 2. ~~As
      Seções 3 e 4 estão hoje com as citações no original e ficam **em
      divergência declarada** até a passada da **Etapa 6.1**, que é quando elas
      são traduzidas na mesma convenção.~~ Termo técnico que não tem tradução
      estável — *block blob*, *rehydrate*, *data processed*, *soft delete* —
      continua no original e em itálico, porque é nome de coisa, e não trecho
      citado. Em `pesquisa/tabelas.md` a citação permanece no **original**: é
      nota de coleta, e ali o que importa é bater com a página.

**Revisão de 09/09/2026 — a Seção 3 sai da divergência agora.**

- **Decisão:** as oito citações da Seção 3 são traduzidas dentro da **Etapa 5**,
      e não na 6.1. A **Seção 4** continua em divergência declarada até a 6.1.
- **Quem / quando:** Daniel Rebouças de Sousa Barros — 09/09/2026
- **Justificativa:** a Etapa 5 reescreve parágrafo por parágrafo da Seção 3 de
      qualquer forma. Traduzir junto custa uma passada; traduzir na 6.1 custa
      abrir os mesmos parágrafos uma segunda vez, com o risco de a segunda
      passada tocar prosa que a Etapa 5 já tinha fechado. A Seção 4 não se abre
      nesta etapa, então para ela a espera não cobra nada.

## 1.14 — Orquestração e camada SQL da arquitetura final

- [x] **Decisão:** usar **ADF para ingestão e orquestração externa**, **Lakeflow
      Jobs para as tarefas internas Bronze–Silver–Gold** e **Databricks SQL para
      servir a Gold ao Power BI**. Synapse serverless permanece como alternativa
      completa ao caminho MDF, não como etapa obrigatória depois do Databricks.
- **Quem / quando:** Hugo Leandro Antunes — 11/09/2026
- **Justificativa:** a separação mantém no ADF as dependências entre fontes e
      serviços, sem duplicar no ADF o DAG detalhado que o Lakeflow Jobs já opera.
      Databricks SQL evita uma segunda camada analítica entre Gold e BI e preserva
      Unity Catalog e Delta no caminho principal. A recomendação é plausível, não
      universal: equipes centradas em ADF/MDF ou cobrança por TB podem preferir
      Synapse.
- **Consequência:** o cenário Databricks passa a incluir um warehouse serverless
      Medium, 24 DBU/h, ativo 6 h/dia, a US$ 0,70/DBU-h: **US$ 3.024,00/mês**.
      O caminho MDF mantém Synapse em 700 TB × US$ 5/TB: **US$ 3.500,00/mês**.
      O subtotal final é **US$ 29.902,48** para ADF + Databricks Jobs + Databricks
      SQL e **US$ 31.952,64** para ADF + MDF + Synapse. O ponto de equilíbrio da
      camada SQL é 6,94 h ativas/dia; horas e desempenho precisam de benchmark.
- **Consequência:** ao fim da Etapa 5 a divergência declarada é só da Seção 4, e
      é isso que a Etapa 6.1 herda. A convenção não muda — muda só quando ela se
      aplica a esta seção.
