# Slides em Markdown (Slidev)

O arquivo principal é `slides.md`, no mesmo padrão da Atividade 1. O arquivo
`slides-export.pdf` é a versão final pronta para leitura e apresentação.

## Instalação e edição

```bash
npm ci
npm run dev
```

No Windows, se o PowerShell bloquear `npm.ps1`, use os comandos equivalentes
`npm.cmd ci`, `npm.cmd run dev` e `npm.cmd run export`. Isso evita mudar a
política de execução do sistema.

O navegador abre em `http://localhost:3030`. A tecla `p` ativa o modo do
apresentador, com notas, cronômetro e próximo slide.

## Exportação

```bash
npm run export
```

O comando substitui `slides-export.pdf`. As flags configuradas no
`package.json` aguardam quatro segundos e o estado `networkidle` em cada slide
antes da captura. Após exportar, confirme que nenhuma página contém a mensagem
`An error occurred on this slide`.

## Arquivos necessários

- `slides.md`: conteúdo e notas;
- `style.css`: tipografia e ajustes visuais;
- `package.json` e `package-lock.json`: dependências e comandos;
- `slides-export.pdf`: apresentação final com 18 páginas.
