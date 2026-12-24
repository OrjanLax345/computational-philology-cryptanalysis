# Technical Report: *Le Figaro* `1892-11-27` (`Géo.`) & 23-Notice Serialized Dictionary Book-Cipher Correspondence (Catalogue #6066)

- **License:** MIT License (see `LICENSE`)
- **Source & Shelfmark:** *Le Figaro* (Paris), *Correspondances personnelles*, `27 November 1892` (`18921127.jpg`, via BnF/Gallica & `apprendre-en-ligne.net/crypto/Figaro`)
- **Series Span Uncovered:** `1892-11-27` through `1893-02-26` (**23 notices**, **323 total number pairs / 262 unique**)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (exact French dictionary edition not yet identified; zero fabricated plaintext)
- **AI Assistance:** Google Gemini (via Google Antigravity)

## 1. Executive Summary & Catalogue Erratum

The catalogue describes `1892-11-27` (`Géo.`) as a ***"unique number-pair cipher notice"***. A live sweep of the full **3,994-notice** *Le Figaro* database proves that it is instead the **opening dispatch of an uncatalogued 23-notice (minimum) serialized book-cipher correspondence** spanning `27 November 1892` to `26 February 1893`.

Because the specific printed French dictionary has not yet been located online, the honest verdict is **`TRAFFIC_CARD_ONLY`**. However, `replay_cat6066.py` (stdlib-only) proves three structural discoveries that pin down the key book with extraordinary precision:

1. **24-letter anti-interruption sequence tag (omitting `J` and `W`):**
   - **Descending series (12 notices, 29 Nov 1892 – 6 Jan 1893):** `Zy.` → `xv.` → `ut.` → `s. r.` *(embedded inside text on `1892-12-03`)* → `q. p.` → `o. n.` → `m l.` → `ki.` → `F.hg.` → `fe.` → `dc.` → `ba.`
   - **Ascending series (10 notices, 7 Jan – 26 Feb 1893):** `ab` → `cd` → `ef` → `gh` → `ik` → `lm` → `no` → `pq` → `rs` → `tu`
   - Both series omit **`j`** (`ki`/`ik`) and **`w`** (`xv`), confirming a single continuous correspondent pair using a classic 24-letter French alphabet.
2. **Ironclad alphabetical French dictionary proof (`P = 5.758e-11`):**
   - Across all 23 notices, **all `10/10` (100.0%)** French vowel-elided tokens (`m'`, `d'`, `l'`, `J'`) land strictly inside two narrow page bands:
     - **`A–` band (`p ∈ [1..31]`, 7/10):** `m' 1,7`, `m' 11,51`, `d' 12,26`, `J' 28,11`, `J' 29,11`, `m' 30,2`, `l' 31,19`
     - **`E–` band (`p ∈ [139..144]`, 3/10):** `m' 139,10`, `J' 140,32`, `J' 144,61`
     - **`0/10`** appear in `32..138` (`B–D`) and **`0/10`** in `145..391` (`F–Z`).
   - Exact uniform probability of 10 draws landing inside `[1..31] ∪ [139..144]` (`37/391 = 9.46%`): **`(37/391)^10 = 5.758e-11`**.
   - **Key-book physical fingerprint:** an **alphabetical French dictionary** of **`~391–400` pages** (max observed `p = 391`: `391;2`, `391,25`, `391,23`), with **`≥ 61` entries/lines per page** (max observed `l = 61`: `144,61` ×2 on `1893-02-12`), tapering `l` histogram `{'0': 94, '10': 68, '20': 64, '30': 47, '40': 35, '50': 13, '60': 2}` across all 23 notices (reflecting variable entry density across pages), `A` ≈ pp. `1–31` (`~8%`), and `E` ≈ pp. `135–155` (`~36%`).
3. **Cross-notice anchors & real-world framing:**
   - **`271,16`** (token `#4` of `1892-11-27`) recurs **`8` times** across 8 separate notices (`11-27`, `11-29`, `12-13`, `12-30`, `01-06`, `01-10`, `01-12`, `02-12`); **`199,7`** recurs on `1892-12-16`.
   - **`1892-12-02`** mentions **`Chambre Députés`** (amid the height of the late-1892 Panama Canal parliamentary scandal) and shares the consecutive pair **`52,31 . 286,11`** with **`1892-12-03`** (`s. r. 6 h. soir.`).
   - **`1893-01-27` (`ik`):** `Merci lettre. Tout me vaut mieux q. v. 343,1 ik.` — `343,1` (`~88%` of `391`, `S/T/V`) also appears in `1893-01-22`: `V 343,1 m' 30,2 gh`.

## 2. Target Notice Transcription (`1892-11-27`, 3× Crops)

```text
391;2 - 382,22 - 261,42 - 271,16 - 356,6 - 112,17 -
327,18 - 292,36 - 127,45 - 250,9 - 8,9 - si - 156,8 -
325,28 - 199,7 - 340,45 - 342,46 - 49,20 - 287,15
- 341,34 - 353,1 - 53,41 - 117,37 - Géo.
```

- **Typographical slip:** `391;2` prints a semicolon `;` instead of a comma `,` (drop-cap `3`).
- **3× glyph verification:** `340,45`, `342,46`, `341,34` confirmed as `34x` (`342` corroborated by `342,48` on `1892-12-07` and `342,1` on `1892-12-13`; `391` corroborated by `391,25` and `391,23` on `1893-02-17`). Heavy ink blot covers `1` in `287,15`. All 22 pairs are stored in `cat6066_target.tsv`, and all 23 notices are summarized in `cat6066_series.tsv`.

## 3. Reproducible Corpus Statistics (`replay_cat6066.py`, stdlib-only)

| Metric | Value | Note |
|---|---:|---|
| Notices / Total pairs / Unique | `23 / 323 / 262` | Target `1892-11-27` = `22` pairs + cleartext `si` |
| `p` (page) range / mean | `1..391` / `188.6` | Flat across 50-page bins |
| `l` (entry/line) range / mean | `1..61` / `21.7` | Tapering histogram (`144,61` ×2 on `1893-02-12`) |
| Elided tokens (`m'`, `d'`, `l'`, `J'`) | **`10/10` in `[1..31] ∪ [139..144]`** | **`P = 5.758e-11`** (proves alphabetical dictionary) |
| Most frequent exact pairs (`≥3×`) | `271,16` (×8), `23,1` (×5) | Also `223,1`, `254,52`, `136,19`, `68,44`, `338,15`, `32,27` (×3 ea) |
| Target overlaps with siblings | `271,16` (7 notices), `199,7` (1 notice) | Links `1892-11-27` directly to full series |

### Additional Exploratory Checks (Outside Stdlib Replay)

- **HistoCrypt 2024 PDF:** checked all 8 pages; `1892-11-27` is not analyzed or solved.
- **Earlier `GEO` notices (1890–1891):** `23` Caesar-shift notices (`GEO`, `GEO2`) exist in `codes.php`, unrelated in cipher mechanism to this 1892–1893 book cipher.
- **Published codebook exclusions:** Benoît Brunswik (1869) uses single 4-digit codes (`0000–9999`), not `page,entry` pairs. Napoléon Landais *Petit dictionnaire des dictionnaires français illustré* (1860, IA `bub_gb_nST0CrtfIkEC`) has `618` pages, mismatching the `~391–400` pp. / `A=1..31` / `E=139..144` / `343` (`S–V`) proportions.

## 4. Source Facsimiles Verified (SHA-256)

Raw JPEG facsimiles are archived locally and excluded from this repository mirror.

| File | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `18921127.jpg` | 76,902 | `da681a1bdc862d9837d6448dd5569197ed5da2f693c1e4ca1814201ba3996684` | Primary target notice (Géo.) |
| `18921129.jpg` | 44,985 | `55a74fe56c7445f90cdc380c0589c9c28028de5739a340015b27e118212c0594` | Sibling notice (1892-11-29, tag Zy., desc) |
| `18921130.jpg` | 31,726 | `64cdc98aedf33af7f2eefc87a0acf80a6a4c1edaf178ff0495740b5241051fc3` | Sibling notice (1892-11-30, tag xv., desc) |
| `18921202.jpg` | 66,593 | `93a7861ac8ba8358fd67e3fa6c550a6c79c74cc7ba64594cdda3e669fad0542f` | Sibling notice (1892-12-02, tag ut., desc) |
| `18921203.jpg` | 29,104 | `5785321c9ed0876aaabe32137df738f0c68ff3b617c4734c8e9f7e78380ab01f` | Sibling notice (1892-12-03, tag s.r., desc) |
| `18921207.jpg` | 84,500 | `5e9998a47048b48a86a9dbc998cc8b7564900b0b321cce48250b0292174ebf7a` | Sibling notice (1892-12-07, tag q.p., desc) |
| `18921210.jpg` | 33,679 | `8fdedd5d2887806336da5ff3c566eeda29599f002f458a3ce29e6055b3e2036a` | Sibling notice (1892-12-10, tag o.n., desc) |
| `18921213.jpg` | 48,798 | `2d82c3df81472a9b605381fa2499256961a7a24726bc3b3f6b9550118b250e7e` | Sibling notice (1892-12-13, tag ml., desc) |
| `18921215.jpg` | 33,855 | `b1055683da68917d97eaeab62b19e557b281d522674528a5271368d8436c9d19` | Sibling notice (1892-12-15, tag ki., desc) |
| `18921216.jpg` | 34,013 | `147b2b168b5a7d9b53fd60b5f6a8750752cc773644417186cd16480ff8944f0a` | Sibling notice (1892-12-16, tag F.hg., desc) |
| `18921218.jpg` | 34,767 | `61de4cae290fdf5200e1f16b415cbfbde6a0fd7a56912c9d82541c9dc5b053a6` | Sibling notice (1892-12-18, tag fe., desc) |
| `18921230.jpg` | 77,622 | `a2cb0b5883bb547060187060e4d41f5b5e69ba21883f765288467629aa951a21` | Sibling notice (1892-12-30, tag dc., desc) |
| `18930106.jpg` | 49,550 | `5484c370be9f3e5d2db702cf2553e1cb78e88c499b63ff9602a47fe7b62f59d5` | Sibling notice (1893-01-06, tag ba., desc) |
| `18930107.jpg` | 50,557 | `d643e90a2231b68448c2a99783c86ac2d0bb4acf8ab31f0f8f8da15075c7c09a` | Sibling notice (1893-01-07, tag ab, asc) |
| `18930110.jpg` | 83,099 | `23858f5c2efde03574ab11b7fa3509cc9d10b8292211877a46116f5c45e72b2e` | Sibling notice (1893-01-10, tag cd, asc) |
| `18930112.jpg` | 95,903 | `9436357e685e2ec1a3010bf42d384c161b9c6ae2b8fbdf3ce3ec061401627ddd` | Sibling notice (1893-01-12, tag ef, asc) |
| `18930122.jpg` | 35,223 | `dda278d2b0afcce68940a4ae2bb2c20ebd1642e82455e8b3040318ef39883266` | Sibling notice (1893-01-22, tag gh, asc) |
| `18930127.jpg` | 33,331 | `90f6792717dd6fb61686d7f4faa49c996dd3320c1677b310d6424d27f718a7d1` | Sibling notice (1893-01-27, tag ik, asc) |
| `18930212.jpg` | 92,101 | `759d09e4b333f43da3669a1b2438971072b3d04c6c674bb3de75dc14141b4cb4` | Sibling notice (1893-02-12, tag lm, asc) |
| `18930213.jpg` | 62,140 | `d882d849fb8e99660315d57a3638aa456cdce207f57c29535d580ce8f97d4120` | Sibling notice (1893-02-13, tag no, asc) |
| `18930217.jpg` | 64,552 | `46093c9c5adad4cb01e1a209480e0a53c6819f1433d54513f798356b501a8f19` | Sibling notice (1893-02-17, tag pq, asc) |
| `18930219.jpg` | 72,251 | `bc47d5ac86512db03d4dd39dca52866124f41f6fd21c3d30dc2d3bf6eaa7f0f1` | Sibling notice (1893-02-19, tag rs, asc) |
| `18930226.jpg` | 63,868 | `f32e5cceb5797e85be9950131b957c7ded5eab9022bc0c3a30ea2fbc3f5a6244` | Sibling notice (1893-02-26, tag tu, asc) |

## 5. Honest Assessment & Next Leads

`cat6066` is **not decoded to plaintext** (`TRAFFIC_CARD_ONLY`) because the exact `~400`-page French dictionary has not yet been matched. Any BnF/Gallica pocket French dictionary published `1870–1892` with **`~391–405` pages**, **`A` ending near pp. 28–33**, **`E` beginning near pp. 135–145**, and **`≥ 61` bold entries or lines per page** (counted across 2–3 columns or full lines) can be tested immediately against the `10` vowel-elided anchors (`1,7`, `11,51`, `12,26`, `28,11`, `29,11`, `30,2`, `31,19`, `139,10`, `140,32`, `144,61`) and **`343,1`** (`q. v. 343,1` / `V 343,1 m'`).
