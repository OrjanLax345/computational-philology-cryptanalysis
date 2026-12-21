# limantour1905 (catalogue 1461): five official Speyer & Co. codebook supplement lists (1905–1906, 147 entries) plus five Nov–Dec 1906 telegrams — proves `rogueship = meeting` (12.31: 3/7) and `highland = 1904` (+227 net codes, 435 → 662)

License: MIT (text, transcriptions, codebook TSV, and replay script). **No archival images are embedded or redistributed**; source scans are referenced by CEHM-Carso shelfmark and SHA-256 digest only.

## Summary

Following the baseline in `targets/limantour1905/` (Brice Dudout: `key_frozen.tsv` [109] union `key.tsv` [41] = 147; Craig Vander Galien `#2459` for the 12.31 translation; `speyer1904/` PR `#2762`) and our two earlier expansions (issue `#2985`, 118 codes; issue `#2998`, 208 codes including Official Supplement Lists No. 9 & No. 10; combined prior union **`435`**), this extension delivers:

1. **Five official printed Speyer & Co. codebook supplement sheets (`147` new official codeword entries + `3` official amendments + `6` page-level alterations/routing notes):**
   - `CDLIV.2a.1905.12.16 p1` (2 Mar 1905, unnumbered): **21 entries** (pp. 32–341; notably `Outdrinks`: *Change Scherer Brothers to H. Scherer & Co.*).
   - `CDLIV.2a.1905.12.77 p1` (**List No. 6**, 14 Jul 1905): **7 entries** (pp. 92–132; includes `Masterdom` & `Orthodox` both assigned to North British Mercantile Insurance Co., as printed).
   - `CDLIV.2a.1905.12.77 p2` (**List No. 7**, 14 Jul 1905): **16 entries** (pp. 40–408) plus 4 page-level alterations (`pp. 43, 67, 75, 602`).
   - `CDLIV.2a.1906.9.41 p2` (**List No. 11**, 12 Jul 1906, eff. 1 Aug 1906): **46 entries** (pp. 42–550; notably `Outdazzled`: *Read Scherer, Hugo Jr.*, `Outfall`: *Banco Mexicano de Comercio y Industria*, `Overview`: *Holding Company*) plus `pp. 622–623` routing notes.
   - `CDLIV.2a.1906.9.55 p2–p3` (**List No. 12**, 11 Dec 1906, eff. 1 Jan 1907): **57 new entries** (43 new + 3 amendments [46 rows] on p2, plus 14 new on p3; amendments: **`Malerlicht`**, **`Melodizing`**, **`Metallkalk`**).
   - *Archival note on List No. 8:* `CDLIV.2a.1905.12.98` contains only the cover letter (13 Oct 1905) and acknowledgement (21 Oct 1905); the enclosed List No. 8 sheet is absent from folder `12.98`.
2. **Five previously unextracted Nov–Dec 1906 cipher–translation pairs (`320` declared words)** from `CDLIV.2a.1906.9`: `9.50` (`64w`), `9.51` (`99w`), `9.54` (`64w`), `9.58` (`19w`), and `9.59` (`74w`) — each backed by contemporary double witnesses (telegraph form + typed translation).
3. **Major breakthroughs on `12.31` and `#2985`:**
   - **`rogueship` = `meeting` (`12.31` word #3 of 7 proved):** Independently attested **twice** — `1906.9.51 p2` (`have rogueship with mansioned marauding monday` = *Have meeting with Kuhn, Loeb & Co., Ladenburg Thalmann monday.*) and `1906.9.59 p1` (`at pectoroso rogueship medica passrecht` = *At Bankers' meeting Speyer & Co. asked*). Confirms `targets/limantour1905/NOTES.md` line 155. Combined `12.31` codewords now proved across `#2985`, `#2998`, and this extension: **`3/7`** (`stralings`/`stralinged`, `salzhecht`, `rogueship`).
   - **`highland` = `1904` (resolves `#2985` `AMBIGUOUS_SPAN`):** `1906.9.51 p1` reads `in highland` = *In 1904*, cleanly separating `12.26 p1`'s `honening highland` (*26 September 1904*) into `honening = 26 September` and `highland = 1904`, and revealing the `h*` year sub-block directly after the date sub-block: `highland (1904) < hilarating (1909) < hipocras (1926)`.
   - **Official `melodizing` erratum (List No. 12, p. 98):** Prints *Read "George W. Wickersham"*, correcting the earlier typed *"George S. Wickersham"* recorded in `12.26 p6` (`#2985`) and `1906.9.13 p7` (`#2998`).

## Official Amendments in List No. 12 (`1906.9.55 p2–p3`)

| Page | Code | Amendment |
|---|---|---|
| p. 88 | `malerlicht` | Reassigned from 'Take out Guthrie, Cravath & Henderson' (List No. 11) to 'St. Goar, F.' |
| p. 98 | `melodizing` | Official erratum: Read "George W. Wickersham" (corrects 'George S. Wickersham' typed in 1905.12.26 p6 [#2985] & 1906.9.13 p7 [#2998]) |
| p. 102 | `metallkalk` | Updated from 'Cuyler, C. DeWitt' (List No. 11) to Read "Cuyler, T. De Witt" |

## Page-Level Alterations & Routing Notes (Lists No. 7 & No. 11)

- No. 7 p. 43: United States Leather Common & Preferred stocks -> Central Leather Common & Preferred stocks
- No. 7 p. 67: Southern Pacific Co. Collateral Trust 4 1/2s of 1905 -> Southern Pacific Company 2-5 Year 4s
- No. 7 p. 75: United States Leather Debenture 6s -> Central Leather First Mortgage 5s, 1925, A & O.
- No. 7 p. 602: Southern Pacific Company 2-5 Year 4 1/2s -> Southern Pacific Company 2-5 Year 4s
- No. 11 p. 622: Use page for transactions in Atchison Convertible 4's
- No. 11 p. 623: Use page for transactions in Pennsylvania Convertible 3 1/2's

## Counts and Cross-Check

Cross-checked against the combined prior union (`key_frozen.tsv` [109] union `key.tsv` [41] union `#2985` [118] union `#2998` [208] = **`435`** distinct keys):

| Category | Count |
|---|---:|
| Total unique codes in `clave_speyer_supplements_novdec1906.tsv` | **259** |
| `SUPPLEMENT_OFFICIAL` (5 printed sheets) | **147** |
| Strict `NEW` (from 5 Nov–Dec 1906 telegrams) | **79** |
| `PROVES_12_31` (`rogueship = meeting`, 2x) | **1** |
| `RESOLVES_2985_AMBIGUOUS` (`highland = 1904`) | **1** |
| `CONFIRMS_FROZEN` | 9 |
| `CONFIRMS_KEY_TSV` | 3 |
| `CONFIRMS_2985` | 5 |
| `CONFIRMS_2998` | 3 |
| `INFLECTION_OF_FROZEN` | 2 |
| `INFLECTION_OF_2985` | 2 |
| `VARIANT_OF_2985` (`sendrecht`) | 1 |
| `VARIANT_OF_2998` (`speckigess`, `rognure`, `subiremo`) | 3 |
| `AMBIGUOUS_SPAN` (`pansways`, `stopanker`, `periderm`) | 3 |
| Unexplained contradictions vs. live keys | **0** |
| Net additions to `435` union (`79` NEW + `147` OFFICIAL + `1` PROVES_12_31) | **+227** |
| Projected combined union | **662** |

**Cross-check vs `speyer1904/table_1904.tsv` (reference data, PR `#2762`, not merged as key):** `22` total overlaps across all `259` rows (`14` among `NEW`: `absanden`, `mansioned`, `packsheet`, `pectoroso`, `pervisunt`, `pietage`, `pifferava`, `piophila`, `poemones`, `rafferemo`, `readjourn`, `saporoger`, `sardonal`, `scornful`). Notably, `table_1904.tsv` resolved the exact `9.50 p1` split (`pifferava = cash`, `saporoger = payment`, `sargados = per share`) and confirmed `scornful = receive` on `9.54 p2`. Minor gloss difference noted transparently: `poemones = Bankers'` in `1906.9.59 p3` (*Berlin Bankers offices*) vs `correspondent's` in `table_1904.tsv`. Strictly new even against `1904 union 1905 union #2985 union #2998`: `65` telegram + `1` `PROVES_12_31` + `147` official = **`+213`**.

### `h*` Date & Year Sub-Block Monotonicity (`11/11` strictly ordered)

- **Dates (`8/8`):** `hawbuck` (23 Feb) < `hawfinch` (24 Feb) < `headful` (16 Mar) < `heliolatry` (20 Apr) < `helmles` (24 Apr) < `hemigale` (6 May) < `heroical` (10 Jun) < `hidebound` (30 Jun)
- **Years (`3/3`, strictly after dates):** `highland` (1904) < `hilarating` (1909) < `hipocras` (1926)

## Five Verified Nov–Dec 1906 Cipher–Translation Pairs

| Record ID | Date | No. | Declared Words | Witnesses & Notes |
|---|---|---|---:|---|
| `CDLIV.2a.1906.9.50p1_p2` | 1906-11-14 | 301 | 64 | Double witness: telegraph form (p1-p2, 64w) + typed translation (p3). Clerk wrote 'andsay' (run-together 'and say') and 'speckigess' (cf. 'speckegiss' in 1906.9.13 p6). |
| `CDLIV.2a.1906.9.51p1_p2` | 1906-11-17 | 156 | 99 | Double witness: telegraph form (p1-p2, 99w) + typed translation (p3). PROVES rogueship = 'meeting' (1st witness, matching 12.31!) AND highland = '1904' (resolving #2985 AMBIGUOUS_SPAN 'honening highland' = '26 September 1904'!). |
| `CDLIV.2a.1906.9.54p1_p2` | 1906-11-30 | 239 | 64 | Double witness: telegraph form (p1-p2, 64w) + typed translation (p3). Clerk slips: 'asall' ('as all'), 'setaside' ('set aside'), 'rognure' (cf. 'rognures' = 'meets' in #2998 9.12p8), 'recovar' (cf. 'recova' in #2998 9.13p1). |
| `CDLIV.2a.1906.9.58p1` | 1906-12-14 | 253 | 19 | Double witness: telegraph form (p1, 19w) + typed translation (p2). Clerk wrote run-together 'areto' ('are to'). |
| `CDLIV.2a.1906.9.59p1_p2` | 1906-12-21 | 224 | 74 | Double witness: telegraph form (p1-p2, 74w) + typed translation (p3). PROVES rogueship = 'meeting' (2nd independent witness, matching 12.31!). Clerk wrote run-together 'medicastop' ('medica stop'). |

## Verification

- `replay_speyer31a.py` (standalone MIT script): replays all 5 telegrams verbatim against `clave_speyer_supplements_novdec1906.tsv`, verifies TSV/JSON exact parity, verifies `11/11` `h*` date+year monotonicity, verifies `rogueship = meeting` & `highland = 1904`, and checks all 24 SHA-256 hex digests -> `REPLAY_OK: 0 errors`.
- Minor clerk slips noted transparently: `9.50 p1` (`andsay`, `speckigess`), `9.51 p2` (`stopanker`), `9.54 p1–p2` (`asall`, `setaside`, `agilement`, `rognure`), `9.58 p1` (`areto`), `9.59 p2` (`medicastop`).

## Prior Art & Credits

- Baseline repository target: `targets/limantour1905/` (Brice Dudout; `key_frozen.tsv`, `key.tsv`, `speyer1904/` PR `#2762`).
- `12.31` contemporary translation: Craig Vander Galien (issue `#2459`).
- Prior extensions: issue `#2985` (`12.23/26/76`) and issue `#2998` (`1906.9.12/13/15`, Lists No. 9 & No. 10, `1905.12.74/76p5`).
- Archival source: CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), public viewer JPEGs (not redistributed).

## Source Image SHA-256 Table (24 CEHM-Carso Scans)

| CEHM Filename | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `CDLIV.2a.1905.12.16.0001.jpg` | 1,011,481 | `31de094872e137fc74acd6144b51ac073e3a9f20b7b84299a03c115d6989b0d8` | Unnumbered Supplement List (2 Mar 1905, 21 entries, pp. 32-341) |
| `CDLIV.2a.1905.12.77.0001.jpg` | 825,832 | `d146ba8f097eaea3297d587aa2ec4e9e12145616c0a459ef270efc4dbcd5bc88` | Official Supplement List No. 6 (14 Jul 1905, 7 entries, pp. 92-132) |
| `CDLIV.2a.1905.12.77.0002.jpg` | 958,428 | `0b5fea5a133473c34e30b9fa1b8353dc5a6e864bd6883378bd26cf5e8502cce8` | Official Supplement List No. 7 (14 Jul 1905, 16 entries + 4 page alterations) |
| `CDLIV.2a.1905.12.98.0001.jpg` | 813,959 | `8f1f8604b7c18fd172d92359701321262dfbc2b26e2319989359507a1bb5dfa1` | Cover letter for List No. 8 (13 Oct 1905; enclosure sheet absent in folder) |
| `CDLIV.2a.1905.12.98.0002.jpg` | 1,043,754 | `7703ab055555e74cbd42fa5a8fd5c67b72b34f48549d992a821ac23d9ba9d4f0` | Acknowledgement of List No. 8 (21 Oct 1905) |
| `CDLIV.2a.1906.9.41.0001.jpg` | 1,174,731 | `642f89a1b040486fd3b030cf6734a5514d7d24d1f094fed18d91b824c88eec70` | Cover letter, Supplement List No. 11 (12 Jul 1906) |
| `CDLIV.2a.1906.9.41.0002.jpg` | 1,948,819 | `5da8f73fcdad37e73174bf307b746b27d6fab492a2e4935844972d5ce17c5c85` | Official Supplement List No. 11 (eff. 1 Aug 1906, 46 entries + pp. 622-623 notes) |
| `CDLIV.2a.1906.9.50.0001.jpg` | 1,566,067 | `3c9ca9e1306ae5b4a145d0222c1ad6be518c77fc333d6b3a276b7f681926d3db` | Cipher telegram No. 301 p1 (14 Nov 1906, 64w) |
| `CDLIV.2a.1906.9.50.0002.jpg` | 1,369,744 | `591d2948a9c94b9183695809c6252fb2e2c054b8c195ef27f2a29f34dc424b14` | Cipher telegram No. 301 p2 |
| `CDLIV.2a.1906.9.50.0003.jpg` | 1,673,077 | `6260146d902a291bdc51ed8ad1a7987bf3efe8b07e45704dd1597d20b29330b2` | Typed translation of No. 301 |
| `CDLIV.2a.1906.9.51.0001.jpg` | 1,502,014 | `fb9a550eaa92b4d779eade95e5b77d45d2923420a44fac8cb02d958d1a502415` | Cipher telegram No. 156 p1 (17 Nov 1906, 99w; highland=1904) |
| `CDLIV.2a.1906.9.51.0002.jpg` | 1,472,296 | `b0d3c9e6932e0796bc037adb664a2bfd9fdf244e102042976b01c7a95c9b90a9` | Cipher telegram No. 156 p2 (rogueship=meeting, 1st witness) |
| `CDLIV.2a.1906.9.51.0003.jpg` | 1,759,386 | `7544e7b8f7bf7258f7887eb2c34d6676caa27532227d3ea1461544f9d27a6427` | Typed translation of No. 156 |
| `CDLIV.2a.1906.9.54.0001.jpg` | 1,506,775 | `18236d862d7f58f106d5ef86b9bfcfb0a9a5222e8e80f2399781fb2e9b00002f` | Cipher telegram No. 239 p1 (30 Nov 1906, 64w) |
| `CDLIV.2a.1906.9.54.0002.jpg` | 1,322,653 | `a8c9563732c2eec23e37499fd660c276b370de3ba948ddaabbacc565988c360e` | Cipher telegram No. 239 p2 |
| `CDLIV.2a.1906.9.54.0003.jpg` | 1,655,994 | `07660484060c453d52cfe29d0ae555560d2c7b03d279a808f49e252a0111e616` | Typed translation of No. 239 |
| `CDLIV.2a.1906.9.55.0001.jpg` | 1,160,009 | `774caa0686b805b7c1643db97d754b25cfdd3d377652b0e04d31f6af9449ef94` | Cover letter, Supplement List No. 12 (11 Dec 1906) |
| `CDLIV.2a.1906.9.55.0002.jpg` | 1,565,987 | `b76fa3937bc9d71a210e273de586652e107b2e0bb05b99337bb63107b31d9586` | Official Supplement List No. 12 p2 (eff. 1 Jan 1907, 43 new + 3 amendments [46 rows]) |
| `CDLIV.2a.1906.9.55.0003.jpg` | 1,357,032 | `9755aa59be2d488c78ba7ba0394ec3b7c2bd59abc628b1baf25a43f8007f9e28` | Official Supplement List No. 12 p3 (14 entries) |
| `CDLIV.2a.1906.9.58.0001.jpg` | 1,408,182 | `0d36db08130625b6bee040a14cf3cce90a1cc8b58b7204eb92bad214847fae9b` | Cipher telegram No. 253 (14 Dec 1906, 19w) |
| `CDLIV.2a.1906.9.58.0002.jpg` | 1,573,645 | `da25135aaa348c9410efbd3fea115929812791bff78ec24097a287feeb5d8dae` | Typed translation of No. 253 |
| `CDLIV.2a.1906.9.59.0001.jpg` | 1,476,452 | `183bd822203f88c27bac1a1f6ca06455d66c82c95dcbeb033f2201c9a39c82dd` | Cipher telegram No. 224 p1 (21 Dec 1906, 74w; rogueship=meeting, 2nd witness) |
| `CDLIV.2a.1906.9.59.0002.jpg` | 1,536,853 | `10ed4ab23e41996fb2cc06aa315b72ec76e58f12c89d69acd4fdabb365be75c3` | Cipher telegram No. 224 p2 |
| `CDLIV.2a.1906.9.59.0003.jpg` | 1,656,006 | `ece3f3a2035e55661d20c3eb62dcc4370421286a05a29fef89959be04b175119` | Typed translation of No. 224 |
