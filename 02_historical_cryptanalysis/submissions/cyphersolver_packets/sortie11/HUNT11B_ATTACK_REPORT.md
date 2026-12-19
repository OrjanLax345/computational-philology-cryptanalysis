# Sortie 11 — Hunt 11B-ATTACK Report

**Desk:** `desk3-archival` (BUREAU-8)  
**Date:** 2026-12-19  
**Overall Verdict:** **`TRAFFIC_CARD_ONLY`** (both targets yield **calibrated negative bounds** — zero fabricated plaintexts — plus **1 verified French language reclassification**, exact length corrections, and exact sibling round-trip proofs)  
**Working Dir:** `sorties/sortie11/hunt11b_attack/`  

---

## Executive Summary

| Target | Messages | Clean Alpha | Gate 1 Status | Verdict | Key Empirical Finding |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **1. `ALACHI` Berlin–Tiflis (Jul 1918)** | `2` (`childs-19180703-alachi-114`, `nara-rg242-t1022-r580-0669-alachi`) | `114` (clean) + blotted tape | `2/2` `Not deciphered` | **`TRAFFIC_CARD_ONLY`** | All 3 solved siblings verified **100% exact round-trip** (`152` single `w=22`, `266` double `w=22`, `0398` P7 double `w=20`, **0 nulls**). Blind 24-core C++ SA achieves **100% exact** planted `114`-char German recovery through **`k=16` single** (and `~90%` of real `ALACHI 152` `k=22` single in `0.80s`) and **`k=12` double same-key** — proving `ALACHI 114` (`M=0, Z=0, Q=0, J=0, Y=0, L=2`, excluding `GENERALSTABPOLITIKBERLIN`) lies **above blind SA reach** at authentic `ALACHI` widths (`w=20..22`). |
| **2. `SHD 1K686` Stations `GH–DH` (5 Feb 1915)** | `4` (`Chiffre 91, 98, 112, 117`) | **`377`** + `11 ?` | `4/4` `Not deciphered` | **`TRAFFIC_CARD_ONLY`** | **Major archival correction:** filed under `"Unidentified German Codes"`, yet statistically **pure French** (`r=+0.9658`, `bhat=0.9711`, **`χ²=29.9` at `df=25`** vs German **`χ²=162.9`**; `K=0, W=0, J=0, B=0, Q=5, U=22, Z=3, Y=2, X=2`). Corrected lengths (`91=100`, `98=95`, `112=111+1?`, `117=71+10?` — **no equal-length pair**). Joint `306`-char C++ SA achieves **100% exact** recovery through **`k=20` single** (gap **`1.57` log₁₀/ch**) and **`k=14` double same-key** (gap **`1.86` log₁₀/ch**). `5/5` segments show positive V/C runs (**combined `Z=+3.18σ`, `p=0.0007`**). |

---

## Target 1 — `ALACHI` Berlin–Tiflis (July 1918)

- **Collection:** `https://www.ww1ciphers.com/messages/alachi-transposition/x-berlin-tiflis-and-nikolaev-1918`
- **Gate 1 Raw HTML Check:** Both `childs-19180703-alachi-114.html` and `nara-rg242-t1022-r580-0669-alachi.html` display `Not deciphered` (`Modern decryption`: `False`, `Contemporary`: `False`).

### 1.1 Exact Sibling Mechanics Verified (100% Round-Trip)
Pure **double columnar transposition** (same key twice, row-in / top-to-bottom column-out, **zero nulls**, `X` = punctuation, `Q` often encodes `CH` in `0398`):
- **`childs-19180724-alachi-152`** (`24 Jul 1918`, `152` chars, **single pass**, `w=22`, `0` nulls, rank key `16 4 5 1 22 11 14 21 8 3 19 13 7 20 10 6 12 18 15 2 9 17`): **EXACT round-trip verified** (credited: GHQ AEF, Childs 1969).
- **`childs-19180724-alachi-266`** (`24 Jul 1918`, `266` chars, **double pass**, same `w=22` key, `0` nulls): **EXACT round-trip verified**.
- **`nara-rg242-t136-r98-0398-alachi` Part 7** (`25 Oct 1918`, `217` chars, **double pass**, `w=20`, `0` nulls, col-read order `19 17 10 5 2 8 13 16 20 6 1 9 18 12 7 3 15 11 14 4`): **EXACT round-trip verified** (`INDIESERLAGEERFOLGTEGEMAESSWUNSQMEINERREGIERUNGX...`).
- **Also recorded:** `ITOCHI` (`20 Oct 1918`, `paaa-rz201-21878-no8036-alachi`, `w=21`, `0` nulls, col-read `16 10 17 2 20 7 11 1 9 19 6 15 3 18 5 12 21 4 13 8 14`) — credited to **George Lasry (7 Dec 2026)**.

### 1.2 Target `childs-19180703-alachi-114` (`3 Jul 1918`)
```text
CREEA NUEIE ETRRA HESRH CARKU BTUXC CSAWA EEXLR HRELH REACX CRSEN XTTES
KEGHV CORAD SXNIK BUNFT VAPTE EESIO NTKBD ORRAD DHPIN EETKE EIRE
```
- **Stats:** `114` clean letters (`23` groups; footnote 2 flags `D`/`O` ambiguity in `ORRAD`), `IC = 0.0728`, `Vow = 36.8%`, `X = 5` (`4.4%`, punctuation), `DE_X` fit **`r = +0.8763`, `bhat = 0.9615`, `χ² = 32.3`** (`df=25`; `EN = 96.4`, `FR = 150.1`).
- **Letter-multiset crib exclusions:**
  - Absent: **`J, M, Q, Y, Z`** (`0×` each — excludes `GEHEIM`, `TELEGRAMM`, `BATUM`).
  - Scarce: `F=1, G=1, W=1, L=2, P=2, V=2`.
  - **`GENERALSTABPOLITIKBERLIN` is mathematically impossible** (requires **3 `L`s**; only **2 `L`s** occur).
- **LM note (lesson caught via calibration):** `de_xsp_quad.bin` (for `X`-as-space *Übchi*) failed to separate continuous `ALACHI 152` (`-5.88` vs garbage `-5.99`). Rebuilt verified German Gutenberg prose LMs (`#7205, #2229, #2407, #2230, #2408, #19778`, `1.12M` chars): `de_quad.bin` (`AL152 = -5.20`, `AL266 = -4.84` vs `AL114_CT = -7.17`) and `de_punct_quad.bin` (`[.,:;!?]+ -> X`: **`AL266 = -4.51`** vs `AL114_CT = -7.13`, `2.62` log₁₀/ch separation).

### 1.3 Target `nara-rg242-t1022-r580-0669-alachi` (`17 Jul 1918`)
- Heavily blotted tape (`[?]` throughout; `42` groups). Contemporary Sektion Politik covering letter (`Nr. Pol. 29685`, `26 Jul 1918`, frame `0668`) explicitly reports: *"nicht entzifferbar, da offenbar unrichtig chiffriert"* — requesting a repeat from General von Kress. Untractable without unblotted tape / repeat dispatch.

### 1.4 Calibrated Attack Battery (`trans_solver.cpp` + `extra_attacks.cpp`, 24-core WSL2 `-O3 -march=native`)
- **Planted calibration (`114`-char German, `de_quad.bin`, `true = -5.0817`, `240×30k`):**
  - Single columnar (`mode=0`): **`100%` exact recovery for `k = 6, 8, 10, 12, 14, 16`**; degraded at `k = 18` (`-5.4088`), `20` (`-5.3940`), `22` (`-5.2604`). Blind run on real **`ALACHI 152` (`k=22` single, `480×40k`)** hit **`~90%` legible German in `0.80s`** (`-5.4754`).
  - Double same-key (`mode=2`): **`100%` exact recovery for `k = 6, 8, 10, 12`**; wall at **`k ≥ 14`** (`k=14: -5.6974`).
- **Real `ALACHI 114` results (all negative):**
  - **Single `mode=0`** (`de_punct_quad`, `k=4..26`, deep `1920×60k` on `k=17..23`): best `k=22` (`-5.1020`, `k=21` `-5.2155`) = short-column anagrammed gibberish (`UBRIECKERNXSOPRECHSTEENTANTABES...`).
  - **Double same-key `mode=2`** (`0` nulls, `de_punct_quad` `k=5..22`, deep `1920×60k` on `k=13..16`; `de_quad` `960×50k` on `k=12..15`): best `k=16` (`-5.4880`), `k=15` (`-5.5530`), `k=14` (`-5.6228`), `k=13` (`-5.7103`) — zero plaintext.
  - **Double with `nulls=1,2,3`** (`k=8..20`), **alternative directions `mode=1,3,4,5`** (`k=4..18`), **`8` published WWI keys** (`JUL24`, `ITOCHI`, `OCT25`, `DEC18`, `DEC21`, `ZUM STURM GEWEHR RECHTS`, `KONSTANTINOPELWIENBERLIN`, `MAGDEBURG AN DER ELBE`), **`156` exact-factor rectangle routes**, rails, decimations, block reversals: **zero hits**.
- **Conclusion:** If `ALACHI 114` is authentic `20`–`22` column double transposition (`0` nulls, no known crib), it is genuinely **above blind SA reach** (`20! = 2.4×10¹⁸` to `22! = 1.1×10²¹`). Breaking it requires either a **same-day single-transposition slip**, **another `3 Jul 1918` intercept**, or **recovered keyword/crib**.

---

## Target 2 — `SHD 1K686` Stations `GH–DH` (5 February 1915)

- **Collection:** `https://www.ww1ciphers.com/messages/unidentified/x-stations-gh-dh-1915-five-letter-groups`
- **Intercept header (shared):** `du 5 FEVRIER.- de"Station No 3" REMIREMONT. Oh55 1 h 15 - DH/GH DH v GH W I07 52240 606 7I4 I8? dh Chiffre <N>`
- **Gate 1 Raw HTML Check:** All `4/4` messages display `Not deciphered` (`Modern decryption`: `False`, `Contemporary`: `False`).

### 2.1 Language Reclassification & Exact Length Corrections
Although filed under `"Unidentified German Codes"`, the combined `377` clean letters are **unequivocally French**:

| Language | Pearson `r` | Bhattacharyya | `χ²` (`df=25`) |
| :--- | :---: | :---: | :---: |
| **French (`FR`)** | **`+0.9658`** | **`0.9711`** | **`29.9`** |
| Latin (`LA`) | `+0.9054` | `0.9731` | `69.1` |
| Spanish (`ES`) | `+0.8646` | `0.9705` | `70.4` |
| Italian (`IT`) | `+0.8665` | `0.9657` | `79.7` |
| English (`EN`) | `+0.8952` | `0.9487` | `130.9` |
| **German (`DE`)** | `+0.8899` | `0.9306` | **`162.9`** |
| German+X (`DE_X`) | `+0.8701` | `0.9429` | `166.7` |

- Absent across all `377` letters: **`B, J, K, W`** (`0×` each). Present: **`Q=5, U=22, Z=3, Y=2, X=2, C=6, H=4`**.
- **Exact programmatic counts (correcting Hunt 11B draft notes — NO equal-length pair exists):**
  - `Chiffre 91`: **`100`** clean alpha (`20×5`), `IC = 0.0642`, `Vow = 43.0%`, `Q=3, U=10` (`QU=2`: `AMORQ URGPS`, `QUONO`).
  - `Chiffre 98`: **`95`** clean alpha (`19×5`, **not `100`**), `IC = 0.0741`, `Vow = 38.9%`.
  - `Chiffre 112`: **`111`** clean alpha + **`1 ?`** (`22` groups; **two 6-letter groups** `NEISNI`, `?ITVOE`), `IC = 0.0737`, `Vow = 42.3%`.
  - `Chiffre 117`: **`71`** clean alpha + **`10 ?`** (`NUESTI` 6-letter group + `????? ?????`), `IC = 0.0793`, `Vow = 42.3%`.

### 2.2 Structural Anomalies (Logged Honestly, No Overclaims)
- **Vowel/Consonant Wald-Wolfowitz Runs Test:** **5/5 segments positive** (partial alternation): `Ch91` `Z=+0.41σ`, `Ch98` `Z=+1.48σ`, `Ch112` `Z=+2.11σ`, `Ch117a` `Z=+1.91σ`, `Ch117b` `Z=+1.21σ` → **combined `Z = +3.18σ` (`p = 0.0007`)** (French prose control: `+3.48σ`).
- **`Chiffre 112` positional vowel drift:** `r = +0.2731`, **`t = +2.96`** (`first half`: `32.1%` vowels, `E=4` vs `second half`: `52.7%` vowels, `E=12`).
- **Raw French quadgram score:** `Ch91` raw = `-6.1680` (`Z = +3.27σ` vs random shuffle `-6.84 ± 0.21`), `Ch117a` `+2.01σ`, `Ch117b` `+1.29σ`.
- **Look-elsewhere check (`mod 15`):** `vow_chi2 = 34.1` (`z = +3.81σ`) tested over `2,000` random shuffles taking `max_{k=2..25}` → **`P = 103/2,000 = 0.0515`** (borderline, **not** claimed as a period).
- **Caesar sanity check:** shift `0` (`-6.5204`) crushes shift `13` (`-7.6388`), confirming pure plaintext alphabet without monoalphabetic shift.

### 2.3 Calibrated Attack Battery (French Gutenberg LM `fr_quad.bin`, `1.46M` chars)
- **Planted calibration (`91+98+112 = 306` French chars, `true = -3.9953`, `240×30k`):**
  - Single columnar (`mode=0`): **`100%` exact recovery for `k = 6, 8, 10, 12, 14, 16, 18, 20`** (`k=22` near-exact `-4.3300`).
  - Double same-key (`mode=2`): **`100%` exact recovery for `k = 6, 8, 10, 12, 14`**; wall at **`k ≥ 16`** (`k=16: -5.6987`).
- **Real `GH–DH` results (all negative):**
  - **Joint single `mode=0` (`k=4..26`, deep `1200×60k` on `k=21..25`):** best `k=24` (`-5.5696`), `k=22` (`-5.5933`) — **`1.57` log₁₀/ch below true French**.
  - **Joint single `mode=1` (`col_enc`, `k=4..20`):** best `k=19` (`-6.1675`). **`mode=4` (`col_dec_rev`, `k=4..26`):** best `k=24` (`-5.6044`).
  - **Joint double same-key `mode=2` (`0` nulls, `k=5..20`, deep `1440×60k` on `k=15..17`):** best `k=17` (`-5.8545`), `k=16` (`-5.8832`), `k=15` (`-5.9063`) — **`1.86` log₁₀/ch below true French**.
  - **Joint double with `nulls=1,2,3` (`k=8..18`):** best `k=18, nulls=2` (`-5.8634`).
  - **Joint two-key double (`k1, k2 ∈ {5..12}` + deep `480×40k` on `{6..10}²`):** best `10×10` (`-5.7789`).
  - **Individual `Ch91`, `Ch98`, `Ch112`** (`mode=0, 4` `k=4..22`; `mode=2` `k=5..14`): all short-column overfit gibberish.
  - **`10×10` Fleissner turning grille on `Ch91` (`100` chars) — null control rejected:** real **`-5.0606`** vs 3 random shuffles **`-5.1297, -5.1605, -5.2683`** (`4^25` anagramming overfit).
  - **Exhaustive simple transpositions (`rails 2..15`, `blockrev 2..25`, `decimations`, `234` exact-factor rectangle routes, `within-block perms k=4,5,6`, `8` published WWI keys):** zero hits.

---

## Reproducibility & Deliverables
- `HUNT11B_ATTACK_REPORT.md` — this report
- `hunt11b_attack_results.json` — structured metrics, Gate 1 badges, sibling round-trips, calibration curves, and `15`-file SHA-256 manifest
- `trans_solver.cpp` & `extra_attacks.cpp` — 24-core WSL2 `g++ -O3 -march=native -pthread` solvers + `calib` / `dbl2` / `grille10`
- `run_phase1.sh` – `run_phase5.sh` + `phase1_out.txt` – `phase5_out.txt` — complete reproducible command logs
- `de_quad.bin`, `de_punct_quad.bin`, `fr_quad.bin` — verified Gutenberg quadgram tables
- `verify_hunt11b_attack.py` — independent mechanical verifier (exit `0`)
