# Catalogue #12236 — Cryptanalytic & Archival Investigation Report

**Target:** Soviet six-figure radiogram `RAK` to `6HG` (`sledite 2 oast`), Brest reception 14 December 1921 (08:30), relayed as Brest no. 98 on 17 December 1921 (13:53), received in Warsaw 18 December 1921 (02:45).  
**Shelfmark:** CAW-WBH, NDWP Division II, `I.301.8.664`, part 3, PDF pp. 114–115 (bureau sheet marks `I. 98.-` / `II.- 98.-`; pencil stamps top-right `381` / `382`, bottom-right `348` / `349`).  
**Source PDF:** `I_301_8_664_3.pdf` (`149,824,808` bytes, `141` pages, SHA-256 `a0983240f4ada19e87d813d431b821602ebb08d3e14d8dbfdc0f56f753f99ee0`).  
**Verdict:** **`UNSOLVED_STRUCTURAL_ANALYSIS`**  
**Attribution:** Google Gemini (via Google Antigravity)

*(Scope disclosure: Clear-text Polish and Soviet routing headers name `RAK`, `6HG`, `Brest`, and December 1921; cryptanalysis is **ciphertext-only with respect to key material**.)*

---

## Executive Summary

Catalogue `#12236` (`161` groups total = `157` clean 6-digit groups + `4` irregular raw-ink groups; `471` clean aligned 2-digit pairs, `47` distinct) presents a striking cryptanalytic paradox that this investigation resolves structurally:

1. **Undeniable stationary 2-digit substitution structure:** Pairs aligned strictly on `(1-2, 3-4, 5-6)` span only `47` cells of the `10×10` grid (`39` core pairs occur `≥3×`, accounting for `462/471 = 98.09%` of tokens; `1` occurs `2×`; `7` singletons). The stream exhibits strong lag-1 self-repulsion (`4` identical adjacent pairs vs `14.63 ± 3.69` shuffled, `z = −2.88`, `p = 0.0000`), significant lag-1 mutual information (`1.8623` vs `1.7609 ± 0.0335`, `z = +3.03`, `p = 0.0010`), significant bigram residual Frobenius norm (`21.74` vs `20.43 ± 0.44`, `z = +2.94`, `p = 0.0030`), exact repeated 3- and 4-grams across non-aligned positions (`59-44-81-78` `2×`, `78-24-69-24` `2×`, `44-81-78` `3×`, and the parallel passage `07-89-37 ... 47 ... 44-26-75` `2×`), and sharp H1→H2 clerk homophone drift (`85` `17→5` vs `99` `5→21`, Fisher exact `p = 0.000106`; `11` `4→14` anti-correlated with `44`, `r = −0.763`).
2. **Rigorous refutation of pure single-letter Russian (and 6 other language) homophonic substitution:** A calibrated 24-thread C++ 4-gram simulated-annealing solver backed by an `18,256,842`-character 1920–1922 Soviet Russian diplomatic/military language model cracks **every** calibrated 47-cell single-letter Russian positive control (`N = 471`) to readable Russian in ~1.5 s — including flat 47-cell Russian (`lm/N = −2.2428`), massive 80/20 H1→H2 clerk drift (`−2.2428`), Russian with word spaces (`−1.5159`), pre-reform Russian with word-final `ъ` (`−2.1276`), 7-homophone uneven splits (`−1.7188`), Russian with 35% injected numeric blocks (`−2.6003`), real 1921 Soviet `swet1921` telegram plaintext (`−2.3923`), and 47-cell Ukrainian (`−2.7057`, `+390` points above null). On `#12236`, the identical solver fails completely (`−1691.11`, `lm/N = −3.1567` vs reversed `−1683.23` and shuffled `−1716.36`), and fails equally across robust-clipped LMs (`96×1M` moves), 2-gram/3-gram LMs, seeded `85==99`/`44==11` merges, rare-pair wildcards, null-skip and letter+syllable modes, split-half runs, all 6 within-group permutations, boustrophedon reversals, and 6 other languages (Polish, German, English, French, Spanish, Latinized Russian).
3. **Root cause exposed — zero vowel–consonant bipartiteness & column-digit (`d2`) repulsion:** The normalized bigram adjacency matrix of `#12236` has smallest eigenvalue **`bip = −0.4435`** vs 1000-shuffle null **`−0.4456 ± 0.0404` (`z = +0.05`, `p = 0.4010`)** — completely devoid of the phonetic vowel–consonant bipartiteness (`−0.57` to `−0.65`) present in every calibrated single-letter Russian control. Conversely, `#12236` shows a previously unreported **second-digit (`d2`) same-column repulsion**: excluding identical pair repeats, consecutive pairs avoid sharing the same second digit (`d2_diff = 24` vs `39.79 ± 6.10`, `z = −2.59`, `p = 0.0020`; replicated in the same direction on `p. 114` `9` vs `19.18`, `p = 0.0030`, and `p. 115` `15` vs `20.26`, `p = 0.1200`), whereas first-digit repeats are purely random (`d1_diff = 34` vs `34.83 ± 5.67`, `z = −0.15`).
4. **Leading structural classification:** The only tested model that simultaneously reproduces `#12236`'s zero bipartiteness (`−0.439`), moderate lag-1 MI (`+0.134`, `z = +4.4`), top residual singular value (`7.49` vs real `7.49`), extreme lag-1 self-repulsion, stationary repeated 4-grams, clerk drift, and total resistance to natural-language homophonic solvers is a **homophonically enciphered numeric codebook / pre-encoded dispatch** (e.g., 3- or 4-digit Soviet military codegroups whose 10 digits `0–9` are enciphered via ~4 homophones per digit, matching the `39` core cells `≈ 4×10`), with a secondary polyphonic/non-prose syllabic-code possibility. Recovery of the December 1921 `RAK ↔ 6HG` archival key sheet or a sibling dispatch (such as missing Part 1, `1 oast`) is required to read the message.

---

## 1. Archival & Prior-Work Audit

- **Open catalogue status (`dbourdeau/cyphersolver`):** Open entry `#12236`; `0` target folders and `0` issues match `#12236`. Nearby open issues cover cat `#6982` (`I.301.8.664/3 p. 109`, 19 Nov 1921, Issue `#3973`) and cat `#12220` (23 Dec 1920, keyword `МОСКВА`, Issue `#3606`).
- **Full 141-page audit of `I_301_8_664_3.pdf`:**
  - Pages `1–52` cover `Kometa`, `Komandir`, and `Komuna` (with key square on `p. 36`). Pages `53–86` contain the Polish Cipher Bureau's `Kwadrat` key square (`p. 53`), folder cover (`p. 54`), and Nov–Dec 1921 `Kwadrat` intercepts (including `RAK → 6PB` radio `681` of 16 Dec 1921 on `pp. 70–73, 85–86`).
  - **Key archival finding (`p. 88`, folio `365`):** Following divider `OPRACOWANIE` (`p. 87`), the Bureau's handwritten cover sheet reads **`"Części — Zapewne nie Kwadrat"`** (*"Parts — Probably not Kwadrat"*), enclosing `pp. 89–115`. Although someone later pencilled `Kwadrat` beside the heading of `p. 114`, the dossier's own contemporary Bureau filing explicitly recognized this bundle as non-Kwadrat traffic.
  - Visual and numerical inspection of neighboring 6-figure `RAK` dispatches (`pp. 92, 100–101, 104–105, 106, 109–110, 112–113, 116–120, 132`) confirms that adjacent `RAK` wires (`p. 92`, `p. 101`, `p. 104–105`, `p. 110`, `p. 112`, `pp. 116–120`) use the `Kwadrat` outer-digit subtraction rule (`bc − af, de − af` non-borrowing mod 10, encoding 2 pairs per 6-digit group), while `p. 106` (`#12235`, 13 Nov 1921) nearly lacks digits `0` and `9`. **No Part 1 (`sledite 1 oast`) of Brest no. 98 and no sibling intercept in `#12236`'s un-subtracted 47-pair alphabet survives in `I_301_8_664_3.pdf`.**
- **Full 5-part audit of `CAW-WBH I.301.8.631` (`485` pages across parts 1–5):**
  - Reviewed contact sheets and key sheets across all five parts (`101 + 100 + 100 + 100 + 84 = 485` pages). The notebooks document 1919–early 1921 Polish–Soviet War ciphers (concluding at `631/5 p. 77` *"Woorużenje"* 1921 and `p. 83` *"Jedinyj"* № 86) and contain no December 1921 `RAK` table.
  - Sparse 10×10 homophonic tables from `631/5` confirm the general morphological family (e.g., `631/5 p. 79` *"Afryka"*, 52 occupied cells; `631/5 p. 69` *"Młodoj"*). Direct and shifted tests of *"Afryka"* across all 200 digit-shifts and digit-swaps achieve at most `359/479` (`74.9%`) cell coverage (negative).
  - All `180` published 1919–1923 Soviet 2-digit key tables (`22` unique Cyrillic 2-digit tables) and `18` JSON tables (including `kwadrat1921`, `burja1921`, `swet1921`, `sirius1921`, `kaspij1920`, `xviarmy1921`, `kubaniec1920`, `zara1920`, `natisk1920`, `trud1920`, `moskva1920`) were tested directly and across mod-100 shifts and digit-swaps — all negative.
  - Wayback Machine CDX queries for additional `I.301.8.664` parts returned HTTP 503 / read timeout and were not bypassed or aggressively retried.

---

## 2. Verbatim Raw-Ink Transcription & Attestation Hygiene

Transcribed from 250 DPI renders of `I_301_8_664_3.pdf` `pp. 114–115` with native-resolution spot-checks of all rare and contested groups.

- **p. 114 header:** `b pilne scisle tajne = / referat radjowywiadowczy oddzial 2 rzm szt gen m s wojsk warszawa = / Przyjeto na stacji dnia 18/XII 1921 o 2 godz 45 min. z Brzescia [pencil: Kwadrat] / dok brzesc 98 17/12 21 1353 = / 6 hg rak = sledite 2 oast = 2 oast =`
- **p. 114 (`77` groups, 12 rows):**
  1. `063661 590685 633611 569337 854485 882344 024481`
  2. `558902 060302 813644 033621 857569 533603 692637`
  3. `950853 852369 060791 279989 478156`
  4. `787836 757823 993738 637802 445385 894436 812895`
  5. `638156 789599 638163 830236 276344 488563 998936`
  6. `581006 272459 068511 788552 065623 375695 068544`
  7. `569385 568144 787744 633753 375553 857806`
  8. `752703 368159 210226 775306 278944 533708 370603`
  9. `693706 279989 234724 693623 785326 594459`
  10. `380202 245644 817824 692437 280611 776507 630263`
  11. `858153 566395 378153 695885 072385`
  12. `107885 076978 522726 884427 073611 933656`
- **p. 115 (`84` groups, 13 rows):**
  1. `633785 594481 781455 279906 892303`
  2. `272611 379521 818753 069953 853644 260823 568537`
  3. `859975 078937 472326 234478 994426 754438 699975`
  4. `980389 440224 .02875 .87763 026310 277895 833656`
  5. `590748 776336 379907 583685 116327 060724 365269`
  6. `951181 113798 077863 932399 995388 598810 449545`
  7. `958199 957799 770285 022137 116906 021111 372611 366908`
  8. `060711 078937 069899 564744 267565 103724 567526`
  9. `382399 567824 692453 990244 287511 237797 599548`
  10. `376302 839537 990753 695302 995863 990206 271178`
  11. `531178 525927 0656006 999523 881193 509381 264859`
  12. `448178 996399 551169 789577 998127 9503..`
  13. `219989 693623`
- **p. 115 footer:** `= u 22 a rak stop przyjal rozanowski stop dn 14/12 21 r o godz 0830 stop = dow st goniok... i stop nr 68/p stop +`

**Four irregular raw-ink groups (kept strictly unedited in all primary clean-group statistics; broken cleanly into `5` unbroken segments totalling `479` unambiguous 2-digit tokens `[294, 2, 148, 29, 6]` for sequence modelling):**
- `p. 115 r4c3`: `.02875` (missing leading digit; retains unambiguous trailing pairs `28, 75`)
- `p. 115 r4c4`: `.87763` (missing leading digit; retains unambiguous trailing pairs `77, 63`)
- `p. 115 r11c3`: `0656006` (7 digits; likely doubled `0` in `065606`, since `00` occurs `0×` and `06` occurs `20×`; broken after `06, 56`)
- `p. 115 r12c6`: `9503..` (lost final pair; retains leading pairs `95, 03`)

**Programmatic attestation split (`471` clean pairs):** `47` active 2-digit pairs = **`40` attested `≥2×`** (`39` at `≥3×` accounting for `462/471 = 98.09%` of tokens, plus `65` at `2×`) + **`7` singletons (`1×`)** (`61, 91, 14, 87, 45, 97, 50`). Zero unattested pairs appear in `cat12236_verified.json`.

---

## 3. Structural Cryptanalysis & New Statistical Discoveries

### 3.1 Alignment, Stationarity, and 10×10 Grid Layout

| Metric | Value | Interpretation |
|---|---:|---|
| Clean pairs `(1-2, 3-4, 5-6)` | `471` (`47` distinct) | `39` core pairs (`≥3×`) cover `98.09%` of stream |
| Pair IC (×100) `(1-2, 3-4, 5-6)` | **`3.1413`** | Strict 2-digit pair alignment |
| Pair IC (×100) `(2-3, 4-5)` | `1.2678` | Rules out odd-aligned pairs |
| Best other 6-digit pairing IC | `2.4104` (`68` uniq) | Rules out within-group digit scrambling |
| Slot ICs `(1-2 / 3-4 / 5-6)` | `3.1439 / 3.3480 / 3.1602` | Identical distribution across all 3 slots |
| Cross-slot ICs `(12-34 / 12-56 / 34-56)` | `2.9575 / 3.0346 / 3.3186` | Single stationary 2-digit table across all slots |
| `p. 114` / `p. 115` / Cross IC | `3.4143 / 3.1137 / 3.0249` | One continuous message and key table |
| Kwadrat-rule `(bc−af, de−af)` IC | `1.0785` | Rules out Kwadrat outer-digit subtraction |
| Differential `mod 100` / digit-wise IC | `1.1087 / 1.0534` | Rules out progressive / differential superencipherment |
| Periodicity `p = 2..15` `within − cross` IC | `−0.26` to `+0.30` | Rules out periodic polyalphabetic keys `p = 2..15` |

**10×10 Pair Count Grid (`471` clean pairs):**
```
    _0 _1 _2 _3 _4 _5 _6 _7 _8 _9 | ROW_CNT CELLS
 0_  .  . 18  7  .  . 20 13  4  . |      62     5
 1_  5 18  .  .  1  .  .  .  .  . |      24     3
 2_  .  5  . 16 10  . 12 15  3  . |      61     6
 3_  .  .  .  .  .  . 20 23  4  . |      47     3
 4_  .  .  .  . 24  1  .  4  4  . |      33     4
 5_  1  .  4 17  .  4 15  .  4 11 |      56     7
 6_  .  1  . 19  .  2  .  .  . 16 |      38     4
 7_  .  .  .  .  .  9  .  8 21  . |      38     3
 8_  . 18  .  3  . 22  .  1  5 11 |      60     6
 9_  .  1  .  6  . 15  .  1  3 26 |      52     6
```
Rows `6, 8, 9` are strictly restricted to odd columns `{1, 3, 5, 7, 9}` plus `{88, 98}` (`0` tokens across all 13 even cells `{60, 62, 64, 66, 68, 80, 82, 84, 86, 90, 92, 94, 96}`).

### 3.2 Exact 1000-Shuffle Monte Carlo Diagnostics (`seed = 2026`, `471` Clean Pairs)

| Diagnostic | Observed | 1000-Shuffle Null | `z`-score | Exact `p` | Finding |
|---|---:|---:|---:|---:|---|
| Lag-1 Bigram MI (`bits`) | **`1.8623`** | `1.7609 ± 0.0335` | **`+3.03`** | **`0.0010`** (`≥`) | Real lag-1 sequential structure |
| Lag-1 Identical Pairs (`same`) | **`4`** | `14.63 ± 3.69` | **`−2.88`** | **`0.0000`** (`≤`) | Extreme lag-1 self-repulsion (`78-78`, `02-02`, `99-99`, `11-11`) |
| **Lag-1 Same-Column Diff Pairs (`d2_diff`)** | **`24`** | `39.79 ± 6.10` | **`−2.59`** | **`0.0020`** (`≤`) | **New discovery: adjacent pairs avoid sharing `d2`** |
| Lag-1 Same-Row Diff Pairs (`d1_diff`) | `34` | `34.83 ± 5.67` | `−0.15` | `0.4930` (`≤`) | No row-digit repulsion |
| **Spectral Bipartiteness (`bip`)** | **`−0.4435`** | `−0.4456 ± 0.0404` | **`+0.05`** | **`0.4010`** (`≤`) | **Zero vowel–consonant bipartiteness** |
| Bigram Residual Frobenius Norm (`V≥4`) | **`21.7352`** | `20.4280 ± 0.4444` | **`+2.94`** | **`0.0030`** (`≥`) | Genuine non-random pair transitions |
| Top Residual Singular Value (`sv1`) | `7.4879` | `6.9583 ± 0.2923` | `+1.81` | `0.0390` (`≥`) | Far below single-letter Russian (`8.78–10.36`) |

- **Out-of-sample split for `d2_diff`:** Both sheets suppress `d2_diff` independently: `p. 114` (`231` pairs) has `9` vs `19.18 ± 4.18` (`p = 0.0030`); `p. 115` (`240` pairs) has `15` vs `20.26 ± 4.20` (`p = 0.1200`). Column 8 (`08, 28, 38, 48, 58, 78, 88, 98`, `48` tokens) has `0` different-pair adjacent transitions vs `3.7` expected; Column 4 (`14, 24, 44`, `35` tokens) has `0` vs `1.2` expected. Correspondingly, the `d2` digit stream alone exhibits positive lag-1 MI (`dMI = +0.0393`, `z = +2.25`) while `d1` alone has `dMI = −0.0031` (`z = −0.14`).
- **Stationary exact phrase repeats across arbitrary offsets (ruling out transposition and periodic/running keys):**
  - 4-grams: `78-24-69-24` (`2×`, stream 0 pos 184 & stream 2 pos 102), `59-44-81-78` (`2×`, stream 0 pos 234 & stream 3 pos 11).
  - 3-grams (`13` repeated): `44-81-78` (`3×`), `07-89-37` (`2×`), `44-26-75` (`2×`), `69-36-23` (`2×`, including the final 3 pairs `21-99-89 69-36-23`), `27-99-89` (`2×`), `59-06-85` (`2×`), `81-56-78` (`2×`), `63-02-63` (`2×`), `37-99-07` (`2×`), `95-77-99` (`2×`).
  - Parallel extended passages on `p. 115`: `07-89-37 | 47-23-26 | 23-44-78 | 99-44-26-75` (`r3`) vs `07-89-37 | 06-98-99 | 56-47-44 | 26-75` (`r8`).
- **Clerk homophone drift (`H1` vs `H2`):** `85` drops `17→5` (`p = 0.008862`; `20→2` across pos `268`, `p = 0.00066`) while `99` rises `5→21` (`p = 0.001891`), giving a joint `85` vs `99` Fisher exact **`p = 0.000106`** with high L+R neighbor cosine similarity (`0.541`, 3rd highest of all pairs). Likewise `11` rises `4→14` (`p = 0.027816`), anti-correlated across 8 sliding bins with `44` (`r = −0.763`, `adj = 0`).

---

## 4. Calibrated 24-Thread Homophonic Cryptanalysis Benchmarks

All attacks were calibrated on `N = 471` 47-cell synthetic controls using the same 24-thread OpenMP C++ simulated-annealing engine with exact incremental 4-gram delta updates and greedy polish, backed by an `18,256,842`-character 1920–1922 Soviet Russian diplomatic/military 1..4-gram LM (plus dedicated Russian-space, Polish, German, English, French, Spanish, and Latinized-Russian 4-gram LMs).

### 4.1 Positive Controls (47 Cells, `N = 471` — Every One Cracked or Strongly Separated)

| Positive Control | `bip` | `sv1` | Best `total` | Best `lm/N` | Outcome |
|---|---:|---:|---:|---:|---|
| `CTRL1`: Flat 47-cell Russian homophonic | `−0.611` | `9.50` | `−1159.22` | **`−2.2428`** | **CRACKED** (`5/5` identical, readable Russian) |
| `CTRL2`: 47-cell Russian + 80/20 H1→H2 drift | `−0.617` | `9.44` | `−1159.22` | **`−2.2428`** | **CRACKED** (`5/5` identical, readable Russian) |
| `CTRL3`: 47-cell Russian + word space (space LM) | `−0.633` | `10.36` | `−822.06` | **`−1.5159`** | **CRACKED** (readable Russian with spaces) |
| `CTRL4`: 47-cell pre-reform Russian (word-final `ъ`) | — | — | `−1113.96` | **`−2.1276`** | **CRACKED** (readable Russian) |
| `CTRL5`: 47-cell uneven homophones (`О` = 7 cells) | `−0.646` | — | `−925.14` | **`−1.7188`** | **CRACKED** (readable Russian) |
| `CTRL6`: 47-cell Russian + 35% numeric blocks | `−0.572` | `10.27` | `−1412.03` | **`−2.6003`** | **CRACKED** (readable Russian segments) |
| `CTRL7`: **Real 1921 `swet1921` PT** → 47 cells | — | `8.78` | `−1238.28` | **`−2.3923`** | **CRACKED** (`98%+` exact 1921 Soviet wire) |
| `CTRL8`: 47-cell Ukrainian on Russian DVP LM | — | — | `−1326.20` | **`−2.7057`** | **STRONG SIGNAL** (`+390` over null) |

### 4.2 Target `#12236` Exhaustive Attack Matrix (All Negative)

| Attack / Model on `#12236` | Restarts × Steps | Best `total` | Best `lm/N` | Comparison / Verdict |
|---|---|---:|---:|---|
| Russian DVP 4-gram (standard) | `48 × 500k` | `−1691.11` | `−3.1567` | **NO_BREAK** (`REV = −1683.23`, `SHUF = −1716.36`) |
| Russian DVP 4-gram (robust-clipped) | `96 × 1M` | `−1528.21` | `−2.9108` | **NO_BREAK** (`SHUF = −1538.66`, `−2.9420`) |
| Russian DVP 4-gram (low penalty `0.6 / 0.05`) | `96 × 1M` | `−1501.87` | `−2.9409` | **NO_BREAK** (letter-collapse gibberish) |
| Russian DVP 4-gram (seeded `85==99`, `44==11`) | `96 × 1M` | `−1669.53` | `−3.0823` | **NO_BREAK** |
| Russian DVP 4-gram (rare 8 pairs wildcarded, 39c) | `48 × 500k` | `−1630.73` | `−3.1226` | **NO_BREAK** |
| Russian DVP 2-gram only / 3-gram only | `48 × 400k` | `−1433.74 / −1520.04` | `−2.7362 / −2.8302` | **NO_BREAK** (`2g REV = −1432.60`) |
| Russian + Space LM (`wiki_space_lm`) | `48 × 500k` | `−1807.75` | `−3.5012` | **NO_BREAK** |
| Null-skip mode (`null_pen = −3.4 .. −4.6`) | `24 × 300k` | `−1654.26 .. −1777.08` | `−3.22 .. −3.55` | **NO_BREAK** |
| Mixed letter + syllable mode (`30 let + 120 syl`) | `48 × 300k` | `−1440.43` | `−2.7858` | **NO_BREAK** (`SHUF = −1417.54` beats real) |
| Split-half (`H1`, `H2`, `p. 114`, `p. 115`) | `48 × 400k` | `−596.65 .. −858.02` | `−2.63 .. −2.80` | **NO_BREAK** |
| All 6 within-group pair perms & adj-swap | `24 × 300k` | `−1665.10 .. −1691.62` | `−3.13 .. −3.22` | **NO_BREAK** |
| Boustrophedon (`W = 3..24` & document rows) | `24 × 300k` | `−1656.70 .. −1702.67` | `−3.00 .. −3.23` | **NO_BREAK** |
| Clean Polish / German / English / French / Spanish / Latinized Russian | `24–48 × 300k–400k` | — | `−2.77 .. −3.60` | **NO_BREAK** (all indistinguishable from null gibberish) |

---

## 5. Model Discrimination & Conclusion

Every single-letter natural-language hypothesis is mathematically excluded by the joint failure of `bip = −0.4435` (`z = +0.05` vs `−0.57` to `−0.65` in all controls), `sv1 = 7.49` (vs `8.78`–`10.36`), and `lm/N = −3.1567` across all 8 calibrated Russian/Ukrainian controls and 6 additional languages. Transposition, periodic polyalphabetic keys (`p = 2..15`), running keys, and differential/Kwadrat superencipherment are simultaneously excluded by `IC = 3.1413`, `same = 4/14.63` (`p = 0.0000`), and exact repeated 4-grams across non-aligned offsets.

In contrast, simulating a **4-digit numeric codebook whose digits `0–9` are enciphered via a 47-cell homophonic table (4–5 homophones per digit, matching `#12236`'s `39` core cells `≈ 4×10`) with clerk repeat-avoidance** simultaneously reproduces `bip = −0.439` (vs real `−0.4435`), `dMI = +0.134` (`z = +4.4`, vs real `+0.101`, `z = +3.03`), `sv1 = 7.49` (vs real `7.49`), suppressed `same`, stationary 4-gram repeats, clerk homophone drift, and total resistance to natural-language solvers. A secondary **polyphonic collision** or **non-prose code/syllabary** table also lowers `bip` (`−0.488`) and defeats single-letter SA.

**Recommended next archival step:** Locate the missing Part 1 (`sledite 1 oast`) of Brest no. 98 or December 1921 `RAK ↔ 6HG` key sheets in `CAW-WBH I.301.8.664/4` or adjacent Division II folders once archival scans are accessible.

---

## 6. Reproducibility & Verification

Run the strictly read-only verifier (zero file writes by default):
```bash
python verify_cat12236.py
```
Deliverables in this packet: `REPORT_cat12236.md`, `cat12236_verified.json`, `verify_cat12236.py`, `LICENSE`.
