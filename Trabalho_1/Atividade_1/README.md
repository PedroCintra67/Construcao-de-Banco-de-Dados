# Trabalho 1 — Construção de Bancos de Dados (UFRJ)

Dispositivos de armazenamento físico para SBD, suas interfaces e parâmetros
para o Gerente de Armazenamento.

## Estrutura

```
CBD-T1/
├── PROPOSTA.md         o enunciado, formatado — o que precisa ser produzido
├── ROADMAP.md          ordem de trabalho e progresso (fonte de verdade)
├── postmortem.md       ← PREENCHA DURANTE O TRABALHO (seção obrigatória)
├── relatorio/
│   ├── main.tex        arquivo ÚNICO do relatório — tudo está aqui
│   ├── ref.bib         bibliografia (BibTeX clássico)
│   └── img/            figuras, se houver
├── slides/
│   ├── slides.md       apresentação em Slidev (Markdown)
│   ├── package.json    dependências e scripts
│   └── README.md       sintaxe, atalhos e armadilhas
└── pesquisa/
    ├── README.md       índice: o que é cada arquivo desta pasta
    ├── tabelas.md      as duas tabelas prontas — fonte da transcrição LaTeX
    ├── DECISOES.md     convenções de método, numeradas e justificadas
    ├── GUIA.md         regras de coleta, órgãos normalizadores, registro de fontes
    ├── coleta/         dados brutos por bloco — o rastro de auditoria
    ├── conferencia/    as conferências independentes de cada tabela
    └── prompts/        o log dos prompts-chave (item i do Post-Mortem)
```

---

## Relatório (LaTeX)

Requer uma distribuição TeX completa (TeX Live, MiKTeX) ou Overleaf.
Além do preâmbulo padrão, usa **um** pacote a mais: `longtable`.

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
`slides/README.md`.

---

## Pesquisa

`pesquisa/README.md` é o índice da pasta e explica o que é cada arquivo.
Em resumo: `pesquisa/tabelas.md` traz as duas tabelas prontas,
`pesquisa/DECISOES.md` as convenções de método que as governam, e
`pesquisa/GUIA.md` as regras de coleta e o registro das fontes. Os dados
brutos ficam em `pesquisa/coleta/`, as verificações independentes em
`pesquisa/conferencia/` e os prompts em `pesquisa/prompts/`.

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

- [ ] `\title` e `\author` do `main.tex` com nomes completos e DREs
- [ ] Mesmos nomes e DREs no primeiro slide de `slides/slides.md`
- [ ] Nenhum bloco `% >>>` sobrando no `main.tex`
- [ ] Seção Post-Mortem completa: prompts, autoria, erros e correções
- [ ] Folha de rosto presente no PDF **e** nos slides
- [ ] Folha de rosto avulsa extraída (página 1 do `main.pdf`)
