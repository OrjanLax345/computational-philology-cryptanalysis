# Catalogue #5316 — Cipher Postcard to Maud Wick (Galesburg to Galva, Ill., 15 April 1907)

**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken, mathematically underdetermined single-line symbol cipher; archive-mirror-only record, no staged upstream issue).
**Licence:** MIT License (see `LICENSE`). No raw archive scans are embedded or committed.

## 1. Source Metadata & Checksums

- **Catalogue ID:** 5316
- **HCPortal ID:** 920
- **Shelfmark:** Private historical postcard, HCPortal cryptogram 920, `cpc_1907-04-15_USA_Galesburg, Illinois_USA_Calva, Illinois_`
- **Date:** 1907-04-15
- **Front caption:** `EAST MAIN ST. FROM CENTRAL PARK, GALESBURG, ILLS.` / `HAND COLORED WORK. PECKS CHINA STORE PUB.`
- **Coverage limitation:** `api.hcportal.eu/api/v1/cryptograms/920` returned HTTP 466 and no address/back-side (`adr`) scan URL is listed in the catalogue entry. The unconverted high-resolution front scan (`3410×2265`) was archived directly via `urllib.request`.
- **Source scans (SHA-256 verified against local downloads):**
  - `pic_orig.jpg` (`3410×2265`, 1831796 bytes): `c1ffb80d3eb90eac3a24bac95099b0546939a24e1db95d6dc3950dbc30127685`
  - `pic_large.jpg` (`1024×680`, 193319 bytes): `1e511eed622b58a571daec945ad6c3bde102669667a16459f51623c95a2d8252`

## 2. Paleographic Transcription (Strict Unmerged Forms)

A single line of dark-ink symbol handwriting runs along the bottom white margin below the printed caption:

- **W1 (3):** `PHI Q_LOOP Y_MARK`
- **W2 (4):** `K_BAR PLUS BAR TRIPLE_BAR`
- **W3 (6):** `D_BAR OMEGA O_STEM_R D2 E_REV HASH`
- **W4 (3):** `TRI_UP PLUS T_WAVE`
- **W5 (3 incl. dot):** `PLUS DOT F_MARK`
- **W6 (9, quoted):** `"TRIPLE_BAR PLUS PHI OMEGA K_BAR PLUS D2 E_HOOK TRI_UP"` (right-pointing ink arrow `->` beneath `K_BAR PLUS D2`)
- **W7 (marker):** `*_` (closing underlined asterisk)

### Visually Distinct Pairs Kept Unmerged

1. `PHI` (`W1P1`, `W6P3`: oval with diagonal stem **through** it) vs. `O_STEM_R` (`W3P3`: loop with vertical stem on **right** edge).
2. `TRIPLE_BAR` (`W2P4`, `W6P1`: **1** vertical crossed by **3** horizontal bars) vs. `HASH` (`W3P6`: **2** slanted verticals crossed by **2** horizontal bars).
3. `E_REV` (`W3P5`: curved reversed-`E` opening left) vs. `E_HOOK` (`W6P8`: curved hook with crossbar opening up-left).
4. `DOT` (`W5P2`: raised solid ink dot between `PLUS` and `F_MARK`) recorded explicitly rather than silently dropped.

## 3. Statistics & Index of Coincidence

- **Lines:** `1` (`6` cipher word groups + `1` closing underlined asterisk marker)
- **Strict glyph tokens:** `28` (`18` unique forms = `7` attested >=2× + `11` singletons `1×`)
- **Tokens excluding `DOT`:** `27` (`17` unique strict; `15` unique if `O_STEM_R=PHI` and `E_HOOK=E_REV`)
- **Index of Coincidence:**
  - Strict (`n=28`, `k=18`): `0.0423`
  - Excluding `DOT` (`n=27`, `k=17`): `0.0456`
  - Merged `PHI/O_STEM_R` & `E_REV/E_HOOK` (`n=28`, `k=16`): `0.0503`
  - Merged & excluding `DOT` (`n=27`, `k=15`): `0.0541`

## 4. Negative-Result Cryptanalytic Sweeps

| Method | Corpus / Scope | Result |
|---|---|---|
| Exact monoalphabetic CSP (strict 28) | `en10k` (10,000 words) | 0 solutions |
| Exact monoalphabetic CSP (merged `PHI`/`E_HOOK`) | `en10k` (10,000 words) | 0 solutions |
| Exact monoalphabetic CSP (`DOT` dropped) | `en10k` (10,000 words) | 0 solutions |
| Exact CSP with all 1-splits of `W6` | `en10k` (10,000 words) | 0 coherent English sentences |
| Joint `(W2, W3, W4, W6)` CSP (7 variant merges) | 11,526-word multi-book EN vocab | 0 joint hits |
| Reversed `(W2, W3, W4, W6)` CSP | `en10k` (10,000 words) | 0 joint hits |
| Joint `(W2, W3, W6)` German CSP | `de_words.txt` (39,351 words) | 1 non-idiomatic hit (`LIPS / NUMERO / SIMULIERT`) |
| Quadgram SA (EN, DE, FR) | `en26`/`de26`/`fr26_quad.bin` (strict, merged, split, reversed) | noise (`-3.76` to `-4.14`/quad) |

## 5. Assessment & Unblocking Condition

At `28` glyphs (`18` distinct, `IC=0.0423`) with a quoted 9-character group (`W6`) and no address-side message (`adr`), the front scan alone is below effective monoalphabetic unicity and yields no coherent English, German, or French plaintext under standard word-pattern or quadgram attacks. This card should be re-attacked if the address side (`adr`) or additional Galesburg/Galva 1907 postcards by the same hand become available.

## 6. Reproducible Verification

- `replay_cat5316.py`: read-only by default; `--write` regenerates `verified_cat5316.json`, `cat5316_glyphs.tsv`, and `cat5316_tokens.tsv`.
- `verify_cat5316.py`: standalone verifier checking whitelist presence, zero-occurrence hygiene, token-to-glyph tally parity, IC and SHA-256 report parity, and read-only replay invariance.
