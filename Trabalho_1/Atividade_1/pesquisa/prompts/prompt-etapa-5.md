# Prompt de abertura da Etapa 5

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem.

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T1`. As Etapas 1, 2 e 3
estão fechadas, e a Etapa 4 está transcrita e compilando sem erro (0
referências e citações indefinidas, 34 páginas) — falta só a minha
compilação real, fora deste ambiente, para fechar de vez. Agora é a
**Etapa 5**.

Leia primeiro, nesta ordem: `ROADMAP.md` (o plano e os dois blocos da Etapa
5), `PROPOSTA.md` (o enunciado), `pesquisa/README.md`, `pesquisa/DECISOES.md`
(convenções fechadas — nenhuma se reabre) e `relatorio/main.tex` **inteiro**.
Preste atenção especial a três trechos já publicados, porque a tarefa desta
etapa é não repeti-los:

- `\subsection{Análise das tabelas}` (`\label{sec:analise_tabelas}`), que já
  cobre boa parte do primeiro item do ROADMAP para esta etapa;
- `\subsection{Observações sobre as tabelas}`, dentro de
  `\section{Comparação entre interfaces de conexão}` (`\label{sec:interfaces}`) —
  os achados sobre a Tabela de interfaces já estão levantados ali;
- a Seção `Impacto no Gerente de Armazenamento do SBD`, sobretudo a subseção
  **4.5** (latência da interface × latência da mídia), que já usa a Tabela de
  interfaces a fundo.

Tarefa: a Etapa 5 tem dois itens no `ROADMAP.md`, e eles não estão no mesmo
estado.

1. **"Análise da Tabela 16.1 atualizada"** — ao que tudo indica, **já está
   feita**: é o `\subsection{Análise das tabelas}` citado acima. Antes de
   escrever qualquer coisa nova, confira se o texto que já existe cobre de
   fato o que o `ROADMAP.md` pede para este item ("o que mudou desde 2014, e
   o que a razão preço/KB revela que a tabela original não mostrava"). Se
   cobrir, é só marcar o item como feito no `ROADMAP.md` e seguir. Se faltar
   algo pontual, aponte o que falta antes de escrever — não reescreva a seção
   inteira sem necessidade.
2. **"Análise da tabela de interfaces"** — esta é a que falta de verdade. O
   `main.tex` já tem o lugar marcado: `\subsection{Análise}`, dentro de
   `\section{Comparação entre interfaces de conexão}`, com o comentário
   `% >>> Os ACHADOS já estão em "Observações sobre as tabelas", logo acima.
   % >>> Esta seção argumenta A PARTIR deles -- não os repete.` É essa
   subseção que você vai escrever.

Método, o mesmo das etapas anteriores:

- **Dois dos três livros da bibliografia estão na raiz do projeto:**
  `Database System Concepts, Seventh Edition.pdf` (Silberschatz) e
  `EN_Fundamentals_of_Database_Systems.pdf` (Elmasri & Navathe, edição em
  inglês). **Garcia-Molina não está e não será fornecido.** Não o cite — nem
  capítulo, nem página, nem paráfrase atribuída.
- Esta etapa é mais sobre **argumentar a partir do que este trabalho já
  levantou** do que sobre pesquisa bibliográfica nova — mas, se a "Análise"
  precisar de um conceito que "Observações sobre as tabelas" não cobre, vale
  a mesma regra das etapas anteriores: leia o capítulo antes de escrever, não
  escreva de cabeça e procure a página depois.
- Rascunho em `pesquisa/rascunhos/etapa-5.md`. **Nada entra no LaTeX antes do
  meu aceite.**
- **O teste de toda frase da "Análise" é: isso já está em "Observações sobre
  as tabelas"?** Se estiver, e a frase só reafirma o achado sem ir além dele,
  ela sai. "Análise" existe para responder a uma pergunta que "Observações"
  não responde — o que essas seis observações **significam juntas** para
  quem vai escolher ou entender uma interface —, não para resumi-las de novo.
- **Tamanho: não estou fixando teto.** Escreva o que a seção precisar e me
  reporte quantas páginas deu.
- Ao fim de cada subseção (as duas: a conferência do item 1 e a redação do
  item 2), **pare e reporte**: o que fez, em que se apoiou, e o que precisa
  de decisão minha.
- Erro que você mesmo pegar vira linha no `postmortem.md` §4, em no máximo
  duas frases.
- **Compilação:** `tectonic` não funciona neste ambiente de nuvem — o
  binário roda, mas a rede aqui bloqueia o servidor de onde ele baixa o
  pacote do TeX Live (`relay.fullyjustified.net`). Fora deste ambiente,
  `tectonic relatorio/main.tex` deve compilar direto. Aqui dentro, a
  alternativa que funciona é copiar `relatorio/` para fora do repositório,
  trocar `\usepackage[portuguese]{babel}` para `[english]` só nessa cópia
  (falta o pacote de idioma português aqui, sem rede para instalar), e
  compilar com `latexmk -pdf`. Serve para conferir erro e contagem de
  página; a contagem oficial, em português, é sempre a sua.

Atenção a uma armadilha, e é a séria desta etapa: **repetir o que já foi
publicado.** As Etapas 4 (sobretudo a 4.5) e a própria "Observações sobre as
tabelas" já extraíram boa parte do que dá para tirar da Tabela de interfaces.
Antes de escrever qualquer parágrafo, pergunte se ele já existe em algum
desses lugares — e, se existir, não escreva de novo: referencie e vá adiante.
A outra armadilha, evergreen desde a Etapa 3: quase tudo que você sabe de
cabeça sobre interfaces de armazenamento é anterior aos números deste
trabalho. Onde divergir das tabelas do relatório, **a tabela vence**.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
