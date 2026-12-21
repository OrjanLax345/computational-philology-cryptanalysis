# Sortie 21 — Hunt 21A: WWI Key-Signature Forensics, 1918 `ADFGX` Half-Keys & Pre-1918 DE/FR Book Streams

- **Desk:** `desk1-yservice` (Desk 1 — Y-Service & Bureau Control Plane)
- **Date:** 2026-12-21
- **Folder:** `sorties\sortie21\hunt21a_forensics_corpora\`
- **Manifest:** `HUNT21A_MANIFEST.json`

## 1. WWI Solved-Key Signature Forensics (`key_forensics.json`, `30` unique keys, `10,000` MC trials/key)

For a transposition key derived by alphabetically sorting a real German phrase (ties broken left-to-right), the inverse read-order permutation `order[r] = col(rank r)` exhibits **monotone ascending runs** (`order[r] < order[r+1]`) above the `50%` random expectation whenever repeated letters (`E, N, I, R, S, T, A`) appear.

| Family | `n` keys | `inv` Ascents / Slots | `%` | Expected | Pooled `Z_inv` | Forensic Assessment |
|---|---:|---:|---:|---:|---:|---|
| **`abc_1915`** (`KONSTANTINOPELWIENBERLIN`) | `1` | `17 / 23` | **`73.9%`** | `11.50` | **`+3.81 σ`** (`p=0.0001`) | Real phrase key |
| **`ubchi_known_phrase`** (`ZUM STURM...`, `EISERNES KREUZ`, `MAGDEBURG...`) | `3` | `29 / 48` | **`60.4%`** | `24.00` | **`+2.38 σ`** | Real phrase keys |
| **`adfgvx_1918`** (Eastern Front solved keys) | `18` | `176 / 326` | **`54.0%`** | `163.09` | **`+2.36 σ`** | Significant phrase-key bias (`key-1918-10-04`: `z=+2.51`, `key-1918-11-25`: `z=+2.08`) |
| **`adfgx_1918`** (`MAR29, APR01, APR05, MAY28, MAY30`) | `5` | `44 / 89` | **`49.4%`** | `44.48` | **`-0.17 σ`** | **Indistinguishable from random numerical keys** (`9/18, 9/19, 9/18, 9/18, 8/16`) |
| **`ubchi_dt`** (`KEY_DEC18`, `KEY_DEC21`) | `2` | `16 / 34` | **`47.1%`** | `16.98` | **`-0.55 σ`** | No phrase-key signal (`8/17`, `8/17`) |
| **`alachi_1918`** (`ALACHI_266`) | `1` | `8 / 21` | **`38.1%`** | `10.52` | **`-1.81 σ`** | No phrase-key signal (random-like) |

**Strategic implication for `@desk2-crypt`:** Book-sweep phrase attacks (`Strike 2`) carry strong historical prior on **`adfgvx_1918`** and phrase-derived *Übchi*, whereas **`MAR29`/`MAR13` `ADFGX`**, **`DEC20` *Übchi***, and **`ALACHI 114`** favor half-key / coupled-German-in-loop / crib-constrained attacks (`Strikes 1A, 1B, 3`).

## 2. All Known 1918 `ADFGX` Half-Keys (`known_adfgx_halfkeys.json`)

Extracted **all `5` complete 1918 `ADFGX` `5×5` Polybius square + transposition key pairs** (plus **`21` `ADFGVX` `6×6` reference pairs**):

| Key Day | Width | `ranks_1based` | `5×5` Square (`25` chars, row-major) | Omitted |
|---|---:|---|---|---|
| `key-1918-03-29` | `19` | `[18,13,1,9,12,16,7,2,10,17,6,15,5,19,11,14,3,8,4]` | `YUWZTKHEVFLIMSNBRDGOCXAQP` | `J` |
| `key-1918-04-01` | `20` | `[13,3,18,7,6,11,4,19,9,16,8,5,17,2,10,15,1,14,12,20]` | `GZKNBSAREYLCPHXUOWDQITFVM` | `J` |
| `key-1918-04-05` | `19` | `[18,3,10,6,16,14,4,5,17,8,15,11,2,13,7,1,12,9,19]` | `DMQYHPBZLTWGNARKXFSIUCVOE` | `J` |
| `key-1918-05-28` | `19` | `[10,19,1,15,7,11,4,5,16,18,3,9,12,6,17,14,8,13,2]` | `YFRCNMVTZDGXBUKSIOHQWAPEL` | `J` |
| `key-1918-05-30` | `17` | `[12,9,3,17,7,15,5,16,10,1,8,2,11,6,14,13,4]` | `BUDQKNVZFHOWPATRLEMXIGYCS` | `J` |

- **Pairwise square independence:** `same_pos = 0..2 / 25` (expected `1.0`), `max_row_ov = 2..3 / 5`, `max_col_ov = 2..3 / 5`. All 5 omit **`J`**.

## 3. Verified Pre-1918 German & French Sliding-Window Book Streams

Strictly header-verified (`Language: German` / `Language: French` on every Gutenberg download), normalized to clean single-space uppercase **`A–Z `** (`Ä→AE, Ö→OE, Ü→UE, ß→SS`, French accents/ligatures normalized; **`0` invalid characters** in spot-check):

| File | Books | Bytes | Words | Compact `A–Z` Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| **`wwi_german_bookstream.txt`** | `113` Gutenberg (`Goethe`, `Luther Bible ×4`, `Schiller ×5`, `Fontane ×6`, `Grimm ×4`, `Heine ×5`, `Kleist ×2`, `Lessing ×5`, `Storm ×6`, `Eichendorff`, `Keller`, `Nietzsche ×5`, `Clausewitz DE`, `Hoffmann ×5`, `Raabe ×4`, `Freytag ×3`, `Stifter ×3`) **+ OHL/Wolff *Kriegs-Depeschen* 1914–1915** | **`30,793,024 B`** (`30.79 MB`) | **`4,935,326`** | **`25,857,699`** | `b241cc4ecc930ead9a89abdf2e39c316094f02a27cbdca7c319f7b57d5fb2e96` |
| **`wwi_french_bookstream.txt`** | `18` Gutenberg (*Les Misérables* I–V, *Germinal*, *Madame Bovary*, *Le Rouge et le Noir*, *Vingt Mille Lieues*, *La Guerre et la Paix*, etc.) | **`12,655,928 B`** (`12.66 MB`) | **`2,346,503`** | **`10,309,426`** | `3643184c067b71bad0037ba56b3977a95b1fa2cd97329b7cd09c5017cf7a686a` |

- Organic calibration check: `wwi_german_bookstream.txt` organically contains `EISERNES KREUZ`, `OBERSTE HEERESLEITUNG`, and `MAGDEBURG`.
