# Epigraphic, Geometric, and Combinatorial Audit of Oslo Metal Amulet F48300 (C64430/21)

**Catalogue ID:** `cat3712`  
**Object:** Museum of Cultural History (*Kulturhistorisk museum*), Oslo, accession `C64430/21` (excavation find `F48300`)  
**Context & Date:** Follo Line / Middelalderparken (Clemensallmenningen), Oslo, deposit `SL48239`; archaeological date `1160–1220`  
**Dimensions:** Half of a thin circular metal bracteate/disc (possibly lead), ~2.9 cm × 1.5–1.6 cm × 0.1 cm (original diameter c. 3 cm)  
**Verdict:** **`TRAFFIC_CARD_ONLY`** — Epigraphically verified baseline with one primary-edition erratum correction (`2/1 = h`, not `n`), quantitative radial-geometry analysis, and combinatorial underdetermination proof. No unique philologically or statistically identifiable decipherment exists from the surviving fragment.  
**License:** MIT License (see `LICENSE`). Assisted by Google Gemini (via Google Antigravity).

---

## 1. Sources and Checksums

- **Primary Edition:** Zilmer, Kristel and Mark Oldham. 2025. *New runic finds from medieval Oslo*. **Maal og minne** 2-2025, 269–321 (DOI: `10.52145/mom.v117i2.2471`; Table 1, p. 276; §3.3, pp. 303–306; Figure 14, p. 304).
  - File: `Zilmer_Oldham_2025_MOM_2471.pdf` (`1,963,839` bytes)
  - SHA-256: `d32afe8e147078ade5b0a901a35889c6deab346a1c8786f19c49af3ffa9a82c2`
  - Source URL: `https://ojs.novus.no/index.php/MOM/article/download/2471/2460`
- **Reference Monograph on Cipher Runes:** Nordby, K. Jonas. 2018. *Lønnruner. Kryptografi i runeinnskrifter fra vikingtid og middelalder*. PhD dissertation, University of Oslo (pp. 164–186, 206–210, 309–312, 342).
  - File: `Nordby_2018_Lonnruner.pdf` (`29,412,566` bytes)
  - SHA-256: `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0`
- **Comparative Object Cited by Primary Editors:** Tønsberg runic bone `C61008/53` (Holmqvist 2017, *NIKU Funnrapport* 13.12.2017, cited in Zilmer & Oldham 2025: 305–306 — three intersecting lines with branches attached to six ends).

*Prior-work & scope note:* This audit is an independent epigraphic and combinatorial verification of the published first edition (Zilmer & Oldham 2025). It introduces no external unpublished manuscript readings and makes no novelty claim to have "broken" the inscription; raw PDFs and high-resolution crops were inspected locally only and are excluded from this repository packet.

---

## 2. Attested Cipher-Rune Framework (No Ad-Hoc Grids)

All tests use **only** the historically attested 16-rune Younger Futhark binary substitution (*kvistruner* / binary runes) documented in Nordby (2018: 169, 175–186, 206–210, 342), confirmed epigraphically by the Schleswig key `*DR Schl12` (Nordby 2018: 185–186, Fig. 62):

- **Standard Scandinavian system (`3-2-1`, `tbmlR`, `L=ætt` / *að-hverfingar*):**
  - Ætt `3` (*fés ætt*, 6 runes): `3/1=f`, `3/2=u`, `3/3=þ`, `3/4=o`, `3/5=r`, `3/6=k`
  - Ætt `2` (*hagals ætt*, 5 runes): `2/1=h`, `2/2=n`, `2/3=i`, `2/4=a`, `2/5=s`
  - Ætt `1` (*týs ætt*, 5 runes): `1/1=t`, `1/2=b`, `1/3=m`, `1/4=l`, `1/5=R` (`y`/`ýr`)
- **Attested variant (`l/m` transposition, `tblmR`):** documented on `*B490 Bryggen` (ca. 1150, `fuþork·hnias·tblmy`, Nordby 2018: 342) and cited for the Kareby font (`*Bo NIYR;2`, Nordby 2018: 190 fn. 82).
- **Control permutations (tested only for completeness / look-elsewhere quantification):** reversed ætt numbering `1-2-3` (documented in Anglo-Saxon *isruna* manuscripts and post-medieval Icelandic sources, Nordby 2018: 167, 176–177) and swapped side assignment `R=ætt` (hypothetical alternative rejected for `*A216 Oslo`, Nordby 2018: 185, 310).

Orthography strictly follows Younger Futhark norms: `t` encodes `/t, d/` (never `/θ, ð/`), and `þ` encodes `/θ, ð/`.

---

## 3. High-Resolution Visual Epigraphy & Primary-Edition Erratum

High-resolution crops (600 DPI) of both the photographs and drawings in Zilmer & Oldham (2025, Fig. 14, p. 304) were inspected firsthand, alongside contrast-enhanced and 180°-rotated views. Full group-by-group coordinates and ambiguity ranges are recorded in `cat3712_groups.tsv`.

### 3.1 Side A (Four Partial Characters Along Broken Chord)

Visible vertical staves measure `1–1.1 cm`; one chord of the disc is missing, cutting off the upper ends (in Fig. 14's top orientation) or lower ends (if rotated 180°). A faint diagonal scratch/crease lies to the left of `A1` and is not counted as a rune stave.

- **`A1`:** Slanted stave with one rounded pocket on each side; the left pocket sits slightly lower. Ordinary reading: mirrored/doubled `þ` (*belgrune*-like form, cf. Nordby 2018: 206, 209–210). Cipher reading (`3-2-1`, `L=ætt`): `1/1 = t` (invariant under 180° rotation).
- **`A2` — PRIMARY-EDITION ERRATUM FOUND:** Vertical stave truncated at the top break, with **two** crisp diagonal branches on the left and **one** diagonal branch on the right (near the break). Ordinary reading: bind-rune `o͡l` (or `o͡n` if the stave extended higher).
  - Under the standard `3-2-1` system with branches pointing down, `left=2, right=1` is **`2/1 = h`** (*hagals ætt*, position 1).
  - **Discrepancy in Zilmer & Oldham (2025: 304–305):** The edition prints *"2/1 indicates **n**"* (p. 304) and transliterates **`<2/1=n>`** (p. 305). In `3=fuþork, 2=hnias, 1=tbmly`, position `2/1` is **`h`**, while **`n` is `2/2`**. By contrast, their 180°-rotated reading `<1/2=b>` (p. 304–305) **is correct**. No other cipher lookup on Side A or Side B in the edition contains an error (`1/10` checks discrepant; see `erratum_check_zilmer_oldham_2025` in `cat3712_verified.json`).
- **`A3`:** Diagonal stave leaning down-right from the break, with one upward-right stroke at the top near the broken edge. Ordinary reading: `k` (or `f` if the closely spaced thin parallel groove were intentional rather than a split-end tool imprint, as noted by Zilmer & Oldham 2025: 305). Rotated 180°, the single low-left branch resembles short-twig `a`. As a cipher rune, the upper/broken end leaves missing branches unconstrained.
- **`A4`:** Broken right rim leaves two clear strokes standing to the left of the broken edge line. Ordinary reading: partial `o`. Cipher reading (branches down): `2/?` ∈ `{h, n, i, a, s}`. Rotated 180° (branches up): `?/2` ∈ `{b, n, u}` (invariant across `tbmlR` and `tblmR`).

### 3.2 Side B (Three Radiating Staves — Quantitative Geometry & Tool Trace)

Three staves radiate outward from a shared vertex at the broken bottom-center edge, with branches slanting outward toward the curved rim.

- **Split-tip tool trace:** Contrast-enhanced inspection shows narrow double-walled parallel grooves on the two leftmost incisions of `B1` (as well as the upper stave of `B2` and lower stave of `B3`), matching the split-ended engraving tool already identified by Zilmer & Oldham (2025: 305) on Side `A3`. This supports attributing both faces to a single carving instrument/episode.
- **`B1` (leftmost ray):** Five upright strokes along the upper side of the broken edge; the lower/left half of the stave is lost along the break → `?/5` ∈ `{R/y, s, r}`.
- **`B2` (central ray):** Two upward-hooked/curved branches on the left and four crisp diagonal branches on the right (the lowest joins very near the vertex) → **`2/4 = a`** primary (minor vertex-attachment ambiguity allows `2/3 = i`).
  - **Objective orientation constraint:** Reversing ray orientation (reading inward toward the center vertex) swaps left and right on `B2` to `4/2`, which yields **0 valid decodings** under the attested 3-ætt `6:5:5` system (`strict_inward_control`: `standard_321_tbmlR_L_aett_fwd_count = 0`). Outward reading (away from center) is therefore structurally required for standard `kvistruner`.
- **`B3` (right ray):** Three crisp nearly vertical strokes on the upper/left side and two crisp horizontal strokes on the lower/right side, plus an unattached curved mark in a pitted/damaged lower-right zone → **`3/2 = u`** primary, **`3/3 = þ`** if connected, and **`3/[2–6]`** (`{u, þ, o, r, k}`) under maximal damaged-edge allowance.
- **Measured radial geometry (`fig14_sideB_drawing.png`, 600 DPI):** Hough-style radial line-density search around vertex `(539, 553)` px gives ray angles (CCW from east):
  - `B1` = `167.0°`, `B2` = `100.4°`, `B3` = `33.2°`
  - Angular gaps: `Δ(B1–B2) = 66.6°`, `Δ(B2–B3) = 67.2°` (mean `66.9°`, `360° / 66.9° = 5.38` implied rays)
  - RMS angular error against symmetric radial designs:
    - `5` rays (`72.0°` nominal): RMS error **`5.1°`** (best numerical fit)
    - `6` rays (`60.0°` nominal, i.e., 3 intersecting diameters like Tønsberg bone `C61008/53`): RMS error **`6.9°`**
    - `8` rays (`45.0°` nominal, like later *ægishjálmr* motifs): RMS error **`21.9°`**
    - `4` rays (`90.0°` nominal): RMS error **`23.1°`**
  - The surviving spacing is strikingly regular (`0.6°` difference between the two adjacent gaps) and favors an original **5- or 6-ray** composition rather than a 4-ray cross or an 8-ray wheel, although hand-carved irregularity on a 3 cm disc prevents ruling out other asymmetric layouts.

---

## 4. Exhaustive Combinatorial & Look-Elsewhere Analysis

Reproducible calculations live in `replay_cat3712.py` and `cat3712_verified.json`. Sweeps cover all **8 attested grid/side configurations** (`{3-2-1, 1-2-3} × {tbmlR, tblmR} × {L=ætt, R=ætt}`) × **2 reading directions** (`fwd`/`rev` or `CW`/`CCW`), totaling `16` parameter combinations per case (except the fixed mixed-mode standard checks). Strings are checked against compact, strictly R1/R3-filtered Younger Futhark lexicons (`ON_LEX_3`: `68` words; `ON_LEX_4`: `93` words; zero dotted runes).

| Surface & Model | Std `3-2-1 tbmlR L=ætt fwd` Strings | Std Lexicon Hits | Total Distinct Strings (All Configs) | Total Lexicon Hits | Expected Chance Hits (Uniform) | Exact `P(≥1 hit)` by Chance | MC `P(≥1 hit)` (`20,000` trials) |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: |
| **Side B** outward, strict (`?/5, 2/4, 3/2`) | 3 (`Rau, rau, sau`) | 0 | 12 | 3 (`bar, uar, uas`) | 0.199 | 18.2% | 18.5% |
| **Side B** outward, `B3=3/2..3` | 6 (`Rau, Raþ, rau, raþ, sau, saþ`) | 2 (`raþ, saþ`) | 30 | 9 | 0.498 | 39.6% | 40.1% |
| **Side B** outward, max damage (`B2=2/3..4, B3=3/2..6`) | 30 | 8 | 100 | 18 | 1.660 | 81.6% | 81.5% |
| **Side B** inward control (`5/?, 4/2, 2/3`) | **0** (invalid `4/2`) | 0 | 12 | 3 | — | — | — |
| **Side A** branches-down, pure cipher (`A3=?/?, A4=2/?`) | 80 | 0 | 440 | 0 | 0.624 | 46.6% | 46.2% |
| **Side A** branches-up, pure cipher (`A4'=?/2, A3'=?/?`) | 48 | 0 | 312 | 0 | 0.443 | 35.9% | 35.6% |

### Interpretation of Short-Word Collisions

1. **Side B `raþ` / `saþ` / `uar` / `uas` / `sau` are non-diagnostic:** Even though `alt33_outward` hits `raþ` (*ráð* 'counsel / interpret!') and `saþ` (*sáð* n. 'seed') in the standard `3-2-1` CW direction, `raþ` requires (a) assigning the broken stave `B1` to ætt `3` without physical evidence, and (b) connecting an unattached curved mark in a pitted zone on `B3` to force `3/3 = þ` instead of `3/2 = u`. Even with the compact 68-word lexicon (omitting oblique forms, names, and rare words, and omitting e.g. `sau` *sáu* 'they saw', 3pl. pret. of *sjá*), testing 30 candidates yields a **39.6%** uniform family-wise probability of ≥1 random hit — and under Old Norse phoneme-frequency weighting (where `r, s, a, u, þ` are top-frequency runes), chance hits occur even more frequently. Under maximal damage tolerance (100 candidates), `P(≥1 hit)` reaches **81.6%**.
2. **Side A yields zero whole-word lexicon hits:** With the erratum corrected (`2/1 = h`), standard branches-down mixed mode (`A3='k'`) yields `thkh, thkn, thki, thka, thks` (vs. Zilmer & Oldham's erroneous `<2/1=n>` yielding `tnkh…tnks`), and ordinary mode yields `þolko` / `þonko`; branches-up mixed mode (`A3'='a'`) yields `babt, nabt, uabt`. Initial `th-` is phonotactically absent inside single Old Norse words, meaning any lexical text would have to span a word boundary (e.g., `…t h…`) or incorporate non-lexical amuletic sequences (cf. Bergen formulaic `fai/fao/fau` cited by Zilmer & Oldham 2025: 303), bind-runes, or ornamental pseudo-cryptography.

---

## 5. Conclusions

1. **Genuine Primary-Edition Correction:** `A2` with branches downward (`left=2, right=1`) decodes as **`2/1 = h`** under standard `3-2-1` Younger Futhark *kvistruner*, not `n` as printed in Zilmer & Oldham (2025: 304–305).
2. **New Structural & Geometric Findings:** Outward orientation on Side B is independently forced by `B2` (`2/4 = a`; inward `4/2` is invalid in `6:5:5`). Measured ray gaps (`66.6°` and `67.2°`) favor a half-preserved **5- or 6-ray** radial ornament rather than a 4-ray cross or 8-ray *ægishjálmr*. Split-tip double-walled grooves appear on Side B as well as Side `A3`.
3. **Why `TRAFFIC_CARD_ONLY`:** Between missing staves on the broken half of the disc, broken edges truncating branch counts on `A3`, `A4`, `B1`, and `B3`, uncertainty between pure cipher runes and mixed ordinary/bind-runes on Side A, and a `39.6%–81.6%` family-wise random-hit rate on 3-rune fragments, no unique decipherment can be defended without circular guesswork. If the missing half of `C64430/21` is ever recovered, `B1`'s ætt and the remaining 2–3 radial rays on Side B would immediately resolve the structure.
