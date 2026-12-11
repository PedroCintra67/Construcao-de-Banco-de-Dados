# Trabalho 1 - Atividade 3 - Construção de Bancos de Dados

Estudo comparativo de NAS, SAN, Automated Storage Tiering e armazenamento de
objetos, aplicado ao armazenamento secundário e terciário de sistemas de bancos
de dados.

## Arquivos finais para leitura e entrega

- `relatorio/main.pdf`: relatório completo, com 18 páginas;
- `slides/slides-export.pdf`: apresentação completa, com 18 slides.

Esses dois PDFs são os únicos produtos finais. Não dependem de PNGs ou de
arquivos temporários para serem abertos.

## Fontes editáveis

- `relatorio/main.tex`: relatório em LaTeX;
- `relatorio/ref.bib`: referências BibTeX;
- `slides/slides.md`: apresentação em Markdown/Slidev;
- `slides/style.css`: estilo da apresentação;
- `slides/package.json` e `package-lock.json`: ambiente reproduzível.

## Estrutura

```text
Atividade_3/
├── PROPOSTA.md
├── PLANO_PROJETO.md
├── ROADMAP.md
├── CHECKLIST_REQUISITOS.md
├── DECISOES.md
├── postmortem.md
├── prompts_ia/
├── pesquisa/
├── relatorio/
│   ├── main.tex
│   ├── ref.bib
│   └── main.pdf
└── slides/
    ├── slides.md
    ├── style.css
    ├── package.json
    ├── package-lock.json
    ├── README.md
    └── slides-export.pdf
```

## Regeneração do relatório

Com TeX Live ou MiKTeX:

```powershell
cd relatorio
latexmk -pdf main.tex
```

No Overleaf, envie `main.tex` e `ref.bib` e selecione `main.tex` como arquivo
principal.

## Regeneração dos slides

Com Node.js 20.12 ou superior:

```powershell
cd slides
npm ci
npm run dev
npm run export
```

Se o PowerShell bloquear `npm.ps1`, substitua `npm` por `npm.cmd` nesses três
comandos.

## Pendências humanas

- confirmar nomes e DRE;
- preencher a divisão nominal de autoria no Post-Mortem;
- confirmar o prazo no AVA;
- ensaiar e distribuir as falas;
- definir o integrante responsável pela postagem;
- conferir os arquivos depois do envio.
