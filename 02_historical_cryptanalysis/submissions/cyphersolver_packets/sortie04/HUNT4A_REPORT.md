# Hunt 4A — Structural Cryptanalysis of the Undeciphered 1918 Persian Diplomatic Circuit (`PAAA RZ 201`)

- **Verdict (`TRAFFIC_CARD_ONLY` — `0` plaintext breaks claimed):** Proven to be an **undigitized `25`-letter (no-`W`) `3`-letter trigraphic codebook** transmitted in `15`-letter (`5 × 3`) blocks, with **3 distinct keys/editions** in the June–July 1918 `Etelaolmolk / Husseinkuli` circuit (plus a **4th** in the 1916 Berlin–Bucharest sibling `paaa-rz201-1755-238-persian-berlin-bucharest`). Zero forced or hallucinated plaintexts.
- **Gate 1 live check:** All 5 target pages (`20273-img196`, `20274-img014`, `20274-img132-1`, `20274-img132-2`, `20275-img023`) and 1916 sibling `1755-238` returned live HTTP 200 **`undeciphered`** on `ww1ciphers.com` (`19162/19163/19164` are the unrelated 2-digit Wahid al-Molk monoalphabetic series; `tna-adm223-781-19170519-iranian-vb` is `contemporary decryption`).

---

## 1. Exact Structural Laws Proven Quantitatively

### A. Strictly 25-Letter Alphabet (Missing `W`, `p = 4.66 × 10^-30`)
- **5 June–July 1918 cables:** `W = 0 / 1,257` pure-ciphertext characters (`p = (25/26)^1257 = 3.88 × 10^-22`).
- **1916 sibling (`1755-238`, Berlin–Bucharest):** `W = 0 / 465` (`31` full `15`-char blocks).
- **Combined:** **`W = 0 / 1,722` (`p = 4.66 × 10^-30`)**. Rules out standard 26-letter commercial codebooks (A.B.C. 5th, Bentley, Lieber).

### B. Atomic 3-Letter Trigraphic Units Packed in `15`-Letter (`5 × 3`) Transmission Blocks
- Block-aligned `5 × 3` trigraph IC massively exceeds the product of marginal letter ICs (proving non-independent 3-letter codewords rather than stream/monoalphabetic letters):
  - **`clean3` (`img014 + img132-1 + img023`, `145` trigraphs):** `IC3 = 0.005843` vs `IC0·IC1·IC2 = 0.000139` (**`42.1×`**).
  - **`img196` (`187` trigraphs):** `IC3 = 0.005750` vs `IC0·IC1·IC2 = 0.000124` (**`46.2×`**).
  - **`1755-238` (`155` trigraphs):** `IC3 = 0.003184` vs `IC0·IC1·IC2 = 0.000089` (**`35.6×`**).
- All 6-letter (`2`-trigraph) and longer internal repeats align strictly to `mod 3 == 0` within each `15`-letter block (once `img196`'s `4` telegraph drop/add blocks of lengths `14, 14, 13, 16` are isolated).

### C. Universal `pos 2` Skew (Non-Check-Letter Law)
Every sub-corpus shows an extreme $\chi^2$ spike specifically at the **third letter (`pos 2`)** of each trigraph (`df = 24`; `p < 0.001` threshold = `51.2`), yet with **different top letters** in each cluster:

| Sub-corpus | `n` trigraphs | `pos 0` $\chi^2$ | `pos 1` $\chi^2$ | **`pos 2` $\chi^2$** | Top `pos 2` letters |
|---|---:|---:|---:|---:|---|
| **`S1`: `img014 + img132-1 + img023`** | `145` | `47.9` | `44.5` | **`114.5`** | `D(25), X(15), J(11), R(9), C(8), O(8)` |
| **`S2`: `img196`** | `187` | `47.4` | `37.7` | **`137.2`** | `S(26), K(22), H(19), I(16), F(10), T(9)` |
| **`S3`: `img132-2`** | `58` | `28.2` | `33.4` | **`44.6`** | `L(6), F(6), Z(5), S(5), D(5), B(4)` |
| **`1916`: `1755-238`** | `155` | `34.5` | `30.6` | **`63.2`** | `B(18), C(13), A(11), S(11), U(9), O(9)` |

- **Not a deterministic check letter:** `(pos 0, pos 1)` maps to multiple distinct `pos 2` letters (`10` collisions in `S1`, `19` in `S2`, `3` in `S3`, `12` in `1755-238`). Best linear mod-25 formula `pos2 = a·p0 + b·p1 + c` hits only `22/108` (`20.4%`, constant `D`) on `S1` and `18/137` (`13.1%`) on `S2`.

---

## 2. Proven Circuit Clustering (Hypergeometric Overlap, $M = 25^3 = 15,625$)

Excluding clear signatures (`ETELAOLMOLK`, `HUSSEINKULI`), **3 cables form a rock-solid single-key cluster (`S1`)**, while `img196` (`S2`), `img132-2` (`S3`, **same day and image as `img132-1`!**), and `1755-238` show only noise-level overlap:

| Pair | Unique trigraphs | Shared | Expected | Exact hypergeom `p` | Shared trigraphs / 6-letter phrases |
|---|---:|---:|---:|---:|---|
| **`img014 × img132-1`** | `58 × 35` | **`9`** | `0.13` | **`4.58 × 10^-15`** | `BKY, BVC, MQJ, MVO, RBF, VRX, XSO, YBX, YXN` (**+ 2-trigraph phrases `RBF VRX`, `YXN BKY`**) |
| **`img014 × img023`** | `58 × 32` | **`7`** | `0.12` | **`2.09 × 10^-11`** | `BKY, ISD, LQA, NIB, RZD, UZN, VRX` |
| **`img132-1 × img023`** | `35 × 32` | **`3`** | `0.07` | **`4.88 × 10^-5`** | `BKY, FCH, VRX` |
| `img196 × img014` | `137 × 58` | `2` | `0.51` | `9.19 × 10^-2` | `OZX, ZDJ` (noise) |
| `img196 × img023` | `137 × 32` | `1` | `0.28` | `2.46 × 10^-1` | `FZD` (noise) |
| `img014 × 1755-238` | `58 × 128` | `2` | `0.48` | `8.18 × 10^-2` | `CXZ, RBF` (noise) |
| `img132-2 × img023` | `50 × 32` | `1` | `0.10` | `9.76 × 10^-2` | `NIB` (noise) |
| `img014 × img132-2` | `58 × 50` | `1` | `0.19` | `1.70 × 10^-1` | `NIB` (noise) |
| `img196 × img132-1 / img132-2` | `137 × 35 / 50` | `0 / 0` | `0.31 / 0.44` | `1.00` | none |

---

## 3. Ruled-Out Classical Attacks & Exact Blocker

1. **Monoalphabetic / periodic Vigenère (`p = 1..12`, mod 25 no-`W` vs FR/DE/EN):** Flat correlation `0.0436–0.0572` (plaintext target `~0.066–0.075`). The slight lift at `p = 12` is finite-sample overfitting (`36–46` chars/column).
2. **All `25³ = 15,625` positional trigraph Caesar/Beaufort shifts `(s0, s1, s2)` mod 25** between `S1`, `S2`, `S3`, and `1755-238`: max `7` hits (`exp = 0.95`) across `31,250` shifts per pair — **no additive trigraph shift relates these sub-corpora** (though a per-key **25-letter monoalphabetic substitution** over one shared 3-letter codebook would preserve `pos 2` skew and remains a viable hypothesis to test once more depth is available!).
3. **Exact blocker:** Undigitized 3-letter Persian diplomatic codebook (`S1` has only `145` trigraphs across 3 short cables; `S2` = `187`; `S3` = `58`). Cracking plaintext requires either **(a)** a contemporary Persian codebook/key table (e.g., Iranian Foreign Ministry / PAAA / TNA) or **(b)** `10–20+` additional `S1`/`S2` messages to attempt a monoalphabetic-over-codebook equivalence attack or frequency-aligned rebuild.

## 4. Reproduction Files

- `analyze_persian1918.py`, `deep_persian1918.py`, `test_trigraph_shift_and_sib.py`, `inspect_pos2_mystery.py`, `test_persian_hypothesis.py`, `test_persian_final_attack.py`
- `persian_struct_audit.json`, `hunt4a_stats.json`
- `verify_hunt4a.py` (deterministic verifier — exit `0`)
