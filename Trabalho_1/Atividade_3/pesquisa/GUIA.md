# Guia de pesquisa — NAS, SAN, AST e Object Storage

## Regra central

Nenhuma afirmação técnica importante entra no relatório sem fonte rastreável.
Resposta de IA, resultado de busca e resumo automático servem como pista, não
como evidência final.

## Hierarquia de fontes

1. Bibliografia indicada no enunciado.
2. Padrões e especificações dos organismos responsáveis.
3. Documentação técnica oficial dos protocolos e sistemas.
4. Artigos acadêmicos e livros reconhecidos.
5. Documentação de fornecedores, com identificação de possível viés.
6. Conteúdo audiovisual e imprensa técnica, usados como exemplos e verificados.

## Fluxo de coleta

1. Definir a pergunta específica.
2. Encontrar a fonte primária ou acadêmica adequada.
3. Registrar metadados em `fontes.md`.
4. Extrair apenas a evidência necessária, sem copiar trechos extensos.
5. Inserir a afirmação e sua fonte na matriz de `tabelas.md`.
6. Solicitar revisão cruzada.
7. Somente depois transcrever a síntese para o relatório ou slides.

## Metadados mínimos

- autor ou organização;
- título;
- edição/versão, quando houver;
- capítulo, seção ou página;
- URL ou identificador;
- data de publicação/atualização, quando disponível;
- data de acesso;
- pessoa que verificou;
- finalidade no trabalho.

## Perguntas de checagem

- A fonte fala realmente da tecnologia citada?
- O texto diferencia arquitetura, protocolo e implementação?
- A afirmação continua atual?
- Um dado quantitativo informa ambiente, versão, unidade e condições?
- A fonte tem interesse comercial no resultado?
- Outra fonte independente confirma a interpretação?
- A conclusão é da fonte ou é inferência do grupo?

## Frentes e fontes-alvo

| Frente | Fontes-alvo | Saída |
|---|---|---|
| Fundamentos de SBD | livros indicados | definições e relação com o engine |
| SMB/CIFS | documentação/protocolo oficial e literatura | evolução e semântica de arquivo |
| NFS | RFCs e documentação técnica | versões, semântica e uso |
| AFP | documentação histórica e fontes atuais | contexto e adoção |
| iSCSI | RFCs e literatura | SCSI sobre IP e topologia |
| Fibre Channel | padrões e documentação técnica | FC-SW e funcionamento |
| FCIP/iFCP/FCoE | RFCs/padrões | diferenças e encapsulamento |
| AST | literatura e documentação de implementações | política, camadas e riscos |
| Object storage | padrões/APIs e literatura | objetos, metadados e adequação |
| Casos reais | estudo técnico e fonte independente | exemplos com limitações |

## Armadilhas

- “CIFS” nem sempre é termo intercambiável com versões modernas de SMB.
- Um volume SAN pode receber um sistema de arquivos; isso não transforma a SAN
  em NAS.
- RAID e replicação não substituem backup.
- Uma interface S3 compatível não prova equivalência completa entre produtos.
- Desempenho depende de rede, fila, cache, protocolo, controladora, mídia,
  redundância e padrão de I/O.
- Armazenamento “offline” no enunciado deve ser interpretado e definido; não
  presumir que significa necessariamente desconectado fisicamente.

