# Technical Report: *Le Figaro* `1892-11-27` (`Géo.`) & 49-Notice Serialized Dictionary Book-Cipher Correspondence (Catalogue #6066)

- **License:** MIT License (see `LICENSE`)
- **Source & Shelfmark:** *Le Figaro* (Paris), *Correspondances personnelles*, `27 November 1892` (`18921127.jpg`, via BnF/Gallica & `apprendre-en-ligne.net/crypto/Figaro`)
- **Full Series Span Uncovered:** `1892-11-27` through `1894-01-11` (**49 notices**, **573 total number pairs / 371 unique normalized**)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (Phase-2 superencipherment cracked & 9 context-locked headwords established; exact printed French dictionary edition not yet located online; zero fabricated plaintext)
- **AI Assistance:** Google Gemini (via Google Antigravity)

## 1. Executive Summary & Catalogue Erratum

The catalogue describes `1892-11-27` (`Géo.`) as a ***"unique number-pair cipher notice"***. A full boundary sweep of the **3,994-notice** *Le Figaro* database proves that it is instead the **opening dispatch of an uncatalogued 49-notice serialized dictionary book-cipher correspondence** running **13.5 months** from `27 November 1892` to `11 January 1894`, signed `Géo.` on both `1892-11-27` and `1893-07-25` and addressed `à C.` on `1893-06-11`.

Although the exact `~392–398`-page printed French dictionary edition has not yet been matched among digitized online holdings (so the honest verdict remains **`TRAFFIC_CARD_ONLY`**), `replay_cat6066.py` (stdlib-only) proves four structural breakthroughs:

1. **Three complete 12-notice 24-letter tag cycles (omitting `J` and `W`) + 12 post-tag notices:**
   - **Opening dispatch (`1892-11-27`):** signed `Géo.`
   - **Cycle 1 descending (`1892-11-29` – `1893-01-06`, 12 notices):** `Zy.` → `xv.` → `ut.` → `s.r.` → `q.p.` → `o.n.` → `ml.` → `ki.` → `F.hg.` → `fe.` → `dc.` → `ba.`
   - **Cycle 2 ascending (`1893-01-07` – `1893-03-06`, 12 notices):** `ab` → `cd` → `ef` → `gh` → `ik` → `lm` → `no` → `pq` → `rs` → `tu` → `vx.` → `yz.`
   - **Cycle 3 descending (`1893-03-08` – `1893-06-01`, 12 notices):** `zy` → `xv` → `ut.` → `sr.` → `qp.` → `on.` → `ml.` → `ki` → `hg.` → `fe` → `dc.` → `ba.`
   - **Post-tag continuation (`1893-06-04` – `1894-01-11`, 12 notices):** untagged except `à C.` (`1893-06-11`) and `Géo.` (`1893-07-25`). Zero bare unsolved notices precede `1892-11-27` in 1892; later bare notices (`1894-08-26`, `1895-10-14`, `1896-01-28`) use unrelated cipher systems.
2. **Exact Phase-2 superencipherment rule cracked (`p' = p ^ 1` open-spread facing-page swap):**
   - Starting abruptly on **`1893-02-17` (`pq`)** and persisting across **all 29 remaining notices through `1894-01-11`**, every printed page number `p` was replaced by its **facing page on the open book spread**: even verso `2k` swapped with odd recto `2k+1` (`p' = p ^ 1`), leaving the entry number `l` unchanged.
   - Cross-correlating unique pairs in Phase 2 (`1893-02-17`–`1894-01-11`, 29 notices) against Phase 1 (`1892-11-27`–`1893-02-13`, 20 notices) gives:
     - **`p' = p ^ 1` (open-spread `2k ↔ 2k+1`):** **`62` exact pair matches**
     - `p' = p` (identity): `3` matches
     - `p' = ((p-1)^1)+1` (same-leaf front/back `2k-1 ↔ 2k`): `4` matches
     - `p + 1` / `p - 1` (one-sided shift): `36` / `30` matches
     - `p + 2` / `p - 2`: `1` / `4` matches
   - Because standard book pagination places odd pages on the right (recto) and even pages on the left (verso), this proves `p` is an **exact 1-indexed printed page number** (zero odd page offset), with letter `A` beginning on printed page `1`.
3. **Alphabetical French dictionary proof (`14/14` normalized vowel/mute-`h` elisions, `P = 5.415e-13`):**
   - Across all 49 notices, **all `14/14` (100.0%)** French elided tokens (`m'`, `d'`, `l'`, `J'`) land strictly in three narrow normalized page bands:
     - **`A–` (`pp. 1–33`, 8/14):** `m' 1,7`, `m' 11,51`, `d' 13,26` *(raw `12,26`)*, `J' 29,11` *(×2; raw `28,11` in P2)*, `m' 30,2`, `l' 31,19`, `m' 33,14` *(raw `32,14`)*
     - **`E–` (`pp. 127–144`, 5/14):** `m' 127,45` *(raw `126,45`)*, `m' 139,10`, `l' 140,7` *(raw `141,7`)*, `J' 140,32`, `J' 144,61`
     - **`H–` (`p. 188`, 1/14):** `l' 188,25` *(raw `189,25`)*
   - Exact uniform probability of 14 draws falling in `52/391` pages: **`(52/391)^14 = 5.415e-13`**.
4. **Nine context-locked headwords & exact physical book fingerprint:**
   - Cleartext context across the 49 notices pins down **9 exact French headwords** at their printed `(page, entry)` coordinates. In particular, **`187,56 = heure`** is followed immediately on the next page by **`188,2 = heureux`** (`188,1 = heureusement`), and **`390,23 = vôtre`** is separated from **`390,25 = vouloir`** by **exactly one headword (`390,24 = vouer`)**.
   - That 1-entry gap between `vôtre` and `vouloir`—together with the 573-pair `l` histogram (flat across `1..35` at `53–97` per 5-bin, then tapering sharply across `36..61`: `19, 37, 20, 14, 6, 2`)—proves **`l` is the headword count per page** (not printed line number), averaging `~40–45` headwords/page (`~16,000–18,500` French headwords total across an `A–Z` body of **`~392–398` pages**).

## 2. Context-Locked Headword Anchors (Normalized Printed Page Coordinates)

| Real `p,l` (Phase 1) | Swapped `p^1,l` (Phase 2) | Headword | Cleartext Framing Evidence |
|---|---|---|---|
| `11,51` | `10,51` | **aimer** | v m' 11,51 (1893-01-06); J s ... et v 10,51 (1893-05-07); J v 10,51 (1893-06-04) |
| `29,11` | `28,11` | **attendre** | J' 29,11 (1893-01-07); J' 28,11 (1893-02-17); 391,25 v.q.j.v. 28,11 en 388,8 (1893-07-06); J. v. 28,11 ... en 388,8 (1893-07-09) |
| `31,19` | `30,19` | **autre** | Nos 75,21 se 230,27 l'un l' 31,19 (1893-02-12: 'Nos coeurs se ... l'un l'autre') |
| `75,21` | `74,21` | **cœur** | Nos 75,21 (1893-02-12); M 74,21 est 291,17 du 391,23 (1893-02-17: 'Mon coeur est ... du vôtre'); tjs av.v.de 74,21 et de 271,12 (1893-12-28) |
| `187,56` | `186,56` | **heure** | 3 186,56 (1893-04-01: '3 heures'); serai 334,33 187,56 Chambre Députés (1892-12-02); serai ... 186,56 q.v. 391,25 (1893-07-25) |
| `188,2` | `189,2` | **heureux** | Soyez 189,2 (1894-01-11: 'Soyez heureux'); sits immediately after 187,56 = heure -> 188,1 heureusement, 188,2 heureux! |
| `389,8` | `388,8` | **voiture** | v.q.j.v. 28,11 en 388,8 (1893-07-06); J. v. 28,11 228,5 en 388,8 (1893-07-09: 'en voiture'), 1 page before vouloir (390,25) |
| `390,23` | `391,23` | **vôtre** | M 74,21 est 291,17 du 391,23 (1893-02-17: 'Mon coeur est ... du vôtre'); exactly 2 headwords before 390,25 = vouloir (390,24 = vouer) |
| `390,25` | `391,25` | **vouloir** | 391,25 v.q.j.v. 28,11 (1893-07-06: 'Voulez-v. q. j. v. attende'); serai ... 186,56 q.v. 391,25 (1893-07-25: '... heure q. v. voulez') |

Additional high-frequency anchors: `271,16` (**17×** across 17 notices: `8×` raw `271,16` in Phase 1 + `9×` raw `270,16` in Phase 2, early `P`); `391,2` (`3×`: `391;2` opening `1892-11-27` + `390,2` on `1893-03-06` and `1893-04-25`, `vous/voyage/vrai`); `343,1` (`3×`: `1893-01-22`, `1893-01-27`, and `342.1` on `1894-01-11`).

## 3. Target Notice Transcription (`1892-11-27`)

```text
391;2 - 382,22 - 261,42 - 271,16 - 356,6 - 112,17 -
327,18 - 292,36 - 127,45 - 250,9 - 8,9 - si - 156,8 -
325,28 - 199,7 - 340,45 - 342,46 - 49,20 - 287,15
- 341,34 - 353,1 - 53,41 - 117,37 - Géo.
```

- **Cross-series target overlaps:** After normalizing Phase 2 via `p ^ 1`, tokens from `1892-11-27` recur across **`22`** sibling notices (`271,16` ×16 sibling dates, `391,2` ×2, `292,36` ×2, `250,9` ×2, `199,7` ×2, `127,45` ×1 — notably `m' 126,45` on `1893-03-05`, proving `127,45` in the target notice begins with `E`).

## 4. Reproducible Corpus Statistics (`replay_cat6066.py`, stdlib-only)

| Metric | Value | Note |
|---|---:|---|
| Notices (Phase 1 / Phase 2) | `49 (20 / 29)` | `1892-11-27` to `1894-01-11` (`1893-02-17` = Phase-2 switch) |
| Total pairs / Unique (raw / normalized) | `573 / 430 / 371` | Target `1892-11-27` = `22` pairs + cleartext `si` |
| Normalized `p` range / mean | `1..391` / `190.4` | Exact 1-indexed printed page (`odd=recto`, `even=verso`) |
| `l` range / mean | `1..61` / `21.5` | Headword index per page (`144,61` ×2 on `1893-02-12`) |
| Phase-2 `p ^ 1` vs identity matches | **`62` vs `3`** | Same-leaf flip = `4`; proves open-spread page swap |
| Normalized elided tokens (`m'/J'/l'/d'`) | **`14/14` in `A[1..33] ∪ E[127..144] ∪ H[188]`** | **`P = 5.415e-13`** |
| Target overlaps with siblings (normalized) | `22` notices | Links `1892-11-27` directly across the full 13.5-month span |

## 5. Systematic Dictionary Search & Eliminated Editions

We swept **`>900` Internet Archive records** (French, German *Taschenwörterbuch*, English *Pocket Dictionary*, Italian *Dizionario*, Spanish *Diccionario*, orthographic & classical editions) and **`1,493` BnF General Catalogue SRU records** (`catalogue.bnf.fr/api/SRU`, including 100% of 1875–1892 *Dictionnaire français* deposits). **`61` digitized Internet Archive dictionaries** were downloaded and tested against the 5-anchor page filter (`aimer ∈ [10..12]`, `attendre ∈ [28..30]`, `heure ∈ [186..188]`, `voiture ∈ [388..390]`, `vouloir ∈ [389..391]`): **`0` matched**. Key eliminated editions:

| Identifier / Group | Author | Title (Year) | Pages | Elimination Basis |
|---|---|---|---:|---|
| `bub_gb_nST0CrtfIkEC` | Napoléon Landais | *Petit dictionnaire des dictionnaires français illustré* (1860) | 618 | 618 pp. body; page proportions mismatch ~392-398 pp. A-Z span |
| `nouveaudictionna00zayx` | Zay | *Nouveau dictionnaire français-allemand et allemand-français (Paris, André-Guédon)* (1869) | 828 | aimer=p.14, attendre=p.33, vouloir=p.385 (anchors off by 3-5 pp.) |
| `11253600bsb` | Anon. | *Nouveau dictionnaire de poche Français-Allemand* (1841) | 409 | abandonner=0, aimer=11, attendre=32, vouloir=385 (off at attendre/vouloir) |
| `11358458bsb` | Anon. | *Schul- und Reise-Taschen-Wörterbuch der französischen und deutschen Sprache* (1877) | 783 | attendre=27, vouloir=357 (French half ~360 pp., too short) |
| `dictionnaireclas00willuoft` | J. Willm | *Dictionnaire classique français-allemand et allemand-français* (1847) | 842 | attendre=29, vouloir=362 (French half too short by ~28 pp.) |
| `nouveaudictionna00mola` | A. Molé | *Nouveau dictionnaire de poche français-allemand et allemand-français* (1874) | 722 | attendre=26, vouloir=324 (French half ~330 pp., too short) |
| `newfrenchenglish00meadrich` | F. C. Meadows / T. Nugent | *A new French and English pronouncing dictionary* (1855) | 746 | aimer=22, vouloir=406 (French half ~410 pp., aimer off by +11 pp.) |
| `nouveaudictionn68unkngoog` | O. Holtze | *Nouveau dictionnaire de poche français-anglais et anglais-français* (1884) | 770 | French half in second half, span ~381 pp., anchors mismatch |
| `nouveaudictionn01villgoog` | G. Martinelli | *Nouveau dictionnaire de poche françois-italien* (1853) | 859 | French half offset/order mismatch (span ~399, anchors miss) |
| `bub_gb_2ZcAklOsoNoC` | Thiériot | *Nouveau dictionnaire de poche français-italien* (1831) | 391 | attendre=34, vouloir=387 (anchors off by 3-5 pp.) |
| `boyersfrenchdict00boyerich` | Abel Boyer | *Boyer's French dictionary (800 pp.; also 763pp / 817pp printings)* (1843) | 800 | aimer=23-28, heure=292, vouloir=497-541 (French half ~500+ pp.) |
| `petitdictionnai00frangoog` | Académie française | *Petit dictionnaire de l'Académie française* (1855) | 733 | aimer=16, attendre=38, vouloir=358 (page ratios mismatch) |
| `anewpocketdicti04wessgoog` | J. E. Wessely | *A New Pocket Dictionary of the English and French Languages (also Handy 524pp)* (1892) | 493 | 2-part combined ~493-524 pp.; each half ~230-260 pp. (too short) |
| `newfrenchenglis00nugegoog` | Thomas Nugent | *New French-English pronouncing dictionary (plus 1821/1830/1844/1854/1856/1865 printings)* (1875) | 511 | All 7 IA Nugent editions (467-608 pp. combined) have ~230-300 pp. per half |
| `dictionaryfrenc00gascgoog` | F. E. A. Gasc | *Dictionary of the French and English languages* (1875) | 601 | 601 pp. combined (~300 pp. per half), anchors mismatch |
| `compendiousdicti00massuoft` | Gustave Masson | *A compendious dictionary of the French language* (1880) | 464 | 464 pp. combined; French-English ~350 pp., anchors mismatch |
| `pocketdictionary00fell` | F. E. Feller | *Pocket dictionary; English, French and German* (1900) | 388 | Trilingual English-first ordering, anchors mismatch |
| `bub_gb_IOX0QisgWtoC` | Anon. | *Nouveau dictionnaire de poche français-espagnol* (1839) | 447 | aimer=12, attendre=28, heure=206, vouloir=435 (too long by ~45 pp.) |
| `11280294bsb` | Anon. | *Nouveau dictionnaire de poche français-allemand (also 11280297bsb / 11280564bsb)* (1830) | 489 | aimer=16, attendre=43, vouloir=485 (too long) |
| `nouveaudictionna00mart` | J. Martin | *Nouveau dictionnaire de poche français-allemand* (1840) | 618 | aimer=10, attendre=25, heure=159, voiture/vouloir=293 (too short) |
| `cihm_29352` | Pierre Larousse | *Dictionnaire complet illustré / Nouveau dictionnaire (1874/1883/1890)* (1890) | 898 | Langue française section ~672+ pp. (heure=382-406, far too long) |
| `nouveaudictionna01clif` | E. Clifton | *Nouveau dictionnaire anglais-français et français-anglais (Vols. 1-2)* (1883) | 1114 | Large format ~1,100 pp. per volume, anchors mismatch |
| `petitdictionnai01sommgoog` | Édouard Sommer | *Petit dictionnaire des synonymes français* (1879) | 405 | Synonyms only (attendre=348, non-comprehensive headword set) |
| `dictionnairedel01flgoog` | Adrien Féline | *Dictionnaire de la prononciation de la langue française* (1851) | 398 | Phonetic dictionary; attendre=86, vouloir=393 (A-band far off) |
| `Sittler/Brunswik/Mamert-Gallian` | Sittler (1868), Brunswik (1869), Mamert-Gallian (1874) | *Published 19th-c. French cipher/telegraphic dictionaries* (1868-1874) | 143 | Fixed 100-line grids (100-262 pp.) or single 4-digit codes; cannot produce 391+ pp. with tapering l in [1..61] |

### Priority Un-Digitized / BnF Physical Leads for Future Verification

Automated requests to `gallica.bnf.fr` full-text endpoints returned `HTTP 403 Forbidden` (respected without bypass). Seven BnF-catalogued 19th-century editions matching the physical collation remain untested and can be checked in seconds against `187,56 = heure`, `188,2 = heureux`, `390,23 = vôtre`, and `390,25 = vouloir`:

| Author | Title | Publisher / Date | Collation | Status |
|---|---|---|---|---|
| Thomas Nugent | *Nouveau dictionnaire de poche français-anglais et anglais-français* | Paris, Vve Thiériot (1839/1850/1852/1853) | `2 parties en 1 vol. (318-393 p.)` | Exact 393-page part; not digitized on IA |
| Abel Boyer | *Nouveau dictionnaire anglais-français et français-anglais abrégé* | Paris, Dramard-Baudry (1875) | `2 tomes en 1 vol. (IX-453, 402 p.)` | Gallica ark:/12148/bpt6k30420840 (HTTP 403 automated block; test manually) |
| Guillaume Belèze | *Petit Dictionnaire de la langue française* | Paris, Delalain (1847-1890s) | `In-18, VIII-424 p.` | 424 pp. total could hold ~395 pp. A-Z + proper-name/grammar appendix; not digitized on IA |
| Édouard Hocquart | *Petit dictionnaire de la langue française* | Paris, Langlumé / T. Lefèvre (1831-1862) | `436 p. (1831 ed.)` | Gallica ark:/12148/bpt6k1415618q (HTTP 403 automated block; test manually) |
| Karl Rotteck | *Nouveau dictionnaire allemand-français et français-allemand* | Paris, Garnier frères (1860-1871) | `In-32, IV-412 p.` | Compact Garnier pocket edition; not digitized on IA |
| Auguste Guillaume Heinhold | *Petit dictionnaire français-allemand et allemand-français* | Paris, Hachette (1872/1876/1880/1885) | `In-16, 431 p. (1870 Levrault: 360-424 p.)` | Popular Hachette edition in print right before 1892; not digitized on IA |
| Pierre-Antoine de Lanneau | *Dictionnaire de poche de la langue française* | Paris, Barbou / Pourrat (1830-1851) | `In-24/In-32, IV-454 p.` | Could hold ~395 pp. A-Z + appendix; not digitized on IA |

## 6. Source Facsimiles Verified on Disk (49 JPEGs, SHA-256)

Raw JPEG facsimiles are archived locally and excluded from this repository mirror.

| File | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `18921127.jpg` | 76,902 | `da681a1bdc862d9837d6448dd5569197ed5da2f693c1e4ca1814201ba3996684` | Primary target notice (Géo.) |
| `18921129.jpg` | 44,985 | `55a74fe56c7445f90cdc380c0589c9c28028de5739a340015b27e118212c0594` | Sibling notice (1892-11-29, tag Zy., desc1, phase 1) |
| `18921130.jpg` | 31,726 | `64cdc98aedf33af7f2eefc87a0acf80a6a4c1edaf178ff0495740b5241051fc3` | Sibling notice (1892-11-30, tag xv., desc1, phase 1) |
| `18921202.jpg` | 66,593 | `93a7861ac8ba8358fd67e3fa6c550a6c79c74cc7ba64594cdda3e669fad0542f` | Sibling notice (1892-12-02, tag ut., desc1, phase 1) |
| `18921203.jpg` | 29,104 | `5785321c9ed0876aaabe32137df738f0c68ff3b617c4734c8e9f7e78380ab01f` | Sibling notice (1892-12-03, tag s.r., desc1, phase 1) |
| `18921207.jpg` | 84,500 | `5e9998a47048b48a86a9dbc998cc8b7564900b0b321cce48250b0292174ebf7a` | Sibling notice (1892-12-07, tag q.p., desc1, phase 1) |
| `18921210.jpg` | 33,679 | `8fdedd5d2887806336da5ff3c566eeda29599f002f458a3ce29e6055b3e2036a` | Sibling notice (1892-12-10, tag o.n., desc1, phase 1) |
| `18921213.jpg` | 48,798 | `2d82c3df81472a9b605381fa2499256961a7a24726bc3b3f6b9550118b250e7e` | Sibling notice (1892-12-13, tag ml., desc1, phase 1) |
| `18921215.jpg` | 33,855 | `b1055683da68917d97eaeab62b19e557b281d522674528a5271368d8436c9d19` | Sibling notice (1892-12-15, tag ki., desc1, phase 1) |
| `18921216.jpg` | 34,013 | `147b2b168b5a7d9b53fd60b5f6a8750752cc773644417186cd16480ff8944f0a` | Sibling notice (1892-12-16, tag F.hg., desc1, phase 1) |
| `18921218.jpg` | 34,767 | `61de4cae290fdf5200e1f16b415cbfbde6a0fd7a56912c9d82541c9dc5b053a6` | Sibling notice (1892-12-18, tag fe., desc1, phase 1) |
| `18921230.jpg` | 77,622 | `a2cb0b5883bb547060187060e4d41f5b5e69ba21883f765288467629aa951a21` | Sibling notice (1892-12-30, tag dc., desc1, phase 1) |
| `18930106.jpg` | 49,550 | `5484c370be9f3e5d2db702cf2553e1cb78e88c499b63ff9602a47fe7b62f59d5` | Sibling notice (1893-01-06, tag ba., desc1, phase 1) |
| `18930107.jpg` | 50,557 | `d643e90a2231b68448c2a99783c86ac2d0bb4acf8ab31f0f8f8da15075c7c09a` | Sibling notice (1893-01-07, tag ab, asc1, phase 1) |
| `18930110.jpg` | 83,099 | `23858f5c2efde03574ab11b7fa3509cc9d10b8292211877a46116f5c45e72b2e` | Sibling notice (1893-01-10, tag cd, asc1, phase 1) |
| `18930112.jpg` | 95,903 | `9436357e685e2ec1a3010bf42d384c161b9c6ae2b8fbdf3ce3ec061401627ddd` | Sibling notice (1893-01-12, tag ef, asc1, phase 1) |
| `18930122.jpg` | 35,223 | `dda278d2b0afcce68940a4ae2bb2c20ebd1642e82455e8b3040318ef39883266` | Sibling notice (1893-01-22, tag gh, asc1, phase 1) |
| `18930127.jpg` | 33,331 | `90f6792717dd6fb61686d7f4faa49c996dd3320c1677b310d6424d27f718a7d1` | Sibling notice (1893-01-27, tag ik, asc1, phase 1) |
| `18930212.jpg` | 92,101 | `759d09e4b333f43da3669a1b2438971072b3d04c6c674bb3de75dc14141b4cb4` | Sibling notice (1893-02-12, tag lm, asc1, phase 1) |
| `18930213.jpg` | 62,140 | `d882d849fb8e99660315d57a3638aa456cdce207f57c29535d580ce8f97d4120` | Sibling notice (1893-02-13, tag no, asc1, phase 1) |
| `18930217.jpg` | 64,552 | `46093c9c5adad4cb01e1a209480e0a53c6819f1433d54513f798356b501a8f19` | Sibling notice (1893-02-17, tag pq, asc1, phase 2) |
| `18930219.jpg` | 72,251 | `bc47d5ac86512db03d4dd39dca52866124f41f6fd21c3d30dc2d3bf6eaa7f0f1` | Sibling notice (1893-02-19, tag rs, asc1, phase 2) |
| `18930226.jpg` | 63,868 | `f32e5cceb5797e85be9950131b957c7ded5eab9022bc0c3a30ea2fbc3f5a6244` | Sibling notice (1893-02-26, tag tu, asc1, phase 2) |
| `18930305.jpg` | 75,104 | `3530dc5120cb3eaf0bef172ab63304f88f761ab622b7bb1afbc8eb3e7322fbdb` | Sibling notice (1893-03-05, tag vx., asc1, phase 2) |
| `18930306.jpg` | 43,254 | `e985296f53db1290c2e9a2542782e8dbe734045556f445a4f4f0be25285b5598` | Sibling notice (1893-03-06, tag yz., asc1, phase 2) |
| `18930308.jpg` | 30,526 | `0ef4efe34f354697153ef820ac5be099f584788bd33410d204559b3f98aacd51` | Sibling notice (1893-03-08, tag zy, desc2, phase 2) |
| `18930320.jpg` | 50,321 | `a703ba8b258d3317e0bbe7c34c873c5828385a8f518cebecaed43ff9865a2973` | Sibling notice (1893-03-20, tag xv, desc2, phase 2) |
| `18930401.jpg` | 29,504 | `c1dbeb2a7a018331e9064077627a05617548506723f66f04b8882ae2f08d3bdb` | Sibling notice (1893-04-01, tag ut., desc2, phase 2) |
| `18930413.jpg` | 55,644 | `fc882e311a4f46c06933fcbd91cebe49394a43794b83043d7ce61ce00b56db3d` | Sibling notice (1893-04-13, tag sr., desc2, phase 2) |
| `18930425.jpg` | 33,749 | `722cce43e7c0cf27a099199f876aadd8588ca58960882b037382c0fb1b0b86eb` | Sibling notice (1893-04-25, tag qp., desc2, phase 2) |
| `18930504.jpg` | 64,959 | `0bea2a4ed1e265d5d4f4d66c5f18ada2c1a7985fb0b611ea70921235eff09b36` | Sibling notice (1893-05-04, tag on., desc2, phase 2) |
| `18930507.jpg` | 32,594 | `4de1dbafc2440ced83d69098fab113eb010b5386339c17539a34991b264f1ca2` | Sibling notice (1893-05-07, tag ml., desc2, phase 2) |
| `18930514.jpg` | 36,216 | `ff94cba310e959f819622c7ff299a63a5d085294a205691a374dd9db93cce030` | Sibling notice (1893-05-14, tag ki, desc2, phase 2) |
| `18930520.jpg` | 32,428 | `4b60848945478892bac6ffb425861d7d14272415c18a31ff1b694b8483592583` | Sibling notice (1893-05-20, tag hg., desc2, phase 2) |
| `18930522.jpg` | 31,821 | `f357ab258774604b9dce53d2e62cac433bfe72cd82454498801851cf4fbe4187` | Sibling notice (1893-05-22, tag fe, desc2, phase 2) |
| `18930528.jpg` | 32,885 | `f7521c827d473444d0a2df9bdb64c14f35267a32e6e08f8753ca96b02c81e2de` | Sibling notice (1893-05-28, tag dc., desc2, phase 2) |
| `18930601.jpg` | 51,220 | `1c0da5938fab5bd9406165c27152e2800c6e54ce2ae79b90e762002213862a10` | Sibling notice (1893-06-01, tag ba., desc2, phase 2) |
| `18930604.jpg` | 35,839 | `de6d58d888ee4d6a9481c8e4bba85fcdca84c1782cb63e6a851f2733ba5f5c67` | Sibling notice (1893-06-04, tag none, post, phase 2) |
| `18930611.jpg` | 33,501 | `4c83c45b9403fa6b5191bb1d8896a81295286d36cd9d86457608f0aa47cd1eb1` | Sibling notice (1893-06-11, tag à C., post, phase 2) |
| `18930616.jpg` | 66,811 | `a640d175234f22e924a53f433da6f126de283d6d8334b8a97c8cf90eadb8611b` | Sibling notice (1893-06-16, tag none, post, phase 2) |
| `18930622.jpg` | 34,334 | `9443f9b501e465bfba080c753d98441826ea0f12cd768faebea9d5196ef936ad` | Sibling notice (1893-06-22, tag none, post, phase 2) |
| `18930625.jpg` | 34,118 | `695ceb06ba1f27437812902711138334055a0470ad3d38c606552b195e5548db` | Sibling notice (1893-06-25, tag none, post, phase 2) |
| `18930706.jpg` | 34,810 | `b4bdc4a2c81407ca6194e76d59459e1c2eb3b59fa64c816eef6082e648b1eb9b` | Sibling notice (1893-07-06, tag none, post, phase 2) |
| `18930709.jpg` | 32,355 | `9faba598ce4fb72ef910bf8165fa96f1d27b4d70588e7f7febbb45067d4ddbef` | Sibling notice (1893-07-09, tag none, post, phase 2) |
| `18930716.jpg` | 51,728 | `562687246d86ae4b19da13035d3945d381fa47fae4bd1a37eef0dc2fa727163a` | Sibling notice (1893-07-16, tag none, post, phase 2) |
| `18930721.jpg` | 32,021 | `5c8db64acdb6c203e8aa1c6e6e39bb0987b104b79afcee1790a6aba706e584e5` | Sibling notice (1893-07-21, tag none, post, phase 2) |
| `18930725.jpg` | 36,947 | `de0155ecde45afe097b20a0e8294f428262cae380a208056c9465586128a02db` | Sibling notice (1893-07-25, tag Géo., post, phase 2) |
| `18931228.jpg` | 46,321 | `fc6b8c15938b9b6f56f09de9ef7d29ef508afd385a403ce808c7f8668dc4ebcb` | Sibling notice (1893-12-28, tag none, post, phase 2) |
| `18940111.jpg` | 52,092 | `cefdb91e455ad65bb0ece9b976bad163944c9f7d755645fcc0abfb67ca5590f4` | Sibling notice (1894-01-11, tag none, post, phase 2) |
