# Prompt de abertura da Etapa 6.1

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem.

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T1`. As Etapas 1 a 6 estão
fechadas: as duas tabelas de dados, Fundamentos, Impacto no Gerente de
Armazenamento, as Análises das duas tabelas, e agora Metodologia,
Considerações, Conclusão, Introdução e Resumo — o relatório tem conteúdo do
título ao Apêndice A. Agora é a **Etapa 6.1**, e ela é diferente de todas as
anteriores: não escreve seção nova, **revisa a forma** do que já foi aceito.

Leia primeiro, nesta ordem: `ROADMAP.md` (os onze itens da Etapa 6.1 — sete
do Daniel, quatro sugeridos por mim em 08/09, mesmo critério), `PROPOSTA.md`,
`pesquisa/README.md`, `pesquisa/DECISOES.md` (nenhuma decisão se reabre) e
`relatorio/main.tex` **inteiro**, de ponta a ponta, numa leitura só — é
literalmente o primeiro item da lista.

Tarefa: os onze itens da Etapa 6.1, nesta ordem, porque cada um alimenta o
seguinte:

1. **Leitura corrida** — sem editar, só listar: transição que não flui entre
   seções escritas em sessões diferentes, referência para algo que o leitor
   ainda não viu, `% >>>` que sobrou de etapa anterior. Vira uma lista no
   rascunho, não uma edição direta.
2. **Terminologia consistente** — mesmo conceito, mesmo nome, do início ao
   fim (ex.: "tempo de acesso" × "access time"; "banda" × "largura de
   banda" × "taxa de transferência"). Busca e padronização, não reescrita.
3. **Tópico → prosa**, onde fizer sentido — o pedido original do Daniel:
   menos "tópico com frase curta terminada em ponto", mais texto coeso,
   usando subseção/subsubseção quando ajudar.
4. **Cortar frases de efeito** desnecessárias no fim de parágrafo — o tipo de
   frase que soa bem mas não acrescenta e denuncia geração por IA.
5. **Termo técnico definido na primeira aparição** — TRIM, WAL, FTL, IOPS,
   QD1, 8b/10b, MTTF/MTTR e afins. Isso é independente da decisão do item 7:
   mesmo sem glossário, o texto corrido precisa se sustentar sozinho.
6. **Cortar trecho irrelevante** — o que sobrar depois dos itens acima que
   não serve nem para quem corrige nem para o grupo aprender.
7. **Decidir sobre glossário** — vale a pena para o jargão mais difícil desta
   área? Proponha a decisão (e onde entraria) antes de escrever qualquer
   verbete.
8. **Propor imagens**, sem produzir ainda — uma lista curta de candidatas
   (hierarquia de memória é a que o Daniel já nomeou), com a fonte de cada
   uma (figura do livro, a redesenhar, ou gráfico a gerar a partir de uma
   tabela já publicada). Critério explícito do Daniel: começar pelo mínimo,
   imagem substitui texto explicativo, não decora ao lado dele.
9. **Excesso de citação de página** — **não mexer.** Já é decisão tomada,
   registrada no próprio `ROADMAP.md`: fica para a revisão final, que ainda
   não é esta etapa.
10. **Teste de autonomia** — ler só Resumo + Introdução + Conclusão depois de
    tudo acima e checar se sozinhas comunicam o que o trabalho encontrou.
11. Reportar, ao fim, uma lista consolidada de tudo que mudou, passe por
    passe.

Método — e aqui a regra central desta etapa, diferente das anteriores:

- **Isto é edição de forma, não de conteúdo.** Nenhum número, unidade,
  conclusão ou decisão de `DECISOES.md` muda. Se ao reler parecer haver um
  erro de fato (não de forma), **não corrija — pare e aponte**, como sempre.
- **Um passe por vez, no documento inteiro** — não item a item por seção.
  Terminar o passe de terminologia (item 2) em todas as 40 e tantas páginas
  antes de começar o de tópico → prosa (item 3). Mantém o diff de cada passe
  revisável isoladamente, no mesmo espírito do protocolo de revisão do
  `ROADMAP.md`.
- Rascunho e lista de mudanças em `pesquisa/rascunhos/etapa-6-1.md`. **Nada
  entra no `main.tex` antes do meu aceite** — mas, dado o volume, o aceite
  pode ser por passe inteiro, não frase a frase; eu decido isso ao ver a
  lista de cada passe.
- Ao fim de cada passe (não de cada item de conteúdo, como nas etapas
  anteriores), **pare e reporte**: quantas ocorrências mudou, com um ou dois
  exemplos de antes/depois, e o que precisa de decisão minha.
- Erro que você mesmo pegar — inclusive um número que mudou por acidente
  numa reescrita — vira linha no `postmortem.md` §4, em no máximo duas
  frases.

Atenção à armadilha desta etapa, que não existiu nas anteriores: **melhorar a
frase e, sem querer, apagar a nuance que o número carregava** — trocar "cerca
de 3,4 vezes" por "3,4 vezes", ou reescrever uma frase hedged como se fosse
uma certeza, ou soltar um número da citação que o sustenta ao encurtar o
parágrafo. Toda edição de forma tem que preservar exatamente o que a frase
originalmente afirmava, nem mais nem menos confiante.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
