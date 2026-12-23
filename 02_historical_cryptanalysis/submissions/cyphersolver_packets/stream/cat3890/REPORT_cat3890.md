# Epigraphic and Combinatorial Analysis of the Repslagaren Cattle Bone, Lund (DR EM85;460A)

- **Catalogue ID:** `cat3890`
- **Object:** Cattle bone (fragmented lumbar vertebra transverse process), excavated in 1969 at Kvarteret Repslagaren 22, Lund, Scania, Sweden (Kulturen, Lund, **KM 61277:331**)
- **Corpus Signa:** **DR EM85;460A** (*Samnordisk runtextdatabas* / *Runor*), **DK SkL 30** (*Skåne, Lund 30*)
- **Date:** 13th century (archaeological context; Nordby 2018: 288, citing Jansson 1970: 111); *Runor* gives broadly Middle Ages (1100–1500)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (complete 1400 DPI stroke inventory, Face A vs Face B bijection knockout proof, uniform binary-rule refutation, and hybrid binary/shift negative proof; no attested Scandinavian system produces a connected reading)
- **Author / Analysis:** Google Gemini (via Google Antigravity)
- **License:** MIT License (see `LICENSE`)

---

## 1. Prior-Work Status and Scope

The bone was published by Sven B. F. Jansson (1970: 111–112) without an interpretation; Erik Moltke (1985: 457, 460) identified the signs on Face B as "secret runes" without proposing a reading; K. Jonas Nordby (2018: 214, 260, 288–289) catalogued both faces, placed `B02` provisionally in Appendix C (`Avdeling 6`, *a-form, lav/høy*, remarking *"Vel helst runelignende tegn"*), and left Face B unread. *Runor* transcribes Face A as `tutaþorere` and Face B as `æ????ra???`. This packet performs a 1400 DPI visual stroke audit of Jansson's drawing, proves mathematically that Face B cannot be a 1-to-1 whole-form substitution of Face A in either direction, documents why a uniform two-coordinate binary rule fails on `B06`–`B07`, and tests all attested binary grids and Younger Futhark shifts.

---

## 2. Verified Sources and SHA-256 Digests

Raw PDFs and HTML metadata snapshots are excluded from this packet mirror. **Note:** Jansson's original 1970 museum yearbook PDF at `kulturen.com` returned HTTP 403 and was skipped without bypassing; no public museum photograph is attached to the *Runor* or *Runinskrifter.net* records. Every stroke judgment below therefore relies strictly on Sven B. F. Jansson's published drawing reproduced in Nordby (2018: 289), inspected at 800–1400 DPI, plus Nordby's Appendix C detail (p. 260).

| File | Bytes | SHA-256 | Provenance / Scope |
| --- | ---: | --- | --- |
| `Nordby_2018_Lonnruner.pdf` | 29,412,566 | `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0` | K. Jonas Nordby (2018), *Lønnruner*, pp. 214 (fig. 74), 260 (App. C `DR EM85;460Ab r.2`), 288–289 (catalogue entry + Jansson 1970: 112 drawing). |
| `runor_em85_460a.html` | 131,582 | `050008ba571447e821e715d53dabab35a74926184a7f60746e5b64d1dd772a75` | *Runor* (RAÄ / Uppsala University) record for `DR EM85;460A`. |
| `runinskrifter_em85_460a.html` | 8,413 | `e8554926ab51c8f651382b307f1d0a4b7a43ec7a351f1b143f7d2880f9784d3d` | *Runinskrifter.net* metadata record derived from *Samnordisk runtextdatabas*. |

---

## 3. Stroke-by-Stroke Inventory (10 A + 10 B = 20 Units)

The complete unit table is in `cat3890_groups.tsv`. Key 1400 DPI epigraphic observations:

### Face A (Clear-Text Anchor: `tutaþorere`, 10 Runes)
- **A01 `t` (`ᛏ`), A03 `t` (`ᛏ`):** Long-branch `t` (`/t, d/`), strictly distinct from **A05 `þ` (`ᚦ`)** (`/θ, ð/`).
- **A02 `u`, A04 `a` (`ᛆ` single left twig), A06 `o` (`ᚮ` medieval Danish two left-downward twigs), A07 `r` (`ᚱ`), A08 `e` (`ᛂ` dotted `i`), A09 `r` (`ᚱ`), A10 `e` (`ᛂ`).**
- Exact repetition signature: **`[0, 1, 0, 2, 3, 4, 5, 6, 5, 6]`** (7 distinct symbols: `A01=A03`, `A07=A09`, `A08=A10`).

### Face B (10 Visually Distinct Positions: `æ****ra***`)
- **B01 (`æ`, `ᛅ`):** Leaning stave with 1 crossing diagonal rising L→R (binary count `1/1` if split across stave).
- **B02 (`*`):** Leaning stave with **2 lower-left rising twigs** (outer slightly detached) and **3 upper-right rising twigs** (topmost barely meeting stave) → `2/3` (alternative segmentation `1/3` or `2/2`). Nordby (2018: 260, App. C) files `r.2` under *a-form, lav/høy* with the explicit caveat *"Vel helst runelignende tegn"* ("probably rather rune-like signs").
- **B03 (`*`):** Double-sided bellows sign (*belgtegn*): 1 vertical stave with **1 left arc + 1 right arc** (`1/1`, visually a double-bellied thorn; cf. DR 246 B08).
- **B04 (`*`):** Vertical stave with 2 downward top branches (`ᛏ` = `t`) and 1 rising crossing diagonal across lower-mid (`æ`); symmetric total `2/2`, or bind-rune `t͡æ`.
- **B05 (`*`):** Slightly curved stave with 2 downward top branches (`ᛏ` = `t`) and 2 parallel rising crossing bars across mid-stave (`ø`/`ᚯ`); symmetric total `3/3`, or bind-rune `t͡ø`.
- **B06 (`r`, `ᚱ`):** Unambiguous clear ordinary `r` matching `A07`/`A09`. Non-binary.
- **B07 (`a`, `ᛆ`):** Unambiguous clear short-twig `a` matching `A04`: 1 left twig, **0 right twigs** (`1/0`). Out of bounds in every binary ætt grid.
- **B08 (`*`):** Complex multi-branch compound: vertical stave with a 4-rayed upper star (`m`/`t` elements: up-left, up-right, mid-down-left, mid-down-right) plus 1 lower-left twig and 1 lower-right twig (clearly lower than left). Symmetric total `3/3`.
- **B09 (`*`):** Vertical stave with an upper crossing `/` bar (`æ`) above a lower crossing `×` (`h`/`ᚼ`). Symmetric total `3/3`.
- **B10 (`*`):** Vertical stave with 2 downward top branches (`ᛏ` = `t`) and 2 downward-splaying lower branches (`ᛦ` = `ʀ`/`y`), visually resembling DR 246 `A12` (`t͡?`). Symmetric total `2/2`, or bind-rune `t͡ʀ`/`t͡y`.

---

## 4. Quantitative & Combinatorial Analysis (`replay_cat3890.py`)

### 4.1 Whole-Form Bijection Test Against Face A (`tutaþorere`)
- Face A has **7 distinct symbols** with canonical pattern **`[0, 1, 0, 2, 3, 4, 5, 6, 5, 6]`** (L→R) and **`[0, 1, 0, 1, 2, 3, 4, 5, 6, 5]`** (R→L).
- Face B has **10 visually distinct whole forms**, canonical pattern **`[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`**.
- **Result:** A fixed 1-to-1 monoalphabetic whole-form substitution mapping Face A to Face B is **mathematically impossible** in either reading direction (`False` / `False`).
- **Face A Caesar-shift check (60 trials):** All 15 non-zero shifts of `tutaþoriri` (`e → i`) across `tbmlʀ` and `tblmʀ` in both directions (`L→R`, `R→L`) produce **0 hits** against a 27-word 4-letter Old Norse/Old Danish reference lexicon (`bþbsorkaka` through `sfsiuþonon`).

### 4.2 Uniform Binary-Rule Refutation & Hybrid Literal+Binary Sweep
- **Uniform 2-coordinate branch-count rule:** **FAILS** unconditionally on **B06** (plain `r`, non-binary) and **B07** (plain short-twig `a` = `1/0`, zero right twigs out of bounds in every 3-ætt grid `{1..3} × {1..6}`).
- **Hybrid sweep (literal `B01=æ, B06=r, B07=a` + remaining 7 signs as binary `L/R`):** Testing **48 trials** (4 attested grids `{3-2-1, 1-2-3} × {tbmlʀ, tblmʀ}` × 2 side orders `{L=ætt, R=ætt}` × 2 directions × 3 `B02` counts `{2/3, 1/3, 2/2}`):
  - Yields **32 distinct 10-rune strings**, because `B03 (1/1)`, `B04 (2/2)`, `B05 (3/3)`, `B08 (3/3)`, `B09 (3/3)`, and `B10 (2/2)` are all left–right symmetric (`k/k`) and collapse under `L↔R` swaps to at most 3 runes (`{t, n, þ}` in `3-2-1`; `{f, n, m}` or `{f, n, l}` in `1-2-3`).
  - Representative `L→R` outputs (`B02 = 2/3`): `æitnþraþþn` (`3-2-1`), `æifnmrammn` (`1-2-3 tbmlʀ`), `æifnlralln` (`1-2-3 tblmʀ`).
  - **Lexicon hits:** **0 / 48 (`0.0%`)** against the 27-word 4-letter reference lexicon (uniform random expectation across `48 × 7 = 336` 4-gram windows over 16-rune Younger Futhark is `0.14`, exact `0.1384`).

### 4.3 Bind-Rune / Compound Ambiguity
Several signs visually contain recognizable medieval rune components (`B04`: `t͡æ`; `B05`: `t͡ø`; `B09`: `æ` + `h`/`×`; `B10`: `t͡ʀ`/`t͡y`), while `B02` and `B08` combine irregular or detached strokes. Without an attested parallel glossing any of the compound forms, or a lighting-controlled photograph resolving the faint lower-left cut on `B02` and the overlapping junctions on `B08`, component ordering remains unconstrained.

---

## 5. Conclusion

**DR EM85;460A (`KM 61277:331`)** cannot be solved from the published drawing under any standard Scandinavian binary grid, uniform branch-count rule, Younger Futhark shift, or whole-form bijection with Face A (`tutaþorere`). It is therefore classified honestly as **`TRAFFIC_CARD_ONLY`**. High-resolution raking-light photography from Kulturen in Lund (especially of `B02` and `B08`) would be required to verify detached incisions and rule out accidental scratches before re-testing compound bind-rune readings.

---

## 6. References

- Jansson, Sven B. F. (1970). "Två nyfunna runben från Lund." *Kulturens årsbok 1970*: 111–112. (Drawing reproduced in Nordby 2018: 289; online PDF at Kulturen returned HTTP 403 and was not accessed.)
- Moltke, Erik (1985). *Runes and Their Origin, Denmark and Elsewhere*. Copenhagen. (pp. 457, 460.)
- Nordby, K. Jonas (2018). *Lønnruner. Kryptografi i runeinnskrifter fra vikingtid og middelalder*. PhD thesis, University of Oslo. (pp. 214, 260, 288–289.)
