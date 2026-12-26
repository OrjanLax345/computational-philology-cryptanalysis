# Catalogue 4197 — Independent BAV IIIF Visual Verification and Exhaustive 39-Table Scribal-Correction Audit (Urb. lat. 948 & 949)

**Attribution:** Google Gemini (via Google Antigravity)
**Scope:** Independent native-resolution BAV IIIF verification and supplementary scribal-correction audit building directly on Joshua Wicoff's published solution and dataset (`Urbino-4197-Table-Orders-v1.0`, CC BY 4.0; Zenodo `10.5281/zenodo.25401238`; CypherSolver issues `#2755` and `#2943`).

---

## 1. Prior Art & Scope Clarification

This report does **not** re-claim the decipherment of the two `f. 101v` strings or the Virgil *Eclogue* 1.6 table-ordering rule. Full credit for both discoveries belongs to **Joshua Wicoff**:

- **Primary prior art (solved):** Joshua Wicoff (18 Dec 2026, Zenodo `10.5281/zenodo.25401238`, issue `#2755`; dataset `Urbino-4197-Table-Orders-v1.0`, 20 Dec 2026, CC BY 4.0, issue `#2943`) identified `onsuedeebil` and `uedeebile` on BAV `Urb. lat. 948, f. 101v` as reversed substrings of Virgil, *Eclogue* 1.6 (`OMELIBEEDEUSNOBISHECOTIAFECIT`, 29-letter `AE/OE -> E` convention) and reconstructed the narrowing-fill columnar transposition rule reproducing all 22 column headers in **161/200** tables in both manuscripts (`170/200` in `Urb. lat. 948`, `165/200` in `Urb. lat. 949`).
- **Earlier literature:** Ivan Parisi & Vincenzo Ambrogi (2024, pp. 291-296) and Ivan Parisi (2025, *Koinè* 7, pp. 195-200) transcribed `f. 101v`, linked its lower annotations to `f. 59r`, and left the two short strings undeciphered.
- **What remained open in `#2943` and `docs/solve/4197.html`:**
  1. Three of Wicoff's four initial displaced/inserted-column explanations (`T84`/`42v` [tentative], `T142`/`71v`, `T151`/`76r`) had not yet been visually opened on BAV scans by independent reviewers (only `T13`/`7r` was opened in round-19 review).
  2. The remaining 35 non-exact tables (`39` total where `diff948 > 0` or `diff949 > 0` in `tables.csv`) had not yet been exhaustively audited across both manuscripts on native-resolution BAV IIIF scans.

**What this supplement contributes:**
1. Independent native-resolution BAV IIIF visual verification of `f. 101v`, `f. 59r`, `f. 84v`, and all 4 of Wicoff's `#2943` large misses (`T13`, `T84`, `T142`, `T151`).
2. An **exhaustive 39-of-39 visual audit** across **both** `Urb. lat. 948` and `Urb. lat. 949` (**78 native-resolution BAV IIIF scans**, 78/78 matching the SHA-256 digests in Wicoff's `sources.csv`).
3. **19 additional visually verified medieval scribal corrections** (5 multi-column: `T7`, `T85`, `T104`, `T111`, `T114`; 14 single-column: `T4` [previously noted briefly as "worked over" in Wicoff's `METHOD.md`], `T16`, `T27`, `T28`, `T38`, `T43`, `T48`, `T51`, `T57`, `T81`, `T99`, `T137`, `T144`, `T165`), verified programmatically on **both** `body948` and `body949`.
4. Full-column paleographic verification of all **13 independent unmarked copyist slips** unique to `Urb. lat. 949` (including `T114 / f. 57v` col 20, confirmed as a genuine full `Q`-column `q..p` rather than a transcription typo), demonstrating **zero automated-estimator false positives** in Wicoff's `tables.csv`.
5. A codicological boundary finding: every grid discrepancy in `Urb. lat. 948` from `f. 1r` through `f. 85v` (Tables 1-170) is marked **in at least one of the two sister manuscripts (`948`/`949`)** — `19` directly on `Urb. lat. 948` (plus the `T117` replacement row on `f. 59r`) and `4` shared grid discrepancies (`T7`, `T38`, `T84` [tentative], `T85`) marked in `Urb. lat. 949` only — leaving only 4 wholly unmarked adjacent two-column swaps in the closing 15 folios (`ff. 86r-99v`: `T171`, `T187`, `T192`, `T198`), plus Wicoff's two alternate-heading tables (`T180`, `T189`).

---

## 2. Independent Visual Check of `f. 101v` and Wicoff's Four `#2943` Large Misses

### 2.1 `Urb. lat. 948, f. 101v` (scan `0208`)
- `onsuedeebil` (line 1 left): bare ink confirms long-`s`, rounded `u`, and cursive humanist `ee`; matches reversed *Eclogue* 1.6 at 0-based indices `15..25` (the exact 11-letter reversed key passage for Table 168, `84v`, `+ALM+`, exterior `C`).
- `uedeebile` (line 2 right): 9 visible letters matching reversed *Eclogue* 1.6 at 0-based indices `18..26` (prefix of the 10-letter reversed key passage `UEDEEBILEM` for Table 117, `59r`, `+AML+`, exterior `G`, where width 10 supplies final `M`).
- Lower left (`nyfitchsludmx` / `eqbozparg`): exact 22-letter permutation matching the replacement row above the struck grid on `948_59r` and `949_59r` and the `AML` (`G`) prediction.
- Right alphabet (`ghilmnopq` / `stuxyzab` / `cdef`): 21 letters starting at `G`, missing only `R` where `q` meets the binding gutter.

### 2.2 Verification of Wicoff `#2943`'s Four Initial Displaced/Inserted-Column Misses

| Table | Folio | Heading (Edge) | `diff` (`948`/`949`) | Marks Present | Native BAV IIIF Visual Verification | Exact Recovery (`948` / `949`) |
|---:|:---|:---:|---:|:---|:---|:---|
| **T13** | `7r` | `BIE` (`O`) | `16` / `16` | Both `948`, `949` | Carets above/below gap between col 6 (`a`) and col 7 (`l`); vertical strikethrough on col 22 (`y..x`); marginal `E`-column (`e..d`) at col 23. | Del col 22 (`Y`), ins `E` at pos 7 -> **`0` / `0`** |
| **T84** | `42v` | `CEE` (`T`) | `16` / `16` | `949` only *(tentative)* | Carets after col 4 above (`n\|x`) and below (`m\|u`); faint mark near col 20 (`s`), while bold horizontal bar sits under col 21 (`i`, the `L`-column). Moving col 20 (`S`)->5 gives `diff=0`; moving col 21 (`L`)->5 gives `diff=2`. Confirms Wicoff's **tentative** flag. | Move col 20 (`S`) -> pos 5 -> **`0` / `0`** *(tentative)* |
| **T142** | `71v` | `ATI` (`L`) | `19` / `19` | Both `948`, `949` | Full-height vertical strikethrough down col 3 (`u..t`); small `u` above `v`-caret between col 21 (`m`) and col 22 (`t`). | Move col 3 (`U`) -> pos 21 -> **`0` / `0`** |
| **T151** | `76r` | `AFL` (`A`) | `19` / `19` | `948` only (`949` clean) | Full-height vertical strikethrough down col 22 (`n..m`); small `n` above gap after col 3 (`c\|u`) and small `m` below gap after col 3 (`b\|t`). | Move col 22 (`N`) -> pos 4 -> **`0` / `0`** |

---

## 3. Exhaustive Audit of All Remaining 35 Non-Exact Tables (78 Scans Checked)

### 3.1 Five Newly Documented Multi-Column Scribal Corrections (Not Listed in `#2943`)

| Table | Folio | Heading (Edge) | `diff` (`948`/`949`) | Marks Present | Native BAV IIIF Visual Evidence | Recovery (`948` / `949`) |
|---:|:---|:---:|---:|:---|:---|:---|
| **T7** | `4r` | `AME` (`G`) | `2` / `2` | `949` only (`948` clean) | `c` and `d` written stacked above col 3 (`e..d`) with diagonal shift-down ticks converting col 3 from `E` to `C`; col 20 (`c..b`) struck vertically with `v`-caret above; complete 22-letter replacement `E`-column (`e..d`) written in the right margin. | Swap col 3 (`E`) and col 20 (`C`) -> **`0` / `0`** |
| **T85** | `43r` | `COG` (`U`) | `4` / `4` | `949` only (`948` clean) | Dark horizontal bars directly above col 11 (`q`) and below col 11 (`p`), paired with dark carets above (`i\|a`) and below (`h\|z`) the gap after col 14. | Move col 11 (`Q`) -> pos 14 -> **`0` / `0`** |
| **T104** | `52v` | `BTM` (`R`) | `2` / `2` | `948` only (`949` clean) | Explicit medieval transposition marks `b` and `a` with vertical pointer ticks directly above cols 21 (`d`) and 22 (`o`), repeated as `b - a` directly below cols 21 (`c`) and 22 (`n`). | Swap col 21 (`D`) and col 22 (`O`) -> **`0` / `0`** |
| **T111** | `56r` | `AAF` (`A`) | `4` / `4` | `948` only (`949` clean) | Vertical strikethrough through col 9 (`t..s`), underline + X-strikeout on cols 6-7 (`x d`), `qxdi` written above cols 6-9 (`xdqt`), and `puc` written below crossed-out `ucp` on row 22 (verifying the `-1 mod 22` shift: `XDQT-1 = UCPS`, `QXDI-1 = PUCH`). | Replace cols 6-9 (`XDQT` -> `QXDI`) -> **`0` / `0`** |
| **T114** | `57v` | `AFH` (`D`) | `10` / `10` | `948` only (`949` clean) | Vertical ink line beside col 12 (`u`) and crisp small `u` above `v`-caret between col 21 (`p`) and col 22 (`z`). **Full-column check of `949 f. 57v` col 20:** genuinely written as a complete 22-row `Q`-column (`q, r, s, t, u, x, y, z, a..p`), identical to col 10's `q` and distinct from figure-8 `g` on the same folio — NOT a transcription error. | Move col 12 (`U`) -> pos 21 -> **`0` / `1`** (`949` col 19 after move remains `Q` for `G`) |

### 3.2 Fourteen Newly Verified Single-Column Scribal Corrections

Every single one of the 8 shared `diff=1/1` tables (`T4`, `T27`, `T28`, `T38`, `T48`, `T51`, `T81`, `T137`), all 4 `948`-only `diff=1/0` tables (`T16`, `T57`, `T99`, `T165`), and both `diff=1/2` tables (`T43`, `T144`) carry explicit medieval scribal correction marks falling into three recurring Renaissance proofreading conventions:
- **Upward `+1` row shift** (row 1 letter struck out, diagonal `\ /` shift ticks between rows, and the struck top letter appended below row 22): `T4`, `T28`, `T38`, `T43`, `T48`, `T57`, `T99`. *(Wicoff `METHOD.md` noted `T4` briefly as "worked over" without scoring it; we document the exact mechanism in both copies.)*
- **Vertical column strikeout + marginal replacement column**: `T16` (left margin `o..m` for rows 2-22), `T27` (right margin `a..z`), `T51` (right margin `n..m` in `948`, abbreviated `n, o, p ... m` in `949`), `T81` (right margin `l..i` in both copies), `T137` (right margin `y..x`).
- **Vertical column strikeout + superscript replacement initial**: `T144` (`c` + caret above col 9), `T165` (`h` above col 9 + marginal `+`).

| Table | Folio | Heading (Edge) | `diff` (`948`/`949`) | Marks Present | Correction Type & Operation | Recovery (`948` / `949`) |
|---:|:---|:---:|---:|:---|:---|:---|
| **T4** | `2v` | `AFM` (`D`) | `1` / `1` | Both `948`, `949` | Shift-up +1: col 13 (`X` -> `Y`) | **`0` / `0`** |
| **T16** | `8v` | `BSH` (`R`) | `1` / `0` | `948` only (`949` exact) | Marginal replacement (left): col 18 (`U` -> `N`) | **`0` / `0`** |
| **T27** | `14r` | `AMF` (`E`) | `1` / `1` | `948` only (`949` clean) | Marginal replacement (right): col 4 (`N` -> `A`) | **`0` / `0`** |
| **T28** | `14v` | `AOG` (`F`) | `1` / `1` | Both `948`, `949` | Shift-up +1: col 17 (`X` -> `Y`) | **`0` / `0`** |
| **T38** | `19v` | `BTE` (`R`) | `1` / `1` | `949` only (`948` clean) | Shift-up +1: col 8 (`M` -> `N`) | **`0` / `0`** |
| **T43** | `22r` | `DIF` (`Y`) | `1` / `2` | Both `948`, `949` | Shift-up +1: col 21 (`P` -> `Q`); `949` col 11 slips `i->h` at row 2 | **`0` / `1`** |
| **T48** | `24v` | `AMG` (`D`) | `1` / `1` | Both `948`, `949` | Shift-up +1: col 4 (`Y` -> `Z`) | **`0` / `0`** |
| **T51** | `26r` | `ASF` (`G`) | `1` / `1` | Both `948`, `949` | Marginal replacement (right): col 21 (`A` -> `N`) | **`0` / `0`** |
| **T57** | `29r` | `BIG` (`O`) | `1` / `0` | `948` only (`949` exact) | Shift-up +1: col 1 (`P` -> `Q`) | **`0` / `0`** |
| **T81** | `41r` | `BSG` (`Q`) | `1` / `1` | Both `948`, `949` | Marginal replacement (right): col 22 (`T` -> `L`) | **`0` / `0`** |
| **T99** | `50r` | `ATG` (`M`) | `1` / `0` | `948` only (`949` exact) | Shift-up +1: col 2 (`X` -> `Y`) | **`0` / `0`** |
| **T137** | `69r` | `AFI` (`E`) | `1` / `1` | `948` only (`949` clean) | Marginal replacement (right): col 15 (`I` -> `Y`) | **`0` / `0`** |
| **T144** | `72v` | `AUM` (`N`) | `1` / `2` | `948` only (`949` clean) | Column relabel: col 9 (`E` -> `C`); `949` col 22 truly `X` (`x..u`) | **`0` / `1`** |
| **T165** | `83r` | `AEM` (`Q`) | `1` / `0` | `948` only (`949` exact) | Column relabel: col 9 (`D` -> `H`) | **`0` / `0`** |

### 3.3 Remaining 16 Non-Exact Tables (All Visually Verified)

1. **Previously documented separate layer / alternate headings (3 tables):**
   - `T117` (`59r`, `AML`): struck earlier grid (`diff=16/16`); replacement row `NYFITCHSLUDMXEQBOZPARG` matches `22/22` in both copies (Wicoff `layer_checks.csv`).
   - `T180` (`90v`, `CEG` -> `EEG`) and `T189` (`95r`, `ACG` -> `AEG`): no column correction marks; both alternate headings match `22/22` in both copies (Wicoff `alternate_headings.csv`).
2. **Four unmarked adjacent two-column swaps at the end of both codices (`ff. 86r-99v`):**
   - `T171` (`86r`, `ATM`, cols 8-9 `A <-> O`; plus `949` col 7 skips `f..l` at row 7 -> `diff949=3`), `T187` (`94r`, `ACH`, cols 20-21 `O <-> F`), `T192` (`96v`, `EEI`, cols 4-5 `F <-> E`), `T198` (`99v`, `ANG`, cols 7-8 `N <-> F`). None carry scribal marks in either manuscript.
3. **Nine unmarked `949`-only copyist slips (`948` already `22/22` exact):**
   - **Whole-column wrong initial copied down all 22 rows (4 tables):** `T126` (`63v`, col 19 `E` for `C`), `T129` (`65r`, col 8 `E` for `C`), `T147` (`74r`, col 7 `H` for `B`), `T161` (`81r`, col 16 `X` for `Z`).
   - **Mid-column duplication or jump shifting the lower majority of rows (5 tables):** `T55` (`28r`, col 9 repeats `r` at row 2 -> phase `Q`), `T78` (`39v`, col 20 jumps at row 8 -> phase `G`), `T83` (`42r`, col 18 jumps at row 5 -> phase `L`), `T167` (`84r`, col 3 skips `a,b,c` at row 9 -> phase `T`), `T169` (`85r`, cols 7 & 10 each repeat a letter around rows 9-10 -> phases `R`, `T`).
   - Combined with the 4 additional `949`-only column slips on `T43` (col 11 row 2 `i->h`), `T114` (col 20 full `Q`-column), `T144` (col 22 full `X`-column), and `T171` (col 7 row 7 jump to `m`), **all 13 `949`-unique discrepancies reflect real ink on the BAV scans** — confirming **0 automated-estimator false positives** in Wicoff's `tables.csv`.

---

## 4. Programmatic 200-Table Tally (Unadjusted Baseline Kept Untouched)

All counts below are computed programmatically across all 200 tables on both `body948` and `body949` by `verify_cat4197.py` (never hardcoded). Because some correction marks appear in only one manuscript even when both copies share the same grid error, we report **both** strict *marked-witness-only* scoring and *shared cross-witness* scoring transparently:

| Scenario (all 200 tables evaluated on both `body948` and `body949`) | `948` exact | `949` exact | `Both` exact |
|:---|---:|---:|---:|
| **0. Unadjusted Wicoff v1.0 baseline (kept untouched)** | **170 / 200** | **165 / 200** | **161 / 200** |
| 1a. + Wicoff `#2943` (4 large misses) [shared, excl. tentative `T84`] | 173 / 200 | 168 / 200 | 164 / 200 |
| 1b. + Wicoff `#2943` (4 large misses) [shared, incl. tentative `T84`] | 174 / 200 | 169 / 200 | 165 / 200 |
| 2a. + 5 new multi-col (`T7, 85, 104, 111, 114`) [shared, excl. `T84`] | 178 / 200 | 172 / 200 | 168 / 200 |
| 2b. + 5 new multi-col (`T7, 85, 104, 111, 114`) [shared, incl. `T84`] | 179 / 200 | 173 / 200 | 169 / 200 |
| **3a. All 23 scribal marks [STRICT MARKED-WITNESS ONLY, excl. `T84`]** | **189 / 200** | **175 / 200** | **172 / 200** |
| **3b. All 23 scribal marks [STRICT MARKED-WITNESS ONLY, incl. `T84`]** | **189 / 200** | **176 / 200** | **172 / 200** |
| **4a. All 23 scribal marks [SHARED CROSS-WITNESS, excl. `T84`]** | **192 / 200** | **180 / 200** | **180 / 200** |
| **4b. All 23 scribal marks [SHARED CROSS-WITNESS, incl. `T84`]** | **193 / 200** | **181 / 200** | **181 / 200** |
| 5a. 4a + `T117` replacement layer + `T180`/`T189` alt headings [excl. `T84`] | 195 / 200 | 183 / 200 | 183 / 200 |
| 5b. 4b + `T117` replacement layer + `T180`/`T189` alt headings [incl. `T84`] | 196 / 200 | 184 / 200 | 184 / 200 |

---

## 5. Codicological Takeaway

1. **Proofreading boundary across `Urb. lat. 948` / `949` (`ff. 1r-85v`):** Every single grid discrepancy in `Urb. lat. 948` from `f. 1r` through `f. 85v` (Tables 1-170) is marked **in at least one of the two sister manuscripts (`948`/`949`)**: `19` directly on `Urb. lat. 948` (plus the full struck-and-replaced top row at `T117 / f. 59r`, echoed on `f. 101v`) and `4` shared grid discrepancies (`T7`, `T38`, `T84` [tentative], `T85`) marked in `Urb. lat. 949` only. The final proofreading mark in `Urb. lat. 948` appears on `f. 83r` (`T165`). Only **4 wholly unmarked discrepancies** survive in `Urb. lat. 948` (excluding Wicoff's two alternate headings `T180`/`T189`), and all four (`T171/86r`, `T187/94r`, `T192/96v`, `T198/99v`) are adjacent two-column swaps in the last 15 folios.
2. **Proofreading boundary in `Urb. lat. 949`:** Proofreading marks in `Urb. lat. 949` are dense through `f. 43r` (`T85`), then appear only at `f. 59r` (`T117`) and `f. 71v` (`T142`). All 13 independent `949`-only column slips remain unmarked.
3. **Rule validation:** With **196/200** tables in `Urb. lat. 948` (`195/200` excluding tentative `T84`) reconciled by explicit medieval manuscript evidence plus Wicoff's two alternate headings — and the remaining 4 being simple unmarked adjacent swaps at the end of the book — the Renaissance scribes' own proofreading marks independently corroborate Virgil *Eclogue* 1.6 as the exact generative order across all seven heading groups.

---

## 6. Reproducibility & Packet Contents

- `verify_cat4197.py` — standalone Python 3.9+ read-only verifier (standard library only; embeds all 200 rows from Wicoff's `tables.csv`, verifies 200/200 predictions byte-for-byte via SHA-256, checks every correction on both `body948` and `body949`, and recomputes all scenario totals programmatically).
- `cat4197_verified.json` — machine-readable audit record of all 39 non-exact tables with BAV IIIF viewer URLs, scan SHA-256 digests (78/78 matching `sources.csv`), operations, before/after diffs, and ink notes.
- `ISSUE_DRAFT_cat4197.md` — concise upstream supplement draft for `#2943`.
- `LICENSE` — scoped MIT license for original analysis/code with CC BY 4.0 and BAV third-party notices.
