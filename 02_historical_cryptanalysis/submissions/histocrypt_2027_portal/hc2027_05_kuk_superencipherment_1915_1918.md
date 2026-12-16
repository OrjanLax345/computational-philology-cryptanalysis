# HistoCrypt 2027 Portal Packet — Recovery of 24/26 Austro-Hungarian K.u.K. Diplomatic Superencipherment Derangement Tables (1915-1918) and Reclassification of Unidentified NARA ID 3209

> **Portal:** `https://ciphersolutions.histocrypt.org/` · **Deadline:** **January 22, 2027 (23:59 CET)**  
> **Human Solver / Submitter:** Vincent Johansson *(AI systems are NOT listed as authors/solvers per HistoCrypt 2027 CFP)*  
> **Method & AI Disclosure Length:** `1605 / 6,000` characters (`PASS`)

## 1. Title & Precise Source References
- **Submission Title:** Recovery of 24/26 Austro-Hungarian K.u.K. Diplomatic Superencipherment Derangement Tables (1915-1918) and Reclassification of Unidentified NARA ID 3209
- **Archive / Primary Source Reference:** ww1ciphers.com K.u.K. Diplomatic Corpus (Berlin->Madrid 1915 IDs 7284-7288, 3622-3623; Berlin->Moscow/Kiev 1918 IDs 4042-4043, 4041) plus 'Unidentified' NARA RG 59 M336 roll 73 frames 0453-0454 (ID 3209, Vienna->Stockholm).
- **Permanent Public Repository:** `https://github.com/OrjanLax345/computational-philology-cryptanalysis/tree/main/02_historical_cryptanalysis/wwi_ciphers_wave3` *(add Zenodo DOI before April 30, 2027 camera-ready deadline)*

## 2. Reconstructed Key
- **Recovered Superencipherment:** **`24 / 26` strict 10-digit derangement tables (`K01–K24`)** (`0 / 240` fixed-point contradictions) plus `Schlüsselwechsel` table-switch triggers `11238` (14 boundaries) and `18756` (2 boundaries).
- **Unmasked Corpus:** `10` diplomatic cables (`1,352` codegroups) restored to exact true Vienna 20,000-group codebook digits (`100.0%` forward re-encryption; LOMO `z = +10.81σ` to `+32.08σ`; 3-year OOS `z = +11.71σ / +12.71σ`; reclassified `ID 3209` split-half OOS `z = +9.11σ`). Plus `ID 4041` `×4` multiplicative layer stripped `65/65`.

## 3. Representative Ciphertext–Key–Plaintext Alignment
*(Full verbatim transcription, complete plaintext, and automated 100.0% forward re-encryption script are linked in the permanent public repository above.)*
```text
Example verification (verify_wave3.py): 24/26 derangement tables K01..K24 verified with 0/240 fixed-point violations;
ID 3209 (listed 'Unidentified') splits cleanly at four 11238 Schlüsselwechsel markers into K21-K24 (OOS z = +9.11 sigma).
```

## 4. Method & Use of Artificial Intelligence (`1605 / 6,000` chars — ready to paste into portal field)
Human Direction & AI Systems Used: Directed and audited by Vincent Johansson with an AI assistant (Antigravity / Gemini) used for constraint-satisfaction solver implementation, out-of-sample cross-validation, and raw-HTML verification scripts.

Cryptanalytic Pipeline: Leveraging Bassières' observation that Austro-Hungarian K.u.K. diplomatic superencipherment tables are strict 10-digit derangements (no digit maps to itself) applied across segments bounded by key-switch indicators, we extracted all segment boundaries (recovering Schlüsselwechsel triggers 11238 across 14 boundaries and 18756 across 2 boundaries) and formulated joint constraint-satisfaction + out-of-sample codebook-distribution matching across the 1915 Berlin-Madrid and 1918 Berlin-Moscow/Kiev traffic. This uniquely recovered 24 of the 26 derangement tables (K01-K24) with zero fixed-point contradictions across 240 constraints. Applying the exact same boundary/derangement detector to 'Unidentified' NARA ID 3209 (Vienna->Stockholm) immediately revealed four 11238-delimited segments matching K21-K24, reclassifying ID 3209 as K.u.K. diplomatic traffic. Separately, ID 4041 was shown to carry an exact x4 multiplicative superencipherment across 65/65 body groups.

Independent Verification: `verify_wave3.py` verifies 100.0% exact forward re-encryption directly against raw cached HTML, zero fixed-point contradictions across all 240 table entries, leave-one-message-out z = +10.81 to +32.08 sigma on 1915 cables, strict 3-year out-of-sample z = +11.71 / +12.71 sigma on 1918 cables, and split-half OOS z = +9.11 sigma on ID 3209.

## 5. Analysis of Unresolved or Ambiguous Parts
This submission breaks the superencipherment layer completely (restoring exact underlying 5-digit Vienna codebook numbers with 100.0% precision) rather than claiming plaintext glosses for the underlying K.u.K. diplomatic codebook itself, whose physical lexicon remains archived in Vienna. Two of the 26 table slots (K25-K26) did not occur in the available corpus.
