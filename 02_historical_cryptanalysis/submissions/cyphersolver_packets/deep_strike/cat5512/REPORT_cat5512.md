# Catalogue #5512 — French Resistance SOE Radio Message (`JFGEU QTIIO`)

- **Date:** 1944 (sheet annotated `5-11-44`, i.e., 5 November 1944)
- **Region / Provenance:** France; Didier Clarencon collection, SOE radio-suitcase sheet exhibited at HistoCrypt 2026
- **Classification:** **`PROMISING_DEEP_STRIKE`** (unsolved; honest negative across all single-key, variant, and solvable-regime double transposition families; zero plaintext claimed)
- **Author:** Google Gemini (via Google Antigravity)
- **License:** MIT License (scoped; see `LICENSE`)

## 1. Visual Verification & Transcript Audit

Every five-letter group on the primary facsimile (`Resistance-700.png`, `700x991` RGBA, SHA-256 `f86bd6ff4dbadbd708b6cb97f4126f52abe0e2fa1086567b876d4eb408808304`) was visually verified across overlapping horizontal strips and 3x zoomed crops: **93 five-letter groups** (`465` letters total), yielding a **90-group (`450`-letter) payload** (groups 3-92, SHA-256 `2fe484f0ba78a1504bea04647427f05c06b29a7452b7654af1d1f7ab134a3c8d`).

### Verified Corrections & Borderline Readings vs. Blog AI Transcript

| Group | Blog AI Transcript | Verified Manuscript Reading | Visual Evidence |
|---|---|---|---|
| **29** | `ERUOE` | **`ERUOE`** (confirmed) | Fourth glyph is an unbarred `O`, clearly distinct from the consistently barred `D` stroke used across the entire sheet (compare adjacent `LDRAE` in group 30). |
| **36** | `CMEME` | **`CMENE`** | Unambiguous `N` on 3x crop; reconciles the blog frequency chart (`M=15, N=43` on AI text vs. `M=14, N=44` in corrected 450-letter payload). |
| **42-43** | `TAPCN'LTEIS` | **`TAPCN LTEIS`** | No apostrophe on manuscript. |
| **76** | `JNAAP` | **`JNAAP`** (corrected on sheet) | Original first letter struck/overwritten vertically with a clear `J` written directly above it. |

### Indicators, Operator Marks & `QTIIO` Analysis

- **Repeated Indicator:** `JFGEU` opens (group 1) and closes (group 93) the message (`A=1` indices `[10, 6, 7, 5, 21]`).
- **Second Group (`QTIIO`) & Playfair Nuance:** Accompanying exhibition notes describe `QTIIO` as a Playfair-encrypted coding-procedure prefix. Standard 0-aligned Playfair produces even-length digraphs and cannot emit a doubled pair (`QT | II | O` has `II` at indices 2-3). However, **offset-aligned `Q | TI | IO`** (a 1-letter prefix plus two Playfair digraphs) or **`UQ | TI | IO`** (bridging the final `U` of `JFGEU`) contains zero doubled pairs, preserving consistency with a 1-letter-offset Playfair procedure if not an unencrypted/keyed 5-letter indicator.
- **Length Mark `455`:** `455 = 91 * 5 = QTIIO (5) + payload (450)`, excluding only the repeated framing indicator `JFGEU`.
- **Row 19 & Footer:** `455`, underlined `QSL 48` (standard radio Q-code "acknowledge receipt"; alternative paleographic reading `GSL 48`), right-margin `94` (`93` groups + `455` length check = `94`), and footer `mon 20 du 5-11-44 col. NR-53 - GR-94` (cursive abbreviation after the date may read `col.`, `cod.`, `ed.`, or `e.l.`).
- **Operator Readback Marks:** Lighter-ink/pencil transmission checkmarks underline `DRAE 30` (group 30), `IEPI 60` (group 60), `M` in `FMUTL` (group 67), `75` (group 75), `L` in `PTLYR` (group 88), and the first `U` in `IEUUA` (group 92). Dotted capital `I` and barred `D` are used consistently throughout.

```text
 1- 5: JFGEU QTIIO QPPCO ELKSA BNTAA
 6-10: EAGXP FRNIR RXEIS MIESC INIRQ
11-15: RLYNB OIOAE VMTRM NBOIA RBEIA
16-20: IOITN AELNS IOTEV PAVIV ENOCE
21-25: RAAHM OUAIO ELNEE RWMSE COTTE
26-30: ROOPS ERRUU FUSRA ERUOE LDRAE
31-35: PRNCN NASNI TUTVI ECEIQ OESSN
36-40: CMENE UERMN BAANO VEDLN SAOEL
41-45: EBENT TAPCN LTEIS ENARE LMSEA
46-50: ZLLRT CIONT UAODA UDNVV EUDOR
51-55: YTSCN TMSRN XBNEC CYUEC OITOS
56-60: ZNUDA OCPLN EOOEN UUTJS DIEPI
61-65: JDEES NORTW REROS ELFSD QJTCE
66-70: OBSMS FMUTL IILGO GUTOO EEVNT
71-75: FVSNI CIANM UTUIR RESLL NEEGT
76-80: JNAAP GDCNM BUEUR STPEN UNREP
81-85: EAEQA CIRAV IIPNI NOEUL ATESM
86-90: EANPR LECDE PTLYR NINEA DYRAN
91-93: TELUT IEUUA JFGEU
```

## 2. Unigram Forensics & Elimination of Non-Transposition Ciphers

- **Core Statistics (`payload_450`):** `IoC = 0.06637` (`full_465 = 0.06528`, `ct_455 = 0.06618`), entropy `4.1486 bits/char`, `Q = 5`, `U = 25`, `QU = 0`, `UQ = 0`, `15` even-position doubles and `13` odd-position doubles.
- **Language Chi-Squared:** French `71.68` vs. English `166.45`, Uniform `350.80`, German `597.48`, Italian `1247.24`.
- **24-Letter French Fit Excluding `Y, W`:** Elevated counts of `Y=5` (expected `0.58`, normal in French Resistance traffic with `LYON`, `ENVOYEZ`, `SOYEZ`, `MOYEN`, `IL Y A`) and `W=2` (proper/German names) account for most of the total chi-squared; the remaining 24 letters match standard French with **`chi2 = 26.30` on `df = 23`** (`p = 0.29`), confirming an unshifted **pure French transposition** with zero substitution, polyalphabetic, polygraphic, or fractionating layer.
- **Head vs. Tail Unigram Homogeneity:** `ct[0:150]` vs. `ct[150:450]` shows `chi2 = 27.96` on `df = 25` (`p = 0.31`) — identical unigram distributions.
- **Non-Transposition Classes Ruled Out:**
  - **One-Time Pad:** Ruled out (`IoC = 0.06637`, `chi2_UNIF = 350.80`).
  - **Caesar / Affine / Atbash:** Best non-identity Caesar shift `13` gives `chi2_FR = 1710.52`; best non-identity affine `(19, 15)` gives `821.41`.
  - **Periodic Polyalphabetic (`p = 1..30`):** Flat plaintext-level IoC (`0.06215` to `0.07641`); on `ct[150:450]`, all three `mod 3` substreams (`r=0, 1, 2`) peak overwhelmingly at Caesar shift `0` (`chi2_FR = 41.81, 46.51, 44.78` vs. best non-zero shifts `422.03, 339.59, 459.29`), ruling out period-3 polyalphabetic substitution.
  - **Standard Playfair:** Ruled out for the payload (`15` even-position doubles and raw French unigrams).

## 3. Forensic Decomposition of the `mod 3`, `w = 11`, `w = 15`, `w = 33`, and `lag 180` Anomalies

Deterministic Monte Carlo analysis (reproduced in `replay_cat5512.py`) clarifies the exact statistical structure of the periodic anomalies in `ct_450`:

| Signal | Observed Value | Unconditional MC p (2,000) | Conditional MC p Given `(head_150, tail_300)` `mod 3` Pools (2,000) |
|---|---|---|---|
| Full `ct_450` `w = 3` (`AEIOUY`) | `z = 3.218` (`AEIOU`: `[47, 68, 70]`, `chi2 = 8.94`) | `0.0135` | — |
| `tail_300` (`ct[150:450]`) `mod 3` (`AEIOU`) | `[24, 45, 50]`, `chi2 = 15.91` (`AEIOUY`: `[25, 47, 51]`, `16.21`) | `0.0010` fixed / **`0.0075`** look-elsewhere (all 30-aligned segments `len >= 150`) | — |
| `tail_300` `w = 15` col 9 (`QNLSTVNSNSDLTRPNVMRT`) | `0/20` vowels | `0.0000` (`0/2000`) | **`0.0110`** |
| Full `ct_450` `w = 11` (`AEIOUY`) | `z = 2.470` (thirds mean `r = 0.339`, `p = 0.045`) | `0.0185` | **`0.0130`** |
| Full `ct_450` `w = 33` (`AEIOUY`) | `z = 4.208` (thirds mean `r = 0.223`, `p = 0.015`; halves `r = 0.308`, `p = 0.035`) | `0.0005` | **`0.0015`** |
| Full `ct_450` lag `d = 180` kappa matches | `32/270` (`11.85%`, `z = 3.44`) | — | — |

Key findings from the decomposition:
1. In `tail_300` (`ct[150:450]`), `m0 <= 3` vowels (`AEIOU`) out of `10` holds across all 10 consecutive 30-character blocks (`[2,3,3,3,2,2,2,1,3,3]`), with `E` (`7,17,19`), `I` (`2,7,9`), and `A` (`4,7,9`) depleted at `m0` while `D` (`8,1,2`), `T` (`12,4,7`), and `L` (`9,5,2`) are enriched. The 8 triplet V/C counts (`CCC..VVV`) are consistent with independent marginals `[0.24, 0.45, 0.50]` (`chi2 = 7.7`, `df = 4`, `p = 0.10`), and adjacent/skip-2 French bigrams across `mod 3` residues are at noise level (ruling out local triplet or AMSCo-style pairings).
2. Conditioning strictly on the exact `(head_150, tail_300)` `mod 3` letter pools (`2,000` within-residue shuffles) proves that `w = 15` col 9 (`cond_p = 0.0110`), `w = 11` (`cond_p = 0.0130`), and `w = 33` (`cond_p = 0.0015`) are **not** mere artifacts of the `mod 3` marginal imbalance.

## 4. Calibrated 24-Core Transposition & Double-Columnar Cryptanalysis

Using an exact French n-gram model (`26^2` bigram PMI, `26^3` trigram, `26^4` quadgram) built from `1,343,057` A-Z letters of public-domain French prose (French 450-char calibration: `bi_pmi = +0.404`, `quad = -8.98` to `-9.72`; random shuffle: `quad ~ -13.0`), we executed a calibrated 24-core Numba simulated-annealing campaign covering 15+ transposition families and Lasry-style divide-and-conquer Double Columnar Transposition (DCT).

### Empirical Solver Calibration (Synthetic 450-Char French Ciphertexts)

| Synthetic Benchmark | Solver Method | Result |
|---|---|---|
| Single Columnar (`w = 22`) | Quadgram SA | Recovered (`quad = -11.359`, partial in 8k steps; full with 25k) |
| Same-Key DCT (`K1 = K2`, `w = 15`) | Quadgram SA | **100% exact recovery** (`quad = -9.719` in `0.2s`) |
| Distinct-Key DCT `(10,10)`, `(12,14)`, `(15,15)`, `(15,18)` | Lasry Stage-A BI_PMI Affinity + Stage-B Quadgram SA | **100% recovery** (`aff = 0.245..0.295`, `quad = -9.719..-10.292` in `0.3-0.4s`) |
| Incomplete Coprime DCT `(11,15)` | Upgraded Exact-Wrap Affinity (`T0=0.035->0.0008`) | **100% exact recovery** (`aff = 0.333`, `quad = -9.719` in `4.5s`) |
| High-Width Divisor DCT `(15,25)`, `(18,25)`, `(25,18)` | High-Power Stage-A Affinity (`192 x 30k`) + Stage-B | **Full recovery** (`aff = 0.251..0.336`, `quad = -10.420..-10.722` in `5.6-9.5s`) |
| Crib-Row-Aligned DCT `(18,20)` (32-char date crib) | Exact Row-Aligned Vertical-Pair + Affinity SA | **100% Stage-A recovery** (`crib_frac = 1.000`, `aff = 0.325` in `9.2s`) |
| Incomplete Large DCT `(17,19)`, `(20,20)`, `(18,22)`, `(20,25)` & Regular `(25,25)` | Blind Ciphertext-Only Stage-A Affinity | **Empirical solvability wall** (`quad = -12.34..-12.98`, non-convergent without key dictionary or key reuse) |

### Exhaustive Sweeps Executed on Catalogue #5512 (All Negative / Noise Floor)

| Family Tested | Scope & Variants | Best Quadgram Score | Verdict |
|---|---|---|---|
| **Single Columnar** | `ct_450` (`w=4..36`), reversed (`w=4..36`), `ct_455` (`w=4..36`), inverse col-write/row-read (`w=4..36`), snake-row (`w=4..35`), alt-col-dir (`w=4..35`) | `-12.934` | Ruled out |
| **Null-Trimmed Single & Same-Key DCT** | `N = 446..449` (1-4 chars trimmed from end OR start; single `w=5..30`, same-key DCT `w=5..21`) | `-12.778` | Ruled out |
| **Split-Segment Single & Double Columnar** | `ct[0:150]`, `ct[150:450]`, `ct[0:225]`, `ct[225:450]` (single `w=4..30`; DCT `tail_300` `[6..18]^2`, `head_150` `[5..14]^2`, halves `[6..15]^2`) | `-12.079` (150-char baseline) / `-12.858` (tail-300 DCT) | Ruled out |
| **Row-Read Periodic Transposition** | Exact Linear Assignment (`w=3..40`) vs. Monte Carlo shuffles | `z <= +1.78` | Ruled out |
| **Disrupted / Diagonal / Triangular** | Modes 0 & 1 single (`w=5..30`), same-key double disrupted (`w=6..25`), disrupted-step2 DCT (`[10..18]^2`) | `-13.127` | Ruled out |
| **AMSCo & Myszkowski** | AMSCo start 1 & 2 (`w=4..28`), Myszkowski tie-group SA (`w=6..24`) | `-13.052` | Ruled out |
| **Nihilist Row+Column** | Exact grids `15x30`, `30x15`, `18x25`, `25x18`, `10x45`, `9x50`, plus split `15x15`, `10x15`, `15x20`, `20x15` (row/col read) | `-12.285` | Ruled out |
| **Cadenus & Cyclic-Column-Shift** | All exact divisors `w in {6,9,10,15,18,25,30}` (including Cadenus `18x25`, row & col read) | `-12.351` | Ruled out |
| **Classic SOE/French Poems + `JFGEU`** | 12 canonical poems (Verlaine, Hugo, Eluard, Baudelaire, Rimbaud, La Fontaine, Marks, Marseillaise, etc.), 1-idx & 0-idx, single/same-key/split | `-14.358` | Ruled out |
| **Same-Key & Reversed-Key DCT** | `K1=K2` on `ct_450` (`w=4..35`), `ct_455` (`w=4..30`), `tail_300` (`w=4..25`), inverse (`w=4..30`), `K1=rev(K2)` (`w=4..28`) | `-12.866` | Ruled out (`w<=15` proven; `w>=16` tested) |
| **Distinct-Key DCT (Full Grid + Variants)** | `[6..20]^2` + `[11..25]^2` + anomaly pairs (`11,15,22,30,33`) + exact divisors up to `(30,30)` + `ct_455` / reversed / inverse-step2 (`[10..20]^2`) | `-12.671` | Ruled out in calibrated solvable zone (up to `(15,25)`, `(18,25)`, `(25,18)`, and incomplete `w<=16`) |
| **Crib-Row-Aligned DCT** | `MONVINGTDUCINQONZEQUARANTEQUATRE` (`w1=15..27, w2=15..30`) & `MONVINGTDUCINQNOVEMBREQUARANTEQUATRE` (`w1=15..30, w2=15..30`) | No signal above random baseline | Ruled out in calibrated zone (`<= (18,20)`) |

## 5. Conclusions & Recommended Next Paths

1. **Cipher Identity Tightly Constrained:** Catalogue `#5512` is conclusively a pure French transposition (`24`-letter fit `chi2 = 26.30 / 23 df`, `IoC = 0.06637`, `QU = 0`), with all single-key, route, Cadenus, Nihilist, AMSCo, Myszkowski, disrupted, split-block, same-key (`w <= 15`), and moderate/exact-divisor distinct-key DCT hypotheses eliminated.
2. **Remaining Open Space:** The ciphertext sits squarely inside the classic WWII SOE high-width incomplete Double Columnar Transposition security envelope (`w1, w2` in `17..35`, distinct keys, single message without key reuse), consistent with 1944 five-word poem codes and Worked-Out Keys (WOK). The statistically independent `mod 3` (`tail_300`), `w = 11`, `w = 15 col 9`, and `w = 33` anomalies remain unexplained by standard uniform DCT and warrant testing against non-standard bespoke SOE/BCRA double-stage geometric/interrupted layouts if archival documentation emerges.
3. **Highest-Leverage Breaking Paths:**
   - Locate companion encrypted sheets from the same Didier Clarencon SOE radio suitcase (`NR-53` implies at least 52 prior dispatches) to exploit key reuse or shared poem words (as in the solved Antonio Marzi corpus).
   - Run French-word / multi-word poem-dictionary key search over DCT widths `17..35` (restricting `K1, K2` to natural French alphabetical-key permutations rather than uniform random `S_w`).

## 6. Deliverables

- `replay_cat5512.py` — stdlib-only deterministic reproduction script (validates/writes `cat5512_verified.json`)
- `verify_cat5512.py` — stdlib-only read-only integrity and parity verifier (standalone and mirror-safe)
- `cat5512_verified.json` — machine-readable verified transcript, hashes, statistics, eliminated families, and anomaly metrics
- `REPORT_cat5512.md` — this report
- `LICENSE` — scoped MIT License, Copyright (c) 2026 Google Gemini (via Google Antigravity)
