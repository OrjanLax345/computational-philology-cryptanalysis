# Catalogue 11452 — M. E. Domínguez to Carlos Tejada (29 March 1915) — Traffic Card

**License: MIT** (see `LICENSE`).
**Verdict:** `TRAFFIC_CARD_ONLY` (not solved — homophonic two-digit number cipher, underdetermined at `N=48` tokens without additional letters or key sheet).
**Shelfmark:** `CEHM-Carso, XXI.33.3538.1` (CEHM Archivo No. 16,318).

## 1. Prior-Work Check & Scope

Upstream `docs/solve/11452.html` marks the letter unread and cites only an 8-group snippet (`"38 84 32 94 60 64 / 55 64"`), linking `targets/murguia1914/NOTES.md`. Full high-contrast pixel inspection of `XXI.33.3538.1.0001.jpg` recovers all **`48`** two-digit groups across **`8`** coded spans (`28` distinct tokens, range `18..97`), plus the verso routing endorsement (`B / M E R / 5 40 pm`).

## 2. Source Scans & SHA-256

| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `XXI.33.3538.1.0001.jpg` | CEHM-Carso, XXI.33.3538.1 recto (pencil letter with 8 coded number-group spans, 29 March 1915) | 1961526 | `3ec5b7a89fc32b2380caf4f1c9248721f6b026326c5e2857154595bcde9b8067` |
| `XXI.33.3538.1.0002.jpg` | CEHM-Carso, XXI.33.3538.1 verso (pencil routing endorsement 'B / M E R / 5 40 pm') | 1779771 | `6db50327cf52c5adbe5991a7d8c33e7cd2ba01767aabcbe4c93e472dde439cbf` |

## 3. Exact Transcribed Cipher Spans (`8` Spans, `48` Tokens)

Contested strokes (`6` tokens where cursive `7` resembles `4` or `43` resembles `13`) are explicitly bracketed rather than silently normalized. Full diplomatic Spanish transcript lives in `transcription_11452.txt`; complete token-level table in `tokens_11452.tsv`.

- `S1 (after 'serán destribuidos [sic]'): 38-84 32-94-60-64.`
- `S2 (after 'estoy esclavo[?] pendiente recibir muestra'): 55-64-53-59 57.`
- `S3 (after 'asi como'): 89-18=40.`
- `S4 (after '.'): 93-18=97`
- `S5 (after 'Conveniente ponerse en comunicación General'): 39-52-36=64=87-57 32-18=43[13?].`
- `S6 (after 'está'): 53.78[48?].87[84?] 77[44?] 30 83=78[48?]:`
- `S7 (after ':'): 38 84 53 56 50.57.64`
- `S8 (after 'pidiendole'): 53 77[44?] 89 50 57.53 34=58.`

## 4. Statistical Diagnostics (`replay_11452.py`)

- Total tokens: **48** | Unique tokens: **28** | Range: **`18..97`**
- Index of Coincidence: **`IC_full = 0.0293`**, `IC_units = 0.1241`, `IC_tens = 0.1702`
- Repeated bigrams: **`38-84`** (`S1[1-2]`, `S7[1-2]`), **`50-57`** (`S7[5-6]`, `S8[4-5]`)
- Repeated pivot token **`18`**: `S3[2]` (`89-18=40`), `S4[2]` (`93-18=97`), `S5[8]` (`32-18=43`)
- Pure Row-3 span **`S2`**: `55-64-53-59 57` (all 5 groups within `53..64`)
- 4-row occupancy: `01–26`: **1** uniq (`18`), `27–52`: **10** uniq, `53–78`: **10** uniq, `79–99`: **7** uniq

### Monte Carlo Spanish Homophonic Multiplicity Check (`N=48`, 1,000 trials, seed `42`)

Observed: **`28` unique, `IC = 0.0293`** — closest match is **`~3` homophones/letter (~78 cells)**.

| Model | Cells | E[Unique] | E[IC] |
|---|---:|---:|---:|
| 1 hom/letter | ~26 | 15.8 | 0.0755 |
| 2 hom/letter | ~52 | 24.2 | 0.0379 |
| 3 hom/letter | ~78 | 29.2 | 0.0252 |
| 4 hom/letter | ~104 | 32.5 | 0.0192 |

## 5. Hypotheses Tested & Rejected

| Hypothesis Family | Tested | Result |
|---|---:|---|
| Known Constitutionalist 4-row keys (carranza1915: YUAQ, QGQK, WGEM) | 3 | REJECTED (garble on all 8 spans) |
| Known 1916 4-row keys (pablogonzalez1916 JKGM, pesqueira1916 CEED) | 2 | REJECTED (garble on all 8 spans) |
| 4-row A-Z / Z-A Caesar tables (base 0,1,2; W=26) | 6 | REJECTED (no Spanish word on pure Row-3 S2 [55,64,53,59,57]) |
| Spanish 25/27/30-letter shifts on pure Row-3 S2 | 164 | REJECTED (0 exact Spanish military/supply words) |
| Constitutionalist keyword-mixed alphabets (24 keywords x 26 shifts on S2) | 624 | REJECTED (0 exact Spanish word hits) |
| Simple monoalphabetic / mod-25,26,27 / column-interleaved (x//3, x//4) | 130 | REJECTED (IC=0.0293 far below Spanish monoalphabetic ~0.0755) |
| Periodic Vigenere check (periods 2..8) | 7 | REJECTED (flat mean IC 0.0222-0.0389) |

## 6. Archival Neighbor Sweep (`XXI.33.3535.1`–`3542.1`)

All 7 adjacent documents in `XXI.33` are plain Spanish (no cipher or key sheet found):

- `XXI.33.3535.1`: Veracruz police report #1425, plain Spanish typescript
- `XXI.33.3536.1`: Veracruz, 29 Mar 1915, khaki wool cloth request to Gen. Cándido Aguilar, plain Spanish
- `XXI.33.3537.1`: Veracruz, 29 Mar 1915, railway locomotive request to V. Carranza, plain Spanish
- `XXI.33.3539.1`: Summary slip re: Isidro Pérez & 22 prisoners, plain Spanish
- `XXI.33.3540.1`: Summary slip re: J. G. Nava political directory, plain Spanish
- `XXI.33.3541.1`: San Juan del Río, Qro., 29 Mar 1915, Gen. B. G. Hill to Carranza, plain Spanish
- `XXI.33.3542.1`: Summary slip re: Enrique Hernández L., plain Spanish

## 7. Next Step to Break

Recovering additional March 1915 telegrams/letters from M. E. Domínguez or Carlos Tejada (or a Veracruz Constitutionalist key sheet for a ~3-homophone/letter two-digit table) would unlock this traffic. Because `N=48` with `28` unique tokens and `IC=0.0293` is strictly underdetermined without a key or more ciphertext, it is recorded honestly as `TRAFFIC_CARD_ONLY`.
