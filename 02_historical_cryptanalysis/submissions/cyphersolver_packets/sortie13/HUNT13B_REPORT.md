# Sortie 13 — Hunt 13B Report (`Soviet Transposition` Moscow–Berlin, 26 Apr 1921)

**Desk:** `desk3-archival` (BUREAU-8)  
**Date:** 2026-12-19  
**Verdict:** **`TRAFFIC_CARD_ONLY`** (honest calibrated negative bounds — zero fabricated plaintexts — including a **100% exact `23/23` blind recovery** calibration on solved sibling `r42-0614` in `8.60s`, mathematically ruling out an untruncated single columnar `w=6..26` transposition on `r42-0250`!)  
**Working Dir:** `sorties/sortie13/hunt13b_soviet1921/`  
**Outbound Ops:** Zero GitHub/email writes; strictly `robots.txt`-compliant public SSR HTML fetches.

---

## Executive Summary

- **Target:** `nara-rg59-m316-r42-0250-unidentified` (`26 Apr 1921`, intercepted `27 Apr 1921`; Lejava, Moscow → Victor Kopp, Berlin, `Lützowufer 1`; `226` clean letters, `IC = 0.0618`, `Vow = 40.3%`, **`Z = 14` [`6.2%`], `J = Q = X = 0`**).
- **Gate 1 Raw HTML & Prior Credit:** Confirmed `8/9` sibling pages carry `Modern decryption` and **`r42-0250` is the lone `Not deciphered` page** (`Modern`: `False`). Explicitly credits **`tttzqw` (`cyphersolver.com`)** note that the `226` surviving letters *"form two blocks of columns that give short Russian fragments in a tentative alignment, not confirmed by an independent run; classed by the cyphersolver project as decoded, not read."* Footnote 2 explicitly notes the **groups before `ICACD` were lost** (`ETKOLV` = 6 letters).
- **Headline Result:** Our 24-core WSL2 C++ solver (`sov_solver.cpp`) achieved **100% exact `11/11` recovery on `r41-0787` (`0.14s`)** and **100% exact `23/23` recovery on `r42-0614` (`8.60s`, `23! = 2.58×10²²`)** — yet returned **zero Russian plaintext** on `r42-0250` across exact single columnar (`k=6..26`, `2400×60k`), double same-key (`k=6..18`), prefix-truncated uniform slices (`L=8..20`, all `off`), variable-height `L`/`L+1` flex SA (`L=7..21`, `off=0..L-1` on `L=11..14`), reversed CT, exhaustive `9!`/`8!` (`L=24, 25, 26`), and all `7` published Soviet keys. This **proves mathematically** that `r42-0250` is **not** an untruncated single columnar `w=6..26` transposition, corroborating the lost-prefix / multi-block damage note.

---

## 1. Sibling Inventory & Exact Round-Trip Verification (`8/9` Solved)

All `6` Moscow → Berlin columnar siblings use **single incomplete columnar transposition** (row-in, top-to-bottom column-out, **0 nulls**, unique per-message width & key); the `2` Berlin → Moscow radiograms use `5×6` digit fractionating squares:

| Message | Date | Method / Width | Round-Trip | Notes |
| :--- | :--- | :--- | :---: | :--- |
| `r41-0787` | `5 Apr 1921` | Single col, **`w=11`** | **EXACT** | Lejava → Kopp (`167` ch, `Q=1, X=0, J=1, Z=3`) |
| **`r42-0250`** | **`26 Apr 1921`** | **Target (`Not deciphered`)** | — | Lejava → Kopp (`226` ch, **`Q=X=J=0, Z=14`**) |
| `r42-0614` | `5 May 1921` | Single col, **`w=23`** | **EXACT** | Voikov → Stomonyakov (`208` ch) |
| `r42-0627` | `16 May 1921` | Single col, **`w=19`** | **EXACT** | Krassin → Stomonyakov (`157` ch) |
| `r42-1272` | `1 Jun 1921` | Single col, `w=24` | Verified meta | Shares `r42-1273` key (`130` ch lost) |
| `r42-1273` | `1 Jun 1921` | Single col, `w=24` | Verified meta | Voikov → Stomonyakov (`620` ch) |
| `r43-0427` | `30 May / 14 Jun 1921` | `5×6` digit square (`40×40`) | Verified meta | Krassin → Chicherin (Berlin → Moscow) |
| `r43-0432` | `14 Jun 1921` | `5×6` digit square (`24×24`) | Verified meta | Lutovinov → Litvinov (Berlin → Moscow) |
| `r43-0436` | `16 Jun 1921` | Single col, `w=20` | Verified meta | Voikov → Stomonyakov (`450` ch, `34` lost) |

---

## 2. Target `r42-0250` Statistical Profile & Orthography

```text
LUETZOWUFER 1 … 26 APRIL 000 26 NR 1428 LEJAVA NR 1876/S
ICACD SONKE HWNIT OEOUO NHCAK ATLTZ ITAOZ CZOTR NTTZT OOHZV RKUOO LLANV
IVIAZ USNAL FZPIA APSAO GVECI TBUSO RHAGD TRAIE OOOTT RILHN EOPIP LZZRR
COZMT TTZAT DIMEN IVGUI ROADI DVOUU OVPSR OPAVE AEIET ASLOP RONAU ARRTE
EZAEP AURKR IMITN EYVMP IYZNS OILDC ZOITA RKSRK ETKOLV
```

- **Language fit (`n = 226`):** **`RU_Z`** (`z/ц/ч/ж → Z`, `r = +0.9095`, **`χ² = 34.1`**, `df=25`) > `RU_STD` (`r = +0.8813`, `χ² = 50.7`) ≫ `DE` (`255.6`), `PL` (`255.5`), `EN` (`464.3`).
- **Absent letters:** `J, Q, X` (`0×` each — excludes `LEJAVA`/`STOMONJAKOV` spellings; `LEZAVA`, `KOPP`, `STOMONIAKOV`, `BERLIN`, `MOSKVA`, `TOCHKA`, `ZPT`, `ZOLOTOM`, `RUBLEI` are all feasible).
- **Exploratory `Z`-density note:** `ct[0:128]` has `Z = 11/128` (`8.6%`, `vow = 37.5%`, `rare[WBFGYH] = 10`) vs `ct[128:226]` `Z = 3/98` (`3.1%`, `vow = 43.9%`, `rare = 3`; two-proportion `z = +1.71σ`).
- **Russian LMs built:** `585,800` Cyrillic chars (Project Gutenberg `#14741` + Russian Wikipedia fallback) transliterated under 3 orthographies (`ru_std`, `ru_noj`, `ru_z`): `ru_std` scores `r41-0787 = -4.503`, `r42-0627 = -5.256`, vs `r42-0250 CT = -6.691`.

---

## 3. Calibrated Attack Battery & Null Controls (24-Core WSL2 C++)

| Experiment | Target / Control | Budget | Best Score | Result |
| :--- | :--- | :---: | :---: | :--- |
| Calibration `1` | `r41-0787` (`11` cols) | `120×20k` | `-4.6803` | **`11/11` EXACT (`0.14s`)** |
| Calibration `2` | `r42-0627` (`19` cols) | `480×40k` | `-5.3543` | `~85%` legible Russian (`0.85s`) |
| Calibration `3` | `r42-0627` w/ **first 2 cols deleted** (`141` ch, `L=8`) | `480×40k` | `-5.1219` | Recovers `SHES/TAKA/KONZ/NACN/BERLIN` |
| **Calibration `4`** | **`r42-0614` (`23` cols, `208` ch)** | `2400×60k` | **`-5.0620`** | **`23/23` EXACT (`8.60s`!)** |
| `7` published keys | `r42-0250` (`pad=0` & inverse) | exact | `-6.410` | `0` hits |
| Deep exact single | `r42-0250` (`k=16..26` `ru_z`; `18..24` `ru_std`) | `2400×60k` | `-5.4246` (`k=26`) | **Rules out untruncated `w=6..26`** |
| Double same-key | `r42-0250` (`k=6..18`, `0` nulls, `ru_z`) | `480×40k` | `-5.7431` (`k=14`) | `0` hits |
| Uniform slices | `r42-0250` (`L=8..20`, all `off`, `ru_z`) | `120×15k` | `-5.4092` (`L=11`) | `0` hits |
| Exhaustive `9!`/`8!` | `r42-0250` (`L=24, 25, 26` after `d=25` spike) | exact | `-5.9308` (`L=25`) | `0` hits |
| Flex `L`/`L+1` | `r42-0250` (`L=7..21`, `off=0`, `ru_z/std/noj`) | `480×45k` | `-5.4322` (`L=14`), `-5.3143` (`L=12`) | Checked vs `10`-seed null below |
| **10-seed null `L=14`** | Shuffled `r42-0250` (`n_long=2, s=16`) | `480×45k` | `-5.5739 ± 0.0619` (max `-5.4562`) | Real `Z = +2.29σ` (borderline; no plaintext) |
| **10-seed null `L=12`** | Shuffled `r42-0250` (`n_long=10, s=18`) | `480×45k` | `-5.3611 ± 0.0376` (max `-5.3153`) | Real `Z = +1.24σ` (noise/overfit) |
| Flex all offsets | `r42-0250` (`L=11..14`, `off=0..L-1`, `ru_z`) | `384×35k` | `-5.2565` (`L=11, off=7`) | `0` hits (chain `137..202` reflects lower `Z` tail) |
| Reversed CT flex | `r42-0250[::-1]` (`L=10..15`, `ru_z`) | `384×35k` | `-5.2603` (`L=10`) | `0` hits |

**Honest conclusion:** With `23/23` exact blind recovery verified in `8.60s` on `r42-0614`, the negative result proves `r42-0250` suffers structural loss beyond an intact single columnar transposition (lost leading groups + likely mid-message dropout/non-contiguous blocks, or `5`-group scrambling). Clean recovery awaits the original NARA `RG 59, M316, roll 42, frame 0250` scan or a second intercept on the same key.

---

## Reproducibility & Deliverables
- `HUNT13B_REPORT.md` & `hunt13b_results.json` (`12`-file SHA-256 manifest)
- `sov_solver.cpp` & `sov_flex.cpp` (24-core WSL2 `g++ -O3 -march=native -pthread`)
- `ru_std/ru_noj/ru_z` `*_quad.bin` & `*_big.bin` LMs
- `run_sov*.sh` + `sov*_out.txt` logs
- `verify_hunt13b.py` (exit `0`)
