# Sö NOR1997;26 (Edeby, Ludgo parish, Södermanland) — Epigraphic & Cryptanalytic Assessment

**License:** MIT License (see `LICENSE`, Copyright (c) 2026).  
**Verdict:** **`TRAFFIC_CARD_ONLY`** (underdetermined fragment; no uniquely defensible connected interpretation).  
**Catalogue ID:** `cat3755` | **RuneS Find No.:** `6228` | **Siglum:** `Sö NOR1997;26`, Face B  
**Attribution:** Analysis prepared with assistance from Google Gemini (via Google Antigravity).

---

## 1. Executive Summary

The Edeby rune-stone fragment (**Sö NOR1997;26**, discovered 1957, first published by Helmer Gustavson in *Nytt om runer* 12, 1997 publ. 1998, p. 26) preserves two partial lines of conventional Viking Age long-branch runes on Face A (`... ...isþi : s-a... / ...þ iftiR : fr...`) and eight rune positions on the unframed narrow Face B: four downward-slanting bilateral coordinate runes (*kvistruner*, Nordby's *t-form, midten* type), three complete ordinary long-branch runes (`r`, `s`, `b`), a possible faint high dot `(·)` after `s`, and one clipped vertical stave at the oblique right break.

Direct visual comparison of **Ivar Schnell's 1957 museum photographs** (Sörmlands museum / RuneS IIIF 16627, 16628, 16629, CC BY) aligned against **Gustavson (1998a, p. 26)**, **Bianchi (2010, p. 126)**, and **Nordby (2018, p. 385)** confirms every preserved stroke:
- `b:01` = **3/2** (`u` under the attested Södermanland 3-2-1 coordinate grid)
- `b:02` = **2/2** (`n`; intact stone above upper-left branch rules out a 3rd left twig)
- `b:03` = **2 clear left + 1 diffuse/eroded upper-left / 2 clear right** (`3̣/2 u` preferred by Nordby vs. `2/2 n` flagged as uncertain by Gustavson and Bianchi; both top-left and top-right corners meet a chipped/spalled upper rim where upper twigs could have been lost)
- `b:04` = **3/2** (`u`, unanimous across all three examinations)
- `b:05–b:08` = **`rs(·)b?—`** (long-branch `r`, angular zig-zag `s`, very uncertain faint pit/dot `(·)` noted only by Nordby, long-branch `b`, and a clipped vertical stave at the fracture).

Exhaustive evaluation across six documented coordinate-grid hypotheses (`S1`, `S1b` *tblmR* variant, `S2` ascending 1-2-3, `S3`/`S4` swapped twig sides, and `S5` retrograde control), anchored against **Sö 167 Landshammar** (`1/1 3/6 3/2 3/3 = tkuþ`), confirms that neither **`—unuurs(·)b?—`** nor **`—unnurs(·)b?—`** yields a uniquely defensible connected Runic Swedish phrase. Exact look-elsewhere quantification (`replay_cat3755.py`) shows that even against a conservative benchmark of just **44 attested 3-grams and 5 attested 4-grams**, a random 4-rune Younger Futhark string produces a fragment hit with **`p = 0.0200`** (`1,310 / 65,536`; Monte Carlo `N = 50,000`, `seed = 3755`: `0.02006`), rising to **`16.6%`** (`0.1662`; MC `0.16578`) across `K = 9` upper-twig-loss candidates for `b:03` and **`38.4%`** (`0.3836`) if a single editorial vowel `'a'` may be inserted. Consequently, **`Sö NOR1997;26` Face B is classified honestly as `TRAFFIC_CARD_ONLY`**.

---

## 2. Object Metadata, Provenance & Primary-Source Verification

| Field | Verified Value |
|---|---|
| Siglum | `Sö NOR1997;26` |
| Findspot | Edeby, Ludgo socken, Rönö härad, Södermanland, Sweden (WGS84: `58.9213, 17.05`) |
| Material & dimensions | Dark grey fine-grained gneiss with quartz and mica; `58 × 29 × 18 cm`, rune height `18 cm` (Gustavson 1998a, p. 26; RuneS 6228) |
| Discovery & inspections | Found 1957 in house foundation wall (ATA `4856/57`, Ivar Schnell); Runverket inspection August 1996 (Gustavson 1998a, p. 26); Bianchi autopsy `2008-08-08` (Bianchi 2010, p. 126 n. 8); Nordby autopsy (Nordby 2018, p. 385) |
| Publication-date note | First published in *Nytt om runer* 12 (1997, publ. 1998), p. 26. Note that Bianchi (2010, p. 126) writes *"tjugo år senare"* ("twenty years later"), a minor slip for the **forty-year** interval between 1957 and 1997/1998. |
| Dating | RuneS archaeological range: `725–1100` (Late Viking Age). Bianchi (2010, p. 152) tentatively estimates Gräslund style **`RAK?`** based on the two horizontal framed rows on Face A (cf. Sö 134 Ludgo). |
| Cross-catalogue IDs | RuneS Find No. `6228`; Runor UUID `256c463b-57fa-414d-9dc5-75c87856e34f`; SRDB URI `http://kulturarvsdata.se/uu/srdb/2ed77761-7ee1-47aa-a032-8c3537693275`; FMIS `10034801880001`; RAÄ `Ludgo 188` |

### Verified Primary Sources & SHA-256 Inventory

Raw downloads were kept strictly outside the mirrored packet directory; SHA-256 digests were computed directly from the inspected files:

| File | Source | Bytes | SHA-256 |
|---|---|---:|---|
| `runesdb_6228.html` | RuneS entry 6228 (`runesdb.de/en/find/6228`) | 75,929 | `7955868950df87030edd17f2f4c0eab0b7e853c377cb0f9b48247994bd678c28` |
| `NoR12-1997.pdf` | Gustavson 1998a, *Nytt om runer* 12 (1997, publ. 1998), p. 26 | 10,846,925 | `ab2413e4308323a29f3e83eaf263ce478f8afda9db97af5bceaf3fef79ad5ad1` |
| `Bianchi_2010_FULLTEXT03.pdf` | Bianchi 2010, *Runor som resurs*, pp. 20, 126, 141, 152, 154, 155, 157, 253 | 5,293,932 | `46d59cff3fe943a6828b5ab7716bc76d3ba62658920601de5ce8b1556c98e83e` |
| `runes_16627_sideA.jpg` | Sörmlands museum photo, Ivar Schnell (1957), Side A (CC BY) | 520,478 | `fe04118c884ca15124ea8a915320a43f6abf56b83848d00757a2ac6c5b280552` |
| `runes_16628_sideB.jpg` | Sörmlands museum photo, Ivar Schnell (1957), Side B (CC BY) | 432,856 | `e511ba827f67c6a19b4dd59dcb2fa12794c6121b79d567e2f6f7b9951317fc75` |
| `runes_16629_sideAB.jpg` | Sörmlands museum photo, Ivar Schnell (1957), Sides A & B (CC BY) | 475,085 | `9dba3f9750533211ce4d857af6b94c85a34b8b0aa09b0014685a9c5d569c2ca6` |
| `Nordby_2018_Lonnruner.pdf` | Nordby 2018, *Lønnruner* (shared cache), pp. 9, 180, 181 Fig. 59, 214 Fig. 74, 258 App. C, 269, 385 | 29,412,566 | `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0` |

Note: Ivar Schnell's original 1957 archival protocol (`ATA 4856/57`, cited by Bianchi 2010, p. 126 as differing slightly from Gustavson's reading) is offline in ATA Stockholm and was not independently accessed; the photographs reproduced on RuneS (`16627–16629`) were inspected directly at full `1500 × 1500` resolution.

---

## 3. First-Hand Visual Epigraphic Audit

### 3.1 Face A Clear-Text Orthographic Anchors (Rule R1)

Rotating `runes_16627_sideA.jpg` 90° counter-clockwise aligns both framed rows upright left-to-right:
- Row 1: `...isþi : s-a...` (`[r]æisþi s[t]æ[in]`) — clear `þ` at `a:03` (`[r]æisþi`, `/θ, ð/`), colon divider `:` (`a:04a`), damaged stave `a:06` showing no clear `t` branches (confirming Gustavson 1998a, p. 26).
- Row 2: `...þ iftiR : fr...` (`... æftiR ...`) — clear `þ` bow at left break (`a:08`), unambiguous downward-branched **`t`** at `a:11` (`iftiR`, `/t, d/` — strictly distinct from `þ`), palatal `R` (`a:13`), colon divider `:` (`a:13a`), and clear long-branch `f` (`a:14`) + `r` (`a:15`).

These clear-text anchors enforce **strict `t` (`/t, d/`) vs. `þ` (`/θ, ð/`) vs. `b` (`/b, p/`) separation** on Face B.

### 3.2 Face B Visual Audit (Aligned Photo vs. Published Drawings)

Rotating `runes_16628_sideB.jpg` 90° clockwise aligns the narrow face upright left-to-right, matching **Gustavson (1998a, p. 26)** directly and **Nordby (2018, p. 385)** when rotated identically. Full rune-by-rune details are recorded in `cat3755_groups.tsv`. Key findings:

1. **`b:01` (`3/2` → `u`):** Complete vertical stave; three deep downward-slanting branches on the left, two clear downward-slanting branches on the right. Unanimous across all three scholars.
2. **`b:02` (`2/2` → `n`):** Complete stave; two clear downward-slanting branches on each side. The intact stone surface immediately above the upper-left branch excludes a third left branch. Unanimous.
3. **`b:03` (`3̣/2 u` vs. `2/2 n`, or lost upper twigs):** Two crisp lower-left branches and two crisp right branches. Above the middle-left branch lies a **diffuse, shallow diagonal depression right along a chipped/spalled dip in the upper rim** (drawn dashed by Gustavson 1998a, p. 26; drawn slightly shortened/weak and marked `3̣/2` by Nordby 2018, p. 385; marked `3/2ụ` by Bianchi 2010, p. 126, who adds that additional twigs could equally well have been lost). Notice that the upper rim also dips slightly on the right between `b:03` and `b:04`, so upper-branch loss on *either* side cannot be ruled out purely from the photograph.
4. **`b:04` (`3/2` → `u`):** Three clear left downward branches and two clear right downward branches. Unanimous across all three scholars.
5. **`b:05` (`r`), `b:06` (`s`), `b:07` (`b`):** Unambiguous Younger Futhark long-branch `r` (matching `a:15`), angular zig-zag `s` (matching `a:02`), and long-branch `b` (lower bow crisp, upper bow shallower near the curved rim — **never `þ`**).
6. **`b:06a` (`(·)`):** Small dark circular pit high between `s` and `b`. Nordby (2018, p. 385) transcribes `rs(·)b?—` as a possible weak interpunct; Gustavson and Bianchi do not mark it. Because Face A uses double-dot colons (`:`) and the gneiss surface is pitted, this mark remains very uncertain.
7. **`b:08` (`?` / `—`):** Lower portion of a vertical stave clipped by the oblique right fracture; no branches survive (`16` Younger Futhark values remain formally possible).

No framing lines appear on Face B (Bianchi 2010, p. 126), and neither end of the preserved fragment can be shown to be the original beginning or end of the inscription.

---

## 4. Attested Coordinate-Rune Systems & Södermanland Context

Following **Nordby (2018, pp. 165–181, 214 Fig. 74, 258 App. C, 370–383)** and **Bianchi (2010, pp. 141, 152, 154, 155, 157)**, the Edeby fragment belongs to the dense Rönö härad cluster of early Late Viking Age runestones (styles `RAK`, `Fp`, `Pr1`) bearing non-standard scripts (*koordinatrunor*, *stavlösa runor*, *samstavsrunor*, *runkryss*). In particular, Ludgo parish alone hosts three such monuments (`Sö 137 Aspa`, `Sö 140 Korpbron`, and `Sö NOR1997;26 Edeby`).

Across all interpretable Södermanland coordinate-rune inscriptions (`Sö 112`, `Sö 164`, `Sö 167`, `Sö 170`, `Sö 352`, `Sö 367`), **the ætt count appears on the left of the stave** (Bianchi 2010, p. 141) using the **reversed Younger Futhark division**:
- **3** (f-ætt): `f(1) u(2) þ(3) o/ą(4) r(5) k(6)`
- **2** (h-ætt): `h(1) n(2) i(3) a(4) s(5)`
- **1** (t-ætt): `t(1) b(2) m(3) l(4) R(5)` (variant `tblmR` swaps positions 3 and 4 only)

Verified against **Sö 167 Landshammar** (Nordby 2018, p. 378), `1/1 3/6 3/2 3/3` decodes directly to **`tkuþ`** in `dræng góðan` (`t ri k ·k u þ an`). Crucially, `tbmlR` and `tblmR` produce **identical** outputs for all observed counts (`3/2`, `2/2`, `1/2`) and for all nine `b:03` upper-twig-loss candidates (`L ∈ {2, 3}`, `R ≥ 2`).

Nordby (2018, Fig. 74 p. 214, App. C p. 258) classifies `Sö NOR1997;26b` as *kvistruner, t-form, midten* (**`UT`** = uninterpreted, 4 examples), alongside `*A65`, `*B361`, `*Sö 170`, and `*Sl 9b`.

---

## 5. Exhaustive Combinatorial Analysis & Look-Elsewhere Quantification

`replay_cat3755.py` enumerates all six documented coordinate-grid and orientation hypotheses (`S1`, `S1b`, `S2` ascending 1-2-3, `S3`/`S4` swapped twig sides, and `S5` retrograde branch order):

| System ID | Ætt Order | Side Mode | Order | `b:03 = 3/2` | `b:03 = 2/2` | Status |
|---|---|---|---|---|---|---|
| `S1_STD_321_LR_tbmlR` | `3-2-1` | `L=ætt, R=pos` | forward | `unuursb` | `unnursb` | Attested Södermanland standard |
| `S1b_STD_321_LR_tblmR` | `3-2-1` | `L=ætt, R=pos` | forward | `unuursb` | `unnursb` | Identical on observed counts |
| `S2_ASC_123_LR_tbmlR` | `1-2-3` | `L=ætt, R=pos` | forward | `bnbbrsb` | `bnnbrsb` | Later Icelandic/*Isruna* (non-Sö) |
| `S3_STD_321_RL_tbmlR` | `3-2-1` | `R=ætt, L=pos` | forward | `iniirsb` | `innirsb` | Sensitivity (cf. `*A216a2`) |
| `S4_ASC_123_RL_tbmlR` | `1-2-3` | `R=ætt, L=pos` | forward | `iniirsb` | `innirsb` | Sensitivity (asc. + swapped) |
| `S5_STD_321_LR_retrograde` | `3-2-1` | `L=ætt, R=pos` | retrograde | `uunursb` | `unnursb` | Negative control (conflicts w/ `rsb`) |

Under `S1`, allowing upper-twig loss on damaged `b:03` (`L ∈ {2, 3}`, `R ≥ 2` within the 16-rune Younger Futhark) produces **9 valid candidates**: `unnu`, `uniu`, `unau`, `unsu`, `unuu`, `unþu`, `unou`, `unru`, `unku` (+ `rsb` + 16 options for `b:08` = **144** 8-rune strings). Across the entire 16-rune space for `b:03` and `b:08`, `S1` spans **256** 8-rune strings; across `S1–S5` with `b:03 ∈ {3/2, 2/2}` there are **7 unique 4-rune branch prefixes** (`bnbb`, `bnnb`, `inii`, `inni`, `unnu`, `unuu`, `uunu`) and **112** 8-rune strings. Each 8-rune string admits `2^7 = 128` internal word-boundary segmentations (including toggling the uncertain `b:06a` dot).

### Philological & Orthographic Assessment of Core `S1` Candidates

- **`—unuurs(·)b?—` (`b:03 = 3/2`, Nordby's preference):** `unuu` is **not** an attested standalone Runic Swedish word. Attempting to split it as e.g. `[s]unu u-` ("sons ...") or `[s]un u[a]r` ("son was ...") forces supplying lost context letters and (in the second case) an omitted vowel `a` in `uar`, while still leaving `s(·)b?—` unresolved.
- **`—unnurs(·)b?—` (`b:03 = 2/2`, Gustavson/Bianchi alternative):** `unnu` matches Old East Norse *unnu* (3pl pret. of *vinna*, "won/worked", or oblique of personal name *Unna*), or a clipped fragment such as `[k]unnu` / `[G]unnu` / `[G]unnur` (with `b:05 r`). However, the trailing `rs(·)b?—` (whether read continuously, as `…r sb[…]` e.g. *spakR* / *spiall*, or split at the very uncertain dot as `…s · b[…]`) yields multiple competing fragments with zero syntactic closure.
- **Note on alternative-system coincidence:** Under `S3`/`S4` (swapped twig sides) with `b:03 = 2/2`, `b:01–b:04` spells `inni` (a real ON/OSw word, "inside"). This demonstrates directly how easily short 4-rune strings collide with real lexicon entries across unverified system toggles.

### Multiple-Testing / Look-Elsewhere Rates (Exact & Monte Carlo)

Against a deliberately tiny benchmark of **5 attested 4-rune words** (`sunu`, `runu`, `kunu`, `unnu`, `munu`) and **44 attested 3-rune Runic Swedish stems/substrings** (`replay_cat3755.py`):

| Metric | Exact Value | Monte Carlo (`N = 50,000`, `seed = 3755`) |
|---|---:|---:|
| Single random 4-rune YF string hits 4-gram | `5 / 65,536 = 0.000076` | — |
| Single random 4-rune YF string hits 3- or 4-gram | `1,310 / 65,536 = 0.019989` (2.0%) | `0.02006` |
| Single random string allowing 1 `'a'`-vowel insertion | `0.052338` (5.2%) | — |
| Family-wise hit probability, `K = 2` (`unuu` vs. `unnu`) | `0.0396` (4.0%) | — |
| Family-wise hit probability, `K = 9` (`b:03` upper rim loss) | `0.1662` (16.6%) | `0.16578` |
| Family-wise hit probability, `K = 16` (`b:03` full YF) | `0.2761` (27.6%) | — |
| Family-wise hit probability, `K = 9` + 1 `'a'` insertion | `0.3836` (38.4%) | — |

Because the full Runic Swedish lexicon contains orders of magnitude more than 44 3-grams and 5 4-grams, the true collision rate for finding *some* plausible fragment is far higher than `16.6%`. An interpretation cannot be elevated above **`TRAFFIC_CARD_ONLY`** on the surviving 8-rune fragment alone.

---

## 6. Prior-Work Statement & Reproducibility

- **Prior-work state:** Published transcription and drawings already exist in Gustavson (1998a, p. 26), Bianchi (2010, p. 126), and Nordby (2018, p. 385), with catalogue records in RuneS (`6228`) and Runor (`Sö NOR1997;26`). All three first-hand examinations explicitly leave Face B uninterpreted. This report adds (1) aligned full-resolution visual verification against Ivar Schnell's 1957 Sörmlands museum photographs, (2) a documented correction to Bianchi's minor "tjugo år" prose slip, (3) a deterministic `S1–S5` + *tblmR* combinatorial audit anchored on `Sö 167`, and (4) explicit exact and Monte Carlo look-elsewhere quantification confirming underdetermination.
- **Reproducibility:** Run `python replay_cat3755.py` and `python verify_cat3755.py` from the packet directory (Python 3 stdlib only, zero external dependencies). Both scripts exit `0` and verify exact parity with `cat3755_verified.json` and `cat3755_groups.tsv`.

---

## 7. References

- Bianchi, Marco. 2010. *Runor som resurs: Vikingatida skriftkultur i Uppland och Södermanland*. Runrön 20. Uppsala: Uppsala universitet. (pp. 20, 126, 141, 152, 154, 155, 157, 253.)
- Gustavson, Helmer. 1998a. "Verksamheten vid Runverket i Stockholm." *Nytt om runer* 12 (1997, publ. 1998): 24–31. (Edeby: p. 26.)
- Nordby, K. Jonas. 2018. *Lønnruner: Kryptografi i runeinnskrifter fra vikingtid og middelalder*. PhD dissertation, University of Oslo. (pp. 9, 165–181, Fig. 59 p. 181, Fig. 74 p. 214, App. C p. 258, p. 269, pp. 370–383, p. 385.)
- RuneS — *Runic Writing in the Germanic Languages*, Göttingen Academy of Sciences and Humanities: Find No. `6228` (`Sö NOR1997;26`), with Sörmlands museum photographs by Ivar Schnell (1957, CC BY).
- Runor / Samnordisk runtextdatabas (Riksantikvarieämbetet & Uppsala universitet): `Sö NOR1997;26` (`256c463b-57fa-414d-9dc5-75c87856e34f`).
