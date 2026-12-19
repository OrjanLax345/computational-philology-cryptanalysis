# Sortie 06 — Hunt 6A Report: Cat 4595 (HStA Dresden, 1698)

- **Verdict:** **`TRAFFIC_CARD_ONLY`** (uncracked; zero forced plaintexts)
- **Archival item:** Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, `10024 Geheimer Rat (Geheimes Archiv)`, `Loc. 08572/11, Teil 2`, *Chiffern* packet, unnumbered folded sheet after fol. 1071, frames `1198–1200` (context frames `1196–1197`)
- **Date:** `27° [4 signs enciphered] 1698` (French clear-text body; writer & addressee unknown; held in Dresden among Beichlingen papers)
- **Evidence plate:** [`fig_cat4595_plate.png`](plates/fig_cat4595_plate.png) (`1800×1460`, SHA-256 `c587029268eee7167b10c4ff3d7e57f4bf7011466bb196bf62e27d67d31fb6ca`)
- **Machine-readable artifacts:** [`cat4595_transcription.tsv`](cat4595_transcription.tsv), [`cat4595_stats.json`](cat4595_stats.json), `verify_hunt6a.py`

---

## 1. Native-Resolution Scans Verified (`scans/`)

| File | Bytes | Dimensions | SHA-256 | Content |
|---|---:|---:|---|---|
| `frame_1196.jpg` | 1,523,616 | 4337×3867 | `641075555a7025854b93600f7a80116b91f8f16f3ddedd5918df9067fdde5af7` | German alias/title sheet (*Der König...*, *v. Janary...*, `172.6`); no geometric signs |
| `frame_1197.jpg` | 1,508,801 | 4330×3874 | `de30388065fe69ba72dba35791aa6554cb805c8b5ddd66351843d7c1e635cd27` | Numeric substitution table (`IV. 10a 31.7`); no geometric signs |
| `frame_1198.jpg` | 1,508,554 | 4337×3867 | `8ac3b364b148a03380c083e9ef9fc3461783c3bd272db560025fcec96b0758f0` | **Target recto** (penned `26` at top center): 18 lines (`R01–R18`), mixed clear French + `117` geometric cipher signs |
| `frame_1199.jpg` | 1,511,766 | 4337×3867 | `2369a59b778170b9ee65a211ff2fdc5342de45eac513746c5b7175cf5be2a35d` | **Target verso**: `V01` (`10` signs), `V02` date line (`6` + `27°` + `4` + `1698`), plus 2 enlarged heavy-ink display rows `B01` & `B02` (`4` signs each, identical) |
| `frame_1200.jpg` | 1,529,277 | 4330×3874 | `853488982e4130a953947cc49bc3d6be6f0ee63313e19a84ca1733ac7d42dc12` | **Folded flap** (turned 90° CCW relative to camera frame): **`17` additional cipher signs** (`F01`: 9, `F02`: 8) |

---

## 2. Gate 1 — Prior Work & Print Sweep

- **GitHub / Catalogue (`hunt6_pre1850_shortlist.json`):** `0` GitHub issues/PRs; absent from live `main` `SOLVED_CATALOGUE.md` and `RESULTS.md`. `catalogue.json` vetting (`2026-12-07`) confirmed no match in DECODE, Cryptiana/Tomokiyo, Lasry, A.-S. Rous's Dresden study, or neighboring `Loc. 08236/10` (`f. 103r`, `f. 106r` frame `0129`).
- **Zenodo Preprint FOUND (published 6 days after catalogue vetting):**
  - **Mark Vladimir Prizmic**, *"Three diplomatic ciphers partly read: D. A. Sturdza's coded telegram to Alexandru Beldiman (29 September 1907), Leopoldo O'Donnell's cipher letters to Espartero (October 1839), and a sign cipher of 1698 in the Dresden Chiffren packet"*, Zenodo working paper v1, **`2026-12-13`**, DOI **`10.5281/zenodo.25132015`**.
  - Abstract reports item (3) as *"a complete sign transcription (139 signs, 77 types); simple letter substitution is ruled out."*
  - All transcription and analysis below were performed **independently from the native Dresden JPEGs** (Prizmic's files were not opened).

---

## 3. Clear French Text (`frame_1198.jpg`, Recto `R01–R15`)

Transcribed verbatim from `frame_1198.jpg` (penned `26` above `R01`):

- `R01`: `[4]` `J'ay receu` `[2]`
- `R02`: `[2]` `[4]` `la lettre que vous m'avez`
- `R03`: `escrite le 22 du mois dernier et ce qu'il m'a dit`
- `R04`: `de vostre part a esté bien conforme aux asseurences`
- `R05`: `que vous me donnez par cette lettre de vos sen-`
- `R06`: `timents sur ce qui me regarde` `[3]`
- `R07`: `[4]` `que vous auriez souhaitté comme`
- `R08`: `vous me l'escrivez de pouvoir me les faire`
- `R09`: `connoitre` `[3]` `[6]`
- `R10`: `[4]` `et comme je crois que vous desirez`
- `R11`: `efectivement` `[2]` `donner` `[8]`
- `R12`: `[6]` `[2]` `[5]` *(wholly ciphered)*
- `R13`: `[5]` `[1]` `[3]` `[3]` *(wholly ciphered)*
- `R14`: `[2]` `douter aussi que` `[2]` `[3]`
- `R15`: `[4]` `avec plaisir` `[6]`
- `R16`: `[3]` `[2]` `[1]` `[3]` `[3]` *(wholly ciphered)*
- `R17`: `[3]` `[3]` `[4]` *(wholly ciphered)*
- `R18`: `[2]` `[1]` `[2]` `[6]` *(wholly ciphered)*

*Physical bleed-through verified:* The heavy dark diamonds seen behind `R07.g1.4` (`OT:c`) and `R13.g1.1`/`R13.g1.4` (`OT:c`, `OL:vv`) are mirror bleed-through from the two enlarged display rows `B01`/`B02` on the verso (`frame_1199.jpg`), specifically `[OL:dd]`.

---

## 4. Independent Glyph Transcription & New Findings

Every glyph is encoded separately as `(frame, interior, mod_pos)` in [`cat4595_transcription.tsv`](cat4595_transcription.tsv).

### 4.1 Corpus Counts (Updating `zenodo.25132015`'s 139 signs)

| Subset | Tokens | Full types `(f,i,m)` | Full IC | Coarse types `(f,i)` | Coarse IC | Hapaxes (coarse) | Frame IC (`10`) | Interior IC (`30–32`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `1198_r + 1199_v` (body + date) | **137** | 76 | 0.0180 | 71 | 0.0196 | — | 0.1385 | 0.0781 |
| `1198_r + 1199_v + 1200_flap` (non-display) | **154** | **81** | **0.0171** | **76** | **0.0186** | **41 / 76** | **0.1345** | **0.0769** |
| All incl. `1199_big` (`B01`, `B02`) | **162** | 82 | 0.0193 | 77 | 0.0206 | — | 0.1355 | 0.0788 |

- **New archival recovery (`frame_1200.jpg`):** The folded flap carries **17 additional cipher signs** (`F01`: 9, `F02`: 8) rotated 90° CCW relative to the scan frame — absent from Prizmic's 139-sign count. Rotation overlap test against `1198_r + 1199_v`:
  - `0°` (as transcribed): **`12/17`** exact coarse glyph matches, body-frequency sum = **`36`**
  - `90° CW`: `7/17` (`19`) | `180°`: `7/17` (`17`) | `270° CW`: `8/17` (`12`)
- **Enlarged display rows (`1199_big`, `B01` & `B02`):** Two identical heavy-ink 4-sign rows: `[SQ:dash] [TL:vv] [OL:dd] [OB:vv]`, clearly distinguishing two stacked chevrons (`vv`) from two stacked solid diamonds (`dd`).
- **Date month crib (`V02_MONTH`):** `27° [BL:eq] [TL:vv] [OB:stem] [BL:c] 1698` (`4` signs; `TL:vv` appears 8× in body + 1× on flap).

### 4.2 Statistically Verified Structural Properties (`N=154` non-display)

1. **Strong `FRAME × INTERIOR` dependence (rules out independent 2-coordinate grid):**
   - Observed `MI = 1.3250` bits vs permuted `0.9226 ± 0.0528` (`2,000` shuffles, **`z = +7.63, p < 0.0001`**).
   - `vv` (`26/154 = 16.9%`): `OB=13/33`, `TL=9/28`, `OL=3/12`, `OR=1/7`; **`0`** in `OT`, `SQ`, `TR`, `BL`, `BR` (`OB+TL = 22/26`, `p < 10^-6`).
   - `c` (`13/154 = 8.4%`): `OT=7/13` (`p = 0.0013`).
2. **Strong positional & left/right-wall asymmetry (replicated independently in both mixed-French AND wholly-ciphered recto lines!):**
   - Across `32` recto multi-glyph groups (`114` tokens): `FRAME × POSITION` `χ² = 86.45` (`perm p = 0.00040`); `INTERIOR × POSITION` `χ² = 182.54` (`perm p = 0.00240`).
   - **`TR` (`⌝`, `R-only`):** `p1 = 9/11` (`p_hi = 0.0002`), `end = 0/11` (`p_lo = 0.0219`). Split check: mixed lines `4/5` p1 / `0/5` end; wholly ciphered `5/6` p1 / `0/6` end.
   - **`TL` (`⌜`, `L-only`):** `p1 = 2/23` (`p_lo = 0.0148`), `end = 13/23` (`p_hi = 0.0009`). Split check: mixed lines `0/7` p1 / `4/7` end; wholly ciphered `2/16` p1 / `9/16` end.
   - **`LEFT` wall at `end`:** **`31/32` (`96.9%`, `p_hi = 0.0029`)**.
   - **`R-only` (`⌝ ⊐ ⌟`):** `p1 = 13/32` (`40.6%`, `p_hi = 0.0008`) vs `end = 1/32` (`3.1%`, `p_lo = 0.0029`).
   - **`L-only` (`⌜ ⊏ ⌞`):** `end = 17/32` (`53.1%`, `p_hi = 0.0049`).
   - **Adjacent inner walls `(R=0, L=0)` across all `114` pairs (`N=154`):** **`1/114` (`perm p_lo = 0.0016`)**.
3. **Top frequent glyph `OB:vv` + `TL:vv` positional profile (`22` occurrences):**
   - `OB:vv` (`13×`): `p1 = 0`, `p2 = 7`, `end = 5`.
   - `TL:vv` (`9×`): `p1 = 0`, `p2 = 5`, `end = 4`.
   - Combined: `p1 = 0/22` (`p_lo = 0.0008`), `p2 = 12/22` (`p_hi = 0.0006`), `end = 9/22` (`p_hi = 0.0720`).
4. **No periodic Vigenère/key-length signal:** Lag-`k` (`k=1..14`) max coincidence permutation tests are null for `coarse` (`max k=9, p=0.1195`), `frame` (`max k=11, p=0.6810`), and `interior` (`max k=9, p=0.2140`).
5. **Line homogeneity:** Spatial clustering of `vv` (`p=0.8315`), `dot` (`p=0.2285`), `c` (`p=0.5320`), and `plus` (`p=0.9640`) across lines is consistent with a single homogeneous cipher across all 3 frames.

---

## 5. Cryptanalytic Tests & Honest Controls (Gate 3)

| Hypothesis / Model | Types | IC | Real SA Score | Shuffle Control (`mean ± sd`) | `z` | Outcome |
|---|---:|---:|---:|---|---:|---|
| Monoalphabetic French on `interior` only | 31 | 0.0769 | -372.24 | -377.87 ± 8.99 (`n=10`) | +0.63 | **Rejected** (null) |
| Homophonic French on `TOP/BOT + interior` (L/R walls stripped) | 52 | 0.0396 | -302.12 | -311.93 ± 5.63 (`n=6`) | +1.74 | **Rejected** (null) |
| Homophonic French on `coarse (frame:interior)` | 76 | 0.0186 | -284.83 | -300.96 ± 6.86 (`n=6`) | +2.35 | **Unresolved** (overfits positional `p1`/`p2`/`end` skew; non-French output e.g. `bletetet`, `uxanou`, `ennnce`) |

Monte Carlo homophonic comparison (`N=154`, 25-letter 17th-c. French): observed `76` types, `41` hapaxes, `max=13`, `IC=0.0186` lies well below monoalphabetic (`19.9` types, `IC=0.0797`), 2-homophone (`35.1`, `IC=0.0398`), and 3-homophone (`47.9`, `IC=0.0267`), and near a **3–4+ homophone / mixed-nomenclator system** (~80–120+ symbols, below unicity distance at `N=154` without an external key or longer witness).

### Unverified Working Hypothesis (explicitly NOT a reading)
- Because `OB:vv` + `TL:vv` never begin a group (`0/22`) yet account for `12/22` at position 2 and `9/22` at group end, both may represent homophones of French **`e`** (or `e`-dominant digraphs/finals). If `TL:vv = e`, `V02_MONTH` (`27° [BL:eq] [TL:vv] [OB:stem] [BL:c] 1698`) would match `?e??` (`fevr`, `sept`, `dec.`), and `B01`/`B02` (`[SQ:dash] [TL:vv] [OL:dd] [OB:vv]`) would match `?e?e`. This remains **strictly conjectural**: `R13.g3` (`TL:o TL:vv OB:vv`) and `R16.g4` (`TL:odot TL:vv OB:vv`) would require `-ee` endings, and zero plaintext words are proven.

---

## 6. Conclusion & Next Archival Step

- **Verdict: `TRAFFIC_CARD_ONLY`.** No forced decipherment is claimed.
- **Concrete advances for the archive:** (1) Full pixel-verified `(frame, interior, mod_pos)` transcription of `162` tokens (`154` non-display + `8` display), recovering **`17` flap signs on `frame_1200.jpg`** absent from `zenodo.25132015`; (2) physical identification of `1199` display bleed-through behind `1198` `R07`/`R13`; (3) statistical proof of `FRAME × INTERIOR` dependence (`z=+7.63`) and strong positional left/right-wall asymmetry (`TR` p1=`9/11`, `TL` end=`13/23`, `LEFT@end = 31/32`, adjacent `(R=0,L=0) = 1/114`, `p=0.0016`) replicated in both mixed and wholly-ciphered lines.
- **To break it:** Locate either (a) the matching geometric key table in another Beichlingen / Dresden *Geheimer Rat* folder (`10024`), or (b) a second letter from the same `1698` correspondent raising `N` above homophonic unicity distance (`~300+` signs).
