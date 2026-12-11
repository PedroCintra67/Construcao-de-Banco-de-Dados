# Prompt de abertura da Etapa 5

> Enviado a uma sessão nova. Curto de propósito: o repositório carrega o
> contexto. Registrar no log de prompts do post-mortem (`postmortem.md` §3).

---

Continuação de um trabalho em `D:\projects\CBD\CBD-T4`. As Etapas 0 a 4 estão
fechadas; agora é a **Etapa 5**, a última de conteúdo antes das molduras.

Leia primeiro, nesta ordem: `ROADMAP.md` (o plano, a Etapa 5 e a Etapa 6.1),
`PROPOSTA.md` (o enunciado, item 4 do roteiro), `DECISOES.md` (as 23 convenções
fechadas — 0.1 a 0.10 e 1.1 a 1.13) e `relatorio/main.tex`, em particular a
**Seção 3**, que é o objeto desta etapa, e as Seções 2 e 5, que são a sua
fronteira. `CLAUDE.md` tem as regras duras do repositório, e a seção **"Como
escrever"** dele vale aqui tanto quanto valeu na Etapa 4.

Tarefa: **revisar e completar a Seção 3** do `relatorio/main.tex` —
`sec:caracteristicas`, "Características dos serviços de nuvem" —, que responde ao
item 4 do roteiro. **Ela não está vazia.** A decisão **1.11** transformou a antiga
Tabela 3 em sete subseções de texto, e elas existem, com mecanismo e número em
cada uma, mais uma tabela-resumo de três colunas no fim. O que existe é a
transcrição da tabela; o que falta é o que a tabela não comportava.

Sete alíneas do roadmap, e o que já está escrito em cada uma:

| Subseção | O que existe | O que falta |
|---|---|---|
| Acessibilidade | *endpoint*, protocolos, 70+ regiões | — |
| Disponibilidade | SLA por camada, crédito, a divergência entre duas fontes | **zonas de disponibilidade** como mecanismo próprio, **regiões emparelhadas** |
| Latência | primeiro byte, *Maximum Processing Time*, ausência de SLA | o corte com a Seção 2.5, ver abaixo |
| Escalabilidade | tetos de conta e de objeto, partição quente | **vertical × horizontal**, e a elasticidade **da computação** |
| Confiabilidade | noves por redundância, RPO, exclusão replicada | **RTO** |
| Segurança | criptografia, identidade, rede, *soft delete* | **responsabilidade compartilhada**, **soberania de dados e LGPD** |
| Custo | preços unitários, os três qualificadores | **CapEx × OpEx**, ***lock-in***, **custo de saída** |

Método. Ele é **diferente do da Etapa 4**, e a diferença é o ponto:

- **Antes de escrever qualquer coisa**, as quatro linhas que o `CLAUDE.md` exige
  para abrir etapa — entrega, pronto quando, evidência, fora do escopo — na Etapa
  5 do `ROADMAP.md`. Me mostre e espere o aceite.
- **Esta etapa coleta número, então volta a valer a regra 6.** A Etapa 4 escrevia
  direto no `.tex` porque não media nada; aqui não. Todo dado novo entra primeiro
  em `pesquisa/tabelas.md`, com URL e data de acesso na mesma linha, e só depois é
  **copiado** para o `.tex`. `python relatorio/confere-copia.py` cobre a Seção 3 —
  a janela dele começa exatamente em `\label{sec:caracteristicas}` —, então aqui,
  ao contrário da Seção 2, **há rede de proteção embaixo**. Ela pega número
  ausente do `tabelas.md`; não pega número errado que você tenha escrito nos dois.
- **Uma subseção por vez. Pare e reporte** ao fim de cada uma: o que coletou, o
  que não achou, o que mudou no texto que já existia e o que precisa de decisão
  minha. Não faça as sete de uma vez.
- Compilar: `tectonic --keep-logs relatorio/main.tex`, da raiz. **Sem
  `--keep-logs` o Tectonic não reescreve o `main.log`**, e você fica conferindo o
  log da compilação anterior — foi a linha 25 do `postmortem.md` §4. Hoje são **0**
  `undefined` e **1** `Overfull \hbox`. Antes de dizer onde está o transbordo, leia
  a linha 24: naquele trecho do log a numeração é do `main.bbl`, e não do
  `main.tex`.
- Erro que você mesmo pegar vira linha no `postmortem.md` §4, em no máximo duas
  frases. Decisão de julgamento vira bloco no `DECISOES.md` e linha na §2.
- Não commite. Deixe staged.

**Três cortes a declarar antes de escrever**, porque a Seção 3 hoje faz fronteira
com texto que não existia quando ela foi escrita:

1. **Seção 3 × Seção 2.5.** A Etapa 4 fechou a divisão: a Seção 3 fala do
   **serviço** — o que a Azure garante, por qual mecanismo, a que preço; a Seção
   2.5 fala do **SGBD**. A regra está escrita no contrato da Etapa 4 no
   `ROADMAP.md`. Há pelo menos um trecho fora dela: a subseção *Latência* termina
   com uma frase sobre a consequência para o SGBD, que agora é assunto da 2.5.
   Procure os outros.
2. **Seção 3.7 × Seção 5.8.** As duas dizem o que a nuvem custa — uma por unidade,
   a outra por cenário. `CapEx × OpEx`, *lock-in* e custo de saída são alíneas
   desta etapa **e** já aparecem em *Vantagens e desvantagens*, com número. Decida
   o que fica em cada uma e me diga qual foi o corte.
3. **Decisão 1.13 e as citações em inglês.** A 1.13 mandou traduzir trecho citado,
   com a marca `tradução nossa`, e deixou as Seções 3 e 4 em **divergência
   declarada** até a Etapa 6.1. Quem revisa a Seção 3 vai estar dentro desses
   parágrafos de qualquer forma. Me diga se vale trazer a tradução para cá em vez
   de esperar — é decisão minha, não sua.

Seis armadilhas:

1. **LGPD é o número mais perigoso desta etapa, e não é um número.** É afirmação
   jurídica, e errar nela é pior do que errar um preço. Nenhuma página da
   Microsoft diz que um cliente está em conformidade com a LGPD: o que existe é o
   que a Azure **oferece** — residência de dados por geografia, cláusulas
   contratuais, certificações no Service Trust Portal. Escreva o que a fonte diz,
   com link, e a fronteira de responsabilidade ao lado. Se não achar, "não
   encontrado".
2. **Regiões emparelhadas mudaram de história.** A orientação atual da Microsoft
   lidera com zonas de disponibilidade, e há regiões novas **sem par**. O material
   antigo domina o corpus de treino. Confira na documentação atual antes de
   escrever, e não depois.
3. **RTO não é RPO.** A Azure publica RPO para a réplica geográfica, e a
   Seção 3.5 já traz o número com a redundância ao lado. RTO de *failover* de
   conta de armazenamento é outra coisa, e pode não existir como compromisso.
   Inventar um é o erro mais fácil desta subseção.
4. **"Onze noves" continua sendo por redundância** — e agora há uma reviravolta
   útil. Elmasri, na p. 948, atribui `99,999999999%` de durabilidade ao S3 dentro
   do caso Netflix: a confusão que o `CLAUDE.md` manda vigiar tem origem **dentro
   da bibliografia da disciplina**. Isso é munição de debate, e cabe na Seção 3.5
   ou nas considerações em aberto. Não vira parágrafo de duas páginas.
5. **Escalabilidade vertical × horizontal é do lado da computação**, e hoje a
   subseção só fala do Blob. É onde entram DWU, pausar e retomar o *dedicated
   pool*, e as famílias de VM da Tabela 4. Nome de produto se confere antes: a
   documentação de limites do *dedicated SQL pool* abre recomendando o Microsoft
   Fabric, o que a decisão **0.8** já mandou registrar.
6. **A tabela-resumo tem sete linhas, e elas precisam continuar batendo.** Se uma
   subseção ganhar um número novo que ancora melhor a característica, a linha
   correspondente da `tab:caracteristicas` muda junto. Duas versões do mesmo
   resumo é como o trabalho perde a consistência sem ninguém perceber.

**Convenção não se repete.** A Seção 1.1 é o lugar único de região, moeda,
unidade e fronteira de custo, e a Seção 3 já abre com os qualificadores por força
da decisão **1.12**. Nota de rodapé de tabela guarda qualificador, leitura da
tabela e ressalva; o resto sai.

Uma observação, não uma instrução: as sete características, do jeito que estão
escritas, são sete vantagens. Cada subseção termina numa contrapartida, e toda
contrapartida é uma ressalva técnica — nunca "esta característica não compensa
neste cenário". A Seção 5 achou uma que compensa pouco: elasticidade sobre uma
base que está sempre presente. Não sei se há outras ou se as demais realmente se
sustentam. Procure, e me diga também se não achar.

Não reabra decisão fechada. Se achar que alguma está errada, diga — não mude.
