# Matrizes de pesquisa e síntese

IDs de fonte apontam para [fontes.md](fontes.md). Estas matrizes distinguem
evidência, interpretação e recomendação.

## 1. Conceitos fundamentais

| Tecnologia | Serviço entregue ao host | Unidade vista | Interface típica | Consequência para o SBD | Fontes |
|---|---|---|---|---|---|
| NAS | sistema de arquivos remoto | arquivos e diretórios | SMB ou NFS sobre rede IP | o SGBD depende da semântica de cache, bloqueio e persistência do protocolo/servidor | F01, F04, F05 |
| SAN | dispositivos de armazenamento em rede | blocos/LUNs | FC, iSCSI ou FCoE | o host cria e administra o sistema de arquivos ou entrega os blocos a um gerenciador de volumes | F02, F07, F10 |
| Object storage | coleção de objetos identificados por chave | objeto completo ou intervalo | API HTTP, como S3/CDMI | adequado a backup, arquivo e dados que o engine/connector trate como objetos; não oferece por padrão semântica POSIX de página | F03, F15 |

## 2. Protocolos NAS

| Protocolo | Funcionamento relevante | Situação de uso | Força | Limitação/risco | Fontes |
|---|---|---|---|---|---|
| SMB 2/3 | cliente envia operações de arquivo ao servidor; versões modernas incluem multicanal, failover transparente e RDMA em implementações compatíveis | Windows e ambientes heterogêneos; SQL Server tem suporte explícito | integração, autenticação e recursos de disponibilidade | I/O atravessa a rede; permissões, banda e disponibilidade do share tornam-se parte do caminho crítico | F04, F14 |
| CIFS/SMB1 | dialeto histórico associado ao SMB 1.0 | compatibilidade legada | relevância histórica | não deve ser usado como sinônimo de SMB 3 nem recomendado para projeto novo | F04 |
| NFSv4.1 | protocolo de arquivo baseado em RPC/XDR; TCP obrigatório sobre IP; sessões, segurança e pNFS | Unix/Linux e appliances NAS | interoperabilidade e acesso paralelo em implementações adequadas | opções de montagem/exportação e `fsync` precisam preservar durabilidade | F05, F13 |
| AFP | protocolo histórico de arquivos da Apple | legado | contextualiza a evolução do NAS Apple | Apple atual documenta SMB para compartilhamento; não é escolha padrão nova | F06 |

## 3. Protocolos e variantes SAN

| Tecnologia | O que atravessa a rede | Escopo | Observação operacional | Fontes |
|---|---|---|---|---|
| Fibre Channel | quadros FC que podem transportar SCSI ou NVMe | malha dedicada ou convergente | switched fabric usa switches, zoning, WWNs e caminhos redundantes | F02 |
| FC-SW | topologia comutada de Fibre Channel | conecta N_Ports por uma fabric | escala melhor que ponto a ponto e permite múltiplos caminhos; exige operação especializada | F02 |
| iSCSI | comandos/respostas SCSI dentro de TCP | SAN em rede IP roteável | usa initiator, target e LUN; aproveita Ethernet, mas precisa de desenho de QoS, segurança e redundância | F07 |
| FCIP | quadro FC encapsulado em TCP | extensão de ilhas FC por LAN/MAN/WAN | preserva a visão de uma fabric FC; latência e perda da WAN precisam ser controladas | F08 |
| iFCP | tráfego FC-4 entre gateways por TCP/IP | interliga regiões FC por gateways | termina e traduz funções nos gateways; é arquitetura distinta e hoje de nicho/legada | F09 |
| FCoE | quadro FC diretamente em Ethernet | convergência no data center, normalmente camada 2 | requer CNA/FCF e Ethernet sem perdas; não é iSCSI e não usa TCP | F10 |

## 4. Comparação

| Critério | NAS | SAN | Object storage |
|---|---|---|---|
| Abstração | arquivo compartilhado | bloco remoto apresentado como local | objeto imutável ou regravado por chave |
| Administração | centraliza o sistema de arquivos no appliance/servidor | host administra filesystem, volumes e multipath; fabric exige zoning e operação | aplicação ou gateway administra namespace, chaves, políticas e API |
| Desempenho | pode atender SBD, inclusive SQL Server/PostgreSQL, se protocolo e rede preservarem semântica/durabilidade | bom controle de filas, multipath e latência; FC separa tráfego, iSCSI usa IP | excelente escala e vazão agregada em muitos sistemas, mas API e latência não equivalem a bloco |
| Disponibilidade | depende de nós NAS, share, rede e recursos como failover | depende de controladoras, HBAs/NICs, duas fabrics e multipath | depende de política de replicação/erasure coding, região e API |
| Custo | pode reduzir complexidade e aproveitar Ethernet | FC costuma elevar especialização e componentes; iSCSI reduz barreira de entrada | adequado a capacidade massiva e ciclo de vida, com custo de acesso/recuperação variável |
| Melhor encaixe | compartilhamento, consolidação e SGBDs certificados para SMB/NFS | dados e logs online que pedem bloco, latência previsível e isolamento | backup, arquivo, data lake e artefatos grandes acessados por API |
| Erro a evitar | assumir que todo NAS é lento ou seguro para banco | assumir que todo SAN é rápido independentemente da mídia e desenho | montar gateway e tratar como POSIX sem validar consistência e durabilidade |

## 5. AST

| Aspecto | Síntese | Benefício | Risco para SBD | Fontes |
|---|---|---|---|---|
| sinal | telemetria de IOPS, banda, frequência ou idade | identifica regiões quentes/frias | janela de observação pode interpretar carga de lote como padrão permanente | F11, F12 |
| granularidade | IBM Easy Tier trabalha em extensões sub-LUN | move apenas a parcela quente, não o volume inteiro | granularidade do storage pode não coincidir com tabela, índice ou WAL | F12 |
| ação | promoção/demissão entre flash e mídias mais lentas | combina capacidade econômica e desempenho | migração consome banda e pode aumentar latência; IBM alerta para queda durante aceleração | F12 |
| controle | políticas podem fixar volumes em uma camada | protege dados críticos | políticas rígidas podem desperdiçar camada rápida | F12 |

## 6. Recomendações por cenário

| Cenário | Recomendação principal | Condições | Alternativa | Papel |
|---|---|---|---|---|
| OLTP crítico | SAN FC ou iSCSI com dois caminhos/fabrics, storage redundante e métricas de latência de cauda | SGBD certificado, `fsync` confiável, multipath testado, capacidade sob falha | NAS empresarial com suporte explícito do SGBD e failover | online |
| SQL Server consolidado | SMB 3 em Scale-Out File Server/NAS compatível | contas e ACLs corretas, banda, multicanal e failover transparente | SAN em bloco | online |
| PostgreSQL em NAS | NFSv4.x com montagem `hard`, exportação síncrona e monitoração | testes de falha, persistência e recuperação | iSCSI/FC para expor bloco | online |
| pequena/média organização | NAS redundante quando simplicidade e compartilhamento dominam | carga medida e recuperação testada | iSCSI sobre Ethernet separada se bloco for exigido | online e backup rápido |
| analytics/data lake | object storage para objetos e NAS paralelo quando POSIX for necessário | engine ou conector compatível; cache e formato colunar | SAN para conjuntos menores de baixa latência | online/nearline |
| backup operacional | cópia rápida em disco/NAS mais cópia em object storage com retenção e proteção contra exclusão | restaurações testadas, credenciais separadas e cópia fora do domínio | fita automatizada | secundário/terciário |
| arquivo longo/air gap | fita removível ou cópia realmente offline; object storage imutável como camada adicional | catálogo, renovação de mídia e RTO compatível | armazenamento de objetos em classe fria | offline/terciário |

## 7. Casos reais documentados

| Caso | O que comprova | Limite da conclusão | Fontes |
|---|---|---|---|
| SQL Server 2012+ em SMB | um SGBD comercial suporta dados, logs, `tempdb`, backup e cluster em file share | suporte não torna qualquer NAS adequado; a Microsoft exige banda, permissões e redundância | F14 |
| PostgreSQL 18 em NFS | SGBD open source aceita diretório de dados em sistema de arquivos de rede | sem `hard` e exportação síncrona, falhas podem virar erro ou perda de durabilidade | F13 |
| SQL Server 2022+ e S3 | object storage é destino real de backup e restore por API | não equivale a colocar MDF/LDF como objetos; existem limites e multipart uploads órfãos em falhas | F15 |
| IBM Easy Tier | AST real move extensões quentes entre camadas de um pool | algoritmo e efeitos são específicos da implementação; cargas episódicas pedem controle | F12 |
| fita removida da biblioteca | camada terciária real pode oferecer air gap físico | recuperação é mais lenta e depende de catálogo, unidade compatível e testes | F18 |

