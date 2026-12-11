# Coleta — bloco 2b (Família ATA: SATA 1/2/3, eSATA, SATA Express)

Coleta em 06/09/2026. Órgão normalizador: **SATA-IO**.
Convenções: 0.13 (duas taxas), 0.14 (portabilidade), 0.15 (uma revisão, uma
linha), 0.8/0.16 (camada). Unidade da 0.5.

**Este bloco teve fonte primária de verdade**, ao contrário do 2a: a própria
SATA-IO publica FAQ e página de ecossistema com os números. Onde a norma
completa é paga, o dado veio dessas páginas oficiais, não de terceiros.

---

## As cinco linhas

| # | Linha | Ano | Sinalização | ÷8 → MB/s | Codificação | Pós-cod. |
|---|---|---|---|---|---|---|
| 1 | SATA 1.0 | 07/01/2003 | 1,5 Gbit/s | 187,5 | 8b/10b | **150** |
| 2 | SATA 2.0 | 04/2004 | 3,0 Gbit/s | 375 | 8b/10b | **300** |
| 3 | SATA 3.0 | 27/05/2009 | 6,0 Gbit/s | 750 | 8b/10b | **600** |
| 4 | eSATA | meados de 2004 | 1,5 e 3,0 Gbit/s (Gen1m/Gen2m) | 187,5 – 375 | 8b/10b | **150 – 300** |
| 5 | SATA Express | 2013 (SATA rev. 3.2) | 2 pistas PCIe 2.0 ou 3.0 | 1.250 – 2.000 | 8b/10b / 128b/130b | **1.000 – 1.969** |

Contas: `1,5e9÷8÷1e6 = 187,5` · `187,5×0,8 = 150` · `750×0,8 = 600` ·
PCIe 2.0 ×2 = `10 GT/s ÷8 = 1.250`, `×0,8 = 1.000` · PCIe 3.0 ×2 =
`16 GT/s ÷8 = 2.000`, `×128/130 = 1.969,2`.

## O achado do bloco: a SATA-IO publica o valor pós-codificação

O FAQ oficial da revisão 3.0 diz, com todas as letras, que a taxa de
sinalização de **6 Gb/s** resulta em **600 MB/s** — ou seja, **o órgão
normalizador publica o número pós-codificação, não o ÷8**. Os 750 MB/s da
coluna de sinalização não são publicados por ninguém: são derivação nossa.

Isso inverte a procedência das duas colunas em relação ao bloco 2a:

| Coluna | No USB | No SATA |
|---|---|---|
| Sinalização | valor da norma | **derivado por nós** |
| Pós-codificação | derivado por nós | **valor da norma** |

A decisão 0.13 vale nos dois casos, mas a fonte de cada célula muda de lado —
e é por isso que a coluna Fonte precisa dizer de onde vem cada uma.

O mesmo FAQ acrescenta que a carga útil real é menor ainda, porque "o
protocolo inclui outros dados e comunicação de handshaking". É a mesma
distinção do teto de 53,248 MB/s do USB 2.0: **overhead de protocolo não é
overhead de codificação**, e não entra na coluna pós-codificação.

## Portabilidade (0.14) — o critério discrimina pela primeira vez

| Linha | Hot-plug | Conector externo | Rótulo |
|---|---|---|---|
| SATA 1.0 / 2.0 / 3.0 | **sim** (previsto na norma desde a 1.0) | **não** (conector interno) | **Média** |
| eSATA | **sim** | **sim** | **Alta** |
| SATA Express | **sim** ⊙ | **não** (conector de placa-mãe) | **Média** |

**SATA interno e eSATA têm a mesma eletrônica, as mesmas taxas e o mesmo
protocolo — e mesmo assim caem em rótulos diferentes.** A única diferença é o
conector, que é exatamente o que a 0.14 mede. No bloco 2a as sete linhas
deram "Alta" e a coluna não discriminava nada; aqui ela separa duas linhas que
tudo o mais aproxima. É a primeira evidência de que o critério funciona.

A SATA-IO detalha o que muda no conector externo: sem chanfro em "L", guias
deslocadas na vertical, profundidade de inserção de 5 mm para 6,6 mm, camada
extra de blindagem e **5.000 ciclos de inserção contra 50 do conector
interno**. Os 50 ciclos do conector interno são, sozinhos, um argumento
quantitativo de que ele não foi projetado para ser removido — vale citar na
análise.

> **Corrigido em 06/09, pela conferência independente.** Esta seção publicava
> o SATA Express como "não derivável", alegando não ter encontrado o hot-plug.
> **O dado estava no infobox da mesma página da Wikipedia** que forneceu ano,
> pistas e taxas desta linha — fui procurar numa busca separada em vez de
> reler a fonte já aberta. É a mesma família do erro nº 5 do post-mortem:
> aceitar o resultado de uma busca em vez de ir ao texto da fonte.
>
> ⊙ **A ressalva permanece:** o campo diz "*Hotplugging interface: Yes*" sem
> citação e sem sustentação no corpo do texto, e **não foi confirmado na norma
> da SATA-IO**. Entra com a fraqueza declarada, porque recusar a mesma fonte
> só neste campo seria tratamento inconsistente.

## Distância máxima

| Linha | Valor | Fonte |
|---|---|---|
| SATA 1.0 / 2.0 / 3.0 | **1 m** (cabo interno) | secundária |
| eSATA | **2 m**, cabo blindado | **SATA-IO, primária** |
| SATA Express | não encontrada | — |

## Latência

**Não encontrada nas cinco linhas.** A SATA-IO não publica grandeza de
latência de link, mesmo padrão do bloco 2a. Já são doze das trinta linhas sem
latência publicada — o resultado começa a virar achado, análogo ao da coluna
*Access time* da Tabela 1, que ficou 100% herdada.

## Camada (0.8)

- **SATA 1.0 / 2.0 / 3.0:** Barramento local.
- **eSATA:** *Fator de forma / conector* — é a classificação que a própria
  0.8 já dá a ele. Não é uma revisão nova da norma: é o mesmo SATA com outro
  conector, e por isso a 0.15 não pede desmembramento por geração aqui.
- **SATA Express:** *Fator de forma / conector*. Não está nomeado na tabela da
  0.8, mas é o mesmo caso do eSATA — define conector e cabeamento, não
  protocolo.

## SATA Express — o que a linha realmente descreve

**A taxa da linha não é de SATA: é de PCIe.** O conector entrega ou duas
portas SATA ou duas pistas PCIe, e é do lado PCIe que vêm os 1.000 a
1.969 MB/s. A linha, portanto, **depende do bloco 2d** — se as taxas de PCIe
mudarem lá, esta muda junto. Anotado para manter as duas coerentes.

**Status comercial:** nunca chegou a volume. As portas sumiram das
placas-mãe e o mercado foi para M.2 e NVMe. Entra na tabela porque o enunciado
lista, **marcada como obsoleta**, conforme a 0.8 já determinava.

## Pendências deste bloco

1. **Hot-plug do SATA Express** — não encontrado; trava o rótulo de
   portabilidade da linha.
2. **Distância máxima do SATA Express** — não encontrada.
3. **eSATA a 6 Gbit/s:** a página da SATA-IO nomeia só Gen1m e Gen2m (1,5 e
   3,0 Gbit/s). Implementações a 6 Gbit/s sobre o mesmo conector existem no
   mercado, mas **não foram confirmadas na fonte primária** — por isso a
   linha publica 150–300 MB/s, e não 600.
4. **Comprimento do cabo SATA interno (1 m)** veio de fonte secundária; a
   página da SATA-IO consultada não fixa o valor.

