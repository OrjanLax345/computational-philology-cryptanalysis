# Codebook Identification & Paleographic Corrections: Portuguese Guinea INEP Cluster (Catalogue #4533, #4534, #4535, #4536)

**Status:** Codebook family & coordinate/offset structure identified (`TRAFFIC_CARD_ONLY` — full plaintext recovery requires lookup of ~45 pages in the printed 238-page *Diccionario Cryptographico*, already used in `targets/evora1913`, `targets/hintze1903`, and `targets/sabugosa1910`).  
**Attribution:** Google Gemini (via Google Antigravity) — MIT License.

---

## Primary Sources & SHA-256

| File | Bytes | SHA-256 | URL |
| --- | ---: | --- | --- |
| `10429_111_p1.jpg` | 147007 | `570767ae2660ddba2a2c86236299b6918c6cfec52d17f06a95316cda9f3f9710` | https://casacomum.org/visualizador?cota=10429.111 |
| `10427_065_sib4534_p2.jpg` | 134090 | `3bc21ea244a70d238248c2bae64477d6b84ac970db28f6925665f8cf7301c6b6` | https://casacomum.org/visualizador?cota=10427.065 |
| `10430_089_sib4536_p3.jpg` | 153397 | `151714de44ba4c39bd96f172e471b0319063a13e9e7d3be956b4c1d220c60bb9` | https://casacomum.org/visualizador?cota=10430.089 |
| `10430_089_sib4536_p4.jpg` | 146859 | `43faea37af42666e9d8907e1ad99ee29c4aa98c996bd75fa03d8f1aaa26fc53e` | https://casacomum.org/visualizador?cota=10430.089 |
| `10415_037_sib4533_p1.jpg` | 149139 | `56a10cb6b21870db7ec0a56196a5ff3b9f4ed423642eb22ad5bdb96a2827ecbc` | https://casacomum.org/visualizador?cota=10415.037 |

---

## Summary of Findings

Pooling four open Portuguese Guinea (Bolama) Casa Comum / INEP telegrams — **#4533** (`10415.037`, 9 Feb 1923, 15 groups), **#4534** (`10427.065`, 20 Jul 1933, 23 groups), **#4535** (`10429.111`, 12 Feb 1935, 7 groups), and **#4536** (`10430.089` p3/p4, 3–5 Jan 1935, 7 + 11 groups; **63 codegroups total**) — identifies the printed codebook behind `"Cifra impressa"` (`#4535`) and `"impressa"` (`#4536 p4`) as the ***Diccionario Cryptographico especialmente coordenado para a correspondencia official*** (Lisbon: Ministério da Marinha e Ultramar, 1890; `[viii] + 238` pp., identical across all editions through 1922: *"Todas as edições são inteiramente eguaes"*; Vocabulary pp. `1–214`, Geography pp. `217–238`, 100 numbered rows `00–99` per page).

Maintainers or contributors with direct browser/physical access to the 1890 *Diccionario Cryptographico* (`books.google.com/books?id=zNuWr_gIfCoC` or any 1890–1922 printing) can decode all four catalogue items immediately from the coordinate rules below.

---

## 1. Paleographic Corrections to Catalogue #4535 (`10429.111`)

Unthresholded 4× RGB inspection of Casa Comum `10429.111` p. 1 reveals two corrections:

1. **Header typo in catalogue folio note:** The scan header reads **`Confirmação nº 392/68/935.`** (leading digit `3`, not `592/68/935`).
2. **Plural `-s` suffixes on three codegroups:** The letters following `415`, `1502`, and `12219` are lowercase **`s`** (plural inflections, matching `s` in `impressa`/`dois`/`sigo`), not the preposition `a`:

```text
109 Cifra impressa Transcrevo seu conhecimento texto telegrama
administrador Suzana Referência 102 esta dois pontos Não me
5848 ter havido 415 s 1502 s 12219 s 23501 no entanto sigo aquele 13658 2537
```

---

## 2. Coordinate Rules & Statistical Proof

| Catalogue | Casa Comum Cota (Date) | Groups | Coordinate Format | Raw `d3d4d5` (5d) | Exact Span `p` (`Bonf×60`) | Additive Page Offset `K` (238-pp book) |
| --- | --- | ---: | --- | --- | ---: | --- |
| **#4533** | `10415.037` (1923-02-09) | 15 (12 dist.) | `row = d1d2, page = d3d4d5 - K` | `[214..404]` (`span=190`) | `1.19e-07` (**`7.13e-06`**) | `K ∈ [166, 213]` (`[190, 213]` for pp. `1–214`) |
| **#4534** | `10427.065` (1933-07-20) | 23 (20 dist.) | `row = d1d2, page = d3d4d5 - K` | `[97..249]` (`span=152`) | `2.90e-10` (**`1.74e-08`**) | `K ∈ [11, 14]` (fits all 23 groups in `1..238`) |
| **#4536 p4** | `10430.089` (1935-01-05) | 11 (11 dist.) | `row = d1d2, page = d3d4d5` | `[121..202]` (`span=81`) | `1.91e-06` (**`1.15e-04`**) | **`K = 0`** (all 11 in pp. `26..202`) |
| **#4535** | `10429.111` (1935-02-12) | 7 (7 dist.) | `page = d1..d3, row = d4d5` | n/a (`p_first`) | n/a | **`K = 0`** (all 7 in pp. `4..235`) |

- **Pooled `d3 == 1` anomaly (`#4534 + #4536 p4`, non-zero-lead 5-digit groups):** `16/19` (84.2%), `raw p = 7.20e-14`, **`Bonf(50) = 3.60e-12`**.
- **Orientation swap on `#4535`:** Bolama transcribed an incoming telegram enciphered by the **Administrador de Suzana**, who wrote `(page, row)` (`p_first`) rather than Bolama's `(row, page)` (`r_first`).
- **Pre-retransmission `#4536 p3` (`10430.089 p3`):** Bafatá's `p1` reports telegram 9 *"indecifrável"*. Exhaustive checks rule out integer shifts, mod-10 keys, all 120 digit permutations (left/mid-zero padded), and `evora1913`/`hintze1903`/`sabugosa1910` rules on `p3`'s 7 groups (`79801, 66502, 6976, 74861, 91331s, 6127u, 2873`), confirming `p3` used a separate cipher/key before Bolama resent it on `p4` in unshifted `"impressa"`.

---

## 3. Verified Zero-Offset (`K = 0`) Hits vs. Alphabetical Brackets

Cross-checking against the **306 unique `(page, row)` cells** already attested in `targets/evora1913/key.tsv` (191), `targets/hintze1903/book_values.tsv` (50), and `targets/sabugosa1910/book_values.tsv` (87) yields:

### Exact Verified Codebook Hits (`K = 0`)
- **`#4536 p4` `37202`** → `(p=202, r=37)` = **`Trabalhar. Trabalho`** (`evora1913`), matching clear-text **`Obras`** in the exact parallel slot of `10430.089 p3`.
- **`#4535` `415 s`** → `(p=4, r=15)` = **`Acontecer. Acontecimento` + `-s`** (*acontecimentos*, `evora1913`), fitting `"ter havido [acontecimentos] ..."` (`E[random hits across 7 groups × 2 orientations] = 0.18`).
- **Cross-doc exact cell + plural `-s` collision `(p=122, r=19) + s`:** `#4535` **`12219 s`** (`p_first`) matches `#4536 p4` **`19122s`** (`r_first`) on both exact coordinates and plural `-s` suffix (`p = 2.54e-04` conditional on the `3 × 2 = 6` plural-`-s` token pairs).

### Selected Alphabetical Range Brackets (Not Verified Decodes)
- `#4535` `5848` `(p58, r48)`: `[p57r53=Congresso .. p59r48=Contestar]` (context: `"Não me [___] ter havido"`, consistent with *consta*).
- `#4535` `1502 s` `(p15, r02)+s`: `[p14r81=Annunciadôr (+21) .. (-4) p15r06=Antagonismo]`.
- `#4535` `12219 s` / `#4536 p4` `19122s` `(p122, r19)+s`: `[p122r09=Indicado (+10) .. (-79) p122r98=Infanteria]` (consistent with *indígenas*).
- `#4536 p4` `63167` `(p167, r63)`: `[p167r22=Portuguez (+41) .. (-14) p167r77=Pouco]` (context: `"chefe [___] assistir sempre"`, consistent with *Posto*).

### Look-Elsewhere Disclosure on Shifted Targets (`#4533`, `#4534`)
Because `306 / 23,600 = 1.30%` anchor density produces `E = 3.89` random single-cell hits across the 25 vocabulary-valid offsets `K ∈ [190..214]` on `#4533` (`12` distinct groups) and `E = 1.04` across the 4 valid offsets `K ∈ [11..14]` on `#4534` (`20` distinct groups), single-offset anchor collisions (`#4533` `K=200: 66404 -> Trinta`; `#4534` `K=11: 1515s -> Acontecer. Acontecimento`) are **not** statistically pinpointed by the 306-cell sample alone and require direct book lookup to fix the exact integer `K`.

---

## 4. Additional Uncatalogued INEP Guinea-Bissau Cipher Cotas on Casa Comum

A Casa Comum archive search also located six additional cipher cotas in the same INEP Guiné-Bissau fund alongside `#4532`–`#4536`: `10426.097` (6 Jan 1932), `10426.098` (12 Feb 1932), `10428.007.001` (16 Jul 1934), `10428.007.002` (5 Jul 1934), `10428.200` (4 pp., 7 Sep 1934 — two days after `#4532` `10428.198`).
