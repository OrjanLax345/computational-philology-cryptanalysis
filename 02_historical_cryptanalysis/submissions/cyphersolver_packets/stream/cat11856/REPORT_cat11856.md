# Catalogue 11856 — Traffic Card (Transcription & Negative Result)

**Verdict:** `TRAFFIC_CARD_ONLY` (`UNSOLVED_NEGATIVE_RESULT_WITH_TRANSCRIPTION`)  
**Action:** Archive-mirror only (`archive_mirror_only`). No staged upstream issue is drafted because no cipher break is achieved.  
**License:** MIT (see `LICENSE`).

## 1. Document & Provenance

- **Catalogue ID:** `11856`
- **Shelfmark:** Wolfenbüttel, Herzog August Bibliothek (HAB), *Cod. Guelf. 236.10 Extrav.*, f. 55r (recto `00129_max.jpg`, `2569×2962` px; verso `00130_max.jpg`)
- **Sender / Addressee:** Duke Rudolf August of Brunswick-Wolfenbüttel (`RA` monogram, `Hedwigsburg / d 23t Maj. A° 1683. / 4, 7.` underlined) → `An H. Frandorffen itzo zu Quedlingberg.` (f. 55v)
- **Prior project notes (`docs/solve/11856.html`):** Status *"not yet attempted by the project"*; advises transcribing the slip and testing columnar transpositions of German text first. Live upstream search: `0` hits for `11856` and `0` hits for `"236.10 Extrav"`.

## 2. Blind High-Resolution Pixel Transcription (`f. 55r`)

> `z` denotes the crossed tailed 4-like German *z/ʒ* glyph (distinct from the Arabic numeral `4` in the underlined `4, 7.` under `1683.`). No illegible strokes are fabricated; cursive `i/s/j` and `u/n` ambiguities are logged in `cat11856_glyph_notes.tsv`.

| Line | Block | Raw Transcription (spaced as written) | Chars | Pixel Notes |
|---|---|---|---|---|
| `L01` | upper | `ddeskccrnoc sünörnebeü gainsfhicbsn` | 33 | umlauts ü, ö, ü clear; final group b vs t checked against nebeü |
| `L02` | upper | `osesr lien oeja oddhklreenlehbure dcudhkr` | 37 | dotless i/j descender in oeja; b in lehbure checked vs nebeü |
| `L03` | upper | `ihje nibten emml atagrdcupoariwe z mituhtÿ` | 37 | crossed 4-like z standalone; ÿ = y/ij with two dots; t in mituhtÿ clear crossbar |
| `L04` | upper | `mr z tiaser z assdann hdcloe gawuvsfiub` | 33 | two crossed 4-like z glyphs; s/i cursive ambiguity in tiaser and assdann; final b/l slightly open |
| `L05` | lower | `tdeg dagsae uwte mizn` | 18 | u vs n ambiguity in uwte; crossed 4-like z in mizn |
| `L06` | lower | `ehe wsehersftt snln kbr tu` | 22 | k in kbr confirmed against k in L01 ddeskccrnoc and L07 gclsegpbk |
| `L07` | lower | `gr ies z ioc iis z die gclsegpbk` | 25 | two standalone crossed 4-like z glyphs; dotless i in ies/ioc/iis |
| `L08` | lower | `egfor jwnenoa eadmvnh` | 19 | j vs i in jwnenoa; v vs u in eadmvnh |

## 3. Neighbor Sweep (`HAB mss/236-10-extrav`, `ff. 54r–58r`)

- `00127.jpg` (f. 54r) & `00128_max.jpg` (f. 54v): Clear German theological prose (§§21–22).
- `00129_max.jpg` (f. 55r) & `00130_max.jpg` (f. 55v): Loose inserted cipher slip and address panel.
- `00131.jpg`–`00135.jpg` (ff. 56r–58r): Clear German regimental rosters (*Guarde du Corps*, *Trabanten*, *Leib Regiment*, *Beverische Regiment*, *Prinz Carls Regiment*). No key sheet or sibling cipher found in the neighboring leaves.

## 4. Key Statistical Finding (Refining `docs/solve/11856.html`)

| Metric | Value | Interpretation |
|---|---|---|
| Total characters / groups | `224` / `41` | Upper block `140`, lower block `84` (both multiples of `28 = 4 × 7`) |
| Unique normalized letters | `24` | `ü`/`ö`/`ÿ` total `4`; crossed `4/z` glyph `6`× |
| `shift-0` χ² vs. German (25 df) | `37.1` | Next best Caesar shift `≥ 1102.6`; Dutch `67.2`, English `199.1`, French `736.6`, Latin `3234.1` |
| Index of Coincidence (`IC`) | `0.05545` | Pure German MC (`n=224`): `0.0760 ± 0.0069` (**`z = -3.0`**, `0/1000` samples `≤ obs`) |
| `IC` merging `i/j`, `u/v`, dropping `z` | `0.06067` | Still far below pure German `0.0760` (`ic_merge_ij=0.05725`, `ic_drop_z=0.05792`) |
| Shannon entropy | `4.289` bits | Between German (`4.073`) and uniform 24-letter (`4.585`) |
| German top-20 bigrams | `33/223` | No excess over random permutation (~`28.0`) |
| Doubles | `9` | Matches random (`~8.6`), half of German (`~16.8`) |
| Diagnostic German clusters | `ch=0, ck=0, ei=0, nd=0, st=0` | `ie=3`, `kc=1`, `ts=1` |

**Conclusion:** Although the letter inventory is locked tightly to **shift-0 German** (`χ² = 37.1`), the **IC deficit (`z = -3.0`, `0/1000` pure German samples)** and **complete absence of `ch`/`ck`/`ei`/`nd`/`st`** rule out an unpadded pure transposition of plain German. Consistent hypotheses for future work (potentially using a sibling key from another Rudolf August volume) include: (a) a German transposition padded with ~25–30% nulls/dummies (note the 6 crossed `4/z` glyphs, 3 standalone, and the underlined `4, 7.`), or (b) a frequency-preserving partial substitution / Cardan-grille / double-transposition system. Note also the clustering of all 3 umlauts (`ü, ö, ü`) inside L01 `sünörnebeü` and the repeated trigrams `dcu` (`[63, 89]`), `dhk` (`[48, 66]`), and `ehe` (`[158, 163]`).

## 5. Negative-Result Cipher-Family Sweep

| ID | Family Tested | Result | Summary Metric |
|---|---|---|---|
| `T01` | Caesar shift (1..25) | `NEGATIVE` | shift-0 DE chi2=37.1 vs min nonzero=1102.6 |
| `T02` | Ritthaler involution swap (PR #3174) | `NEGATIVE` | top-20 DE bigrams 8/223 vs raw 33/223 |
| `T03` | Vigenere chi-square (periods 1..12) | `NEGATIVE` | optimal keys all 'a'/'aa'...; no periodic IC spike above 0.0574 for p<=12 |
| `T04` | Rail Fence (2..10 rails) | `NEGATIVE` | max score 2530 vs raw 2461; unreadable output |
| `T05` | Exact columnar transposition (w=2..7, both conventions) | `NEGATIVE` | no permutation exceeded German coherence threshold (w=7 max <=340 log-score) |
| `T06` | SA columnar transposition (w=8..16) | `NEGATIVE` | no readable German plaintext recovered |
| `T07` | Exact block transposition (k=4..7) | `NEGATIVE` | max log-score 297.7 vs raw 243.8; unreadable |
| `T08` | Affine/skip decimations & reversals | `NEGATIVE` | max log-score 245.4; line/word reversals <=1380 vs raw 1496 |
| `T09` | SA general monoalphabetic & involution swap (25 restarts each) | `NEGATIVE` | overfits short bigrams without coherent German words |

## 6. Local Archive Sources & SHA-256 Digests

| Local File (not mirrored) | Folio | Role | Bytes | SHA-256 |
|---|---|---|---|---|
| `00129_max.jpg` | f. 55r (cipher slip) | primary_highres_scan | 1131841 | `811b2e160bc53bfdb421abd4153862f13eaf34bff6cbe3a9e273ba8b7e00d066` |
| `00130_max.jpg` | f. 55v (address panel) | primary_verso_scan | 1552468 | `ba447193fb90782b1bedc82055cb0dd0a93b6c6a577b2e2e34aa7bd6c72c937c` |
| `00127.jpg` | f. 54r | neighbor_scan | 159532 | `8f1c16ebeda23c466fd611bc019157851e11cef6b4fe72a7e4cd9b974b081894` |
| `00128_max.jpg` | f. 54v | neighbor_scan | 1506186 | `a0703e99c78015d3fb73daf9ce41286b6c01b70c7bd7242770b2556695570c3c` |
| `00131.jpg` | f. 56r | neighbor_scan | 109969 | `9cd2ecf7452ae9062ee0d9136a28a48200b5089c9f56163399157b7723aa268f` |
| `00132.jpg` | f. 56v | neighbor_scan | 108746 | `d8802c26bafc30780974c07fa68c4fc94856f759fcf1abefa6463c4761ef1abf` |
| `00133.jpg` | f. 57r | neighbor_scan | 113078 | `fef4960099c266e473acfe624802ff6cc235cb868ab9be51c6c5828b71f2f999` |
| `00134.jpg` | f. 57v | neighbor_scan | 111337 | `550039734f9454251cb2bf3fd14adb64b76e3ae12a7ef7cb45449c7b684512cf` |
| `00135.jpg` | f. 58r | neighbor_scan | 92592 | `9eb629bab73bb50f45f92576e25d8643ff4dac7317fc6771312c0e44ef67267e` |
| `facsimile.xml` | 142 graphics | hab_facsimile_manifest | 14633 | `b38fa197b4090cb102928876acd69de167f609ba9e2c0cecd1c174f351fe5449` |

*(All image and XML files remain local only and are excluded from mirroring.)*
