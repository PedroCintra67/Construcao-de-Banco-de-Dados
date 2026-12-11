# Plano de Projeto — Trabalho 3 (CBD)

## 1. Finalidade deste documento

Este plano organiza a execução da Atividade 2 de Computação/Banco de Dados (CBD) antes do início da produção. Ele deve ser validado pelo grupo e, se necessário, ajustado antes da pesquisa aprofundada, da redação do relatório e da criação da apresentação.

O objetivo do trabalho é estudar e comparar arquiteturas de armazenamento físico para Sistemas de Bancos de Dados (SBD) baseadas em **NAS (Network Attached Storage)** e **SAN (Storage Area Network)**, chegando a recomendações justificadas de uso pelo núcleo do SBD (*database engine*) em armazenamento secundário (*online*) e terciário (*offline*).

## 2. Entregáveis e obrigações identificadas

### Entregáveis obrigatórios

1. **Relatório em PDF**, contendo o resultado completo do estudo.
2. **Slides da apresentação**, a ser realizada pelo grupo caso ele seja selecionado.
3. **Postagem obrigatória do PDF e dos slides** no AVA por apenas um integrante do grupo.
4. **Folha de rosto nos dois arquivos**, com nomes completos e DRE de todos os integrantes.
5. **Cópia de contingência por e-mail** para `milton@matematica.ufrj.br`, dentro do prazo, se houver indisponibilidade do AVA.

### Obrigações específicas sobre uso de IA

O PDF deverá incluir:

- pelo menos um registro dos *prompts* principais utilizados;
- demonstração da autoria e participação dos integrantes, indicando quem fez o quê;
- indicação de quem corrigiu ou otimizou respostas inicialmente erradas da IA;
- seção intitulada **Post-Mortem**, listando erros gerados por IA e respectivas correções;
- relação entre cada tarefa relevante e o uso de IA, quando houver.

### Datas do enunciado

- Anúncio dos grupos que apresentarão: até **13 de setembro de 2026**.
- Apresentação: a partir de **14 de setembro de 2026**, salvo fato relevante.
- Data exata de postagem: confirmar diretamente no campo de prazo da tarefa no AVA, pois ela não aparece de forma inequívoca na imagem do enunciado.

## 3. Escopo proposto

### Dentro do escopo

- funcionamento conceitual e arquitetura de NAS e SAN;
- diferenças entre acesso em nível de arquivo, bloco e objeto;
- protocolos NAS: SMB/CIFS, NFS e AFP sobre TCP/IP;
- protocolos SAN: iSCSI e soluções baseadas em Fibre Channel;
- variantes FC mencionadas no enunciado: FC-SW, FCIP, iFCP e FCoE;
- técnica AST (*Automated Storage Tiering*);
- armazenamento baseado em objetos (*Object-Based Storage*);
- vantagens, desvantagens, desempenho, escalabilidade, disponibilidade, administração, custo e segurança;
- relação das soluções com arquivos do SBD, páginas/blocos, logs, backups, arquivamento e recuperação;
- recomendação para armazenamento secundário (*online*) e terciário (*offline*);
- exemplos reais e pelo menos um recurso audiovisual pertinente;
- análise crítica das fontes e das respostas geradas com IA.

### Fora do escopo nesta primeira versão

- implementação física de um laboratório com equipamentos NAS/SAN reais;
- *benchmark* próprio de desempenho, salvo se o grupo decidir incluí-lo após a validação;
- configuração detalhada de um fornecedor específico;
- cobertura exaustiva de todos os protocolos ou produtos existentes;
- serviços de armazenamento que não contribuam diretamente para a comparação exigida.

## 4. Pergunta central e questões de pesquisa

### Pergunta central

Em quais cenários um SBD deve usar NAS, SAN ou uma combinação de tecnologias de armazenamento, considerando requisitos técnicos, operacionais e econômicos nos níveis secundário e terciário?

### Questões orientadoras

1. Como NAS e SAN disponibilizam armazenamento ao servidor e ao sistema operacional?
2. Quais diferenças práticas decorrem do acesso em nível de arquivo (NAS) e de bloco (SAN)?
3. Como funcionam e onde são usados SMB/CIFS, NFS e AFP?
4. Como funcionam iSCSI, Fibre Channel, FC-SW, FCIP, iFCP e FCoE?
5. Que efeitos cada arquitetura pode ter sobre latência, vazão, concorrência, disponibilidade e recuperação de um banco de dados?
6. Como AST move dados entre camadas e quais são seus benefícios e riscos para cargas de SBD?
7. Como *object storage* difere de NAS e SAN e onde ele se encaixa, especialmente em backups, arquivos e grandes volumes de dados não estruturados?
8. Que solução é mais adequada para dados ativos, logs, réplicas, snapshots, backups e arquivamento de longo prazo?
9. Quais casos reais sustentam ou limitam as recomendações?

## 5. Etapa 1 — Pesquisa

### 5.1 Levantamento bibliográfico

Priorizar, nesta ordem:

1. bibliografia indicada no enunciado;
2. padrões e documentação técnica oficial;
3. livros, artigos acadêmicos e publicações técnicas reconhecidas;
4. documentação de fabricantes, usada com cautela por seu possível viés comercial;
5. vídeos e exemplos públicos, sempre confrontados com fontes técnicas.

Bibliografia inicial indicada:

- Silberschatz, Korth e Sudarshan — capítulo 12;
- Elmasri e Navathe — capítulo 16;
- Garcia-Molina, Ullman e Widom, *Database Systems: The Complete Book*, 2ª edição — capítulo 13.

Durante a pesquisa, registrar edição, título completo, autores, páginas relevantes, URL, instituição responsável e data de acesso. A correspondência dos capítulos deve ser conferida na edição efetivamente utilizada.

### 5.2 Frentes de pesquisa

| Frente | Conteúdo mínimo | Produto intermediário |
|---|---|---|
| Fundamentos | níveis de armazenamento do SBD; arquivo, bloco e objeto | glossário e diagrama conceitual |
| NAS | arquitetura, funcionamento, SMB/CIFS, NFS e AFP | ficha técnica e casos de uso |
| SAN | arquitetura, funcionamento, iSCSI, FC, FC-SW, FCIP, iFCP e FCoE | ficha técnica e casos de uso |
| Tecnologias relacionadas | AST e *object storage* | síntese com relação ao SBD |
| Comparação | desempenho, custo, escala, disponibilidade, segurança e operação | matriz comparativa |
| Aplicação em SBD | dados, logs, réplicas, backup, recuperação e arquivamento | tabela de recomendações |
| Casos reais | ao menos dois cenários contrastantes e um vídeo pertinente | resumo crítico dos exemplos |
| Uso de IA | *prompts*, respostas, checagem e correções | `prompts_ia/` e Post-Mortem |

### 5.3 Critérios de qualidade das fontes

- Toda afirmação técnica importante deverá possuir uma fonte rastreável.
- Dados quantitativos deverão informar contexto, ambiente e limitações.
- Conteúdo comercial não deverá ser apresentado como conclusão neutra sem contraponto.
- Informações geradas por IA deverão ser verificadas em fontes independentes e confiáveis.
- Protocolos legados, atuais ou de adoção limitada deverão ser identificados como tal com base em fontes, evitando tratar todas as tecnologias como igualmente presentes no mercado.

### 5.4 Saída esperada da pesquisa

- notas consolidadas por tema;
- glossário de termos e siglas;
- bibliografia preliminar;
- matriz de evidências: afirmação → fonte → uso no PDF/slide;
- matriz comparativa NAS × SAN × *object storage*;
- seleção justificada dos exemplos reais;
- arquivo de prompts de IA consolidado e mantido em `prompts_ia/`.

## 6. Etapa 2 — Desenvolvimento do conteúdo

### 6.1 Modelo de análise

Cada tecnologia será avaliada pelos mesmos critérios:

- unidade e forma de acesso: arquivo, bloco ou objeto;
- protocolos e topologia de rede;
- latência e vazão esperadas, sem generalizações fora do contexto;
- escalabilidade e capacidade;
- disponibilidade, redundância e recuperação;
- consistência e comportamento diante de falhas;
- segurança, isolamento e controle de acesso;
- complexidade de implantação e administração;
- custo total e dependência de fornecedor;
- adequação a dados ativos, logs, backups e arquivamento;
- limitações e situações em que não é recomendado.

### 6.2 Estrutura argumentativa proposta

1. Explicar como cada arquitetura funciona.
2. Relacionar arquitetura e protocolos ao tipo de acesso entregue ao servidor.
3. Avaliar impactos sobre as cargas de um SBD.
4. Comparar benefícios e limitações usando critérios comuns.
5. Inserir AST e *object storage* no panorama, sem confundi-los com sinônimos de NAS ou SAN.
6. Analisar casos reais.
7. Formular recomendações condicionais, evitando declarar uma solução universalmente superior.

### 6.3 Resultado técnico a construir

A recomendação final deverá ser organizada por cenário, por exemplo:

- banco transacional com alta exigência de latência e disponibilidade;
- ambiente de pequeno ou médio porte sensível a custo e simplicidade;
- compartilhamento de arquivos e cargas analíticas;
- armazenamento de logs e réplicas;
- backup operacional e recuperação;
- arquivamento de longo prazo e dados frios;
- arquitetura híbrida com camadas de armazenamento.

Para cada cenário, a conclusão deverá apresentar: tecnologia recomendada, justificativa, pré-condições, riscos, alternativa aceitável e papel no armazenamento secundário ou terciário.

### 6.4 Controle de autoria e IA

Manter uma tabela de trabalho desde o início:

| Data | Integrante | Atividade | IA utilizada? | *Prompt* ou referência | Resultado verificado por | Correção necessária |
|---|---|---|---|---|---|---|
| 08–09/09/2026 | Assistência automatizada; atribuição humana pendente | pesquisa, redação e geração inicial | Sim | `prompts_ia/` | grupo — confirmar nome | ver `postmortem.md` |

Erros identificados durante a checagem não devem ser apagados do histórico: eles alimentarão a seção **Post-Mortem**.

## 7. Etapa 3 — Resultados e entregáveis

### 7.1 Relatório em PDF

Estrutura proposta:

1. Folha de rosto — disciplina, atividade, título, nomes completos e DRE.
2. Resumo.
3. Introdução — contexto, problema, objetivos e organização.
4. Método — estratégia de pesquisa, critérios de comparação, fontes e uso de IA.
5. Fundamentos de armazenamento para SBD.
6. NAS — funcionamento, protocolos, vantagens, desvantagens e aplicações.
7. SAN — funcionamento, protocolos e variantes, vantagens, desvantagens e aplicações.
8. AST (*Automated Storage Tiering*).
9. *Object-Based Storage*.
10. Comparação sistemática.
11. Exemplos e casos reais.
12. Recomendações para armazenamento secundário e terciário.
13. Conclusão.
14. Participação e autoria dos integrantes.
15. Registro dos principais *prompts* de IA.
16. Post-Mortem — erros da IA, detecção, fontes de correção e impacto.
17. Referências.

Figuras e tabelas deverão ter título, fonte e chamada no texto. Imagens de terceiros deverão ser usadas somente quando houver permissão/licença compatível ou possibilidade legítima de citação acadêmica.

### 7.2 Slides

Roteiro inicial, sujeito ao tempo de apresentação ainda não informado:

1. Capa com nomes e DRE.
2. Problema, objetivo e pergunta central.
3. Como o SBD usa armazenamento secundário e terciário.
4. NAS: arquitetura e protocolos.
5. SAN: arquitetura e protocolos.
6. Comparação NAS × SAN.
7. AST e seu papel.
8. *Object storage* e seu papel.
9. Exemplos reais.
10. Recomendações por cenário.
11. Limitações, uso crítico de IA e Post-Mortem resumido.
12. Conclusão e referências essenciais.

Os slides deverão privilegiar diagramas, matrizes e conclusões curtas. Detalhes e evidências extensas ficarão no PDF e nas notas de apresentação.

### 7.3 Preparação para apresentação e debate

- definir a duração quando essa informação estiver disponível;
- distribuir falas de forma equilibrada;
- preparar notas e transições entre integrantes;
- realizar ao menos dois ensaios cronometrados;
- montar uma lista de perguntas prováveis e respostas baseadas em evidências;
- preparar defesa das escolhas de arquitetura e de seus *trade-offs*;
- deixar claro quando uma recomendação depende de carga, orçamento ou infraestrutura.

### 7.4 Verificação final dos arquivos

- conferir nomes completos e DRE nas duas folhas de rosto;
- revisar ortografia, siglas, legendas, referências e links;
- confirmar que todos os tópicos do enunciado aparecem no PDF e nos slides;
- verificar se as recomendações cobrem os níveis secundário e terciário;
- validar registro de *prompts*, autoria e Post-Mortem;
- conferir se todos os prompts do trabalho foram arquivados em `prompts_ia/`;
- exportar e abrir o PDF em outro leitor;
- exportar e testar os slides no equipamento disponível;
- conferir se fontes e elementos visuais não foram deslocados;
- nomear arquivos de forma inequívoca;
- realizar uma única postagem pelo integrante designado;
- validar os arquivos postados no AVA;
- manter cópia local e cópia de contingência pronta para envio por e-mail.

## 8. Cronograma proposto

Cronograma compacto considerando a data atual de **8 de setembro de 2026** e a apresentação a partir de **14 de setembro de 2026**:

| Data | Marco | Saída verificável |
|---|---|---|
| 08/09 | Validar plano, escopo, integrantes e responsabilidades | plano aprovado |
| 08–09/09 | Levantar bibliografia e pesquisar fundamentos/protocolos | fichas e matriz de evidências |
| 09–10/09 | Pesquisar AST, *object storage*, casos reais e vídeo | notas e exemplos selecionados |
| 10/09 | Fechar matriz comparativa e recomendações preliminares | síntese técnica aprovada pelo grupo |
| 10–11/09 | Redigir primeira versão do relatório | rascunho completo |
| 11–12/09 | Revisar conteúdo, citações, autoria, *prompts* e Post-Mortem | texto final revisado |
| 12/09 | Diagramar e exportar o PDF | PDF candidato |
| 12–13/09 | Produzir slides e notas de apresentação | slides candidatos |
| 13/09 | Revisão cruzada e primeiro ensaio | lista de ajustes |
| 14/09 | Ajustes finais, teste dos arquivos e segundo ensaio | pacote final pronto |
| Conforme prazo do AVA | Postagem única e verificação | comprovante/registro da entrega |

Se o prazo de postagem for anterior a alguma dessas datas, o cronograma deverá ser antecipado imediatamente.

## 9. Papéis sugeridos

Os nomes serão preenchidos após a validação do grupo. Uma pessoa pode acumular papéis, mas toda contribuição deve ser registrada.

| Papel | Responsabilidade | Integrante |
|---|---|---|
| Coordenação e requisitos | controlar escopo, prazo e checklist | grupo — confirmar nome |
| Pesquisa NAS | arquitetura, protocolos e casos | grupo — confirmar nome |
| Pesquisa SAN | arquitetura, protocolos e casos | grupo — confirmar nome |
| Pesquisa AST e objetos | conceitos, aplicações e limitações | grupo — confirmar nome |
| Análise de SBD | relacionar tecnologias a dados, logs e backup | grupo — confirmar nome |
| Referências e checagem | validar afirmações, citações e respostas de IA | grupo — confirmar nome |
| Redação e revisão | consolidar o relatório | grupo — confirmar nome |
| Slides e apresentação | criar recursos visuais, notas e ensaios | grupo — confirmar nome |
| Postagem | enviar os dois arquivos e verificar a entrega | grupo — confirmar nome |

## 10. Riscos e respostas planejadas

| Risco | Resposta |
|---|---|
| Confundir NAS/SAN com um produto ou tipo de disco | definir arquitetura, protocolo e mídia separadamente |
| Comparação baseada apenas em desempenho genérico | contextualizar carga, rede, configuração e métricas |
| Omitir protocolos menos comuns do enunciado | usar checklist explícito de cobertura |
| Tratar *object storage* como substituto direto em todos os casos | explicar semântica de acesso e adequação por carga |
| Fonte comercial enviesada | confrontar com padrões, livros ou publicações independentes |
| Alucinação ou erro de IA | exigir verificação e registrar a correção no Post-Mortem |
| Falta de prova de autoria | manter diário de atividades por integrante |
| Slides excessivamente densos | mover detalhes ao PDF e usar notas do apresentador |
| Indisponibilidade do AVA | manter pacote final e e-mail de contingência preparados |
| Prazo real não confirmado | verificar o AVA antes de iniciar a produção |

## 11. Critérios de aceite do projeto

O trabalho estará pronto quando:

- todos os cinco blocos temáticos obrigatórios estiverem cobertos;
- NAS e SAN forem explicados e comparados sob critérios comuns;
- SMB/CIFS, NFS, AFP, iSCSI, FC, FC-SW, FCIP, iFCP e FCoE forem abordados;
- AST e *object storage* forem explicados e relacionados ao SBD;
- houver recomendação geral e recomendações por cenário;
- armazenamento secundário e terciário forem discutidos explicitamente;
- exemplos reais e recurso audiovisual forem analisados criticamente;
- afirmações centrais estiverem sustentadas por fontes;
- PDF e slides tiverem folha de rosto com nomes e DRE;
- o PDF contiver método, autoria, *prompts* e Post-Mortem;
- os dois arquivos forem revisados, testados e postados por um único integrante;
- o grupo estiver preparado para apresentação, perguntas e debate.

## 12. Decisões pendentes para validação

Antes de iniciar a pesquisa aprofundada, o grupo deve confirmar:

1. nomes completos, DRE e quantidade de integrantes;
2. prazo exato de postagem no AVA;
3. tempo previsto para a apresentação;
4. padrão de referências exigido ou adotado (sugestão: ABNT);
5. divisão de papéis e responsável pela postagem;
6. inclusão ou não de um pequeno experimento/*benchmark* demonstrativo;
7. quantidade de casos reais (sugestão: ao menos dois, contrastando necessidades);
8. vídeo/exemplo apresentado em aula ou critérios para escolher um equivalente;
9. ferramentas finais para redigir o PDF e montar os slides;
10. idioma dos termos técnicos e política de tradução ao longo do texto.

## 13. Próximo passo após aprovação

Após a validação deste plano, a execução deve começar pela criação da matriz de evidências e pela distribuição das frentes de pesquisa. A redação do PDF e a produção dos slides só devem avançar depois que a comparação e as recomendações preliminares tiverem sido revisadas pelo grupo.
