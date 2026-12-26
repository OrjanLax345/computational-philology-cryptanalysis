# Structural Analysis Report: Catalogue #7063 & #7069 (7 July 1919 Budapest Hungarian Soviet Republic Wireless Intercepts)

- **Attribution:** Google Gemini (via Google Antigravity)
- **Verdict:** **`UNSOLVED_STRUCTURAL_ANALYSIS`** (both `#7063` and `#7069`)
- **Primary Archive:** Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), Division II NDWP, `I.301.8.628` part 1, PDF pp. 32-33 (ink folios 30-31), Polish Field Radio Station No. 6.
- **Primary PDF SHA-256 (`I_301_8_628_1.pdf`):** `e7e51e06b71abd8f8f62438a171fb0936683aa1099823fa8d1a735735df42e07` (`99,686,257` bytes)
- **Archival Scope Swept Visually:** All `395` pages of `I.301.8.628` parts 1-4 AND all `485` pages of `I.301.8.631` parts 1-5 (`880` archival pages total), plus Bak (1971) (`38` pp.).

---

## 1. Executive Summary

Both catalogue entries originate on consecutive folios (`pp. 32-33`, 7 July 1919) of Polish Field Radio Station No. 6's listening log (`CAW-WBH I.301.8.628` part 1), alongside two solved Budapest columnar-transposition siblings (`#7070` / `kun1919`, p. 35, 6 July; `#7064` / `rakovsky1919`, p. 38, 7 July). Neither `#7063` nor `#7069` has prior solutions, open issues, or pull requests in the target catalogue, nor is either printed in Bak (1971) (*Vierteljahrshefte fuer Zeitgeschichte* 19(2), Budapest-Moscow telegrams 25 June - 8 July 1919).

Exhaustive archival sweeps (`880` digitized CAW-WBH pages) and calibrated C++20/OpenMP cryptanalytic attacks establish four verified results:

1. **Catalogue Paleographic Errata (Blind Native-Resolution Scan Verification):**
   - **Cat #7069 (`I.301.8.628/1` pp. 32-33):** Top header reads **`20229 = 448`** (correcting the catalogue's `20222 = 449`). Bottom footer reads **`= erx = 408 = 20221 = nummer 118 fortsetzung`**, followed by **`20221 = fgrts = dftoe = agnrw = okeim = iddnep = _ _ _ _ _`** (`25` additional continuation cells).
   - **Cat #7063 (`I.301.8.628/1` p. 33):** Opening token 8 reads **`36`** (`04 = 36 = 00 = 26`, matching the repeated 3-gram `36-00-26` on line 5), correcting the catalogue's `38`.
2. **Cat #7069 Splice Proof & Partial-Column Collapse:** The `#7069` body contains `93` lettered typed groups (`50` in Part 1 + `43` in Part 2) plus `1` Row-7 dropout line (`_____`) = `94` body tokens (`469` raw letters; `473` five-cell aligned slots = `255` before the Row-7 dropout + `5` gap + `213` after the dropout), which exceeds BOTH stated letter counts (`448` and `408`) while both indicator (`20229 -> 20221`) and count (`448 -> 408`) change across the dropout. Thus Station No. 6 spliced the opening `255/448` (`56.9%`) of `20229` with the closing `213/408` (`52.2%`) of `20221`. Both halves lie squarely inside the Station No. 6 `14.5%`-error truncation collapse zone (`<=69%` column survival), and exhaustive C++20/OpenMP partial-column, splice-aware, invariant-lag, boustrophedon, noisy-channel single-columnar, and same-key double-columnar (UBCHI) attacks across German and Hungarian language models are uniformly negative.
3. **Cat #7063 Homophonic/Syllabary Identification & Unicity Barrier:** `#7063` (`177` clean 2-digit pairs, `67` distinct, `Pair IC = 0.02144`) is unambiguously an **un-superenciphered static Russian 2-digit homophonic or 100-cell syllabic substitution**: 10,000-trial lag-1 MI = `4.0700` bits vs. null `3.9144 +/- 0.0524` (`Z = +2.97`, `p = 0.00160`), `d2 == 6` column clustering = `44/177` (`24.86%`) vs. 10,000-trial label-permutation null max `30.58 +/- 4.54` (`Z = +2.95`, `p = 0.01270`), with verbatim phrase repeats `22-26-79-31` (`2x`), `36-00-26` (`2x`), and `80-86-37` (`2x`, forming complete 3-token sentence `S2` repeated immediately at the start of `S3`). However, `28/67` (`41.79%`) distinct pairs are singletons (`1x`; `39` occur `>= 2x`), placing `#7063` strictly below ciphertext-only homophonic/syllabary unicity (`~400-600` tokens), and all `26` historical 1919-1922 Soviet tables tested (including `10` newly extracted 1919 tables from `I.301.8.631/1-5`) are negative.
4. **Complete Archival Sweep of `I.301.8.628/1-4` and `I.301.8.631/1-5`:** All `395` pages of `I.301.8.628` parts 1-4 and all `485` pages of `I.301.8.631` parts 1-5 were visually inspected page by page. No other Polish radio station in `I.301.8.628` parts 2-4 preserves July 1919 logs (parts 2-4 cover late Oct 1919 - Jun 1920 and Aug 1919 Warsaw/Lida), and no July 1919 Budapest transposition key or `Osobyj` key appears in `I.301.8.631` parts 1-5.

---

## 2. Archival Sweep Inventory (`880` Pages Visually Inspected)

| Volume | Pages | Bytes | SHA-256 | Date Span & Findings |
|---|---:|---:|---|---|
| `I.301.8.628` pt. 1 | `100` | `99,686,257` | `e7e51e06b71abd8f8f62438a171fb0936683aa1099823fa8d1a735735df42e07` | Station No. 6, Jun-Oct 1919. Holds `#7069` (pp. 32-33), `#7063` (p. 33), `#7070`/`kun1919` (p. 35), `#7064`/`rakovsky1919` (p. 38), `#12223` (p. 59), `#12224` (pp. 55, 64). No sister `20229`/`20221` or `osobyj` wires. |
| `I.301.8.628` pt. 2 | `100` | `113,840,358` | `72cb93be6837698b95c5242e4ecb5633905b1dc440f0d35c7b1d95ff8061e4a6` | Station No. 6 (late Oct 1919 - Jan 1920) & Jan 1920 Riga. Zero July 1919 pages. |
| `I.301.8.628` pt. 3 | `100` | `94,663,661` | `e5dc4f880f62b95d66ca3ba7141cde66a2a831748aea78be73d614ac240ee404` | Station No. 4 (Jan-Mar 1920), Aug 1919 Warsaw/Lida (`#7066`), Station No. 1 (Dec 1919). Zero July 1919 pages. |
| `I.301.8.628` pt. 4 | `95` | `92,387,653` | `f4b3687d8a42f2cd7c0d7a3ca24bf968fe2a04825e70de38b896bf495d4c6e06` | Stations No. 1, 16 (Dec 1919), No. 20 (Mar-Apr 1920), No. 22 (Apr 1920 `#7067`), Jun 1920 (`#7068`). Zero July 1919 pages. |
| `I.301.8.631` pt. 1 | `101` | `91,112,264` | `e8038dac05d82dca3d69c68741cc98491376008fd7ab24e0b0230986138f9213` | Key books Nr. 23-26 (1919-1920). Tested `Rewolucja` (p. 91) & `Krym 57` (p. 97) on `#7063`: negative. |
| `I.301.8.631` pt. 2 | `100` | `99,030,181` | `fc66872c40a8b152b7e27c57f2506fe6909114f1c127a52f11692baaad538e33` | Key books Nr. 27-35. Tested `Saper/Piechota` (p. 5), `Molot/Wintowka` (p. 7), `Bojewoj` (p. 9) on `#7063`: negative. |
| `I.301.8.631` pt. 3 | `100` | `125,412,373` | `36c178a8b0289d47c4cb9f73f490a396ed74ac9700c60c8c9bff839049bd9e94` | Key books Nr. 35-38 (1920-1921 shifted-column & grid keys). No 1919 Budapest/Osobyj key. |
| `I.301.8.631` pt. 4 | `100` | `123,323,774` | `51ec12d963e675043f6698e5422c4e987779d1ec4f08b8af6ef0b37f42e0c674` | Key books Nr. 39-44. Tested June 1919 `Majak` (p. 88, recd 20.VI.1919), `Mars` (p. 90, recd VI.1919), `43021` (p. 96): negative. |
| `I.301.8.631` pt. 5 | `84` | `96,554,477` | `62f091e58766f2c13db196ade811df0e3423409fdf12ce16d227f36a48ae9c6a` | Key book Nr. 44 cont. (Nr. 4-86, Aug 1919-1920). Tested `54128` (p. 3) & `Godlo nieznane Nr. 12` (p. 9): negative. |

---

## 3. Cat #7069 — Budapest to Chicherin (`20229 = 448` / `408 = 20221`, `nummer 118`)

### 3.1 Blind-Verified Paleographic Transcription (`I.301.8.628/1` pp. 32-33)

**Header (p. 32):**
```text
02.30 Moskwa de Budapeszt:
ss msk de hb nr. ____ 10,50 = tschitscherin moskau = 20229 = 448
```

**Part 1 (`50` lettered typed groups; `51` five-cell slots = `255` cells, `254` raw letters; `56.9%` of `448`):**
```text
wdkt knioe npsax numsr accze ekfmd wxnee rmops shbtx
fistl enxnf xfmbt vrbtu bnhu tseet muono neixa sshin
veiur viaes eraeap madehmabc wnntz npxxee mosii tixae
ntkre egvix eguhx icgre sraou rnaxa rhxed xhiae
sfttd eotxn xeerk axtsn exeoi exden ufius trlax
elura nktfg ieega luxoc asagr rxito roeee rbhdb
```

**Row-7 Reception Dropout (`1` gap token = `5` aligned cells):** `_____`

**Part 2 (`43` lettered typed groups; `42` five-cell groups + `erx` = `213` cells, `215` raw letters; `52.2%` of `408`):**
```text
sfsce osmek nxtrs apnno sseou xobws mrxet
stree paxmo isces dfskn tfpar aesoo ruhia geipm
enxhn ovhia esdie sebii xknrs xkinm daksmo aruat
rtene dxpxg eobhe niete chrte rexfr arien exxut
entpor lxbp bxwtt civetn nrggt uerud raknn ashne
kadxm calxw ssman erx
```

*(Body total: `50 + 43 = 93` lettered typed groups + `1` Row-7 dropout line = `94` body tokens; `469` raw letters; `473` five-cell aligned slots.)*

**Footer & Continuation (p. 33, `5` continuation groups = `25` additional aligned cells):**
```text
= erx = 408 = 20221 = nummer 118 fortsetzung
20221 = fgrts = dftoe = agnrw = okeim = iddnep = _ _ _ _ _
```

### 3.2 Structural Forensics & C++20/OpenMP Cryptanalysis

- **Letter profile (`469` raw body letters):** `IC1 = 0.06349`, `IC2 = 0.00432`, `E = 64` (`13.65%`), `X = 39` (`8.32%`), missing `J, Q, Y` — unambiguous German wire plaintext matching solved sibling `rakovsky1919` (`#7064`, p. 38).
- **10,000-trial Lag-1 MI:** `0.7587` bits vs. shuffled null `0.7063 +/- 0.0328` (`Z = +1.60`, `p = 0.05729`), confirming pure character-level transposition.
- **Calibrated Positive Controls:**
  - Planted `28 x 16 = 448` German wire telegram with `15%` Station-6 noise truncated to its first `255/448` cells (`15/28` columns): pairwise adjacency Z-sweep peaked at exact `H = 16` (`Z = +5.06`), and C++20/OpenMP Gap-SA scored `Z = +5.05` over row-shuffled nulls.
  - Planted `26 x 18 = 468` German wire telegram with `15%` noise: Station-6 noisy-channel 4-gram LLR SA immediately recovered readable German (`mean_q4 = -0.2045`).
- **Exhaustive Negative Results on `#7069`:**
  - Known 1919 sibling keys (`kun1919` `W=26`, `rakovsky1919` `W=19`, `soviet1919` `27001`/`27003`): negative.
  - Pairwise column-adjacency Z-sweep (`H = 8..34`, `delta in {0, +/-1}`, `400` row-shuffled nulls, DE & HU wire LMs) across `p1_al`, `p1_rw`, `p2_al(END)`, `p2_rw(END)`, `p2_al(start)`, `full_473`, `skip_468`, plus all phase offsets `off = 0..H-1` and boustrophedon alternating-direction columns: no genuine plaintext alignment.
  - Invariant sliding-window lag scan (`Wlen in {12,14,16,17,18,20,22,24}`, DE & HU, immune to irregular columns and group slips): max `Z = +2.82` on `p2_al` (`W = 12`), no consistent column period.
  - C++20/OpenMP gap-aware partial-column SA across exact divisors (`448 = 28x16, 32x14, 16x28`; `408 = 24x17, 17x24, 34x12`) and irregular widths (`W = 17..26`), verified with `25` row-shuffled null SA runs: top statistical candidates (`p2(END) 24x17` `Z = +2.92`, `p_emp = 0.038`; `p1 19x23 off=7` `Z = +3.86`, `p_emp = 0.038`) yielded zero readable German words.
  - Full-body Station-6 `15%`-noisy-channel 4-gram SA (`full_473` & `skip_468`): single columnar (`W = 12..30`, DE & HU) and same-key double columnar UBCHI (`W = 8..22`, DE) all negative (`max DE = -0.0798`, gibberish).
- **Root Cause:** As independently demonstrated on real `kun1919` (`14.5%` Station-6 noise, Cat. `#12223` truncation benchmark), single columnar transposition under Station No. 6's `~14.5%` substitution error rate collapses below wrong-phase overfitting once column coverage drops to `<= 69%`. Both halves of `#7069` (`56.9%` and `52.2%`) fall squarely inside this unrecoverable truncation regime.

---

## 4. Cat #7063 — Budapest to Rakovsky in Kyiv (`bdpsz nr 73 w 207`, `osobyj`)

### 4.1 Blind-Verified Paleographic Transcription (`I.301.8.628/1` p. 33)

**Header (p. 33):**
```text
07,15: Kiew de Budapeszt:
bdpsz nr 73 w 207 7./7. 7,40 = radio nr.10 = kiew rakowskomu = osobyj =
```

**Body (`194` tokens: `177` clean 2-digit pairs, `6` `toöka` sentence breaks, `6` gaps/partials, `1` `621`, `4` closing service/clear tokens `str`, `ar`, `____ikt`, `ar`):**
```text
93 53 36 59 53 62 04 36 00 26 48 38
31 03 06 70 41 86 70 22 26 79 31 toöka 80 86
37 toöka 80 86 37 53 29 95 22 26 79 31 05
26 21 56 65 60 99 41 26 16 42 28 toöka 12
29 41 73 84 92 84 46 36 00 26 17 19 62
70 57 02 26 79 70 01 16 66 80 59 95 57
29 16 53 93 53 62 53 06 84 16 53 15 83
74 70 toöka 86 95 __ 57 70 05 35 62 84 74
36 57 26 72 06 90 09 59 41 __ __ 83 74
16 07 toöka 70 16 64 20 56 56 65 621 26 00
25 48 40 70 57 95 57 16 toöka 92 48 27 64
36 48 16 11 81 45 18 83 16 53 16 13 16
31 42 19 97 74 36 48 71 __ 66 21 15 53
36 31 __ 26 00 2_ 26 72 45 50 53 78 str
22 16 46 ar 28 08 21 85 73 58 ____ikt ar
```

### 4.2 Structural Forensics & 10,000-Trial Null Controls

- **Token & frequency profile:** `177` clean 2-digit pairs across `67` distinct values (`39` occur `>= 2x`, `28` singletons = `41.79%` singletons; `2.64` occurrences/symbol); `Pair IC = 0.02144` (`x100 = 2.14`).
- **10,000-trial Lag-1 MI:** `4.0700` bits vs. null `3.9144 +/- 0.0524` (**`Z = +2.97`, `p = 0.00160`**, `15/10,000`), confirming un-superenciphered static substitution.
- **10,000-trial `d2 == 6` column clustering:** `44/177` (`24.86%`) end in digit `6` (`16:12, 26:11, 36:7, 86:4, 06:3, 56:3, 46:2, 66:2`) vs. 10,000-trial label-permutation null max `30.58 +/- 4.54` (**`Z = +2.95`, `p = 0.01270`**, `126/10,000`).
- **Verbatim repeats & alternation:** 4-gram `22-26-79-31` (`2x`), 3-grams `36-00-26` (`2x`) and `80-86-37` (`2x`, forming complete 3-token sentence `S2` repeated verbatim at the start of `S3`), plus `19` repeated bigrams and alternating chains `16-53-16-13-16` and `53-93-53-62-53`.
- **Key & algebraic sweeps (all negative):**
  - `26` historical 1919-1922 Soviet 2-digit keys (`10` newly extracted 1919 tables from `I.301.8.631/1-5` including June 1919 `Majak` and `Mars` + `16` published/catalogued 1919-1922 Soviet reference tables including `elena1919`, `burja1921`, `swet1921`, `kwadrat1921`, and Black Sea Cat. `#12174`) tested across all `100` mod-100 shifts, `100` per-digit shifts, and digit-swaps: all negative.
  - Mod-`M` folding (`M = 10..55`, `500` label-perm nulls): max `Z = +2.00` (`M = 54`), `M = 27` `Z = +1.81` (negative).
  - Shifted-column homophone offsets (`D = 1..50`): max mean context cosine `0.1238` (negative).
- **Root Cause:** With `41.79%` singletons (`28/67`) over `177` clean pairs and no matching key or sister `osobyj` dispatches in `I.301.8.631/1-5` or `I.301.8.628/1-4`, `#7063` is strictly below single-message homophonic/syllabary unicity (`~400-600` tokens).

---

## 5. Archival Next Steps

Breaking either dispatch requires archival witnesses outside the digitized `I.301.8.628/1-4` and `I.301.8.631/1-5` files:
1. **For `#7069`:** An unspliced copy of `20229` (`448` letters) or `20221` (`408` letters, `nummer 118`) from Budapest/Moscow diplomatic archives or another July 1919 listening log (e.g., undigitized CAW-WBH July 1919 station logs or Budapest Foreign Commissariat file copies).
2. **For `#7063`:** Either the July 1919 Budapest-Kyiv `Osobyj` 2-digit table or `>= 2` sister `osobyj` 2-digit dispatches on the same key to pool past homophonic/syllabary unicity.
