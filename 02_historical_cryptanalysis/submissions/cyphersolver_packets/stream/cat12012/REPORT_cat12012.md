# Cat #12012 — SMS B 98 Four-Letter Wireless Messages Marked "nord" (17 August 1915)

**Verdict:** `TRAFFIC_CARD_ONLY` (archive-mirror only; the *Bedeutung* column on ff. 104–107 is blank and no codebook or contemporary clear text appears on roll 76)
**Archive Source:** U.S. National Archives, RG 242, Microfilm T1022, roll 76, NAID `335942321`: *F.T. Auszug "B 98"*, annex to `B.Nr.G.1198` (title **f. 103**, F.T. log **ff. 104–107**, combat report **ff. 97–101**, battle track chart **f. 102**, *Kriegstagebuch* `G.1287` **ff. 108–109**)
**License:** MIT License (see `LICENSE`)

## Summary of Findings

Blind 1:1 inspection of the full-resolution `8376×6808` TIFF scan of **f. 104** and surrounding frames **ff. 97–109** confirms four closely spaced four-letter German naval wireless messages (`0647`, `0653`, `0719`, `0730`) logged aboard *SMS B 98* (*II. Torpedobootsflottille*, Korvettenkapitän Heinrich Schuur) on **17 August 1915, 7:02–7:48 p.m.** (evening, ~2 hours before the 9:35 p.m. torpedo attack off Horns Reef described in *Gefechtsbericht* `B.Nr.G.1198`, **ff. 97–101**, and plotted on **f. 102** across Quadrats `118α–138α`).

All four messages were transmitted on **`λ = 740 m`** to station **`dk`** from **`tk`, `nq`, `tn`, `tj`**, each framed by Kurrent prosigns `ßir` (or `ßak` in `0653`) + `nord` + four-letter body groups + `sp` + `ß[sender]`. By contrast, later traffic on **ff. 105–107** (`7:53–11:57 p.m.`) switches largely to **three-letter `SKM`-style groups** with Greek/umlaut symbols on `λ = 740 / 1000 / 1250 / 900 m`.

### Exact Token Reconciliation

- **58** total logged tokens including `sp` and `nord`
- **53** tokens excluding `sp` prosigns (5 occurrences: 1 each in `0647`, `0653`, `0719`; 2 in `0730`, separating main body from tail `ykhw yhwk`)
- **49** tokens excluding `sp` and `nord` — matching the catalogue count verbatim
- **41** four-letter body groups (**37 clear**, **4 doubtful** marked `?`, **34 unique** types)

### Strong Structural Signature (Positional Skew)

Across the **41** four-letter body groups (`40` clear `pos 0` letters; `?hbw` excluded from `pos 0` due to Kurrent `n/u` ambiguity):

| Position | Clear `n` | Unique Letters | IC | Top Letters |
|---|---:|---:|---:|---|
| `pos 0` | 40 | **7** | **0.1808** | `e` (12), `y` (10), `z` (6), `g` (5), `x` (3), `p` (2), `t` (2) |
| `pos 1` | 41 | 16 | 0.0622 | `h` (7), `d` (4), `b` (4), `s` (4), `x` (3), `f` (3) |
| `pos 2` | 41 | 16 | 0.0683 | `o` (7), `b` (6), `h` (4), `w` (3), `l` (3), `y` (3) |
| `pos 3` | 38 | 12 | 0.0839 | `n` (7), `k` (5), `w` (5), `r` (4), `d` (3), `g` (3) |

- **`pos 0 ∈ {e, y}`:** **`22/40` (`55.0%`)**, exact binomial **`p = 8.936e-15`** vs. `2/26` (and **`p = 9.367e-16`** vs. `2/29` including German umlauts).
- **`pos 0 ∈ {e, y, z, g, x}`:** **`36/40` (`90.0%`)**, exact binomial **`p = 6.684e-22`** vs. `5/26` (**`p = 1.441e-23`** vs. `5/29`).
- **6 exact repeated body groups:** `gdyn` (3×), `ehdü` (2×), `ehot` (2×), `yrwk` (2×), `zbom` (2×), `zfhn` (2×).
- **7 Hamming-1 clear pairs:** `esld`/`esnd`, `esnd`/`esnk`, `yhwk`/`yrwk`, `yxbd`/`yxbg`, `yxbd`/`yxbr`, `yxbg`/`yxbr`, `zbok`/`zbom`.
- **Top 2-letter prefixes:** `eh` (5×), `yx` (3×), `gd` (3×), `zb` (3×), `es` (3×), `yr` (2×), `gz` (2×), `zf` (2×), `yk` (2×), `xt` (2×).

The dramatic `pos 0` concentration (`7` letters, `IC = 0.1808`), presence of `ü` (`ehdü`, `xtzü`), shared prefix clusters (`yxb{d,g,r}`, `zbo{m,k}`, `es{nk,nd,ld}`), and aligned frames (`0647` / `0719` / `0730` sharing `yrwk`, `ehdü`, `ehot`, `gdyn zbom/zbok`) are consistent with a **four-letter tactical codebook** (such as a `Handelsverkehrsbuch` / `HVB`-class book or a dedicated *Nordsee* tactical key indicated by `nord`).

## Primary-Ink Fixes vs. Catalogue Note

1. **`0719` (`m053_0719`) trailing groups (native 1:1 zoom):**
   - `gzo?` — 4th letter faint/clipped at column line (`o`/`a`/`e`/`c` possible).
   - `elb?` — 4th letter faint lower stroke (`s`/`r`/`a` possible).
   - `pdgw` — clear Kurrent `w` (not `d`).
   - `twhr` — clear crossed `t` (not `h`).
   - `tfe?` — **no umlaut dots/arc** above 4th letter (`b`/`t` likely; contradicts catalogue `tfeü`).
2. **`0730` (`m054_0730`):** internal **`sp`** prosign splits the 7-group body (`yxbr..zbok`) from the 2-group tail (`ykhw yhwk`), followed by `sp ßtj`. Kurrent `n`/`u` lack a distinguishing `u`-bar in `epur` and `?hbw` (`[n/u]hbw`).
3. **Evening timestamps:** Cross-referencing `ff. 104–107` against *Gefechtsbericht* `B.Nr.G.1198` (`ff. 97–101`: attack at `9:28–9:35 p.m.`) confirms `7:02–7:48` on `f. 104` are **evening (p.m.)** times, leading continuously through `11:57 p.m.` on `f. 107`.

## Prior Art & Next Steps

- No published decrypt or codebook lookup was found in cached `DECODE` dumps, Tomokiyo/Lasry notes, `ww1ciphers.com` lists, or web searches for `SMS B 98` / 17 Aug 1915 *Horns Reef* F.T. signals.
- Recommended archival check: UK TNA `ADM 137` / `HW 7` (Room 40 August 1915 North Sea *Nordsee* / *HVB* intercepts) and Bundesarchiv-Militärarchiv `RM 5` / `RM 65` for the *II. Torpedobootsflottille* `nord` four-letter key and call signs `dk/tk/tn/tj/nq`.

## Reproducibility

- `python -B replay_cat12012.py` verifies all counts, positional IC, binomial p-values, and Hamming-1 pairs read-only (`--write` regenerates `cat12012_messages.tsv`, `cat12012_groups.tsv`, and `cat12012_verified.json`).
- `python -B verify_cat12012.py` checks standalone packet integrity (with `STATIC_WHITELIST` fallback).
- Raw TIFF scans are excluded from the archive mirror; byte sizes and SHA-256 digests for all **13** inspected NARA frames (`ff. 97–109`) are recorded in `cat12012_verified.json`.
