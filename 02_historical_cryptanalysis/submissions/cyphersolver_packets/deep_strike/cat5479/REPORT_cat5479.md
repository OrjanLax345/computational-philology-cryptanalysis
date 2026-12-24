# Catalogue #5479 — Slovak Diplomatic Cipher Telegram 12/1944 (HCPortal 363)

**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (`LICENSE`)  
**Archive:** Slovenský národný archív, Bratislava, Ministerstvo zahraničných vecí, box 42, telegram 12/1944; HCPortal 363  
**Verdict:** `TRAFFIC_CARD_ONLY` (Deep Cryptanalytic Audit — Unprecedented `5.16σ` Zero-Drift Period-4 Structural Law Identified)

---

## 1. Executive Summary

Independent full-resolution (`3024×4032`) verification and multi-stage cryptanalysis were performed on Slovak diplomatic telegram `12/1944` (`1317 BOROVETZ 331 85 24 1330 =`, `8003/331`, `VOJNAR 0840`, header `13400`, signed `=GALVANEK 12`, addressed `= ZAHRANICIE BRATISLAVA =`, with an attached `25. III. 1944` service notice referencing telegram `333`: *"Došla nasledujúca oprava: Ayhaw Bobula zahranicie Bratislava, repetons Bobula."*).

No coherent plaintext or key was recovered, **but this deep-dive establishes four concrete, reproducible findings that fundamentally revise prior understanding of HCPortal 363:**

1. **Ink-Verified Transcription Corrections (`cat5479_hcsolve_diffs.tsv`):** Corrected **21 groups / 26 characters** against native `3024×4032` horizontal strips relative to the prior unresolved `hcsolve` working transcription (`ciphers/hcp-363`), including `g03` **`SGTYP`** (not `SGTYR` — the diagonal leg is the clerk's pencil X crossing it out; handwritten `395` in the top-right box confirms `400 − 5 = 395`), `KSBLY`, `CAAUM`, `SNYMI`, `ARUEZ`, `EAIMA`, `JUZMV`, `MDINN`, `EVEPV`, `KNPUT`, `IYEIO`, `OVVVK`, `AYPAZ`, `RYRER`, `EZZEI`, `AZODK`, `UIDAD`, `NZCOS`, `V8EME`, `FAVLO`, and `IDEAO`.
2. **European Baudot/ITA2 `FIGS`-Shift Decoding:** All four clerk-boxed digits decode deterministically under ITA2 (`FIGS+R = 4`, `FIGS+I = 8`): `P4AV4 → PRAVR`, `4ATXS → RATXS`, and `V8EME → VIEME`. After removing `g03 = SGTYP` (which contains the **sole `G`** in all 400 characters), **`G = 0`, `Q = 0`, and `W = 0`** across the entire 395-character body (`IC = 0.05869`, `AEIOUY = 41.52%`, `cosine = 0.9455` vs `polyak80263` Slovak plaintext).
3. **Discovery of a `5.16σ` Zero-Drift Period-4 Structural Law Unique to `cat5479`:**
   - On the cleaned 395-character body (`g395`), the letter-vs-position-mod-4 mutual-information statistic reaches **`G = 125.27` (`df = 66`, `z = +5.16`, asymptotic `p = 1.49 × 10⁻⁵`, Monte Carlo `p < 0.0002`, `0 / 5,000` random shuffles)**.
   - All conditional harmonics (`p = 8, 12, 16, 20, 24, 28, 32`) are null (`z ≤ +1.34`), proving the fundamental period is **strictly `4`**.
   - Vowel fractions across `mod 4` cosets are **`[49.49%, 26.26%, 51.52%, 38.78%]`** (`vow_chi2(p=2) = 13.20`, `df = 1`, `p = 2.80 × 10⁻⁴`, `|Z| = 3.63`; `vow_chi2(p=4) = 16.46`, `df = 3`, `p = 9.13 × 10⁻⁴`, Monte Carlo `p = 0.0008`).
   - **All 6 occurrences of `H`** (`positions 5, 9, 181, 217, 265, 297`) fall exclusively at **`index ≡ 1 (mod 4)`** (`[0, 6, 0, 0]`, `χ² = 18.00`); similarly `I = [15, 4, 3, 2]` (`χ² = 18.33`), `E = [9, 3, 15, 7]` (`χ² = 8.82`), `U = [4, 2, 8, 1]` (`χ² = 7.67`), `R = [2, 10, 6, 3]` (`χ² = 7.38`), and `A = [10, 9, 13, 18]`.
   - **Zero Phase Drift & `837:1` Confirmation of `g03 = SGTYP` Removal:** All **15 / 15** consecutive 40-character windows (`0..40` through `350..390`) lock to `shift = 0`, confirming zero dropped or inserted characters across `g41` (`NVDSA`), `g51` (`UIDAD*`), and `g63` (`DEAPY` with handwritten ink `Y`). Furthermore, the 10-letter prefix before `g03` (`UTAMVHTSOH`) aligns with the 385-letter tail **only when `g03 = SGTYP` is removed** (`LL = -29.330` vs `-36.060` when kept; **Bayes factor `837:1`**).
4. **Architectural Constraint / Elimination of Pure `R` Transposition of Stationary Prose:**
   - Across **7 sibling Slovak MZV Cipher `R` telegrams** (`polyak80263`, `80264`, `80267`, `80268`, `HCP 357` Sofia/Tscham Koria 15 Mar 1944, `HCP 262` Sofia May 1943, `HCP 453` Galvánek Nov 1944), none exhibits any `mod-4` anomaly (`zG4 ∈ [-1.29, +1.34]`, flat coset vowel ratios).
   - By stationarity, **no fixed key-independent transposition (`1×`, `2×`, or `3×` Cipher `R`) of ordinary Slovak prose can generate a `5.16σ` global `mod-4` letter-frequency asymmetry.**
   - Simultaneously, every individual `mod-4` coset (`c0..c3`, lengths `98–99`, `IC = 0.0653, 0.0534, 0.0676, 0.0732`) retains **Caesar shift `0`** as its maximum-cosine alignment against unshifted Slovak (`raw_cos = 0.9056, 0.8557, 0.9004, 0.8798`), ruling out standard Vigenère/Beaufort/Kryha polyalphabetic shifts.

---

## 2. Period-4 Coset Profile & Sibling Comparison

| Stream | Len | IC | `p=4` Mean IC | `G(p=4)` `z` | Vowel Ratio `mod 4` (`c0, c1, c2, c3`) |
|---|---:|---:|---:|---:|---|
| **`cat5479` (`g395`, ITA2 fixed)** | **395** | **0.05869** | **0.06489** | **`+5.16`** | **`[0.495, 0.263, 0.515, 0.388]`** |
| `polyak80263` (Bern, Sep 1944, `R`) | 435 | 0.06130 | 0.06110 | null | `[0.404, 0.394, 0.376, 0.370]` |
| `polyak80264` (Bern, Sep 1944, `R`) | 265 | 0.06540 | 0.06130 | null | `[0.403, 0.455, 0.379, 0.455]` |
| `polyak80267` (Stockholm, Sep 1944, `R`) | 455 | 0.06050 | 0.06200 | null | `[0.351, 0.465, 0.386, 0.398]` |
| `polyak80268` (Stockholm, Sep 1944, `R`) | 280 | 0.06090 | 0.06190 | null | `[0.443, 0.386, 0.429, 0.357]` |
| `HCP 357` (Sofia/Borovetz, 15 Mar 1944, `685`) | 80 | 0.06234 | 0.05660 | `+0.47` | `[0.350, 0.450, 0.450, 0.350]` |
| `HCP 262` (Sofia, May 1943, `6105`) | 105 | 0.05680 | 0.04930 | `-0.48` | `[0.440, 0.310, 0.460, 0.420]` |
| `HCP 453` (Galvánek, Nov 1944, `4105`) | 100 | 0.05540 | 0.05170 | `+0.24` | `[0.360, 0.480, 0.280, 0.400]` |

---

## 3. Calibrated Cryptanalytic Attacks Executed (All Positive Controls Verified)

All C++17 OpenMP (`-O3 -fopenmp`, 24 threads) searches were run on the **cleaned ITA2-fixed transcription** using an independent Universal Dependencies Slovak-SNK (`8,088` sentences) + diplomatic trigram/quadgram LM (held-out `polyak80263[:395]` plaintext baseline: combo **`-9.7571`**, quadgram **`-10.2787`** vs raw `g395` **`-14.2268`**):

| Attack Family | Scope Tested | Positive Control Result | Best Target Score | Outcome |
|---|---|---|---|---|
| Known Slovak MZV `R` keys | `polyak80263`, `80264/80226`, `80267`, `80268`, + HistoCrypt 2020 Fig. 5 (`21/19/20`), all alignments (`n`, `n±1`) & 6 stage orders, `g395/g400/rev` | Fig. 5 exact round-trip verified | `< -8.3` trigram (vs PT `-6.6`) | Null |
| Single irregular columnar | `w = 2..30` (`g395`, `g400`, fwd/rev) + all 80 single-group omissions × `w = 16..22` | `w=16, 19, 22` **100% exact** (`-9.7571`); `w=25` near-exact (`-10.2155`) | `-11.8303` (`w=28`) / `-12.0573` (omissions) | Eliminated |
| Single-key transposition variants | `enc_col`, serpentine (`serp0/1`), `same_key_2x`, `same_key_3x`, `rot_key_3x`, disrupted/triangular (`w = 6..25`) | Single controls exact | `-12.0045` to `-13.0422` | Null |
| Exact complete-rect double columnar | `20×20`, `16×25`, `25×16` on `g400` (fwd/rev) | `20×20` **`k1_match = 1`**, `-9.6857` | `-11.7909` to `-12.1649` | Eliminated |
| Classical / block / route | `5!` & `4!` intra-block perms, Caesar, railfence (`2..40`), stride (`2..80`), Vig/Beau (`p=1..12`) | Deterministic | `-13.8281` to `-14.2268` | Eliminated |
| 2-stream interleaved columnar | `even` (`198`), `odd` (`197`), `even+odd` (`395`), `w = 2..22` | Calibrated `dec_col` | `-11.6262` to `-12.1531` | Null |
| Fractionated / digraph (`5×5`, no `Q`) | Bifid (`p = 4, 5, 6, 7, 8, 9, 10, 12, 16, 20, 395`) & Four-Square | `Bifid(p=7)` **100% exact** (`-9.7571`) | `-11.8447` (4-Sq) / `-12.2807` (Bifid) | Eliminated |
| Compound `Sub_P(Trans_w)` | `P = 2, 4` × `w = 4..16` joint SA | `Sub_4(Trans w=8)` `-11.0968` | `-10.8814` (incoherent) | Null |
| Multi-language `P = 1, 2, 4` MASC | Slovak, German, French, Czech, Bulgarian-Latin (`g395` fwd/rev) | Slovak `P=4` cracked readable (`-10.1127`) | `-10.8883` (SK) / `-11.03` to `-12.68` (DE/FR/CS/BG) | Eliminated |

---

## 4. Historical Context & Remaining Archival Open Question

Antal, Zajac & Grošek (HistoCrypt 2020, `ecp2020_171_004.pdf`, pp. 21–30) document that Slovak MZV Cipher `R` used random non-keyword numeric permutations (confirmed here across all 15 known rows: mean ascending rank pairs `48.5%`) and numeric headers `<key_no><total_letters>` (`13400` = key `#13`, `400` letters). Three Sofia/Borovetz/Galvánek siblings in the open catalogue (`HCP 262`, `HCP 357` from `Sofia /Tscham Koria/` = Borovetz 9 days earlier, and `HCP 453` from Galvánek in Nov 1944) use keys `#6`, `#6`, and `#4` respectively — none shares key `#13` and none has an online clear draft.

The unresolved paradox — **unshifted Slovak unigram alignment (`raw_cos = 0.86–0.91` at `shift = 0` on all 4 cosets, `G=Q=W=0`) coexisting with a `5.16σ` zero-drift `mod-4` asymmetry (`H = [0, 6, 0, 0]`, `VOW = [49.5%, 26.3%, 51.5%, 38.8%]`)** — indicates either a non-stationary / 4-unit structured plaintext or an undocumented MZV / Sofia-mission superencipherment or variant procedure not covered by standard Cipher `R`. Resolving this requires either an archival key sheet for Sofia/Borovetz key `#13` or a companion March 1944 telegram in Slovenský národný archív (MZV box 42) sharing key `#13` or carrying a clear draft.

---

## 5. Reproducibility & Provenance (SHA-256)

Run `python -B verify_cat5479.py` to check file completeness, deliverable SHA-256 hashes, and deterministic replay (`replay_cat5479.py`, including the `5.16σ` period-4 law, `837:1` `SGTYP` Bayes factor, `15/15` zero-drift windows, and HistoCrypt 2020 Fig. 5 verification).

| Source Witness | Bytes | SHA-256 |
|---|---:|---|
| `hcp_363_orig.jpg` (`3024×4032`) | 1400931 | `99d30a004105aa5a8bccd1a08a0941bc1073f74108260f6642bce3545a76def2` |
| `hcp_363_large.jpg` (`1024 px`) | 316683 | `f9ae872a913aa75dc3e2b27af7d79b8710ec440f49cbd7df8f53e6a0b3f9a848` |
| `hcp_363_SOLUTION.md` | 2360 | `01073bda17e65d32aaa5f74a4b2fe38a4ec4e91b08027a1e6a1625d4762b23dd` |
