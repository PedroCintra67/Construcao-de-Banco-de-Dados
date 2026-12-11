# Briefing da alternativa Canva

- **Data:** 08/09/2026
- **Ferramenta de destino:** Canva
- **Design resultante:** `DAHUqrJycoM` — *Comparação de Armazenamento para SBD*
- **Status do registro:** reconstrução fiel a partir do conteúdo consolidado em
  `../slides/slides.md` e das 13 páginas retornadas pelo conector. O texto bruto
  da chamada não havia sido persistido no repositório.

## Prompt/briefing reconstruído

Criar uma apresentação acadêmica em português, formato 16:9, com 13 slides,
visual limpo em azul-marinho, azul, turquesa, laranja e roxo. Usar pouco texto,
hierarquia forte, diagramas de arquitetura e tabelas comparativas. Tema:
arquiteturas de armazenamento para sistemas de bancos de dados, comparando NAS,
SAN, Automated Storage Tiering e armazenamento baseado em objetos.

1. Capa com título, disciplina, atividade, nomes e DRE.
2. Arquivo, bloco e objeto: interface entregue ao database engine.
3. NAS: host, rede IP, servidor de arquivos, mídia e durabilidade.
4. SAN: LUNs, dois fabrics/caminhos e multipath.
5. Protocolos NAS: SMB 2/3, CIFS/SMB1 histórico, NFSv4.1 e AFP legado.
6. Protocolos SAN: iSCSI, FC-SW, FCIP, iFCP e FCoE.
7. AST: medir, classificar, migrar e verificar; incluir riscos de migração.
8. Object-Based Storage e armazenamento terciário: objetos, backup e fita
   offline.
9. Casos documentados: SQL Server em SMB, PostgreSQL em NFS, SQL Server/S3 e
   WAL/PITR.
10. Comparação NAS × SAN × objetos orientada ao database engine.
11. Recomendação por cenário, distinguindo storage online e offline.
12. Casos reais e vídeo SNIA *What is Object Storage*.
13. Conclusão: escolha condicionada por carga, persistência, falha, RPO/RTO e
   teste de restauração.

Evitar afirmações absolutas de desempenho ou custo. Tratar SAN como arquitetura
de rede, não sinônimo de Fibre Channel. Tratar CIFS/SMB1 e AFP como tecnologias
históricas. Indicar que object storage não substitui genericamente arquivos de
dados ativos. Manter referências técnicas nas notas ou rodapé.
