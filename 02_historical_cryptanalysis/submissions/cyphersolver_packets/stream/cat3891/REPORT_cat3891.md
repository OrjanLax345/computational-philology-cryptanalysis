# Epigraphic and *Jǫtunvillur* Analysis of Bryggen Stick N B530 (`æsþrþ:nsrlrlrrr??`)

**Catalogue ID:** `cat3891`  
**Artifact:** Broken wooden stick, `N B530`, Bryggen, Bergen, Norway  
**Dating:** c. 1200 (archaeological dating; correlation by James E. Knirk, cited in Nordby 2018: 344)  
**Evidence class:** Drawing-only (`Nordby 2018: 143 fig. 46, 344`; no open-access museum photograph available)  
**Verdict:** `TRAFFIC_CARD_ONLY` (epigraphic baseline verified; 11-rune suffix severely underdetermined and incompatible with standard post-name Old Norse formulas under *jǫtunvillur meiri*)  
**License:** MIT License  
**AI Attribution:** Prepared with computational verification assisted by Google Gemini (via Google Antigravity).

---

## 1. Executive Summary

The medieval Bryggen stick **`N B530`** carries sixteen rune positions on one side, divided after the fifth rune by a two-dot colon mark: **`æsþrþ:nsrlrlrrr??`** (Nordby 2018: 138, 143 fig. 46, 148, 243, 344). Because every unambiguous post-initial rune belongs to the restricted substitution alphabet **`{n, s, r, l, þ}`**, Nordby assigns `B530` to ***jǫtunvillur meiri*** (rune-name final-letter substitution) and tentatively reads the opening five runes as the personal name **`æ‘inar’` (*Einarr*)**, treating `r.1 æ` as unencrypted. The remaining eleven runes (`nsrlrlrrr??`), ending in two damaged lower-truncated staves plus a possible shaved erasure and two deep cuts near the break, remain undeciphered.

This report delivers:
1. A visual audit of Nordby's autoptic drawing (`fig. 46`, p. 143 & p. 344) plus **three minor internal bibliographic/editorial discrepancies** identified directly in Nordby (2018).
2. Formal confirmation that ***jǫtunvillur minni* is strictly excluded** by the presence of `r.6 = n` (and `r.1 = æ`).
3. Exhaustive expansion of the opening **`r.1–r.5`** (`72` literal `æ` + `72` hypothetical `f` = `144` strings), confirming **`æinar` (*Einarr*)** as the sole attested five-rune Old Norse name—contingent on leaving `r.1 æ` unencrypted.
4. Exact combinatorial analysis of the eleven-rune suffix **`r.6–r.16`** (`186,624` distinct strings on intact `r.6–r.14`, **`17.51` bits**; **`5,971,968`** probable 11-rune strings, **`22.51` bits**; **`11,197,440`** full-range 11-rune strings, **`23.42` bits**) tested against **16 attested YF-16 Old Norse post-name constructions** (maker/carving verbs, patronymics, prayers, formulas — restricted strictly to the 16-rune `JV_MEIRI_DEC` output alphabet).

**Core findings:**
- **Zero hits** on all **16** attested 9–10 rune YF-16 post-name formulas (`0.0011` / `0.0021` uniform random expectation).
- **Structural blocking proof:** Standard post-name constructions are ruled out position-by-position under *jǫtunvillur meiri*:
  - Carving/maker/prayer verbs (*reist, rist, gerði, biðr, kyss*) fail at `r.6 ∈ {k, b}`, `r.7 ∈ {þ, o, i}`, or `r.8 ∈ {u, a, t, m, l, y}`.
  - Common patronymics (*Biarnarson, Bjǫrnsson, Gunnarsson, Knútsson, Kollsson*) fail at `r.9 ∈ {h, s}` (blocking `r/n/t/b`) and `r.12–r.14 = rrr ∈ {u, a, t, m, l, y}³` (excluding `s`, `o`, and `n`).
  - Prayers (*Guð hjálpi, Guð blessi*) fail at `r.7 ∈ {þ, o, i}` (excludes `u`) and `r.8 ∈ {u, a, t, m, l, y}` (excludes `þ`).
  - *kom til mín* fails at `r.9` (`t`), `r.10` (`i`), `r.11` (`l`), and `r.14` (`n`).
- **Severe local collision rate:** Short 3–4 rune substrings match freely (`6` opening 3-rune words at `r.6–r.8`: `bil, bit, bol, bot, kol, kom`; `5` 4-rune words at `r.6–r.9`: `bils, bits, bols, kils, kols`; **`10`** 3-rune words inside `rrr`: `all, alt, att, lam, lat, mal, mat, tal, tam, ull`, a **`4.63%`** random collision rate over `6³ = 216` triples), making arbitrary word-chopping inside `186,624`–`11,197,440` strings non-probative.

An honest **`TRAFFIC_CARD_ONLY`** outcome is therefore the strictly warranted verdict.

---

## 2. Primary Source Provenance & Cryptographic Integrity

| Source file | Bytes | SHA-256 | Role / exact pages verified |
| --- | ---: | --- | --- |
| `Nordby_2018_Lonnruner.pdf` | `29412566` | `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0` | K. Jonas Nordby, *Lønnruner: Kryptografi i runeinnskrifter fra vikingtid og middelalder* (PhD diss., Univ. of Oslo, 2018), pp. 135–139 (figs. 40, 42: *jǫtunvillur* keys; p. 138 corpus list), 143 (fig. 46 drawing), 148 (fig. 50), 243, 344 (catalogue entry, drawing & autopsy notes). |

### Minor Internal Discrepancies Observed in Nordby (2018)

1. **Stick cross-section:** p. 143 describes `B530` as a **`firkantet pinne`** (square stick, inscribed on one side); p. 344 describes it as a **`Halvrund pinne`** (half-round stick, broken at one end, inscribed on the flat side).
2. **Corpus count (p. 138):** Writes *"seks på Bryggen i Bergen"* ("six at Bryggen in Bergen") while listing **five** Bryggen objects (`*B25a, *B41a1, *B89a, *B364b, *B530`); `5 + *A219 (Oslo) + *N114 (Torpo) = 7` total.
3. **`r.16` damage alternatives:** p. 143 permits **`{r, l, þ}`**; p. 344 gives **`{r, l}`** (*r* most likely, *l* not excluded). Both ranges are tested explicitly in `replay_cat3891.py`.

---

## 3. Epigraphic Inventory (`r.1`–`r.16`, Drawing-Only)

Full position-by-position data are recorded in `cat3891_groups.tsv`. Key visual features from `Nordby 2018: 143 fig. 46` / `p. 344`:

- **Opening (`r.1–r.5`):** `æ s þ r þ` followed by a clear two-dot colon (`:`). `r.2 s` is dotted short-twig `ᛍ`; `r.3 þ` contains a tiny vertical cut inside its pocket that Nordby explicitly distinguishes from punctuation/dotting.
- **Suffix (`r.6–r.14`):** `n s r l r l r r r`. `r.6 n` is intact and unambiguous; `r.7 s` is dotted short-twig `ᛍ`; minor hatched damage lies right of `r.9 l` and left of `r.10 r` without endangering either reading. The three consecutive `r`-runes (`r.12–r.14`) are clear, with `r.14`'s right leg meeting the lower fracture boundary.
- **Damaged tail (`r.15–r.16`):** Only the upper ~45% survives above the curved fracture line. `r.15` shows a bare upper vertical stave (`i/e` → `f`, `s` → `{þ, o, i}`, or less likely `n` → `{k, b}` given spacing to `r.16`). `r.16` shows an upper vertical stave with a slightly curved upper-right branch (`r` → `{u, a, t, m, l, y}`, `l` → `{h, s}`, or per p. 143 `þ` → `{r, n}`). Right of `r.16` lies a shaved/scraped possible erasure patch followed by two deep cuts, the last at the break.

---

## 4. *Jǫtunvillur meiri* Key & Combinatorial Results

*Jǫtunvillur meiri* (Nordby 2018: 137 fig. 40, 139 fig. 42) substitutes each plaintext rune with the **final rune of its Old Norse rune name**, strictly preserving `t` (`/t, d/`, *týr* → `r`) vs. `þ` (`/θ, ð/`, *þurs* → `s`):

- `i/e` ← `{f}` (1)  |  `n` ← `{k, b}` (2)  |  `l` ← `{h, s}` (2)  |  `þ` ← `{r, n}` (2)  |  `s` ← `{þ, o, i}` (3)  |  `r` ← `{u, a, t, m, l, y}` (6)

*Jǫtunvillur minni* uses only `{s, þ, l, r}` and is **strictly ruled out** by **`r.6 = n`** (and **`r.1 = æ`**; Nordby 2018: 139).

| Segment / test | Ciphertext | Distinct expansions | Residual entropy | Result |
| --- | --- | ---: | ---: | --- |
| Prefix (`r.1` literal `æ`) | `æ s þ r þ` | `72` | `6.17` bits | **`æinar`** (*Einarr*, sole attested 5-rune name) |
| Prefix (`r.1` hyp. `f`) | `(f) s þ r þ` | `72` | `6.17` bits | `0` attested 5-rune names |
| Intact suffix (`r.6–r.14`) | `nsrlrlrrr` | `186,624` | `17.51` bits | Heavily underdetermined |
| Suffix + probable tail (`r.15–r.16`) | `nsrlrlrrr??` | `5,971,968` | `22.51` bits | `0 / 16` post-name formulas (unif. exp. `0.0011`) |
| Suffix + full tail (`r.15–r.16`) | `nsrlrlrrr??` | `11,197,440` | `23.42` bits | `0 / 16` post-name formulas (unif. exp. `0.0021`) |

---

## 5. Interpretation & Open Requirements

As Nordby observes (2018: 147–148), *jǫtunvillur* leaves `17.5–23.4` bits of unrecoverable ambiguity on an eleven-rune string whenever no clear-text parallel exists on the same object. Without an external textual anchor, **`nsrlrlrrr??`** cannot be uniquely deciphered under *jǫtunvillur meiri*; indeed, it remains possible that the repeated `r`/`l` sequence reflects **rune-name practice, a non-lexical magical sequence, or an unkeyed/erroneous variant** rather than a single Old Norse clause.

Open requirements before any future decipherment attempt:
1. High-resolution, raking-light macro photography (or RTI scanning) of `N B530` at the University Museum of Bergen to confirm cross-section shape (square vs. half-round), inspect the possible erasure right of `r.16`, and resolve any surviving stroke stubs on `r.15–r.16`.
2. Verification of whether any museum archive notes or NIyR/BRM accession records preserve unillustrated strokes beneath the lower fracture edge.

---

## 6. Reproducibility & Verification

- `cat3891_groups.tsv`: 17-row epigraphic inventory (`r.1`–`r.16` + divider `:`).
- `replay_cat3891.py`: reproduces exact *minni* exclusion, `72+72` prefix sweep, `186,624` / `5,971,968` / `11,197,440` suffix counts, 16-formula YF-16 screening, and collision rates (`--out-json cat3891_verified.json`).
- `verify_cat3891.py`: standalone verifier with `STATIC_WHITELIST` fallback.
- `cat3891_verified.json`: machine-readable results with source SHA-256 digest.
- `LICENSE`: MIT License.
