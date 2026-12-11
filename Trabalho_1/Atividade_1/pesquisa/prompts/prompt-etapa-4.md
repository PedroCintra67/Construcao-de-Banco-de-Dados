# Prompt de abertura da Etapa 4

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem.

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T1`. As Etapas 1, 2 e 3 estão
fechadas: as duas tabelas de dados estão coletadas, conferidas por sessões
independentes e transcritas para o LaTeX, e a seção de Fundamentos está escrita.
Agora é a **Etapa 4**.

Leia primeiro, nesta ordem: `ROADMAP.md` (o plano e os blocos da Etapa 4),
`PROPOSTA.md` (o enunciado), `pesquisa/README.md` (o que é cada arquivo da
pesquisa), `pesquisa/DECISOES.md` (convenções fechadas — nenhuma se reabre) e
`relatorio/main.tex` **inteiro**, incluindo a seção de Fundamentos, que foi
escrita para sustentar esta. Depois, `pesquisa/rascunhos/etapa-3.md`, que
registra, subseção por subseção, o que os Fundamentos deixaram apontado para cá.

Tarefa: escrever a seção **Impacto no Gerente de Armazenamento do SBD**. Os
pontos `% >>>` no `main.tex` marcam as seis subseções.

Método, o mesmo das etapas anteriores:

- **Dois dos três livros da bibliografia estão na raiz do projeto:**
  `Database System Concepts, Seventh Edition.pdf` (Silberschatz) e
  `EN_Fundamentals_of_Database_Systems.pdf` (Elmasri & Navathe, edição em
  inglês — é dela que sai a paginação citada no relatório).
  **Garcia-Molina não está e não será fornecido.** Não o cite — nem capítulo,
  nem página, nem paráfrase atribuída. Referência citada de memória é erro, e
  está na lista de erros a vigiar do `postmortem.md`.
- **Leia os capítulos antes de escrever.** Não escreva de cabeça e depois
  procure a página que confirma.
- Rascunho em `pesquisa/rascunhos/etapa-4.md`. **Nada entra no LaTeX antes do
  meu aceite.**
- **Esta é a seção que o enunciado de fato pede.** O tema não é hardware de
  armazenamento: é *parâmetros para o Gerente de Armazenamento do SBD*. Cada
  subseção precisa amarrar **um número das tabelas** a **uma decisão que o SGBD
  toma**. Parágrafo que descreve hardware, ou que fala do SGBD sem número, sai.
- **Tamanho: não estou fixando teto.** Escreva o que a seção precisar e me
  reporte quantas páginas deu no PDF; enxugamos depois, com o texto na mão.
- Ao fim de cada subseção, **pare e reporte**: o que escreveu, em que se
  apoiou, e o que precisa de decisão minha.
- Erro que você mesmo pegar vira linha no `postmortem.md` §4, em no máximo
  duas frases.

**Uma tarefa extra, e ela pode dar trabalho.** A primeira subseção depende de uma
grandeza que aparece em pelo menos quatro lugares com granularidades diferentes:
o bloco (ou página) de banco de dados nos dois livros, o setor do disco
magnético, e a página e o bloco de apagamento do NAND. Levante o que **cada**
fonte publica, com a página, e **reporte o que encontrar** — inclusive se as
fontes não estiverem de acordo entre si. **Não reconcilie por conta própria:**
quero decidir caso a caso o que o relatório publica. Divergência encontrada é
achado, não problema.

Atenção a duas armadilhas, e a segunda é a séria desta etapa:

1. Quase tudo que você sabe de cabeça sobre disco, flash e hierarquia de memória
   é anterior aos números deste trabalho. Onde o valor que você ia escrever
   divergir do que está nas tabelas do relatório, **a tabela vence** — ela tem
   fonte e data, e passou por conferência independente. O mesmo vale para os
   livros: são de 2016 e 2020, e várias grandezas das tabelas são de 2026.

2. **Valor de parâmetro de um SGBD específico** — tamanho de página padrão do
   PostgreSQL, do Oracle ou do SQL Server, política de substituição de tal
   versão, comportamento de tal parâmetro de configuração — é o dado mais fácil
   de escrever de memória e o mais fácil de estar errado ou desatualizado. Ou
   vem com documentação e data de acesso, no padrão do `pesquisa/GUIA.md`, ou a
   frase é escrita de forma genérica, sem nomear produto.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
