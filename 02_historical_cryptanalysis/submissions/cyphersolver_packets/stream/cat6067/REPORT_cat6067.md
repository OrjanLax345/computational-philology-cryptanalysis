# Catalogue #6067 — *Le Figaro* Number-Pair Cipher (29 November 1892)

**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken without the printed source edition; **high-priority Tier-2 `book_cipher` nomination** across a 46-notice corpus).
**Archive:** *Le Figaro* (Paris), *Correspondances personnelles*, 29 Nov 1892 (`18921129.jpg`), pooled with all 11 1892 notices (`#6066–#6076`) and 3 1893 siblings (`#6078–#6080`).
**Attribution:** Google Gemini (via Google Antigravity)
**License:** MIT License (see LICENSE)

## 1. Key Findings

Pooling `#6066–#6076` (1892-11-27 to 1892-12-30, `131` pairs) with `#6078–#6080` (1893-05-07 to 1893-06-11, `19` pairs) establishes **one shared two-coordinate `(p, q)` book/dictionary/codebook cipher** spanning **`46` catalogued *Le Figaro* notices** through `1894-01-11`:

- **Coordinate bounds:** `p ∈ [1..391]`, `q ∈ [1..56]` (ornamental drop-cap digits merge into the leading number: `[2]71,16 = 271,16`, `[3]91,2 = 391,2`, `[3]0,13 = 30,13`, `[1]69,7 = 169,7`).
- **Extreme repeat excess:**
  - 1892 (`11` notices, `131` pairs, `117` unique): **`18` exact-pair collisions vs `0.3889` uniform expectation (`46.29×`, Poisson `p < 1e-16`)**; same-`p` collisions `39` vs `21.78` (`1.79×`).
  - Pooled (`14` notices, `150` pairs, `135` unique): **`19` exact-pair collisions vs `0.5104` expected (`37.23×`, Poisson `p < 1e-16`)**; same-`p` collisions `45` vs `28.58` (`1.57×`).
- **Monotonic `q`-decay & `q=1` spike (page-length signature):**
  - `q = 01–09`: `37` (`4.11`/slot) → `10–19`: `32` (`3.20`) → `20–29`: `29` (`2.90`) → `30–39`: `24` (`2.40`) → `40–49`: `19` (`1.90`) → `50–56`: `9` (`1.29`).
  - Uniformity test (1892): `χ² = 19.22` (`df = 5`); pooled: `χ² = 15.72` (`df = 5`). `q = 1` appears **`9` times** vs `2.34` expected (1892) / `2.68` (pooled) — diagnostic of variable-length printed pages (or top-of-page common entries) rather than a fixed 56-row grid.
- **High-value syntactic anchors & historical context:**
  - `271,16` (`4×`: `#6066`, `#6067` opener, `#6072`, `#6076` opener)
  - `254,52` (`3×`: `#6071`, `#6072`, `#6076`)
  - `10,51` (`2×` in 1893: `#6078` `et v 10,51 360,16 m l.`, `#6079` `J v 10,51 30,7 mais` — shares `m l.` closing tag with `#6072`)
  - `155,24` (`2×`: `v 155,24` in `#6068` & `#6073`, likely a verb after `vous`)
  - `274,19` (`2×`: `aurait 274,19 abouti.` in `#6067`, `donc 42,50 et 274,19` in `#6070`)
  - `14,4` (`2×` in `#6076`)
  - Notice `#6069` (`1892-12-02`) explicitly names **`Chambre Députés`** at the height of the French Panama Canal scandal.

## 2. Verbatim Transcriptions (14 Notices)

| Cat | Date | Verbatim Transcription |
| :---: | :---: | :--- |
| `#6066` | 1892-11-27 | `391,2 - 382,22 - 261,42 - 271,16 - 356,6 - 112,17 - 327,18 - 292,36 - 127,45 - 250,9 - 8,9 - si - 156,8 - 325,28 - 199,7 - 310,45 - 312,46 - 49,20 - 287,15 - 341,34 - 353,1 - 53,41 - 117,37 - Géo.` |
| **`#6067`** | **1892-11-29** | **`271,16 . 258,30 . 124,5 . 287,25 . m' . 1,7 . 272,30 aurait 274,19 abouti. Nouvelle. Dix. Zy.`** |
| `#6068` | 1892-11-30 | `77,43 v 155,24 . 265,4 . 221,12 . 217,4 . 112,6 . 145,4 . xv.` |
| `#6069` | 1892-12-02 | `30,13 . 378,30 serai 334,33 . 187,56 . 88,44 . 100,18 . 52,31 . 286,11 . Chambre Députés. Si venez pas 113,30 . 187,56 et 365,27 . 220,26 . 262,28 ut.` |
| `#6070` | 1892-12-07 | `V. fais les 2 295,29 . Par 297,41 319,1 261,30 342,48 . Il sera 51,25 ou 379,9 339,9 v. 389,30 . Avez 304,27 . Devons-n. 4,25 352,26 108,1 donc 42,50 et 274,19 195,8 ? 138,1 322,31 . Vaut-il pas 236,32 29,11 q. p.` |
| `#6071` | 1892-12-10 | `51,28 261,30 22,9 216,4 29,19 . à 223,1 254,52 o. n.` |
| `#6072` | 1892-12-13 | `169,7 42,52 342,1 ma 290,28 254,52 et m 322,7 87,21 271,16 77,34 199,3 189,4 188,48 et 292,29 126,37 m l.` |
| `#6073` | 1892-12-15 | `Pas osé v 313,29 223,1 113,19 v 155,24 347,21 ki.` |
| `#6074` | 1892-12-16 | `314,21 v 3,22 382,40 et 61,47 199,7 par 224,30 F.hg.` |
| `#6075` | 1892-12-18 | `234,22 à 209,44 Pour 242,11 140,7 6,19 364,33 fe.` |
| `#6076` | 1892-12-30 | `271,16 9,1 mais 206,19 151,17 136,19 3,27 369,18 135,43 297,12 et 233,23 14,4 aurait 314,21 et 21,15 . 14,4 108,17 . à 23,1 354,13 . Ai 295,31 3,22 254,52 et 267,9 . Que 116,30 267,44 15,14 ? dc.` |
| `#6078` | 1893-05-07 | `89,44 334,43 194,2 . J s 54,34 et v 10,51 360,16 m l.` |
| `#6079` | 1893-06-04 | `J v 10,51 30,7 mais 346,21 de 368,18 226,33 . A 208,44` |
| `#6080` | 1893-06-11 | `220,12 89,49 2,28 247,33 et 379,31 . 31,13 101,14 à C.` |

*Unharvested siblings queued for Tier-2 (32 entries):* `#5975–#5998`, `#6081–#6086`, `#6093`, `#6113` (1893-01-06 to 1894-01-11).

## 3. Primary Source Manifest (SHA-256)

Raw facsimiles and PDF are not redistributed in this archive mirror packet:

- `figaro_18921127_cat6066.jpg` (`76902` B, `1296x247`): `da681a1bdc862d9837d6448dd5569197ed5da2f693c1e4ca1814201ba3996684`
- `figaro_18921129_cat6067.jpg` (`44985` B, `1300x136`): `55a74fe56c7445f90cdc380c0589c9c28028de5739a340015b27e118212c0594`
- `figaro_18921130_cat6068.jpg` (`31726` B, `1299x87`): `64cdc98aedf33af7f2eefc87a0acf80a6a4c1edaf178ff0495740b5241051fc3`
- `figaro_18921202_cat6069.jpg` (`66593` B, `1286x191`): `93a7861ac8ba8358fd67e3fa6c550a6c79c74cc7ba64594cdda3e669fad0542f`
- `figaro_18921207_cat6070.jpg` (`84500` B, `1308x244`): `5e9998a47048b48a86a9dbc998cc8b7564900b0b321cce48250b0292174ebf7a`
- `figaro_18921210_cat6071.jpg` (`33679` B, `1291x86`): `8fdedd5d2887806336da5ff3c566eeda29599f002f458a3ce29e6055b3e2036a`
- `figaro_18921213_cat6072.jpg` (`48798` B, `1296x136`): `2d82c3df81472a9b605381fa2499256961a7a24726bc3b3f6b9550118b250e7e`
- `figaro_18921215_cat6073.jpg` (`33855` B, `1296x89`): `b1055683da68917d97eaeab62b19e557b281d522674528a5271368d8436c9d19`
- `figaro_18921216_cat6074.jpg` (`34013` B, `1296x81`): `147b2b168b5a7d9b53fd60b5f6a8750752cc773644417186cd16480ff8944f0a`
- `figaro_18921218_cat6075.jpg` (`34767` B, `1295x87`): `61de4cae290fdf5200e1f16b415cbfbde6a0fd7a56912c9d82541c9dc5b053a6`
- `figaro_18921230_cat6076.jpg` (`77622` B, `1296x233`): `a2cb0b5883bb547060187060e4d41f5b5e69ba21883f765288467629aa951a21`
- `figaro_18930507_cat6078.jpg` (`32594` B, `1289x87`): `4de1dbafc2440ced83d69098fab113eb010b5386339c17539a34991b264f1ca2`
- `figaro_18930604_cat6079.jpg` (`35839` B, `1297x88`): `de6d58d888ee4d6a9481c8e4bba85fcdca84c1782cb63e6a851f2733ba5f5c67`
- `figaro_18930611_cat6080.jpg` (`33501` B, `1292x83`): `4c83c45b9403fa6b5191bb1d8896a81295286d36cd9d86457608f0aa47cd1eb1`
- `HistoCrypt_2024.pdf` (`1428317` B): `53d889e474ff78be7fa48c72740247afe22304be2d0cf2300bca170cb515b5d1`

## 4. Escalation Checks & Tier-2 Nomination

1. **Companion/folder sweep (`HIT`):** Pooled all 11 1892 notices + 3 1893 siblings and catalogued all 46 total notices (`1892-11-27` to `1894-01-11`).
2. **Digit permutation (`NOT_APPLICABLE`):** Variable-length `(p,q)` coordinate pairs.
3. **Block/route transposition (`NOT_APPLICABLE`):** Inline French syntax confirms word-level substitution.
4. **Sibling solved-key lookup (`RUN`):** No solved *Le Figaro* key in the 1,006-entry solved catalogue matches `(1..391, 1..56)`; Sittler (1879) uses `100` entries/page over `~60` pages.
5. **Free-homophony/full-corpus (`NOT_APPLICABLE`):** `14/14` downloaded scans transcribed; book/codebook identification requires harvesting all 46 notices and matching against open-access Gallica/IA `~391–400`-page French dictionaries/codebooks.

**Nomination:** `nominate: true`, `priority: HIGH`, `hook_type: book_cipher`.

## 5. Verification

```bash
python replay_cat6067.py
python verify_cat6067.py
```
