# Cat #2327 — "Cifra" (ASF, Mediceo del Principato 406, c. 615r–v, December 1551)

**Verdict:** `UNSOLVED_STRUCTURAL_ANALYSIS`
**Attribution:** Google Gemini (via Google Antigravity)
**Verifier:** [`verify_cat2327.py`](verify_cat2327.py) (standalone, read-only, stdlib-only; cross-checks [`cat2327_verified.json`](cat2327_verified.json))

---

## 1. Prior-Work Check & Archival Context
- **Openness:** Confirmed open in the upstream historical cipher catalogue (`research/archive_sweep_2026-10/merged.json`, `sweep_2026-11_asf_florence`, row 7: `"Cifra"`, four-letter groups filed in Cosimo I de' Medici's correspondence, December 1551, bare). No prior solved target entry, GitHub issue, or published decipherment of ASF *Mediceo del Principato* (MdP) 406, c. 615r–v was found.
- **Historical & codicological setting:**
  - **Recto `c. 615r`** (ASF PAD image `id=547952`, `2000 × 2829 px`, level 12): 19 lines × 7 groups = **133 groups** (132 four-letter groups + 1 final five-letter group `xubin`), totaling **533 letters** in a crisp 16th-century Italian italic hand. Top-right bears folio number `615` in pencil below struck-through `610` (matching the 5-folio renumbering on adjacent `614`/`609` and `616`/`611`).
  - **Verso `c. 615v`** (ASF PAD image `id=547953`, `2000 × 2829 px`): Completely **blank** aside from recto show-through; no address, endorsement, date, or sender.
  - **Adjacent folios in MdP 406 (Nov–Dec 1551, letters to Cosimo I):** `c. 614r` (`id=547950`) is an unrelated 1551 notice (`c. 614v` blank); `c. 616r` (`id=547954`) is a clear dispatch to Cosimo I endorsed top-left *"Altopascio al 18 di d.bre 51"* discussing the Parma War (Duke Ottavio Farnese, Bishop Polo/Conversino, Count of Sala, Papal–Imperial negotiations). Folio 615 is a loose folded sheet bound between them.
  - **Contrast with sibling 1550–1555 Medici targets:** Contemporary Cosimo I dispatches (`cosimo1550`, `ferrara1551`, `serristori1554`, `baldovino1555`, `babbi1555`) employ numeric/figure nomenclators. Cat #2327 is a **pure 22-letter cipher** (`a b c d e f g h i l m n o p q r s t u x y z`; no `j, k, v, w`, zero digits).

---

## 2. Bare-Ink Visual Audit & Verified Diplomatic Transcription
All 19 lines of the native `2000 × 2829 px` recto scan (`id=547952`) were audited character-by-character across five high-resolution horizontal line strips plus two side-by-side 4× glyph-comparison montages.

### Bare-Ink Corrections & Verified Contested Glyphs
- **Two `g`-for-`q` bare-ink corrections** (confirmed side-by-side against unambiguous straight-descender `q` and closed-lower-loop `g` in `L07G5 gqtr`, `L03G2 bgel`, `L13G7 qmrq`, and `L14G5-6 higg pugm`):
  1. **`L05G3`**: `qqol` -> **`qgol`** (char index `121`, column `c2`; closed lower loop on the 2nd glyph).
  2. **`L15G5`**: `hqql` -> **`hqgl`** (char index `410`, column `c4`; closed lower loop on the 3rd glyph).
  - Eliminates both apparent `qq` doubles (zero `qq` doubles remain in the text; total consecutive doubles = `25`).
- **Confirmed readings on all remaining 531 letters:**
  - `L08G6`: **`eruu`** (unmistakable `r`, lacking the horizontal crossbar of `t` in adjacent `troc`).
  - `L12G7`: **`syue`** (clear diagonal tail of `y`).
  - `L16G5`: **`payz`** (`z` firmly overwritten atop `x`).
  - `L19G7`: **`xubin`** (unmistakably 5 letters `x-u-b-i-n`; vertical hairline across `b` is a paper crease/fiber). This proves the 4-letter grouping is post-encryption presentation wrapping a `533`-letter stream (`= 76 × 7 + 1`), with the remainder appended to the final group rather than opening a 20th line.
  - Tall unlooped stroke confirmed as italic **`l`** (`26×`), distinct from round **`s`** (`26×`, used in initial, medial, final, and double positions; no long-s `ſ`).

### Verified 19-Line Transcription (`N = 533`, SHA-256 `56d5ff4ce1ded33c...`)
```
L01: Bczm pdfe zxcb riab xdqz qpoo lmya
L02: lbuq cntr nily fecu tgdb aubc npez
L03: lpiz bgel mbqb ndEp bctd oubi xdyo
L04: cnrp lxdu xboa yzup rbdm qmop biar
L05: prbb eqxb qgol brpl mgyb yalo oydz
L06: bspy uzaf napy qtsb xuyg adyp psqf
L07: mmuh zqcr poga cass gqtr rgsu mair
L08: ubdu zlrc lfqh qaro dcpe eruu troc
L09: qfab lrye aaen rour pacm elgo edfy
L10: urcf rcah sycu ffut amip flby onqz
L11: trpt yrxy oabn fdfb grxi lldi tmas
L12: fzly mmdh npoa gyrb puqx tdss syue
L13: hsdp lnps rdai bbzm gubg bxpd qmrq
L14: nrxq oxrc umuq nxnt higg pugm rsxs
L15: heeo szzd ooxb stdf hqgl tnhr elmf
L16: duxq zbho ffye srhl payz nsmy baoo
L17: zcpc tmus rydy iczh xasr zbss osro
L18: mncb zufl uolz hbLc tosm ropl xtup
L19: ftzt ppin ozhi pacc yxfs fzli xubin
```
*Scribal/marginal marks excluded from the 533-letter stream:* three capital letters (`B` at `L01G1` pos `0`, `E` at `L03G4` pos `70`, `L` at `L18G4` pos `490`), faint `//` after `L04G3`, right-margin double-cross after `L04G7`, `x` after `L05G7`, and dash after `L07G7`.

---

## 3. Reproducible Structural Findings (Look-Elsewhere Anchored)
All statistics below are computed programmatically by [`verify_cat2327.py`](verify_cat2327.py) (seed `20261226`, `2,000` global frequency-preserving shuffles and `5,000` within-column shuffles).

### Summary Statistics
- **Overall IC:** `0.04650` (22-letter uniform `0.04545`; Italian monoalphabetic `~0.074`). Uniformity `chi2 = 33.18` (df = `21`).
- **Consecutive doubles (`25` total):** `p0-1 = 9`, `p1-2 = 2`, `p2-3 = 9`, `cross-group = 5` (`18` even-offset vs `7` odd-offset).
- **Period-7 pooled IC alone:** `IC(p=7) = 0.05058` (`p=14`: `0.04990`). Under a blind `p = 2..28` look-elsewhere scan, `IC(p=7)` alone is **not** significant (`p = 0.6025`); statistical significance is instead anchored on the four independent, look-elsewhere-calibrated signals below.

### Anchored Structural Signals
1. **Period-7 Two-Regime Asymmetry (`c0+c1` vs `c2..c6`) — Replicated Across All 4 Line Offsets and Both Halves:**
   - Because `gcd(4, 7) = 1`, period `7` cuts across all four positions of the 4-letter groups.
   - Columns `c0` (`n=77`, `IC=0.05229`) and `c1` (`n=76`, `IC=0.05579`) are statistically indistinguishable (`chi2(c0 vs c1) = 15.10`, df = `21`; `xIC(c0, c1) = 0.05571`, #1 of all 21 pairs; pooled `c0+c1 IC = 0.05487`).
   - Against `c2..c6` (`n=380`, `IC=0.04644`), `c0+c1` (`n=153`) yields **`chi2 = 51.24`** (df = `21`), surviving a full look-elsewhere scan over all 21 column pairs (**`max_21pair` perm `p = 9/2000 = 0.0045`**).
   - **Depleted letter set:** `iqxy` occurs `6/153` (**`3.9%`**) in `c0+c1` (with **zero `i`** in `c0+c1` vs `16` in `c2..c6`) versus `79/380` (**`20.8%`**) in `c2..c6` (by column: `3, 3 | 16, 17, 17, 16, 13`). Including `a`, `aiqxy` is `9/153` (**`5.9%`**) vs `103/380` (**`27.1%`**).
   - **4-offset replication across the `28 = 4 × 7` line width** (ruling out any line-start or margin artifact):
     | Line offset | `c0+c1` `iqxy` | `c2..c6` `iqxy` |
     |---|---:|---:|
     | `0–1` | `1/38` (`2.6%`) | `17/95` (`17.9%`) |
     | `7–8` | `3/38` (`7.9%`) | `21/95` (`22.1%`) |
     | `14–15` | `0/38` (`0.0%`) | `20/95` (`21.1%`) |
     | `21–22` | `2/38` (`5.3%`) | `21/95` (`22.1%`) |
   - **Independent split-half replication (zero phase slip across all 19 lines):**
     - `L01–L10` (`0..280`): `chi2 = 44.51` | `iqxy`: `4/80` (`5.0%`) vs `40/200` (`20.0%`).
     - `L11–L19` (`280..533`): `chi2 = 37.42` | `iqxy`: `2/73` (`2.7%`) vs `39/180` (`21.7%`).
     - Split-half phase alignment (`0..266` vs `266..533`): aligned diagonal `xIC = 0.04980` vs off-diagonal `0.04503` (`diff = +0.00477`).
   - **Capital-letter phase lock:** All three capital letters in the manuscript — `B` (`pos 0`), `E` (`pos 70 = 10 × 7`), and `L` (`pos 490 = 70 × 7`) — fall on **`0 mod 7` (`c0`)**, even though `E` (`ndEp`) and `L` (`hbLc`) appear at the 3rd position inside 4-letter groups.

2. **Period-7 Autocorrelation (`lags 7..56`, step 7) & Homogeneity (`mod 7`):**
   - `homogeneity chi2(mod 7) = 173.61` (df = `126`, perm `p = 4/2000 = 0.0020`).
   - `lags 7..56 (step 7)` coincidence rate: `231/4012 = 0.05758` (**perm `p = 4/2000 = 0.0020`**).
   - Non-7 short lags `1..6` show mild complementary depletion: `126/3177 = 0.03966` (`perm p = 0.0330`).

3. **Short-Range Within-Column Coincidence (`lags 7, 14, 21`) Beyond Static Column Frequencies:**
   - Lags `7, 14, 21` reach `107/1557 = 0.06872` (`lag 7 = 0.06844`, `lag 14 = 0.06551`, `lag 21 = 0.07227`), decaying to `140/3143 = 0.04454` at medium lags `63..105 (step 7)`.
   - **Within-column permutation test** (shuffling strictly inside each `c0..c6` column while keeping all 7 column letter counts 100% fixed):
     - **All 7 columns:** `107/1557 = 0.06872`, within-column perm **`p = 2/5000 = 0.0004`**.
     - **`c2..c6` alone:** `78/1110 = 0.07027`, within-column perm **`p = 5/5000 = 0.0010`**.
   - This signal is continuous across line breaks (4-block chunk `IC(p=7)` across phases `0..3` is `0.0689, 0.0714, 0.0661, 0.0661`), proving **local temporal correlation** inside period-7 columns rather than a purely static 7-alphabet table.

4. **Macro Non-Stationarity Across the Folio:**
   - Quarterly letter-count homogeneity (`133`-char quarters `Q1..Q4`): `chi2 = 89.99` (df = `63`, perm `p = 0.0160`).
   - Longest edge absence: `171` characters (`h` absent `0..170`, perm `p = 0.0200`); `s` is absent throughout `0..140` (`L01–L05`, first occurring at `L06G1` right after the `L05` right-margin `x`), `b` concentrates in `Q1` (`19/133 = 14.3%` vs `19/400 = 4.8%`), and `g, q, e` vanish in the final `101–122` characters (`L17–L19`).

---

## 4. Calibrated Cryptanalytic Attack Sweep (C++20 / OpenMP)
All attacks were scored with 22-letter quadgram/trigram log-probability models built from public-domain Italian (`1.50M` chars, real prose `-8.94/char`), Latin (`492k` chars, `-9.34/char`), Spanish (`1.65M` chars, `-8.54/char`), and 16th-century French (`1.16M` chars, `-8.95/char`) corpora, and calibrated against **both** synthetic 533-character **positive controls** and **within-column shuffled-ciphertext nulls**.

### Positive Controls (Synthetic `N = 533` Ciphertexts)
| Cipher Model | True PT (`q/char`) | Recovered (`q/char`) | Result |
|---|---:|---:|---|
| 2-alphabet `(A,A,B,B,B,B,B)` | `-10.3376` | `-10.2934` | Recovered (~99% exact) |
| 7-alphabet `(A,B,C,D,E,F,G)` | `-10.3376` | `-10.8351` | Recovered |
| Many-to-one Homophonic `22->20` (`K=1`) | `-8.9441` | `-8.9275` | Recovered (~98% exact) |
| Homophonic `22->20` + Std Vigenere `p=7` | `-8.9441` | `-8.9275` | Recovered (~98% exact) |

### Exhaustive Negative Results on Cat #2327 (Italian Primary; Multi-Language Where Noted)
| Model Family Tested | Languages | Best Real (`q/char`) | Shuffled Null (`q/char`) | Outcome |
|---|---|---:|---:|---|
| `2-alpha (A,A,B,B,B,B,B)` & `3-alpha (A,A,B,B,B,B,C)` | IT, LA, ES, FR | `-14.2414` | `-14.4007` | Null baseline |
| `6-alpha (A,A,B,C,D,E,F)` & `7-alpha (A..G)` (boosted `48×350k`) | IT, LA, ES, FR | `-13.1663` | `-13.5051` | Null baseline |
| `Quagmire-III/IV`, `Mixed Bellaso/Porta`, `2-Regime Quagmire` (`p=7`) | IT, LA, ES, FR | `-14.2904` | `-14.4343` | Null baseline |
| Exhaustive `0/1`-slip `Vig/Beau/VarBeau/Porta` `p=7` (`4,268` configs) | IT | `-15.7195` | — | Ruled out |
| Null-slot / null-letter drops (`-c01`, `only c01`, `-xy`, `-iqxy`, `-c01-iqxy`, all `7+21` slot drops) | IT, LA, ES, FR | `-12.9103` | `-13.4552` | Null baseline |
| Transposition + sub (`RowPerm7`, `ColRead7`, `ColPerm7`, `Vert 19×28`, `Boust 7/28`, `Rev4`, `Full-Rev`) | IT | `-11.5800` | `-11.6130` | Null baseline |
| `Keyed Autokey` (`lags 1,2,4,7 × 4`), `Bifid 5×5`, `Four-Square`, `Playfair 4×5` (`no-xy`) | IT | `-13.2288` | — | Null baseline |
| Many-to-one Homophonic `22->20` (`K=1`, `K=1 <=4 nulls`, `K=2`) | IT | `-10.5825` | `-10.5622` | Null baseline |
| Homophonic `22->20` + Period-7 (`StdVig`, `StdBeau`, `Quag3`, `Porta`, `<=3 nulls`) | IT | `-10.9878` | `-11.1131` | Null baseline |
| Segmented Alberti/Bellaso Disk (`12` configs: `3-cap`/`7-mark`/`4-qtr`/`2-line`/`1-line` +/- `p=7`) | IT | `-14.4348` | `-14.3616` | Null baseline |
| Full-CT `Quagmire-III` across `p = 2..17` & local high-`IC(p=7)` segments | IT | `-9.1320` | `-9.2269` | Null baseline |

*(Indicator-prefix checks also confirmed that blocks sharing the same `c0` or `c1` do not elevate `c2..c6` cross-IC: `0.04295` vs `0.04671` for `c0`, `0.04579` vs `0.04656` for `c1`; modular combinations `(c2..6 +/- c0/c1) mod 22` remain flat at `0.0442..0.0466`.)*

---

## 5. Mechanistic Diagnosis & Next Archival Steps
1. **Static 1-to-1 period-7 polyalphabetic ciphers are ruled out independently of SA:** Pooled `IC(p=7) = 0.05058` lies roughly 6 standard errors below the `~0.074` single-alphabet IC of Italian, Latin, Spanish, or French.
2. **A genuine, non-stationary or multi-layer period-7 mechanism is present:** Four independent signals converge — zero-slip `c0+c1` vs `c2..c6` asymmetry (`max_21pair p = 0.0045`, replicating across all 4 line offsets and both halves), all three capitals (`B, E, L`) landing on `0 mod 7`, strong within-column short-range `lags 7, 14, 21` coincidence (`0.06872`, within-column `p = 0.0004`, decaying to `0.04454` by `lags 63..105`), and folio-scale letter non-stationarity (`Quarterly chi2 = 89.99`, `p = 0.0160`).
3. **Most plausible unresolved architectures:** (a) a non-cyclic variable-table / running-key period-7 cipher preserving an outer two-regime (`c0+c1` vs `c2..c6`) alphabet frame while changing its inner mapping across passages; or (b) a syllabic/nomenclator-encoded intermediate layer superenciphered on a rigid 7-slot frame.
4. **Recommended next step:** Archival search for a sibling 22-letter 4-group cipher or contemporary key sheet in ASF *Mediceo del Principato* (filze `404–407`, late 1551, and the ASF *Cifre* / Lorenzo Pagni chancery registers), since `N = 533` without a sibling witness or key table is insufficient to constrain a non-stationary two-layer 7-slot system.
