# Pesquisa — o que é cada coisa

Convenção de caminhos: dentro desta pasta, os arquivos se referem uns aos
outros por **caminho relativo a `pesquisa/`** — `coleta/coleta-2a.md`,
`GUIA.md`, `conferencia/conferencia-t2.md`. Fora dela, com o prefixo
`pesquisa/`.

## No topo — o que se lê a toda hora

| Arquivo | O que é |
|---|---|
| `tabelas.md` | **O resultado.** As duas tabelas prontas, com fonte e data em cada célula. É daqui que sai o LaTeX. |
| `DECISOES.md` | As convenções de método, numeradas 0.1 a 0.17, cada uma com a justificativa e o caso que a motivou. **Decisão fechada não se reabre**: se estiver errada, discuta antes de mudar. |
| `GUIA.md` | Regras de coleta, quais são os órgãos normalizadores de cada interface, as armadilhas de unidade, e o registro numerado das 78 fontes consultadas. |

## `coleta/` — a matéria-prima

Dados brutos por bloco, com a fonte e a conta de cada número, mais os
produtos que foram **descartados** e por quê. É o rastro de auditoria: quem
quiser contestar uma célula de `tabelas.md` começa aqui.

- `candidatos.md` — a rodada de seleção dos produtos da Tabela 1
- `coleta-1a.md` a `coleta-1c.md` — Tabela 1 (Discussão 2): RAM e SSD, disco e
  óptico, fita e jukebox
- `coleta-2a.md` a `coleta-2e.md` — Tabela 2 (Discussão 3): USB, ATA, SCSI,
  PCIe e fatores de forma, transporte sobre rede

Coleta **encerrada**. Nada novo entra aqui; correções entram marcadas.

## `conferencia/` — a verificação independente

Cada tabela foi conferida por uma sessão separada, sem acesso ao contexto de
quem produziu os dados, com a tarefa de refazer toda a aritmética do zero.
São a base do §4 e do §5 do `postmortem.md`.

- `conferencia.md` — Tabela 1: 8 números publicados errados
- `conferencia-t2.md` — Tabela 2: 1 número errado em ~25 células recalculadas

## `rascunhos/` — texto em elaboração

Prosa das etapas de escrita (3 em diante) antes do aceite e da transcrição
para o `relatorio/main.tex`. Mesma regra da coleta: nada entra no LaTeX sem
passar por aqui e ser aceito.

## `prompts/` — o log dos prompts que moldaram o trabalho

O enunciado exige o log dos prompts-chave (item i do Post-Mortem). É daqui
que ele sai.

- `prompt-conferencia.md` e `prompt-conferencia-t2.md` — os prompts das
  conferências acima. Três escolhas de redação neles são deliberadas: não
  contar nenhum achado ao verificador, exigir aritmética refeita do zero, e
  mandar avaliar as convenções e não só se a tabela as segue.
- `prompt-etapa-3.md` — abertura da próxima etapa

## Por onde começar

Chegando agora ao projeto: `ROADMAP.md` na raiz, depois `PROPOSTA.md`, depois
`DECISOES.md`. As tabelas prontas estão em `tabelas.md`, e o relatório que as
consome, em `relatorio/main.tex`.
