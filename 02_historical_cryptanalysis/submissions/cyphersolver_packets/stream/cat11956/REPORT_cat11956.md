# Catalogue #11956 — Limantour to Herzberg Effectenbank, Frankfurt Budget Telegram (7 July 1893)

- **Verdict:** `TRAFFIC_CARD_ONLY` (codebook-family & structural analysis; raw codebook meanings not recovered)
- **Catalogue ID:** `11956`
- **CEHM Archivo No.:** `248,108`
- **Shelfmark:** `CEHM-Carso, CDLIV.Copiadores.Ministro-I.1.Libro1.187`
- **Date:** `México, Julio 7 de 1,893`
- **Sender:** José Yves Limantour (signed `Pase / Limantour`)
- **Addressee:** `Herzberg Effectenbank`, Frankfurt am Main
- **Language:** English cleartext mixed with 3 German terms/names and 13 commercial/private codewords (14 occurrences)
- **AI Credit:** Google Gemini (via Google Antigravity)
- **License:** MIT License (Copyright (c) 2026)

## 1. Source Artifact & SHA-256 Digest

| File | Role | Format | Dimensions | Bytes | SHA-256 |
| --- | --- | --- | --- | ---: | --- |
| `CDLIV.Copiadores.Ministro-I.1.Libro1.187.0001.jpg` | Single-sided wet-transfer press-copy leaf (`.0002.jpg` HTTP 404) | JPEG | 1816x2393 | 1446146 | `b70694d82f2b80133771c7f072e7afd2fa160249bece54a8299672e6932db077` |

Source URL:
`https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/Copiadores/Ministro-I/1/Libro1/187/CDLIV.Copiadores.Ministro-I.1.Libro1.187.0001.jpg`

Neighbor-leaf sweep: Leaves `184`, `185`, `186`, `188`, `189`, and `190` all returned HTTP 200. Leaf `188` is marked `DOCUMENTO FALTANTE DE ORIGEN DE PROCEDENCIA`; leaves `184–186` and `189–190` are unrelated July 5 and July 7, 1893 Spanish letters with no clear-text parallel of the Herzberg telegram.

Prior-work sweep: Searching the local target repository tree returned only the catalogue index entry for `11956`; no prior transcription, codebook identification, or solution was found. Raw image and downloaded codebook text files are excluded from this text-only packet.

## 2. Verbatim Paleographic Transcription

Inspected directly at native `1816x2393` resolution plus `2x` contrast-enhanced line crops:

- **Header:** `México, Julio 7 de 1,893. / Herzberg Effectenbank.`
- **L1:** `Frankfurt Main- adducing oxgoad`
- **L2:** `promenade actionaer and remit sonneman`
- **L3:** `packsaddle splendid crop further. facing`
- **L4:** `deficit and fall silver government decreed`
- **L5:** `new duties profligacy homilies oppressing`
- **L6:** `opobalsam and ersparnisse opsiometer total`
- **L7:** `oracular opobalsam in total former budget`
- **L8:** `macrouran millions and if this reduction`
- **L9:** `not unspotted further reducing expenses.`
- **L10:** `toryism.`
- **Signoff:** `Pase / Limantour`

Paleographic ink notes:
- `T03` (`adducing`): small superscript caret/correction over `s`/`d` (`asducing -> adducing`).
- `T14` (`facing`) and `T47` (`expenses.`): localized dry press-transfer skips across the middle strokes; both words remain unambiguous in context and at `2x` contrast enhancement.

## 3. Token Classification & Structural Anomalies

All 48 body tokens are exported individually in `cat11956_groups.tsv`:
- `CLEAR_EN`: `29`
- `CODEWORD`: `14` occurrences (`13` distinct; `opobalsam` repeats at `T26` and `T32`)
- `CLEAR_DE_NAME`: `3` (`actionaer` = *Der Aktionär*, Frankfurt financial weekly; `sonneman` = Leopold Sonnemann / *Frankfurter Zeitung*; `ersparnisse` = German *Ersparnisse*, "savings/economies")
- `PROPER_NAME`: `2` (`Frankfurt`, `Main-`)

**Prefix clustering anomaly (`op-/or-`):**
Four of the 13 distinct codewords (`opobalsam`, `oppressing`, `opsiometer`, `oracular`), accounting for **`5/14` codeword occurrences** inside the budget-figures clause (`L5–L7`), fall in the narrow alphabetical prefix band `op-/or-`:
- Binomial tail at `p = 0.02`: `P(>=5/14) = 5.509e-06`
- Binomial tail at `p = 0.05`: `P(>=5/14) = 0.0004274`

Syntactically, the `L5–L8` clause surrounds those codewords with clear English/German fiscal anchors (`new duties ... [oppressing] [opobalsam] and ersparnisse [opsiometer] total [oracular] [opobalsam] in total former budget [macrouran] millions and if this reduction not [unspotted] further reducing expenses`), strongly indicating an alphabetical table block in the sender's private/commercial codebook for fiscal amounts, percentages, or budget categories — **not** raw mining-resolution entries.

## 4. Codebook Elimination Matrix (`47` Texts)

### Reproduced deterministically by `replay_cat11956.py`
Reads `cat11956_groups.tsv` and `cat11956_codebooks.tsv` (stdlib only) to verify all token counts, `op-/or-` binomial tail p-values, `Moreing` exact-hit union (`12/13`), and matrix maxima.

### Top Wordlist Overlaps (from `cat11956_codebooks.tsv`)

| Codebook file | Uniq words (5–14 chars) | Exact hits (/13) | Matched codewords |
| --- | ---: | ---: | --- |
| `newgeneralmining00morerich.txt` (Moreing & Neal 1891) | 41,197 | **9/13** | `adducing,opobalsam,oppressing,opsiometer,oracular,packsaddle,profligacy,promenade,unspotted` |
| `generalminingnew00morerich.txt` (Moreing & Neal 1905) | 41,275 | **9/13** | `adducing,opobalsam,oppressing,opsiometer,oracular,packsaddle,profligacy,promenade,unspotted` |
| `commercialteleg01meyegoog.txt` (Meyer 1880) | 14,054 | **7/13** | `oppressing,oracular,packsaddle,profligacy,promenade,toryism,unspotted` |
| `commercialteleg00meyegoog.txt` (Meyer 1880) | 16,955 | **7/13** | `oppressing,oracular,packsaddle,profligacy,promenade,toryism,unspotted` |
| `telegraphicminin00morerich.txt` (Moreing 1888) | 20,455 | **7/13** | `homilies,macrouran,opobalsam,opsiometer,oracular,packsaddle,toryism` |
| `standardtelegrap00shep.txt` (Shepperson 1881) | 15,433 | 5/13 | `oppressing,oracular,packsaddle,profligacy,promenade` |
| `abcuniversalco00clau.txt` (ABC 4th Ed. 1881) | 27,790 | 5/13 | `oppressing,oxgoad,profligacy,promenade,toryism` |
| `abcuniversalcom02thuegoog.txt` (ABC 4th Ed. 1880) | 33,029 | 5/13 | `oppressing,oxgoad,profligacy,promenade,toryism` |
| `telegraphiccodet00slatuoft.txt` (Slater 1888) | 22,969 | 4/13 | `oppressing,oracular,profligacy,promenade` |
| `WesternUnionTelegraphicCode.txt` (WU 1901) | 169,454 | 4/13 | `oracular,profligacy,promenade,unspotted` |
| `angloamericante00yorkgoog.txt` (Anglo-American 1891) | 29,834 | 3/13 | `oppressing,opsiometer,oracular` |
| `mcneillscodearra00mcnerich.txt` (McNeill 1895) | 56,736 | 3/13 | `promenade,oracular,toryism` |

**Note on semantic mismatch (exploratory manual checks outside `replay_cat11956.py`):**
Although the union of `Moreing 1888` (`7/13`) and `Moreing & Neal 1891` (`9/13`) covers `12/13` distinct codewords verbatim (`13/13` counting plural `Oxgoads`), manual definition spot-checks **rejected** every raw edition:
- **Moreing & Neal 1891:** `opobalsam` = "If he does not resign", `oppressing` = "Resolution appointing a committee of inquiry", `adducing` = "Account of all expenses on Revenue Account", `unspotted` = `25` (numerical table), `packsaddle` = salt entry.
- **Moreing 1888:** `homilies` = "Hydraulic mining", `opobalsam` = "Do not order", `opsiometer` = "Ore of fair grade", `oracular` = "The ore is getting poor (in)", `macrouran` = "Shall I (we) get it (them) made here", `toryism` = "Everything in train".
- **Meyer 1880:** `promenade` = `442`, `profligacy` = `417`, `oppressing`/`oracular` = month tables, `packsaddle` = "steamer to you".
- **ABC 4th Ed.:** `promenade` = "There is no prospect of its continuance", `toryism` = "Can secure the necessary tonnage".
- **Anglo-American 1891:** `16374 Oppressing` = "Begin operations", `16385 Opsiometer` = "Repeated operation(s)".

## 5. Verdict & Next Steps

The telegram's **context and cleartext skeleton are completely legible** (Limantour informing Frankfurt banker Herzberg at Effectenbank — and via him *Der Aktionär* and Leopold Sonnemann's *Frankfurter Zeitung* — about Mexico's July 1893 emergency fiscal decree, new duties, savings/`Ersparnisse`, and planned budget reductions in response to the deficit and falling silver). However, **none of the 47 tested commercial codebooks recovers coherent definitions** for the 13 codewords. It therefore appears to use a **private or un-scanned Effectenbank–Limantour commercial/banking code** sharing the late-19th-century English dictionary wordlist seen in Moreing/Meyer. Per strict evidentiary standards, no guessed codeword meanings are claimed; the packet is filed as `TRAFFIC_CARD_ONLY`.
