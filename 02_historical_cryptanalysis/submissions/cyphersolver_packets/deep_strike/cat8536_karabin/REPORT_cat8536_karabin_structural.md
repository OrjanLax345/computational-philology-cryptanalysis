# Structural Analysis of Soviet `Karabin` Traffic (Cat #8536 & #8535, January 1921)

- **Verdict:** `UNSOLVED_STRUCTURAL_ANALYSIS` (archive-mirror-only packet; **NO `ISSUE_DRAFT`** submitted)
- **Targets:**
  - **Cat #8536:** `Karabin` radiogram 8, 16 January 1921 (`RAR` to `UKR`, Predrevvoentribunala Vooruzhennykh Sil Ukrainy, 67 six-digit groups; CAW-WBH `I.301.8.665/3` pp. 54–55, collated with `665/3` pp. 44–45, 65, 66–67 and `665/2` pp. 37, 41–42)
  - **Cat #8535:** `Karabin` radiogram 7/17, 13 January 1921 (`RAR` to `UKR`, Kharkiv, Predrevvoentribunala & Nach. Osobogo Otdela Evdokimov, 74 valid six-digit groups + 1 five-digit slip `45350`; CAW-WBH `I.301.8.665/3` p. 50, collated with `665/2` p. 33)
  - **Companion `Karabin` intercepts:** Radiogram 3 (6–7 Jan 1921, Kiev Fortified Region, 137 six-digit groups; `665/3` pp. 56–58, 61–64, 68–69 & `665/2` pp. 30–32, 34, 36) and **complete** Radiogram 4 (7–8 Jan 1921, Kiev Fortified Region, 43 six-digit groups; `665/2` pp. 29, 35, 38–40 & `665/3` p. 59)
- **Attribution:** `Google Gemini (via Google Antigravity)`
- **Verification Script:** `verify_cat8536_karabin_structural.py` (standalone, read-only; run with `python -B`)

---

## Executive Summary

1. **Openness confirmed:** Both `#8536` and `#8535` are 100% OPEN on `dbourdeau/cyphersolver` (0 issues, 0 PRs, 0 `targets/` folders).
2. **Archival sweep completed (negative for surviving `Karabin` codebook, positive for complete witnesses and historical predecessor):**
   - Downloaded and visually audited all 140 pages of **`I.301.8.665/2`** (via full contact sheets + full-resolution inspection of pp. 28–42, 45, 95): restored the missing 11-group tail of Radiogram 4 (`665/2` pp. 29, 35, 38–40; bringing R4 from 32 to 43 groups) and restored the garbled 5-digit group `55766` in `#8535` (`665/3` p. 50 line 5) to clean 6-digit `544766` (`665/2` p. 33 line 5). Confirmed no `Karabin` keybook or translation exists in `665/2`.
   - Visually audited all 140 pages of **`I.301.8.665/1`** (contact sheets), all 140 pages of **`I.301.8.665/3`** (contact sheets + pp. 44–69, 110–112), sampled **`I.301.8.632/3`** (May–July 1920 XII Army translations, predating Jan 1921), and audited all 485 pages of **`I.301.8.631/1–5`**.
   - **Historical lineage identified (`I.301.8.631/5` p. 66, fol. 466):** **`Молот и Винтовка № 70`** (XII Army -> I Cavalry Army, Aug–Sept 1920, Ukraine/Kiev theater) is the direct 2-digit operational predecessor of `Карабин` ("Carbine" vs "Rifle"): a Russian hybrid letter-plus-syllable table transmitted in 6-digit groups with **arithmetic (carrying) alternating 3-digit subtractors (`142 / 241`, *"odejmowanie arytmetyczne"*)**. `Karabin` (Jan 1921, same theater) upgrades this exact architecture from a 100-entry 2-digit table to a ~290–660-entry 3-digit codebook packed two codes per 6-digit group.
3. **Superencipherment layer completely cracked and verified out-of-sample:**
   - Every 6-digit group `T1 T2` encodes two 3-digit base-table codes `(C1, C2)` via **integer addition mod 1000 with full decimal carries** (`T1 = (C1 + A1) mod 1000`, `T2 = (C2 + A2) mod 1000`), leaving trailing `000` padding unshifted.
   - `#8535` and `#8536` share an identical **period-1 constant additive** with **`A1 - A2 = 126 mod 1000`** (`dotprod = 259` vs 2nd best `86` at shift `25`), exposing an exact carry-verified **10-triple (30-digit) cross-phase repeat** inside `#8536` (`257 606 537 864 323 266 363 788 230 667`, including double-carry `788 + 126 = 914`).
   - Radiograms 3 and 4 share a **period-2 alternating additive** relative to `norm85` (`T2` of `#8535/#8536`): **`K2 = (+16, -100)`** and **`K1 = (+98, -281)`**, **resetting to `K2` on every clear-text break AND every `*000` padding group**. Adding the `*000` reset lifts out-of-sample cross-document overlap against `set85` from `165/331` to **`185/331 = 55.9%`** vs 5,000-trial random-key null `38.58 ± 9.64` (**`z = +15.20`, `0 / 5,000` exceedances**).
4. **Base-table geometry pinned, and why fluent plaintext is unrecoverable ciphertext-only:**
   - Across all **321 six-digit groups / 608 aligned non-`000` triples**, there are **194 distinct codes** (`110` attested `>= 2x` + `84` singletons), `IC = 0.01037` (`1/IC = 96.4`), **Chao1 lower bound >= 286.8 active entries**, Good-Turing coverage `86.2%`.
   - Active codes occupy **`200..930`** (`h = 0`: `0/608`; `h = 1`: `8/608`, `0/110` repeated; `931..999`: `0/110` repeated) with a **strict forbidden tens digit `t = 7`** (`1/277` in `#8535/#8536`, out-of-sample `8/331` in R3+R4 [`z = -2.85`, `1/5,000`], and **`0/110 = 0.0%` across all repeated codes**).
   - Two distinct codebook sections emerge: **Section 1 (`200..399`, `294` tokens = `48.4%`, `67` distinct)** carrying single letters (e.g. `319 = и`) and high-frequency syllables, and **Section 2 (`400..999`, `306` tokens = `50.3%`, `119` distinct)** carrying digits (`439 = 7`, `510 = 8`, `585 = 9`, `654 = 0`, spaced `+71, +75, +69`), syllables, and words, where **units digit `u = 2` is strictly absent (`0/306` tokens, `0/119` distinct codes, `p = 3.6e-6`)**.
   - **Honest verdict:** With `84` singletons, `~290–660` active 3-digit entries, and only `608` total triples (`3.13` tokens per observed code), the base codebook is mathematically below unicity distance without an archival key sheet or a corpus of `~1,500–3,000+` triples.

---

## 1. Openness & Prior-Work Audit

- `dbourdeau/cyphersolver` checked via `gh issue list --state all`, `gh pr list --state all`, the `targets/` tree of `dbourdeau/cyphersolver`, and `catalogue.json`:
  - **0 issues**, **0 PRs**, **0 `targets/` directories** for `#8535`, `#8536`, or `karabin`.
  - `catalogue.json` records both `#8535` and `#8536` as `verdict: "open"` (vetted 2026-12-12).
  - Repository research records (`research/sweep_2026-12-12_wbh_karabin/`, `research/vetting_2026-12-12_dbourdeau_wbh_karabin/`, `research/hunt_2026-12-23/wbh_rest/`) confirm all four parts of `I.301.8.665` were swept for Karabin witnesses; no solution or codebook exists in the repository.
  - All 51 Soviet/Russian key files catalogued in `dbourdeau/cyphersolver` (`targets/`) are 2-digit tables (`n3 = 0`); a full scan of all 338 1918–1924 targets in `dbourdeau/cyphersolver` (`targets/`) confirmed zero matching 3-digit Soviet codebooks (`kodst1920` is the 4-digit Polish General Staff code).

---

## 2. Archival Sweep Summary (CAW-WBH NDWP Oddział II)

| Archive Volume | Pages Audited | Method | Findings |
|---|---|---|---|
| **`I.301.8.665/2`** | 140 / 140 | HTTP Wayback download (133.5 MB), 3 full contact sheets + 150 dpi inspection of pp. 28–42, 45, 95 | **Restored complete Radiogram 4** (pp. 29, 35, 38–40: 43 groups incl. 11-group tail absent on `665/3` p. 59); **restored `#8535` group `544766`** on p. 33 (garbled `55766` on `665/3` p. 50); p. 38 shows Polish pencil crib guesses (`передвижение` / `перегрупирование`) on R4. No codebook or translation. |
| **`I.301.8.665/3`** | 140 / 140 | 3 full contact sheets + full-res pp. 44–45, 47–69, 110–112 | Primary witnesses of `#8535` (p. 50), `#8536` (pp. 54–55, 44–45, 65–67), R3 (pp. 56–58, 61–64, 68–69), R4 partial (p. 59), and Polish analytical worksheets (pp. 47–49, 51–53). No codebook or translation. |
| **`I.301.8.665/1`** | 140 / 140 | 3 full contact sheets | `Strelok`, `Kurgan`, `Kuzniec`, `Klub`, `Kiwer`, `Kaspij` (Nov–Dec 1920, Nov 1921). Zero `Karabin` pages. |
| **`I.301.8.631/1–5`** | 485 / 485 | Header contact sheets + full-page renders of candidate codebook/unnamed tables (`631/5` pp. 11, 19, 24, 31, 42, 44, 66, 67, 71, 75, 76, 77, 81–84) | All surviving Soviet tables are 2-digit (10x10). **Key historical discovery:** `631/5` p. 66 (`Молот и Винтовка № 70`, XII Army, Aug–Sept 1920) documents the exact precursor mechanism: hybrid letter+syllable table in 6-digit groups with arithmetic carrying alternating 3-digit subtractors (`142 / 241`). |
| **`I.301.8.632/3`** | 130 (sampled) | Preview contact sheets (pp. 1–12, 15–130) | Polish `Tłumaczenie szyfrogramu` translations from May–July 1920 (XII Army); predates Jan 1921 `Karabin` traffic. |

### Why the Polish Cipher Bureau's Own Attack Stalled
The surviving Polish worksheets (`I.301.8.665/3` pp. 47–49, 51–53 and `665/2` p. 38) document two distinct analytical phases:
1. On `665/3` p. 53 (`Карабин = 6`), an analyst constructed the standard 29-letter Red Army keyword alphabet (`01=к, 10=а, 20=р, 29=б, 19=и, 09=н`) and tested `ященко` (`15 05 28 09 01 22`) and `гильдуро` against 2-digit splits of R3 (`665/3` p. 58 bottom), which failed.
2. On `665/3` pp. 47, 49, 51, 52, analysts recognized the 3-digit structure, plotted 1000-cell (`10x10x10`) frequency grids, and even observed the empty `t = 7` row on `665/3` p. 49 (`proby na 5.6`: a single tally at `76`). On `665/3` pp. 56–57 they tried 6-digit arithmetic subtractions (`419045`, `210210`), but never isolated the true mod-1000 differences (`126` on `#8535/#8536`; `K2=(+16,-100)` / `K1=(+98,-281)` on R3/R4).

---

## 3. Cryptographic Proof of the Superencipherment Layer

### 3.1 Constant Mod-1000 Superencipherment on `#8535` & `#8536`
Let `norm85` denote the coordinate frame of the second triple `T2` of `#8535` and `#8536` (so `C = (norm85 - A2) mod 1000` for a single unknown constant `A2`).
- Subtracting `126 mod 1000` from `T1` across `#8535` + `#8536` (`141` six-digit groups, `277` non-`000` triples) yields `T1 - 126` vs `T2` dot product **`259`** (second-best over all 999 other shifts: **`86`** at shift `25`).
- Non-carrying digit-wise subtraction mod 10 drops the best dot product to `206`, and split `(h mod 10, tu mod 100)` drops it to `247`, proving **true integer arithmetic mod 1000 with full decimal carries**.
- **Exact 10-triple (30-digit) cross-phase repeat inside `#8536`:**
  - Even phase (groups 15–20, 1-indexed): `583257 732537 990323 392363 914230 793358`
  - Odd phase (groups 48–53, 1-indexed): `383606 663864 449266 489788 356667 358655`
  - After `(T1 - 126) mod 1000`, both decode identically to the 10-triple phrase:
    `257 606 537 864 323 266 363 788 230 667`
  - Seven of the ten pairs involve decimal carries, including a **double carry** (`788 + 126 = 914`).

### 3.2 Period-2 Alternating Superencipherment with `*000` Reset on Radiograms 3 & 4
Relative to `norm85`, Radiograms 3 (`137` groups) and 4 (`43` groups, newly completed from `665/2` pp. 29, 35, 38–40) alternate between two 6-digit integer mod-1000 keys:
- **`K2`:** `T1 = (norm85 + 16) mod 1000`, `T2 = (norm85 - 100) mod 1000`
- **`K1`:** `T1 = (norm85 + 98) mod 1000`, `T2 = (norm85 - 281) mod 1000`
- **Reset rule:** The phase starts at `K2` at every clear-text break **and resets to `K2` immediately after every `*000` padding group**.
  - Without `*000` reset: `165 / 331` (`49.8%`) triples of R3+R4 hit `set85` (the 116 distinct codes of `#8535+#8536`).
  - With `*000` reset: **`185 / 331` (`55.9%`)** hit `set85` (`+20` additional independent cross-document hits!).
  - Across all 50 sub-segments delimited by clear text or `*000`, `K2` beats `K1` on `37` sub-segments, ties on `4`, and loses on `9` short (1–3 triple) numeric blocks whose digit codes (`439, 510, 585, 654`) do not occur in `#8535/#8536`.
- **5,000-trial out-of-sample random-key null control** (deterministic seed `20261227`, uniform random `(k2a, k2b, k1a, k1b)` in `0..999`):
  - **Cross-document overlap (`R3+R4 -> set85`):** observed **`185 / 331`** (`55.9%`) vs null **`38.58 ± 9.64`**, **`z = +15.20`**, **`0 / 5,000` exceedances**.
  - **Out-of-sample `t = 7` depletion in `R3+R4`:** observed **`8 / 331`** (`2.4%`) vs null **`33.13 ± 8.81`**, **`z = -2.85`**, **`1 / 5,000`** at or below observed.

---

## 4. Base-Table Geometry, Offset Constraints & Unicity Proof

### 4.1 Codebook Structure in `norm85` Coordinates (`608` Aligned Triples)
- **Active span:** `200..930` (`h = 0`: `0/608`; `h = 1`: `8/608` singletons, `0/110` repeated; `931..999`: `0/110` repeated).
- **Forbidden tens band `t = 7` (`x70..x79`):**
  - `#8535 + #8536`: `1 / 277` (`0.36%`, solely `740376` in `#8535`).
  - `R3 + R4` (out-of-sample): `8 / 331` (`2.4%`, mostly single-copy variants/phase slips).
  - **Across all `110` codes attested `>= 2x`: `0 / 110` (`0.0%`, binomial `p = 9.3e-6`)**.
- **Two-section partition:**
  - **Section 1 (`200..399`):** `294` tokens (`48.4%` of corpus), `67` distinct codes (`47` attested `>= 2x`). Contains the highest-frequency codes (`367`: 26x, `358`: 20x, `319`: 19x [`и`], `334`: 16x, `257`: 16x, `266`: 12x, `310`: 12x, `323`: 11x, `200`: 11x, `347`: 10x). Units digit `u = 2` is present (`8` tokens: `232` 3x, `242` 2x, `312` 2x, `382` 1x).
  - **Section 2 (`400..999`):** `306` tokens (`50.3%` of corpus), `119` distinct codes (`63` attested `>= 2x`). Contains digit cribs from R3 (`665/3` pp. 57–58: `439 = 7`, `510 = 8`, `585 = 9`, `654 = 0`, spaced by `+71, +75, +69`) and syllables/words. **Units digit `u = 2` is strictly absent (`0 / 306` tokens, `0 / 119` distinct codes, binomial `p = 3.6e-6`)**.

### 4.2 Candidate Absolute Offset `A2` Constraints
Because `t = 7` is absent across all repeated codes and `u = 2` is absent across all of Section 2 (`400..999`), candidate values of the absolute additive `A2` (`C = (norm85 - A2) mod 1000`) cluster tightly around three structural interpretations:

| Candidate `A2` | Hypothesized Base-Table Rule | Forbidden Digit Count in `608 x 3 = 1,824` Digits | Resulting 6-Digit Keys (`#8535/#8536`, `R3/R4 K2`, `R3/R4 K1`) |
|---|---|---|---|
| **`A2 = 083`** | Base-9 / no digit `9` (`0..8`) | `d = 9`: `20 / 1,824` (`1.1%`: `h=0, t=11, u=9`; `p < 1e-55`) | `209083` ; `099983` / `181802` |
| **`A2 = 072`** | No digit `0` (`1..9`, reserving `000` as pad) | `d = 0`: `23 / 1,824` (`1.3%`: `h=4, t=10, u=9`; `p < 1e-50`) | `198072` ; `088972` / `170791` |
| **`A2 = 170` / `180`** | 90 codes/hundred (`10..99` or `00..89`, zero carry bleed on `t`) | `t = 0` or `t = 9`: `9 / 608` (`1 / 277` in `#8535/#8536`) | `296170` ; `186070` / `268889` (or `+10`) |

### 4.3 Unicity Barrier (Why Base-Table Recovery Stops Here)
- **Attestation split:** `194` distinct codes = **`110` attested `>= 2x` + `84` singletons (`1x`, `43.3%` of vocabulary)**.
- **Index of Coincidence:** `IC = 0.01037` (`1 / IC = 96.4` effective equiprobable symbols).
- **Non-parametric codebook size lower bound (Chao1):** `S_obs + f1^2 / (2 * f2) = 194 + 84^2 / (2 * 38) = 286.8` active entries (consistent with `~300–660` active slots inside the `200..930` non-`t=7` grid).
- **Good-Turing coverage:** `86.2%` (`13.8%` of probability mass remains unseen).
- Even with every superencipherment shift removed and verified at `z = +15.20`, assigning ~300–660 arbitrary Russian letters, syllables, digits, and words from `608` tokens (`3.13` tokens per observed code, `84` singletons) cannot yield a unique or falsifiable plaintext reading. Recovery of fluent Russian plaintext requires either locating a surviving `Karabin` 3-digit key table in archival collections outside CAW-WBH `I.301.8.631/1–5` and `I.301.8.665/1–3` (e.g., RGVA/GARF or uncatalogued Polish Oddział II files) or assembling a substantially larger `Karabin` intercept corpus (`~1,500–3,000+` triples).

---

## 5. Reproducibility

Run the standalone read-only verifier (no external dependencies beyond the Python 3 standard library):

```bash
python -B verify_cat8536_karabin_structural.py
```

All collated raw ciphertexts, witness lists, aligned `norm85` triple streams, and exact verification statistics are stored in `karabin_corpus_collated.json`.
