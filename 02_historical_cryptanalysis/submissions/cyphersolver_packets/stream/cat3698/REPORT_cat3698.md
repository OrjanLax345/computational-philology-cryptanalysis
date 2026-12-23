# Collation and Ordering Analysis of Bryggen Stick B660 (Runes 20–29)

- **Catalogue ID:** `cat3698`
- **Object:** Naturally shaped wooden stick (*kvist*), Bryggen, Dreggsallmenningen 24–26, Bergen, Norway (Bryggens Museum, **BRM 237/12219**; 320 mm long, 205 mm shaved writing face, excavated broken into 242 mm and 80 mm pieces)
- **Corpus Signum:** **N B660** (*Samnordisk runtextdatabas* / *Bergen 660*)
- **Date:** c. 1200 (archaeological context north of the Katarinahospitalet ruins; *Nytt om runer* 6, 1991: 14)
- **Scope:** Strictly **positions 20–29** (the second inscription, carved from the curved right end inward toward the middle). The already-readable opening inscription (**positions 1–19**: `aspiørg:hitpæstaparn:`, Old West Norse *Ásbjǫrg, hit bezta barn* 'Ásbjǫrg, the best child') is kept strictly separate as a clear-text orthographic reference.
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (complete drawing collation, 1000 DPI upright/180°-rotated stroke audit, and reproducible ordering/permutation negative proof; no single orientation rule or attested formula accounts for all 10 positions / 12 rune-values)
- **Author / Analysis:** Google Gemini (via Google Antigravity)
- **License:** MIT License (see `LICENSE`)

---

## 1. Prior-Work Status and Scope

B660 was first reported (uncleaned) by Karin Fjellhammer Seim (*ARKEO* 1990:2, p. 32), then re-read and drawn by James E. Knirk in *Nytt om runer* Nr. 6 (1991: 14), and later re-examined by K. Jonas Nordby (2018: 98–99, fig. 22) in connection with alternating-orientation interleaving (`*U 321` Skalmsta, pp. 96–98) and the *ráð þat* bind-rune group (pp. 99–102, figs. 23–24). Nordby notes that the stick's second inscription contains inverted runes, two bind-runes, a carved-out lacuna between `r.23` and `r.24`, and a punctuation dot before `r.24` visible on photographs but omitted from Knirk's drawing. Neither *Einarr* (missing `i`) nor *ráð rúnar* / *ráð þú þat* fits cleanly. This packet collates both published readings directly against the 1000 DPI drawing (upright and rotated 180°), tests all orientation-partitioned and interleaved readings, and exhaustively enumerates segment anagrams and formula containments.

---

## 2. Verified Sources and SHA-256 Digests

Raw PDFs and HTML metadata snapshots are excluded from this packet mirror:

| File | Bytes | SHA-256 | Provenance / Scope |
| --- | ---: | --- | --- |
| `Nordby_2018_Lonnruner.pdf` | 29,412,566 | `bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0` | K. Jonas Nordby (2018), *Lønnruner*, pp. 96–102 (fig. 22 B660, p. 98; Skalmsta pp. 96–98; *ráð þat* pp. 99–102). |
| `nor_vol6_1991.pdf` | 11,500,027 | `1a26df46c3f2cfcde44c21fdcdb11ac8b9ef6168e4ad5dc6396af98ddf8e0d18` | *Nytt om runer* Nr. 6 (1991), p. 14 ("Arbeidet ved Runearkivet, Oslo: Nyfunn 1990", B659 & B660, Knirk drawing). |
| `runinskrifter_nb660.html` | 4,972 | `00ac2feaedb8c9c56a2bf1c283ca179d3289dfbd10bd2ad95591385379191024` | *Runinskrifter.net* metadata record derived from *Samnordisk runtextdatabas*. |

**Visual evidence caveat:** No public high-resolution photograph of `BRM 237/12219` was accessible online; all stroke checks rely on James E. Knirk's published line drawing reproduced identically in *NoR* 6 (1991: 14) and Nordby (2018: 98, fig. 22), inspected at 600–1000 DPI both upright and rotated 180°. The photograph-only punctuation dot before `r.24` is cited strictly from Nordby (2018: 98).

---

## 3. Orthographic Reference (Separate Clear-Text Opening `r.01–19`)

To keep clear-text orthography strictly anchored (without merging it into the unsolved text), the opening `aspiørg:hitpæstaparn:` establishes the carver's local forms on the same writing face:
- Dotted `b` (`ᛒ` with dots in both loops, transliterated `p` at `A03`, `A11`, `A16`) represents **`/b/`**, **not** `/p/` (*NoR* 6, 1991: 14).
- Short-twig `t` (`ᛐ`, right downward twig from top frame at `A10`, `A14`) represents **`/t/`** (distinct from `þ`).
- Short-twig `a` (`ᛆ`, single left twig sloping down-left at `A01`, `A15`, `A17`) contrasts with crossing `æ` (`ᛅ`, single bar rising L→R at `A12`).
- Crossed `h` (`ᚼ`, full `×` crossing stave at `A08`) is distinct from single-bar `æ` (`A12`).
- Crossed `ø` (`ᚯ`, two parallel rising bars at `A05`) and dotted `k` (`g` at `A07`) confirm that this carver uses dotted/crossed medieval vowel and consonant runes actively.
- Short-twig `n` (`ᚿ`, right downward twig from upper-mid at `A19`) contrasts with long-branch/symmetric `n` (`ᚾ`).

---

## 4. Collation of Positions 20–29 (`cat3698_groups.tsv`)

Both *NoR* 6 (1991: 14) and Nordby (2018: 98) reproduce the exact same Knirk drawing, yet read the 10 physical rune positions in opposite directions and disagree on three details:

| Pos (Nordby) | Pos (*NoR* 6) | Nordby (2018: 98) | *NoR* 6 (1991: 14) | Key Visual Finding (1000 DPI Upright & Rotated 180°) |
| --- | --- | --- | --- | --- |
| `P20` | `B10` | *`æ`* (inverted) | `æ` | Matches same-stick single-bar `A12 æ` (`ᛅ`, vertical stave + single rising `/` bar), not `A08 h` (`ᚼ`). (`P20=h` is kept only as a minor sensitivity check in `replay_cat3698.py`.) |
| `P21` | `B09` | *`n`* (inverted) | `n` | Near-180°-symmetric `n` (`ᚾ`/`ᚿ`). |
| `P22` | `B08` | `a` (upright) | `A` | Matches `A01/A15/A17` short-twig `a` (`ᛆ`), twig slightly high. |
| `P23` | `B07` | *`r`* (inverted) | `r` | Unmistakably inverted `ᚱ` relative to `r.01–19`; becomes crisp upright `ᚱ` in *NoR* 6's B-direction (rot180). |
| `LAC` | gap | `– ·` | gap | Hatched carved-out full-height lacuna (erasure/correction); photo-attested dot before `P24` (Nordby 2018: 98). |
| `P24` | `B06` | `r` (upright) | `ṛ` | Normal upright `ᚱ` relative to `r.01–19`; inverted (hence underdotted `ṛ`) in *NoR* 6's B-direction (`φurat͡Aṛ rAnæ`). |
| `P25` | `B05` | `a͡`*`t`* (bind) | `t͡A` (bind) | Single stave combining upright `a` + inverted/mirrored `t` (2-in-1; Knirk prints `t͡A`). |
| `P26` | `B04` | *`a`* (inverted) | `a` | Matches same-stick `a` (`ᛆ`) when rotated 180°; Knirk prints lowercase `a`. |
| `P27` | `B03` | *`r`* (inverted) | `r` | Crisp upright `ᚱ` when rotated 180°. |
| `P28` | `B02` | *`ụ`* (inverted) | `u` | Zig-zag fracture passes over presumed stave; curved bow `)` right of break matches `ᚢ` rotated 180°. |
| `P29` | `B01` | *`þ`*`͡þ` (bind) | `φ` | Lower ~55% obscured by stippled damage; two curved arcs above central stave (chalice `Ψ` in rot180, inverted `Ψ`/`φ` upright). Knirk suggests mirrored `þ` or `ey`-ligature; Nordby reads doubled bound `þ͡þ` (inverted + upright). |

**Total count:** **10 physical positions** (`P20–P29`) yielding **12 transliterated rune values** under Nordby's split of `P25` (`a͡t`) and `P29` (`þ͡þ`), separated by a carved-out lacuna between `P23` and `P24`.

---

## 5. Ordering, Formula-Containment, and Anagram Tests (`replay_cat3698.py`)

### 5.1 Multiset Formula Containment (Full 12 Values & Segment B `P24–P29`)
- **`æinar` (*Einarr*, runic spelling):** **NOT contained** — missing `i` (leaving 8 of 12 values unused across `P20–P29`; missing `æ, i, n` in `P24–P29`). Matches Nordby (2018: 98).
- **`raþþuþat` (*ráð þú þat*):** **NOT contained** — missing a third `þ` (even when `P29` is expanded to `þ͡þ`).
- **`raþrunar` (*ráð rúnar*):** Contained as a multiset across the **full** 12 values (leaving 4 unused: `æ, t, r, þ`), **not** contained in `P24–P29` alone (missing `r, n`).
- **`raþþat` (*ráð þat*):** Contained as a multiset in `P24–P29` (leaving **2 unused: `r, ụ`**) and across the full 12 values (leaving 6 unused). **Not** an exact anagram of either segment.

### 5.2 Orientation Partitioning, Interleaving, and Linear Readings (22 Candidates)
Testing upright-only (`araþ` / `þara`), inverted-only (`ænrtaruþ` / `þuratrnæ`), even/odd interleavings (both expanded-rune and position-level), linear `L→R`/`R→L`, and `P20=h` / `P29=þ` variants yields **96 total 4-gram windows** against a strictly ONP/Fritzner-verified 14-word 4-letter lexicon (expected uniform random hits: `0.56` [exact `0.5598`] over B660's 7-rune subset `{æ,n,a,r,t,u,þ}`; `0.02` [exact `0.0205`] over 16-rune Younger Futhark):
- **Single 4-letter match:** `þura` (`Þóra` f. pers. name) appears inside `segB_24_29_RL` (`þþuratar`), `full_nordby_RL`, `full_P20h_RL`, `full_P29single_RL`, and `inverted_only_RL`. **Why this does not solve B660:** (1) `P29` (`φ`) is damaged and ambiguous (`ey` / mirrored `þ` / `þ͡þ`), and `P28` (`ụ`) is broken across the zig-zag fracture; (2) B660's clear-text opening actively uses `ø`/`æ` and dotted runes, whereas spelling *Þóra* with `u` rather than `o`/`ó` is unmotivated; (3) reading `þura` leaves `t a r` (or `t͡A ṛ`) and `r A n æ` unexplained.
- **3-letter substrings:** `raþ` appears in `upright_only_LR` (`araþ`), `nar` in `segA_20_23_LR` (`ænar`), and `tar`/`þur` in `segB_24_29`, but none combines into a grammatical, complete connected Old West Norse clause covering all 10 positions.

### 5.3 Exhaustive Segment Anagrams
- **Segment A (`P20–P23`, `æ n a r` or `h n a r`):** All **24** permutations of `ænar` and all **24** permutations of `hnar` produce **0 exact hits** against the 14-word 4-letter lexicon.
- **Segment B (`P24–P29`, `r a t a r u þ þ`):** **5,040** distinct permutations (`8! / (2!2!2!)`), or **630** without damaged `ụ`:
  - **6** permutations contain the contiguous substring `raþþat` (leaving `r, u` flanking/splitting).
  - **48** permutations contain both `raþ` and `þat` anywhere as disjoint substrings.
  - **904 / 5,040 (`17.9%`)** contain at least one 4-letter attested word from our 14-word lexicon, and **2,384 / 5,040 (`47.3%`)** contain at least one 3-letter word from our 10-word lexicon.
  - This confirms severe permutation underdetermination: short Norse words arise routinely by chance inside an 8-rune multiset containing `{r, a, t, a, r, u, þ, þ}`.

---

## 6. Conclusion

Collation of *NoR* 6 (1991: 14, `φurat͡Aṛ rAnæ`) and Nordby (2018: 98, fig. 22) confirms that **N B660 `r.20–29`** consists of 10 physical positions carrying 12 transliterated values under Nordby's bind-rune split, interrupted by a carved-out erasure lacuna (`–`) and photo-attested dot (`·`) between `P23` and `P24`, damaged by a zig-zag break at `P28` and stippled surface loss across the lower half of `P29`. Key collated findings are: (1) `P20` matches same-stick single-bar `A12 æ` (`ᛅ`), not `A08 h` (`ᚼ`); (2) `P23` (inverted `ᚱ` relative to `r.01–19`, upright in B-direction) and `P24` (upright `ᚱ` relative to `r.01–19`, inverted `ṛ` in B-direction) flank the lacuna as orientation twins; and (3) `r.20–29` fail every complete ordering/formula test (`æinar`, `raþþuþat`, `raþrunar`, `raþþat`) and exhibit high anagrammatic false-positive rates (`17.9%` / `47.3%`). The second inscription therefore remains honestly classified as **`TRAFFIC_CARD_ONLY`**. Direct access to a high-resolution Bryggens Museum photograph of `BRM 237/12219` would be required to resolve the photo-only dot before `P24` and the damaged `P28–P29` strokes.

---

## 7. References

- Knirk, James E. (1991). "Arbeidet ved Runearkivet, Oslo: Nyfunn 1990." *Nytt om runer* Nr. 6 (1991): 13–15. (p. 14, B659 & B660.)
- Nordby, K. Jonas (2018). *Lønnruner. Kryptografi i runeinnskrifter fra vikingtid og middelalder*. PhD thesis, University of Oslo. (pp. 96–102, fig. 22.)
- Seim, Karin Fjellhammer (1990). "Nytt runefunn i Dreggen." *ARKEO: Nytt fra Historisk Museum i Bergen* 1990:2, p. 32. (Cited via *NoR* 6, 1991: 14.)
