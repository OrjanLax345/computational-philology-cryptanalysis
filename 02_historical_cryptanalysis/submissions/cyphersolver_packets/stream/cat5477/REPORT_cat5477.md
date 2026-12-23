# Catalogue #5477 — HCPortal 1114: Budapest Cipher Postcard to Etelka Lutz (1912-01-04)

**License:** MIT License (see `LICENSE`).
**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken, mathematically underdetermined transcription & paleographic record — archive mirror only, no upstream issue staged).

## Metadata & Provenance
- **Catalogue ID:** 5477 (Historic Ciphers Portal 1114, Tobias Schrödel cryptographic postcard collection)
- **Postmark:** `BUDAPEST / 912 JAN 4 - N 12` over an intact green 5 fillér Hungarian stamp
- **Address side (Hungarian cursive):** `Őnagysága / Lutz Etelka úrhölgynek / Budapest / Üllői út 16-11` *(alternate reading: `16-II`)*
- **Picture side:** Cherub, heart, and doves postcard; two short dark-ink cipher lines at lower right
- **Primary scans inspected (not redistributed):**
  - Unconverted picture original (`3468x2298`, 1,174,296 bytes, SHA-256 `0321835f236ba96c1c1890e912c7676193fbc761c94aecb343778675bdb736b6`)
  - Unconverted address original (`3468x2298`, 808,450 bytes, SHA-256 `a40780c9485a0a6b1b35c8c7ca1a6a1208286a69993d3f794df75d497c584308`)
  - Large picture conversion (`1024x679`, 155,677 bytes, SHA-256 `0e7e07955d472080fea3695e2d0735f048179d1c4c7ccbeb4f5caafe22d78297`)

## Transcription (2 Lines, 17 Tokens + 2 Punctuation Marks)
| Line | Tokens (strict variant labels) | Raw reading |
|---|---|---|
| 1 | `3 o 2 o ROM_I o ROM_III a` | `3 o 2 o I o III , a` |
| 2 | `9 i c i x a 5_joined a 5_detached_cap` | `9 i c i x a 5 a 5 .` |

- **Strict distinct glyphs:** 12 (`8` vowel-candidate occurrences: `o` 3×, `a` 3×, `i` 2×; `9` consonant tokens across `9` strict labels, or `8` if merging `5_joined` and `5_detached_cap`).
- **Index of coincidence:** `0.0515` strict (`0.0588` if `5_joined` and `5_detached_cap` are merged).
- **Glyph inventory:** see `cat5477_key.tsv` (generated programmatically by `replay_cat5477.py --write`).

## Paleographic Audit & Corrections to Prior Public Note
An earlier public partial note (`JOPPA5/hcsolve`, `hcp-1114`, 2026-11-03) also left the card undeciphered. Inspecting the unconverted `3468x2298` original alongside watermark-separated luminance-thresholded ink images (`lum < 95` and `lum < 120`) clarifies three strokes:

1. **`I` (L1#5) and `III` (L1#7):** Both carry full horizontal top and bottom serif bars drawn in the **same dark ink** as the vertical stems (consistent calligraphic Roman numeral styling). They do not have separate "lighter-ink overbars"; the lighter gray behind them is the portal watermark.
2. **Final `5` (L2#9, `5_detached_cap`):** There is no separate overbar above an intact `5`. Both `5`s share the same handwritten digit-`5` construction with a downward-hooked horizontal cap; on L2#9 the pen lifted slightly, leaving a ~5 px white gap between stem and cap. To avoid silent merging, `5_joined` and `5_detached_cap` remain separate rows in `cat5477_key.tsv`.
3. **Address line 4 & stamp:** The street detail reads `16-11` (two slanted entrance-hooked `1`s matching the `1` in `16`; `16-II` for second floor remains a plausible alternate reading). No handwriting is visible around or beneath the intact 5 fillér stamp.
4. **Print vs. cursive `9`:** On the address side, cursive `g` in `Őnagysága` closes with a narrow upward return loop, whereas L2#1 (`9`) has a simple open left-curving descender matching print-style digit `9`.

## Why the Cryptogram Remains Unbroken
- **Below unicity distance:** Removing the 8 clear-looking vowel tokens (`o, i, a`) leaves only **9 consonant tokens** with either **1 repeat** (if `5_joined = 5_detached_cap`) or **0 repeats** (if distinct), and no companion postcards by the same hand or external key table.
- **Unconfirmed `Csókolom` hypothesis:** Reading line 1 as Hungarian *Csókolom* ("I kiss you", `cs=3, k=2, l=1[I], m=3[III]`) fits the vowel alternation and the closing comma before `a`, but programmatic testing across 8 reference alphabets (Hungarian 44-letter full, 31-letter short, Latin 26-letter, QWERTZ, each full and consonant-only, forward and reversed) yields **0 direct full-modulus Caesar shift hits** and **0 digital-root hits** producing `(3, 2, 1, 3)` for `(cs/c, k, l, m)`.
- **Line 2 remains unconstrained:** Without an underlying numbering rule or second sample, fitting Hungarian words onto `a _i_i_a_a_` would be speculation rather than decryption.

## Verification
- `python -B replay_cat5477.py` — read-only deterministic check against `cat5477_key.tsv`, `cat5477_lines.tsv`, and `cat5477_verified.json`.
- `python -B verify_cat5477.py` — standalone structural, count, IC, and non-merge verifier (works inside the mirror without `packet_manifest.json`).
