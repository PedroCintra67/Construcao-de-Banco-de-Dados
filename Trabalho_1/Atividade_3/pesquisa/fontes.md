# Catálogo de fontes aceitas

Data de corte da pesquisa: **08/09/2026**. Todas as fontes web abaixo foram
acessadas nessa data. As fontes F01--F18 e F20 sustentam as afirmações técnicas
do relatório; F19 é o recurso audiovisual recomendado.

| ID | Tema | Fonte primária | Evidência usada |
|---|---|---|---|
| F01 | NAS | SNIA, *Network Attached Storage* — https://www.snia.org/education/online-dictionary/term/network-attached-storage | NAS conecta-se à rede e oferece acesso em nível de arquivo por NFS ou SMB |
| F02 | SAN | SNIA, *What Is a Storage Area Network?* — https://www.snia.org/education/storage_networking_primer/san/what_san | SAN é rede especializada de hosts, switches e storage; apresenta dispositivos como locais e pode usar FC, Ethernet ou InfiniBand |
| F03 | Objetos | SNIA, *What is Object Storage?* — https://www.snia.org/education/what-is-object-storage | objetos têm identificador, dados e metadados; APIs criam, leem e removem objetos; atualização geralmente regrava o objeto |
| F04 | SMB | Microsoft, `[MS-SMB2] Server Message Block Protocol Versions 2 and 3` — https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-smb2/5606ad47-5ee0-437a-817e-70c366052962 | SMB 2/3 compartilha arquivos e impressão e estende conceitos do SMB 1.0 |
| F05 | NFS | IETF, RFC 8881, *Network File System Version 4 Minor Version 1 Protocol* — https://www.rfc-editor.org/rfc/rfc8881.html | NFSv4.1 usa RPC/XDR, exige suporte a TCP sobre IP e inclui segurança negociada, sessões e pNFS |
| F06 | AFP atual | Apple, *Set up SMB file sharing on Mac* — https://support.apple.com/guide/mac-help/mh14107/mac | macOS atual orienta o compartilhamento por SMB; AFP deve ser tratado como legado no estudo |
| F07 | iSCSI | IETF, RFC 7143, *Internet Small Computer System Interface Protocol* — https://www.rfc-editor.org/info/rfc7143/ | iSCSI transporta comandos SCSI sobre TCP e define iniciadores, alvos e sessões |
| F08 | FCIP | IETF, RFC 3821, *Fibre Channel Over TCP/IP* — https://www.rfc-editor.org/info/rfc3821/ | FCIP encapsula quadros FC em TCP para conectar ilhas de uma malha FC por redes IP |
| F09 | iFCP | IETF, RFC 4172, *iFCP: A Protocol for Internet Fibre Channel Storage Networking* — https://www.rfc-editor.org/info/rfc4172/ | gateways iFCP transportam tráfego FC-4 sobre TCP/IP entre regiões; não equivalem a FCIP |
| F10 | FCoE | Cisco, *Fibre Channel over Ethernet Overview* — https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus7000/sw/fcoe/config/cisco_nexus7000_fcoe_config_guide/overview.html | FCoE encapsula quadros FC diretamente em Ethernet e requer transporte Ethernet sem perdas |
| F11 | AST | SNIA, *Automated Storage Tiering* — https://www.snia.org/education/online-dictionary/term/automated-storage-tiering | AST é o movimento automático de dados entre camadas segundo políticas |
| F12 | AST real | IBM, *Easy Tier automatic processing* — https://www.ibm.com/docs/en/ds8000/10.0.0?topic=tier-easy-automatic-processing | Easy Tier mede IOPS e banda, calcula calor por extensão e move dados no nível sub-LUN de forma transparente ao host |
| F13 | PostgreSQL/NFS | PostgreSQL 18, *Creating a Database Cluster: NFS* — https://www.postgresql.org/docs/18/creating-cluster.html | PostgreSQL aceita NFS, exige montagem `hard` e recomenda exportação síncrona no servidor para preservar `fsync` |
| F14 | SQL Server/SMB | Microsoft, *Install SQL Server with SMB fileshare storage* — https://learn.microsoft.com/en-us/sql/database-engine/install-windows/install-sql-server-with-smb-fileshare-as-a-storage-option?view=sql-server-ver17 | SQL Server 2012+ suporta bancos de sistema e usuário em SMB; requer permissões, banda e redundância adequadas |
| F15 | SQL Server/objetos | Microsoft, *Back up and restore SQL Server with S3-compatible object storage* — https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/sql-server-backup-and-restore-with-s3-compatible-object-storage?view=sql-server-ver17 | SQL Server 2022+ usa API S3 para `BACKUP TO URL` e `RESTORE FROM URL` |
| F16 | PostgreSQL/arquivo | PostgreSQL 17, *Continuous Archiving and Point-in-Time Recovery* — https://www.postgresql.org/docs/17/continuous-archiving.html | base backup mais sequência contínua de WAL permite PITR; o destino de arquivo é configurável |
| F17 | cópia offline | CISA, `#StopRansomware Guide` — https://www.cisa.gov/stopransomware/ransomware-guide | recomenda backups offline, criptografados, testados e proteção contra exclusão/alteração |
| F18 | fita/air gap | IBM, *Choosing retention to tape or tiering to tape* — https://www.ibm.com/docs/en/storage-protect/8.1.27?topic=storage-choosing-retention-tape-tiering-tape | fita removível pode criar isolamento físico e retenção de longo prazo; restauração é mais lenta |
| F19 | vídeo | SNIA, *What is Object Storage* (Alex McDonald) — https://www.snia.org/educational-library/what-object-storage-2020 | vídeo curto de entidade técnica que distingue objeto de arquivo e bloco |
| F20 | livro-texto | Elmasri e Navathe, *Fundamentals of Database Systems*, 7ª ed., capítulo 16, especialmente p. 542 e 588–592 | hierarquia de armazenamento, NAS/SAN/iSCSI/FC, AST, objetos e exemplos publicados de Facebook, Spotify e Dropbox |

## Bibliografia indicada pelo professor

Os capítulos indicados na proposta permanecem como leitura de enquadramento. A
7ª edição de Elmasri e Navathe disponível no repositório foi consultada e
registrada como F20. Para livros não disponíveis, não foram inventados números
de página, edição ou metadados bibliográficos:

- Silberschatz, Korth e Sudarshan, capítulo 12;
- Elmasri e Navathe, capítulo 16 — consultado como F20;
- Garcia-Molina, Ullman e Widom, *Database Systems: The Complete Book*, 2ª
  edição, capítulo 13.

## Fontes descartadas ou usadas apenas como pista

| Fonte | Motivo |
|---|---|
| blogs genéricos de comparação NAS versus SAN | misturavam arquitetura com produto e traziam números sem ambiente |
| páginas comerciais de fabricantes sem documentação técnica | alegações de custo e desempenho não eram reproduzíveis |
| respostas de assistentes de IA | usadas somente para organizar perguntas; não são evidência |

