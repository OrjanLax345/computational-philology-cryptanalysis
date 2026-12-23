# N B474 (BRM 0/43757, Bryggen, Bergen) — Epigraphic & Cryptanalytic Assessment

**License:** MIT License (see `LICENSE`, Copyright (c) 2026).  
**Verdict:** **`TRAFFIC_CARD_ONLY`** (severely damaged, underdetermined fragment; no uniquely defensible reading of Side `b`).  
**Catalogue ID:** `cat3751` | **RuneS Find No.:** `3428` | **Siglum:** `N B474` (`BRM 0/43757`)  
**Attribution:** Analysis prepared with assistance from Google Gemini (via Google Antigravity).

---

## 1. Executive Summary

The medieval Bryggen wooden plug **N B474** (`BRM 0/43757`, University Museum of Bergen, dated archaeologically to **ca. 1170** by James Knirk as reported in Nordby 2018, p. 341) carries runes on four chamfered sides, with the thick end heavily damaged across the carved faces. On Nordby's **Side `a`** (= RuneS/Runor `§B`), two damaged binary-rune remnants (`-/3 -/5`) precede an ordinary medieval runic sequence read by Aslak Liestøl and Nordby (p. 342) as `hunst͡yrþil` (`*húnsdýrðill` m., a nautical peg/plug in a ship's mast). On Nordby's **Side `b`** (= RuneS/Runor `§A`), four partially preserved *a-form, midten* down-left / up-right `/` diagonal twigs truncated along the sheared top rim follow a lost opening (`—? 2/1̣ 3/2̣ 3/2̣ 3/3̣`).

Direct visual audit of **600 DPI crops of Nordby's autoptic drawing (2018, p. 341)** — explicitly noting that **no open-access museum photograph of `BRM 0/43757` exists on RuneS 3428 or Runor** — confirms that a dashed fracture line shears off the **entire upper rim** of all four surviving branch runes on Side `b`, with a deep V-notch dipping immediately right of `b:03`.

Key verified findings (`replay_cat3751.py`):
1. **Structural proof on Side `a`:** Sign `a:02` (`-/5`) carries **five** surviving right twigs (`R = 5 > 3`), proving mathematically that in any 3-ætt Younger Futhark coordinate grid on Side `a`, **right = rune index (`1..6`) and left = ætt (`1..3`)**.
2. **Strict observed counts on Side `b` (`2/1, 3/2, 3/2, 3/3`):** Under the attested Bergen `3-2-1` standard (anchored directly on **`B13 Bryggen`**, Nordby 2018, p. 313: `kuþkifio / klim`), these minimum counts yield **`huuþ`** (not a standard Old Norse word). Across all six tested grid/orientation hypotheses (`biiþ`, `hbbm`, `huuþ`, `uiim`, `þuuh`), **`0 / 41`** match our R1/R3-clean Old Norse 4-rune lexicon (`ON_LEX_4_CLEAN`). Allowing only `+1` lost twig per side under `S1` (`32` candidates) likewise yields **`0 / 41`** hits.
3. **Full upper-rim damage uncertainty on Side `b`:** Allowing lost upper twigs (`b:02`: `L ∈ {2,3}, R ≥ 1` [11 runes]; `b:03`: `L = 3, R ≥ 2` [5]; `b:04`: `L = 3, R ≥ 2` [5]; `b:05`: `L = 3, R ≥ 3` [4]) yields **`1,100` admissible 4-rune strings** (`10.1` bits remaining uncertainty), containing **`17` competing genuine Old Norse words** (`arþr`, `auþr`, `foþr`, `hukr`, `koþr`, `krok`, `kruk`, `kurr`, `kuþr`, `roþr`, `rukr`, `surk`, `suþr`, `urþr`, `þorr`, `þorþ`, `þurr`). Under the uniform baseline (`ON_LEX_4_CLEAN`, `N = 41`), `exp_1100 = 0.6882`, `P(≥1) = 0.4976` (`49.8%`; Monte Carlo `N = 20,000`, `seed = 3751`: `mean = 0.6803`, `P(≥1) = 0.4943`). The apparent enrichment over uniform (`24.7×`) arises simply because `b:03–b:05` are locked into the 5-rune *f*-ætt `{u, þ, o, r, k}`, which concentrates high-frequency Old Norse endings (`-r`, `-þ`, `-k`) and common roots. With **17 simultaneous competing real words**, a lost opening (`b:01`), and no museum photograph, **`N B474` Side `b` must be classified as `TRAFFIC_CARD_ONLY`**.

---

## 2. Object Metadata, Source Verification & Catalogue Discrepancies

| Field | Verified Value |
|---|---|
| Siglum & Inventory | `N B474` (`Bergen 474`), Universitetsmuseet i Bergen `BRM 0/43757` |
| Findspot | Bryggen, Bergen, Norway (WGS84: `60.3974, 5.32341`) |
| Material & Form | Wood; chamfered / approx. octagonal cross-section tapering toward one end with short tenon at thick end, severely damaged at thick end (Nordby 2018, p. 341). RuneS/Runor label it *"Stäbchen"* / *"fyrkantig pinne"*. |
| Dating | Archaeological correlation: **ca. 1170** (James Knirk, reported in Nordby 2018, p. 341); RuneS/Runor broad range: `1100–1500` (Medieval). |
| Cross-catalogue IDs | RuneS Find No. `3428`; Runor UUID `905c04c4-41fc-485a-ad14-e3ec45530cd2`; SRDB URI `http://kulturarvsdata.se/uu/srdb/6752353d-861e-4166-8bf7-ae9543d3e744` |
| Photograph availability | **Drawing-only evidence.** No open-access museum photograph of `BRM 0/43757` is hosted on RuneS 3428 or Runor. All stroke counts are verified directly on 600 DPI renders of Nordby's autoptic drawing (2018, p. 341). |

### Four Documented Discrepancies Across Primary Catalogues

1. **Swapped face labels:** Nordby (2018, pp. 341–342) assigns `a` = `— -/3 -/5 (:)hunst͡yrþil`, `b` = `—? 2/1̣ 3/2̣ 3/2̣ 3/3̣`, `c` = `m m`, `d` = `m r͡r`. RuneS 3428 and Runor invert both pairs: **`§A`** = damaged branch runes (Nordby `b`), **`§B`** = `hunst=urþil` (Nordby `a`), **`§C`** = `m r=r` (Nordby `d`), **`§D`** = `m m` (Nordby `c`).
2. **Dotted `u` (`= y`) omitted in RuneS/Runor:** Nordby's 600 DPI drawing clearly shows a central dot inside the `u`-bow of the bind-rune **`t͡y`** (`a:07`), matching `/dýr-/` in `*húnsdýrðill`. RuneS 3428 and Runor omit the dot (`hunst=urþil`).
3. **Cross-section description:** RuneS/Runor describe a *"fyrkantig pinne"* (square stick), whereas Nordby's autopsy (p. 341) describes chamfered edges forming an approximately octagonal cross-section tapering toward one end with a short tenon.
4. **`tbmly` vs. `tblmy` omission on `a:01` (`-/3`):** Nordby (p. 342) expands `a:01 (-/3)` strictly as `‘{þ,i,m}’`, omitting **`l`** — yet directly beneath `B474` on the very same pages (pp. 342–343), **`B490 Bryggen`** (ca. 1150) carries the explicit futhark **`fuþork·hnias·tblmy*`** (`tblmy`, where position 3 of *t*-ætt is **`l`**!).

### Verified Primary Sources & SHA-256 Inventory

| File | Source | Bytes | SHA-256 |
|---|---|---:|---|
| `runesdb_3428.html` | RuneS entry 3428 (`runesdb.de/find/3428`) | 63,967 | `caca2f4b3aaf51021850e1bdb6957adaec7c869fdc4aadfa2b9f528a47c1dc62` |
| `runor_b474.html` | Runor entry `N B474` (`905c04c4-41fc-485a-ad14-e3ec45530cd2`) | 125,709 | `475da0b56218e69856bff7943ff977ec9e56dcd22ae7735aac795f931aedd33c` |
| `Nordby_2018_Lonnruner.pdf` | Nordby 2018, *Lønnruner* (shared cache), pp. 8, 180, 181 Fig. 59, 214 Fig. 74, 259 App. C, 313, 341–343 | 29,412,566 | `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0` |

---

## 3. First-Hand Epigraphic Audit (Nordby 2018, p. 341 at 600 DPI)

Full rune-by-rune coding appears in `cat3751_groups.tsv`.

- **Side `a` (clear-text R1 anchors & damaged prefix):**
  - `a:01` (`-/3`): 3 up-right `/` diagonal twigs only; left side sheared off → `{þ, i, m}` (`tbmlR`) or `{þ, i, l}` (`tblmR`, cf. `B490`).
  - `a:02` (`-/5`): 5 up-right `/` diagonal twigs only; left side sheared off → `{r, s, R}` (or `{r, s, R, k}` if a 6th twig was lost). **`R = 5 > 3` rules out `R = ætt` in any 3-ætt Younger Futhark.**
  - `a:02a` (`(:)`): short wedge/dot between `a:02` and `h`.
  - `a:03–a:11` (`hunst͡yrþil`): six-spoke `h`, `u`, short-twig `n`, short-twig `s` with thickened base, bind-rune **`t͡y`** (clear dot inside `u`-bow; R1: `t = /t, d/` representing `/d/` in *dýrðill*), `r`, **`þ`** (R1: `þ = /θ, ð/` representing `/ð/` in *dýrðill*), `i` (minor diagonal scratch), `l`.
  - Proposed nautical term (Aslak Liestøl / Nordby 2018, p. 342): **`*húnsdýrðill`** m. (gen. sg. of *húnn* "mast-top / block" + *dýrðill*, cf. Mod. Icel. *dirðill* "short tail", Norw. *dirl/dirdel* "something dangling" = wooden mast plug). This reading concerns **only** the ordinary runes on Side `a` and does not constrain the severed branch-rune sequence on Side `b`.
- **Side `b` (Nordby Fig. 74 p. 214, App. C p. 259: *kvistruner, a-form, midten*, `UT`):**
  - `b:01` (`—?`): single detached slanted stroke inside leftmost chipped cavity; no stave or count verifiable.
  - `b:02` (`2/1̣`): stave truncated at dashed top rim; `a-form` twigs: 2 down-left, 1 up-right (`/` diagonals, `L ≥ 2`, `R ≥ 1`).
  - `b:03` (`3/2̣`): stave truncated at dashed top rim; **deep V-notch dips immediately right of stave**; `a-form` twigs: 3 down-left, 2 up-right (`/` diagonals, `L = 3`, `R ≥ 2`).
  - `b:04` (`3/2̣`): stave truncated at dashed top rim; `a-form` twigs: 3 down-left, 2 up-right (`/` diagonals, `L = 3`, `R ≥ 2`).
  - `b:05` (`3/3̣`): stave truncated at dashed top rim; `a-form` twigs: 3 down-left, 3 up-right (`/` diagonals, `L = 3`, `R ≥ 3`).
- **Sides `c` and `d` (no drawing published in Nordby 2018, p. 341):** text-only `m m` and `m r͡r`; uninterpreted and provide no constraint on Side `b`.

---

## 4. Attested Coordinate Grids & Exhaustive Analysis

Ground-truth control verified on **`B13 Bryggen`** (ca. 1250; Nordby 2018, p. 313): `a:1–8` (`3/6 3/2 3/3 3/6 2/3 3/1 2/3 3/4`) → **`kuþkifio`** and `b:9–12` (`3/6 1/4 2/3 1/3`) → **`klim`** (confirming Bergen `3-2-1, L=ætt, R=pos`, `tbmlR`), while `B490` (pp. 342–343) confirms `tblmy` was also known at Bryggen.

### 4.1 Strict Minimum Counts on Side `b` (`2/1, 3/2, 3/2, 3/3`)

| System ID | Ætt Order | Side Mode | Order | Decoded | In `ON_LEX_4_CLEAN` | Status |
|---|---|---|---|---|---|---|
| `S1_STD_321_LR_tbmlR` | `3-2-1` | `L=ætt, R=pos` | fwd | `huuþ` | `False` | Attested Bergen standard (cf. `B13`) |
| `S1b_STD_321_LR_tblmR` | `3-2-1` | `L=ætt, R=pos` | fwd | `huuþ` | `False` | Attested Bergen variant (cf. `B490`) |
| `S2_ASC_123_LR_tbmlR` | `1-2-3` | `L=ætt, R=pos` | fwd | `hbbm` | `False` | Later Icelandic / *Isruna* |
| `S3_STD_321_RL_tbmlR` | `3-2-1` | `R=ætt, L=pos` | fwd | `biiþ` | `False` | Ruled out on Side `a` by `R = 5` |
| `S4_ASC_123_RL_tbmlR` | `1-2-3` | `R=ætt, L=pos` | fwd | `uiim` | `False` | Ruled out on Side `a` by `R = 5` |
| `S5_STD_321_LR_retrograde` | `3-2-1` | `L=ætt, R=pos` | retro | `þuuh` | `False` | Negative control (retrograde) |

### 4.2 Upper-Rim Twig-Loss & Multiple-Testing Quantification

Against the R1/R3-clean 4-rune Younger Futhark lexicon **`ON_LEX_4_CLEAN`** (`N = 41` indisputable entries, zero dotted runes, zero starred forms; `YF_16^4 = 65,536`, `p_single = 0.000626`):

| Regime | Candidates (`K`) | Observed Hits | Uniform Expected | Exact `P(≥ 1)` | MC (`N = 20,000`, `seed = 3751`) |
|---|---:|---:|---:|---:|---|
| Strict unique (`S1–S5`) | `5` | `0` | `0.00313` | `0.00312` | — |
| `S1` `+1` twig per side | `32` | `0` | `0.0200` | `0.0198` | — |
| `S1` full top-loss (`L ≥ L_min, R ≥ R_min`) | `1,100` (`10.1` bits) | `17` | `0.6882` | `0.4976` | `mean = 0.6803`, `P(≥1) = 0.4943` |
| `S2` (`1-2-3`) full top-loss | `480` | `0` | — | — | — |

The **17 competing `S1` full top-loss hits** are: `arþr`, `auþr`, `foþr`, `hukr`, `koþr`, `krok`, `kruk`, `kurr`, `kuþr`, `roþr`, `rukr`, `surk`, `suþr`, `urþr`, `þorr`, `þorþ`, `þurr`. Note carefully why the ratio `17 / 0.6882 = 24.7×` does **not** prove any single reading: **all 1,100 admissible strings lock `b:03–b:05` into the 5-rune *f*-ætt `{u, þ, o, r, k}`**, which packs common Old Norse endings (`-r`, `-þ`, `-k`) and *f*-ætt roots. Without syntactic context, an intact opening (`b:01`), or a museum photograph of the broken rim, no criterion isolates one word among 17 competing candidates (plus unattested or inflected/name forms outside `ON_LEX_4_CLEAN`).

---

## 5. Prior-Work Statement & Reproducibility

- **Prior-work state:** Published transcription and autoptic drawing appear in Nordby (2018, pp. 180, 181 Fig. 59, 214 Fig. 74, 259 App. C, 341–342), with catalogue records in RuneS (`3428`) and Runor (`N B474`). This assessment adds (1) documentation of four concrete catalogue discrepancies between Nordby and RuneS/Runor (swapped face labels, omitted `y`-dot, cross-section shape, and `tbmly` vs. `tblmy` on `a:01`), (2) the `R = 5 > 3` proof ruling out `R = ætt` on Side `a`, and (3) a deterministic combinatorial and look-elsewhere negative proof anchored on `B13 Bryggen`.
- **Reproducibility:** Run `python replay_cat3751.py` and `python verify_cat3751.py` from the packet directory (Python 3 stdlib only). Both scripts exit `0` and confirm exact parity with `cat3751_verified.json` and `cat3751_groups.tsv`.

---

## 6. References

- Nordby, K. Jonas. 2018. *Lønnruner: Kryptografi i runeinnskrifter fra vikingtid og middelalder*. PhD dissertation, University of Oslo. (pp. 8, 165–181, Fig. 59 p. 181, Fig. 74 p. 214, App. C p. 259, `B13` p. 313, `B474` pp. 341–342, `B490` pp. 342–343.)
- RuneS — *Runic Writing in the Germanic Languages*, Göttingen Academy of Sciences and Humanities: Find No. `3428` (`N B474`, `BRM 0/43757`).
- Runor / Samnordisk runtextdatabas (Riksantikvarieämbetet & Uppsala universitet): `N B474` (`905c04c4-41fc-485a-ad14-e3ec45530cd2`).
