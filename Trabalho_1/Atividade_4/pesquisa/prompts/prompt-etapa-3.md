# Prompt de abertura da Etapa 3

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem (`postmortem.md` §3).

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T4`. As Etapas 0, 1 e 2 estão
fechadas; agora é a **Etapa 3**, que é a que decide a nota.

Leia primeiro, nesta ordem: `ROADMAP.md` (o plano, os blocos 3a a 3e e o
contrato da etapa), `PROPOSTA.md` (o enunciado), `DECISOES.md` (as quinze
convenções fechadas — 0.1 a 0.10 e 1.1 a 1.5) e `pesquisa/tabelas.md`, que é o
insumo: as Tabelas 3 e 5 e as coletas 2c e 2d já estão medidas, com fonte e data
por célula. `CLAUDE.md` tem as regras duras do repositório.

Tarefa: preencher a **Tabela 6** de `pesquisa/tabelas.md` — os três cenários
sobre a mesma base de 3,5 PB, o contraponto on-premises e a análise de
sensibilidade — e depois transcrevê-la para a seção `sec:custo` do
`relatorio/main.tex`.

Método, o mesmo das Etapas 1 e 2:

- Coleta em Markdown. **Nada entra no LaTeX** antes do meu aceite. Quando
  entrar, acento é literal em UTF-8, não escape TeX. Não há distribuição TeX
  nesta máquina: o arquivo não compila aqui, e a conferência estática está
  automatizada em `relatorio/confere-tex.py`.
- **Preço não se recota.** Os 56 preços da Etapa 2 já foram medidos na Retail
  Prices API e conferidos. Use-os. Se desconfiar de algum, rode
  `python pesquisa/confere-precos.py`, que reabre todos contra a API.
- **Número não se digita duas vezes**, e nesta etapa isso tem uma forma
  específica: **toda conta nova entra em `pesquisa/cenario.py`**, nunca numa
  célula preenchida à mão. A Tabela 6 é transcrita da saída do script.
  `relatorio/confere-copia.py` verifica que nenhum número do `.tex` deixou de
  existir no `tabelas.md`.
- Ao fim de cada bloco (3a a 3e), **pare e reporte**: o que a conta deu, o que
  divergiu de um pré-cálculo da Etapa 2, e o que precisa de decisão minha.
- Erro que você mesmo pegar vira linha no `postmortem.md` §4, em no máximo duas
  frases.
- Não commite. Deixe staged.

**Uma parte já está começada, e o ponto é conferir, não aceitar.**
`pesquisa/cenario.py` foi escrito em 07/09/2026 e já produz uma derivação
completa da tabela. Refaça a conta e reconcilie — mas registre que ler aquele
script **não** é a conferência independente que a lista de `tabelas.md` pede.
Aquela linha exige uma segunda pessoa, e continua aberta de propósito.

Seis armadilhas desta etapa, todas já custaram alguma coisa neste trabalho:

1. **A camada Hot é cobrada por faixa graduada**, como alíquota de imposto de
   renda — cada faixa ao seu próprio preço. Multiplicar o volume inteiro pelo
   preço da faixa alta é o erro da linha 3 do post-mortem.
2. **Mudar a camada de um blob custa uma operação de escrita na camada de
   destino.** Um pré-cálculo da Etapa 2 esqueceu as transições do ciclo de vida
   e subestimou a linha de transações.
3. **O medidor do *serverless* cobra *data processed*, não varredura** — a
   decisão 1.3 fixou o fator em 2×, com 1× e 6× na sensibilidade. Não é uma
   armadilha de unidade, é de definição, e vale até 6×.
4. **Archive tem teto de vazão de *rehydrate***: 10 GiB por hora **por conta**.
   Em escala de petabyte isso deixa de ser preço e vira prazo — e é o argumento
   contra "bastava jogar tudo no Archive".
5. **A multa de retenção mínima é pró-rata.** Confira se a política da 0.7 vence
   algum mínimo antes do prazo, em vez de assumir que não vence.
6. **A base é estacionária.** A 0.5 deriva o crescimento da própria retenção, de
   modo que o que entra é o que sai da janela de 5 anos. Fazer a base crescer
   sobre os 3,11 PiB é o erro da linha 9 do post-mortem.

Uma observação, não uma instrução: o maior número desta etapa é uma **ausência**.
Transferência entre serviços Azure na mesma região é gratuita, então os 350 TB
varridos por mês não pagam egress — o que na fatura aparece como linha que não
existe. Ache um jeito de mostrar isso na tabela, porque ninguém defende no debate
o que não está escrito.

O bloco 3b é o único que sai da regra dura nº 1: preço de hardware não existe em
documentação da Microsoft. A decisão **1.5** abriu a exceção — página de preço
pública de fabricante, com URL e data na mesma linha, o mesmo rigor de sempre. E
a decisão **0.9** já mandou usar **apenas CapEx**, sem energia, espaço nem
pessoal: isso favorece o on-premises de propósito, e a assimetria precisa estar
escrita ao lado do resultado.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
