# Structural Analysis Report: Catalogue #12223 — Budapest to Moscow Five-Letter Radiogram, Ref. 20240 (Part 5, 22 July 1919)

- **Attribution:** Google Gemini (via Google Antigravity)
- **Verdict:** **`UNSOLVED_STRUCTURAL_ANALYSIS`**
- **Cipher Class:** Confirmed **pure character-level transposition** (monographic IC `0.06843`, digraphic IC `0.00478` vs. shuffled null `0.00469 ± 0.00044`, `z = +0.22`; natural-language unigram peak at Caesar shift `0` across all tested European languages).
- **Archive:** Central Military Archive, Military Historical Bureau, Warsaw (CAW–WBH), Division II NDWP, `I.301.8.628` part 1, PDF p. 59 (ink folio `57`), Field Radio Station No. 6 log `L.op. 109`, sheet `3.)`, dated `dnia 22. lipca 1919.` on sheet `1.)` (PDF p. 57).
- **Source PDF SHA-256:** `e7e51e06b71abd8f8f62438a171fb0936683aa1099823fa8d1a735735df42e07` (`99,686,257` bytes)
- **Native-Resolution p. 59 Render (`5145 × 8184 px`) SHA-256:** `051ef86213a800a2510af3c7784ad830267ee70cf08f1634a3dd4bb5ae6cf5eb` (`14,175,599` bytes)

---

## 1. Executive Summary

Catalogue `#12223` (`20240 = fünfter teil`, 22 July 1919) is one of the final encrypted Budapest–Moscow radiograms of the Hungarian Soviet Republic, recorded by Polish Field Radio Station No. 6 in the same listening log (`I.301.8.628` part 1) as two solved single columnar transposition siblings (`#7070` / `kun1919`, 6 July, `26 × 22 = 572` Hungarian; `#7064` / `rakovsky1919`, 7 July, `19 × 9 = 171` German) and two open Budapest–Moscow siblings (`#7069` / `20222`, p. 32, `449` letters; `20221`, p. 33, `408` letters).

This study establishes three verified findings:

1. **Paleographic & Archival Verification:** Full-resolution (`5145 × 8184 px`) bare-ink inspection confirms `42` typed groups (`211` typed letters: `26` groups in Segment 1, `16` in Segment 2), corrects `4` glyphs against the existing catalogue transcription (`aieer` vs. `aiser`, `hoaoh` vs. `hoach`, `eiacc` vs. `eiecc`, `rpriu` with horizontal strikethrough/overbar vs. `rpriä`), documents a cancelled false start between `iweso` and `xsfni`, confirms `seebnl` as a 6-letter operator-slip group (`5` transmitted cells under the Station No. 6 convention), and records the omitted closing service header `= rd ? msk de hb =`. Parts 1–4 of ref. `20240` do not appear in `I.301.8.628` part 1, and Wayback CDX queries for `I_301_8_628_{1..4}.pdf` returned timeouts / HTTP 503.
2. **Exhaustive Calibrated Refutation of Full-Message Transpositions (`N ≈ 220–240`):** Using 24-thread C++20/OpenMP simulated annealing with both clean and **Station No. 6 15%-noisy-channel centered-LLR 4-gram/3-gram/2-gram language models** across 5 languages (**German, English, French, Hungarian, Russian**), every solver was first calibrated on real `rakovsky1919` (`14/19` joins vs. `9/19` clean), real `kun1919` (`25/26` joins), and planted `#12223`-geometry dual-gap controls (100% exact key recovery even at `15%` Station-6 noise). Across `>10,000` SA configurations — covering complete rectangles (`R = 6..24`), **independent 2-phase complete rectangles** (`R = 8..16`, all `(p1, p2)` immune to arbitrary `start_gap` and `mid_gap`), ragged rectangles (`W = 8..28`, 12 gap geometries, 5-cell and 6-cell `seebnl`), directional/irregular variants (`inv_ragged`, `rev_ragged`, `boustro_cols`, `boustro_rows`, WWI disrupted triangular, Myszkowski), same-key ÜBCHI (`W = 7..22`, `0..3` nulls), Nihilist transposition (`15×15`, `16×16`), two-key double columnar (`{7..13}^2`), and all 4 known 1919 keys (`kun1919`, `rakovsky1919`, `soviet1919` `27001`/`27003`) — **zero genuine plaintext solutions exist**.
3. **Empirical Front-Truncation Collapse Proof:** Unlike `kun1919` (`572` cells), `rakovsky1919` (`171`), `20222` (`449`), and `20221` (`408`), `#12223` opens with `----- . ----- ,` — having missed the transmission header and stated letter count entirely (analogous to the truncated `Carskie Sioło` intercept directly below it on p. 59). Empirically truncating **real `kun1919`** (`26 × 22 = 572`, `14.5%` real Station-6 noise + `10`-cell middle gap) demonstrates a sharp collapse: while `100%` coverage (`26/26` columns) separates true phase `p = 0` by `delta = +0.4110` (`25/26` joins), dropping to `<= 69%` coverage (`<= 18/26` columns) drives `true_p0` **below** wrong-phase overfitting (`delta = -0.1751` at `69.2%`, `-0.3848` at `38.5%` / `220` cells — matching `#12223`'s exact received span), and even a separator-column island detector ranks true `p = 0` only `19/22`. Single-witness ciphertext-only recovery is therefore blocked pending intact scans of CAW–WBH `I.301.8.628` parts 2–4 (to recover the missing opening or Parts 1–4 of `20240`).

---

## 2. Prior-Work & Same-Volume Sibling Audit

- **Prior work:** `0` matching solved targets, open/closed issues, or pull requests for catalogue `#12223` or reference `20240`.
- **Same-volume siblings (`I.301.8.628` part 1, all 100 pages inspected):**

| Catalogue | PDF Page | Ref. | Date | Direction | Length / System | Status |
|---:|---:|---|---|---|---|---|
| `#7069` | p. 32 | `20222` | Early July 1919 | Moskwa de Budapeszt | `449` letters, `~6% X`, `=`-delimited | Open |
| — | p. 33 | `20221` | Early July 1919 | Moskwa de Budapeszt | `408` letters (`nummer 118 fortsetzung`) | Open |
| `#7070` | p. 35 | `20204` | 6 July 1919 | Budapeszt de Moskwa | `26 × 22 = 572` Hungarian single columnar (`14.5%` errors) | Solved (`kun1919`) |
| `#7064` | p. 38 | `10003` | 7 July 1919 | Kijow de Budapeszt | `19 × 9 = 171` German single columnar (`14.0%` errors) | Solved (`rakovsky1919`) |
| **`#12223`** | **p. 59** | **`20240`** | **22 July 1919** | **Moskwa de Budapeszt** | **`211` typed letters (`42` groups) + front/mid gaps** | **Open (this study)** |

---

## 3. Native-Resolution Paleographic Transcription

Header: `Moskwa de Budapeszt:`  
Opening gap: `----- . ----- ,`

**Segment 1 (26 typed groups, 131 typed letters; 130 cells under Station No. 6 five-cell convention):**
```text
aunpr eattl aieer innnr ithal hoaoh noegs iweso xsfni utcod inuii eiacc imhch
epeeo seebnl msobi lniet beahe eldss ssfne noinu mlunu sngte oiuse fgiro rpriu
```

Middle gap: `----- , ----- .`

**Segment 2 (16 typed groups, 80 typed letters / 80 cells):**
```text
estlo armrm eiiiu ilfiv flsbt ohnse evvte ekdon natnr
eusid fsuse krlas kknap ttwor iniee tsnom
```

Trailer: `20240 = fünfter teil = rd ? msk de hb =`

**Visual Ink Corrections vs. Existing Catalogue Entry:**

| Group | Catalogue Entry | Native `5145 × 8184` Scan | Paleographic Note |
|---:|---|---|---|
| 3 | `aiser` | `aieer` | Third glyph has closed crossbar of `e`, distinct from `s`. |
| 6 | `hoach` | `hoaoh` | Fourth glyph is a closed oval `o`, distinct from open `c` in `eiacc`. |
| 12 | `eiecc` | `eiacc` | Third glyph shows closed lower bowl and top hook of `a`. |
| 26 | `rpriä` | `rpriu` | Final `u` struck through with horizontal bar and overbar immediately before middle gap. |

Additional structural features confirmed on bare ink:
- Between `iweso` (group 8) and `xsfni` (group 9), a cancelled false start (`sxxfni` with `xfnix` overtyped above, both struck out with `x` characters) precedes the clean `, xsfni`.
- Group 15 `seebnl` is unambiguously `6` letters in bare ink. As established on `kun1919` (7 six-letter groups) and `rakovsky1919` (2 six-letter groups: `firiul`, `xttiws`), six-letter groups on Station No. 6 reception sheets represent `5` transmitted cells with one operator insertion; both `5`-cell (`sebnl`, `130`-char Segment 1) and literal `6`-cell (`seebnl`, `131`-char Segment 1) alignments were tested throughout.

---

## 4. Cipher-Class Forensics & Station No. 6 Error Channel

Programmatic statistics over the `211` typed letters (`cat12223_verified.json`):
- **Monographic IC (`IC1`):** `0.06843` (`seg1`: `0.06988`, `seg2`: `0.06139`; `IC1^2 = 0.00468`).
- **Digraphic IC (`IC2`):** `0.00478` vs. shuffled null `0.00469 ± 0.00044` (**`z = +0.22`**) — mathematically excluding monoalphabetic substitution and digraph-preserving transpositions (AMSCO, Playfair, block-2).
- **Periodic IC (`p = 2..26`):** flat around `~0.068`, ruling out periodic polyalphabetic substitution.
- **Vowels (`AEIOU`):** `89 / 211` (`42.18%`). **Missing letters:** `J, Q, Y, Z`.
- **Exact letter counts (`211` letters):** `A`:11, `B`:4, `C`:4, `D`:4, `E`:28, `F`:6, `G`:3, `H`:7, `I`:24, `K`:4, `L`:10, `M`:6, `N`:21, `O`:15, `P`:4, `R`:11, `S`:19, `T`:13, `U`:11, `V`:3, `W`:2, `X`:1.
- **Station No. 6 Empirical Error Channel (`kun1919` + `rakovsky1919`):** Programmatic cell-by-cell alignment of `kun1919` (`572` cells, `83` substitutions = `14.5%`) and `rakovsky1919` (`164` read cells, `23` substitutions = `14.0%`) yields a `14.4%` directed typist/Morse error rate led by `u` for `n` (`20×`), `c` for `e` (`12×`), `o` for `a` (`6×`), `n` for `m` (`4×`), `e` for `t` (`4×`), and `t`/`d` for `l` (`3×` each). The `o`-for-`a` confusion naturally accounts for `#12223`'s elevated `O` count (`15`, `7.11%`) and depressed `A` count (`11`, `5.21%`) under German plaintext.

---

## 5. Calibrated Cryptanalytic Attack Suite

### 5.1 Positive-Control Calibrations (Station-6 Noisy-Channel 4-Gram/3-Gram/2-Gram LLR Models)

Five wire-spelling language models were constructed (German `11.75M` chars, French `9.78M`, English `8.78M`, Hungarian `0.96M`, Russian transliterated `0.14M`), each in clean and Station-6 `15%`-noisy-channel centered-LLR flavors (random/missing `?` cells score `0.0`):

| Positive Control | Noise / Gaps | Result |
|---|---|---|
| Real `rakovsky1919` (`19 × 9`) | `14.0%` real Station-6 | **`14/19`** joins in `0.21 s` (`mean=+0.5971, z=9.85`; clean LM `9/19`) |
| Real `kun1919` (`26 × 22`) | `14.5%` real Station-6 | **`25/26`** joins (`mean=+1.2417` vs. wrong phase `+0.8307`, `delta=+0.4110`) |
| Planted Complete `19 × 12` (DE) | `0%` / `15%` + dual gaps | **`19/19` exact key** (`+2.9441, z=16.63` / `+1.6975, z=11.91`) |
| Planted Complete `23 × 10` (DE) | `0%` / `15%` + dual gaps | **Exact key** (`+2.8914, z=15.68` / `+1.6539, z=11.22`) |
| Planted Ragged `W = 19, N = 230` (DE) | `0%` / `15%` + dual gaps | **`19/19` exact key** (`+3.0406, z=15.71` / `+1.5249, z=10.75`) |
| Planted `RECT2P` `R = 12`, irregular `mg = 13` (DE) | `15%` + irregular gaps | **Exact `(p1=5, p2=4)` ranked `1/144`** (`mean=+1.9662`) |
| Planted Same-Key ÜBCHI `W = 13` (DE) | `0%` + dual gaps | **Exact key** (`mean=+3.0492, z=17.57`) |
| Planted WWI Disrupted Triangular `W = 15` (DE) | `0%` + dual gaps | **Exact key** (`mean=+3.0329, z=14.89`) |
| Planted Nihilist `15 × 15` Row & Col (DE) | `0%` + dual gaps | **Exact key** (row `+2.8700, z=14.66`; col `+3.0051, z=14.88`) |
| Planted Two-Key Double Columnar `9 × 11` (DE) | `0%` + dual gaps | **Exact both keys** (`mean=+3.1261, z=15.68`) |

### 5.2 Exhaustive Negative Results on `#12223`

| Attack Family | Tested Parameter Space | Outcome |
|---|---|---|
| Known 1919 Soviet/Budapest keys | `kun1919` (`W=26`), `rakovsky1919` (`W=19`), `soviet1919` `27001` (`W=19`) & `27003` (`W=25`); `sg ∈ [0..30] ∪ {35..300}`, `mg ∈ {5,10,15}`, `eg ∈ {0..4}`, 5/6-cell `seebnl`, DE/HU | Negative (`max mean=+0.7307`, gibberish) |
| Complete-rectangle single columnar | `R = 6..24`, all `p = 0..R-1` (`285` configs × 5 languages = `1,425` SA runs + clean-DE `R = 8..18`) | Negative (no phase anomaly above null) |
| Independent 2-phase complete rectangle (`RECT2P`) | `R = 8..16`, all `(p1, p2) ∈ [0..R-1]^2` (`1,356` × 4 langs + `1,356` DE 6-cell `seebnl` = `6,780` SA runs; immune to arbitrary `start_gap` and `mid_gap`) | Negative |
| Segment-1-only complete rectangle | `R = 6..18`, all `p`, 5-cell (`130`) & 6-cell (`131`) × 4 languages | Negative |
| Ragged/incomplete single columnar | `W = 8..28`, 12 gap geometries (`sg ∈ {0,5,8,10,15}`, `mg ∈ {5,10,15}`, `eg ∈ {0,1,2,4}`, 5/6-cell `seebnl`) × 4 languages (`1,008` SA runs + lexicon audit) | Negative |
| Directional & irregular single columnar | `inv_ragged`, `rev_ragged`, `boustro_cols`, `boustro_rows` (`W = 8..26`), WWI disrupted triangular (`W = 8..24`), Myszkowski (`W = 8..22`) × `CT230`/`CT220` × 4 languages | Negative |
| Same-key double columnar (ÜBCHI) | `W = 7..22`, `nulls ∈ {0,1,2,3}` × 4 languages | Negative |
| Nihilist transposition | `15 × 15` (`sg=0,5`) and `16 × 16` (`sg=10,20,36`), row-read & col-read × 4 languages | Negative |
| Two-key double columnar (`dct2`) | All `49` `(W1, W2) ∈ {7..13}^2` pairs on `CT230` (DE noisy LM) | Negative (`max mean=+1.0320`, gibberish) |
| Partial-column matching & sparse chains | `R = 8..35`, all phases, pairwise LAP matching & 3-/4-column beam chains × 5 languages | Negative |

---

## 6. Empirical Front-Truncation Collapse Proof (`kun1919` Benchmark)

To test whether `#12223` could still belong to the same `~400–572`-cell single columnar family (`kun1919 = 572`, `20222 = 449`, `20221 = 408`) with an unreceived front opening (`----- . ----- ,`), we measured our exact solver on front-truncated tails of **real `kun1919`** (`26 × 22 = 572`, `14.5%` real Station-6 noise, plus a `10`-cell middle gap):

| Columns Kept | Coverage | Cells | True Phase (`p = 0`) `mean_q4` | Wrong Phase (`p = 11`) `mean_q4` | Delta (`p0 - p11`) | True Joins Recovered |
|---:|---:|---:|---:|---:|---:|---:|
| `26 / 26` | `100.0%` | `572` | `+1.2417` | `+0.8307` | **`+0.4110`** | `25 / 26` |
| `22 / 26` | `84.6%` | `484` | `+0.6683` | `+0.6689` | `-0.0006` | `15 / 18` |
| `18 / 26` | `69.2%` | `396` | `+0.3879` | `+0.5630` | `-0.1751` | `9 / 11` |
| `15 / 26` | `57.7%` | `330` | `+0.3367` | `+0.6592` | `-0.3225` | `7 / 9` |
| `13 / 26` | `50.0%` | `286` | `+0.2393` | `+0.5297` | `-0.2904` | `4 / 6` |
| **`10 / 26`** | **`38.5%`** | **`220`** | **`-0.0275`** | **`+0.3573`** | **`-0.3848`** | **`4 / 4`** |

Even with a dedicated separator-column island-forming SA detector (allowing missing-neighbor columns to sit isolated next to `?` columns), true phase `p = 0` ranks only **`8/22`** at `15/26` (`330` cells) and **`19/22`** at `10/26` (`220` cells).

---

## 7. Archival Next Step

Full-message single/disrupted/ÜBCHI/Nihilist/narrow-DCT transposition models (`N ≈ 220–240`) are comprehensively excluded. The remaining structurally consistent mechanisms are:
1. **Severe front truncation (`<= 60%` column coverage)** of a `~350–572`-cell Budapest–Moscow single columnar transposition (matching `20204`, `20221`, `20222`), which is empirically unidentifiable from a single `220`-cell noisy witness; or
2. **Wide-key uncoupled two-key double columnar transposition** (`W1, W2 >= 14`).

Both paths require recovering Parts 1–4 of ref. `20240` (or an intact reception of Part 5 with its opening header and letter count) from **CAW–WBH `I.301.8.628` parts 2–4**.
