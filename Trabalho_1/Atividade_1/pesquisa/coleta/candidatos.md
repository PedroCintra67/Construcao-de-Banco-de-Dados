# Candidatos por linha — Tabela 16.1 atualizada

> **Seleção fechada em 05/09/2026.** As linhas escolhidas estão marcadas com ✅ abaixo. Coleta de números em `tabelas.md`.

Rodada de seleção da Etapa 1, feita em 05/09/2026. **Nenhum número desta
página é definitivo** — servem para escolher o produto de cada linha. A coleta
com fonte e data acontece depois da escolha, em `tabelas.md`.

Critério herdado da fonte (nota `*` da Tabela 16.1): *"commercially available
popular units"* — unidades de mercado principal, não os extremos do catálogo.
Restrição da decisão 0.2: cada linha precisa ser uma **linha de produto com SKU
identificado** e pelo menos duas capacidades.

---

## 1. Main Memory — RAM
> Livro: 4 GB–1 TB · 30 ns · 35 GB/s · $100–$20K

| # | Candidato | A favor | Contra |
|---|---|---|---|
| ✅ **b** | **DDR5 ECC RDIMM de servidor**, 16/32/64/96/128 GB | É a memória onde um SBD real roda — o *buffer pool*. Alinha a linha com Exos M, LTO-10 e Scalar i3, já escolhidos no mesmo nível. Uma família cobre 5 capacidades, atendendo melhor à decisão 0.2. Chega mais perto do 1 TB da faixa original. Preço público existe (lojas de servidor, páginas de `$/GB`) | Não é "unidade popular" na leitura mais literal do livro |
| a | DDR5 desktop, DDR5-6000 CL30, 32/64/96 GB | Leitura literal de *"popular units"*; mais fácil de o leitor conferir | Faria da RAM a única linha consumidor entre as de infraestrutura, e a menos relevante para a disciplina, numa tabela sobre parâmetros de SGBD |

**Escopo decidido (05/09), após reconsideração:** a linha é **RDIMM de
servidor**. O kit de desktop entra como **ponto de comparação na seção de
análise**, não na tabela — mostra o prêmio de ECC/registered e que a escassez
de DRAM atingiu os dois níveis.

> A primeira decisão desta linha foi *desktop*, revertida no mesmo dia. O critério que faltava: o documento é sobre o Gerente de Armazenamento de um SBD, e a RAM que importa nesse contexto é o buffer pool. A objeção que sustentava o desktop — "RDIMM não tem preço público" — não sobreviveu à verificação.

**Convenção de banda desta linha:** **por módulo** (MT/s × 8 bytes), com nota
declarando a banda agregada de uma plataforma típica. Os `35 GB/s` do livro
quase certamente são de plataforma multicanal, não de um módulo; plataformas de
servidor hoje têm 8 a 12 canais. Sem a convenção declarada, a célula não é
atribuível ao SKU que a decisão 0.2 exige.

## 2. Flash Memory — SSD
> Livro: 64 GB–1 TB · 50 µs · 750 MB/s · $50–$600

| # | Candidato | A favor | Contra |
|---|---|---|---|
| ✅ **a** | **Samsung 9100 PRO** (PCIe 5.0 ×4, M.2 2280), 1/2/4/8 TB, ~14.800 MB/s leitura e ~13.400 MB/s escrita | Sucessor direto do nicho "NVMe consumer popular"; **publica leitura E escrita**, que é o que a coluna dividida exige; 4 capacidades | Pico com cache SLC — exatamente o caso da nota de sustentado da decisão 0.5 |
| b | SSD enterprise U.2 (Solidigm, Kioxia) | Mais próximo do uso em SBD | Foge de "unidade popular"; preço por cotação |

## 3. Flash Memory — USB stick
> Livro: 4 GB–512 GB · 100 µs · 50 MB/s · $2–$200

| # | Candidato | A favor | Contra |
|---|---|---|---|
| ~~a~~ | ~~Kingston DataTraveler Max~~ | — | **❌ Fora de linha.** Ver `coleta/coleta-1a.md` |
| ✅ **d** | **SanDisk Extreme PRO USB-C, SDCZ890**, 256 GB/512 GB/1 TB/2 TB, 1.000/900 MB/s | Geração corrente e ativa no site do fabricante; publica leitura e escrita; quatro capacidades | O fabricante o classifica na família *Solid State Flash Drive* |
| b | SK hynix Tube T31 / Adata SC750 / Buffalo SSD-PUT | Mais rápidos | São **SSD com ponte USB**, não pen drive: embaralham a fronteira com a linha 2 |

**Ponto de autoria:** boa parte do que hoje se vende como "flash drive" é um SSD
em miniatura. Manter esta linha como pen drive genuíno preserva a distinção que
a tabela do livro fazia entre as linhas 2 e 3.

## 4. Magnetic Disk
> Livro: 400 GB–8 TB · 10 ms · 200 MB/s · $70–$500

| # | Candidato | A favor | Contra |
|---|---|---|---|
| ✅ **a** | **Seagate Exos M 30 TB (HAMR)** | Datasheet Exos publica *average seek* e *average latency* — os dois componentes que a decisão 0.7 precisa para derivar o access time | Enterprise, não consumidor |
| b | **Seagate Exos 36 TB** | Maior HDD disponível | **Verificar se é SMR** — se for, tem penhasco de escrita e o número de banda muda de sentido |
| c | Seagate IronWolf Pro 30 TB / WD Red Pro | Mais perto de "popular" | Datasheet às vezes menos completo |

## 5. Optical Storage
> Livro: 50 GB–100 GB · 180 ms · 72 MB/s · $100

**Esta linha é o achado da rodada.** A categoria está em retirada comercial:

- **Sony encerrou o Optical Disc Archive.** Produtos marcados como
  descontinuados em 2023; em 2024 a Sony confirmou que a linha não terá
  desenvolvimento adicional. Era o produto óptico de arquivamento por
  excelência (Gen 3: 5,5 TB por cartucho, 375 MB/s leitura, 187,5 MB/s escrita).
- **Sony anunciou em 2024 a saída gradual da produção de Blu-ray gravável.**

| # | Candidato | A favor | Contra |
|---|---|---|---|
| ✅ **a** | **BDXL 100 GB** (Verbatim M-DISC) + gravador corrente (Pioneer) | Bate exatamente a faixa 50–100 GB do livro; ainda comercializado | Velocidade em múltiplos "x", exige conversão declarada |
| b | Declarar a camada óptica de arquivamento comercialmente extinta | Honesto e é resultado | O enunciado pede um exemplo disponível |

**Recomendação:** (a) preenche a linha, e a retirada da Sony vira análise. As
duas coisas cabem juntas.

## 6. Magnetic Tape
> Livro: 2,5 TB–8,5 TB · 10 s–80 s · 40–250 MB/s · $2,5K–$30K

| # | Candidato | A favor | Contra |
|---|---|---|---|
| ✅ **a** | **LTO-10** — 30 TB nativo / 75 TB comprimido, lançado em 2025 | Geração corrente; cartucho com preço público em revendedor autorizado | Drive novo, preço alto |
| b | LTO-9 — 18 TB nativo | Mais maduro, preço mais estabelecido | Não é a geração corrente |

> A especificação LTO-10 anunciada pelo consórcio previa até 40 TB nativos; o
> produto entregue é de 30 TB. Vale conferir a discrepância na coleta.

**Observação sobre a faixa de preço do livro.** `$2,5K–$30K` para 2,5–8,5 TB não
pode ser preço de cartucho — um cartucho LTO-6 custava dezenas de dólares em
2014. Essa faixa é preço de **drive ou autoloader**. Ou seja: o próprio livro
precificou **mídia** na linha óptica ($100) e **hardware** na linha de fita, sem
declarar a diferença. Reforça a decisão 0.6.

## 7. Tape jukebox
> Livro: 25 TB–2.100.000 TB · 10 s–80 s · 250 MB/s–1,2 PB/s · $3K–$1M+

| # | Candidato | A favor | Contra |
|---|---|---|---|
| ✅ **a** | **Quantum Scalar i3**, 25 a 400 slots, LTO-9 | **Preço de lista público em revendedor autorizado** — atende ao nível 1 da regra de escape da 0.4. 25 slots LTO-9 ≈ 450 TB nativos; escala até 400 slots, dando faixa natural | Preço de revendedor, não do fabricante |
| b | HPE MSL / Spectra Logic | Alternativas | Preço tipicamente por cotação |

A linha **não** vai ficar vazia, ao contrário do previsto.

---

## Dois achados a levar para o relatório

### A. Crise do DRAM de 2026 contradiz o livro

Kits DDR5 de 32 GB que custavam perto de **$100** estão listados hoje entre
**$399 e $479**. Causa: demanda de data center para IA deslocou a produção de
DRAM; escassez global, com previsão de alívio só em 2027.

O impacto vai além da célula. O livro afirma, na mesma página da Tabela 16.1:
*"Cost of storage is generally going down at all levels of this hierarchy."*
Se o preço/KB da RAM **subiu** desde 2014, o trabalho tem um contraexemplo
documentado a uma afirmação explícita da fonte, com causa de mercado
identificada. É material de conclusão e de debate.

**Consequência metodológica:** a data da cotação deixa de ser formalidade e
passa a ser parte do resultado. Declarar com destaque.

### B. O livro trocou de critério entre linhas

Óptico foi precificado como **mídia** ($100 por disco); fita como **hardware**
($2,5K–$30K, faixa de drive). A tabela original mistura os dois critérios sem
declarar. É a justificativa empírica da decisão 0.6 — e uma pergunta afiada
para o debate.
