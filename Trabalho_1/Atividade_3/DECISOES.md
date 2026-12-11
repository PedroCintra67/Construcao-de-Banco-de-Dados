# Decisões metodológicas — Trabalho 3 CBD

Decisões adotadas na implementação em 08/09/2026 e auditadas em 09/09/2026.

| Tema | Decisão | Justificativa |
|---|---|---|
| Unidade de análise | comparar arquivo, bloco e objeto | evita confundir arquitetura, protocolo e produto |
| Escopo | análise arquitetural e operacional, sem benchmark próprio | números sem ambiente não seriam reproduzíveis |
| Critérios | latência, vazão, disponibilidade, escala, segurança, gestão, custo e compatibilidade | cobre a decisão do ponto de vista do SBD |
| Protocolos legados | explicar CIFS/SMB1 e AFP como contexto histórico | atende ao enunciado sem sugerir adoção atual ampla |
| Casos reais | SQL Server em SMB, PostgreSQL em NFS, backup SQL Server em S3 e fita offline | casos oficiais, contrastantes e verificáveis |
| Vídeo | SNIA, *What is Object Storage* (2020) | entidade técnica e aderência direta ao tema |
| Referências | livro-texto e fontes primárias/oficiais com IDs F01–F20 | rastreabilidade entre texto, slides e catálogo |
| Relatório | LaTeX + BibTeX, com PDF final | segue o padrão da Atividade 1 e mantém fonte editável |
| Slides | Markdown/Slidev, com PDF final | segue o padrão da Atividade 1 e permite apresentação pelo navegador |
| IA | registrar prompts integrais em `prompts_ia/`, além de erros, correções e limites | requisito do enunciado e transparência acadêmica |

## Itens ainda abertos ao grupo

- prazo exato da postagem no AVA;
- duração-alvo da apresentação;
- integrante responsável pela postagem.

A autoria da versão final foi dividida igualmente e incorporada ao Post-Mortem
do relatório. A divisão das falas permanece vinculada ao ensaio do grupo.
