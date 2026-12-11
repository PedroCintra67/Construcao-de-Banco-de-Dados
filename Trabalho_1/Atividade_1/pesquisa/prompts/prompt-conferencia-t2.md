# Prompt de conferência independente — Tabela 2

> Enviado a uma sessão separada, sem o contexto desta. Deliberadamente não
> menciona nossas conclusões nem quais achados consideramos importantes —
> um verificador que sabe o que se espera dele tende a confirmar.
> Registrar no log de prompts do post-mortem.

---

Você vai fazer uma **conferência independente** de dados de pesquisa.
Não corrija nada. Só reporte.

O projeto está em `D:\projects\CBD\CBD-T1`. Leia:

- `pesquisa/tabelas.md` — a **Tabela 2**, resultado final (a Tabela 1 já foi
  conferida noutra rodada; ignore-a)
- `pesquisa/coleta-2a.md` a `coleta/coleta-2e.md` — dados brutos e a fonte de cada
  número
- `pesquisa/DECISOES.md` — as convenções de método declaradas
- `pesquisa/GUIA.md` — a hierarquia de fontes e o registro do que foi
  consultado

Diferente da Tabela 1, aqui o dado é de **especificação**, não de mercado:
não envelhece, mas depende de qual documento foi lido e de quem o publicou.

Tarefa:

1. Para cada célula, **abra a fonte citada** e confira. Verifique se ela
   sustenta a afirmação, e não apenas contém o número.
2. **Refaça todas as conversões e derivações do zero.** Toda taxa desta tabela
   passou por conversão de unidade e, na maioria das linhas, por um desconto
   de codificação de linha. Não confira a conta contra a premissa que a gerou:
   parta do valor que a fonte publica e chegue sozinho ao resultado.
3. Para cada taxa, determine **o que a fonte está publicando** — taxa de
   linha, taxa após codificação, carga útil após enquadramento, por pista ou
   por enlace — e diga se a célula a classificou corretamente. Interfaces
   diferentes usam convenções diferentes.
4. **Avalie as convenções** do `DECISOES.md`, com atenção às decisões 0.8 e
   0.13 a 0.17. São defensáveis? Alguma produz resultado enganoso,
   incomparável ou impossível de reproduzir? Alguma tem lacuna — caso que ela
   não prevê?
5. Confira as **células derivadas**, não só as coletadas. Vários rótulos desta
   tabela são calculados a partir de outros campos em vez de lidos de uma
   fonte; verifique se a derivação segue a regra declarada e se os campos de
   entrada a sustentam.
6. Para cada célula que diz **"não encontrado"** ou equivalente, tente
   encontrar. Ausência declarada é uma afirmação forte, e é a mais fácil de
   fazer por preguiça. Diga quais você conseguiu preencher e com que fonte.
7. Avalie se a **hierarquia de fontes do `GUIA.md`** foi respeitada — ela manda
   usar o órgão normalizador e declarar quando não foi possível. Onde há fonte
   secundária, existe primária acessível que não foi usada?
8. Verifique a **coerência interna**: entre as Partes 1 e 2 da tabela, entre a
   tabela e os arquivos de coleta, e entre linhas que descrevem a mesma
   tecnologia em gerações ou formatos diferentes.
9. Avalie se a **granularidade das linhas** é consistente — se tecnologias
   comparáveis receberam tratamento comparável.
10. Leia também as seções de **relato** ao fim da Tabela 2 e diga se as
    afirmações em prosa são sustentadas pelos números das células.

Saída: um arquivo **`pesquisa/conferencia-t2.md`** com a lista de
divergências. Para cada uma: onde está, o que o arquivo afirma, o que você
encontrou, a fonte que você usou e **o argumento** de por que diverge.

Não liste o que conferiu e bateu — liste só o que diverge, mais uma seção
final com o que você **não conseguiu** verificar e por quê.

Não presuma que os números estão certos. Não presuma que estão errados.
