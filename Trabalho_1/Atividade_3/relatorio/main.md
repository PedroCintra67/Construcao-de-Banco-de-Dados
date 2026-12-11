# Arquiteturas de Armazenamento para Sistemas de Bancos de Dados

## NAS, SAN, Automated Storage Tiering e Armazenamento de Objetos

**Universidade Federal do Rio de Janeiro**  
**Instituto de Matemática — Departamento de Ciência da Computação**  
**Construção de Bancos de Dados**

Daniel Rebouças de Sousa Barros — DRE 123273542  
Hugo Leandro Antunes — DRE 123143543  
Jeson Wen Chen — DRE 123051893  
João Batista Brasil Junior — DRE 121091172  
Pedro Cintra Silveira — DRE 123419342

Professor: Milton Ramirez  
Setembro de 2026

> Este arquivo é a versão textual editável do relatório. A versão diagramada
> para entrega é `main.tex`, compilada como `main.pdf`.

## Resumo

Este trabalho compara Network Attached Storage (NAS) e Storage Area Network
(SAN) sob a perspectiva do núcleo de um sistema de bancos de dados. O eixo da
análise é a abstração entregue ao host: arquivo, bloco ou objeto. São explicados
SMB/CIFS, NFS e AFP; iSCSI, Fibre Channel com malha comutada (FC-SW), FCIP, iFCP
e FCoE; Automated Storage Tiering (AST); e armazenamento de objetos. A
comparação considera durabilidade, latência de cauda, vazão, disponibilidade,
segurança, administração, custo e recuperação. A recomendação prioriza bloco
redundante para cargas online muito sensíveis à latência, arquivo remoto quando
o SGBD documenta suporte e objetos ou fita para backup, retenção e arquivo.

**Palavras-chave:** NAS; SAN; SMB; NFS; iSCSI; Fibre Channel; AST; object
storage; banco de dados.

## 1. Introdução

O SGBD converte transações em leituras e escritas de páginas, dados, índices,
áreas temporárias e registros de log. Entre uma sincronização e a mídia não
volátil existem filesystem, driver, rede, switches, controladoras e caches.
Cada camada pode alterar latência, ordem, concorrência e reação a falhas.

O objetivo é explicar NAS e SAN, cobrir todos os protocolos pedidos e
recomendar armazenamento secundário (online) e terciário (backup, retenção e
arquivo). A pergunta central é: **em quais condições um SBD deve consumir
armazenamento por arquivo, bloco ou objeto?** Não há vencedor universal: a
escolha deve preservar a durabilidade do engine, cumprir RPO/RTO e operar de
forma aceitável também durante falhas.

## 2. Método e limitações

Foram priorizados o capítulo 16 de Elmasri e Navathe, definições da SNIA, RFCs
do IETF e documentação oficial de SGBDs e fabricantes. Cada tecnologia foi
avaliada por abstração, topologia,
protocolo, persistência, latência, vazão, disponibilidade, segurança,
escalabilidade, administração, custo e adequação a dados, logs, backup e
arquivo. As fontes F01–F20 estão integradas ao PDF e também catalogadas em
`pesquisa/fontes.md`.

Não houve benchmark próprio. IOPS, banda e latência só são comparáveis com
tamanho e distribuição das operações, leitura/escrita, fila, concorrência,
cache, mídia, distância e estado de falha. O relatório compara mecanismos e
condições, sem inventar números universais. A edição disponível de Elmasri e
Navathe foi consultada nas páginas 542 e 588–592.

### 2.1 Rastreabilidade das fontes

| IDs | Tipo | Uso principal |
|---|---|---|
| F01–F03 | SNIA | NAS, SAN e objetos |
| F04–F06 | Microsoft, RFC e Apple | SMB/CIFS, NFS e AFP |
| F07–F10 | RFCs e Cisco | iSCSI, FCIP, iFCP e FCoE |
| F11–F12 | SNIA e IBM | AST |
| F13–F16 | documentação de SGBDs | PostgreSQL/NFS e WAL; SQL Server/SMB e S3 |
| F17–F18 | CISA e IBM | ransomware, retenção e fita |
| F19 | vídeo SNIA | material audiovisual |
| F20 | Elmasri e Navathe | fundamentos, arquiteturas e exemplos reais |

## 3. Fundamentos de armazenamento para SBD

### 3.1 Caminho de I/O e durabilidade

Em write-ahead logging, o log precisa atingir o ponto de durabilidade antes do
commit. Um cache volátil que confirma prematuramente a escrita pode quebrar o
contrato mesmo em uma rede rápida.

```text
Aplicação -> transação -> buffer manager -> arquivo/volume
          -> protocolo/rede -> controladora/cache -> mídia
```

Para OLTP, pesa a latência de cauda de pequenas escritas síncronas. Para scans,
backup e análise, pesa mais a vazão. Disponibilidade também deve ser medida sob
falha, não somente no estado normal.

### 3.2 Arquivo, bloco e objeto

| Aspecto | Arquivo/NAS | Bloco/SAN | Objeto |
|---|---|---|---|
| Identificação | caminho e nome | bloco em uma LUN | chave/identificador |
| Filesystem | servidor NAS | host | não exposto como filesystem comum |
| Operação | abrir, ler, escrever, bloquear | ler/escrever blocos | PUT, GET, DELETE |
| Compartilhamento | mediado por SMB/NFS | requer coordenação | por API e políticas |
| Uso no SBD | dados suportados e backup | dados, índices e logs | backup, arquivo, data lake |
| Risco | semântica remota/cache | acesso concorrente indevido | confundir API com POSIX/bloco |

Armazenamento secundário é a camada online usada pelo engine. Terciário recebe
cópias, histórico ou dados frios e pode aceitar recuperação mais lenta. Um
snapshot no mesmo equipamento melhora RTO, mas não substitui backup independente.

## 4. Network Attached Storage

### 4.1 Funcionamento

O cliente monta um export NFS ou acessa um compartilhamento SMB. O NAS resolve
namespace, permissões, locking, cache e disposição física.

```text
SGBD -> chamadas de arquivo -> SMB/NFS -> Ethernet/IP
     -> serviço NAS -> filesystem do NAS -> discos/flash
```

O projeto precisa confirmar flush, ordenação, renomeação atômica, locks,
retomada de sessão e failover. A disponibilidade do compartilhamento não prova
que escritas reconhecidas sobreviverão a uma falha elétrica.

### 4.2 SMB/CIFS

SMB é o protocolo cliente-servidor para arquivos, diretórios e locks. CIFS é
historicamente associado ao SMB1 e não deve nomear indistintamente SMB 2/3.
Versões modernas podem oferecer conexões persistentes, multicanal, criptografia
e melhorias de failover, conforme cliente, servidor e configuração.

O SQL Server documenta dados, logs, `tempdb` e backup em SMB desde o SQL Server
2012, sob requisitos específicos. Isso prova suporte condicionado, não que
qualquer compartilhamento seja adequado.

### 4.3 NFS

NFSv4.1 utiliza RPC/XDR, sessões e segurança negociada e pode incluir pNFS. O
PostgreSQL admite seu diretório de dados em NFS, mas exige montagem `hard` e
persistência síncrona adequada no servidor. Uma montagem `soft` pode converter
interrupção transitória em erro de I/O e ameaçar arquivos ativos.

### 4.4 AFP

AFP teve importância no ecossistema Apple, mas a orientação atual da Apple para
compartilhamento é SMB. Deve ser tratado como legado para ambientes antigos e
migração, não como escolha padrão de backend para SBD.

### 4.5 Avaliação

| Critério | Benefício | Limitação/controle |
|---|---|---|
| Administração | namespace centralizado | dependência do cluster NAS |
| Compartilhamento | recurso nativo | somente com suporte do SGBD |
| Escala | expansão em soluções adequadas | metadata e rede podem limitar |
| Disponibilidade | failover transparente possível | testar locks e escritas no failover |
| Segurança | ACL, autenticação, criptografia | credencial comprometida amplia alcance |
| Custo | pode aproveitar Ethernet | TCO inclui suporte, backup e operação |

## 5. Storage Area Network

### 5.1 Arquitetura e FC-SW

SAN conecta hosts, switches e arrays e apresenta blocos/LUNs como dispositivos
locais. O host mantém volumes e filesystem. WWNs identificam portas e nós;
zoning restringe comunicação; LUN masking restringe unidades; multipath mantém
caminhos redundantes.

```text
SGBD -> filesystem/volume -> initiator/HBA -> dois fabrics
     -> duas controladoras -> LUN -> discos/flash
```

SAN não é sinônimo de Fibre Channel: FC, iSCSI e FCoE podem entregar bloco.

### 5.2 iSCSI

iSCSI transporta SCSI sobre TCP. Um initiator abre sessão com um target e
acessa LUNs. Ele aproveita Ethernet e roteamento IP, mas exige redes ou VLANs
adequadas, múltiplos caminhos, MTU consistente, controle de congestionamento,
autenticação e proteção. Retransmissões TCP preservam os dados, mas elevam a
latência de cauda.

### 5.3 Fibre Channel

Fibre Channel usa fabric especializado, HBAs e controle de fluxo. Oferece
isolamento e multipath maduro; cobra custo, especialização e disciplina de
compatibilidade, zoning e masking. FC-SW é a topologia comutada.

### 5.4 FCIP, iFCP e FCoE

- **FCIP:** encapsula quadros FC em TCP/IP para conectar ilhas FC; distância
  adiciona latência e exige túneis e gateways protegidos.
- **iFCP:** transporta protocolos FC-4 por gateways IP, terminando/traduzindo
  funções e desacoplando fabrics. Não é sinônimo de FCIP.
- **FCoE:** encapsula FC diretamente em Ethernet, sem TCP. Exige Ethernet sem
  perdas/Data Center Bridging e não é roteável como iSCSI.

| Tecnologia | Transporte | Finalidade | Cuidado principal |
|---|---|---|---|
| FC-SW | fabric FC | bloco na malha | custo e especialização |
| iSCSI | SCSI/TCP/IP | bloco em IP | congestionamento e segurança |
| FCIP | FC/TCP/IP | unir ilhas FC | latência e túneis |
| iFCP | FC-4/gateway IP | unir regiões | estado dos gateways |
| FCoE | FC/Ethernet | convergência | Ethernet sem perdas |

SAN dá controle de filesystem e filas ao host, mas não garante desempenho por
si só. Caminho único continua frágil e mídia lenta não se torna rápida por estar
em uma SAN.

## 6. Automated Storage Tiering

AST move dados entre camadas conforme políticas. O controlador mede acessos,
classifica regiões quentes/frias, planeja promoções/rebaixamentos, move dados e
mede novamente.

```text
telemetria -> classificação -> política -> migração -> nova medição
flash <-> camada intermediária <-> capacidade
```

O benefício é reservar mídia cara às regiões ativas. Os riscos são consumo de
banda durante a migração, reação tardia, cargas sazonais e instabilidade. Para
SBD, convém reservar desempenho, limitar janelas e taxas, observar latência no
engine e fixar logs ou cargas previsíveis quando necessário. AST não substitui
backup, replicação ou planejamento de capacidade.

## 7. Armazenamento baseado em objetos

Objetos têm chave, conteúdo e metadados e são manipulados por APIs, normalmente
HTTP/S3. Não há namespace POSIX obrigatório nem escrita arbitrária de setores.
O modelo favorece backups, WAL arquivado, exportações analíticas e dados frios.

Escala horizontal, ciclo de vida, versionamento e retenção imutável podem
fortalecer proteção. O custo inclui requisições, recuperação, saída de dados e
tempo de reidratação. SQL Server 2022+ documenta backup/restore em endpoints S3;
isso não autoriza hospedar MDF/LDF como objetos. No PostgreSQL, base backup e
WAL contínuo permitem PITR e podem ser enviados a buckets por ferramentas.

| Uso coerente | Não presumir sem suporte explícito |
|---|---|
| backup/restore por API | bucket montado para dados ativos |
| WAL/logs arquivados | pequenas escritas dentro do objeto |
| data lake | locking/renomeação POSIX |
| retenção e arquivo | RTO curto sem cópia rápida |

## 8. Comparação sistemática

| Critério | NAS | SAN | Objetos |
|---|---|---|---|
| Interface | arquivo | bloco/LUN | API/chave |
| Dados online | se suportado e validado | encaixe natural | engine projetada para API |
| Logs online | persistência/baixa cauda | encaixe natural | em geral inadequado |
| Compartilhamento | nativo | exige coordenação | por API |
| Segurança | ACL/identidade | zoning/masking/rede | IAM/políticas |
| Operação | arquivos centralizados | volumes/fabric/multipath | buckets/ciclo de vida/custos |
| Melhor uso terciário | backup rápido | staging | backup, arquivo e data lake |

Commits observam latência durável; scans e backup observam vazão; consolidação
observa justiça entre workloads. Testes devem incluir perda de caminho, switch,
controladora ou nó, reinício durante escrita, reconstrução, lotação e restore.

Snapshots no mesmo domínio administrativo não bastam contra ransomware. Uma
cópia independente ou imutável e restaurações regulares são necessárias. Fita
removida pode fornecer isolamento físico, aceitando RTO maior.

## 9. Aplicação aos componentes do engine

| Componente | Necessidade | Opções | Cuidado |
|---|---|---|---|
| Log/WAL | escrita ordenada e durável | SAN; NAS suportado | latência de cauda |
| Dados/índices | aleatório e capacidade | SAN; NAS certificado | filas e failover |
| Temporários | atividade alta, recriáveis | local/SAN; SMB suportado | isolar contenção |
| Réplicas | disponibilidade | arquivo ou bloco | réplica não é backup |
| Snapshots | recuperação rápida | array/NAS | consistência/domínio de falha |
| Backup | vazão e RTO | NAS, staging, objetos | restore testado |
| Arquivo | retenção e isolamento | objetos/fita | reidratação e integridade |

Separar volumes só reduz interferência se não convergirem ao mesmo gargalo.
AST pode acomodar regiões frias, mas não deve comprometer o caminho de commit.

## 10. Casos reais e material audiovisual

1. **SQL Server/SMB:** a Microsoft documenta dados, logs, `tempdb` e backup em
   SMB. A conclusão depende de versão, permissões, disponibilidade e desempenho.
2. **PostgreSQL/NFS:** suporte com montagem `hard` e persistência síncrona do
   servidor; o caso evidencia a importância da semântica.
3. **SQL Server/S3:** `BACKUP TO URL` e `RESTORE FROM URL` demonstram object
   storage como destino de backup, não como local direto de dados ativos.
4. **Adoções publicadas:** Elmasri e Navathe registram Facebook, Spotify e
   Dropbox como usuários de armazenamento de objetos no contexto da edição de
   2016; são exemplos de implantação, não apenas funcionalidades documentadas.
5. **Vídeo SNIA:** *What is Object Storage* compara chave, arquivo e bloco e
   serve de apoio audiovisual, sujeito à verificação do link antes da aula.

## 11. Recomendação geral

| Cenário | Primeira opção | Pré-condição | Alternativa/risco | Nível |
|---|---|---|---|---|
| OLTP crítico | SAN FC/iSCSI | multipath, cache protegido | NAS certificado | secundário |
| Porte médio | iSCSI ou NAS | Ethernet redundante/QoS | bloco local replicado | secundário |
| SQL Server consolidado | SMB 3 empresarial | ACL, banda, failover | SAN | secundário |
| PostgreSQL em NAS | NFSv4.x | `hard`, sync, teste | iSCSI/SAN | secundário |
| Backup operacional | NAS ou objeto | restore e cópia independente | fita/imutabilidade | terciário |
| Arquivo longo | objeto/fita | retenção e checksum | cache em NAS | terciário |

Para secundário, SAN é a primeira opção quando bloco, previsibilidade e
multipath justificam a operação; NAS é válido com suporte explícito e
durabilidade demonstrada. Para terciário, recomenda-se combinar uma cópia de
recuperação rápida com objeto imutável ou fita. Nenhuma cópia é considerada
pronta antes de um restore testado.

O procedimento de decisão pergunta: interface suportada? latência de cauda?
RPO/RTO? domínios de falha? equipe operadora? proteção/restauração? desempenho
normal e degradado medido? Sem resposta, há apenas uma candidata, não uma
recomendação.

## 12. Conclusão

NAS entrega arquivos; SAN entrega blocos; objetos entregam itens por chave/API.
SMB, NFS, iSCSI, FC, FCIP, iFCP e FCoE resolvem problemas diferentes. AFP é
legado. AST movimenta regiões entre camadas e precisa de limites e observação.

SAN permanece forte para dados e logs online sensíveis à latência. NAS atende
quando o SGBD suporta arquivo remoto e a configuração preserva durabilidade.
Objetos e fita completam backup, retenção e arquivo. A escolha correta cumpre a
semântica do engine, RPO/RTO, segurança e operação sob falha comprovada.

## 13. Autoria, IA e Post-Mortem

O Codex apoiou organização, pesquisa, redação, expansão técnica e geração dos
artefatos. Os prompts integrais estão em `prompts_ia/prompts_usuario.md`; os
prompts-chave, a autoria e as correções humanas também constam no PDF.

### 13.1 Divisão equilibrada de responsabilidades

| Integrante | Frente e entregáveis | Decisão e justificativa |
|---|---|---|
| Daniel Rebouças de Sousa Barros | Método, caminho de I/O, arquivo/bloco/objeto e SMB/CIFS; seções 2–4.2 e slides 2–5. | Usar a abstração entregue ao host como eixo para não confundir arquitetura, protocolo e mídia; separar SMB moderno de CIFS/SMB1. |
| Hugo Leandro Antunes | NFS, AFP, avaliação de NAS e casos PostgreSQL/SQL Server; seções 4.3–4.5 e slide 6. | Condicionar NAS à semântica documentada, pois a sigla não garante durabilidade ou failover. |
| Jeson Wen Chen | SAN, LUNs, FC-SW, iSCSI e multipath; seções 5.1–5.3 e slides 7–8. | Priorizar redundância fim a fim e testes degradados, pois caminhos podem compartilhar o mesmo domínio de falha. |
| João Batista Brasil Junior | FCIP, iFCP, FCoE e AST; seções 5.4–6 e slides 9–10. | Separar tecnologias por camada/finalidade e tratar AST como política com custo de migração. |
| Pedro Cintra Silveira | Objetos, secundário/terciário, recomendação, referências, Post-Mortem e integração; seções 7–11 e slides 11–18. | Limitar objetos a usos suportados e decidir por interface, RPO/RTO e restauração testada. |

### 13.2 Prompts-chave incorporados ao PDF

| ID/data | Prompt-chave | Resultado incorporado |
|---|---|---|
| P01 / antes de 08/09 | Planejar o trabalho em pesquisa, desenvolvimento, slides e PDF. | Proposta, plano, roadmap e entregáveis. |
| P04 / 08/09 | Implementar o trabalho a partir da proposta. | Primeira versão integrada. |
| P08 / 09/09 | Auditar todos os documentos e atualizar relatório e slides. | Checklist e sincronização dos produtos. |
| P09 / 09/09 | Guardar os prompts usados para IA. | Histórico cronológico e seleção incorporada ao PDF. |
| P19 / 10/09 | Extrair o padrão do Trabalho 1, desenvolver cada tópico, revisar e registrar o prompt. | Formatação, conteúdo e processo de revisão. |
| P39 / 10/09 | Atualizar os slides de forma didática e coerente com o relatório. | Apresentação de 18 slides. |
| P41 / 11/09 | Integrar fontes e prompts-chave ao PDF e dividir igualmente o Post-Mortem. | Rastreabilidade F01–F20 e tabelas nominais. |

### 13.3 Erros da IA e correções humanas

| Erro ou risco | Correção | Responsável |
|---|---|---|
| SMB/CIFS tratados como equivalentes atuais | CIFS delimitado como denominação histórica ligada ao SMB1. | Daniel |
| Rejeição genérica de NFS | Incluídos `hard`, exportação síncrona e testes de interrupção. | Hugo |
| SAN tratada como sinônimo de FC | Arquitetura separada dos transportes FC, iSCSI e FCoE. | Jeson |
| FCIP/iFCP/FCoE agrupados e AST apresentado como ganho automático | Separação por camada e inclusão dos riscos da migração AST. | João |
| Objetos sugeridos para dados ativos e recomendações universais | Limitação a APIs suportadas e decisão condicionada a RPO/RTO e restore. | Pedro |

Não houve benchmark próprio; portanto, não foram publicados números universais
de IOPS, latência ou custo. A principal lição foi separar respostas de IA das
fontes que efetivamente sustentam cada afirmação.

## Referências

As referências completas e URLs estão no próprio PDF, em `relatorio/ref.bib` e
em `pesquisa/fontes.md` (F01–F20), incluindo Elmasri e Navathe, SNIA, RFCs do
IETF, Microsoft, Apple, PostgreSQL, IBM, Cisco e CISA.
