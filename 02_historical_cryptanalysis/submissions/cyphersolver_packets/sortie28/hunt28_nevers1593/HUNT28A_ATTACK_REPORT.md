# Hunt 28A — `Cat #3995` Structural Forensics & GPU Homophonic Attack (`BnF fr. 4687, fol. 89r`, 1593)

**Date:** `2026-12-21`  
**Target:** Unsolved Catalogue `#3995` — Vincenzo Badalocchio / Tommaso Bozio → Ludovico Gonzaga, Duke of Nevers (`Paris, BnF, ms. francais 4687, fol. 89r`; Gallica `btv1b90075058`, view `f97`)  
**Gate-1 Status:** **`CONFIRMED_UNSOLVED`** (`#1360` marks `3995` unvetted; `docs/solve/3995.html` and `badalocchio-1593.html` confirm no published reading anywhere)  
**Verdict:** **`TRAFFIC_CARD_ONLY`** — **NO `BREAK`** (exhaustive sibling-key checks + **`12,484,608,000`** RX 5700 XT GPU evaluations rule out simple 1-char-per-token homophonic substitution and known sibling keys; **3 statistically ironclad structural laws discovered** alongside a 4K-verified `N = 300` transcription!)

---

## 1. Master-Scan Transcription Summary (`bozio_nevers_1593_f89r_4k_verified.json`)

- **Local master scans (SHA-256 verified, not redistributed publicly):**
  - `f96_4k.jpg` (`fol. 87v` covering letter p.2, *"Di Roma alli 20 di feb.o 1593 ... Tomaso Bozzi"*): `b366abcf57aec61fd037886f4233a44da996ea7732b0800e1f893380110dd580`
  - `f97_4k.jpg` (`fol. 88v` endorsement *"Tomaso Bozio 1593 / De il p.o Maggio"* + **`fol. 89r` cipher**): `b8b05f3839b8ab7aca7550440bbeb89a41f88e456e21e56c7fb34f16617c2703`
  - `f98_4k.jpg` (`fol. 89v` blank + separate May 1593 `fol. 90r`): `d02e90c675240f8c5a795d9fb41b9d20a2af4e3f31d8bd70580c9a7a24280eaf`
- **Token counts:** **`N = 300`** atomic tokens (`uncertain = 2`, down from `14` on the browser screenshot; all 7 right-margin endings restored), **`S = 110`** atomic clean (`70` base-no-diacritic, `76` caret-distinct), `IC_atomic = 0.01530`, `IC_base_no_diac = 0.02234`, `IC_caret_distinct = 0.01911`.
- **Cleartext prose correction:** Line 4 right edge after `C2` reads **`, e presto se ne vuole andare à casa`** (not `, e anche`).
- **Four cipher blocks (`C1–C4`) share one key:** `60/62` (`96.8%`) of base tokens in the embedded blocks appear in `C1` (`C2`: `16/18`, `C3`: `11/11`, `C4`: `33/33`).

---

## 2. Three Proven Structural Laws of `BnF fr. 4687, fol. 89r`

### Law 1 — Disjoint `CAP`-Prefixed Register (`G = 85.75, 0/5,000, p < 0.0002`)
- Of `50` capital/long-`s` tokens (`s:20, B:9, G:5, ss:4, A:4, D:3, R:2, L:2, M:1`), **`48/50` (`96.0%`)** immediately precede a digit or `g` (lone exceptions: `s ss 29` and `L y_vec`). Adjacent `CAP–CAP` occurs only **`1×`** (`exp = 8.31`, **`p = 0.0005`**).
- The **`36` two-digit numbers following `CAP`** (mean **`34.8`**) occupy a statistically disjoint register from the **`120` standalone two-digit numbers** (mean **`27.7`**): **`G = 85.75`, `0/5,000` permutations (`p < 0.0002`)**.
  - **`AFTER-CAP` only (`5` codes):** `25, 26 (4×: B 26×2, R 26×2), 29 (2×: B 29, ss 29), 64 (A 64), 65 (A 65)`.
  - **`AFTER-CAP` heavy:** `31` (`6×` after `CAP` vs `1×` standalone), `53` (`2:1`), `52` (`4:4`).
  - **`STANDALONE` only (`21` codes):** `00, 10, 12, 14, 19, 21, 22, 23, 24, 27, 28, 36, 37, 39, 40, 41, 42, 44, 45, 47, 49`.
- **Diacritic segregation:** **`67/68` (`98.5%`)** numeric diacritics sit on **standalone** numbers; only **`1`** (`D 34^`) follows a `CAP`.

### Law 2 — Even-Parity Circumflex (`^`) & Double-Digit Law
- **ALL `31/31` (`100.0%`)** circumflex-`^` numeric tokens end in an **EVEN** digit (`0^:7, 2^:11, 4^:5, 6^:4, 00^:3, 34^:1`; **zero** on `1, 3, 5, 7, 8, 9`):
  - vs fair coin (`p = 0.5`): **`p = 4.66 × 10^-10`**.
  - vs plain digits' own even skew (`92E / 57O = 61.7%` even): **exact Fisher `p = 1.851 × 10^-6`**.
  - Single-digit `^` (`27E / 0O`) vs single-digit plain (`15E / 7O`): **exact Fisher `p = 1.985 × 10^-3`**.
- **ALL `11/11` (`100.0%`)** repeated double-digit tokens (`00:6, 22:2, 44:3`) are **EVEN** (`11, 33, 55, 77 = 0`; **`p = 4.88 × 10^-4`**).
- **ALL `4/4` (`100.0%`)** `+`-marked digits (`0+, 4+, 4+, 50+`) are **EVEN**.
- Visual re-verification on `crops_4k/z_L1_L4_left.png` confirms the `^`, `=`, `#`, `*`, and superscripts `2, 3, 4, 5, 7` are crisp ink strokes on 1593 paper, not scan artifacts.

### Law 3 — Non-Random Multi-Token Motifs Under Class-Preserving Permutation (`5,000 MC`)
Locking every token's structural class (`CAP, ACAP, CAR, NUM, OTH`) in place (`caret_distinct`, `N = 300, S = 76`):
- **Repeated bigrams:** **`32`** vs **`19.11 ± 3.55`** (`z = +3.63`, **`p = 0.0004`**).
- **Repeated trigrams:** **`6`** vs **`0.72 ± 0.86`** (`z = +6.14`, **`p < 0.0002`**).
- **Key anchored motifs:** `s 43 s 31` (`C1_L1` & final 4 tokens of `C1_L7` immediately before *"di modo che se questo è vero siamo sicuri"*), `31 R 26 s` (`C1_L3` & `C1_L4`), `43 B 26` (`C1_L6` & `C2`), `G 52` (`2×`), `B 32` (`2×`), `A 3` (`2×`), `s g` (`3×`), `16 23` (`2×`), `36 00^` (`2×`), `20 2^` (`2×`).

---

## 3. Sibling-Key Audit (All Known Keys Ruled Out)

| Key / System | Result |
|---|---|
| `badalocchio-1593` (`BnF fr. 4700, ff. 85r/65r/80r`) | **RULED OUT** — digits `3–9` + `1xy/2xy` word tables |
| `nevers-1593` minute (`BnF fr. 4700, f. 72r`) | **RULED OUT** — same digit `3–9` prefix-free code |
| `nevers1593` key #46 (`BnF fr. 3995, f. 87`) | **RULED OUT** — French 2-digit `12–97` homophonic/barred series |
| `gonzaga-1590` (`BnF fr. 3979, ff. 92–93`) | **RULED OUT** — all `100` shifts `(x+k)%100`, `rev(x)`, and `99-x` yield gibberish |

---

## 4. RX 5700 XT GPU Homophonic Shootout & Null-Control Discipline

- **Hardware:** `AMD Radeon RX 5700 XT` (Vulkan), parity `4.77e-7`, `max_single_dispatch_chunk_ms = 161.0 ms` (`<= 500 ms`), total **`12,484,608,000` GPU evals** (`_null_cal_raw.json`, `shootout_4k_raw.json`, `_cp_null_raw.json`, `_cons10_raw.json`).
- **Critical engineering bug caught:** `homophonic_forge`'s `main.rs:471` comparator mixes numeric and alpha strings (`"0^" < "10" < "2" < "0^"`), triggering Rust's strict total-order panic; worked around cleanly via order-preserving integer remapping (zero modification to archived Sortie 25B source).

### 4a. Multi-View Shootout (`emi_24`, `HOM_STRICT`: Real vs 3× Unconstrained Shuffles)
| View | N | S | Real QG | Shuf Mean ± SD | ΔQG | Z (unconstr.) | KL | Real AutoNull |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `base_no_diac` | 300 | 70 | -4.0768 | -4.1470 ± 0.0267 | +0.0702 | +2.63 | 0.032 | -4.0473 |
| `base_nd_Bss` | 300 | 69 | -4.1087 | -4.1550 ± 0.0144 | +0.0463 | +3.23 | 0.036 | -4.0633 |
| **`caret_distinct`** | **300** | **76** | **-4.0484** | **-4.1260 ± 0.0073** | **+0.0776** | **+10.69** | **0.023** | **-3.9755** |
| `base_nd_drop_caret` | 269 | 70 | -4.0114 | -4.0697 ± 0.0381 | +0.0583 | +1.53 | 0.034 | -3.9408 |
| `merged_prefix_nd` | 256 | 91 | -3.8993 | -3.9633 ± 0.0578 | +0.0640 | +1.11 | 0.031 | -3.8348 |
| `merged_prefix_nd_Bss` | 256 | 90 | -3.9161 | -3.9514 ± 0.0390 | +0.0353 | +0.90 | 0.038 | -3.8364 |
| `pairs_cap_reset` | 199 | 61 | -3.9559 | -3.9820 ± 0.0461 | +0.0261 | +0.57 | 0.045 | -3.9155 |
| `atomic_raw` | 300 | 110 | -3.8996 | -3.9326 ± 0.0199 | +0.0331 | +1.66 | 0.025 | -3.8333 |
| `C1_base_no_diac` | 238 | 68 | -4.0104 | -4.0438 ± 0.0568 | +0.0334 | +0.59 | 0.033 | -3.9585 |
| `C1_caret_distinct` | 238 | 73 | -3.9865 | -4.0380 ± 0.0211 | +0.0514 | +2.44 | 0.024 | -3.9143 |

### 4b. Language Shootout (`base_no_diac`, `HOM_STRICT`: Real vs Shuffles)
| Language | Real QG | Shuf Mean | ΔQG | KL |
|---|---:|---:|---:|---:|
| `emi_24` (Early-Mod. Italian) | -4.0768 | -4.1470 | +0.0702 | 0.032 |
| `it_26` (Italian) | -4.1210 | -4.1641 | +0.0432 | 0.051 |
| `la_24` (Latin) | -4.0181 | -4.0211 | +0.0030 | 0.043 |
| `emf_24` (Early-Mod. French) | -3.8626 | -3.8593 | -0.0033 | 0.064 |
| `ems_26` (Early-Mod. Spanish) | -4.1037 | -4.2103 | +0.1066 | 0.070 |
| `eme_24` (Early-Mod. English) | -4.2265 | -4.1891 | -0.0373 | 0.057 |

### 4c. Why We Reject a False `BREAK`: Class-Preserving Control + 10-Restart Consensus
Because `CAP` strictly precedes numbers (`adj CAP–CAP = 1`, `p = 0.0005`), a homophonic solver exploits that CV-like alternation by assigning vowels `{A, E, O}` to `CAP` tokens — inflating `ΔQG` against unconstrained shuffles in **both** Italian (`+0.0702`) and Spanish (`+0.1066`).
- **Class-preserving control (`CP_REAL` + `CONS_R0..R9`, `n = 11` vs `CP_SHUF0..4`, `n = 5`):**
  - `REAL` mean = **`-4.0462 ± 0.0252`** (`max = -4.0041`) vs `CP_SHUF` mean = **`-4.0648 ± 0.0120`** → **`Welch t = +2.00` (`ΔQG = +0.0186`)**.
  - **10-restart pairwise key agreement:** **`687/3,420` (`20.1%`)** across all 76 symbols; **manual inspection of every full plaintext confirms zero coherent 1593 Italian prose**.
  - **Conclusion:** `fol. 89r` is **NOT** a simple 1-char-per-token homophonic cipher; its disjoint `CAP`-prefixed register (`G = 85.75`), strict even-parity `^` mark (`31E / 0O`, Fisher `p = 1.85 × 10^-6`), and multi-token motifs (`tg_rep z = +6.14`) indicate a **multi-tier prefixed nomenclator / syllabary** requiring either a second witness (`f. 89r bis` cited by Cassiani 2014) or a dedicated 2-tier syllabary/nomenclator solver with cribs from the Rome–Nevers correspondence.

## 5. Recommended Next Archival Lead
- Locate the second copy **`fol. 89r bis`** cited by Cassiani (2014) to verify the remaining `2` `?` tokens and check whether any marginal gloss or longer cipher paragraph exists in **BnF fr. 4687 / 4700 / 3985** or Mantua/Rome correspondence from Feb–May 1593 (Tarugi, Bordini, Badalocchio).
