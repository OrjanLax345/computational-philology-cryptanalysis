# CDLIV Libro 6 (February 1894): Limantour to Caslob (`#11422`) — Traffic Card & Codebook-Family Continuity Report

**Status:** `UNSOLVED_NEGATIVE_RESULT_WITH_CODEBOOK_FAMILY_ID` (queue verdict: `TRAFFIC_CARD_ONLY`; archive-only, no plaintext break claimed)  
**License:** All transcripts, structured JSON, TSV matrix, and Python scripts are released under the **MIT License**.  
**Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), *Copiadores Ministro-I.2, Libro 6* (February 1894). Zero copyrighted scan images are redistributed; SHA-256 digests are recorded inline below.

## 1. Executive Summary

1. **Live Gate-1 Check (`dbourdeau/cyphersolver`):** Query `11422` returned **`0` hits** (`clean`).
2. **Pixel-Verified Transcription & Addressee Confirmation:**
   - Leaf `CDLIV.Copiadores.Ministro-I.2.Libro6.412` (CEHM record `250139`, dated **`México Febrero 4/94`**) is a single-sided press-copy telegram (`.0002.jpg` returned `HTTP 404`; the catalog's `[Texto al reverso del documento]` note reflects mirrored ink bleed-through visible on the recto).
   - The scan is addressed **`Caslob. London`** and cleared/signed **`Pase / Limantour`**, while the CEHM catalog ficha lists **`Dirigido a: Camacho`** — confirming `Caslob` as the London telegraphic handle associated with Mexico's Financial Agent (Camacho).
3. **6-Month Continuity with `#10821–#10822` (`176` days apart) & `A.B.C. 4th Ed. (1880/1881)` Family Confirmation:**
   - Same opening given-name indicator convention: `Henry` (`#10821`, 1893-08-12) → `Alfred` (`#10822`, 1893-08-14) → **`Charles`** (`#11422`, 1894-02-04).
   - Same French admixture: `cendre` (`#10821`) and **`calomnie`** (`#11422`).
   - Shared codeword across both volumes: **`initiative`** appears in both `#10822` (Aug 1893) and `#11422` (Feb 1894).
   - Across **15 commercial telegraphic codebooks** tested locally, **`ABC_4ed_1881`** (`abcuniversalco00clau`, `28,946` unique 4–16 letter tokens) matches **`5/7` (`71.4%`)** rare codewords in `#11422` (incentive, swarming, initiative, escapement, soundable), vs **`0/7` (`0.0%`)** in **`ABC_5ed_1901`** (`98,825` tokens).
   - **Combined 3-telegram `Caslob` corpus (`#10821` + `#10822` + `#11422` = `25` unique rare codewords, `initiative` deduplicated):** **`19/25` (`76.0%`)** exact matches in **`ABC_4ed_1881`**.
   - **Binomial upper-tail significance:**
     - `#11422` (`5/7`) vs conservative floor `p0 = 0.05` (for `ABC_5ed_1901` `0/7`): **`p = 6.027e-06`**
     - `#11422` (`5/7`) vs prior `WU_1901` hit rate `p0 = 0.105` (`2/19`): **`p = 2.232e-04`**
     - `#11422` (`5/7`) vs `p0 = 0.250`: **`p = 1.288e-02`**
     - `#11422` (`5/7`) vs `McNeill_1895` (`2/7`): **`p = 2.328e-02`**
     - Combined `Caslob` (`19/25`) vs `p0 = 0.105`: **`p = 2.383e-14`**
     - Combined `Caslob` (`19/25`) vs `p0 = 0.250`: **`p = 1.271e-07`**
4. **Honest Negative Result (Why Unsolved):** Raw `ABC 4th Ed. 1881` definitions fail diplomatic/sovereign-debt grammar in context (e.g., `soundable` = `13412` *"Could not be sold"*, `escapement` = `05574` *"Present rate of exchange too high"*, `incentive` under *Inclined*, `swarming` under *Supply*, `initiative` under *Insurance*). Both `calomnie` and `unlikelihood` are absent from all 15 commercial codebooks tested. This confirms the earlier conclusion that `Caslob` uses a **private/permuted or superenciphered table over the ABC 4th Ed. (1880/1881) wordlist** or an undigitized derivative (e.g., Clauson-Thue's *A1 Code*, 1888).
5. **Neighbor Sweep (`Libro6.408–411, 413–416`, 8 leaves, all `HTTP 200`):** Leaves `408–411` (3 Feb 1894) and `414–416` (7 Feb 1894) are routine clear-Spanish correspondence; leaf `413` is a `DOCUMENTO FALTANTE DE ORIGEN DE PROCEDENCIA` placeholder. Zero additional cipher leaves or clear parallels were found in this range.

## 2. Verbatim Pixel-Verified Transcript (`#11422`)

- **Header:** `México Febrero 4/94`
- **Addressee:** `Caslob.` / `London` (CEHM catalog ficha `250139`: `Dirigido a: Camacho`)
- **Clearance / Signature:** `Pase` / `Limantour`
- **Line-by-line body:**
  1. `Charles incentive from calomnie`
  2. `confirming unlikelihood american`
  3. `government to swarming initiative may`
  4. `[illegible ~2-3 letters] escapement soundable from Germany`

*(One faint 2–3 letter token at the start of line 4 preceding `escapement` could not be resolved reliably even after background subtraction and gamma stretching; it is withheld honestly rather than guessed.)*

## 3. Commercial Codebook Overlap Matrix (15 Locally Tested Sources)

Full machine-readable table: `codebook_matrix_cat11422.tsv` and `cat11422_verified.json`.

| Source ID | Year | Uniq 4–16 Tokens | `#11422` (7 rare) | Combined `Caslob` (25 uniq) | Matched in `#11422` |
|---|---:|---:|---:|---:|---|
| `ABC_4ed_1881` | 1881 | 28,946 | 5/7 (71.4%) | 19/25 (76.0%) | incentive, swarming, initiative, escapement, soundable |
| `ABC_4ed_1880_02` | 1880 | 34,854 | 4/7 (57.1%) | 16/25 (64.0%) | incentive, swarming, initiative, escapement |
| `Slater_1888` | 1888 | 24,623 | 4/7 (57.1%) | 13/25 (52.0%) | incentive, swarming, initiative, escapement |
| `ABC_3ed_1876` | 1876 | 23,211 | 2/7 (28.6%) | 9/25 (36.0%) | incentive, swarming |
| `McNeill_1895` | 1895 | 58,419 | 2/7 (28.6%) | 6/25 (24.0%) | incentive, escapement |
| `TelCode_unk` | 1890 | 59,264 | 1/7 (14.3%) | 7/25 (28.0%) | swarming |
| `ABC_2ed_1874_01` | 1874 | 18,054 | 1/7 (14.3%) | 5/25 (20.0%) | incentive |
| `AngloAm_1891` | 1891 | 32,082 | 1/7 (14.3%) | 5/25 (20.0%) | escapement |
| `CIHM_32853` | 1880 | 4,535 | 1/7 (14.3%) | 2/25 (8.0%) | incentive |
| `ModEcon_1880s` | 1880 | 24,645 | 1/7 (14.3%) | 2/25 (8.0%) | incentive |
| `IntCable_1912` | 1912 | 82,555 | 1/7 (14.3%) | 1/25 (4.0%) | initiative |
| `Moreing_1888` | 1888 | 21,174 | 0/7 (0.0%) | 6/25 (24.0%) | none |
| `PrivTel_will` | 1880 | 8,956 | 0/7 (0.0%) | 4/25 (16.0%) | none |
| `ABC_5ed_1901` | 1901 | 98,825 | 0/7 (0.0%) | 1/25 (4.0%) | none |
| `Unicode_unk` | 1890 | 8,027 | 0/7 (0.0%) | 0/25 (0.0%) | none |

## 4. Source Image SHA-256 Digests (Not Redistributed)

| File | Shelfmark | Date | Role | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| `CDLIV.Copiadores.Ministro-I.2.Libro6.412.0001.jpg` | `CDLIV.Copiadores.Ministro-I.2.Libro6.412` | 1894-02-04 | primary_cipher_telegram | 1,346,571 | `91efb6675218277b8070c82915e21c7a460078fc0fefb77865abfd81c6d9611f` |
| `CDLIV.Copiadores.Ministro-I.2.Libro6.408.0001.jpg` | `CDLIV.Copiadores.Ministro-I.2.Libro6.408` | 1894-02-03 | clear_spanish_telegram | 1,299,974 | `7968af709b6f978e1e72a66992a7c983efb17e1f75ae02dfcb1fdf68563d6c5b` |
| `CDLIV.Copiadores.Ministro-I.2.Libro6.409.0001.jpg` | `CDLIV.Copiadores.Ministro-I.2.Libro6.409` | 1894-02-03 | clear_spanish_letter | 1,456,339 | `0aa4deaac4d24cc51a458628a80f9fd8b87300e2df0774dcfe1202e8726b89a7` |
| `CDLIV.Copiadores.Ministro-I.2.Libro6.410.0001.jpg` | `CDLIV.Copiadores.Ministro-I.2.Libro6.410` | 1894-02-03 | clear_spanish_letter | 1,359,164 | `1c1e2f4d1fedeafb1ca7bb5703b9eca6fc940034c9309c3f41c6c77171a7d1f3` |
| `CDLIV.Copiadores.Ministro-I.2.Libro6.411.0001.jpg` | `CDLIV.Copiadores.Ministro-I.2.Libro6.411` | 1894-02-03 | clear_spanish_letter | 1,364,804 | `f915ce26686fec5162fea67c2340b2cc5810ab754cc270543a60e4f9159e9ebb` |
| `CDLIV.Copiadores.Ministro-I.2.Libro6.413.0001.jpg` | `CDLIV.Copiadores.Ministro-I.2.Libro6.413` | — | missing_leaf_placeholder | 1,160,927 | `d6cbadc25add87cfc47e3d29e39f623b3937cfed83128348153f80678128bd87` |
| `CDLIV.Copiadores.Ministro-I.2.Libro6.414.0001.jpg` | `CDLIV.Copiadores.Ministro-I.2.Libro6.414` | 1894-02-07 | clear_spanish_letter | 1,478,703 | `8567e58d5a8b88008d79920305dbf89f576acf98bc529590bf167d1e4c5c3ba4` |
| `CDLIV.Copiadores.Ministro-I.2.Libro6.415.0001.jpg` | `CDLIV.Copiadores.Ministro-I.2.Libro6.415` | 1894-02-07 | clear_spanish_letter | 1,380,549 | `a271769c34ada8eec437be7bbe9d0565a174fbf7dfefa88138f1ce47fc0d447d` |
| `CDLIV.Copiadores.Ministro-I.2.Libro6.416.0001.jpg` | `CDLIV.Copiadores.Ministro-I.2.Libro6.416` | 1894-02-07 | clear_spanish_letter | 1,333,335 | `9a913b59ff4709e0b78bf6edc927fc5f1825014b612ae01d73336636edf7ce69` |

## 5. Reproducibility

- `python -B replay_cat11422.py` (stdlib only, read-only by default; expects `REPLAY_OK: 0 errors`)
- `python -B verify_cat11422.py` (standalone mirror-safe verifier; expects `VERIFY_OK: 0 errors`)
