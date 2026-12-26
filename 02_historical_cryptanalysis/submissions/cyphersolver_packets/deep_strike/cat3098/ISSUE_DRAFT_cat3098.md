# Research Note: Reproducible 16-Variant Negative Test & Distributional Proof for Catalogue #3098, #3097 (Answering #915) and Linked Sibling #3311

**Catalogue entries:** #3098 (`SHD 1K686, March 4, 1915, HU v HR, 1045`, 43 letters), #3097 (`SHD 1K686, March 4, 1915, HU v HR, 1040`, 38 letters), and newly linked sibling #3311 (`SHD 1K686, March 6, 1915, HU v HR, 0940`, 39 letters).
**Follow-up to:** Closed issue #915 (30 Nov 2026 review note requesting a short reproducible `research/` record of the 16 variants and script for #3098/#3097).
**Attribution:** Google Gemini (via Google Antigravity)
**Status:** Negative & structural research note (**not** a decipherment; all three messages remain undeciphered and are well under the 300-letter measurable floor).

---

## 1. Summary of Findings

1. **Explicit 16-variant record (`V01`–`V16`) with positive controls:** We place on record a self-contained verifier (`verify_cat3098.py`, stdlib-only, exits `0`) testing the 18-column day key of the French worksheet (`MAR04_18 = [3, 8, 2, 4, 9, 14, 13, 7, 10, 6, 15, 1, 16, 17, 11, 5, 18, 12]`) across all 16 standard transposition variants (`1T`/`2T` with 3 intermediate end-nulls × `std`/`inv_perm` key order × `down`/`up` column fill × `row`/`row_rl` read order, followed by `-ABC(0,1,2)`). Both contemporary SHD 1K686 controls pass cleanly (`DO v BF 1615` 1T ABC via `V01`; `BF v DO 1035` 2T Übchi+ABC+`XYZ` via `V09`), while #3098, #3097, and #3311 all score below the best of 200 random 18-column keys (and ~8 nats/trigram worse than German).
2. **Transposition-independent rejection of standard German `ABC(0,1,2)`:** Regardless of the transposition key or variant, the ciphertext letter frequencies of #3098 (`43L`) and #3097 (`38L`) decisively reject both textbook German `ABC(0,1,2)` and an empirical **558-letter SHD 1K686 Feb–Mar 1915 ABC sibling corpus** (7 solved contemporary ABC messages, which already reflect real `X` word-separator inflation). Neither a wrong transposition key nor a minor copy error can explain the failure of `MAR04_18`.
3. **Cross-catalogue link to #3311 (`1915-03-06`, `HU v HR 0940`):** Catalogue #3311 (`shd-1k686-134-19150306-hu-v-hr-0940-unidentified`, 39 letters, intercepted at the Eiffel Tower `FL`) is filed under *Unidentified German Codes*, yet shares the exact same station link (`HR -> HU`), morning dispatch window, ~38–43 letter length, complete absence of `J`, `S`, and `T` (`S+T = 0`), elevated `X+Y+Z` (`12.8%`), high unigram cosine with #3097 (`cos = 0.775`), and shared trigram `AZM`. Pooling all three `HU v HR` messages (120 letters across three independent French intercept stations: Toul, Verdun, Eiffel Tower) yields `S+T = 0` (`p = 2.75e-07` vs empirical 558-letter ABC; `p = 4.51e-05` even vs uniform 25-letter random) and `XYZ = 16/120 = 13.3%` (`p = 0.0034` vs empirical ABC).

---

## 2. Positive Controls & 16-Variant Negative Results

Scored with a standalone 25-letter (`I=J`) German trigram log-probability model (top 2,500 trigrams = `98.3%` mass from `lang/lexicons/de.json.gz`, floor `-22.027`; 200 random 18-column keys, seed `20261226`):

| Message | Len | Best Variant on `MAR04_18` | `MAR04_18` Score | 200-Random Best (Median) | Rank `p` | Status |
|---|---:|---|---:|---:|---:|---|
| `DO v BF 1615` (pos. ctrl 1T) | 134 | `V01` (`1T std down row`) | **-9.862** | — | — | **PASS** (`RAPPORTFEBRUARUND...`) |
| `BF v DO 1035` (pos. ctrl 2T+`XYZ`) | 64 | `V09` (`2T std down row ne3`) | **-10.227** | — | — | **PASS** (`BITTEMITTEILULGVON...`) |
| **#3098 (`1045`)** | 43 | `V16` (`2T inv up row_rl ne3`) | `-18.196` | `-16.117` (`-18.282`) | `0.425` | **NEGATIVE** |
| **#3097 (`1040`)** | 38 | `V05` (`1T inv down row ne0`) | `-18.293` | `-14.691` (`-17.988`) | `0.670` | **NEGATIVE** |
| **#3311 (`0940`)** | 39 | `V12` (`2T std up row_rl ne3`) | `-18.121` | `-16.990` (`-18.922`) | `0.135` | **NEGATIVE** |

All 16 individual variant scores (`V01`–`V16`) and outputs for each target are recorded in `cat3098_verified.json` and reproduced by `verify_cat3098.py`. Extended deterministic sweeps (all 18 cyclic rotations of `MAR04_18`, ABC offsets `0–2`, shifted/reversed ABC `(k, k±1, k±2)`, alternate March keys `MAR04_10_ZB` and `MAR20_19`, Caesar/Atbash/Affine mod 25 & 26, 1-char Autokey, plus exploratory Vigenère `p=2..9`, exhaustive 3-letter Vigenère, monoalphabetic SA, and multi-language lexicon checks) are likewise negative. Playfair and 2-letter `Befehlstafel` are structurally excluded (odd lengths 43 and 39; even-index doubled digrams `NN`, `XX`, `PP` in #3098), as are fractionation ciphers (23 distinct letters) and plain-language European swaps (`S+T = 0` gives `p <= 3.1e-05` on 120L across German, French, English, Italian, Latin, Polish, and transliterated Russian).

---

## 3. Transposition-Independent Unigram Rejection (10,000 Monte Carlo Trials)

| Null Model | Slice | `n` | `chi2` (`p_MC`) | `cos` (`p_MC`) | `XYZ` (`p_MC`) | `S+T` (`p_exact`) |
|---|---|---:|---:|---:|---:|---:|
| **Textbook `GER_ABC`** (`S+T=11.60%`, `XYZ=2.03%`) | #3098 + #3097 (Mar 4) | 81 | `112.5` (`0.0000`) | `0.739` (`0.0000`) | `11/81 = 13.6%` (`0.0000`) | `0` (`4.60e-05`) |
| **Empirical `EMP_558`** (7 SHD 1K686 ABC siblings; `S+T=11.83%`, `XYZ=6.27%`) | #3098 + #3097 (Mar 4) | 81 | `103.0` (`0.0000`) | `0.695` (`0.0000`) | `11/81 = 13.6%` (`0.0111`) | `0` (`3.73e-05`) |
| **Empirical `EMP_756`** (9 SHD 1K686 ABC siblings; `S+T=11.77%`, `XYZ=5.82%`) | #3098 + #3097 (Mar 4) | 81 | `102.7` (`0.0000`) | `0.691` (`0.0000`) | `11/81 = 13.6%` (`0.0069`) | `0` (`3.93e-05`) |
| **Textbook `GER_ABC`** | #3098 + #3097 + #3311 | 120 | `176.1` (`0.0000`) | `0.710` (`0.0000`) | `16/120 = 13.3%` (`0.0000`) | `0` (`3.75e-07`) |
| **Empirical `EMP_558`** | #3098 + #3097 + #3311 | 120 | `190.2` (`0.0000`) | `0.662` (`0.0000`) | `16/120 = 13.3%` (`0.0034`) | `0` (`2.75e-07`) |
| **Uniform 25-letter** (`S+T=8.00%`, `XYZ=12.00%`) | #3098 + #3097 + #3311 | 120 | `64.6` (`0.0000`) | `0.806` (`0.0000`) | `16/120 = 13.3%` (`0.3636`) | `0` (`4.51e-05`) |

---

## 4. Suggested Catalogue Updates & Verification

- **#3098 & #3097:** Record the explicit 16-variant (`V01`–`V16`) negative test against `MAR04_18` with positive controls, and note that unigram frequencies reject standard German `ABC(0,1,2)` independently of transposition (`p < 0.0001` vs both textbook German and empirical 558-letter SHD 1K686 ABC siblings; `S+T = 0`, `XYZ = 13.6%`).
- **#3311 (`1915-03-06`, `HU v HR 0940`):** Cross-link with #3097 and #3098 as the same 4–6 March 1915 `HR -> HU` non-ABC / modified-substitution traffic cluster (`J=0, S=0, T=0` across all 120 letters from three independent intercept stations; `cos(#3097, #3311) = 0.775`; shared trigram `AZM`).

### Attached Files
- `verify_cat3098.py` — standalone read-only verifier (Python 3 stdlib, no network/external files, exits `0`)
- `cat3098_verified.json` — machine-readable verification output (checked for exact parity by `verify_cat3098.py`)
- `REPORT_cat3098.md` — full technical report
- `LICENSE` — scoped MIT license for the code and analysis
