# Catalogue #7267 — Numerical Cipher on Imst in Tirol Postcard (1904)

- **Verdict:** `TRAFFIC_CARD_ONLY` (unbroken archival cipher card; no plaintext recovered)
- **Catalogue ID:** `7267`
- **Shelfmark / Source:** Private original, Willhaben listing `949834949`; Purger & Co., München, Photochromiekarte `2804` (*Imst in Tirol*)
- **Listing Status:** Expired (listing URL redirects to the generic category page; only the two archived CDN images remain accessible)
- **Date:** Front sky date `Imst am 18/9 [9/8] 1904`; arrival postmark `HIRSCHBACH / 20 [?] / 9 / 04`
- **Presumed Language:** German (Austrian address and cleartext greeting)
- **AI Credit:** Google Gemini (via Google Antigravity)
- **License:** MIT License (Copyright (c) 2026)

## 1. Source Artifacts & SHA-256 Digests

| File | Role | Format | Dimensions | Bytes | SHA-256 |
| --- | --- | --- | --- | ---: | --- |
| `img1.jpg` | Front (picture side, 4-line sky cipher + bottom cleartext) | WEBP | 768x1024 | 66722 | `5fb03a9d21cefc53cd614868ec9e7db8c0a4f44fe87287a5ac3dfa3a810d66e3` |
| `img2.jpg` | Back (address side, postmark + stamp + printer line) | WEBP | 768x1024 | 49466 | `5e996a314427a456990d6787e50b0ffd40b643fd074401d514e7d13cca014949` |

Original source URLs (archived CDN images):
- Front: `https://cache.willhaben.at/mmo/9/949/834/949_588913544.jpg`
- Back: `https://cache.willhaben.at/mmo/9/949/834/949_-1036326029.jpg`

Note: Both URLs serve `image/webp` payloads under `.jpg` filenames. Raw images are excluded from this text-only packet.

## 2. Cleartext Context

**Front (picture side):**
- Printed title: `Imst in Tirol.`
- Top-right sky date (same blue ink): `Imst am 18/9 [9/8] 1904`
- Bottom border cleartext: `Viele Grüße an dich und Eltern und Geschwister [?] von Deinem Bruder Josef.`

**Back (address side):**
- Printed header: `Correspondenz-Karte.`
- Printer line (lower left): `Purger & Co., München, Photochromiekarte 2804`
- Postage: Austrian 5 heller turquoise Kaiser Franz Joseph stamp with diagonal wavy cancel
- Postmark (upper left): `HIRSCHBACH / 20 [?] / 9 / 04`
- Address: `An Fräulein Maria Zuschrott / bedienstet beim Bürgermeister / in Hirschbach / bei Freistadt Ob. Öst.`

Prior-work sweep: Web search for listing ID `949834949`, `Imst`/`Hirschbach`/`Zuschrott`, and Austrian 1900–1904 numeric postcard ciphers returned no prior published solution or transcription.

## 3. Paleographic Transcription (Tentative Raw Ink Only)

The picture side was deskewed by `+0.99 deg` and examined at `10x` zoom (color and normalized red-channel crops). In the `768x1024` lossy WebP scan, each handwritten cipher digit spans roughly `3-5 x 6-8 px`. In addition, the painted church spire overlaps the word separator `x` after `L3_W5` and bisects the first digit of `L4_W2_T3`.

All 53 tokens are exported individually with deskewed x-coordinates, confidence tags (`MED=15`, `LOW=38`), and candidate alternates in `cat7267_groups.tsv`:

- `L1`: `22.16.92.90x11.00x42.54.42.11.32.22x!` (word lengths `[4, 2, 6]`)
- `L2`: `42.05.12x56.21.92x15.92x42.05.12.69.12.23.94x.` (word lengths `[3, 3, 2, 7]`)
- `L3`: `42.22.14x12.62x15.16x90.05x10.62x02.52x12.11.34.22x` (word lengths `[3, 2, 2, 2, 2, 2, 4]`)
- `L4`: `57.12.22.22.42.62x52.11.42x.` (word lengths `[6, 3]`)

Key structural observations directly visible in ink:
1. **Separator scheme:** Intra-word tokens are separated by dots (`.`), and **all 16 word groups** end with the letter `x` (including `x!` at the end of `L1`, `x.` at the end of `L2`, and `x.` at the end of `L4`). This matches early-1900s German postcard cipher practice (`x` as word/null delimiter).
2. **Repeated trigram prefix in `L2`:** Word 1 (`42.05.12`) matches the opening three tokens of Word 4 (`42.05.12.69.12.23.94`) down to stroke slant, an 8-token offset (`W1_T1` to `W4_T1`).
3. **Unusually long streak of 2-token words in `L3`:** `L3` shows five consecutive 2-token `x`-delimited groups (`12.62x15.16x90.05x10.62x02.52x`).
4. **Severe second-digit skew:** Across all 53 tentative tokens, `d2 = 2` (or a cursive `2`/`x`-like glyph) accounts for `29/53` (`54.7%`; up to `32/53` under an earlier reading variant), yielding `IoC(d2) = 0.3200` compared to `IoC(d1) = 0.1531` and pair-level `IoC = 0.0508` (`24` distinct pairs). Notably, `d1` spans `{0,1,2,3,4,5,6,9}` (no `7` or `8`), and `d2` spans `{0,1,2,3,4,5,6,7,9}` (no `8`).

## 4. Cryptanalytic Attacks Executed (All Negative)

### Reproduced deterministically by `replay_cat7267.py` (reads `cat7267_groups.tsv` directly)

1. **Affine / linear mod 100 (`a*v + b mod 100`, `a=1..99`, `b=0..99`):** `0` injective hits mapping all 24 distinct tokens into `[1..26]` or `[0..30]` for either forward or reversed digits.
2. **Caesar / Atbash mod 26** on `int(t) % 26`, `int(t[::-1]) % 26`, `(d1 + d2) % 26`, and `(d1 * d2) % 26`: no coherent German output (best score `7.91` on `dprod_mod26`: `EGSA BA IUIBGE IAC ECS FS ...`).
3. **Contextual Vigenere / Beaufort / Gronsfeld (`96` trials)** across 16 keys (`JOSEF`, `MARIA`, `IMST`, `TIROL`, `HIRSCHBACH`, `ZUSCHROTT`, `FREISTADT`, `BRUDER`, `LIEBE`, `GRUSS`, `1904`, `1809`, `2009`, `1891904`, `2091904`, `18904`), forward and reversed digits mod 26, add/sub/Beaufort: best score `-2.04` (`fwd_mod26,BRUDER,beau`: `FBGR TR LPESYV LMI ZJD MD ...`).

### Additional exploratory sweeps (outside `replay_cat7267.py`)

4. **German word-pattern CSP (`W2_STRICT`, `W3_STRICT`):** Tested on an earlier 20-distinct variant; yielded 2 partial overlaps that collapsed into gibberish on remaining lines.
5. **Permutation search on `d2 = 2` tokens:** Exhaustive `5,040` permutations assigning `{E,N,I,S,R,A,T}` to the seven `x2` tokens (`{42,12,22,62,52,92,32}`); top German bigram score (`21.5`) produced non-words (`TEENAR`, `STTENA`).
6. **Simulated annealing monoalphabetic hill-climb:** `250` restarts each on the 20-distinct variant and the deskewed 24-distinct TSV reading using German unigram/bigram/trigram/word scoring; no coherent German sentence emerged.

## 5. Verdict & Path Forward

Because the original listing is expired and the only surviving image places each cipher digit in roughly `3-5 x 6-8 px` of lossy WebP compression (`38/53` tokens rated `LOW` confidence), **no honest plaintext break can be claimed** (`TRAFFIC_CARD_ONLY`). The structural regularity (`x` word dividers, `.` intra-word dividers, `L2` prefix repeat `42.05.12`, and heavy `d2=2` skew) confirms this is a genuine cipher message rather than random marks, likely a personal 1904 numeric substitution or keyed table. A `300-600 dpi` lossless scan of the original postcard would resolve the ambiguous `LOW`-confidence digit pairs and test whether `4x`/`9x`/`1x` glyphs contain cursive `x` or `2` and whether the `L3` streak reflects word delimiters or syllable codes.
