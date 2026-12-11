# Proposta — Trabalho 3 — CBD

> Transcrição estruturada do enunciado disponibilizado no AVA. Este arquivo é
> a fonte de verdade do escopo; o plano de execução está em [ROADMAP.md](ROADMAP.md).

## Dinâmica da tarefa

- A atividade vale nota.
- Até dois grupos apresentarão os resultados.
- Os grupos serão anunciados pelo professor até **13 de setembro de 2026**.
- A apresentação ocorrerá a partir de **14 de setembro de 2026**, salvo fato
  relevante, com exposição de slides e perguntas abertas.
- Após as apresentações haverá debate entre os grupos, mediado pelo professor.
- A discussão poderá continuar no Fórum do AVA e render pontos extras.
- O uso de assistentes de IA generativa é permitido e encorajado, de forma
  crítica e documentada.

## Objeto do estudo

Realizar um estudo comparativo das arquiteturas de armazenamento físico para
SBD baseadas em servidores **NAS** e **SAN**, apresentando:

- principais características;
- vantagens e desvantagens;
- recomendações de uso e aplicação.

## Discussões mínimas obrigatórias

1. Como funciona cada solução de armazenamento.
2. Protocolos NAS: SMB/CIFS, NFS e AFP por redes TCP/IP.
3. Protocolos SAN: iSCSI e soluções baseadas em Fibre Channel, incluindo
   FC-SW, FCIP, iFCP e FCoE.
4. Técnica AST (*Automated Storage Tiering*).
5. *Object-Based Storage* (*object storage*).

## Recomendação final exigida

Elaborar uma recomendação geral sobre quando optar por cada tipo de *storage*,
considerando como o núcleo do SBD (*database engine*) utilizará a solução:

- no nível secundário (*storage online*);
- no nível terciário (*storage offline*).

Devem ser apresentados exemplos reais, incluindo exemplo audiovisual como o
demonstrado em sala de aula.

## Bibliografia indicada

- Silberschatz, Korth e Sudarshan — capítulo 12.
- Elmasri e Navathe — capítulo 16.
- Garcia-Molina, Ullman e Widom, *Database Systems: The Complete Book*, 2ª
  edição — capítulo 13.
- Pesquisas web e assistentes de IA, sempre com uso crítico.

> A edição efetivamente consultada deve ser registrada, pois a numeração dos
> capítulos pode mudar entre edições.

## Produtos e ações obrigatórios

### Relatório em PDF

Deve apresentar o estudo e pode conter resumo, introdução, desenvolvimento,
conclusão, observações, dúvidas e considerações.

O PDF deve conter, no mínimo, uma seção **Post-Mortem** com:

1. log dos prompts-chave utilizados;
2. demonstração de autoria — quem fez e decidiu o quê e por quê;
3. identificação de quem corrigiu ou otimizou erros da IA;
4. lista dos erros gerados por IA e dos acertos realizados pelo grupo.

### Slides, apresentação e debate

- A postagem dos slides é obrigatória.
- A apresentação será feita pelos grupos escolhidos.
- A ausência de um integrante na apresentação pode reduzir sua nota.
- Após as apresentações haverá debate em dinâmica de competição.

### Folha de rosto e postagem

- PDF e slides devem conter folha de rosto com nomes completos e DRE.
- Apenas um componente do grupo posta PDF e slides.
- Os demais integrantes postam somente a folha de rosto em PDF.
- Quem não postar nada pode receber zero, mesmo pertencendo ao grupo.
- Se o AVA estiver indisponível, os arquivos enviados dentro do prazo para
  `milton@matematica.ufrj.br` serão considerados entregues.

## Informação pendente

O prazo exato de postagem não aparece de forma inequívoca na captura fornecida.
Ele deve ser confirmado diretamente no AVA antes da execução do cronograma.

