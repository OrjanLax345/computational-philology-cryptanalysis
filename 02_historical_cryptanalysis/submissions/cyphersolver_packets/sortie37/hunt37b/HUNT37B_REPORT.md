# Cat #11857 — Michael Ritthaler to Duke Rudolf August, Artificial Cipher Drafts (1681–1682)

**Verdict:** `FULL_BREAK`  
**Shelfmark:** Herzog August Bibliothek (HAB) Wolfenbüttel, `Cod. Guelf. 252.2 Extrav.`, `ff. 120v, 147r, 147v, 148r, 154r, 154v, 158v, 163v, 164r`  
**License:** MIT License (see `LICENSE`)  
**Image policy:** No archive scan images or crops are redistributed in this packet.

## 1. Summary

All **128 folios** of the Ritthaler draft sequence (`ff. 103r–166v`) in `Cod. Guelf. 252.2 Extrav.` were swept from HAB Wolfenbüttel open scans (`ritthaler1681_sweep.tsv`). In addition to the **5 folios** listed in Catalogue No. 11857 (`ff. 120v, 148r, 154r, 158v` unread + interlinear sibling `f. 163v`), the sweep uncovered **4 unlisted cipher-bearing folios**:
- **`f. 147r`** (two cipher passages dated 21 October 1681 — *not* listed in Cat #11857),
- **`f. 147v`** (verse introducing a marked **1681 chronogram** — *not* listed),
- **`f. 154v`** (29 December 1681 New Year blessing — *not* listed),
- **`f. 164r`** (direct continuation of `f. 163v`, carrying a **second interlinear Latin reading** through `pridie Cal. Martii` [28 Feb] 1682 — *not* listed!).

Ritthaler's "pronounceable invented language" is a **12-pair symmetric Latin involution** (`24` paired letters, strictly self-inverse, `f(f(x)) = x`) with **`h` fixed**, prosodic acute/grave accents over vowels (`é/è → a`, `á → e`, `í → y`, `ý → i`, `ó → u`, `ú → o`), **uncrossed long-`s` (`ſ → f`) cleanly distinct from crossed `f → s`**, unenciphered consonant `j → i`, and phonetic `K → Q` (also hard `C` before `a/o/u`, e.g. `Kederucon → Catalogum`, `Ker. → Cal.`).

## 2. Prior-Work Check (Gate 1)

Live checks against `dbourdeau/cyphersolver`:
- Issues matching `Ritthaler`: **0**
- Issues matching `11857`: **0**
- Code hits matching `Ritthaler`: **3** — strictly catalogue stub `docs/solve/11857.html` and intake files `research/hunt_2026-12-21/mss_museums/{README.md,ready.json}`. Zero prior solves, PRs, or `targets/` folders exist.

## 3. Recovered Key (12-Pair Symmetric Latin Involution)

Every example below is generated directly by `decode_strict()` (matching `replay_ritthaler1681.py` byte-for-byte):

| Pair | Example 1 (Strict Output) | Example 2 (Strict Output) |
|---|---|---|
| `a ↔ e` | `Fonnu` → `Summo` | `Granamda` → `Clemente` |
| `b ↔ p` | `eggaby` → `accepi` | `blagédof` → `precatus` |
| `c ↔ g` | `ceotyu` → `gaudio` | `ymgrotu` → `includo` |
| `d ↔ t` | `rydalef` → `literas` | `Toga` → `Duce` |
| `f ↔ s` | `Fonnu` → `Summo` | `ſaryz` → `felix` |
| `i ↔ y` | `rydalef` → `literas` | `ymgrotu` → `includo` |
| `k ↔ q` | `Koudytya` → `Quotidie` | `Kwa` → `Qve` |
| `l ↔ r` | `rydalef` → `literas` | `Wamaledyuma` → `Veneratione` |
| `m ↔ n` | `Fonnu` → `Summo` | `den` → `tam` |
| `o ↔ u` | `Fonnu` → `Summo` | `uledyumu` → `orationo` |
| `v ↔ w` | `Wamaledyuma` → `Veneratione` | `upryWyfgul` → `obliViscor` |
| `x ↔ z` | `aZaed` → `eXeat` | `Xarraſart` → `Zellefeld` |
| `h ↔ h (fixed)` | `honyrryne` → `humillima` | `Henpolcu` → `Hamburgo` |

*Note on `f. 163v` `upryWyfgul` and `ſ` vs `f`:* Close inspection of the 2000px scan confirms `upryWyfgul` uses **`g`** (`= c`), giving `obliViscor` cleanly with no irregular `q` exception. **Uncrossed long-`s` (`ſ → f`) and crossed `f` (`→ s`) are strictly distinct across all 9 folios** (`ſarýgydaf`, `laſald`, `Xarraſart`, `uſſalládol`, `ſalen`, `ſaRZ`, `bluſygyfgy`, `ſuldeffa`, `ſaryz-Kwa`, `ſarygydéda`, vs crossed `f` in `famyf yntófyyf`, `clédyef`). On `f. 148r`, `Xarraſart` gives **`Zellefeld`** (Harz mining town near Wolfenbüttel; `X → Z`), confirming symmetry with `Z → X` in `aZaed → eXeat`, `edluZ → atroX`, and `ſaRZ → faLX`.

## 4. Decoded Folios & Highlights

All 9 cipher-bearing folios (39 verbatim cipher/clear segments) are transcribed and reproduced strictly in `ritthaler1681_folios.tsv`:

- **`f. 120v` (on tachygraphy & secret writing):** Ritthaler tells Duke Rudolf August he has examined a treatise on tachygraphy and jokes: *"Citius fere Arabicam, Turcicam et Syriacam linguam legere et scribere didicero. De caetero etiam pro arcana scriptura haberi posset, nisi per Typum nota reddatur."* ("I would almost sooner learn to read and write Arabic, Turkish, and Syriac. It could even be taken for a secret script, were it not made known through print.") Ends with the motto *"Iesus est Dominus, Valiturus hic ipse Propheta."*
- **`f. 147r` (21 Oct. 1681, newly discovered):** Thanks for a letter in the Duke's own hand (*"laetissime accipio literas Serenissima manu exaratas"*), followed by a wistful note on composing verse while moving into new quarters in the castle (*"Non semper, cum volunt poetae, carmina succedunt... qua novum museum habitare incepi"*).
- **`f. 147v` (1681 chronogram, newly discovered):** *"Mens Da CLara sonos! en arX te saXea teXIt."* — Ritthaler writes the Roman numeral values directly underneath (`M`, `D`, `CL`, `X`, `X`, `XI` = **`1681`**).
- **`f. 148r` (1681 chronogram & Zellefeld):** *"MoDo CaLor eX aXe eXIt"* (`M+D+C+L+X+X+X+I = 1681`), referring to letters from `Zellefeld` (`Xarraſart`), the offer of lodging in the castle, and ending with a prayer against war/death: *"Ah Mors / Mars depascens, faLX atroX, eXeat orIs!"*
- **`f. 154r` (Christmas 1681):** Thanks for the Hanisius bequest (*"hereditate Hanisiana"*), specifically six shirts (*"nempe senis indusiis, quae omnino sunt bona"*).
- **`f. 154v` (29 Dec. 1681, newly discovered):** Blessing wishing the Duke *"Stola iustitiae indutam omnigena felicitate beet."*
- **`f. 158v` (Treasurer & salary dispute, mixed Latin/cipher):** Complains the Lord Treasurer (*Camerarius*) refuses to pay his first quarter's salary (*"Primum Quartale plenum recusat dare"*), leaving him unable to redeem his mail (*"Sic ne literas quidem, mihi quae mittuntur redimere possum"*), adding that *"nam illi pro talorum iactu (Völffarm) Vestem holosericam prostituerunt, exposuerunt."*
- **`f. 163v`–`f. 164r` (Rosetta pair, 28 Feb. 1682):** Interlinear Latin corroborates every single letter of the 12-pair involution, discussing Psalm chronostichs, the Wigand/Lichtenstein auction catalogue, and `7844` items not yet entered into the catalogue (*"Quia 7844 nondum in catalogos inscripti"* — preserved verbatim; numeric meaning not supplied by the interlinear gloss). Closes: *"Hamburgo Princeps redeat felix-que bonusque!"* — directly corroborated by the clear Latin **1682 chronogram** immediately beneath (`Non soLo pane VICtVrVs est hoMo, seD VIVô Verbô` = `L+V+I+C+V+V+M+D+V+I+V+V = 1682`).

## 5. Reproducibility & Checksums

Run `python replay_ritthaler1681.py` (stdlib only, MIT License) to verify the 12-pair symmetric involution, replay every line in `ritthaler1681_folios.tsv`, confirm both chronograms sum to `1681`, and validate the 128-folio sweep count in `ritthaler1681_sweep.tsv`.

### Deliverable Checksums (Mirrored)

| File | Bytes | SHA-256 |
|---|---:|---|
| `LICENSE` | 1109 | `4f88afc62deda330ff77caeee8efd6dc888820f349e662d5d5101f5b57c4df94` |
| `ritthaler1681_key.tsv` | 3644 | `cff404e802c3daa0b1b49f7aff4240ea9b0342574d833db96e252cac9fa66fd1` |
| `ritthaler1681_folios.tsv` | 17201 | `f880783455f3a86db9288b4ba5fc446d1d4d667703b1bdb79b6bb0afa71bfefe` |
| `ritthaler1681_sweep.tsv` | 13100 | `e262543c7a0426cca287f767c74df8931247c8593bc4f1241ee41a7d3df3945a` |
| `replay_ritthaler1681.py` | 4140 | `a2b9b4e80aa92445b8c8c34e23ad9cb05d832565dc165ecf002d87a3969aa286` |
| `ritthaler1681_verified.json` | 7633 | `29245f94e32fb9885bb2f933befefbc9c75c20115f25713e593637109646e32c` |

### Primary Source Scan Checksums (Local Verification Only, Not Mirrored)

| Source Path (under `_ia/`) | Bytes | SHA-256 |
|---|---:|---|
| `facsimile.xml` | 39667 | `89c162ed6a681fd91a6c4a0fa6da73990b35e2d60ef2ef8702ceec44a9e7adb4` |
| `pages/001_00245_f120r.jpg` | 398445 | `8fa709657b5a2a02623fa4fc4fe11516b65908a18fbdc38d4216cd6d0e5043aa` |
| `pages/002_00246_f120v.jpg` | 414242 | `1dc80e9c642bf052c529872486caff919f07bd68c4880e16358c3111c39e82a6` |
| `pages/003_00247_f121r.jpg` | 483425 | `65271c9487c64525c32662f44cdaa0b033005fc4acb660924064f73a2cfd5c05` |
| `pages/004_00302_f147v.jpg` | 506203 | `86640252098255e691d0052850800d6986d0b903c0d8ef8985eec8d340603a06` |
| `pages/005_00303_f148r.jpg` | 466765 | `3644cfa05eec678071e058389a9179e9c5bea1f5dffdb2fc375f5b5b4a734a56` |
| `pages/006_00304_f148v.jpg` | 406940 | `5bac64ca6ece7a573059de322f5253f51329e3ea62867b92d05a53bd7b1b98fd` |
| `pages/007_00314_f153v.jpg` | 537266 | `b94610a4a88e3bd0f893ec285fe2b075ba607f39eb1c09ac43ed62326d49beb9` |
| `pages/008_00315_f154r.jpg` | 416044 | `29577e9efff40dda38f09445c8fd639187fa3e73e96dca9cf31dace7e101132c` |
| `pages/009_00316_f154v.jpg` | 496015 | `1f327280bc65b260072916610cc95835f7fac9ae2af051eb3a27147f4b922a34` |
| `pages/010_00323_f158r.jpg` | 436942 | `8e290c522a81615cd311bfee55c8d73c070408444df2b36bc2fd752b30b8baf1` |
| `pages/011_00324_f158v.jpg` | 504951 | `7000a331c7cc000bc58afdde199eda867aa043986294f861a967812baf2e4157` |
| `pages/012_00325_f159r.jpg` | 576457 | `82fc16f439c04423f0fcd2472a21280445878bb4ada0daee349c4525e23a3c06` |
| `pages/013_00333_f163r.jpg` | 490212 | `3de1c4f37c326f70ea456870abd4799ba84a4bed7c43d88f4dde908e66b20cb8` |
| `pages/014_00334_f163v.jpg` | 508386 | `6c7d85462f68f4ef5f5ac0a393accec8cc41c70fe78ce506dce731ff973ecf88` |
| `pages/015_00335_f164r.jpg` | 468117 | `9baff7f0b4b6cce44e3e813dd20f60ec17d787b186c08c509a3a2d09807d9196` |
| `extra_max/00301_f147r.jpg` | 477138 | `99f830e72d842feb699a4515d5de4816c5fece19a3d777103f25f1589a511847` |
| `extra_max/00317_f155r.jpg` | 469665 | `8acf31cf693f6d60c4283c088811cec77a846fd41246dadee1cc06aeb8116444` |
| `extra_max/00332_f162v.jpg` | 522896 | `1e6976bf3fdd4f4ab03cf2e2dabe195dc69bebd70af1072a17d79effeccfd574` |
| `extra_max/00336_f164v.jpg` | 461352 | `a9c4f67533fa247f2f16efe71b4376a7a237c2d3ccb5f3e035eefe0e7459979a` |
