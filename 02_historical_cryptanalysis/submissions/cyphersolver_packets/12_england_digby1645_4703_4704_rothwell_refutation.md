# Cyphersolver Submission Packet — Catalogue 4703 & 4704 (Lord Digby, Post-Naseby 1645; Follow-Up to `#2122`): Statistical Refutation of Rothwell's (1894) `"All numbers below 90 are nils"` Premise, Print-Scan Corrections, & Shannon Unicity Proof

## 1. Context & Relationship to Issue `#2122`
- Issue `#2122` rightly added Col. J. S. Rothwell's 1894 partial reading (*HMC Portland III*, pp. xi–xiii) and Tomokiyo's page to catalogue entries `4703` (Digby -> Goring, 4 July 1645) and `4704` (Digby -> Culpeper, 12 August 1645), and reported negative tests on BL Add MS 72438 nos. 131 and 105 (which we accept and credit).
- In closing `#2122`, the maintainer noted:
  > *"Colonel Rothwell's partial key and his reading of both letters are there as you describe, with the numbers below 90 as nulls... Extending Rothwell's key over the groups he left open stays an open task. If you want to try it, the two printed letters are enough text for a first attempt."*
- This follow-up reports three concrete findings from inspecting the high-resolution *HMC Portland I* scans (pp. 231–232, 245–246) and testing the 301-token corpus mathematically:
  1. **Rothwell's `"All numbers below 90 are nils"` premise is statistically and grammatically false** — only multiples of 10 (`10, 20, ..., 90`) are depleted/nulls, while non-multiples `1..89` carry real plaintext.
  2. **Specific scan/OCR corrections** in the DJVU/catalogue text (`l1` vs `11`, `l2` vs `1 2`, `l3` vs `13`). *(Amended 18 Dec 2026 after 4× native-res visual re-audit of HMC Portland I p. 246: we **retract** our earlier claim that Rothwell misread `14` and `18` as `l4` and `l8`. The 1891 HMSO typeface clearly distinguishes tall thin flat-serif `l` from short thick beaked-serif `1` right inside `l1` itself — proving p. 246 L20 prints `l1 : 51 : l4 : 9 : 73 : l1` and L2 prints `e8 : l8 : 6`, so Rothwell was RIGHT on `l4`/`l8`, and we withdraw our `4704_B7` grammatical argument.)*
  3. **Ground-truth unicity calibration** showing that the 301-token printed pair alone (`82/143 = 57.3%` hapax legomena) lies strictly below Shannon's unicity distance for ciphertext-only recovery of the scrambled `1..89` homophonic alphabet.

## 2. Proof That Numbers `1..89` Are NOT Nulls (Refuting Rothwell 1894 — Re-verified After `l4`/`l8` Fix)
1. **Multiples-of-10 depletion (`p = 0.000290`):** Out of `113` low-number tokens in `1..89` (corrected after moving `l4` and `l8` back to letter-digit tokens), only **1** multiple of 10 occurs (`60`, once in `4703_B3a`), against **`10.16` expected** under uniformity (exact binomial `p = 0.000290`). This matches Charles I's exact Summer 1645 convention (Charles I -> Nicholas, Aug 1645: *"Numbers 10, 20, ..., 90 are nulls"*), showing that multiples of 10 — **not** all numbers `< 90` — are the nulls.
2. **Stratified permutation test (`N = 5,000`, corrected transcription):**
   - **Total repeated bigrams involving `1..89`:** **`12` distinct repeated types (`13` excess) observed vs `3.86` (`4.07`) expected (`p = 0.0002` / `p = 0.0004`)**.
   - **Cross-letter shared bigrams involving `1..89` (39 days apart, Ragland Castle 4 July vs Lichfield 12 August):** **`6` observed vs `1.85` expected (`p = 0.0068`)**, including four verbatim multi-token strings:
     - `k4 : 79 : h6 : n10` (4-token match: `4703_B3a` and `4704_B3`)
     - `9 : 73 : l1` (3-token match: `4703_B3a` and `4704_B7`)
     - `69 : 83` (2-token match: `4703_B3a` and `4704_B4`)
     - `124 : 6` (2-token match: `4703_B5` and `4704_B2a`)
   - Within-letter structured repeats: `c1 : 14` (3× in `4704`, where `14` IS numeral `14` on p. 246 L3/L4/L11), `457 : 8 : e7` (2× in `4704`), `u8 : 9` (2× in `4703`, both followed by `and 3:[7/8]:k8:k10:g2`), `6 : f6` (2× in `4704`), `79 : 8` (2× in `4704`).
3. **Grammatical refutation on printed scans:**
   - In `4704_B4` (*"...`f6:228:rr:e7:h7:457:69:8:79:8:6`."*), treating `1..89` as nulls leaves the sentence dangling on *"in the."* with no object noun. *(Our earlier `4704_B7` argument is retracted because p. 246 L20 prints `l4`, not `14`.)*

## 3. Additional Rothwell (1894) & Scan/OCR Corrections
- **`c1` cannot be `"and"`** (marked Roman-confidence by Rothwell): directly contradicted by `4704_B2b`, where clear `and` immediately precedes `c1 : 14 : 457` (which would read *"and and ... the"*).
- **`123` cannot be `"about"`** under the 1-part alphabetical `91..511` nomenclator (it sits 28 slots past `95 = all`, in the B/C band, e.g., *concerning/command*); similarly `465 = that` violates alphabetical order after `462 = this`.
- **Letter-digit grid alphabetical violations in Rothwell's table:** 5 inversions (`e9=from` before `f6=for`; `g2=go` before `g7=get`; `h6=into` before `h7=in`; `k8/k9` before `k10=shall`; `q7,q8,u8,y4` past `o9=would`).
- **OCR / catalogue text corrections verified on *HMC Portland I* scans (pp. 231–232, 245–246):** lowercase **`l1`** (`to`, 8× across both letters) was misread as **`11`** (true `11` occurs only once, in `4703_B3a`); **`l2`** (`4704_B3`) and **`l3`** (`4704_B5`) were misread as `1 2` / `13`; clean verified token counts are `138` tokens (`95` unique) in `4703` and `163` tokens (`93` unique) in `4704` (`301` combined, `143` unique, `82 = 57.3%` hapax).

## 4. Ground-Truth Shannon Unicity Proof (Why Ciphertext-Only Extension Hits a Hard Wall)
Using a 1645 Civil War 4-gram English LM (`315,981` words from *HMC Portland I*):
- All systematic alphabetical/cyclic/block-homophonic scans (`1,568` keys) and unconstrained frequency-regularized homophonic SA runs (with and without nulls) yield null-indistinguishable scores on `1..89` (`z = +0.10` with nulls, `z = +1.12` without nulls vs shuffled controls).
- **Ground-truth synthetic calibration:** Enciphering real 1645 English words of the **exact 34 low-number run lengths** in `4703+4704` (`23×2`, `8×3`, `2×4`, `1×5` = `85` tokens across `42` unique symbols) under Lord Digby's real 1645 scrambled homophonic cipher (Digby–Maurice) achieves only `z = +1.86` (`5.9%` char accuracy) at 33 symbols and `z = +0.10` at 42 symbols with nulls.
- **Conclusion:** Any claim to recover the full `1..89` plaintext of `4703`/`4704` from these two printed letters alone would be overfitted noise. Full decipherment requires locating the surviving archival key sheet (noting `#2122`'s negative test of BL Add MS 72438 nos. 131 & 105) or additional letters in the same Digby–Goring/Culpeper cipher, plus checking the Bodleian originals (*MS. Nalson IV*, items 7 & 34) for the printer's `0`/`o`, `s`, and `rr` ambiguities.
