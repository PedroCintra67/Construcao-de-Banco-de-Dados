# Prompt de abertura da Etapa 6

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem.

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T1`. As Etapas 1 a 5 estão
fechadas: as duas tabelas de dados coletadas e conferidas por sessão
independente, os Fundamentos, o Impacto no Gerente de Armazenamento e as
Análises das duas tabelas escritos e transcritos. Compilação confirmada por
mim, em português, fora deste ambiente: **36 páginas, zero erro, zero
referência ou citação indefinida.** Agora é a **Etapa 6**.

Leia primeiro, nesta ordem: `ROADMAP.md` (o plano e os cinco itens da Etapa
6, mais a tabela de enxugamento perto do fim do arquivo), `PROPOSTA.md` (o
enunciado), `pesquisa/README.md`, `pesquisa/DECISOES.md` (convenções fechadas
— nenhuma se reabre) e `relatorio/main.tex` **inteiro**, do título ao
Apêndice A. Esta etapa depende de ter o relatório inteiro na cabeça: as cinco
seções que faltam existem para amarrar o que já foi escrito, não para
acrescentar fato novo.

Tarefa: a Etapa 6 tem cinco itens no `ROADMAP.md`, marcados `% >>>` no
`main.tex`, e a ordem de escrita **não é a ordem do documento**:

1. **Metodologia e delimitações (§1.1)** — não está vazia; existe e cobre as
   convenções da Tabela 1 (moeda, unidade, data, banda, preço/KB, tempo de
   acesso, comparação com 2014). **Confira antes de escrever**: as decisões
   0.13 a 0.17, que são as de método da Tabela 2 (taxa de sinalização ×
   pós-codificação, portabilidade, granularidade das linhas, camada dupla,
   taxa por pista), hoje só aparecem soltas dentro de
   `\section{Comparação entre interfaces de conexão}`. Decida — e me
   pergunte se estiver em dúvida — se elas merecem uma linha aqui também, ou
   se ficar só lá já satisfaz "consolidar aqui todas as decisões da Etapa 0".
2. **Considerações e dúvidas em aberto** — também não está vazia: já tem os
   três erros de livro (jukebox, SATA 3.0, NL-SAS) e a mistura de critérios
   de precificação da tabela original. Releia e **verifique se falta algum
   achado que não coube em tabela nenhuma** — os blocos "Achados da Etapa 1"
   e "Achados da Etapa 3" no `ROADMAP.md` são o lugar para conferir; não
   invente achado novo aqui.
3. **Conclusão** — a única das cinco que de fato falta escrever do zero.
   Junta os achados que já atravessam o relatório: a RAM que não caiu em
   termos reais, a inversão do gargalo entre disco e SSD, a latência do disco
   parada contra o tempo de varredura triplicado, o ponto de equilíbrio da
   fita, e o que a Etapa 5 estabeleceu sobre camada/portabilidade/alcance nas
   interfaces. Não é lugar para número novo — é lugar para dizer o que os
   números já publicados, somados, significam para o Gerente de Armazenamento.
4. **Introdução** — escreva **depois** da Conclusão, nunca antes: não dá para
   prometer o que a Conclusão ainda não tiver fechado. Apresenta o objeto do
   estudo e as três discussões da `PROPOSTA.md`, sem adiantar resultado.
5. **Resumo** — por último de todos, como o próprio `main.tex` já anota no
   lugar certo. Um parágrafo.

Método, o mesmo das etapas anteriores, com um ajuste — **estas cinco seções
não abrem bibliografia nova.** Tudo que citarem já foi levantado e citado em
algum lugar do relatório. Se sentir necessidade de citar o Silberschatz ou o
Elmasri por um ângulo ainda não usado, ou de calcular um número que nenhuma
tabela publica, é sinal de que o conteúdo pertence a uma seção anterior, não
a estas — pare e me avise em vez de escrever.

- Rascunho em `pesquisa/rascunhos/etapa-6.md`. **Nada entra no LaTeX antes do
  meu aceite.**
- **Tamanho: não estou fixando teto**, mas o `README.md`/`ROADMAP.md` já
  registra que o Resumo é "um parágrafo" e a Introdução não deve reabrir o
  que a Metodologia já cobre. Me reporte quantas páginas cada item deu.
- Ao fim de cada item da lista acima, **pare e reporte**: o que escreveu (ou
  conferiu), em que se apoiou, e o que precisa de decisão minha.
- Erro que você mesmo pegar vira linha no `postmortem.md` §4, em no máximo
  duas frases.
- **Não** entre na lista de ajustes de estilo (menos tópicos, cortar frase de
  efeito, glossário, imagens) — isso é a Etapa 6.1, depois desta, com o texto
  já pronto na mão.

Atenção à armadilha desta etapa, que é o oposto da armadilha das Etapas 3 e
4. Lá o risco era escrever de cabeça em vez de consultar a tabela; aqui o
risco é o inverso — **frase de efeito sem nenhum número atrás**, porque
Introdução, Conclusão e Resumo são exatamente o tipo de seção que convida a
isso. Toda frase da Conclusão e da Introdução precisa apontar para uma
tabela, uma seção ou um achado já registrado no `ROADMAP.md` — se não
apontar, ela é enchimento, não conclusão.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
