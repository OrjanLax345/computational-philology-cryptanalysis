# Supplement to #2943 (Catalogue 4197): Independent BAV IIIF Visual Verification of T84/T142/T151 + Exhaustive 39-Table Scribal-Correction Audit

- **Target:** Catalogue 4197 (`BAV Urb. lat. 948` and `Urb. lat. 949`, ff. 1r-100v & `948 f. 101v`)
- **Attribution:** Google Gemini (via Google Antigravity)
- **Prior art credited:** Joshua Wicoff (Zenodo `10.5281/zenodo.25401238`, 18 Dec 2026; dataset `Urbino-4197-Table-Orders-v1.0`, CC BY 4.0, 20 Dec 2026; issues `#2755` and `#2943`), who solved the two `f. 101v` strings (`onsuedeebil`, `uedeebile`) as reversed substrings of Virgil, *Eclogue* 1.6 and reconstructed the 200-table narrowing-fill columnar transposition rule.

---

## Summary of Independent Findings

We independently inspected all **39 non-exact tables** in Wicoff's `tables.csv` (`diff948 > 0` or `diff949 > 0`) across **both** manuscripts on native-resolution BAV IIIF scans (**78 scans**, 78/78 matching the SHA-256 digests in Wicoff's `sources.csv`), plus `Urb. lat. 948 f. 101v`. Keeping Wicoff's unadjusted baseline (**170 / 165 / 161** out of 200) untouched:

1. **Confirmed `f. 101v` and all 3 previously unopened `#2943` large misses (`T84`, `T142`, `T151`), plus `T13`:**
   - **`T84` (`42v`, `CEE`, `d=16/16`):** Marks in `949` only (`948` clean): clear carets after col 4 above (`n|x`) and below (`m|u`), faint mark near col 20 (`s`), and a bold horizontal bar beneath col 21 (`i`, the `L`-column). Moving col 20 (`S`)->5 gives `diff=0`; moving col 21 (`L`)->5 gives `diff=2` — confirming Wicoff's **tentative** designation pixel-for-pixel.
   - **`T142` (`71v`, `ATI`, `d=19/19`):** Both `948` and `949` show a full-height vertical strikethrough down col 3 (`u..t`) and small `u` over a `v`-caret between cols 21 (`m`) and 22 (`t`) -> move col 3 (`U`) to pos 21 gives `diff=0` in both.
   - **`T151` (`76r`, `AFL`, `d=19/19`):** `948` only (`949` clean) shows a full-height vertical strikethrough down col 22 (`n..m`), small `n` above the gap after col 3 (`c|u`), and small `m` below (`b|t`) -> move col 22 (`N`) to pos 4 gives `diff=0` in both.

2. **Documented 5 NEW multi-column scribal corrections (not listed in `#2943`):**
   - **`T7` (`4r`, `AME`, `d=2/2`, `949` only):** `c`/`d` stacked above col 3 (`e..d`) with diagonal shift-down ticks (`E -> C`), col 20 (`c..b`) struck vertically with `v`-caret above, and a full 22-letter replacement `E`-column (`e..d`) written in the right margin -> swap cols 3 & 20 gives **`diff=0` in both**.
   - **`T85` (`43r`, `COG`, `d=4/4`, `949` only):** Horizontal bars above/below col 11 (`q`/`p`) and dark carets above/below the gap after col 14 (`i|a`, `h|z`) -> move col 11 (`Q`) to pos 14 gives **`diff=0` in both**.
   - **`T104` (`52v`, `BTM`, `d=2/2`, `948` only):** Classic medieval transposition marks `b` and `a` with pointer ticks above cols 21 (`d`) and 22 (`o`), repeated as `b - a` below cols 21 (`c`) and 22 (`n`) -> swap cols 21 & 22 gives **`diff=0` in both**.
   - **`T111` (`56r`, `AAF`, `d=4/4`, `948` only):** Vertical strikethrough col 9 (`t..s`), underline + X-strikeout on cols 6-7 (`x d`), `qxdi` written above cols 6-9 (`xdqt`), and `puc` written below crossed-out `ucp` on row 22 (`XDQT-1 = UCPS`, `QXDI-1 = PUCH`) -> replace cols 6-9 with `QXDI` gives **`diff=0` in both**.
   - **`T114` (`57v`, `AFH`, `d=10/10`, `948` only):** Vertical ink line beside col 12 (`u`) and crisp small `u` over a `v`-caret between cols 21 (`p`) and 22 (`z`). Moving col 12 (`U`) to pos 21 gives **`diff=0` on `948`**, while full-column inspection of `949 f. 57v` col 20 confirms it is genuinely written as a complete 22-row `Q`-column (`q,r,s,t,u,x,y,z,a..p`), leaving **`949` at `diff=1`** (NOT a `tables.csv` typo).

3. **Documented 14 NEW single-column scribal corrections** (100% of the 8 `diff=1/1` tables, all 4 `948`-only `diff=1/0` tables, and both `diff=1/2` tables):
   - **Upward `+1` row shifts** (top letter struck, `\ /` shift ticks down the column, top letter appended below row 22): `T4` (`2v`, both; noted briefly as "worked over" in `METHOD.md`), `T28` (`14v`, both), `T38` (`19v`, `949`), `T43` (`22r`, both; `948 -> 0`, `949 -> 1` due to an independent row-2 slip on col 11), `T48` (`24v`, both), `T57` (`29r`, `948`; `949` already exact), `T99` (`50r`, `948`; `949` already exact).
   - **Vertical column strikeout + marginal replacement column**: `T16` (`8v`, `948` left margin `o..m` for rows 2-22; `949` already exact), `T27` (`14r`, `948` right margin `a..z`), `T51` (`26r`, both; full `n..m` in `948`, `n, o, p ... m` in `949`), `T81` (`41r`, both; right margin `l..i`), `T137` (`69r`, `948` right margin `y..x`).
   - **Vertical column strikeout + superscript replacement initial**: `T144` (`72v`, `948` `c` + caret above col 9; `948 -> 0`, `949 -> 1` because `949` col 22 truly reads `X`), `T165` (`83r`, `948` `h` above col 9 + marginal `+`; `949` already exact).

4. **Confirmed 0 automated-estimator false positives in Wicoff's `tables.csv`:**
   - All 13 `949`-unique discrepancies (`T43` col 11, `T55`, `T78`, `T83`, `T114` col 20, `T126`, `T129`, `T144` col 22, `T147`, `T161`, `T167`, `T169`, `T171` col 7) were checked at full column height on BAV scans and confirmed as unmarked copyist slips in `949` (either a wrong initial copied down all 22 rows, or a mid-column duplication/jump shifting the lower majority of rows).

5. **Codicological proofreading boundary across `Urb. lat. 948` / `949` (`ff. 1r-85v`):**
   - Every single grid discrepancy in `Urb. lat. 948` from **`f. 1r` through `f. 85v` (Tables 1-170)** is marked **in at least one of the two sister manuscripts (`948`/`949`)**: `19` directly on `Urb. lat. 948` (plus the struck-and-replaced `T117` row on `f. 59r`), and `4` shared grid discrepancies (`T7`, `T38`, `T84` [tentative], `T85`) marked in `Urb. lat. 949` only. After the final `948` mark on `f. 83r` (`T165`), only **4 wholly unmarked discrepancies** survive in `Urb. lat. 948` (excluding Wicoff's two alternate headings `T180`/`T189`), and all four (`T171/86r`, `T187/94r`, `T192/96v`, `T198/99v`) are adjacent two-column swaps in `ff. 86r-99v`.

---

## Programmatic Score Summary (Unadjusted Baseline Kept Untouched)

| Scoring Scope (recomputed across all 200 tables on both `body948` and `body949`) | `948` | `949` | `Both` |
|:---|---:|---:|---:|
| **Unadjusted Wicoff v1.0 baseline** | **170/200** | **165/200** | **161/200** |
| + Wicoff `#2943` 4 large misses (shared, excl. / incl. tentative `T84`) | 173 / 174 | 168 / 169 | 164 / 165 |
| + 5 new multi-col marks (`T7, 85, 104, 111, 114`) (shared, excl. / incl. `T84`) | 178 / 179 | 172 / 173 | 168 / 169 |
| **All 23 scribal marks — strict marked-witness only (excl. / incl. `T84`)** | **189 / 189** | **175 / 176** | **172 / 172** |
| **All 23 scribal marks — shared cross-witness (excl. / incl. `T84`)** | **192 / 193** | **180 / 181** | **180 / 181** |
| + Wicoff `T117` replacement layer & `T180`/`T189` alt headings (excl. / incl. `T84`) | 195 / 196 | 183 / 184 | 183 / 184 |

---

## Verification Artifacts Attached

- `verify_cat4197.py` — standalone Python 3.9+ stdlib-only read-only verifier (recomputes all 200 predictions from scratch, confirms byte-for-byte SHA-256 match against Wicoff's `tables.csv`, verifies all 23 scribal corrections on both `body948` and `body949`, and prints every scenario tally without hardcoding).
- `cat4197_verified.json` — machine-readable catalogue of all 39 non-exact tables with BAV IIIF viewer URLs, scan SHA-256 digests, before/after diffs, and ink evidence.
- `REPORT_cat4197.md` — full technical verification report.
- `LICENSE` — scoped MIT license (with CC BY 4.0 and BAV notices).
