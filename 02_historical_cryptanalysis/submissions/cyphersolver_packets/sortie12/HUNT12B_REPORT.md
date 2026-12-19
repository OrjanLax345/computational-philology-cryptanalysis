# Sortie 12 — Hunt 12B Report (`london-wireless` + `ADFGX` 13 Mar 1918)

**Desk:** `desk3-archival` (BUREAU-8)  
**Date:** 2026-12-19  
**Overall Verdict:** **`TRAFFIC_CARD_ONLY`** (both targets honestly resist recovery — zero fabricated plaintexts — with **1 definitive codebook diagnosis**, **1 HTML copy-slip catch on solved `ADFGX` `Apr 1`**, and a **strong, reproducible odd-width `ADFGX` signal on `13 Mar 1918`**!)  
**Working Dir:** `sorties/sortie12/hunt12b_adfgx_london/`  

---

## Executive Summary

| Target | Messages | Clean Alpha | Gate 1 Status | Verdict | Key Finding |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **1. `london-wireless` (Pretzell, Jan 1916)** | `3` (`4` headers) | `418` + `7` nums | `3/3` `Not deciphered` | **`TRAFFIC_CARD_ONLY`** | **Unrecovered variable-length synthetic-syllable codebook:** `IC=0.0977`, `19` unique letters (`K,M,V,W,X,Y,Z` absent; **`M=0`, `p=2.5×10⁻⁵`** in DE/EN), `E=20.3%, R=13.9%, N=11.7%`, and a **`7.8×` length-ratio swing** vs typed English (`3.90×` on `jan11` vs `0.50×` on `jan12`), mathematically eliminating character-level ciphers. |
| **2. `ADFGX` Western Front (`13 Mar 1918`)** | `4` | `382` (`191` pairs) | `4/4` `Not deciphered` | **`TRAFFIC_CARD_ONLY`** | **Strong reproducible odd-width signature (`w ∈ {19, 21, 23}`):** `short-3` `d=1` same-letter anti-correlation **`20/195` vs `40.76` (`Z=-3.66σ`, `p=0.00013`)** strongly disfavors even `w=20` (`0.0%` in 600 sims) & `w=18` (`0.2%`). Deep `4,800×60k` 2-stage IC scan beats 3-seed shuffled nulls by **`+5.89σ` (`k=19`)**, **`+5.40σ` (`k=21`)**, **`+5.42σ` (`k=23`)**, while even widths sit flat (`-3.20σ..+1.18σ`). Calibrated blind SA hits wall at `k≥17` on only `191` pairs (`bestQG=-5.72..-5.97` vs true German `-4.83`). |

---

## Target 1 — `london-wireless` (Pretzell, NARA RG 242, T1022, r721, f0985–0986)

- **Collection:** `https://www.ww1ciphers.com/messages/non-german-unidentified/x-london-wireless-messages-taken-at-new-york-january-1916`
- **Gate 1 Raw HTML:** All `3/3` pages carry `Not deciphered` (`Modern decryption`: `False`). Note: left edges are cropped (`[…]`).
- **Headers & Length-Ratio Proof Against Character-Level Ciphers:**
  - `11 Jan 1916` (`e---5285---9 wds`): `82` ct alpha vs `21` en alpha (**`3.90×`**) | `9` ct words vs `5` en words (**`1.80×`**) — *"nothing to report stop ct."*
  - `12 Jan 1916` (`p---5362---24 wds`): `142` ct alpha vs `282` en alpha (**`0.50×`**) | plain digits `5782, 6475, 6450`.
  - `12 Jan 1916` tail (`e---5362---2 wds`): `22` ct alpha vs `22` en alpha (**`1.00×`**) — *"[no] further traffic stop ct."*
  - `14 Jan 1916` (`p---5562---25 wds`): `172` ct alpha vs `213` en alpha (**`0.81×`**) | plain digits `431, 39, 889, 5287`.
  - A **`7.8×` swing** (`3.90×` vs `0.50×`) mathematically eliminates monoalphabetic, polyalphabetic, fractionating, and transposition ciphers of the English text.
- **Alphabet & Statistical Profile (`n = 418`):**
  - `IC = 0.0977`, `19` unique letters; **absent:** `K, M, V, W, X, Y, Z` (`M=0` in 418 DE/EN letters: **`p = 2.5×10⁻⁵`**). `Q=1` (`qelunisenegat`) and `J=1` (`centenje`) are likely transcription/OCR slips, leaving a **17-letter phonetic core** dominated by `E=20.3%, R=13.9%, N=11.7%, S=7.4%, T=6.5%` (`DE r0 = +0.9107`, `DE quadgram shift 0 = -5.293` vs shift 13 `-7.006`).
  - Only exact repeated token: **`pted` (2×, in `jan11` and `jan14`)**. Header prefix **`e`** = routine/service end (`"nothing to report"`, `"no further traffic"`), **`p`** = press bulletin, serial **`5285 → 5362 → 5562`**.
  - **Diagnosis:** Unrecovered variable-length synthetic-syllable/word codebook (requiring the codebook or additional `T1022 r721` pages to invert).

---

## Target 2 — `ADFGX` Western Front, `13 March 1918` (`key-1918-03-13`)

- **Collection:** `https://www.ww1ciphers.com/messages/adfgx/x-western-front/key-1918-03-13` (J. Rives Childs 1919, pp. 55–56 — Childs' earliest Western Front `ADFGX` intercepts!)
- **Gate 1 Raw HTML:** All `4/4` messages display `Not deciphered` (`Modern decryption`: `False`).

### 2.1 Sibling Round-Trip Verification & Published Key Sweep
- **`childs-19180401-ag-lu-1053-adfgx` (`w=20`, `128` chars):** Exact round-trip verified **after catching 1 HTML copy slip at `ct[5]`** (`'D'` printed vs `'F'` true, correcting decrypted `ACETZEHN` → **`ACHTZEHN`**). True `25`-symbol `IC = 0.0531` vs random `0.0384 ± 0.0040` (**`Z = +3.66σ`**).
- **`paaa-ticom1729-19180405-no1-adfgx` (`w=19`, `82` chars):** True `25`-symbol `IC = 0.0707` (`? -> A`).
- **5 published `ADFGX` keys tested on `1918-03-13` (rank & inverse):** `MAR29_19` (`0.0412/0.0393`), `APR01_20` (`0.0417/0.0417`), `APR05_19` (`0.0393/0.0406`), `MAY28_19` (`0.0389/0.0403`), `MAY30_17` (`0.0382/0.0396`) — **0 hits**.

### 2.2 Target Message Stats & Lag-1 Odd-Width Diagnostic
| Message | `n` | `IC` | `adj_same` (`d=1`) | Expected | `Z` | Counts (`A, D, F, G, X`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `C7 v UI 12.20` | `184` | `0.2027` | `39/183` | `37.1` | `+0.35σ` | `25, 35, 37, 42, 45` |
| `HM v PI 20.05` | `66` | `0.2112` | `8/65` | `13.7` | `-1.74σ` | `18, 8, 8, 18, 14` |
| `IR v DO 19.49` | `50` | `0.2261` | `3/49` | `11.1` | **`-2.76σ`** | `15, 7, 7, 16, 5` |
| `KR v ZS 09.22` | `82` | `0.1969` | `9/81` | `16.0` | `-1.94σ` | `20, 14, 17, 19, 12` |
| **`ALL4`** | **`382`** | **`0.2017`** | **`59/378`** | **`77.8`** | **`-2.40σ`** | `78, 64, 69, 95, 76` |

- **Short-3 combined (`HM_66, IR_50, KR_82`):** `adj_same = 20/195` vs `40.76` (**`Z = -3.66σ`, `p = 0.00013`**).
- **600-trial synthetic `ADFGX` simulation (`P(all_Z <= -2.40σ)`):** `w=20 (even)` = **`0.0%`**, `w=18 (even)` = **`0.2%`**, `w=17/19/21 (odd)` = **`1.7% / 1.5% / 1.2%`** (mirrors solved `APR5_w19` `-1.38σ` vs `APR1_w20` `-0.20σ`).
- **4-message homogeneity:** `χ² = 19.9` (`df=12`, `Z = +1.61σ`) — compatible with one shared daily square/key.

### 2.3 Calibrated 2-Stage C++ Solver (`adfgx_solver.cpp`, 24-core WSL2 `-O3 -march=native`)
- **Planted `[184, 66, 50, 82]` calibration (`true_IC = 0.0650`, `true_pt_qg = -4.8306`, `480×40k`):**
  - Exact `TRUE_IC` recovered for **even `k = 10, 12, 14, 16`**; **100% exact German plaintext** recovered through **`k = 14`** (`-4.8306`). `25`-symbol `IC` begins overfitting at **`k ≥ 17`** (`k=17: 0.0738`, `k=20: 0.0708`).
  - Alternating joint QG hill-climbing (`adfgx_qg.cpp`) failed calibration even at `k=10` (`-6.0371`) due to the coupled Polybius + transposition barrier; the 2-stage `IC -> Polybius QG` pipeline is strictly stronger.
- **Initial `480×40k` scan vs 3-seed shuffled null (`k=10..24`):** All **even** widths sat flat (`k=10: -3.20σ, 12: +0.35σ, 14: +1.18σ, 16: +0.62σ, 18: +0.24σ, 20: -0.09σ, 22: +0.06σ, 24: -0.65σ`); **odd** widths jumped (`k=17: +3.24σ, 19: +2.76σ, 21: +4.41σ, 23: +1.51σ`).
- **Deep `4,800×60,000` (`288M` evals/width!) vs 3-seed deep null control (`top_n = 64` Stage-2 Polybius SA):**

| Width `k` | `REAL topIC` | `NULL` (`3` seeds) | `diff` | `Z` | Stage-2 `bestQG` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `17` (odd) | `0.0649` | `0.0641 ± 0.0025` `[0.0609, 0.0645, 0.0670]` | `+0.0008` | `+0.31σ` | `-5.9224` |
| **`19` (odd)** | **`0.0739`** | `0.0687 ± 0.0009` `[0.0678, 0.0684, 0.0699]` | **`+0.0052`** | **`+5.89σ`** | `-5.8057` |
| **`21` (odd)** | **`0.0775`** | `0.0748 ± 0.0005` `[0.0746, 0.0744, 0.0754]` | **`+0.0027`** | **`+5.40σ`** | `-5.8714` |
| **`23` (odd)** | **`0.0822`** | `0.0748 ± 0.0014` `[0.0735, 0.0743, 0.0767]` | **`+0.0074`** | **`+5.42σ`** | `-5.7187` |

- **Scientific conclusion:** The top candidates at `k=19, 21, 23` concentrate **`AG`/`GA` (`39–43` / `191` pairs, `20–22%`!)**, strongly matching an **odd-width `1918-03-13` key (`w=19` or `21`, historically `Mar 29 / Apr 5 / May 28 = 19`)** — **yet** `Stage 2` yielded no coherent German (`bestQG = -5.72..-5.92` vs `-4.83`). With only `4` intercepts (`191` pairs vs `Mar 29`'s `47`), breaking `1918-03-13` cleanly requires either **additional `13 Mar 1918` traffic** or a **specialized odd-width Lasry pair-consistency solver / crib**.

---

## Reproducibility & Deliverables
- `HUNT12B_REPORT.md` & `hunt12b_results.json` (`10`-file SHA-256 manifest)
- `adfgx_solver.cpp` & `adfgx_qg.cpp` (24-core WSL2 `g++ -O3 -march=native -pthread`)
- `run_adfgx1.sh`, `run_adfgx_null.sh`, `run_adfgx_deep.sh`, `run_adfgx_qg.sh` + corresponding `*_out.txt` logs
- `verify_hunt12b.py` (exit `0`)
