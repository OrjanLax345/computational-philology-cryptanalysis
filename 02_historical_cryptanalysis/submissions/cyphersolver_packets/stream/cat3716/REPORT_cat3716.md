# Epigraphic and *Jǫtunvillur* Analysis of Bryggen Handle B392, Face A (`lsrlrsr:`)

**Catalogue ID:** `cat3716`  
**Artifact:** Wooden vessel handle with two rounded ends, `N B392` / `BRM 0/36360`, Bryggen, Bergen, Norway  
**Dating:** c. 1200 (archaeological dating; correlation by James E. Knirk, cited in Nordby 2018: 336)  
**Verdict:** `TRAFFIC_CARD_ONLY` (epigraphic baseline verified; *jǫtunvillur* underdetermination and absence of redundant clear-text match prevent any unique decipherment)  
**License:** MIT License  
**AI Attribution:** Prepared with computational verification assisted by Google Gemini (via Google Antigravity).

---

## 1. Executive Summary

Face A of the medieval wooden vessel handle **`N B392` (`BRM 0/36360`)** from Bryggen, Bergen carries seven runes followed by a three-dot terminal mark, transcribed by K. Jonas Nordby (2018: 146–148, 243, 336–337) as **`lsrlrsr:`** (*l, s, r, l, r, s, r* + `:`). Because the three-rune inventory **`{l, s, r}`** falls completely inside the restricted output alphabets of both ***jǫtunvillur meiri*** and ***jǫtunvillur minni*** (Nordby 2018: 135–139, figs. 40 & 42), scholars have tentatively classified Face A as a possible *jǫtunvillur* cryptogram—especially since Face B carries the seven-rune masculine name **`Sigurðr`** (`sihur[<u]þrk͡oþ̣??`, possibly *Sigurðr góði(?)*, per James Knirk).

This dossier delivers:
1. A 4× native-resolution visual audit of Aslak Liestøl's photograph of **Face A** (Nordby 2018: 337), explicitly flagging severe top-edge splitting/gouging at `r.6`–`r.7` and documenting that **no Face B photograph** appears in either Nordby (2018) or the *Maal og Minne* 2020 Bergen object survey supplement (`MOM 1805`, p. 7, no. 47).
2. Exact forward-encryption verification of **`Sigurðr`** across six orthographic variants under both *jǫtunvillur meiri* and *minni*, quantifying exactly why Nordby concludes that reading Face A as `Sigurðr` requires multiple errors.
3. Exhaustive expansion of **`lsrlrsr`** and retrograde **`rsrlrsl`** under both attested *jǫtunvillur* keys (**`16,848`** unique 7-rune strings total), plus **`r.6` damage sensitivity** (`lsrlrþr`, `lsrlrrr`) and **Younger Futhark Caesar shifts** (`1..15`, forward & retrograde).

**Core findings:**
- **Zero 7-rune lexicon hits** across all `16,848` *jǫtunvillur* expansions (82 strictly attested R1/R3-clean Old West Norse names, nouns, verbs, and liturgical terms; uniform random expectation `0.00515`).
- **Zero attested 3+4 or 4+3 two-word compound hits** across both `meiri` (`7,776` strings; uniform expectation `0.1333`) and `minni` (`648` strings; uniform expectation `0.0111`).
- **Zero `r.6` sensitivity hits** under `lsrlrþr` (`6,912` strings) and `lsrlrrr` (`15,984` strings), and **zero** Caesar-16 hits (`30` candidates).
- **Exact `Sigurðr` distance proof:** `sihurþr` encrypts to **`lslrþsþ`** under `meiri` (**Hamming distance `4/7`** vs. `lsrlrsr`, matching only positions 1, 2, 6) and to **`rlrþsls`** under `minni` (**Hamming distance `6/7`**, matching only position 3).
- **Fundamental underdetermination:** `meiri` yields `7,776` distinct strings (`12.92` bits residual ambiguity) and `minni` yields `648` (`9.34` bits). Unlike Bryggen parallels `*B89` and `*B364` (Nordby 2018: 139, 148), where clear-text names directly confirm *jǫtunvillur* encryptions, `B392` Face A provides no self-confirming plaintext key.

An honest **`TRAFFIC_CARD_ONLY`** verdict is therefore required.

---

## 2. Primary Source Provenance & Cryptographic Integrity

| Source file | Bytes | SHA-256 | Role / exact pages verified |
| --- | ---: | --- | --- |
| `Nordby_2018_Lonnruner.pdf` | `29412566` | `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0` | K. Jonas Nordby, *Lønnruner* (PhD diss., Univ. of Oslo, 2018), pp. 135–139 (figs. 40, 42: *jǫtunvillur* keys), 146–148 (fig. 50: corpus table), 243, 336–337 (Face A photograph by Aslak Liestøl, transcription, sample decodings). |
| `MOM_1805_Bergen_survey.pdf` | `208117` | `dff265da796a84db4e286c6478587275eae2e81695e1da9a21b072ab5d401eff` | Supplementary resource to *Maal og Minne* 2020 ("Survey of medieval inscribed objects from Bergen"), p. 1 & p. 7, entry no. 47 (`B392/BRM 0/36360`: "handle of some wooden vessel, with two rounded ends; inscriptions on two sides; possibly tertiary writing"). |

*Note on Face B:* Neither PDF includes a photograph of Face B. Its reading `sihur[<u]þrk͡oþ̣??` (*Sigurðr [g]óði(?)*) is therefore treated strictly as edition-dependent context (Nordby 2018: 337; note minor editorial divergence vs. p. 146, which prints `sihur[<þ]þrk͡oþi?`, explicitly explained on p. 337 as r.5 `r` corrected from `u` or `þ`).

---

## 3. Face A Visual Epigraphy (`r.1`–`r.7` + terminal mark)

Inspected directly at 4× magnification (raw and contrast-enhanced crops) from the `1024 × 258` embedded photograph in Nordby (2018: 337, photo: Aslak Liestøl). Full row-by-row details are in `cat3716_groups.tsv`.

- **`r.1` (`l`):** Clear vertical stave with NW→SE upper branch; slight bottom curvature follows the rounded handle surface.
- **`r.2` (`s`):** Tightly cramped vertical/angled strokes between `r.1` and `r.3`, compatible with Liestøl/Nordby's `s`.
- **`r.3` (`r`):** Tall stave, rounded upper bow, clear descending right leg; a horizontal wood-grain crack crosses mid-height.
- **`r.4` (`l`):** Tall vertical stave with NW→SE twig curving beside a dark diagonal knot/gouge.
- **`r.5` (`r`):** Vertical stave entering the dark diagonal gouge, with a clear, long descending right leg.
- **`r.6` (`s`, abraded):** Sits directly beneath a deep horizontal split/loss at the upper-right edge. A visible vertical stave shows an upper-right curved/bow-like trace superficially resembling `þ` or damaged `r`; therefore `r.6 ∈ {þ, r}` were tested in sensitivity sweeps alongside canonical `s`.
- **`r.7` (`r`, degraded):** Lies below the same horizontal split/gouge; only faint descending strokes remain visible in the grayscale reproduction.
- **Terminal mark (`:`):** Nordby (2018: 337) prints a three-dot divider (`RunlittA-Bold` glyph `'5'`), though no crisp three-dot incision can be confirmed independently in the low-contrast right-edge shadow of the published photo.

---

## 4. Attested *Jǫtunvillur* Systems & Exhaustive Testing

Only the two attested *jǫtunvillur* substitution keys from Jón Ólafsson's *Runologia* transcription of the lost *Membrana* manuscript (Nordby 2018: 135–139, figs. 40 & 42) were applied. Both replace each rune with the **final rune of its Old Norse rune name**:

- ***Jǫtunvillur meiri*** (single pass):
  - `l` ← `{h, s}` (2)  |  `s` ← `{þ, o, i}` (3)  |  `r` ← `{u, a, t, m, l, y}` (6)  |  `þ` ← `{r, n}` (2)  |  `n` ← `{k, b}` (2)  |  `i/e` ← `{f}` (1)
- ***Jǫtunvillur minni*** (iterated second pass):
  - `l` ← `{þ, o, i}` (3)  |  `s` ← `{f, r, n}` (3)  |  `r` ← `{h, s}` (2)  |  `þ` ← `{u, k, a, t, b, m, l, y}` (8)

Notice that `meiri` and `minni` strictly preserve the Younger Futhark distinction between **`t`** (`/t, d/`) and **`þ`** (`/θ, ð/`): `t` (*týr*) → `r`, whereas `þ` (*þurs*) → `s` in `meiri` (and `t → þ`, `þ → l` in `minni`). All four Nordby (2018: 337) sample rows (`hþuhuþu`, `soasaoa` for `meiri`; `þfhþhfh`, `orsosrs` for `minni`) are verified programmatically in `replay_cat3716.py`.

### Exact Search & Comparison Results

| Test configuration | Search space size | Exact 7-rune lexicon hits (`N=82`) | 3+4 / 4+3 phrase hits |
| --- | ---: | ---: | ---: |
| `meiri` forward (`lsrlrsr`) | `7,776` (`12.92` bits) | `0` | `0` (unif. exp. `0.1333`) |
| `meiri` retrograde (`rsrlrsl`) | `7,776` (`12.92` bits) | `0` | — |
| `minni` forward (`lsrlrsr`) | `648` (`9.34` bits) | `0` | `0` (unif. exp. `0.0111`) |
| `minni` retrograde (`rsrlrsl`) | `648` (`9.34` bits) | `0` | — |
| **Total `jǫtunvillur` (`lsrlrsr` ± rev)** | **`16,848`** | **`0`** (unif. exp. `0.00515`) | — |
| Sensitivity `r.6 = þ` (`lsrlrþr`, `meiri`/`minni`) | `5,184` / `1,728` | `0` / `0` | — |
| Sensitivity `r.6 = r` (`lsrlrrr`, `meiri`/`minni`) | `15,552` / `432` | `0` / `0` | — |
| Younger Futhark Caesar shifts (`1..15`, fwd & rev) | `30` | `0` | — |

### Forward-Encryption Distance vs. Face B (`Sigurðr`)

| Face B spelling | `meiri` output | Hamming vs. `lsrlrsr` | Matching pos. (`meiri`) | `minni` output | Hamming vs. `lsrlrsr` |
| --- | --- | ---: | --- | --- | ---: |
| `sihurþr` | `lslrþsþ` | `4 / 7` | `1, 2, 6` | `rlrþsls` | `6 / 7` (pos `3` only) |
| `sikurþr` | `lsnrþsþ` | `4 / 7` | `1, 2, 6` | `rlþþsls` | `7 / 7` |
| `sihurtr` | `lslrþrþ` | `5 / 7` | `1, 2` | `rlrþsþs` | `6 / 7` |
| `sikurtr` | `lsnrþrþ` | `5 / 7` | `1, 2` | `rlþþsþs` | `7 / 7` |
| `sihurþy` *(ungrammatical)* | `lslrþsr` | `3 / 7` | `1, 2, 6, 7` | `rlrþslþ` | `6 / 7` |

Confirming Nordby (2018: 146–147), reading `lsrlrsr` as `sihurþr` under `meiri` requires **transposing `r.3` and `r.4`** (`l, r` → `r, l`) **and leaving both `r.5` and `r.7` (`r, r`) unencrypted** (producing mixed plaintext/ciphertext `siuh`+`r`+`þ`+`r`—far too ad hoc to prove intent). Under `minni`, `sihurþr` matches only a single rune (`r.3 = r`).

---

## 5. Interpretation & Open Requirements

Nordby (2018: 147–148) notes that *jǫtunvillur* is inherently ambiguous—often functioning as a test of rune-name mastery, a playful puzzle, or an apotropaic ("giant-confusing") inscription rather than practical communication. On `B392`, three structural barriers preclude any positive decipherment claim: (1) high many-to-one key ambiguity (`7,776` or `648` distinct plaintexts), (2) lack of an unencrypted parallel string matching Face A, and (3) surface splitting/degradation across `r.6`–`r.7` and the terminal mark.

A fresh, high-resolution, raking-light macro photograph (or RTI scan) of **both Face A and Face B** of `BRM 0/36360` at the University Museum of Bergen would be required to verify `r.2`, `r.6`, `r.7`, the terminal mark `:`, and Face B's corrected `r.5` and ending `k͡oþi??`.

---

## 6. Reproducibility & Verification

- `cat3716_groups.tsv`: 8-row epigraphic inventory (`r.1`–`r.7` + terminal mark).
- `replay_cat3716.py`: reproduces exact `meiri`/`minni` expansions, Nordby sample assertions, `Sigurðr` Hamming distances, `r.6` sensitivity sweeps, Caesar shifts, and look-elsewhere bounds (`--out-json cat3716_verified.json`).
- `verify_cat3716.py`: standalone verifier with `STATIC_WHITELIST` fallback.
- `cat3716_verified.json`: machine-readable results with source SHA-256 digests.
- `LICENSE`: MIT License.
