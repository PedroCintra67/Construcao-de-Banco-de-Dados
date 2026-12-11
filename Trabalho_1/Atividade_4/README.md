# Trabalho 4 — Construção de Bancos de Dados (UFRJ)

## Versão revisada em 10/09/2026

O relatório tem 34 páginas; a apresentação tem 23 slides principais e 6 de apoio. As fontes editáveis são `relatorio/main.tex`, `relatorio/ref.bib` e `slides/slides.md`. PDFs: `relatorio/main.pdf`, `slides/slides-export.pdf` e `relatorio/folha-de-rosto.pdf`.

O modelo vigente é `pesquisa/modelo_fluxo.py`, com resultados em `pesquisa/resultados.json` e memória em `pesquisa/tabelas.md`. As versões anteriores em `pesquisa/historico/` são registros históricos e não devem orientar os totais atuais. Preços e consultas estão preservados em `pesquisa/evidencias/`.

Para reproduzir, com Python 3 e `pypdf` instalados, execute da raiz:

```powershell
python pesquisa/cenario.py
python -m unittest discover -s pesquisa -p test_modelo.py
python pesquisa/confere-precos.py
tectonic relatorio/main.tex
```

Depois, na pasta `slides`, execute `npm ci` e `npm run export`; retorne à raiz e execute `python relatorio/confere-copia.py`. O verificador confronta o modelo, os fontes e ambos os PDFs. Alterações de premissas exigem atualizar os textos e recompilar os documentos; a exportação do modelo não reescreve a narrativa. A folha de rosto é a primeira página do PDF do relatório, extraída como documento avulso.

A comparação utiliza ADF para ingestão e orquestração em ambas as alternativas. Transformação ocorre em Mapping Data Flows ou Databricks Jobs. Tempos são hipóteses; despesas auxiliares não medidas permanecem explícitas. A revisão humana e as contribuições individuais sem registro continuam pendentes no Post-Mortem.

As instruções e registros anteriores abaixo devem ser lidos à luz desta revisão.


Cloud Computing e Cloud Storage — estudo da **Microsoft Azure**, com análise de
custo para armazenar e processar uma base de 3,5 PB.

**Entrega: sexta-feira, 11/09/2026, 23:59.** Apresentação em 14/09/2026, por até
dois grupos, seguida de debate — o prazo de postagem é anterior ao anúncio de
quem apresenta, então os slides são obrigatórios de qualquer forma.

## Estrutura

```
CBD-T4/
├── PROPOSTA.md         o enunciado, formatado — o que precisa ser produzido
├── ROADMAP.md          ordem de trabalho e progresso (fonte de verdade)
├── DECISOES.md         ← FECHE ANTES DE COLETAR QUALQUER PREÇO
├── postmortem.md       ← PREENCHA DURANTE O TRABALHO (seção obrigatória)
├── CLAUDE.md           convenções para quem trabalhar aqui com IA
├── relatorio/
│   ├── main.tex        arquivo ÚNICO do relatório — tudo está aqui
│   ├── ref.bib         bibliografia (BibTeX clássico)
│   └── img/            figuras, se houver
├── slides/
│   ├── slides.md       apresentação em Slidev (Markdown)
│   ├── package.json    dependências e scripts
│   └── README.md       sintaxe, atalhos e armadilhas
└── pesquisa/
    ├── GUIA.md         regras de coleta e onde ficam as fontes oficiais
    └── tabelas.md      as seis tabelas a preencher
```

**Por onde começar:** `PROPOSTA.md` para saber o que é pedido, `ROADMAP.md` para
saber em que ordem, `DECISOES.md` para a Etapa 0. Nenhum preço deve ser coletado
antes da Etapa 0 fechada — a explicação está no ROADMAP.

---

## Relatório (LaTeX)

Além do preâmbulo padrão, usa **um** pacote a mais: `longtable`.

Compilador local: **Tectonic** (binário único, resolve pacotes sob demanda,
não precisa de instalação de distribuição TeX nem de prompt interativo — por
isso é o que este repositório usa no fluxo com agente):

```bash
tectonic relatorio/main.tex    # da raiz do repo; compila → relatorio/main.pdf
```

Um comando só: ele já roda bibtex e as passadas extras que o `\ref`/`\cite`
precisarem, sozinho.

Alternativas, se preferir uma distribuição TeX completa (TeX Live, MiKTeX) já
instalada, ou Overleaf:

```bash
cd relatorio
latexmk -pdf main.tex          # compila → main.pdf
latexmk -pvc -pdf main.tex     # recompila a cada vez que você salvar
latexmk -c                     # limpa auxiliares (mantém o PDF)
latexmk -C                     # limpa tudo, inclusive o PDF
```

Sem `latexmk`, a sequência manual:

```bash
pdflatex main && bibtex main && pdflatex main && pdflatex main
```

No Overleaf: subir a pasta `relatorio/` e definir `main.tex` como principal.

**Antes de entregar:** procure por `% >>>` no fonte. São as orientações de
preenchimento; não aparecem no PDF, mas não devem sobrar.

### Conferência automática

```bash
python relatorio/confere-copia.py    # todo número transcrito ao main.tex bate com pesquisa/tabelas.md
python pesquisa/confere-precos.py    # reabre a Azure Retail Prices API; a duração varia com o limite de requisições
```

Houve um terceiro, o `confere-tex.py`, removido em 07/09/2026 pela decisão
**1.9**: a conferência estrutural do LaTeX é humana, feita na revisão. O que ele
sabia e o compilador não diz, medido por injeção de defeito antes de remover:
**código de saída 0 do Tectonic não quer dizer documento correto.** Com um
`\cite` órfão ele sai com **0** e não diz nada no terminal; com um `\ref` órfão
o log nem chega a **nomear** o rótulo, só diz *"There were undefined
references"*. Depois de compilar, portanto:

```bash
grep -n "undefined\|Overfull" relatorio/main.log   # 0 e 1 em 07/09/2026 (eram 0 e 2 na Etapa 3)
grep -c "^ *% >>>" relatorio/main.tex               # 73 em 07/09/2026 (eram 88 na Etapa 3)
```

O `confere-copia.py` não tem substituto: nenhum compilador conhece a regra
"número não se digita duas vezes". Rodar `confere-precos.py` de novo pouco antes
de entregar — ver regra de ferramentas em [CLAUDE.md](CLAUDE.md).

### Folha de rosto avulsa

O enunciado exige que cada integrante que **não** posta o trabalho completo
poste a folha de rosto em PDF, individualmente. Como o relatório é um arquivo
só, ela é a **página 1 do `main.pdf`**:

```bash
qpdf main.pdf --pages . 1 -- folha-de-rosto.pdf
# ou
pdftk main.pdf cat 1 output folha-de-rosto.pdf
```

Sem essas ferramentas: abrir o PDF, imprimir, intervalo `1`, salvar como PDF.

---

## Slides (Slidev)

Requer **Node.js 20.12 ou superior**. Confira com `node -v`.

```bash
cd slides

npm ci                 # instala as versões exatas do package-lock (primeira vez)
npm install            # alternativa, se você mexeu no package.json

npm run dev            # abre em http://localhost:3030, recarrega ao salvar
npm run export         # gera slides-export.pdf
npm run export:pptx    # se precisar de PPTX (o texto vira imagem)
npm run build          # versão web estática, em dist/
```

A primeira instalação baixa um Chromium (~150 MB), usado para exportar.
Se o export reclamar de browser faltando:

```bash
npx playwright install chromium
```

**Não remova as flags do script `export` no `package.json`.** Sem
`--per-slide`, o Slidev captura os slides antes do conteúdo assentar e o PDF
sai deslocado uma página.

Durante a apresentação, tecle **`p`** para o modo apresentador (notas,
cronômetro, próximo slide). Detalhes de sintaxe e armadilhas em
[slides/README.md](slides/README.md).

---

## Pesquisa

[pesquisa/GUIA.md](pesquisa/GUIA.md) traz as regras de coleta e onde ficam as
fontes oficiais de cada número. [pesquisa/tabelas.md](pesquisa/tabelas.md) são
as seis tabelas a preencher — a coleta acontece ali, em Markdown, e só é
transcrita para LaTeX depois de aceita.

---

## Versionamento

`node_modules/` e os auxiliares do LaTeX estão no `.gitignore`.
A pasta `pesquisa/` **não** está ignorada — confira que ela entrou no commit:

```bash
git status --short
git add pesquisa/
```

---

## Checklist de entrega

- [x] `\title` e `\author` do `main.tex` com nomes completos e DREs
- [x] Mesmos nomes e DREs no primeiro slide de `slides/slides.md`
- [x] Nenhum bloco `% >>>` sobrando no `main.tex`
- [x] Nenhum número no PDF sem fonte e data de acesso
- [ ] Seção Post-Mortem completa: prompts, autoria, erros e correções
- [x] Folha de rosto presente no PDF **e** nos slides
- [ ] Folha de rosto avulsa extraída (página 1 do `main.pdf`) e distribuída aos
      integrantes que não vão postar o trabalho completo
- [ ] PDF e slides postados no AVA por **um** integrante; os demais postam só a
      folha de rosto
- [ ] Cópia enviada para milton@matematica.ufrj.br dentro do prazo (garantia
      contra indisponibilidade do AVA)
