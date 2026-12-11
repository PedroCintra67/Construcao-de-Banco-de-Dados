# Post-Mortem — Trabalho 3 CBD

Registro de produção e uso crítico de IA, atualizado em 10/09/2026. Respostas de IA foram
tratadas como hipóteses de trabalho, nunca como fonte bibliográfica.

## 1. Integrantes e autoria

| Integrante | DRE | Frente e decisão principal |
|---|---:|---|
| Daniel Rebouças de Sousa Barros | 123273542 | Método, fundamentos e SMB/CIFS; adotou a abstração entregue ao host como eixo da comparação. |
| Hugo Leandro Antunes | 123143543 | NFS, AFP e avaliação de NAS; condicionou a recomendação à semântica documentada pelo SGBD. |
| Jeson Wen Chen | 123051893 | SAN, LUNs, FC-SW, iSCSI e multipath; priorizou redundância fim a fim e testes degradados. |
| João Batista Brasil Junior | 121091172 | FCIP, iFCP, FCoE e AST; separou tecnologias por camada e incluiu riscos da migração automática. |
| Pedro Cintra Silveira | 123419342 | Objetos, níveis secundário/terciário, recomendação, referências e integração; organizou a decisão por interface e RPO/RTO. |

A versão final foi dividida em cinco frentes de peso equivalente. Cada
integrante responde pelo conteúdo, pelas fontes e pela correspondência com os
slides de sua frente; a tabela completa está incorporada ao PDF.

## 2. Arquivo dos prompts

Os quarenta e um prompts do responsável pelo projeto foram registrados
em ordem cronológica em `prompts_ia/prompts_usuario.md`. O briefing enviado ao
Canva está em `prompts_ia/briefing_canva.md`; como a chamada bruta não havia
sido salva, esse registro está explicitamente identificado como reconstrução
fiel a partir do roteiro e do design gerado. O critério de inclusão e manutenção
está em `prompts_ia/README.md`.

### Prompts-chave

### Estruturação inicial

- **Autor:** usuário responsável pelo projeto
- **Ferramenta:** Codex/OpenAI
- **Pedido:** planejar a atividade em pesquisa, desenvolvimento e resultados e
  estruturar a Atividade 2 como a Atividade 4.
- **Uso:** criação do plano, roadmap, catálogo de fontes e esqueleto dos produtos.

### Organização do repositório

- **Autor:** usuário responsável pelo projeto
- **Ferramenta:** Codex/OpenAI
- **Pedido:** acomodar atividades nas pastas correspondentes sem prejudicar
  `push` ou `pull` e manter a estrutura da Atividade 4.
- **Uso:** adoção de uma única árvore `Trabalho_1/Atividade_2`, sem repositórios
  Git aninhados.

### Implementação integral

- **Autor:** usuário responsável pelo projeto
- **Ferramenta:** Codex/OpenAI
- **Pedido:** implementar, a partir da proposta, o trabalho necessário e remover
  ou modificar arquivos sem utilidade para esta atividade.
- **Uso:** pesquisa, matrizes, relatório, PDF, slides editáveis, PDF dos slides,
  notas de fala, referências e verificações finais.

### Auditoria e rastreabilidade

- **Autor:** usuário responsável pelo projeto
- **Ferramenta:** Codex/OpenAI
- **Pedido:** reler todos os Markdown, conferir proposta, plano e roadmap,
  atualizar relatório e slides e guardar todos os prompts em nova pasta.
- **Uso:** criação do checklist de conformidade, arquivo `prompts_ia/`, revisão
  do Post-Mortem e regeneração dos produtos finais.

### Padronização com a Atividade 1

- **Autor:** usuário responsável pelo projeto
- **Ferramenta:** Codex/OpenAI
- **Pedido:** disponibilizar o relatório em LaTeX e os slides em Markdown,
  seguindo a estrutura da Atividade 1.
- **Uso:** criação de `relatorio/main.tex`, `relatorio/ref.bib`,
  `slides/slides.md`, pacote do Slidev e folha de estilos.

### Entregáveis finais e limpeza

- **Autor:** usuário responsável pelo projeto
- **Ferramenta:** Codex/OpenAI
- **Pedido:** manter relatório e slides em formatos diretamente legíveis e
  apagar arquivos desnecessários.
- **Uso:** consolidação em `relatorio/main.pdf` e
  `slides/slides-export.pdf`, com remoção de PNGs, cópias e geradores antigos.

### Confirmação da pasta e da exclusão

- **Autor:** usuário responsável pelo projeto
- **Ferramenta:** Codex/OpenAI
- **Pedido:** confirmar a exclusão definitiva e indicar que o trabalho passou a
  residir em `Trabalho_1/Atividade_3`.
- **Uso:** aplicação da limpeza no destino correto e atualização das referências
  estruturais.

## 3. Erros, riscos e correções

| Saída inicial ou risco | Verificação | Correção incorporada | Responsável e evidência |
|---|---|---|---|
| “SMB/CIFS” tratado como termos atuais equivalentes | especificação Microsoft | SMB 2/3 foi separado de CIFS/SMB1 histórico | Daniel — F04 |
| rejeição genérica de NFS para banco | documentação PostgreSQL | registrado que NFS é suportado com montagem `hard` e persistência correta | Hugo — F13 |
| SAN tratada como sinônimo de Fibre Channel | definição da SNIA e livro | SAN passou a ser a arquitetura; FC, iSCSI e FCoE são transportes | Jeson — F02, F20 |
| FCIP/iFCP/FCoE agrupados e AST tratado como ganho automático | RFCs, Cisco, IBM e SNIA | separação por camada; inclusão dos custos e riscos de migração | João — F08–F12 |
| objeto sugerido para dados ativos e recomendações absolutas | interfaces e matriz | limitação a usos suportados e decisão condicionada a RPO/RTO e restore | Pedro — F03, F15, F16 |

## 4. Verificações executadas

- cada afirmação central foi ligada a uma fonte F01–F20;
- foram priorizados Elmasri e Navathe, SNIA, RFCs, documentação de SGBDs, CISA, IBM, Cisco e Apple;
- o relatório foi gerado novamente após inserir URLs completas;
- todas as páginas do relatório foram renderizadas para inspeção visual;
- a apresentação em Slidev foi ampliada de 13 para 18 slides e sincronizada com
  o relatório revisado;
- os 18 slides foram renderizados e inspecionados visualmente; sobreposições,
  rodapés cortados, contraste e dimensões de diagramas foram corrigidos;
- o PDF final dos slides foi reconstruído a partir do Markdown e do CSS aprovados;
- o enunciado foi confrontado item a item com os artefatos em
  `CHECKLIST_REQUISITOS.md`.

Durante a reconstrução dos slides, a política de execução do PowerShell bloqueou
`npm.ps1`. A exportação foi executada pelo `npm.cmd`, sem alterar a política do
sistema. O Chromium em modo de exportação emitiu avisos de permissão para Wake
Lock, que não afetaram o conteúdo nem a integridade do PDF. O `npm audit`
identificou nove vulnerabilidades transitivas nas ferramentas de desenvolvimento
(quatro baixas, uma moderada e quatro altas); não foi aplicado `audit fix --force`
para evitar atualizações incompatíveis sem relação com os entregáveis.

## 5. Limites e decisões humanas restantes

A pesquisa web foi complementada pela leitura do capítulo 16 de Elmasri e
Navathe disponível no repositório. O grupo ainda precisa ensaiar, confirmar o
prazo do AVA e decidir quem fará a postagem. Alterações humanas posteriores
devem ser registradas neste arquivo.

## 6. Lição principal

A distinção mais útil não é “qual tecnologia é melhor”, mas qual contrato o SBD
recebe: arquivo, bloco ou objeto. A IA acelerou a organização e a redação; a
qualidade veio da checagem em fontes primárias e da remoção de generalizações.

## 7. Incidente de atualização e histórico do Codex/Antigravity

Em 10/09/2026 foi auditada a tentativa de reparo das conversas que deixaram de
aparecer na interface. O reparo **não concluiu**. O log mais recente permaneceu
na etapa “aguardando Antigravity e aplicativo Codex encerrarem”; ao mesmo tempo,
o Antigravity voltou a possuir processos ativos. Assim, não existiu uma janela
em que os dois aplicativos estivessem encerrados para a substituição segura dos
arquivos de sessão.

Os arquivos originais ainda contêm os registros incompatíveis que motivaram o
reparo, e a base de histórico continua íntegra. Também existem cópias de
segurança em `C:\Users\pedro\.codex\backups`. Portanto, o resultado é uma falha
de aplicação do procedimento, não evidência de que os dados tenham sido
apagados. O conteúdo deste trabalho não depende desse reparo; o incidente foi
registrado para transparência no uso da IA.
