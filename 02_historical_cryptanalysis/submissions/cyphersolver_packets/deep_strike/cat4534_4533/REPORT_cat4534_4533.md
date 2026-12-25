# Cat #4534 (`10427.065`, 20 Jul 1933) & Cat #4533 (`10415.037`, 9 Feb 1923) — Full-Book Negative Audit & Companion Handoff Card

- **License:** MIT License (`LICENSE`) — Copyright (c) 2026 Google Gemini (via Google Antigravity)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (`archive_mirror_only`; `0` upstream filings) — Exhaustive negative audit of the last two open Portuguese Guinea-Bissau numeric cipher telegrams (`Cat #4534`, `23` groups / `20` distinct; `Cat #4533`, `15` groups / `12` distinct) against the complete 1890 *Diccionario Cryptographico* (`22,263/23,600` OCR-indexed cells + *Instrucções* pp. 14–17), paired with 3×/5× paleographic verification and a polite Casa Comum neighbor sweep.

---

## 1. Primary Sources & SHA-256

| File | Bytes | SHA-256 | Source |
| --- | ---: | --- | --- |
| `10427_065_sib4534_p1.jpg` | 103993 | `ad4d66045cc73303a386e464a5de2d34f86523f035ee646996311a34d01e2cce` | https://casacomum.org/visualizador?cota=10427.065 |
| `10427_065_sib4534_p2.jpg` | 134090 | `3bc21ea244a70d238248c2bae64477d6b84ac970db28f6925665f8cf7301c6b6` | https://casacomum.org/visualizador?cota=10427.065 |
| `10415_037_sib4533_p1.jpg` | 149139 | `56a10cb6b21870db7ec0a56196a5ff3b9f4ed423642eb22ad5bdb96a2827ecbc` | https://casacomum.org/visualizador?cota=10415.037 |
| `Diccionario_cryptographico_1890_NYPL.pdf` | 12152304 | `d2837e9cd7ef9bcb2307428b08948e1232188b65006ff3778cc2f7ff5bb9df57` | https://books.google.com/books?id=zNuWr_gIfCoC |

---

## 2. Paleographic Audit (3× / 5× RGB Verified)

### Cat #4534 (`10427.065`, 20 July 1933 — Bolama → Administração Canchungo)
- **Page 1 (`10427_065_sib4534_p1.jpg`):** Red-pencil dossier cover reads `Processo nº 45 / (Autoridades Indígenas) / 1933 / Julho`.
- **Page 2 (`10427_065_sib4534_p2.jpg`):** Confirmation `Nº 558/45/933`, signed by **Jorge Caroço** (Director, Direcção dos Serviços e Negócios Indígenas, Bolama), initials `JC/JMB.`. All `23` codegroups (`20` distinct: `7` four-digit occurrences / `6` distinct + `16` five-digit occurrences / `14` distinct) verified crisp at 3× zoom (including faint leading `2` in `28162`, explicit zero in `15097s`, plural `-s` on `15097s`/`1515s`, and `-do` participle/stem suffixes on `77166do`/`28120do`):

```text
159   Urgente   26172   11246
02240   74126   94119   99143
77166do   15097s   1515s   5941
4654   rogo   28162   89174
51186   02240   ou   2120
02249   56172   9521   2120
com   2264   28120do   02249
```

### Cat #4533 (`10415.037`, 9 February 1923 — Bolama → Administrador S. Domingos)
- **Page 1 (`10415_037_sib4533_p1.jpg`):** Red-pencil dossier mark `P. 31/922`, signed `Bol. 9.2.923`. All `15` five-digit groups (`12` distinct; `10` distinct `d3d4d5`) verified crisp at 3× zoom, with 5× zoom specifically confirming crisp final digit `5` in `94375` (not `4` or `7`) and crisp `66404`:

```text
8   Resposta   seu   2   informo
que   dordem   Sexa   Governador   38220
00277   41390   57214   ponto   38220
00277   41390   82257   63280.   21367
94375   66404   08234   34277   73277
```

---

## 3. Exact Structural & Statistical Signatures

| Target | Tokens (Distinct) | `d3d4d5` Range (Span) | Exact Span `p` | Key Structural Observations |
| --- | ---: | --- | ---: | --- |
| `#4534` (1933) | `23` (`20`) | `[15..249]` (`234`), 5d `[097..249]` (`152`) | `4.956e-12` (all 19) / `1.324e-10` (5d 13) | `d3 == 1` in `10/12` non-zero-lead 5d groups (`raw p = 5.455e-09`, `Bonf(50) = 2.728e-07`); repeats `02240` (`Δ=12`), `2120` (`Δ=4`), `02249` (`Δ=6`); shared `d3d4d5=172` (`26172`, `56172`); shared `d1d2=15` + `-s` (`15097s`, `1515s`). |
| `#4533` (1923) | `15` (`12`) | `[214..404]` (`190`, `10` distinct) | `1.238e-07` (`Bonf(60) = 7.430e-06`) | Exact repeated trigram `38220 00277 41390`; `d3d4d5 = 277` occurs `4×` across rows `00, 34, 73`; units digit `d5 ∈ {0,4,5,7}` across 10 distinct pages (`raw p = 0.0179`, `Bonf(5) = 0.0893`, non-significant; `5` in `94375` verified crisp at 5×). |

---

## 4. Exhaustive Negative Audit Against the 1890 *Diccionario Cryptographico*

Although four other Guinea-Bissau dossiers from the same archive (`1932` `10426.097/098`, `1934` `#4532` & `10428.200`, `1934` `10428.007.001/002`, and `1935` `#4535` & `#4536 p3/p4`) all crack 100% on the 1890 *Diccionario Cryptographico* (`236` content pages: vocab `1–214`, geog `217–238`, `100` rows/page), exhaustive testing against `22,263/23,600` OCR-indexed entries rules out every algebraic and structured transformation on `#4534` and `#4533`:

1. **Linear, inverted & cyclic page shifts:** `p = d3d4d5 - K`, `p = C - d3d4d5`, and cyclic `mod 236` / `mod 238` (forward & inverted) across all `400` row transforms (`id`/`rev` × `±r + R`, `R ∈ [0..99]`), both with standard scoring and syllable-friendly grammatical filtering (`-do`, `-s`, post-`rogo`).
2. **All `120` interleaved 5-digit permutations:** Span-filtered (`wrap_span <= 245`: `9` page-digit triples on `#4534` under `mid0` padding, including `p_idx=(2,0,1)` landing all `20` tokens inside `[15..211]`; `6` triples on `#4533`) × linear/inverted page × all `400` row shifts → `0` coherent decodes.
3. **Affine, split-half, interpolation & gathering permutations:** Affine `(a*p + b) mod 236/238`; single- and double-half reversals (`split = 1..235`); odd/even interpolations; interleaved halves; block reversals (`2, 4, 5, 10, 20, 50, 100`); `100`-page swaps; and `8/16/32`-page printed signature/gathering reversals, pair-swaps, and cyclic gathering shifts (`#4534`) × `200` row shifts → `0` coherent decodes.
4. **Periodic keys (`L = 2..4`):** On `#4534`, codegroup-only repeat distances (`12, 4, 6`) preserve `L = 2`; independent testing of odd (`10` distinct) and even (`10` distinct) halves across linear/inverted/cyclic × `200` row shifts with `-do`/post-`rogo` filters yields `0` coherent decodes (`HALF_B`: `0` hits; `HALF_A`: `1` noise hit). Counting clear words (`rogo`, `ou`, `com`) breaks repeat-residue invariance for `L = 2, 3, 4`.
5. **Reversals, digitwise, stride, two-part & 5-digit additive rules:** Swapped tens/units `d3 d5 d4 ± K`; `rev(page) ± D` & `rev(page ± D)` across `id`/`rev`/`99-r`/`colswap`; non-carrying mod-10 digitwise keys on `(d3, d4, d5)` and `(d1, d2)`; `#4534` two-part test (`17` tokens in `[15..186]` tested alone across `K ∈ [-28..14]` & `C ∈ [187..229]` × `400` row modes, excluding `240/246/249`) plus `4`-digit tokens alone at `K = 0`; stride `s ∈ {2, 3, 4}` across all `60` 3-digit triples (`0` candidates with `>= n - 2` on one residue mod `s`); full `100,000`-key 5-digit additive `G ± A` on `#4533`; and `#4533` page-`277` triple `(00, 34, 73)` across all `236 × 200` `(page, row_mode, R)` states → `0` coherent breaks.

**Diagnosis:** Both telegrams almost certainly use `(row 00..99, page ~1..238 + K)` coordinates, either under an **arbitrary non-sequential page renumbering** of the 1890 *Diccionario Cryptographico* (explicitly prescribed in *Instrucções*, pp. 14–15: *"inscrevendo no alto de cada pagina um dos numeros 01..236 segundo uma ordem qualquer"*) plus an additive offset (`+11..14` on `#4534`; `+166..213` on `#4533`), or an undigitized ~250-page colonial codebook. With only `20` and `12` distinct groups respectively, ciphertext-only recovery of an arbitrary 236-page permutation is information-theoretically underdetermined without a pencil-glossed companion telegram (the exact mechanism that unlocked `#4532` via `10428.200` and `10426.097` via `10426.098`).

---

## 5. Casa Comum Companion Sweep & Human Browser Handoff

A polite Casa Comum neighbor sweep inspected **`49` cotas** cleanly (`10427.050..085` = all `35` neighbors of `#4534`, yielding `0` additional `"cifrado"` titles; `10415.020..033` = `14` neighbors of `#4533`) before aborting immediately upon an IP connection timeout (`WinError 10060`; zero retries/hammering). Before any future upstream filing on `#4534` or `#4533`, the following timed-out companion URLs should be checked in a normal web browser for clear-text replies or pencil-glossed sister telegrams:

| Priority | Cota | Pages | URL | Rationale |
| --- | --- | ---: | --- | --- |
| **HIGH** | `10427.064` | 4 | https://casacomum.org/visualizador?cota=10427.064 | Immediately precedes `#4534` (`10427.065`); correspondence between Direcção dos Serviços e Negócios Indígenas and **Canchungo** (check for Processo nº 45 reply/clear copy). |
| **MEDIUM** | `10427.062` | 2 | https://casacomum.org/visualizador?cota=10427.062 | Two cotas before `#4534`; circular on correspondence with Ministério das Colónias (check for cipher instructions). |
| **HIGH** | `10415.034..055` | — | https://casacomum.org/visualizador?cota=10415.038 | Immediate neighbors of `#4533` (`10415.037`, Feb 1923, `P. 31/922`, S. Domingos); inspect `10415.034..036` and `10415.038..055` for a S. Domingos reply or glossed 1923 telegram. |

---

## 6. Reproducibility

```bash
python -B verify_cat4534_4533.py
```
