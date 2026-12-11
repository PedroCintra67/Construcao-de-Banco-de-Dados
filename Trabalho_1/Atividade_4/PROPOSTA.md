# Proposta do Trabalho 4 — Construção de Bancos de Dados

> Transcrição do enunciado postado no AVA@UFRJ.
> Serve como fonte de verdade sobre **o que precisa ser produzido**.
> Regras de execução e ordem de trabalho: ver [ROADMAP.md](ROADMAP.md).

## Dinâmica da tarefa

- Serve como **nota de avaliação**.
- Até **dois grupos** apresentarão seus resultados. Os grupos escolhidos serão
  anunciados pelo professor **até 13 de setembro de 2026**.
- A apresentação ocorre em **14 de setembro de 2026**, a menos de fato
  relevante: exposição de slides seguida de perguntas abertas aos presentes.
- Em seguida, os grupos **debatem entre si**, mediado pelo professor.
- A discussão pode ser estendida no **Fórum do AVA@UFRJ**. Participação pode
  render **pontos extras** na média final.
- O uso de assistentes de IA generativa é **permitido e encorajado**.

---

## Objeto do estudo — Cloud Computing & Cloud Storages

Realizar um estudo sobre **um** dentre os principais provedores de nuvem do
mercado (*Cloud Provider*): AWS, Azure, Google Cloud ou Oracle Cloud.

> **Tema deste grupo: AZURE** (grupos 4 e 5).
> Dois grupos têm o mesmo provedor — logo, o debate é contra um grupo que
> estudou exatamente o mesmo material. Ver [ROADMAP.md](ROADMAP.md), Etapa 7.

### Roteiro sugerido

1. Conceito de *Cloud Computing* e definição de *Cloud Storage*.
2. Modelos de serviço: **IaaS, PaaS, SaaS, DBaaS, DWaaS**.
3. Definição dos tipos de nuvem: **pública, privada, híbrida**.
4. Discussão sobre as características: **acessibilidade, disponibilidade,
   latência, escalabilidade, confiabilidade, segurança, custo** etc.
5. Sendo a escolha a **AWS** (grupos 3 e 7), mencionar:
   - Computação: EC2
   - Armazenamento: S3 (objetos), EBS, Glacier
   - Banco de dados: RDS (DBaaS para MySQL, PostgreSQL, Oracle, SQL Server),
     Aurora, DynamoDB, Redshift (DWaaS)
6. **Sendo a escolha a Azure (grupos 4 e 5), mencionar:**
   - **Computação:** Azure Virtual Machines
   - **Armazenamento:** Azure Blob Storage, Disk, File Storage
   - **Banco de dados:** Azure SQL Database (DBaaS), Cosmos DB, PostgreSQL,
     MySQL, Azure Synapse Analytics (DWaaS)
7. Sendo a escolha a **Google Cloud Platform (GCP)** (grupos 1 e 2), mencionar:
   - Computação: Compute Engine
   - Armazenamento: Cloud Storage, Persistent Disk
   - Banco de dados: Cloud SQL (DBaaS), Firestore, Bigtable, BigQuery (DWaaS)
8. Sendo a escolha a **Oracle Cloud Infrastructure (OCI)** (grupo 6), mencionar:
   - Computação: Compute
   - Armazenamento: Object Storage, Block Volumes
   - Banco de dados: Oracle Autonomous DB (DBaaS), MySQL HeatWave,
     Oracle Analytics Cloud (DWaaS)
9. **Qual o custo, vantagens e desvantagens para armazenar e processar uma base
   de dados de 3,5 PetaBytes?**

---

## Bibliografia indicada pelo enunciado

### Fora da lista da disciplina

| Fonte | Observação |
|---|---|
| T. Erl, R. Puttini, Z. Mahmood — *Cloud Computing: Concepts, Technology & Architecture* | Destaque do professor; visão completa do tema |
| Huawei Technologies — *Cloud Computing Technology* (2023) | Livro **open access** |
| B. Oliveira, M. Carvalho — *Guia da Computação em Nuvem* | Introdutório, em português: https://archive.org/details/guia-da-computacao-em-nuvem |
| Sites dos próprios *cloud providers* | Fonte primária de preço e especificação |
| Assistentes de IA | Recomendado o **uso crítico** |

### Dentro das referências da disciplina

| Fonte | Recorte |
|---|---|
| Silberschatz, Korth & Sudarshan — *Sistema de Banco de Dados*, 7ª ed. | Final da seção 1.9 (*History of Database Systems*, anos 2010), final da 12.2 (*Storage Interfaces*), e seção 20.7 |
| Elmasri & Navathe — *Sistemas de Banco de Dados*, 7ª ed. | Aberturas dos Capítulos 1 e 2; seções 25.6.2 (*Big Data in Cloud Computing*) e 25.6.3 |
| M. T. Özsu & P. Valduriez — *Principles of Distributed Database Systems* | Seção 1.6.5 |

---

## Produtos a entregar

### 1. PDF do relatório — **obrigatório**

Contém o resultado do estudo. Pode conter resumo, introdução, desenvolvimento,
conclusão, observações, dúvidas, considerações e qualquer texto que o grupo
julgue conveniente para avaliação.

**Seção Post-Mortem — obrigatória.** Como se supõe o uso de assistentes de IA
para concluir a tarefa dentro do prazo, o documento deve conter, no mínimo:

| # | Exigência |
|---|---|
| i | **Log dos prompts-chave** utilizados |
| ii | **Demonstração da autoria dos participantes** — quem fez o quê, quem decidiu o quê e **por quê** |
| iii | **Quem corrigiu e otimizou o que a IA fez de errado** — listando quais foram os erros gerados e qual o acerto feito |

Todas as partes relacionadas ao uso da IA devem estar numa seção intitulada
**Post-Mortem** (ou *relatório Post-Mortem*, termo usado no mercado para a
análise de erros gerados pela IA).

### 2. Slides da apresentação — **obrigatório**

### 3. Apresentação e debate

Apresentação por até **dois grupos**, a partir de 14 de setembro de 2026.
O integrante que não comparecer tem a nota rebaixada. Em seguida, debate entre
os grupos que se apresentaram, em dinâmica de competição conduzida pelo
professor.

### 4. Folha de rosto

Tanto o **PDF** quanto os **SLIDES** devem conter uma **folha de rosto** com a
lista de **nomes completos e DRE** de todos os integrantes do grupo.

### Regras de postagem

- **Vencimento: sexta-feira, 11 de setembro de 2026, 23:59.**
- PDF e slides são postados por **apenas um** componente do grupo.
- **Os demais postam apenas a folha de rosto em PDF**, individualmente.
- Quem não postar nada, mesmo estando no grupo, **pode ficar com zero**.
- Por risco de indisponibilidade do AVA@UFRJ no prazo final, considera-se
  entregue o trabalho (PDF e slides) enviado dentro do prazo para
  **milton@matematica.ufrj.br**.
