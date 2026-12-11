# Etapa 7 — Slides (rascunho e decisões)

Fonte única de conteúdo: `relatorio/main.tex`, fechado até a Etapa 6.2. Nada
aqui é número, achado ou conclusão que não esteja lá — cada slide abaixo
remete à seção/subseção de origem.

## 1. Comparação do esqueleto (19 slides) contra o relatório pronto

O esqueleto foi rascunhado antes de o relatório existir (README/ROADMAP
confirmam), e isso aparece de duas formas concretas:

**Falta uma seção inteira.** O esqueleto tem 4 seções — Fundamentos, Tabela
16.1, Interfaces, Conclusões — mas o `main.tex` tem 5, na ordem: Fundamentos,
**Impacto no Gerente de Armazenamento**, Tabela 16.1, Interfaces, Conclusão
(+ Considerações). A própria Introdução do relatório chama Impacto de "o eixo
que amarra as outras três" discussões — é a seção que liga hardware a decisão
de SGBD, o tema real do enunciado. Publicar os slides sem ela reduziria a
apresentação a "aqui estão duas tabelas e um resumo de livro-texto", exatamente
o que o relatório evita. **Decisão: acrescentar a seção como bloco próprio**,
entre Fundamentos e Tabela 16.1 (mesma ordem de exposição do `main.tex`).

**Sobra estrutura genérica sem conteúdo mapeável.** O slide "Slide com
diagrama" (mermaid de exemplo) e "Slide em duas colunas" (Coluna A / Coluna B
de exemplo) são demonstrações de sintaxe do Slidev, não pontos do relatório.
Decisão: o slide de fórmula vira conteúdo real (a fórmula de tempo de acesso
do disco, já citada no relatório, com o termo que sumiu da ficha técnica); o
de duas colunas vira o contraste real SAS×PCIe (Seção Interfaces, subseção
Análise); o de diagrama mermaid é removido — não há um diagrama de fluxo no
relatório que justifique inventar um, e as duas figuras já existentes
(hierarquia de memória, utilização de interface) cobrem a parte visual.

**Cada "Título do slide" genérico virou um slide de uma ideia só.** Com o
relatório pronto, o teste real é o limite de 15 segundos: nenhum parágrafo do
`main.tex` cabe inteiro num slide, e comprimir duas ideias num slide só
quebra o limite tanto quanto não cortar nada. Prefiro **mais slides, cada um
mais vazio**, a menos slides tentando caber duas conclusões. O total sobe de
19 para 31 — quase o dobro. É um efeito colateral direto do limite de 15s,
não inchaço: cada slide novo é uma frase do relatório que, no esqueleto
genérico, teria sido espremida ao lado de outra. Documento a decisão aqui
porque é grande o bastante para merecer registro, mas não é pedido de
permissão — ver a seção 6 sobre onde ficou a única pergunta real desta etapa.

**Conclusão vira 1 slide com 4 itens, não 5 pontos em prosa.** O quinto ponto
do relatório (interfaces não formam uma escala única) já está coberto pelo
slide "Três decisões independentes" da seção de Interfaces — repetir na
Conclusão duplicaria sem acrescentar, e o v-click permite reler os 4 que
sobram em sequência rápida.

### Estrutura final (31 slides)

```
1  Capa                                          [cover]
2  Roteiro (+ o que este trabalho atualiza)      [default]
   ── 1. Fundamentos ──
3  [section]
4  Hierarquia de memória (figura)
5  RAM: a única que não ficou mais barata
6  Disco: latência parada, varredura triplicou   (fórmula t_acesso)
7  SSD: a armadilha da interface de blocos
8  RAID: mesma confiabilidade, mais exposição
9  Fita e óptico: lentos, mas os únicos que desconectam
   ── 2. Impacto no Gerente de Armazenamento ──
10 [section]
11 Página do SGBD × setor físico do disco
12 SSD não tem seek — o modelo perdeu o insumo
13 Escrita em flash: write amplification, TRIM, TBW
14 Buffer pool ficou mais caro que nunca (138×)
15 O gargalo é do par dispositivo–interface (figura)
16 Fita como recuperação: dump × reconstrução de RAID
   ── 3. Tabela 16.1 atualizada ──
17 [section]
18 Tabela 16.1 — 2026
19 Preço por GB: três caem, uma sobe
20 Ninguém publica mais "tempo de acesso"
21 Fita só compensa a partir de 360 TB
   ── 4. Interfaces de conexão ──
22 [section]
23 Tabela comparativa
24 Três decisões independentes (camada, taxa, sacrifício)
25 Duas respostas, duas perguntas (SAS × PCIe — duas colunas)
26 Só a InfiniBand promete latência
27 Erros que a checagem encontrou nos livros-texto
   ── 5. Conclusões ──
28 [section]
29 Conclusões (4 itens, v-clicks)
30 Post-mortem: uso de IA — PENDENTE (ver seção 5)
31 Obrigado / Perguntas
```

## 2. Conteúdo das duas tabelas (recorte)

**Tabela 16.1 — 4 colunas** (Tipo | Capacidade | Tempo de acesso | Preço/GB),
as 7 linhas mantidas (é a tabela central da Discussão 2, cortar linha
descaracterizaria a atualização). Removi a coluna "Produto" do esqueleto: o
nome comercial (ex. "Samsung 9100 PRO (PCIe 5.0×4, NVMe 2.0)") não cabe
legível e não é o ponto — o ponto é capacidade/tempo/preço. Nome do produto
fica na nota de rodapé/nota do apresentador de quem precisar citar a fonte.
Negrito só na célula de preço da RAM (a única que subiu) — é para lá que o
olho deve ir primeiro.

**Tabela de interfaces — 5 colunas** (Interface | Camada | Taxa pós-cod. |
Latência | Alcance), 7 interfaces em vez de 6–8 sugeridas no esqueleto (fica
dentro da faixa). Troquei a coluna "Serial/Paralela" do esqueleto por
"Camada": é a coluna que o próprio relatório cria como contribuição original
(Decisão 0.8 do `DECISOES.md`) e é o eixo da análise nos slides 24 e 26 — sem
ela a tabela não sustenta o argumento que os slides ao redor fazem. Selecionei
as 7 linhas para cobrir os dois polos do argumento — barramento local (USB
3.2, SATA 3.0, SAS-3, PCIe Gen 5) contra transporte em rede (Fibre Channel
32GFC, InfiniBand, iSCSI) — em vez das mais rápidas ou mais recentes; é a
oposição que o slide 24 usa.

## 3. Notas de apresentador

Uma frase por slide de conteúdo, no comentário HTML do fim — lembrete do que
falar, não roteiro. Nos slides de tabela, incluí o número de reserva mais
provável de pergunta (ex.: por que a tabela original mistura preço de mídia e
de sistema, por que a fita "mais barata" engana). Não é texto novo: é o mesmo
número já no `main.tex`, só antecipado para quem vai responder a perguntas da
banca.

## 4. Corte deliberado — nada fora do `main.tex`

Nenhuma fórmula, número ou conclusão nesta versão foi calculada de novo. Onde
o próprio relatório traz duas leituras do mesmo fato com números ligeiramente
diferentes (ver seção 7, achado sobre a RAM), o slide usa a frase-conclusão já
publicada em prosa (`+4,8%`, `138×`), nunca um valor recalculado por mim.

## 5. Post-mortem: uso de IA — por que ficou pendente

O esqueleto tem um slide "Post-mortem: uso de IA" na seção de Conclusões. A
Seção Post-Mortem do `main.tex` (§`sec:postmortem`) está **vazia** — só
os `% >>>` de preenchimento, agendada para a Etapa 8 (`ROADMAP.md`). Preencher
esse slide agora violaria a regra desta etapa ("nenhum número, achado ou
conclusão que não esteja já no `main.tex`") e inventaria conteúdo do zero.
Deixei o slide na estrutura, com um lembrete visível de que depende da Etapa
8, em vez de preencher com genérico ou de tirar da apresentação — ele é
exigido pelo enunciado (README/ROADMAP citam a seção como obrigatória) e a
posição certa dele na sequência já está decidida.

## 6. A única pergunta real desta etapa

O prompt de abertura pede para **parar** antes de preencher a capa: o DRE de
Hugo, Jeson, João e Pedro estaria como placeholder `000000000`, e a instrução
é não inventar.

Na prática, o placeholder só sobrevive em **3 dos 4** nomes citados —
`slides/slides.md` já traz o DRE real de Hugo (123143543), igual ao
`main.tex`. E o próprio `relatorio/main.tex` — fechado, única fonte de
conteúdo desta etapa — já traz DRE preenchido para **os cinco** integrantes,
inclusive Jeson (123051893), João (121091172, como "João Batista Brasil
Junior" — nome mais completo que o "João Batista Júnior" do slide atual) e
Pedro (123419342).

Copiar esses três números do `main.tex` para a capa dos slides seria a leitura
mais direta da regra desta etapa (main.tex é a fonte única) e resolveria o
item pendente do checklist do `README.md` ("mesmos nomes e DREs no primeiro
slide"). Mas a instrução desta etapa foi explícita em não confiar em número
que eu não possa verificar e em parar para confirmar com o Daniel — e o
checklist de entrega (`README.md`, `ROADMAP.md` Etapa 8) ainda marca esse item
como **não feito**, o que é exatamente o tipo de sinal que poderia indicar um
número nunca conferido por ninguém do grupo (o projeto tem um Post-Mortem
inteiro dedicado a rastrear erro de IA — este seria um bom candidato a
verificar antes de reproduzir em mais um lugar). Por isso a pergunta foi para
o Daniel, não decidida sozinha — ver a mensagem de fechamento desta etapa.

## Segunda rodada: correções de formatação (pós-revisão do Daniel)

Depois da primeira entrega (31 slides, PDF exportado), o Daniel revisou o PDF
no repositório e apontou quatro problemas de formatação, todos reais e
confirmados na auditoria abaixo — nenhum deles vindo de uma decisão de
conteúdo, então nada disso reabre nenhuma decisão já fechada, é conserto de
apresentação.

**1. Fonte não era a escolhida (Lato/EB Garamond/Fira Code).** Causa raiz:
`fonts.googleapis.com`/`fonts.gstatic.com` estão bloqueados pelo mesmo
allowlist de rede que já bloqueava o download do Chromium do Playwright — o
Slidev falha essa busca silenciosamente e cai pra fonte genérica do sistema,
sem erro visível. Corrigido trocando para fontes auto-hospedadas via
`@fontsource/lato`, `@fontsource/eb-garamond` e `@fontsource/fira-code`
(pacotes npm que empacotam os arquivos de fonte, sem precisar de rede em
build) mais `fonts.provider: 'none'` no frontmatter do `slides.md`, com os
`@import` das fontes num novo `slides/style.css` (mecanismo de CSS global do
Slidev). Verificado que o CSS final embute `@font-face` reais do Lato e do
Fira Code (Fira Code aparece no slide de "Post-mortem: uso de IA", no bloco
`main.tex`) e que não sobra nenhuma referência a `googleapis`/`gstatic`. O
tema não usa EB Garamond em nenhum lugar por padrão (só usaria se algum
trecho pedisse a classe `font-serif`, o que os slides atuais não fazem) — bundle
disponível, mas não visualmente usado nesta versão, e isso já era assim antes
desta correção (não é regressão).

**2. Capa cortando conteúdo (página 1).** Causa raiz: o tema usa `h1`
gigante (`text-6xl`) na capa por padrão, e nosso título de 46 caracteres
quebrava em 3 linhas grandes — sobrando espaço insuficiente pro subtítulo +
5 autores + rodapé dentro da altura fixa do slide, cortando a última linha.
Corrigido com um `<style>` escopado na própria capa reduzindo o `h1` (`2.6rem`,
`leading-1.15`) e apertando o espaçamento dos blocos de autor/rodapé.

**3. Maioria dos slides com texto colado no topo e nada embaixo.** Causa
raiz: o layout `default` do tema não centraliza verticalmente por padrão —
some com o pouco texto (de propósito, pela regra dos 15s) ficando todo no
topo. Corrigido com uma regra CSS global (`display:flex;
flex-direction:column; justify-content:center` no `.slidev-layout.default`)
mais um aumento de corpo de texto (de ~1rem pra `1.15em`), sem alterar
`cover`/`section`/`center`/`two-cols-header`, que já tinham posicionamento
próprio.

**4. "Hierarquia de memória" com imagem minúscula.** Causa raiz: o slide
usava `layout: figure-side`, que reserva só ~metade da largura pra imagem.
Corrigido trocando pra `layout: figure` (imagem ocupa a largura toda,
~5/6 da altura do slide) e condensando o texto de acompanhamento pra uma
frase única em negrito — mesmo tratamento aplicado também em "O gargalo é
do par, não do dispositivo", que tinha o mesmo problema.

**Bug extra encontrado na auditoria, não reportado pelo Daniel:** as notas
de rodapé (`<Footnotes>`/`<Footnote>`) das duas tabelas (Tabela 16.1 e
Interfaces) estouravam pra fora da margem esquerda do slide, cortando a
primeira palavra ("Nenhum" virava "enhum"). Causa: o componente do tema usa
`white-space: nowrap` + alinhamento à direita (`justify-end`) por padrão —
com um texto de nota longo (como os nossos, que citam a ressalva do valor
herdado e a fonte no Apêndice A), a linha não quebra e o excesso estoura pra
fora do lado esquerdo em vez de pra direita. Isso também explica um bug
menor observado antes desta rodada (o número sobrescrito "¹" não aparecia na
Tabela 16.1) — provavelmente estava sendo empurrado pra fora da tela junto
com o texto. Corrigido com CSS global permitindo quebra de linha normal,
alinhamento à esquerda e o mesmo padding horizontal (`3.5rem`) do resto do
conteúdo do slide.

**Método usado desta vez:** exportação completa (31 páginas) + revisão de
todas as 31 em contact-sheet (não uma amostra de ~5-6 como na primeira
entrega) — correção direta do feedback do Daniel de que o problema se
repetia por boa parte do deck e a verificação anterior não pegou isso.

**Limitação que continua**: `npm run export` ainda não roda literalmente na
máquina do Daniel, porque o download do Chromium do Playwright continua
bloqueado pelo allowlist de rede do dispositivo. A exportação desta rodada
(assim como a primeira) foi feita no ambiente de nuvem, que já tem um
Chromium disponível localmente. Isso não muda enquanto o allowlist de rede
não for ajustado ou um Chromium compatível não for disponibilizado
manualmente na máquina.
