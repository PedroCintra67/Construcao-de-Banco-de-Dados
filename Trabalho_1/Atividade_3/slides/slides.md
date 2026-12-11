---
theme: academic
title: NAS, SAN e armazenamento para SBD
info: |
  Trabalho 3 - Construção de Bancos de Dados (UFRJ)
mdc: true
layout: cover
coverDate: ''
fonts:
  sans: 'Lato'
  serif: 'EB Garamond'
  mono: 'Fira Code'
  weights: '300,400,700'
  provider: 'none'
---

<style>
.slidev-layout.cover h1 { font-size: 2.65rem; line-height: 1.12; }
.slidev-layout.cover h1 + p { margin-top: 0.5rem !important; }
</style>

# Arquiteturas de armazenamento para SBD

NAS, SAN, Automated Storage Tiering e armazenamento de objetos

<div class="pt-6 text-sm leading-snug">

Daniel Rebouças de Sousa Barros - DRE 123273542<br />
Hugo Leandro Antunes - DRE 123143543<br />
Jeson Wen Chen - DRE 123051893<br />
João Batista Brasil Junior - DRE 121091172<br />
Pedro Cintra Silveira - DRE 123419342

</div>

<div class="pt-3 text-xs opacity-60 leading-snug">

Universidade Federal do Rio de Janeiro - Construção de Bancos de Dados<br />
Prof. Milton Ramirez - Setembro de 2026

</div>

<!-- Abrir com a pergunta: qual contrato de armazenamento o database engine realmente recebe? -->

---
layout: default
---

# O caminho de uma escrita durável

```mermaid {scale: 0.60}
flowchart LR
  A[Aplicação] --> B[Transação]
  B --> C[Buffer manager]
  C --> D[Arquivo ou volume]
  D --> E[Protocolo e rede]
  E --> F[Cache protegido]
  F --> G[Mídia]
```

<div class="takeaway">
O commit só é seguro quando a confirmação corresponde ao ponto de durabilidade exigido pelo SGBD.
</div>

<div class="three-cols compact mt-6">
<div><b>OLTP</b><br />Latência de cauda das escritas síncronas</div>
<div><b>Scans e backup</b><br />Vazão sustentada</div>
<div><b>Consolidação</b><br />Isolamento entre cargas</div>
</div>

<div class="source">Síntese do relatório, seção 3</div>

<!-- Explicar write-ahead logging e por que cache volátil pode invalidar um commit. -->

---
layout: default
---

# Arquivo, bloco e objeto

| Interface | O host recebe | Quem controla o filesystem | Uso frequente no SBD |
|---|---|---|---|
| **NAS** | arquivos e diretórios | servidor NAS | dados suportados, compartilhamento e backup |
| **SAN** | blocos em uma LUN | host do SBD | dados, índices e logs online |
| **Objetos** | chave, conteúdo e metadados | serviço de objetos | backup, arquivo e data lake |

```mermaid {scale: 0.65}
flowchart LR
  E[Database engine] --> O[Sistema operacional]
  O --> N[NAS<br/>arquivo]
  O --> S[SAN<br/>bloco]
  E --> X[API<br/>objeto]
```

<div class="takeaway small">A interface determina as operações disponíveis, o responsável pelo namespace e os modos de falha.</div>

<div class="source">Fontes: SNIA F01, F02 e F03</div>

<!-- NAS e SAN são arquiteturas, não tipos de disco. -->

---
layout: default
---

# Network Attached Storage

<div class="source">Fonte: SNIA F01</div>

```mermaid {scale: 0.61}
flowchart LR
  A[Database engine] --> B[Cliente SMB ou NFS]
  B --> C[Ethernet e IP]
  C --> D[Serviço NAS]
  D --> E[Filesystem e cache]
  E --> F[Discos ou flash]
```

<div class="two-cols mt-8">
<div>

## O servidor NAS controla

- namespace e permissões
- locks e cache
- disposição dos dados

</div>
<div>

## O SGBD precisa confirmar

- ordem e flush das escritas
- retomada de sessão e locks
- comportamento durante failover

</div>
</div>

<!-- Disponibilidade do share não prova durabilidade das escritas já reconhecidas. -->

---
layout: default
---

# Protocolos de arquivo

| Protocolo | Característica | Uso | Cuidado para SBD |
|---|---|---|---|
| **SMB 2/3** | sessões, locks e recursos modernos de disponibilidade | Windows e ambientes heterogêneos | versão, identidade, ACL, banda e failover |
| **CIFS / SMB1** | denominação histórica | compatibilidade legada | não representa SMB moderno e não é padrão novo |
| **NFSv4.1** | RPC/XDR, sessões e segurança negociada | Unix/Linux e NAS empresarial | montagem `hard`, locking e persistência do servidor |
| **AFP** | protocolo histórico da Apple | migração de ambientes antigos | Apple atual orienta SMB |

<div class="takeaway small">O nome do protocolo não basta. Versão, opções de montagem e persistência alteram o resultado.</div>

<div class="source">Fontes: Microsoft F04 e F14, RFC 8881 F05, Apple F06, PostgreSQL F13</div>

<!-- Destacar a diferença entre CIFS/SMB1 e SMB 2/3. -->

---
layout: default
---

# NAS em bancos reais

<div class="two-cols evidence">
<div>
<h2>SQL Server em SMB 3</h2>
<p><b>Uso:</b> dados, logs, <code>tempdb</code> e backup em um share SMB.</p>
<p><b>Condições:</b> conta de serviço, ACL, banda, multicanal e failover.</p>
<p><b>Evidência:</b> suporte oficial desde o SQL Server 2012.</p>
</div>
<div>
<h2>PostgreSQL em NFS</h2>
<p><b>Uso:</b> diretório <code>PGDATA</code> em armazenamento NFS.</p>
<p><b>Condições:</b> montagem <code>hard</code> e persistência correta de <code>fsync</code>.</p>
<p><b>Evidência:</b> orientação oficial do PostgreSQL 18.</p>
</div>
</div>

<div class="takeaway small">Suporte documentado demonstra viabilidade. O desempenho continua dependente da implementação e dos testes.</div>

<div class="source">Fontes: Microsoft F14 e PostgreSQL F13</div>

<!-- Contrapor suporte real à afirmação simplista de que banco nunca pode usar NAS. -->

---
layout: default
---

# Storage Area Network

```mermaid {scale: 0.72}
flowchart LR
  H[Host<br/>HBA ou NIC] --> A[Fabric A]
  H --> B[Fabric B]
  A --> C[Controladora A]
  B --> D[Controladora B]
  C --> L[LUN e cache protegido]
  D --> L
```

<div class="three-cols compact mt-6">
<div><b>Zoning</b><br />Limita a comunicação entre portas</div>
<div><b>LUN masking</b><br />Limita as unidades visíveis ao host</div>
<div><b>Multipath</b><br />Seleciona e recupera caminhos</div>
</div>

<div class="takeaway small">Dois cabos no mesmo switch ou na mesma controladora continuam no mesmo domínio de falha.</div>

<div class="citation-inline">Fonte: SNIA F02</div>

<!-- SAN é a rede. Fibre Channel e iSCSI são formas de transportar bloco. -->

---
layout: default
---

# iSCSI e Fibre Channel

| Aspecto | iSCSI | Fibre Channel / FC-SW |
|---|---|---|
| Transporte | SCSI sobre TCP/IP | quadros FC em fabric próprio |
| Adaptador | NIC ou offload compatível | HBA Fibre Channel |
| Ponto forte | aproveita competências Ethernet/IP | isolamento e multipath maduro |
| Projeto | VLAN/rede, QoS, CHAP e capacidade | zoning, WWNs, masking e compatibilidade |
| Falha típica | retransmissão eleva latência de cauda | caminho ou fabric único interrompe acesso |

<div class="two-cols compact mt-6">
<div><b>iSCSI</b><br />TCP preserva entrega, mas congestionamento pode provocar timeouts.</div>
<div><b>FC</b><br />Fabric especializado não remove filas e gargalos no array.</div>
</div>

<div class="source">Fontes: RFC 7143 F07 e SNIA F02</div>

<!-- Comparar operação e domínio de falha sem declarar vencedor universal. -->

---
layout: default
---

# Extensões e convergência de Fibre Channel

| Tecnologia | Como transporta | Problema que resolve | Limitação central |
|---|---|---|---|
| **FCIP** | quadros FC dentro de TCP/IP | conecta ilhas FC por redes IP/WAN | distância, túnel e latência |
| **iFCP** | protocolos FC-4 por gateways IP | conecta regiões e desacopla fabrics | estado e compatibilidade do gateway |
| **FCoE** | quadros FC diretamente em Ethernet | converge LAN e SAN no data center | exige Ethernet sem perdas e não usa TCP |

```mermaid {scale: 0.60}
flowchart LR
  A[Ilha FC] -->|FCIP sobre TCP/IP| B[Ilha FC]
  C[Região FC] -->|iFCP via gateway| D[Região FC]
  E[Servidor] -->|FCoE sobre Ethernet| F[Fabric convergente]
```

<div class="takeaway small">FCIP, iFCP e FCoE têm camadas, alcance e funções diferentes.</div>

<div class="source">Fontes: RFC 3821 F08, RFC 4172 F09 e Cisco F10</div>

<!-- Explicar por que FCIP não é FCoE e por que iFCP não apenas encapsula a malha inteira. -->

---
layout: default
---

# Automated Storage Tiering

<div class="source">Fontes: SNIA F11 e IBM Easy Tier F12</div>

```mermaid {scale: 0.57}
flowchart LR
  A[1. Medir<br/>IOPS e banda] --> B[2. Classificar<br/>regiões]
  B --> C[3. Aplicar<br/>política]
  C --> D[4. Migrar<br/>quente ou frio]
  D --> E[5. Verificar<br/>latência no SBD]
  E --> A
```

<div class="two-cols mt-7">
<div>

## Benefício

Mídia rápida recebe somente as extensões mais ativas, sem mover o volume inteiro.

</div>
<div>

## Controles

- limitar horário e taxa de migração
- reservar desempenho para o SBD
- fixar logs e cargas previsíveis quando necessário

</div>
</div>

<div class="takeaway small">Carga sazonal pode parecer fria até o momento crítico. AST precisa de observação no próprio SGBD.</div>

<!-- AST otimiza localização física. Não substitui backup, índices ou planejamento de capacidade. -->

---
layout: default
---

# Armazenamento baseado em objetos

```mermaid {scale: 0.54}
flowchart LR
  A[Aplicação ou ferramenta] -->|PUT, GET, DELETE| B[API S3 ou equivalente]
  B --> C[Chave do objeto]
  C --> D[Conteúdo e metadados]
  D --> E[Política de retenção e ciclo de vida]
```

| Uso coerente | Não presumir sem suporte explícito |
|---|---|
| backup e restauração por API | arquivos ativos montados como filesystem |
| WAL ou logs arquivados | pequenas escritas no interior do objeto |
| data lake e exportações | locking e renomeação com semântica POSIX |
| retenção, versionamento e arquivo | RTO curto sem cópia de recuperação rápida |

<div class="source">Fontes: SNIA F03, Microsoft F15 e PostgreSQL F16</div>

<!-- SQL Server 2022+ suporta backup em S3. Isso não significa colocar MDF/LDF diretamente no bucket. -->

---
layout: default
---

# Componentes do database engine

| Componente | Necessidade dominante | Opções coerentes | Principal verificação |
|---|---|---|---|
| **Log/WAL ativo** | escrita pequena, ordenada e durável | SAN ou NAS suportado | latência de cauda e cache protegido |
| **Dados e índices** | acesso aleatório e capacidade | SAN ou NAS certificado | filas, cache e failover |
| **Temporários** | alta atividade, dados recriáveis | local, SAN ou SMB suportado | contenção com dados e log |
| **Snapshots** | recuperação operacional rápida | integração do array ou NAS | consistência e domínio de falha |
| **Backup e arquivo** | vazão, retenção e RTO | NAS, objeto ou fita | catálogo e restauração testada |

<div class="takeaway small">Separar volumes só reduz interferência quando eles não convergem ao mesmo gargalo físico.</div>

<div class="source">Síntese do relatório, seção 9</div>

---
layout: default
---

# Armazenamento secundário e terciário

```mermaid {scale: 0.65}
flowchart LR
  A[Dados e logs online<br/>SAN ou NAS suportado] --> B[Backup recente<br/>disco ou NAS]
  B --> C[Objeto imutável<br/>retenção e escala]
  C --> D[Fita removida<br/>isolamento físico]
```

| Camada | Objetivo | Métrica dominante |
|---|---|---|
| Secundária | atender o engine durante a operação | latência, vazão e disponibilidade |
| Backup rápido | reduzir o tempo inicial de recuperação | RTO e capacidade de restauração |
| Terciária | retenção, independência e arquivo | RPO, integridade, custo e reidratação |

<div class="takeaway small">Snapshot, réplica e backup resolvem riscos diferentes. Uma cópia só está pronta depois de um restore.</div>

<div class="source">Fontes: CISA F17 e IBM F18</div>

<!-- Explicar que réplica aumenta disponibilidade e backup permite voltar a um estado anterior. -->

---
layout: default
---

# Casos reais e material audiovisual

<div class="four-cols compact cases">
<div><b>SQL Server 2012+</b><br />Dados ativos em SMB com requisitos explícitos.</div>
<div><b>PostgreSQL 18</b><br />PGDATA em NFS com `hard` e persistência correta.</div>
<div><b>SQL Server 2022+</b><br />Backup e restore em endpoint compatível com S3.</div>
<div><b>Facebook, Spotify e Dropbox</b><br />Adoções de objetos registradas por Elmasri e Navathe.</div>
</div>

<div class="video-band mt-10">

## Vídeo recomendado

**SNIA: What is Object Storage**, com Alex McDonald  
O vídeo diferencia chave de objeto, nome de arquivo e número de bloco.

</div>

<div class="takeaway small">Casos oficiais demonstram suporte e mecanismo. Eles não garantem o mesmo desempenho em qualquer infraestrutura.</div>

<div class="citation-inline">Fontes: F13 a F16, vídeo SNIA F19 e Elmasri/Navathe F20</div>

---
layout: default
---

# Comparação orientada ao SBD

| Critério | NAS | SAN | Objetos |
|---|---|---|---|
| Interface | arquivo remoto | bloco e LUN | API e chave |
| Controle | filesystem no servidor | volumes no host | buckets e políticas |
| Dados online | quando o SGBD oferece suporte | encaixe natural | engine preparada para API |
| Compartilhamento | nativo por protocolo | requer coordenação | concorrência por API |
| Segurança | identidade, ACL e criptografia | zoning, masking e isolamento | IAM, chaves e retenção |
| Melhor uso terciário | backup de recuperação rápida | staging em bloco | backup, arquivo e data lake |

<div class="takeaway small">Desempenho depende da carga, mídia, cache, rede, redundância e estado de falha.</div>

<div class="source">Síntese a partir de F01, F02, F03, F13, F14 e F15</div>

---
layout: default
---

# Recomendação por cenário

| Cenário | Primeira opção | Condições que decidem | Alternativa aceitável |
|---|---|---|---|
| **OLTP crítico** | SAN FC ou iSCSI | multipath, cache protegido e carga degradada | NAS empresarial certificado |
| **Porte médio** | iSCSI ou NAS | Ethernet redundante, QoS e suporte | bloco local replicado |
| **SQL Server consolidado** | SMB 3 empresarial | ACL, banda, multicanal e failover | SAN |
| **PostgreSQL em NAS** | NFSv4.x | `hard`, persistência e teste de falha | iSCSI ou FC |
| **Backup e arquivo** | objeto e/ou fita | retenção, catálogo, RPO/RTO e restore | NAS de recuperação rápida |

<div class="source">Recomendação do grupo, com premissas detalhadas no relatório</div>

<!-- A primeira opção não dispensa medir a carga nem testar o caminho degradado. -->

---
layout: default
---

# Testes, segurança e uso de IA

<div class="two-cols">
<div>

## Antes da produção

- perder um caminho, switch, controladora ou nó
- reiniciar durante escrita e sob reconstrução
- medir carga normal e degradada
- restaurar o backup integral e pontual

</div>
<div>

## Revisões da pesquisa

- SMB moderno separado de CIFS/SMB1
- SAN separada de Fibre Channel
- NFS avaliado pelas condições documentadas
- objetos limitados aos usos suportados
- AST apresentado com riscos e controles

</div>
</div>

<div class="takeaway small">A IA apoiou pesquisa e redação. RFCs, SNIA e documentação oficial sustentam as conclusões.</div>

<div class="source">Prompts e correções: pasta prompts_ia e seção Post-Mortem do relatório</div>

---
layout: end
---

# Conclusão

## A decisão começa pelo contrato exigido pelo database engine

- SAN atende naturalmente dados e logs em bloco com caminhos redundantes.
- NAS atende dados ativos quando SMB ou NFS preservam durabilidade e failover.
- Objetos e fita fortalecem backup, retenção e arquivo.
- AST distribui regiões entre camadas sob política e observação.

<div class="debate mt-8">
Pergunta para o debate: qual falha a arquitetura continua capaz de suportar?
</div>

<div class="pt-5 text-xs opacity-60">
Relatório, referências, prompts e Post-Mortem disponíveis no projeto.
</div>

<!-- Encerrar relacionando a resposta a RPO, RTO, latência de cauda e restore testado. -->
