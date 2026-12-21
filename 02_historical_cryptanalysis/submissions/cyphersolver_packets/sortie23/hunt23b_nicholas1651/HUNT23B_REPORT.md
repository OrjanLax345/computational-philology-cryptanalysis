# Sortie 23 / Track 23B — Sir Edward Nicholas → Marquess of Ormonde (Antwerp, 12/22 Sept 1651)

**Target ID:** `nicholas_ormonde_1651_p209`  
**Date:** 2026-12-21  
**Verdict:** **`TRAFFIC_CARD_ONLY`** (100% primary-scan verified, Gate-1 clean, zero fabricated readings, two exact un-digitized primary-manuscript key shelfmarks pinpointed, and a genuine `p = 1.90e-5` `0 mod 3` structural signature discovered in the low tier).

---

## 1. Primary Source & Paleographic Verification

- **Edition:** *Historical Manuscripts Commission (HMC), Calendar of the Manuscripts of the Marquess of Ormonde, K.P., Preserved at Kilkenny Castle*, **New Series, Vol. I** (London: HMSO, 1902), **pp. 208–209**.
- **Open-Access Scans:** Internet Archive item `calendarofmanusc0001vari` (`page/n225.jpg` = p. 208; `page/n226.jpg` = p. 209).
- **Attribution & Historical Context:** Sir Edward Nicholas (signed under pseudonym *"Edward ap John ap Edward."*, footnoted *"One of Nicholas's pseudonyms"*) to James Butler, Marquess of Ormonde; dated **1651, Sept. [12-]22, Antwerp** (9 days after the Battle of Worcester, 3 Sept 1651 O.S.; routed via Sir R. Browne or Mr. Jo. Samborne in Paris).
- **Verified Transcription:** `nicholas_ormonde_1651_p209_verified.txt` (`12` embedded English slots, **`N = 65`**, **`S = 45`**, range **`1..523`**).
- **Proof Plate:** `plates/nicholas1651_verification_plate.png` (`1960 × 1420` PNG, visually verified).

### Independent High-Res Scan Audit (All 65/65 Tokens Confirmed)
High-resolution visual inspection of the 2× Lanczos cipher-block zoom (`p209_cipher_full_zoom.png`) independently confirmed **all 65 tokens** and **all 7 OCR digit corrections** against Archive.org `_djvu.txt`:

| Slot | Token Position | `_djvu.txt` OCR | Verified Scan | Visual Evidence |
|---|---|---|---|---|
| `S05` | 6 | `18` | **`13`** | Open-left curved top, distinct from `18` |
| `S09` | 7 | `68` | **`63`** | Open-left curved `3` |
| `S09` | 17 | `38` | **`33`** | Two crisp open-left `3`s |
| `S09` | 18 | `18` | **`13`** | Open-left curved `3` |
| `S12` | 2 | `827` | **`327`** | Open-left leading `3` |
| `S12` | 3 | `8` | **`3`** | Open-left `3` |
| `S12` | 4 | `82` | **`32`** | Open-left leading `3` |

- **Confirmed Non-Error:** `S11` token 7 is genuinely **`18`** (closed upper and lower loops, unmistakably distinct from `13`).
- **Minor Clear-Text Notes:** Line 29 prints `"your Lordship s letters"` (dropped apostrophe in the 1902 HMSO print); the postscript uses dual O.S./N.S. notation (`16/26 of August last`).

### Verbatim Cipher-Bearing Excerpt (p. 209)

> "I hear that at the `251` the `2, 7, 151` course `329, 364` some `164` that `277, 69, 318, 10, 36, 13, 33, 261` had to transport `480, 489, 324,` out of `349, 326, 31, 2` into `186` which they say is crossed by a meeting of some `364, 470, 284, 9, 393, 1, 63, 7, 21, 60, 12, 261, 69, 27, 36, 8, 33, 13, 49, 1, 15, 30.` I know not what either of the `164, 9, 522,` but if there be or were any, methinks the `1, 7, 36, 8, 5, 10, 18, 471` have been carried `523, 327, 3, 32, 4, 8, 12, 21, 1.`"

---

## 2. Gate-1 Novelty Check (Clean)

- **Upstream cipher repository:** `0` exact hits (`ormonde` = 1634–35 Maltravers letters; `ormond1678` = 1678 Arran passage with `+7` shift; `hyde` = 1659–60 Barwick null superscriptions; `hyde1657` = 1657 Deane cover names — all verified distinct).
- **Cryptiana (`unsolved.htm`, `charlesi.htm`, `charlesii.htm`, `charlesii2.htm`):** `0` hits for `p. 209`, `"Edward ap John"`, or Sept 1651 Nicholas→Ormonde.
- **Open Web & Print Literature:** `0` prior decipherments or published transcriptions of this passage.

---

## 3. Prong A — Exhaustive Open-Access Archival Key Hunt

All checks used strictly non-gated open-access sources (zero CAPTCHA or login bypasses):

| Source Checked | Finding |
|---|---|
| *HMC Ormonde* N.S. Vol. I (`calendarofmanusc0001vari`, 1902) | **p. 293** prints the 1653 Bramhall→Ormond key (`1–3=k..73–75=i`, `46–48` nulls) — tested, **NEGATIVE**. **p. 75** prints 1644 Nicholas–Ormonde (`115=the, 116=his, 199=earl, 211=Jermyn`) — **DISTINCT**. **pp. 214–215** (Ormonde, Sept 1651, supplied from Bodleian Carte MSS decipherment) supplies a striking contextual parallel: *"transport great bodies of men out of Ireland [into] France or Flanders"*. **p. 306** mentions Hyde's cipher frustration (*"a pox of the cypher"*). |
| *HMC Ormonde* N.S. Vols. II & III | `0` Sept 1651 duplicates or matching key tables. |
| *The Nicholas Papers* Vols. I–IV (Camden Soc. 1886–1920) | `0` Sept 12/22 1651 letter, `0` printed key table; identifies **British Library `Egerton MS 2550`** as Sir Edward Nicholas's primary cipher-key volume. |
| Thomas Carte, *Collection of Original Letters* Vols. I–II (1739, fetched) | Vol. I covers 1641–Mar 1651 (notes Nicholas asking to reuse Lady Ormonde's cipher); Vol. II stops Nicholas–Ormonde at **July 1651**. Vol. II p. 109's raw interlinear cipher (`251=will(?)/be(?)`, `19,9,50,36,18,12=October`) is **John Thurloe → Gen. Montague, 10 June 1656** — **DISTINCT**. |
| Thomas Carte, *Life of James Duke of Ormonde* Vol. III (1735, fetched) | `0` hits for Sept 1651 letter or cipher key. |
| *Calendar of the Clarendon State Papers* Vols. I, II (1649–1654, fetched), IV, V (fetched) | `0` hits for Sept 12/22 1651 letter or matching key table (Sept 1651 entries cover Hyde–Nicholas post-Worcester anxiety). |
| *Miscellany of the Maitland Club* Vol. II, pp. 491–492 (Wigton No. XLV) | Complete 1640s–50s Royalist key tested explicitly — **NEGATIVE** (`7, 8` are nulls in Wigton yet occur `3×` each in `p. 209`, including `S02 [2, 7, 151]`). |
| Cryptiana `charlesii.htm` (Charles II → Hamilton, 27 Sept 1650) | Uses `40, 50, 70, 122, 223, 384` — **DISTINCT**. |

### Exact Un-Digitized Archival Key Targets (Next Physical Step)
1. **British Library, `Egerton MS 2550, f. 31`** (indexed in **DECODE Database, Record `3071`**): Sir Edward Nicholas ↔ James Butler, Marquess of Ormonde (`1646–1658`) homophonic nomenclator. *(Polite HTTP check confirmed the DECODE record detail page requires authentication; stopped cleanly with zero bypass.)*
2. **Bodleian Library, `MS Carte 29` & `MS Carte 30`**: 1650–1651 Ormonde–Nicholas exile papers (same Bodleian fonds from which the 1902 HMC editor drew the decipherment on p. 215).

---

## 4. Prong B — Statistical Profile & Calibrated Cryptanalysis

### Core Metrics (Verified)
- **All tokens:** `N = 65`, `S = 45`, `N/S = 1.4444`, `IC = 0.01250`, `H = 5.3414 bits`, range `1..523`.
- **Low tier (`<= 75`):** `N = 41`, `S = 24`, `IC = 0.02805`, range `1..69`.
- **High tier (`>= 76`):** `N = 24`, `S = 21`, `IC = 0.01087`, range `151..523`.
- **Repeated tokens (`15` total):** `1 (×4)`, `7 (×3)`, `8 (×3)`, `36 (×3)`, `2 (×2)`, `9 (×2)`, `10 (×2)`, `12 (×2)`, `13 (×2)`, `21 (×2)`, `33 (×2)`, `69 (×2)`, `164 (×2)`, `261 (×2)`, `364 (×2)`.
- **Repeated bigram:** `(36, 8) × 2` (`S09`, `S11`). **Mirrored pair:** `(13, 33)` (`S05`) / `(33, 13)` (`S09`).

### Key Structural Discovery: `0 mod 3` Bias (`p = 1.90e-5`) & Front-Loading
- **Extreme low-end concentration:** `21/41` (`51.2%`) of low tokens fall in **`1..12`** (`p = 1.92e-7` vs uniform `1..75`); `36/41` (`87.8%`) fall in **`1..36`** (`p = 1.09e-7`); band **`37..48` is completely empty**.
- **Significant `0 mod 3` concentration for tokens `>= 15`:**
  - **Occurrences:** **`15/18` (`83.3%`)** are divisible by `3` (`15, 18, 21×2, 27, 30, 33×2, 36×3, 60, 63, 69×2`; only `31, 32, 49` deviate) — exact one-sided binomial **`p = 0.000019`** (`3×` Bonferroni **`p = 0.000056`**).
  - **Unique values:** **`10/13` (`76.9%`)** are divisible by `3` — **`p = 0.001648`** (`3×` Bonferroni **`p = 0.004943`**).
  - **3-tuple bucket collapse `b(t) = (t - 1 + ph) // 3 + 1`:** `phase = 0` yields **`S = 15, IC = 0.08537`** vs `S = 16, IC = 0.06585` for both `phase = 1` and `phase = 2`!
  - **Interpretation:** Geometrically consistent with a **3-homophone-per-letter Royalist key (`1–3, 4–6, ..., 73–75`)** — the same *layout* as *HMC Ormonde* N.S. I p. 293, though with a different assignment — where the clerk varied across all 3 columns for high-frequency vowels in `1..12` (and `31–33`) while strongly defaulting to the 3rd column (`3k`) for rarer letters `>= 15`.
- **High-tier bands (`151..523`):** Empty band `76..150` (`0/24`, `P = 0.01231` vs uniform `76..523`); tight clusters at `318..329` (`5/21` unique in width `12`) and `470..489` (`4/21` unique in width `20`).

### 10,000-Trial Monte Carlo Homophone Calibration (`N = 41` Low Tier; obs `S = 24, IC = 0.02805`)

| Model | `E[S]` [5–95%] | `E[IC]` [5–95%] | Fit |
|---|---|---|---|
| Simple sub (`1/letter`) | `16.10` [`14–19`] | `0.0662` [`0.0476–0.0902`] | **Ruled out** |
| `2` homophones/letter | `23.69` [`20–27`] | `0.0330` [`0.0220–0.0476`] | **Exact match** |
| `ETAOIN=3, SHRDLCVM=2, rest=1` | `25.45` [`22–29`] | `0.0266` [`0.0183–0.0378`] | **Exact match** |
| `3` homophones/letter | `27.82` [`24–31`] | `0.0220` [`0.0134–0.0329`] | Compatible (lower tail) |
| `Vowels=3, cons=1` | `21.01` [`18–24`] | `0.0428` [`0.0293–0.0610`] | Marginal upper tail |

### 24-Core WSL2 C++17 SA Attack + Frequency-Preserving Shuffled Null Controls
Evaluated all 5 contiguous low-token runs (`S05:4, S09a:6, S09b:10, S11:7, S12:7` = `34` letters, `19` quadgrams) against `en_quad.bin` (sanity: `THEKINGHATH = -3.7621`, `XZQJVKWBMFY = -7.3228`), `400` restarts × `2,000` steps per trial (`nicholas_b3_sa.cpp`):

| Mode | `S` | Null Trials | Real Best QG | Null Mean ± SD | Null Max | `z`-score | Empirical `p` | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `B3` `phase=0` (`1-to-1`) | 15 | 200 | `-3.8944` | `-3.9603 ± 0.1221` | `-3.6592` | `+0.54` | `58/200 (0.2900)` | **NOISE** |
| `B3` `phase=1` (`1-to-1`) | 16 | 100 | `-3.9020` | `-4.0089 ± 0.1178` | `-3.7984` | `+0.91` | `20/100 (0.2000)` | **NOISE** |
| `B3` `phase=2` (`1-to-1`) | 16 | 100 | `-3.9571` | `-3.9711 ± 0.1217` | `-3.7142` | `+0.12` | `48/100 (0.4800)` | **NOISE** |
| `RAW low` (`1-to-1`) | 21 | 100 | `-4.0830` | `-4.3077 ± 0.1252` | `-4.0041` | `+1.80` | `3/100 (0.0300)` | **NOISE** |
| `RAW low` (homophonic) | 21 | 100 | `-3.2352` | `-3.3681 ± 0.1034` | `-3.1428` | `+1.28` | `9/100 (0.0900)` | **NOISE** |

In every mode, shuffled random controls equal or outperform the real ciphertext (`null_max > real_best` across all 5 modes). Together with the negative open-archive key checks (incl. all `96` cyclic shifts/reversals of a `3`-tuple alphabet), **no plaintext break is claimed**.

---

## 5. Honest Verdict & Reproducibility

- **Final Verdict:** **`TRAFFIC_CARD_ONLY`**.
- **What IS solved/proven:** Complete `65/65` primary-scan verification (7 OCR errors fixed); clean Gate-1 novelty across upstream + Cryptiana + open web; negative elimination of 5 printed 1644–1656 keys; exact identification of `BL Egerton MS 2550, f. 31` (`DECODE 3071`) and `Bodleian MS Carte 29/30` as the physical key targets; and the `p = 1.90e-5` `0 mod 3` signature matching a 3-homophone Royalist key layout.
- **What is NOT solved:** Plaintext decryption awaits physical/authenticated consultation of `BL Egerton MS 2550, f. 31` or `Bodleian MS Carte 29/30`.
- **Verifier:** Run `python verify_hunt23b.py` (deterministic assertions across transcription, stats, p-values, manifest SHA-256, plate dimensions, and deliverable hygiene).
