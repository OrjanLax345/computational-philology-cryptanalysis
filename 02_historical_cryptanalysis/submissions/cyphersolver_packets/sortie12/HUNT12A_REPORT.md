# Sortie 12 / Hunt 12A — Western Front Double Transposition (1914–1915) & *ABC* (1915)

- **Desk:** `desk2-crypt` (Hut 6 Cryptanalysis & Quantitative Verification)
- **Date:** 2026-12-19
- **Verdicts:**
  - `double-transposition/x-western-front-1914-1915` (`10/33` `Not deciphered`, `23` solved siblings): **`TRAFFIC_CARD_ONLY`** (`0` breaks; **2 mathematical crib-mismatch proofs** on Jan 9 & Jan 13, 1915)
  - `abc/x-western-front-1914-1915/year-1915` (`2` `Not deciphered` fetched + `4` March 1915 solved siblings): **`TRAFFIC_CARD_ONLY`** (`0` breaks; `1045-abc` `p=3` IC spike tested and ruled non-break by 10,000-trial MC)
- **Outbound Ops:** None (no GitHub pushes/issues/comments, no emails sent). Zero touches to forbidden paths.

---

## 1. Corpus & Gate 1 Attribution Check

All raw HTML pages were fetched politely and checked directly for literal `Not deciphered` badges (`10/10` `dt_wf` + `2/2` `abc_1915` confirmed).

### 1.1 Open `double-transposition/x-western-front-1914-1915` Messages (`10/33`)

| Slug | Date | Length (`?`s) | `X` | IC | Notes / Attribution |
|---|---|---:|---:|---:|---|
| `shd-1k686-134-19150109-nz-v-cf-1855-double-transposition` | 9 Jan 1915 | `39` (`5`) | `5` | `0.0588` | French note: *"Wilhelm Busse bei Helenow beerdigt"* — **multiset impossible** (Sec. 3) |
| `shd-1k686-134-19150113-ko-v-ura-1800-double-transposition` | 13 Jan 1915 | `40` (`0`) | `3` | `0.0705` | French note: *"an alle Stationen : Ausgabe für Bekleidungs..... und Schlaf...."* — **multiset impossible** (Sec. 3) |
| `shd-1k686-134-19150114-gh-v-sa-1900-double-transposition` | 14 Jan 1915 | `131` (`1`) | — | — | `p1=72` (ends `IR`), `p2=59` (starts `PUXCX`, `CHI 69` = 10 lost); pencil beside `p2` gives `JAN15_PENCIL(11)` (`[5,9,1,4,10,8,11,2,6,7,3]`) |
| `shd-1k686-134-19150114-sa-v-gh-1930-double-transposition` | 14 Jan 1915 | `40` (`1`) | `6` | `0.0621` | `ZIF 39`, group 6 typed `[Ch]` |
| `shd-1k686-134-19150114-ta-v-yd-1910-double-transposition` | 14 Jan 1915 | `33` (`1`) | — | — | `CHI 58`, ~26 missing in middle (`"ru ru ru"`) |
| `shd-1k686-134-19150303-1740-double-transposition` | 3 Mar 1915 | `92` (`9`) | — | — | `UEBCHI: 92`, 9 `?` placeholders |
| `shd-1k686-134-19150304-ws-v-bf-1605-double-transposition` | 4 Mar 1915 | `87` (`0`) | `5` | `0.0607` | Clean; Verdun variant `VVS v BF` (`USNCC HVVTHO ... AXAOB ... VVCXAS`) |
| `shd-1k686-134-19150306-hr-v-hu-1530-double-transposition` | 6 Mar 1915 | `40` (`0`) | `0` | `0.0679` | Clean, no `X` separators |
| `shd-1k686-134-19150320-sa-v-sd-0230-double-transposition` | 20 Mar 1915 | `72` (`2`) | — | — | `CHI 77`, last 7 letters missing |
| `shd-1k686-134-19150603-wv-ws-v-bf-1045-double-transposition` | 3 Jun 1915 | `106` (`0`) | `4` | `0.0762` | Cleanest target; follows plaintext `"Przemysl gefallen!"` (`F`/`É` ambiguous) |

No solved sibling footnote links to any of these `10` open messages.

### 1.2 Open `abc/x-western-front-1914-1915/year-1915` Messages (`2` fetched open + `4` March 1915 siblings)

| Slug | Date | Length | Has `J`? | `X` | IC | Notes / Attribution |
|---|---|---:|---|---:|---:|---|
| `shd-1k686-134-19150304-hu-v-hr-1040-abc` | 4 Mar 1915 | `38` | No | `2` | `0.0555` | Flat freq, no `J` (`ABC` 25-letter alphabet) |
| `shd-1k686-134-19150304-hu-v-hr-1045-abc` | 4 Mar 1915 | `43` | No | `3` | `0.0509` | French worksheet previously tried `MAR04_ABC(18)` (`[3,8,2,4,9,14,13,7,10,6,15,1,16,17,11,5,18,12]`) |

---

## 2. Exact Sibling Verification (Gate 2)

All `9` published keys were extracted and tested. Exact `100.0%` round-trip re-encryption was verified on `9/9` solved 1915 sibling units using BOTH `de_nosp_quad.bin` (no spaces) and `de_xsp_quad.bin` (`X`-as-space), built from `de_ref.txt` (Goethe *Werther*):

| Unit | Key | Mode | Len | Nulls | `nosp` QG | `xsp` QG | Round-trip |
|---|---|---|---:|---|---:|---:|---|
| `19150121-wx-v-of-2200_p1` | `JAN21_WX(18)` | `ubchi` | `99` | `ULR` | `-5.215` | `-5.744` | PASS |
| `19150121-wx-v-of-2200_p2` | `JAN21_WX(18)` | `ubchi` | `119` | `ULR` | `-5.456` | `-5.948` | PASS |
| `19150304-zb-v-bf-1745` | `MAR04_10(10)` | `ubchi` | `49` | `HTR` | `-5.354` | `-6.216` | PASS |
| `19150307-bf-v-zb-1715` | `MAR04_10(10)` | `ubchi` | `62` | `BTX` | `-6.736` | `-6.580` | PASS |
| `19150311-sa-v-na-1417` | `MAR11_EK(13)` | `ubchi` | `82` | `BO` | `-6.057` | `-5.043` | PASS |
| `19150312-sa-v-na-0410` | `MAR11_EK(13)` | `ubchi` | `71` | `KA` | `-6.466` | `-5.348` | PASS |
| `19150304-do-v-bf-1615-abc` | `MAR04_ABC(18)` | `abc` | `134` | — | `-4.840` | `-5.589` | PASS |
| `19150306-bf-v-do-1050-abc` | `MAR04_ABC(18)` | `abc` | `61` | — | `-4.904` | `-5.696` | PASS |
| `19150307-do-v-bf-1715-abc` | `MAR04_ABC(18)` | `abc` | `116` | — | `-4.886` | `-5.361` | PASS |

Notes:
- `19150121-wx-v-of-2200` matches the published decryption only when split at `SANO`/`KREUI` (`p1=99`, `p2=119`) with the note-restored opening `AGTGSTRUWF`.
- `19150307-bf-v-zb-1715` scores low (`-6.736` / `-6.580`) because the page itself notes 4 missing letters and garbled text.
- `ABC` 1915 mechanics are verified `col_dec` followed by subtracting `(i + 0) % 3` in the 25-letter alphabet (no `J`).
- Calibrated break baselines: `nosp ≈ -4.84..-4.90` for clean `ABC`; `xsp ≈ -5.04..-5.35` for *Übchi* with `X`-spaces; `nosp ≈ -5.22..-5.46` for *Übchi* without frequent `X`-spaces.

---

## 3. Archival Crib Discrepancies (Mathematical Multiset Proofs)

Both January 1915 "cribbed" messages pass Caesar shift-`0` overwhelmingly (proving un-substituted German plaintext, NOT substitution):
- **`19150109-nz-v-cf-1855`**: `sh=0` `chi=11.0` (`X=5`) vs 2nd best `sh=4` `chi=24.8` (`X=0`).
- **`19150113-ko-v-ura-1800`**: `sh=0` `chi=20.9` (`X=3`) vs 2nd best `sh=22` `chi=43.0` (`X=6`).

Therefore, if the French marginal notes belonged to these exact ciphertexts, the crib letter multisets would fit inside the ciphertext letter multisets (plus `?` slots). Both fail decisively:

1. **`19150109-nz-v-cf-1855` (`HGVSLTTEUDFARAKXEIXEERG????OWR?XRIRIXXD`, `34` alpha + `5` `?`):**
   - Crib: `WILHELMBUSSEBEIHELENOWBEERDIGT` (`30` letters).
   - **Missing from ciphertext: `13` letters** (`B:3, E:3, H:1, L:2, M:1, N:1, S:1, W:1`), far exceeding the `5` `?` placeholders (`+1` missing = `6` letters total).
   - Extra in ciphertext: `17` letters (`A:2, D:1, F:1, G:1, K:1, R:4, T:1, V:1, X:5`).
   - Conclusion: Pure transposition of this ciphertext **cannot** spell `"Wilhelm Busse bei Helenow beerdigt"`; the French marginal note likely belongs to a different/adjacent telegram or summary.

2. **`19150113-ko-v-ura-1800` (`CHIXEBWHISENLNTNCZMZETNTTEAEINXTZMEUHSXT`, `40` alpha, `0` `?`):**
   - Minimal crib: `ANALLESTATIONENAUSGABEFUERBEKLEIDUNGSUNDSCHLAF` (`46` letters).
   - **Missing from ciphertext: `23` letters** (`A:5, B:1, D:2, F:2, G:2, K:1, L:3, O:1, R:1, S:2, U:3`); `D, F, G, K, O, R` have **zero** occurrences in ciphertext.
   - Extra in ciphertext: `17` letters (`C:1, H:2, I:1, M:2, T:4, W:1, X:3, Z:3`).
   - Conclusion: Pure transposition of this ciphertext **cannot** spell the French partial reading; period-2/3 Vigenère checks also show `sh=[0,0]` (`p=2`) and negligible gain (`chi=19.3` vs `20.9`, `p=3`).

*(For all four remaining clean open `dt_wf` messages — `19150114-sa`, `19150304-ws`, `19150306-hr`, `19150603-wv` — Caesar `sh=0` also dominates decisively.)*

---

## 4. Negative Sweep Coverage & Calibration Limits

### 4.1 Published Keys, Edits, Alternate Grids & Keyword Dictionary
- **All `9` published keys** (`AUG14_MAG(18)`, `OCT01_ZUM(20)`, `DEC18(18)`, `DEC21(18)`, `JAN15_PENCIL(11)`, `JAN21_WX(18)`, `MAR04_10(10)`, `MAR04_ABC(18)`, `MAR11_EK(13)`) tested across `1`-pass and `2`-pass (`nl=0..5`), rank-order/raw-order/reversed-key/reversed-CT, front/back nulls, `col_dec`/`col_enc` → **`0` hits** on all `10` open `dt_wf` messages (`11` parts) and both open `abc_1915` messages.
- **All `81` ordered key pairs** (`K1 → nl=0,2,3,4 → K2`) → **`0` hits**.
- **All single-swap column edits** (`sw(i,j)`) of published keys + `1`-char insert/delete checks on clean exact-date targets → **`0` hits** (`> -5.5`).
- **`303` German WWI keywords** (`PRZEMYSL`, `MACKENSEN`, `GORLICE`, `HINDENBURG`, etc., `1`-pass & `2`-pass `nl=0,2,3,4`) → **`0` hits** (`> -5.5`).
- **`1040-abc` & `1045-abc` alternate checks:** `MAR04_ABC`/`MAR04_10`/`MAR11_EK` with `short_top`, `bot_up`, `boustrophedon`, `col_enc`, `25`/`26`-letter alphabets, all 6 permutations of `(0,1,2)` + `(1,2,3)`, shifted `(k,k+1,k+2)` for `k=0..24` (best `-6.446`), general period-`1..4` Vigenère, concatenated `1040+1045`/`1045+1040`, and skip transpositions `k=2..15` → **`0` hits**.

### 4.2 Notable Statistical Check: `1045-abc` Post-`MAR04_ABC` Period-3 IC
After applying `col_dec` with `MAR04_ABC(18)` to `1045-abc` (`L=43`), the mean period-3 IC is `0.0784` (streams `[0.1143, 0.0330, 0.0879]`).
- **10,000-trial random-18-col-key Monte Carlo (`seed=42`):** `177/10,000` (`p = 0.0177`).
- **Exhaustive top-`8×8×8` (`512`) shift-triple test:** best `nosp = -6.128` (`sh=(10,4,21)`, `WURAERTAECKEANZNLCADRCNIFCRKEBALDAQDDIFNFAU`, gibberish). Best `(k,k+1,k+2)`: `-6.446` (`sh=19`).
- **Verdict:** Non-break small-sample IC fluctuation.

### 4.3 24-Core WSL2 C++17 Solver Calibration & Search Bounds

Compiled `hunt12a_dt_solver.cpp` and `hunt12a_abc_solver.cpp` (`g++ -O3 -march=native -pthread -std=c++17`, `24` threads):
- **Calibration WINS:**
  - `19150311-sa` (`w=13`, 2-pass *Übchi* `EISERNES KREUZ`, `82` chars, `nl=2`, `lm=1 xsp`): **exact `13/13` rank recovery** in `4.06s` (`1,200×60k`, `sc=-5.0434`).
  - `19150304-do-v-bf-1615-abc` (`w=18`, `134` chars *ABC*, `lm=0 nosp`): **near-exact recovery** in `0.86s` (`120×40k`, `sc=-4.9901` vs true `-4.840`).
- **Calibration WALLS (honestly disclosed):**
  - `19150121-wx` joint (`p1=99 + p2=119 = 218` chars, `w=18`, `nl=3`, `1,200×80k`, `12.13s`): plateaued at `-5.7276` vs true `-5.215/-5.456`. Thus our blind SA bounds below are **definitive for `w ≤ 14`**, NOT exhaustive proof of absence for `w = 18` *Übchi*!
  - `19150306-bf-v-do-1050-abc` (`61` chars, `w=18`, `240×40k`): overfit wall at `-4.7110` gibberish vs true `-4.904`.
- **Negative sweep runs (`tier1_sweep.log`, `5m35s`, exit `0`; `tier2_sweep.log`, `2m48s`, exit `0`):**
  - Single columnar `w=4..10` exhaustive + `w=11..18` SA across all `9` clean `dt_wf` units: `0` breaks.
  - Same-key *Übchi* `w=8..10` exhaustive (`nl=0,2,3,4`): `0` breaks on `19150603-wv(106)`, `19150304-ws(87)`, `19150306-hr(40)`, `19150114-gh1(72)`.
  - Same-key *Übchi* SA `w=11..18,20` (`800–1,200×50k–80k`): `0` breaks on `19150603-wv(106)`, `19150304-ws(87)`, `19150114-gh1(72)`, `19150320-sa(72)`, `19150303-1740(92)`.
  - Joint `19150114` (`gh1+gh2` `w=10..18`; `gh1+sa14` `w=10..18`): `0` breaks.
  - `ABC` `1040+1045` joint (`w=5..10` exhaustive + `w=11..18` SA, 1-pass & 2-pass) and solo `1040`/`1045` exhaustive `w=5..10`: `0` breaks.

---

## 5. What Would Unlock These Targets Next
1. **`19150603-wv(106)` & `19150304-ws(87)`:** Strongest clean *Übchi* targets (`w≥15` likely, esp. `w=18` or `20` given 16/23 solved siblings use `w=18/20`); requires either a known sibling key from June 1915 / 4 Mar 1915 (`WS/BF`), a verified German crib, or a GPU/beam-search `w=18` *Übchi* solver.
2. **`19150109` & `19150113`:** Re-examine the SHD 1K686 folio scans directly to locate which adjacent telegrams the French marginal cribs actually belong to.
3. **`19150304-hu-v-hr-1040/1045-abc`:** At `38` and `43` chars (`81` combined), blind `w=18` *ABC* sits well below the calibration threshold; requires a contemporary `HU/HR` key or additional 4 Mar 1915 intercepts.
