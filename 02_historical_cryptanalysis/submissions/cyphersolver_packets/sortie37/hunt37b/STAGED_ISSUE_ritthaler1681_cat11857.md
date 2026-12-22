# STAGED ARCHIVE-ONLY — Cat #11857: Full Break of HAB Wolfenbüttel Cod. Guelf. 252.2 Extrav. (Ritthaler, 1681–1682)

> **STAGED ARCHIVE-ONLY:** Draft prepared for archival preservation only; **not** submitted upstream. Licensed under the MIT License (`LICENSE`). No copyrighted or archival scan images are included or embedded.

## Summary & Verdict (`FULL_BREAK`)

- **Target:** Catalogue No. 11857 — *Michael Ritthaler, Wolfenbüttel librarian, to Duke Rudolf August: drafts in an artificial cipher language, 1681–1682*
- **Shelfmark:** HAB Wolfenbüttel, `Cod. Guelf. 252.2 Extrav.`, **9 cipher-bearing folios** (`120v, 147r, 147v, 148r, 154r, 154v, 158v, 163v, 164r`) — including **4 newly discovered/unlisted folios** (`147r, 147v, 154v, 164r`) found by sweeping all **128 folios** of `ff. 103r–166v`.
- **Gate-1 check:** `Ritthaler=0` issues, `11857=0` issues; only stub `docs/solve/11857.html` and intake vetting records exist on `dbourdeau/cyphersolver`.
- **Cipher recovered:** **12-pair symmetric Latin involution** (`24` letters, strictly self-inverse) + `h` fixed + uncrossed long-`s` (`ſ→f`, strictly distinct from crossed `f→s`), `j→i`, phonetic `K→Q` (and hard `C`), and prosodic acute/grave accents (`é/è→a`, `á→e`, `í→y`, `ý→i`, `ó→u`, `ú→o`).

## Key Table (Strict Involution)

`a↔e`, `b↔p`, `c↔g`, `d↔t`, `f↔s`, `i↔y`, `k↔q`, `l↔r`, `m↔n`, `o↔u`, `v↔w`, `x↔z`, `h↔h` (fixed).  
Sample strict verifications: `Fonnu` → `Summo`, `ceotyu` → `gaudio`, `rydalef` → `literas`, `Numfdlédon` → `Monstratum`, `ſaryz-Kwa` → `felix-Qve`, `Xarraſart` → `Zellefeld`, `upryWyfgul` → `obliViscor`, `Henpolcu` → `Hamburgo`.

## Highlights Across All 9 Folios

- **`f. 120v`:** Critique of tachygraphy (*"Citius fere Arabicam, Turcicam et Syriacam linguam legere et scribere didicero... pro arcana scriptura haberi posset"*).
- **`f. 147r` (unlisted):** 21 Oct. 1681 thanks + composing verse upon moving into his new study (*"novum museum habitare incepi"*).
- **`f. 147v` & `f. 148r`:** Both **1681 chronograms** verified (`M+D+C+L+X+X+X+I = 1681`); `f. 148r` mentions letters from `Zellefeld` (`Xarraſart`) and ends *"Ah Mors / Mars depascens, faLX atroX, eXeat orIs!"*.
- **`f. 154r`–`f. 154v`:** Christmas 1681 thanks for six shirts from the Hanisius bequest + 29 Dec. 1681 blessing (*unlisted*).
- **`f. 158v`:** Salary complaint (*"Primum Quartale plenum recusat dare... ne literas quidem, mihi quae mittuntur redimere possum"*).
- **`f. 163v`–`f. 164r`:** Both interlinear Latin witnesses (28 Feb. 1682; `f. 164r` *unlisted* + clear Latin 1682 chronogram directly below), confirming `K → Q/C`, `g → c`, `ſ → f`, `z → x`, and noting `7844` verbatim.

## Verification & Reproducibility

Run `python replay_ritthaler1681.py` (Python stdlib, MIT License) to verify the involution symmetry, replay all 39 segments in `ritthaler1681_folios.tsv`, confirm both `1681` chronograms and the clear Latin `1682` chronogram, and validate the 128-folio sweep in `ritthaler1681_sweep.tsv`.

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
