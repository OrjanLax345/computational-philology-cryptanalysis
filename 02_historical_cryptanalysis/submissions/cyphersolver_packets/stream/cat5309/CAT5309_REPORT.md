# Catalogue #5309 — Cipher Postcard to Josef Bauer (Mitterfels, Bavaria, 28 March 1900)

**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken; paleographic transcription and negative-result cryptanalysis record)  
**License:** MIT License (see `LICENSE`)  
**Source:** Tobias Schrödel historical cryptographic postcard collection, HCPortal 911, `cpc_1900-03-28_DE_Mitterfels_DE_Mitterfels_` (`https://crypto.hcportal.eu/dashboard/cryptograms/911`).  
**Addressee:** *An Wohlgeboren Herrn Josef Bauer, Hilfs-Lehrer, in Mitterfels.*  
**Postmark:** `MITTERFELS / 28 / MAR / Vor. 10-11 / 00` (3-Pfennig `BAYERN` stamp; local Mitterfels-to-Mitterfels mail).  
**Printer Credit:** `E.B.&C.i.B. 9079.`  
**Printed Front Text:** `GRUSS aus` / `GUTEN ABEND` / *"Ein Freundesgruss, / Wie erquickend und labend, / Und wär' es auch nichts, als: / „Guten Abend!“"*  
**Closing:** Five dashes (`— — — — —`) followed by initials `O. L.` and a faint penciled Kurrent note below the dashes (tail illegible).

## 1. Summary & Cipher Statistics

This 7-line, 24-group (`98`-token) mixed digits-and-Kurrentschrift postcard remains **unbroken** after exhaustive German monoalphabetic, CSP, homophonic, reversed, digraph, and space-free attacks against a 50,000-word German frequency lexicon (`de_50k.txt`). It is archived strictly as a `TRAFFIC_CARD_ONLY` paleographic record (no fabricated break, no silent glyph merges).

- **Words / groups:** `24` (`T1–T2` on upper blue border; `M1–M5` in central frame)
- **Tokens:** `98` (`51` digit / digit-umlaut tokens, `47` Kurrent letter tokens)
- **Unique strict glyphs:** `25` (`1` vs `1_uml`, `l` vs `b`, `u` vs `u_uml`, `9` vs `g` vs `y`, and `cap_U`, `cap_L`, `cap_C` kept separate)
- **Index of Coincidence (IC):** `0.0736` (strict 25-glyph alphabet; German plaintext ≈ `0.076`), `0.0882` (with `1_uml->1` and `b->l`), `0.0963` (central block `M1–M5` merged)
- **Within-word class transitions (`74` pairs):** `D->D = 14`, `D->L = 21`, `L->D = 18`, `L->L = 21` (`47.3%` same-class, `52.7%` cross-class; well below typical German vowel-consonant alternation of `65–72%`)
- **Periodic IC (merged, `p=1..8`):** `p=1: 0.0882`, `p=2: 0.0940`, `p=3: 0.0863`, `p=4: 0.0863`, `p=5: 0.1054`, `p=6: 0.0884`, `p=7: 0.0895`, `p=8: 0.0830`

## 2. Line-by-Line Paleographic Transcription

All visually distinct stroke variants are preserved without silent merging. Case-insensitive-safe ASCII IDs are used in `cat5309_key.tsv` and `cat5309_words.tsv` (`1_uml`, `u_uml`, `cap_U`, `cap_L`, `cap_C`).

| Line | Groups (strict tokens) | Key Ink Observations |
|---|---|---|
| `T1` | `1 n 4` \| `2 i u_uml 8 n` \| `u b n 4` \| `3 n i 1` | Written after printed `GRUSS aus`; double-tick over 3rd glyph of `T1W2` (`u_uml`); `T1W2#4` is a closed figure-`8` (alt: Kurrent `s/f/d`). |
| `T2` | `n 2 1 7 n 4 2 1` | `T2W1#4` (`7`) has a curled top and down-left stem distinct from crossbar `4` at pos 6 (`alt: z/f/y`). |
| `M1` | `cap_U 2 1` \| `cap_L i r b n 2` | `cap_U` (`alt: M/N/V/W`); `cap_L` (`alt: S/f`) with faint upper-left speck. |
| `M2` | `5 i n` \| `a r h f` \| `3 l r` \| `9 cap_C l b` \| `2` \| `1 l 2` | `M2W5` is a standalone `2`; **`M2W6` (`1 l 2`) is underlined in pencil** and repeats identically as `M3W2`. |
| `M3` | `2 1 4 3 f 4 4` \| `1 l 2` \| `2 b 4` \| `1 m g f 1` | `M3W1` contains 6 digits and 1 letter (`f`); pos 3 is open-angle `4` (no crossbar), pos 6–7 carry crossbars; `g` in `M3W4` has a closed oval + looping descender. |
| `M4` | `1 1 y` \| `9 1_uml 2 l 2` \| `5 f l` \| `2 f y 1` | `M4W2#2` (`1_uml`) shows two razor-sharp parallel ticks `//` directly over `1`; `y` has an open-cup top + right-up looped descender (distinct from `9` and `g`). |
| `M5` | `1 m` \| `9 l 9 b 2` \| `5 1 4 l b l 2` | `M5W2#3` (`9`) partly crosses a vertical watermark line; `M5W2#4` shows a slight right curl (`b`, alt: `l`); `M5W3#1` (`5`) top is overlapped by `M4W4` `y` descender; `l-b-l` is crisp. |

### Notable Structural Observations

1. **Digits are not vowel-only:** `M3W1` (`2 1 4 3 f 4 4`) contains 6 digits in 7 positions and `T2W1` (`n 2 1 7 n 4 2 1`) contains 6 digits in 8 positions, ruling out simple `{a,e,i,o,u} -> {1..5}` encoding.
2. **Sharp positional skew:** `5` is `3/3` word-initial (`M2W1`, `M4W3`, `M5W3`); `9` is `3/4` word-initial; `l` (`0/9`), `b` (`0/6`), `f` (`0/5`), and `4` (`0/8`) are never word-initial; `l 2` / `b 2` closes 5 words in the central block (`M2W6`, `M3W2`, `M4W2`, `M5W2`, `M5W3`).
3. **Key umlaut & pairwise constraint:** `M4W2` (`9 1_uml 2 l 2`, pattern `ABCDC`) and `M5W2` (`9 l 9 [b/l] 2`, pattern `ABACD` / `ABABC`) produce **0** consistent German word pairs across all 50,000 entries of `de_50k.txt` (both umlaut-collapsed and raw `ä/ö/ü`).

## 3. Documented Negative-Result Sweeps

| Attack / Statistic | Reference | Outcome |
|---|---|---|
| German 1-to-1 monoalphabetic SA (`1_uml->1`, `b!=l`, 40×6000) | `de_50k.txt` | 0 breaks (best `10/24` dict hits, score `-669.9`) |
| German 1-to-1 monoalphabetic SA (`1_uml->1`, `b->l`, 40×6000) | `de_50k.txt` | 0 breaks (best `12/24` dict hits, score `-688.0`) |
| Exact & relaxed German CSP (8 anchor words, 4 variants) | `de_50k.txt` | 0 solutions |
| Pairwise CSP: `M5W2` + `M4W2` (raw umlauts + collapsed) | `de_50k.txt` | 0 consistent German word pairs |
| Leave-one-out CSP (8 core words, 24 subsets) | `de_50k.txt` (`freq>=30`) | 0 valid subsets for `9l9l2` / `9l9b2`; 10 spurious hits only using OCR artifact `lhnen` |
| Homophonic many-to-1 SA (all & mid, fwd & rev) | `de_50k.txt` | Overfit vowel/consonant gibberish |
| Reversed 1-to-1 SA (word-sep & space-free) | `de_50k.txt` | 0 breaks (best `-12.485/quadgram` vs `~-8.5` to `-10.0`) |
| Single-symbol digraph scan (`1,2,l,4,f` × `ch,ei,ie,en,er,sch`) | `de_50k.txt` | 0 candidates above threshold |
| Space-free continuous 1-to-1 SA (ALL/MID) | `de_50k.txt` | 0 breaks (best `-13.315` to `-14.048/quadgram`) |
| Periodic IC (`p=1..8`, merged) | intrinsic | Flat high IC (`0.0830–0.1054`), no polyalphabetic flattening |

## 4. Reproduction & Source File Digests

Run `python -B replay_cat5309.py` (read-only by default; pass `--write` to regenerate JSON/TSVs) and `python -B verify_cat5309.py`. Raw postcard scans are not bundled. Note: `api.hcportal.eu/api/v1/cryptograms/911` returned HTTP 466; both unconverted original scans (`3410×2265`) and large conversions (`1024×680`) downloaded cleanly via Python `urllib.request`.

| Local Source File | Bytes | SHA-256 |
|---|---:|---|
| `pic_orig.jpg` | 1050990 | `09ea8a85b0f7e1205cabdb5c6926b4b6003ccf963c83dd478a6571c3664a564d` |
| `adr_orig.jpg` | 878910 | `2bd99cf17d41beb70df72c33e4e7a01ca605a6f496ce183f43aaa7258b135227` |
| `pic_large.jpg` | 150313 | `32f6eb76916572d049b2b8ce6831132f8461fd98bc2e35c1fad8613d61a33bfc` |
| `adr_large.jpg` | 121176 | `8acd58a0672397650b0fca9b004124e45c2a533f4e692bdacb7e6a42a5a3072a` |
