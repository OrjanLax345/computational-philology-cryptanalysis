# Sortie 24 / Hunt 24B — Curated 1500–1899 Target Pack (`HUNT24B_REPORT.md`)

**Date:** 2026-12-21  
**Deliverable:** `hunt24b_targets.json` (`72,926 B`) — **6 genuinely unsolved 1500–1899 live targets** + **William Davison 1584 (`N=370, S=29`)** positive calibration control for `homophonic_forge` (RX 5700 XT).  
**Gate-1 Integrity:** Every finalist verified live against upstream repository issues/PRs (`0` exact solutions/open PRs), live `NOTES.md`, Cryptiana/Tomokiyo status, and *Klausis Krypto Kolumne* REST API (including full comment threads).

---

## 1. Curated Top-6 Unsolved Live Target Lineup (+ Calibration Control)

| # | Target ID | Date | Bucket | Lang(s) | `N` | `S` | `N/S` | `IC` | `>=3×` (`typ/occ`) | `<=2×` (`typ/occ`) | GH Raw / Exact | Recommended `homophonic_forge` Mode |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | **`mercoeur_1586`** | 1586 | 1 (Homophonic / Nomenclator) | `emf_24`, `fr_26` | 217 | 55 | 3.95 | 0.02505 | 32 / 184 | 23 / 33 | 0 / **0** | `homophonic_rare_mask`, `homophonic_auto_null` |
| 2 | **`palm_1727`** | 1727 | 1 (Homophonic + **Glosses**) | `emg_26` | 185 *(162 `<=99`)* | 57 *(47)* | 3.25 *(3.45)* | 0.02421 *(0.02929)* | 30 / 149 | 27 / 36 | 3 / **0** | `homophonic_crib_pinned`, `homophonic_rare_mask` |
| 3 | **`joyeuse_1594`** | 1594 | 1 (3-Tier Homophonic + Syll.) | `emf_24`, `fr_26` | 358 | 146 | 2.45 | 0.00898 | 47 / 229 | 99 / 129 | 5 / **0** | `homophonic_rare_mask`, `homophonic_auto_null` |
| 4 | **`birago_1571`** | 1571 | 1 (Numeric Marked Cipher) | `emi_24`, `emf_24` | 498 *(raw `ct2`)* | 29 | 17.17 | 0.11081 | 11 / 474 | 18 / 24 | 3 / **0** | `homophonic_auto_null`, `homophonic_ordered_mono` |
| 5 | **`mellon29_1525`** | c. 1525 | 2 (Polygraphic / Mono-w/-Nulls) | `la_24`, `emi_24` | 254 *(234 `a–z`)* | 29 *(21)* | 8.76 *(11.14)* | 0.06187 *(0.07212)* | 19 / 241 | 10 / 13 | 0 / **0** | `polygraphic_playfair/bifid`, `polyalpha`, `auto_null` |
| 6 | **`r7707_1728`** | 1728 | 3 (Flat-IC Polyalphabetic) | `en_26`, `fr_26`, `emg_26`, `la_24` | 205 *(203 `A–Z`)* | 27 *(26)* | 7.59 *(7.81)* | 0.04113 *(0.04190)* | 24 / 201 | 3 / 4 | 1 / **0** | `polyalpha_vigenere/beaufort/autokey/quagmire3`, `bifid` |
| **C** | **`davison_1584`** | 1584 | **Positive Calibration Control** | `eme_24` | **370** | **29** | **12.76** | **0.04695** | — | — | control | Blind homophonic calibration (`>=97%` target) |

---

## 2. Target Highlights & Key Priors

1. **`mercoeur_1586` (`targets/mercoeur1586/cipher.txt`):** Anonymous `"MR"` to the Duc de Mercœur (BnF fr. 15564 f. 151, 26 June [c. 1586]). Six crisp cipher runs (`C1–C6`) in clear French; distinct from Guise–Mercœur key. `84.8%` of tokens (`184/217`) belong to the `32` repeated (`>=3×`) alphabet symbols, making rare-codeword masking (`23` types / `33` occ) razor clean.
2. **`palm_1727` (`targets/palm1727/groups.txt`):** Karl Joseph von Palm to Starhemberg (BL Add MS 32270 ff. 16–17, DECODE R7927, German). High-leverage **contemporary Kurrent glosses**:
   - **Certain:** `33 = e`, `23 = n`, `10 = d`, `15 = t`, `40 = s`, `230 = der`.
   - **Tentative:** `9 = u/ue`, `4 = z`, `8 = ch`.
   - Also holds 10 nomenclator codes (`124, 138, 170×5, 210×3, 230×6, 380, 423, 432, 474, 799`).
3. **`joyeuse_1594` (`targets/joyeuse/ct_f539.txt`):** Cardinal de Joyeuse to Villars (BnF 500 Colbert 33 f. 539, 15 Feb 1594, French). Incorporates 5 pixel-verified corrections from Dec 2026 (`#1650`). Designed specifically to showcase `homophonic_forge`'s rare-codeword masking (stripping `99` rare `1–2×` syllabary/codeword types to isolate `47` frequent symbols covering `229` occurrences).
4. **`birago_1571` (`targets/birago/ct2.txt`):** Lodovico Birago to Duke of Nevers, Saluzzo, 13 Nov 1571 (BnF fr. 3251 f. 119). **Important Gate-1 check:** PR `#1268` solved **1572** Birago letters; **1571 f. 119** remains completely open. Test both raw `ct2.txt` (`498` tokens incl. diacritics/markers) and digit-pair segmentation.
5. **`mellon29_1525` (`targets/mellon29/ciphertext.txt`):** Beinecke Mellon MS 29 (*Lumen luminum*, ps.-Elias of Cortona, DECODE R2877, c. 1525). High-IC (`0.07212` on `234` `a–z` letters, `S = 21`) alchemical cipher with 3 scribal signs where simple substitution fails to produce Latin or Italian — ideal for polygraphic, autokey, transposition, or auto-null sweeps.
6. **`r7707_1728` (`targets/r7707/ct.txt`):** Unknown sender (BL Add MS 32287 ff. 37–40, DECODE R7707, 1728). Textbook flat-IC (`0.04190` on `203` `A–Z` letters, normalized `~1.09`, `26` letters + `2` `%`) — prime target for periodic Vigenère/Beaufort/Autokey/Quagmire III and Bifid/Playfair across `en_26`, `fr_26`, `emg_26`, and `la_24`.

---

## 3. Swept & Honestly Excluded Candidates

- **`robert_bunch_1862` (`catalogue #642`, Civil War British consul Charleston, `#2–#4`, `N=360, S=24, IC=0.05427`, missing `A, J`):** Full KKK post `#15963` + all `26` comments fetched and verified. **Excluded from primary 6** because open upstream GH issue **`#2728`** already published a `6.02B`-evaluation classical exhaustion across 31 families (incl. Four-Square, Dual-Playfair, Two-Square, Quagmire III/IV, Bifid) plus a quantitative 20-letter codebook proof. Logged as a cross-reference only.
- **`sp53_16_78_79` (`SP 53/16` nos. 78–79, `507` & `644` groups):** Already audited in Sortie 16B; noted only as an optional bonus re-test for rare-codeword-masking mode.
- **`taylor1865`, `figaro1884–1894`, `times1874kate`, `caprile1519`:** Verified via live `NOTES.md` probes as already read in part, solved with known key, or actively in progress — strictly excluded.
- **Prior Sortie Targets:** Zero overlap with `Cat 2922..11085`, `Davison`, `Moustier`, `Manchester 1783`, `roell1809`, `tellez1913`, `rakoczi1704`, `Augusti`, `Thököly L88`, or `Nicholas 1651`.

---

## 4. Verification

Run `python verify_hunt24b.py` (deterministic assertions across all 6 target schemas, exact `N/S/IC/ge3/le2` recomputation, `davison_1584` `370/29` check, live Gate-1 `exact_hits == 0`, raw source SHA-256 parity, and zero-leakage deliverable hygiene scan).
