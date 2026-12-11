# Coleta — bloco 2a (Família USB)

Coleta em 06/09/2026. Dado de especificação, não de mercado — a janela de
cotação da 0.4 não se aplica a esta tabela.
Órgão normalizador: **USB-IF**. Fontes nº 51–57 do `GUIA.md`.

Refeito em 06/09 sob as decisões **0.13** (duas colunas de taxa), **0.14**
(portabilidade derivada de dois fatos), **0.15** (uma revisão, uma linha) e
**0.16** (tunelamento não gera camada dupla). A versão anterior agrupava
1.x / 2.0 / 3.x / USB4 em quatro linhas; agora são **sete**.

## Convenções aplicadas aqui

- `MB/s = 10⁶ bytes/s` (0.5). Toda taxa da USB-IF é publicada em bit/s.
- **Sinalização** = valor da norma ÷ 8.
- **Pós-codificação** = sinalização × razão da codificação de linha.
  8b/10b → ×0,8. 128b/132b e 64b/66b → ×32/33 (as duas razões são idênticas).
- Portabilidade (0.14) = hot-plug previsto? + conector externo previsto?

---

## As sete linhas

| # | Linha | Ano | Sinalização | ÷8 → MB/s | Codificação | Pós-cod. |
|---|---|---|---|---|---|---|
| 1 | USB 1.x | 1996 (1.0) / 1998 (1.1) | 12 Mbit/s (FS) | **1,5** | NRZI + bit stuffing | **1,5** |
| 2 | USB 2.0 | 2000 | 480 Mbit/s | **60** | NRZI + bit stuffing | **60** |
| 3 | USB 3.0 | 2008 | 5 Gbit/s | **625** | 8b/10b | **500** |
| 4 | USB 3.1 | 2013 | 10 Gbit/s | **1.250** | 128b/132b | **1.212,1** |
| 5 | USB 3.2 | 2017 | 20 Gbit/s (2 pistas) | **2.500** | 128b/132b | **2.424,2** |
| 6 | USB4 v1.0 | 2019 | 40 Gbit/s (2 pistas) | **5.000** | 128b/132b | **4.848,5** |
| 7 | USB4 v2.0 | 2022 | 80 Gbit/s | **10.000** ⚠ | PAM-3 (11b/7t) | **não encontrado** |

Contas, todas reconferidas: `5e9÷8÷1e6 = 625` · `625×0,8 = 500` ·
`1250×32/33 = 1212,1` · `2500×32/33 = 2424,2` · `5000×32/33 = 4848,5`.

⚠ **Ressalva da linha 7 (registrada na 0.13).** Não foi possível determinar se
os 80 Gbit/s do anúncio são taxa de sinalização ou taxa já codificada. Com
PAM-3 a 11b/7t e ~25,6 GBd por pista, `25,6 × 11/7 ≈ 40,2 Gbit/s` por pista
sugere que já sejam codificados. Se for esse o caso, os 10.000 MB/s são um
**teto**, não a sinalização. A célula pós-codificação declara "não
encontrado" — posição honesta nas duas hipóteses.

**Coincidência que parece erro e não é:** USB 3.2 e o modo Gen 2×2 do USB4
dão os mesmos 2.424,2 MB/s, porque 128/132 e 64/66 são a mesma razão (32/33).

## Portabilidade (0.14)

| Linha | Hot-plug na norma | Conector externo na norma | Rótulo |
|---|---|---|---|
| Todas as sete | **sim** — anexação e remoção dinâmicas desde o USB 1.0 | **sim** — Tipo A/B (1.x–3.x), USB-C (3.x e USB4) | **Alta** |

A coluna não discrimina **dentro** do USB, e é esperado: a família inteira é o
caso de portabilidade máxima da tabela. Ela passa a discriminar nos blocos
2c (SCSI paralelo, SAS) e 2d (M.2, PCIe em slot).

## Latência

**Não encontrada, nas sete linhas.** A USB-IF não publica grandeza de latência
de link, ao contrário de Fibre Channel e InfiniBand. O que existe é o
intervalo de agendamento — frame de 1 ms em Low/Full Speed, microframe de
125 µs em High Speed —, que é **granularidade de polling, não tempo de
acesso**, e por isso fica em nota e não preenche a célula. Preenchê-la com
isso repetiria o erro nº 2 do `postmortem.md`, onde uma fórmula de CAS
latency foi apresentada como access time da RAM.

## Distância máxima

| Linha | Valor | Natureza |
|---|---|---|
| USB 1.x | 5 m/segmento (3 m em Low Speed); ~30 m com 5 hubs em cascata | de norma |
| USB 2.0 | 5 m/segmento; ~30 m com 5 hubs | de norma |
| USB 3.0 / 3.1 / 3.2 | **não fixada pela norma**; ~3 m em cobre passivo AWG 26 a 5 Gbit/s | prática de fabricante |
| USB4 v1.0 | ≤ 0,8 m em cabo passivo (Gen 3×2) | de norma |
| USB4 v2.0 | ≤ 0,8 m em cabo passivo (reaproveita o cabo Gen 3); cabo ativo de 80 Gbit/s definido na v2.0 | de norma |

Para USB 3.1 e 3.2 não publico número prático: o limite encolhe com a taxa,
mas não achei fonte que o fixe, e estimá-lo seria inventar.

## Modos que ficaram em nota, não em linha (0.15)

- **USB 1.x:** Low Speed, 1,5 Mbit/s = 0,1875 MB/s.
- **USB 2.0:** teto de transferência *bulk* = `13 × 512 B ÷ 125 µs` =
  **53,248 MB/s**. É overhead de **protocolo**, não de codificação de linha —
  por isso não entra na coluna pós-codificação.
- **USB4 v1.0:** modo Gen 2×2, 20 Gbit/s, codificação 64b/66b → 2.424,2 MB/s;
  cabo passivo ≤ 1 m, ativo < 5 m. Não gera linha porque repete um número já
  publicado na linha do USB 3.2.
- **USB4 v2.0:** modo assimétrico de 120/40 Gbit/s.
- **USB 3.2, modo Gen 1×2:** duas pistas de 5 Gbit/s em 8b/10b, 800 MB/s
  pós-codificação — modo real da mesma revisão, **excluído das diretrizes de
  marketing da USB-IF em fev/2019**. Definido na norma e desencorajado pelo
  próprio órgão. *(Acrescentado em 06/09 pela conferência independente: a
  primeira versão citava só o Gen 2×2, aplicando a regra da 0.15 de forma
  inconsistente dentro do próprio bloco.)*
- **Renomeações da USB-IF:** o mesmo silício de 5 Gbit/s já se chamou USB 3.0,
  3.1 Gen 1 e 3.2 Gen 1×1; o de 10 Gbit/s, 3.1 Gen 2 e 3.2 Gen 2×1. As três
  linhas separadas tornam isso visível.

## Camada (0.8 e 0.16)

Todas as sete: **Barramento local**. O tunelamento de PCIe e DisplayPort pelo
USB4 fica em Observações e **não** gera segundo valor — a hipótese de camada
dupla foi levantada aqui e descartada pela 0.16.

## Pendências deste bloco

1. **Taxa pós-codificação do USB4 v2.0** — depende de estabelecer a eficiência
   do PAM-3 a 11b/7t, não obtida em fonte acessível.
2. **Codificação do USB4 Gen 3×2 (128b/132b)** vem de fonte secundária
   (Wikipedia, fonte 57). O valor de 4.848,5 MB/s é derivação aritmética dela,
   com a fórmula acima — não é mais "estimativa por analogia" como na versão
   anterior, mas segue pendente de conferência contra o PDF primário.
3. **Especificações completas da USB-IF (USB 3.2 Rev 1.1 e USB4 v2.0)** não
   lidas na íntegra — exigem aceite de licença no site. Os números vêm de
   comunicados oficiais e de fonte secundária cruzada.

