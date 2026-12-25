# Catalogue #2385 — Archival & Cryptanalytic Audit Report

- **Target:** Catalogue `#2385` (`ASF, Mediceo avanti il Principato, filza LXXV, doc. 15`)
- **Correspondents:** Cosimo Sassetti -> Piero di Lorenzo de' Medici
- **Catalogue Listed Date:** `[June 1494]`
- **Verified Manuscript Date:** **6 August 1494** (`Cosimo suo salutem addi vi dagosto 1494.`)
- **Classification:** **`TRAFFIC_CARD_ONLY`** (honest negative key-match; zero decipherment claimed for doc. 15)
- **Prior Upstream Work:** `dbourdeau/cyphersolver#1124` (Brice Dudout, 30 Nov 2026; closed 10 Dec 2026)

## 1. Executive Summary

Following up on upstream issue `#1124`, we downloaded 35 primary ASF MAP IIIF images (docs. 14, 15, 16/18, 17, 20 in `filza LXXV`, plus `docs. 175-190` in `filza LXXII` covering every key and nomenclator sheet at `cc. 211-222`) directly at full resolution with zero access blocks.

We **independently confirm** Brice Dudout's core finding that `doc. 15` is **not** written in the homophonic alphabet of the glossed secretary letters `doc. 14` (8 June 1494) and `doc. 17` (20 June 1494), and **cannot** be decoded by `MAP LXXII doc. 184` ("Con Lionetto"). We also contribute **four new primary-source corrections and quantitative proofs** not recorded in `#1124`:

1. **Date correction for `doc. 15`:** The signature/date line on `A0000034.ptif` clearly reads **`Cosimo suo salutem addi vi dagosto 1494.`** (**6 August 1494**, *not* June 1494). This is corroborated by its matching autograph sibling in the same filza (`A0000037.jpg`, Cosimo Sassetti to M. Tommaso, identically signed `Cosimo suo salutem adi vi dagosto 94`). Doc. 15 was written **59 days after doc. 14** and **47 days after doc. 17**, explaining why a different cipher key is plausible.
2. **Scribal corrections in `doc. 15`:** High-resolution crops (`5x`) show **two explicit horizontal strikethroughs** inside the cipher block: `fo` crossed out right before `long_s` at the start of line 1, and a ~7-stroke run ending in `qqq` crossed out on line 2 right before the clean 7-token tail (`q phi o H + C. q`). In addition, an ambiguous inline segment between `four_dot` and the line-2 strikethrough resembles `ot roi 196` (clear text + inline nomenclator number, or 8 cipher tokens). Separating struck-out text and the ambiguous segment yields **35 core cipher tokens** (independently reproducing `#1124`'s count of 35; **43 extended** if `ot roi 196` are cipher tokens), with **30 fine-grained glyph labels** (`~27` if `q`-tail variants and `+/t` cross variants are merged).
3. **Full `MAP LXXII doc. 184` ("Con Lionetto") audit + pre-1490 dating:** Testing `doc. 184` (`c. 216 r/v`, `A0000429/430.ptif`) *including* its `Duplicatae` (`cc = dotted_circle`, `ll = gamma`, `mm = Pi`) and nomenclator (`phi = Filippo Strozzi`, `inv. tri. = Francesco Sassetti`, `barred square = D. de Borbon`) covers **21/35 (60.0%)** of core tokens, but decodes to non-Italian gibberish (`ccllaerfrmmmshdrrtfs`; Italian bigram avg **`0.3421`** vs random-Italian baseline mean **`0.4321`**, p95 **`0.7412`**, Italian plaintext control **`0.7476`**). Critically, `doc. 184` names **Francesco Sassetti** (d. 31 March 1490), **Filippo Strozzi** (d. May 1491), and **Rex Ferdinandus** (d. 25 January 1494) alongside Cosimo & Galeazzo Sassetti and `Ragione di Lione` — proving `doc. 184` is a **pre-1490 Lorenzo-era bank key**, not a 1494 Piero-era key.
4. **Complete sweep of `MAP LXXII cc. 207-232` (`docs. 175-190`):** All **9** cipher key/nomenclator sheets (`docs. 179, 180, 181, 182, 183, 184, 185, 186, 188`) were inspected visually; **none** contains doc. 15's signature glyph set (`dotted_C`, `barred_A`, `corner_L`, `five_dots`, `omega`, `cap_M`, `cap_N`, `barred_square` together). `Docs. 175-178` and `189-190` are letters/memos (note: `doc. 177`, `c. 209`, is a heavily glossed Lorenzo-era cipher letter, distinct from doc. 15).

## 2. Quantitative Key-Test Summary

| Test | Tokens | Covered | Coverage | Decoded Output (letters only) | Bigram Avg | Notes |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| `MAP LXXV docs. 14/17` (strict) | 35 | 11 | 0.3143 | `sesisnnses` | - | Excludes loose conflations |
| `MAP LXXV docs. 14/17` (loose) | 35 | 14 | 0.4000 | `lsoesisnnsoes` | - | Closest to `#1124`'s 13/35 (0.37) |
| `MAP LXXII doc. 184` (core 35, incl. Duplicatae + nom.) | 35 | 21 | 0.6000 | `ccllaerfrmmmshdrrtfs` | **0.3421** | Below random mean (0.4321) |
| Random-Italian baseline (2000 trials, seed 2385) | 35 | 35 | 1.0000 | (synthetic) | 0.4321 | p95 = 0.7412, max = 1.0118 |
| Italian control (`delducadinemorsodisarmatapiacerebbeafirenze`) | 42 | 42 | 1.0000 | plaintext | **0.7476** | True Italian reference |

### Verified `MAP LXXV doc. 14` Period Gloss Check

At `3x` zoom on `A0000032.ptif` line 15, the period interlinear gloss **`del duca di nemorso`** maps cleanly under the secretary's homophonic table:

`theta + xi | theta X 2 epsilon | [=] | theta p K 3 6 S e g S` -> **`delducadinemorso`** (`exact_match = True`).

Nomenclator codes confirmed inline in `doc. 14`: `69 = armata`, `L7 = orlans`. `Doc. 17` (`A0000039.ptif`, 20 June 1494) shares the exact same hand and sign alphabet (`theta + xi = del`, `4 = g`, `1 = a`, `X = u`, `p = i`, `K = n`, `3 = e`, `S = o`).

## 3. All 9 `MAP LXXII` Key/Nomenclator Sheets Audited (`cc. 211-222`)

| Doc | Folio | Image | Era / Identifier | `square` | `N` | `M` | `dotted_C` | `5-dots` | `omega` | Verdict |
| ---: | --- | --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| 179 | c. 211 | `A0000419` | Ferrando, Lo' d' Medici | N | N | N | N | N | N | NO_MATCH (digit+Greek) |
| 180 | c. 212 | `A0000421` | Agnolo della Pergola, Piccinino (1430s-40s) | Y | N | Y | N | N | N | NO_MATCH |
| 181 | c. 213 | `A0000423` | Short nomenclator slip (Ferrando, Calabria) | Y | N | N | N | N | N | NO_MATCH (no alphabet) |
| 182 | c. 214 | `A0000425` | Lucca/Pietrasanta/Cosimo/Lorenzo Tuscan cipher | Y | Y | Y | N | Y | N | NO_MATCH |
| 183 | c. 215 | `A0000427` | Re di Francia/Spagna, Lo' d' Medici | N | Y | N | N | N | N | NO_MATCH |
| 184 | c. 216 r/v | `A0000429/430` | "Con Lionetto"; Sassetti/Lione (pre-1490) | Y | N | N | N | N | N | NO_MATCH (bigram 0.3421) |
| 185 | c. 217 | `A0000431` | Duca di Ferrara, Conte Girolamo (pre-1488) | Y | Y | N | N | N | N | NO_MATCH |
| 186 | c. 218 | `A0000433` | Homophonic sheet w/ large null/Duplicatae block | N | N | N | N | N | N | NO_MATCH |
| 188 | c. 222 | `A0000439` | Same family as doc. 183 (Lorenzo era) | N | Y | N | N | N | N | NO_MATCH |

## 4. Recommended Next Archival Steps

1. Search ASF MAP **filze of Piero di Lorenzo's 1494 correspondence** (especially Lyon/France, August-October 1494) for other **autograph** notes signed `Cosimo suo salutem` (same hand as `doc. 15` and `A0000037.jpg`), checking for any glossed cipher line or the `196` nomenclator code.
2. Update Catalogue `#2385`'s `date` field upstream from `[June 1494]` to `6 August 1494` (`addi vi dagosto 1494`), and note the two scribal strikethroughs in `folio_note` and the pre-1490 terminus ante quem for `MAP LXXII doc. 184`.
3. Keep `doc. 15` classified **`TRAFFIC_CARD_ONLY`** / open (35 core tokens is far too short for reliable unkeyed cryptanalysis without its matching key sheet or a longer sibling text in the same autograph hand).

## 5. Reproduction & Integrity

- Replay script: `replay_cat2385.py` (stdlib-only)
- Verifier script: `verify_cat2385.py` (stdlib-only)
- Output record: `cat2385_verified.json`
- Archived images: 35 JPGs in `images/` (30 tracked with full bytes & SHA-256 in `download_manifest.json`, `map72_download_manifest.json`, and `map72_extra_manifest.json`; 5 extra inspection images `map72_d175..d179` also saved locally)
- Blocked sources: **0**
