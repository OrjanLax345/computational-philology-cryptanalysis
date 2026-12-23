# Cryptanalysis Report: Postcard to Edna Knight (Attica to Wyoming, NY, 1909) — `cat11655`

**Verdict:** `TRAFFIC_CARD_ONLY` (Complete high-resolution transcription, structural/IC forensics, and negative proofs across classical cipher families)  
**Catalogue ID:** `11655` (`HCPortal 1500`, `pc_hcp_181`)  
**Date & Origin:** Postmarked `ATTICA / SEP 2 / 6 [PM?] / 190[9] / N.Y.`; year `1909` supplied by portal metadata  
**Destination:** `Miss Edna Knight, Wyoming, N.Y., Wyo. Co.`  
**Front Caption:** *On the Tonawanda Creek, Attica, N. Y.* (`No. C 6544`, published by Geo. Bey, Jr., Attica, N.Y.; Litho-Chrome, Made in Germany)  
**Presumed Language:** English (unencrypted closing `Sincerely,`)  
**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (see `LICENSE`)

---

## 1. Source Scans (Reference Only — Not Committed)

| File | Bytes | Dimensions | SHA-256 | Role |
|---|---:|---|---|---|
| `pc_hcp_181_adr-large.jpg` | 131,062 | 1024×674 | `41b7af45b3a5c5084aa9b65fd2f7abbad4febf7fddae82bf2bddda429dfd6a3c` | Address & cipher side (rotated 90° CW in scan; inspected rotated 90° CCW at 3× zoom) |
| `pc_hcp_181_pic-large.jpg` | 153,307 | 1024×674 | `c79dd2ae9b0da6ba0aceae233513f3ad18f8035213426abf9663c21d9ae47470` | Picture side (no handwritten cipher text) |

---

## 2. Verbatim High-Resolution Transcription

Rotated 90° counter-clockwise and compared letter-by-letter against the sender's known plaintext handwriting in `Miss Edna Knight`, `Wyoming`, `N.Y.`, `Wyo. Co.`, and `Sincerely,`:

```text
L1:  abc — ly, — xuder
L2:  comde - 13guf . ?
L3:  h - lz - kncv -
L4:  13g4h5 - pnē .
L5:  pmvrxcn —
L6:  Sincerely,
L7:  mn'yo .
```

Full token table with stream offsets, mod-6 phases, punctuation, and handwriting variants is recorded in `cat11655_groups.tsv`.

### Key Paleographic Observations
- **Loop `l` vs. straight `1`:** `ly` (L1:2) and `lz` (L3:2) carry tall looped cursive `l`, whereas the leading strokes of `13guf` (L2:2) and `13g4h5` (L4:1) are straight, unlooped slanted strokes read literally as numeral `1` (though `l` is logged as a variant).
- **Distinct digits `3, 4, 5`:** Numerals `3` (L2:2, L4:1), `4` (L4:1), and `5` (L4:1) are unmistakably printed-form digits, clearly distinct from cursive `z` in `lz` (L3:2).
- **Minim strokes (`m`/`n`/`u`/`o`/`v`):** Reference comparison shows 2-arch `m` (`Wyoming`) matching `pmvrxcn` (L5:1) and `mn'yo` (L7:1), and 1-arch `n` (`Edna`, `Knight`) matching `kncv` (L3:3), `pnē` (L4:2), and `mn'yo` (L7:1). Cursive `u/n` and `o/v` ambiguities are preserved in the `variant_readings` column of `cat11655_groups.tsv`.
- **Diacritical / punctuation marks:** `pnē` (L4:2) carries a clear horizontal macron bar over the terminal letter (or `c̄`). `mn'yo` (L7:1) carries a thick teardrop apostrophe-like mark between `n` and `y`, much heavier than the dot on `i` in `Sincerely,`. `13guf` (L2:2) terminates with both a period and a question mark (`. ?`).

---

## 3. Structural & Statistical Forensics

- **Cipher stream (canonical ASCII, 12 tokens, apostrophe & punctuation excluded):**  
  `abclyxudercomde13gufhlzkncv13g4h5pnepmvrxcnmnyo`
- **Length & Alphabet:** `N = 47` characters (`41` letters + `6` digits), `24` unique symbols (`20` letters `abcdefghklmnopruvxyz`, missing `ijqstw`, plus digits `1, 3, 4, 5`).
- **Index of Coincidence (IC):**
  - Full 47-character stream: **`0.0287`** (`0.028677`)
  - Letters-only 41-character stream: **`0.0354`** (`0.035366`)
  - English 47-char Monte Carlo baseline (20,000 samples): mean `0.0627`, min `0.0361` → **`p <= 0.00005`** (`0/20,000`).
  - English 47-char unique symbols baseline: mean `17.35`, max `23` → **`p <= 0.00005`** (`0/20,000`).
- **Five Notable Structural Anomalies:**
  1. **Digit clustering:** All 6 digit occurrences (`1, 3, 1, 3, 4, 5`) occur inside only 2 of 12 tokens (`13guf` and `13g4h5`, `11/47` characters). Naive clustering probability: `(11/47)^6 = 0.000164` (`(11/47)^4 = 0.0030` treating `13g` as one unit).
  2. **Isogram words:** All `12/12` tokens contain zero repeated characters (lengths `[3, 2, 5, 5, 5, 1, 2, 4, 6, 3, 7, 4]`; estimated English probability `~0.025`).
  3. **Alphabetical `+1` pairs:** Five of `28` intra-word letter bigrams step forward by `+1` (`ab`, `bc`, `de`, `de`, `mn`; expected `1.08`, Poisson `p = 0.00498`), with `0` backward `-1` pairs.
  4. **Period-6 IC & Kasiski alignment:** Full-stream periodic IC peaks at **`p = 6` (`0.0675`)**, permutation `p = 0.0052` (10,000 shuffles, seed `42`), with `p = 3` (`0.0468`, `p = 0.0142`) and `p = 12` (`0.0694`, `p = 0.0583`). Anchored by `13g` at positions `15, 27` (`diff = 12`), `de` at `7, 13` (`diff = 6`), `l` at `3, 21` (`diff = 18`), `r` at `9, 39` (`diff = 30`), `u` at `6, 18` (`diff = 12`), and `v` at `26, 38` (`diff = 12`).
  5. **Extra ink marks:** Macron in `pnē` (L4:2) and apostrophe-like mark in `mn'yo` (L7:1).

---

## 4. Negative Proofs

### A. Reproduced Deterministically by `replay_cat11655.py` (stdlib-only)
- Token/stream canonicalization, symbol frequencies, missing alphabet (`ijqstw`), and digits (`1, 3, 4, 5`).
- Exact `IC = 0.028677` (full 47) and `0.035366` (alpha 41), plus algebraic IC invariance under all 25 Caesar shifts and Atbash.
- `12/12` isogram tokens, `5/28` `+1`-step bigrams (`ab, bc, de, de, mn`, `0` `-1`-step, Poisson `p = 0.00498`), digit-clustering probabilities `(11/47)^6 = 0.000164` and `(11/47)^4 = 0.0030`.
- Exact Kasiski positions/diffs/mod-6 phases (`13g`, `de`, `l`, `r`, `u`, `v`), periodic IC profile `p = 2..12`, and fixed-seed (`42`) 10,000-shuffle permutation `p`-value for `p = 6` IC (`0.0052`).

### B. Additional Exploratory Sweeps (local quadgram / corpus models)
All quadgram checks used English, German, French, and Latin 26-letter log-probability models (English 47-char benchmark: `-4.54`/quadgram).

| Cipher Family | Scope Tested | Result |
|---|---|---|
| Monoalphabetic substitution | IC/unique exclusion vs. 20,000 EN windows + indexed English isogram CSP (top-800/len, ≤1 miss) + word-bonus SA across raw & variant readings (`1→l`, `u→n/o→v`, `x→k`, `13g4f`) | **NEGATIVE** (`0` valid readings) |
| Caesar / Atbash / Affine | Exhaustive EN/DE/FR/LA + line-by-line Caesar/Atbash + word-reversed Caesar | **NEGATIVE** (best EN Caesar `-6.47`, Affine `-5.97`) |
| Alphanumeric Caesar | `a-z0-9` (`L=36`), `a-z1-5` (`L=31`), `1-5a-z` (`L=31`) | **NEGATIVE** |
| Vigenère / Beaufort / Variant Beaufort / Porta | 12,000 EN dict keys (3 digit modes), 1,264 6-letter EN dict keys, 500-restart SA `p=6`, coord-ascent `p=2..6` (EN/DE/FR/LA) | **NEGATIVE** (best `p=6`: `-5.13` Beau / `-5.24` Vig; random-41 baseline mean `-5.83`, max `-5.27`) |
| Alphanumeric `p=6` Vig/Beau | `L=31, 32, 35, 36` (`az12345`, `12345az`, `az012345`, `az123456`, `az1-9`, `az1-0`) | **NEGATIVE** (best `-5.69`; impossible for `L=35, 36`) |
| Gronsfeld | All 100 2-digit keys + 21 date/pattern keys (`1909`, `1234`, `12345`, `181`, `1500`, etc.) | **NEGATIVE** (best `-6.50`) |
| Progressive Caesar & Autokey | Steps `1..25`, `s0=0..25` + single-letter primer autokey (Vig/Beau/VarBeau PT & CT) | **NEGATIVE** (best `-6.17` progressive, `-6.30` autokey) |
| Transposition | Rail fence `r=2..7`, columnar `w=2..8`, exhaustive `w=5` (120) & `w=6` (720); standalone ruled out by `IC=0.0287` | **NEGATIVE** (best `-6.28` col-6) |
| QWERTY keyboard shifts | `dr ∈ [-1..1]`, `dc ∈ [-2..2]` | **NEGATIVE** |
| Vowel/missing-alpha digit map | Testing `13g4h5` positions `(0,1,3,5)` in `{a,e,i,o,u}` or `{i,j,q,s,t,w}` | **NEGATIVE** (`0` English isogram matches) |

---

## 5. Honest Assessment

With `IC = 0.0287` and `24` unique symbols in `47` characters, `cat11655` cannot be a simple 1-to-1 monoalphabetic substitution or pure transposition of English prose. The statistics are most consistent with either:
1. A **short homophonic substitution** (using digits `1, 3, 4, 5` as extra homophones beyond `a–z`, naturally depressing IC and keeping words isogrammic), or
2. A **bespoke mixed alphanumeric polyalphabetic scheme** (potentially period-6 or incorporating non-standard letter/mark encodings such as `ē` and `'`) below the unicity distance at `N = 47` without an external key or crib.

Because no coherent plaintext reading is uniquely supported, the honest classification is `TRAFFIC_CARD_ONLY`.
