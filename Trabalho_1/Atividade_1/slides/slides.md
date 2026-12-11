---
theme: academic
title: Dispositivos de Armazenamento Físico para SBD
info: |
  Trabalho 1 — Construção de Bancos de Dados (UFRJ)
mdc: true
layout: cover
coverDate: ''
fonts:
  sans: 'Lato'
  serif: 'EB Garamond'
  mono: 'Fira Code'
  weights: '300,400,700'
  provider: 'none'
---

<style>
/* Título original (46 caracteres) em text-6xl/leading-20 do tema quebra em
   3 linhas e estoura a altura do slide — a lista de 5 autores + rodapé não
   cabiam mais. Reduz só aqui, sem mexer no restante do tema. */
.slidev-layout.cover h1 { font-size: 2.6rem; line-height: 1.15; }
.slidev-layout.cover h1 + p { margin-top: 0.5rem !important; }
</style>

# Dispositivos de Armazenamento Físico para SBD

Interfaces e parâmetros para o Gerente de Armazenamento

<div class="pt-6 text-sm leading-snug">

Daniel Rebouças de Sousa Barros — DRE 123273542<br />
Hugo Leandro Antunes — DRE 123143543<br />
Jeson Wen Chen — DRE 123051893<br />
João Batista Brasil Junior — DRE 121091172<br />
Pedro Cintra Silveira — DRE 123419342

</div>

<div class="pt-3 text-xs opacity-60 leading-snug">

Universidade Federal do Rio de Janeiro — Construção de Bancos de Dados<br />
Prof. Milton Ramirez — Setembro de 2026

</div>

<!-- Folha de rosto. Só os nomes e o professor em voz alta — não precisa ler DRE. -->

---
layout: default
---

# Roteiro

<div class="roteiro">
<div><span>1</span><b>Fundamentos</b>hierarquia e mídia</div>
<div><span>2</span><b>Impacto</b>gerente de armazenamento</div>
<div><span>3</span><b>Tabela 16.1</b>atualizada</div>
<div><span>4</span><b>Interfaces</b>de conexão</div>
<div><span>5</span><b>Conclusões</b>o que mudou de sinal</div>
</div>

<div class="takeaway">
Atualizar a Tabela 16.1 (2014 → 2026) e comparar as 31 linhas de conexão, ligadas por um eixo: parâmetros para o Gerente de Armazenamento do SGBD.
</div>

<div class="three-cols compact mt-6">
<div><b>Dado</b><br />Ficha técnica de fabricante, 2026</div>
<div><b>Conta</b><br />Fórmulas do próprio livro-texto</div>
<div><b>Achado</b><br />O que mudou de sinal em 12 anos</div>
</div>

<div class="source">Síntese do relatório, seções 2 a 6</div>

<!-- Passar rápido — cada seção é anunciada de novo no próprio header dela. -->

---
layout: section
---

# 1. Fundamentos

---
layout: figure
figureUrl: /hierarquia-memoria.png
figureCaption: 'Preço por GB e tempo de acesso, por camada da hierarquia (Tabela 16.1 atualizada).'
---

# Hierarquia de memória

<div class="takeaway small">
Os degraus não andaram do mesmo jeito — nem no preço, nem no tempo: da RAM ao SSD são <b>×138</b> de preço por GB contra <b>×1.667</b> de tempo de acesso.
</div>

<!-- Pagar a latência do SSD em vez da do disco: 9,6× mais caro em 2014, 3,4× hoje (números já no gráfico). A vantagem de tempo não mudou; só o preço dela caiu. -->

---
layout: default
---

# RAM: a única que não ficou mais barata

<div class="three-cols compact">
<div><b>RAM</b><div class="stat up">+7,3%</div>preço real por GB, 2014→2026</div>
<div><b>SSD</b><div class="stat down">−76,4%</div>mesmo período, mesma correção</div>
<div><b>Demais linhas</b><div class="stat down">todas caem</div>pen drive, disco, fita</div>
</div>

<div class="takeaway mt-8">
É o oposto do que a fonte que este trabalho atualiza afirma na mesma página da Tabela 16.1: <i>“cost of storage is generally going down at all levels of this hierarchy”</i>.
</div>

<div class="source">Valores corrigidos pela inflação (CPI-U). Relatório, seção 3.1</div>

<!-- A demanda de data center para IA por DRAM é a causa apontada no relatório. -->

---
layout: default
---

# Disco: latência parada, varredura triplicou

$$
t_{\text{acesso}} = t_{\text{seek}} + t_{\text{rotacional}} + t_{\text{transferência}}
$$

<div class="two-cols compact mt-6">
<div><b>Latência rotacional</b><br />4,16 ms a 7.200 rpm — <b>idêntica à de 2014</b>. Nenhum fabricante publica mais o tempo de busca.</div>
<div><b>Varredura completa</b><br />Percorrer o disco inteiro passou de 11,1 h para <b>30,3 h</b> (×2,7). Só a capacidade cresceu.</div>
</div>

<div class="takeaway mt-8">
O disco não ficou mais lento — ficou maior, e tudo que depende de atravessá-lo inteiro ficou mais caro.
</div>

<div class="source">Relatório, seção 3.3</div>

<!-- O seek sumiu do datasheet; a rotação não muda porque 7200rpm é padrão da classe há 20 anos. -->

---
layout: default
---

# SSD: a armadilha da interface de blocos

<div class="stack">
<div><b>SGBD</b><span>pede leitura e escrita em páginas de 4 ou 8 KB</span></div>
<div><b>Interface por blocos</b><span>a mesma do disco magnético — esconde tudo o que vem abaixo dela</span></div>
<div><b>FTL</b><span>tradução de endereço e coleta de lixo, dentro do dispositivo</span></div>
<div><b>NAND</b><span>grava em <b>página de ~4 KB</b>, mas só apaga em <b>bloco 64 a 256× maior</b></span></div>
</div>

<div class="takeaway">
O acesso aleatório deixou de ser caro; a escrita ganhou um custo que só aparece depois — e a interface não mostra nenhum dos dois.
</div>

<div class="source">Relatório, seção 3.4</div>

<!-- Prepara o terreno pro write amplification, na seção de Impacto. -->

---
layout: default
---

# RAID: mesma confiabilidade, mais exposição

Refazendo a conta clássica do livro — $MTTF^2/(2 \times MTTR)$ — com o tempo de
reconstrução real (30,3 h em vez de 10 h):

<div class="two-cols compact mt-5">
<div><b>Livro (MTTR = 10 h)</b><div class="stat">5,0×10⁸ h</div></div>
<div><b>Disco de 2026 (MTTR = 30,3 h)</b><div class="stat up">1,65×10⁸ h</div></div>
</div>

<div class="takeaway mt-8">
Nada mudou na confiabilidade do dispositivo — só a capacidade, e com ela a janela sem redundância. O MTTF do conjunto cai a 1/3.
</div>

<div class="source">Fórmula de Silberschatz, cap. 11; parâmetros do relatório, seção 4.4</div>

<!-- Ninguém piorou o disco — o disco só ficou maior. -->

---
layout: default
---

# Fita e óptico: lentos, mas os únicos que desconectam

| Mídia | Tempo de acesso | Relação com o disco | O que entrega |
|---|---|---|---|
| **Magnetic Disk** | 10 ms | referência | acesso online |
| **Optical Storage** | 180 ms | 18× mais lento | retenção em mídia removível |
| **Magnetic Tape** | 10–80 s | 1.000 a 8.000× mais lento | retenção e isolamento físico |

<div class="takeaway small">
Nenhuma política de cache resolve três ordens de grandeza. O que essas mídias oferecem não é desempenho: é retenção — fora do drive, não são alcançadas por ransomware, erro de operação ou falha de software.
</div>

<div class="source">Tabela 16.1 atualizada; relatório, seções 3.5 e 3.6</div>

<!-- Óptico profissional está sendo descontinuado pelos próprios fabricantes (Sony, Pioneer) — mencionar se perguntarem. -->

---
layout: section
---

# 2. Impacto no Gerente de Armazenamento

---
layout: default
---

# Página do SGBD × setor físico do disco

| Unidade | Tamanho | Relação |
|---|---|---|
| **Setor físico do disco adotado** | 4.096 B (sob emulação 512e) | unidade indivisível de escrita |
| **Página do SGBD — 4 KB** | 4.096 B | exatamente **1 setor** |
| **Página do SGBD — 8 KB** | 8.192 B | exatamente **2 setores** |
| **Escrita menor ou desalinhada** | < 4.096 B | leitura-modificação-escrita do setor inteiro |

<div class="takeaway small">
O custo do desalinhamento é pago dentro do disco e é invisível para o SGBD — não aparece em nenhuma métrica que o gerente de armazenamento colete.
</div>

<div class="source">Nem Silberschatz nem Elmasri distinguem setor lógico (512 B) do físico (4.096 B). Relatório, seção 4.1</div>

<!-- Por isso a escolha de tamanho de página deixou de ser arbitrária. -->

---
layout: default
---

# SSD não tem seek — o modelo perdeu o insumo

<div class="two-cols evidence">
<div>
<h2>O dado publicado não serve</h2>
<p><b>Fabricante:</b> 1,85 a 2,6 milhões de IOPS.</p>
<p><b>Condição:</b> 256 filas simultâneas — não ao QD-1 (fila única) que a fórmula clássica pede.</p>
</div>
<div>
<h2>Calibrando mesmo assim</h2>
<p><b>Ponto de troca índice × varredura:</b> <i>f</i>* = <i>t</i><sub>T</sub> / (<i>t</i><sub>S</sub> + <i>t</i><sub>T</sub>).</p>
<p><b>Resultado:</b> janela 1,5 a 4× mais larga no SSD — real, mas bem menos que a diferença de tempo de acesso sugere.</p>
</div>
</div>

<div class="takeaway small">
O otimizador não perdeu o parâmetro por falta de busca: o dado deixou de existir na ficha técnica.
</div>

<div class="source">Relatório, seção 4.2</div>

<!-- t_T também caiu, por um fator parecido com o de t_S — por isso a razão se move menos que qualquer um dos dois sozinho. -->

---
layout: default
---

# Escrita em flash: o custo que fica pra depois

<div class="three-cols compact">
<div><b>Granularidade</b><br />Grava em página (~4 KB), apaga em bloco 64 a 256× maior</div>
<div><b>Mitigação</b><br />TRIM evita o pior caso de amplificação, não o custo</div>
<div><b>Orçamento</b><br />TBW = 600× a capacidade nativa — 1.200 TB num SSD de 2 TB</div>
</div>

<div class="takeaway mt-8">
A resistência do dispositivo é finita e o SGBD decide quanto dela gasta: log é escrita sequencial e não amplifica; página suja do buffer pool é aleatória e amplifica.
</div>

<div class="source">Relatório, seção 4.3</div>

<!-- Decisão de steal/force pesa aqui. -->

---
layout: default
---

# Buffer pool ficou mais caro que nunca

<div class="three-cols compact">
<div><b>RAM, 12 anos</b><div class="stat up">+7,3%</div>em termos reais</div>
<div><b>Tudo o mais</b><div class="stat down">caiu</div>no mesmo período</div>
<div><b>RAM × SSD hoje</b><div class="stat alt">138×</div>por GB</div>
</div>

<div class="takeaway mt-8">
Dimensionar o buffer pool voltou a competir por orçamento com o próprio armazenamento — não é mais a manobra barata.
</div>

<div class="source">Exercício 12.1 do Silberschatz pergunta exatamente isso, sem responder. Relatório, seção 4.5</div>

<!-- SSD como camada ou como cache do disco? A conta de preço agora participa da resposta. -->

---
layout: figure
figureUrl: /utilizacao-interface.png
figureCaption: 'Utilização da banda da interface pela banda real da mídia, por geração (disco à esquerda, SSD à direita).'
---

# O gargalo é do par, não do dispositivo

<div class="takeaway small">
O mesmo disco, ou o mesmo SSD, fica de um lado ou outro dessa fronteira — depende só da geração de interface já instalada: <b>45,8%</b> da banda no disco em SATA 3.0 contra <b>93,3%</b> no SSD em PCIe 5.0×4.
</div>

<!-- Disco em SATA 3.0: 45,8% da banda, sobra o dobro. SSD em PCIe 5.0×4: 93,3% do teto, quase saturado (números já no gráfico). -->

---
layout: default
---

# Fita como recuperação

<div class="two-cols compact">
<div><b>Reconstruir 30 TB dentro do RAID</b><div class="stat up">30,3 h</div>leitura de todos os membros sobreviventes</div>
<div><b>Restaurar 30 TB de um dump LTO-10</b><div class="stat down">20,8 h</div>leitura sequencial do início ao fim</div>
</div>

<div class="takeaway mt-8">
No único regime em que a fita nunca foi ruim, ela é mais rápida que a reconstrução do próprio RAID.
</div>

<div class="source">Relatório, seção 4.6</div>

<!-- Restauração é leitura sequencial do início ao fim. -->

---
layout: section
---

# 3. Tabela 16.1 atualizada

---
layout: default
---

# Tabela 16.1 — 2026

| Tipo | Capacidade | Tempo de acesso | Preço / GB |
|---|---|---|---|
| **Main Memory — RAM** | 16–96 GB | 30 ns¹ | **$27,53** |
| **Flash Memory — SSD** | 1–8 TB | 50 µs¹ | $0,2000 |
| **Flash Memory — USB stick** | 256 GB–2 TB | 100 µs¹ | $0,1823 |
| **Magnetic Disk** | 24–32 TB | 10 ms¹ | $0,0593 |
| **Optical Storage** | 100 GB/disco | 180 ms¹ | $0,1270 |
| **Magnetic Tape** | 30 TB nativo | 10–80 s¹ | $0,0092 |
| **Tape jukebox** | 2.400 TB nativos | 10–80 s¹ | $0,0226 |

<div class="citation-inline">¹ Valor herdado da Tabela 16.1 original (2014) — nenhum fabricante das sete categorias publica hoje essa grandeza. Produto de cada linha e fontes completas no Apêndice A do relatório.</div>

<!-- Se perguntarem o modelo (Samsung, Seagate, LTO-10 etc.), está no Apêndice A. -->

---
layout: default
---

# Preço por GB: três caem, uma sobe

<div class="four-cols compact">
<div><b>SSD</b><div class="stat down">−76,4%</div></div>
<div><b>Pen drive</b><div class="stat down">−66,9%</div></div>
<div><b>Disco magnético</b><div class="stat down">−32,7%</div></div>
<div><b>RAM</b><div class="stat up">+7,3%</div>a exceção</div>
</div>

<div class="takeaway mt-8">
A regra do “melhor caso” que adotamos na coleta joga contra o achado da RAM, não a favor — e ele sobrevive mesmo assim.
</div>

<div class="source">Valores reais corrigidos pela inflação (CPI-U), 2014→2026. Relatório, seção 5.2</div>

<!-- Ou seja: o preço da RAM subiu apesar de termos escolhido sempre a cotação mais barata disponível. -->

---
layout: default
---

# Ninguém publica mais “tempo de acesso”

<div class="two-cols compact">
<div><b>O que a Tabela 16.1 pedia</b><br />Um tempo de acesso por categoria. As sete linhas herdam o valor de 2014 — <b>nenhum fabricante</b> publica hoje essa grandeza.</div>
<div><b>O vocabulário que a substituiu</b><br />SSD publica IOPS (1,85–2,6 milhões, a 256 filas). Disco publica latência rotacional, não tempo de busca.</div>
</div>

<div class="takeaway mt-8">
Não é falta de busca — é o dado que deixou de existir na ficha técnica, e com ele o insumo de um modelo de custo inteiro.
</div>

<div class="source">Relatório, seção 5.3</div>

<!-- Achado metodológico: a tabela do livro pede um número que o mercado parou de publicar. -->

---
layout: default
---

# Fita só compensa o disco a partir de 360 TB

<div class="three-cols compact">
<div><b>Cartucho LTO-10</b><div class="stat down">$0,0092</div>por GB — a mídia mais barata da tabela, 6,5× abaixo do disco</div>
<div><b>Unidade que o lê</b><div class="stat up">64×</div>o preço do cartucho — e se paga uma vez, não por cartucho</div>
<div><b>Ponto de equilíbrio</b><div class="stat alt">360 TB</div>doze cartuchos; abaixo disso o disco sai mais barato</div>
</div>

<div class="takeaway">
Sem essa ressalva, a fita pareceria 109× mais barata que em 2014 — número que mistura mídia com sistema.
</div>

<div class="source">Relatório, seção 5.4</div>

<!-- É o mesmo tipo de erro da linha "tape jukebox" da tabela original. -->

---
layout: section
---

# 4. Interfaces de conexão

---
layout: default
---

# Tabela comparativa

| Interface | Camada | Taxa pós-cod. | Latência | Alcance |
|---|---|---|---|---|
| **USB 3.2** | Barramento local | 2.424,2 MB/s | n.p. | não fixada |
| **SATA 3.0** | Barramento local | 600 MB/s | n.p. | 1 m |
| **SAS-3** | Barramento local | 1.200 MB/s | n.p. | 10 m |
| **PCIe Gen 5** | Barramento local | 3.938,5 MB/s/pista | n.p. | sem cabo na norma |
| **Fibre Channel (32GFC)** | Transporte em rede | 3.400,0 MB/s | n.p. | óptica; por velocidade |
| **InfiniBand (HDR)** | Transporte em rede | até 12.500 MB/s/pista | **5 a <0,6 µs** | 10 m cobre; 10 km óptica |
| **iSCSI** | Protocolo + rede | herda da rede | n.p. | sem limite — roteável em IP |

<div class="citation-inline">n.p. = não publicado por nenhum órgão normalizador. Recorte de 7 das 31 linhas catalogadas, escolhido para opor barramento local × transporte em rede — não são “as mais rápidas”. Tabela completa no relatório.</div>

<!-- A coluna "Camada" é contribuição do grupo (Decisão 0.8), não está no enunciado. -->

---
layout: default
---

# Três decisões independentes

<div class="three-cols compact">
<div><b>Camada</b><br />Barramento local, transporte em rede ou protocolo sobre rede</div>
<div><b>Taxa</b><br />Pós-codificação, por pista ou por porta — bases diferentes</div>
<div><b>Sacrifício</b><br />Alcance, portabilidade, troca a quente ou custo de adaptador</div>
</div>

<div class="takeaway mt-8">
Nunca é uma escala única de “melhor pra pior”. Comparar HBA com USB, como o enunciado convida a fazer, é comparar respostas a perguntas diferentes.
</div>

<div class="source">Sete das 31 linhas nem são interfaces (NVMe, M.2, U.2, HBA, iSCSI, FCIP, FCoE). Relatório, seção 6.1</div>

<!-- Decisão 0.8 do grupo: classificar por camada antes de comparar qualquer número. -->

---
layout: default
---

# Duas respostas, duas perguntas

<div class="two-cols evidence">
<div>
<h2>SAS</h2>
<p><b>Mercado:</b> servidor 24×7, gaveta de disco trocável.</p>
<p><b>Escolha:</b> portabilidade alta mesmo depois de quadruplicar a sinalização (2004→2014).</p>
<p><b>Por quê:</b> perder hot-plug nunca foi opção.</p>
</div>
<div>
<h2>PCIe</h2>
<p><b>Mercado:</b> slot interno da placa-mãe.</p>
<p><b>Escolha:</b> nunca previu conector externo nem troca a quente na norma.</p>
<p><b>Por quê:</b> o slot já se assume desligável para manutenção.</p>
</div>
</div>

<div class="takeaway small">
Duas normas otimizando para dois mercados diferentes — não dois pontos da mesma escala.
</div>

<div class="source">Relatório, seção 6.2</div>

---
layout: default
---

# Só a InfiniBand promete latência

<div class="two-cols compact">
<div><b>1 das 31 linhas</b><br />Só a InfiniBand publica latência como especificação do padrão: de 5 µs a menos de 0,6 µs.</div>
<div><b>As outras 30</b><br />Latência é resultado da implementação — não é propriedade do padrão, e não se pode cobrar dela.</div>
</div>

<div class="takeaway mt-8">
Essa latência já fica abaixo do próprio <i>t</i><sub>S</sub> de um SSD (20–90 µs) — a interface deixa de pesar na decisão disco-local × disco-em-rede.
</div>

<div class="source">Relatório, seção 6.3</div>

<!-- É o ponto em que "está na rede" para de ser argumento contra. -->

---
layout: default
---

# Erros que a checagem encontrou nos livros-texto

| Fonte | Afirmação publicada | Por que não fecha |
|---|---|---|
| **Tabela 16.1 original** | *Tape jukebox* até 1,2 PB/s | precisaria de milhões de drives em paralelo |
| **Silberschatz, p. 562** | SATA 3.0 a “6 **gigabytes**/s”, chegando a 600 MB/s | a própria frase se contradiz — seriam 6 **gigabits**/s |
| **Elmasri** | “SATA agora se chama NL-SAS” | NL-SAS é classe de disco, não outro nome de interface |

<div class="takeaway small">
Os três erros sobrevivem porque ninguém refaz a conta — é exatamente o que a atualização da tabela obrigou a fazer.
</div>

<div class="source">Relatório, seção 7 e Apêndice B</div>

<!-- O terceiro é reserva: use se perguntarem por mais de um exemplo. -->

---
layout: section
---

# 5. Conclusões

---
layout: default
---

# Conclusões

<div class="two-cols conclusions">
<div><b>Memória parou de ser a resposta barata</b><br />Dimensionar o buffer pool voltou a competir por orçamento com o armazenamento.</div>
<div><b>O gargalo trocou de lado</b><br />Depende da geração de interface herdada, não do dispositivo.</div>
</div>

<div class="two-cols conclusions mt-7">
<div><b>Disco maior é mais exposto</b><br />A janela de reconstrução do RAID triplicou, sem nenhuma piora do disco.</div>
<div><b>Fita compensa a partir de um volume</b><br />Não sempre — e é o único que desconecta de verdade.</div>
</div>

<div class="takeaway mt-8">
Nenhuma das quatro pedia dado novo — todas já estavam nas tabelas; faltava só somar.
</div>

<div class="source">Relatório, seção 7</div>

---
layout: default
---

# Como organizamos o repositório

<div class="two-cols">
<div>

```
CBD-T1/
├── README.md
├── ROADMAP.md
├── postmortem.md
├── relatorio/
├── slides/
└── pesquisa/
    ├── DECISOES.md
    ├── GUIA.md
    ├── tabelas.md
    ├── coleta/
    ├── conferencia/
    ├── prompts/
    └── rascunhos/
```

</div>
<div>

## Um arquivo por responsabilidade

Qualquer integrante retoma de onde o outro parou, só lendo o ROADMAP.

## Alternativa cogitada

Issues do GitHub. Ficamos com arquivo versionado porque mantém decisão e
resposta de IA na mesma revisão do repositório que o conteúdo que produziram.

</div>
</div>

<div class="source">Estrutura decidida no Prompt 1 e mantida a etapa inteira. Relatório, seção 8</div>

<!-- O modelo montado aqui foi replicado nos outros trabalhos do grupo. -->

---
layout: default
---

# Post-mortem: uso de IA

<div class="four-cols compact cases">
<div><b>Divisão inicial</b><br />Papéis, ROADMAP e estrutura vieram antes de qualquer conteúdo — e decidiram o resto</div>
<div><b>7 sessões</b><br />Quase todas novas e sem contexto entre si; o repositório carregava o histórico</div>
<div><b>17 erros</b><br />Catalogados e corrigidos, a maioria na camada derivada (contas, comparações)</div>
<div><b>Amostragem falhou</b><br />Não pega defeito sistêmico — trocada por auditoria completa</div>
</div>

<div class="takeaway mt-8">
A verificação por amostragem só foi abandonada depois de deixar passar um problema no primeiro deck de slides.
</div>

<div class="source">Prompts e tabela de erros completos na seção 8 do relatório e em pesquisa/prompts/</div>

<!-- Fio condutor: a divisão de papéis explica por que o resto virou "seguir o que já estava montado" — é o ponto central se sobrar tempo só para uma frase. -->

---
layout: default
---

# Divisão de responsabilidades

| Integrante | Contribuição |
|---|---|
| **Daniel Rebouças de Sousa Barros** | Repositório e fluxo de trabalho: estrutura de pastas, esqueleto em LaTeX, ambiente Slidev, fluxo de coleta. |
| **Hugo Leandro Antunes** | Comentários e sugestões de escopo e tamanho do trabalho. |
| **Jeson Wen Chen** | Revisão na reta final: fluidez e didática dos entregáveis. |
| **João Batista Brasil Junior** | Escolha de ferramentas e decisões visuais dos slides. |
| **Pedro Cintra Silveira** | Escolha de ferramentas e melhorias no workflow de pesquisa. |

<div class="citation-inline">Os cinco participaram da geração e revisão de textos a partir do ROADMAP inicial. Tabela completa, com a justificativa de cada decisão, na seção 8.1 do relatório.</div>

---
layout: center
class: text-center
---

# Obrigado

## Perguntas?
