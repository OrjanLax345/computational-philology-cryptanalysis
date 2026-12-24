# Report: Catalogue ID 11735 — Palma Expedition Coded Telegram No. 608 (7–8 July 1916)

- **Verdict:** `TRAFFIC_CARD_ONLY` (codebook unrecovered; 15 five-digit groups insufficient for standalone break)
- **Escalation Nomination:** **Yes — `MEDIUM` (`companion_archive`)**
- **Archive:** Museu da Presidência da República (Arquivo António José de Almeida)
- **Reference Code:** `PT/MPR/AAJA/CX232/0061` (Archeevo ID `168650`, Representation `182706`, Physical quota `APAJA/Cx232/061`)
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity)
- **License:** MIT

## 1. Document Profile & Archival Provenance

A single-page *Modêlo n.º 72* official Portuguese telegraph reception form (*Imprensa Nacional*), measuring 22 × 22 cm, stamped `EST. C. DOS TEL. DE LISBOA / -8.JUL.16`:

| Field | Reading |
|---|---|
| Indications | `Of` (Oficial) |
| Origin / Serial | `de Palma`, `N.º 410` |
| Lisbon Reception Serial / Time | `N.º 420`, `Expedido às 0h 56m` (8 July 1916) |
| Filed Date / Time | `em 7 às 9h` (7 July 1916) |
| Declared Word Count | `Palavras 30` |
| Destination | `Ultramar Lisboa` (Ministério das Colónias) |
| Sender (per catalog & signature) | `Quartel-General chefe de Estado-Maior da Expedição a Palma Niassa` (`General-Chefe Estado Maior`) |
| Body Telegram No. | `no 608` |

The declared 30-word count reconciles cleanly when counting `Ultramar` + `Lisboa` (2), `no` + `608` (2), 15 five-digit groups (15), `729` (1), `1915` (1), `ponto` (1), `533` (1), `2` (1), `Junho` (1), `ponto` (1), `General-Chefe` (2), `Estado` (1), `Maior` (1) = **30 words**.

## 2. Full Transcription

All 28 body/address tokens were transcribed from the native 7112 × 7060 px PDF render (`cat11735_168650.pdf`, SHA-256 `99e8807604b5fe34dcdbeb15112ed34af5b8b7ea81fc40201a20ce9bdb1c715b`) with 1:1 zoomed crops inspected over the vertical stripe watermark and `"Museu da Presidência da República"` overlay:

```
Ultramar Lisboa
no608  25538  729  26177  28686
18619  13430  15607  30803  16840
1915 ponto  24088  28686  11714
20714  17747  20053  23191  533  2
Junho ponto  General-Chefe Estado Maior
```

Minor watermark-overlap variants (recorded in `cat11735_tokens.tsv`): `25538` (alt `25938`), `13430` (alt `13480`), `15607` (alt `15707`), `30803` (alt `20803`). The clerk's cursive open-top `4` is consistent across `16840` and `24088`, and angular `3` is consistent across `13430`, `30803`, and `533`.

The plaintext frame shows two likely unencoded reference phrases: a 1915 reference ending `1915 ponto`, and a closing dispatch citation `533 2 Junho ponto` (comparable to `no 608` at the start). Thus `729` and `533` are likely plaintext dispatch/order numbers rather than unpadded codebook entries.

## 3. Statistical & Cryptanalytic Analysis

Across the **15 five-digit code groups** (`14` unique):

- **Exact repeat:** `28686` occurs twice (positions 4 and 10; lines 1 and 3).
- **Shared 3-digit suffix:** `11714` and `20714` both end in `-714`.
- **Tight numeric band:** `min = 11714`, `max = 30803` (span `19,089`, mean `21,459.5`, median `20,714.0`).
- **Leading-digit concentration:** `1`: 6, `2`: 8, `3`: 1 (`0, 4–9`: absent). Per-position unique digit counts: `[3, 8, 7, 8, 8]`.
- **Sample-range probabilities** (`P(max − min ≤ 19089)` for 15 i.i.d. uniform draws from `{1..N}` with inclusive span `W = 19,090`, avoiding post-hoc fixed-interval bias):
  - vs `{1..100000}`: `p = 1.05 × 10⁻⁹`
  - vs `{1..50000}`: `p = 1.35 × 10⁻⁵`
  - vs `{1..32000}`: `p = 4.81 × 10⁻³` (`0.004805`)
- **Interpretation:** This is unlikely to be a uniformly used 00000–99999 codebook. It matches either (a) a ~20,000–32,000-entry Portuguese official colonial codebook section starting near `11000`, or (b) a fixed additive offset (e.g., `+10000`–`+11000`) applied to a smaller base codebook.

## 4. Mandatory 5-Check Escalation Summary

1. **Check 1 — Companion Folder Sweep (`HIT`):** All 106 digitized records in `PT/MPR/AAJA/CX232` (`168590`–`168695`) were enumerated via the archive's public REST API (see `cat11735_cx232_candidates.tsv`, 24 rows total). **4 records** originate from the Palma Niassa expedition (`168591`, `168636`, `168650`, `168663`), **1 additional record** (`168643`, Lourenço Marques, 1916-06-15) mentions Palma in its summary (5 Palma-related rows total), and **21 total records** carry generic un-summarized descriptions ending `"para o Ministério das Colónias."` — strong candidates for companion coded telegrams in the same colonial codebook (including `168663` Palma 1916-07-10, `168648` Gov. Mozambique 1916-07-08, `168647` 1916-07-09, and `168671`–`168673` 1916-07-10). Neighboring boxes `CX233/0001` (1916-10-07) and `CX235/0088` (1916-11-28) also hold Palma Niassa telegrams. Subsequent `pdfbitstream` fetches for companion PDFs returned HTTP 403 (rate limiting); none were bypassed.
2. **Check 2 — `digit-perm` 120 Sweep (`RUN`):** Ran all `5! = 120` intra-group digit permutations on the 15 five-digit groups. Identity `ABCDE` scored `58.05` vs best non-identity family `ACBDE` at `59.0` (`z = 1.604`, not significant).
3. **Check 3 — Block/Route Transposition (`NOT_APPLICABLE`):** Numeric 5-digit codebook telegram embedded in Portuguese plaintext, not a letter transposition cipher.
4. **Check 4 — Sibling Target Lookup (`RUN`):** Offline search across 984 indexed catalog entries and 1,919 directories returned zero other Museu da Presidência / AAJA / Palma Niassa targets (closest Portuguese entries are 1668–1811 diplomatic ciphers).
5. **Check 5 — Free-Homophony & Full Corpus (`NOT_APPLICABLE`):** Single-page telegram (`pages_available = 1`, `pages_transcribed = 1`), not a dual-row or multi-header numeric table.

## 5. Escalation Recommendation

Nominated at **`MEDIUM` (`companion_archive`)**: this single 15-group telegram cannot be broken alone without the Portuguese Ministry of the Colonies codebook, but the tight `[11714, 30803]` sample range (`p = 1.05 × 10⁻⁹` vs `{1..100000}`, `p = 1.35 × 10⁻⁵` vs `{1..50000}`, `p = 4.81 × 10⁻³` vs `{1..32000}`), internal repeat `28686`, and **21+ digitized same-box companion candidates** (`CX232`) plus `CX233`/`CX235` offer a concrete path to build a multi-hundred-group corpus and test for shared codebooks or decipherment slips in a follow-up deep dive.

## 6. Reproducibility

Run `python -B verify_cat11735.py` to validate deliverables, TSV counts, and local source SHA-256 digests (when present), and `python -B replay_cat11735.py` to recompute all statistics directly from `cat11735_tokens.tsv` and `cat11735_cx232_candidates.tsv`.
