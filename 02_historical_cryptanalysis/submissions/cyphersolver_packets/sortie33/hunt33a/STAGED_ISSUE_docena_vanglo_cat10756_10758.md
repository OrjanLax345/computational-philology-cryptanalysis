# STAGED ISSUE — Catalogues #10756 (`FULL_BREAK`) & #10758 (`PARTIAL_BREAK`): Limantour / Docena `VANGLO` (`via Anglo`) Cable Code (1912–1913)

> **STAGED ARCHIVE-ONLY** — Do not file on upstream until existing open issues have been reviewed.

License: MIT (text, transcriptions, codebook TSV, and replay script). **No archival images are embedded or redistributed**; source scans are referenced by CEHM-Carso shelfmark and SHA-256 digest only.

## Summary

Scanning neighboring folders of CEHM-Carso `CDLIV.2a.1910.18` and `CDLIV.2a.1910.27` recovers the **complete contemporary typed decode of Catalogue `#10756`**, a **two-column contemporary key sheet**, **four additional decoded `VANGLO`/`ANGLO` cablegrams (1912–1913)**, and a **partial break of Catalogue `#10758`** — reconstructing **`102` unique codewords** (`17` multi-witness verified across 2–4 independent documents).

This codebook is **distinct** from the 1904–1908 Speyer & Co. private book (`targets/limantour1905/`): `0/103` exact hits against the combined Speyer vocabulary. It represents José Yves Limantour's **1912–1913 Paris exile correspondence** (`Justitia Paris`, signed `DOCENA` on `104p2` / `Docema` on `108p1` & `105p2` from Mexico City, routed `VANGLO` / `ANGLO` = *via Anglo*). Note the codebook's **`Z*` proper-name block** (`ZWAARD`, `ZWEILAUT`, `ZWEIMAL`, `ZIRIGANA`, `ZUWACHS`, `ZAROLHO`, `ZARPAN`, `ZILEAD`, `ZAMACO`, `ZINGHO`, `ZESKANT`, `ZOEKEND[E]`).

### 1. Catalogue `#10756` (`CDLIV.2a.1910.18.104 p2`, `18 Apr 1913`, `56` words) — **`FULL_BREAK`**
- **Exact contemporary typed decode located 3 folders away at `CDLIV.2a.1910.18.107 p1` (`Abril 18/913`).**
- Line-by-line match covers all 56 words: reports that the gold export duty (`oro Duty`) is unfavorable but necessary under the circumstances, urges measures allowing Banco Nacional de México and other banks to draw freely under Comisión Monetaria responsibility to restore public confidence and foreign-exchange capacity, and advises Ed. Noetzlin's group to work in accordance with Speyer Brothers' group on a new Mexican loan.

### 2. Catalogue `#10758` (`CDLIV.2a.1910.27.145 p1`, `Jueves Oct 1912`, `47` words) — **`PARTIAL_BREAK`**
- Applies the reconstructed codebook from `1910.27.147 p2` (`17 Oct 1912`), `1910.18.105 p2` (`22 Apr 1913`), and `#10756` (`18 Apr 1913`), decoding **`10` code tokens + `13` clear tokens (including `2x` clear French nickname `neveu` = *nephew* of Porfirio Díaz, i.e., Félix Díaz) = `23/47` tokens (48.9%)** and identifying every core named entity:
  - `WIPPLANK` (2x) = **`federal army`** (`1910.27.147 p2`)
  - `VLASBOER` / `VLASBOERIS` / `VLASBOR` (4x) = **`Veracruz`** (`1910.27.147 p2` noise variants `ULASBOER`, `VIASBOER`)
  - `NEVEU` (2x, **clear French**) = *nephew* [of Porfirio Díaz, i.e. Félix Díaz; paired in `1910.27.147 p2` with **`ZWEIMAL` = `P. D.` (Porfirio Díaz)** in the `Z*` proper-name block!]
  - `GLUTINAR` = **`has been`** (`1910.18.105 p2` inline gloss)
  - `MELLACEIL` = **`Government`** (stem of `#10756` `MELLACEIS = Government's`)
  - `RISOGNI` = **`public`** (`#10756` / `1910.18.107 p1`)
  - `TROWSERS` = **`warships`** (flagged `AMBIGUOUS_SPAN` — `1910.27.147 p2` reads *3 warships*, while `#10758` reads *slightest trowsers firing*).
- **Date note:** Catalogue lists `8 Oct 1912`, but the message opens `JUEVES` (Thursday) and the inverted Paris postmark shows `OCT 12` with `24`/hour `8` — **Thursday 24 Oct 1912**, matching federal troops' recapture of Veracruz from Félix Díaz (23 Oct 1912), seven days after `1910.27.147 p2` (17 Oct 1912) reported his seizure of the port!

## Codebook Reconstruction Counts (`clave_docena_vanglo_1912_1913.tsv`)

| Status | Count |
|---|---:|
| Total unique codewords | **102** |
| `MULTI_WITNESS_VERIFIED` (2x–4x across documents) | **17** |
| `CONTEMPORARY_KEY_SHEET` (`1910.18.108 p1`) | **6** |
| `SINGLE_WITNESS_EXACT` | **68** |
| `VARIANT_OF_VERIFIED` (`mellaceil`) | **1** |
| `AMBIGUOUS_SPAN` (conservatively flagged) | **8** |
| `UNDECODED_BLANK` (`netrist`, `zilead` underlined w/ blank gap on `149p3`) | **2** |
| Contradictions against live repository | **0** |

## Seven Processed Documents

| Record ID | Date | Status | Declared Words | Witnesses & Notes |
|---|---|---|---:|---|
| `CDLIV.2a.1910.18.104_cat10756` | 1913-04-18 | FULL_BREAK | 56 | Exact contemporary line-by-line typed decode found 3 folders away at CDLIV.2a.1910.18.107 p1 (Abril 18/913). 10-letter billing joins visible: VIERNESMY, PICAZATO, ORODUTY, PENANZALAW, ZWAARDAND, SILABAOF, MEETGELNEW, NADEGUDOTO. Clerk typos in 107p1: 'unfavoreble', 'thik', 'responsability', 'mantain', 'Montetaria'. |
| `CDLIV.2a.1910.18.108_keysheet` | 1913-04-19 | CONTEMPORARY_KEY_SHEET | 17 | Two-column contemporary typed decode table (cipher word left, plaintext right); handwritten 'Stop' insertion between Sigmoid and Moloquin. |
| `CDLIV.2a.1910.18.105p2` | 1913-04-22 | FULL_BREAK | 17 | Inline handwritten glosses directly on telegraph form: Noetzlin (ZWEILAUT), has been (GLUTINAR), representative (SIGMOID), 'it appear Noetzlin agrees with it' (GEREKEND ZWEILAUT GEHUELFEIT). Stamp reads Paris 22 AVR 13 (Tuesday). |
| `CDLIV.2a.1910.27.143p1` | 1912-10-08 | FULL_BREAK | 12 | Handwritten decode directly below cipher tape (Paris stamp 8 OCT 12). Note typo GSPENST (for Gespenst) and compound CECILIAFOR. |
| `CDLIV.2a.1910.27.147p2` | 1912-10-17 | FULL_BREAK | 23 | Handwritten decode on form (Paris stamp 17 OCT 12; Felix Diaz's Veracruz revolt). NEVEU is clear French ('nephew' of Porfirio Diaz = Felix Diaz); ZWEIMAL ('Z*' proper-name block) = 'P. D.' (Porfirio Diaz). Telegraph noise variants for VLASBOER: ULASBOER and VIASBOER. PROVES wipplank='federal army', vlasboer='Veracruz'! |
| `CDLIV.2a.1910.27.149p2` | 1912-10-21 | FULL_BREAK | 58 | Two-page handwritten decode (p3-p4). P. Macedo's departure date '24 Oct. 6 A.M.' confirms HYSSOPOS='24 October' (2x with 143p1!), INBEUREN='under the circumstances' (2x with #10756!), MELOFARO='Mexican Government' (2x with #10756!), TREFEDAD='trying to' (2x with #10756!). NETRIST (p2 L2) and ZILEAD (p2 L3, Z* proper-name block) are underlined and left as blank gaps on p3; GELHAS='to all'. Note literal 'L.' before 'London C. and Midland Bk' on p3 bottom line. |
| `CDLIV.2a.1910.27.145_cat10758` | 1912-10-24 | PARTIAL_BREAK | 47 | Partial decipherment using reconstructed ANGLO/DOCENA key from neighboring files (1910.18.104/105/107/108 & 1910.27.147/149). Reads 10 code tokens + 13 clear tokens (incl. 2x clear French nickname 'neveu' = nephew [of Porfirio Diaz, i.e. Felix Diaz]) = 23/47 tokens (48.9%), identifying the exact event: federal army recovery of Veracruz from Porfirio Diaz's nephew Felix Diaz (Oct 1912). Note TROWSERS='warships' vs 'slightest trowsers firing' flagged honestly as AMBIGUOUS_SPAN (could denote gunfire/warships). |

## Verification

- `replay_vanglo.py` (standalone MIT script): replays all 7 documents verbatim against `clave_docena_vanglo_1912_1913.tsv`, splits 10-letter billing joins explicitly, verifies TSV/JSON exact parity, verifies all 8 core key entities, and validates all 12 SHA-256 digests -> `REPLAY_OK: 0 errors`.
- Zero binary images embedded or redistributed.

## Source Image SHA-256 Table (12 CEHM-Carso Scans)

| CEHM Filename | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `CDLIV.2a.1910.18.104.0001.jpg` | 912,482 | `de9ca659f018b80976324eccd285315ec509d3eb29110141d3186a70d22beea5` | Cat #10756 envelope (Justitia Paris, 18 Apr 1913) |
| `CDLIV.2a.1910.18.104.0002.jpg` | 1,036,246 | `b68d7d2f35347cb2990c5a8b92029f4e07a76b6b3d6f81422e090d94ced45503` | Cat #10756 cipher telegram (PARIS MEXICO 163 56 VANGLO, 18 Apr 1913) |
| `CDLIV.2a.1910.18.107.0001.jpg` | 1,490,918 | `ad46063b5f48d9ff881e494b7b593c629d13b02c5ec3bacb9826d575d0ce8c81` | Contemporary line-by-line typed decode of #10756 (Abril 18/913) |
| `CDLIV.2a.1910.18.108.0001.jpg` | 1,515,213 | `f2d075c9b5a125d8e623f71f79c093f16c05dddc133717eb470521cd9ba28a84` | Contemporary 2-column key sheet (Docena. Mexico., Paris 19 Apr 1913, 17 entries) |
| `CDLIV.2a.1910.18.105.0002.jpg` | 1,024,656 | `678489ed569eb6227f0d0192ab450eb85e93275372c63ebc9d0afa25ad2edbce` | Cipher telegram (PARIS DE MEXICO 157 17 ANGLO, Apr 1913) + inline glosses (glutinar=has been) |
| `CDLIV.2a.1910.27.143.0001.jpg` | 976,590 | `754b0d7a3cf3f746cee042a5135d3526b895a86aaa944c7e8aeb6843b8a78a24` | Cipher telegram (PARIS MEXICO 127 12 ANGLO, Oct 1912) + handwritten decode |
| `CDLIV.2a.1910.27.145.0001.jpg` | 1,045,528 | `f3036f03404fada0442b1b2e9b79f247b7979852baace2b653e04077b74344c8` | Cat #10758 cipher telegram (PARIS MEXICO 195 47 VANGLO, Jueves Oct 1912) |
| `CDLIV.2a.1910.27.145.0002.jpg` | 847,871 | `42ac56fa3d28b810b9d9b87de86c806470bb3264b0a2691f14aef0c093d93541` | Cat #10758 envelope (Justitia Paris) |
| `CDLIV.2a.1910.27.147.0002.jpg` | 1,196,239 | `0683d6bbd8e295d1c47be67d41fce5dc30c3d7c7dd3833b9d4983fe6d0a9529a` | Cipher telegram (PARIS MEXICO 82 23 ANGLO, 17 Oct 1912) + handwritten decode (wipplank, vlasboer, neveu) |
| `CDLIV.2a.1910.27.149.0002.jpg` | 1,280,733 | `422016d72a196a36d3258fb58365ea048d1c068a3af748443f122b70dc4f388d` | Cipher telegram (PARIS MEXICO 224 59/58 VANGLO, Oct 1912) |
| `CDLIV.2a.1910.27.149.0003.jpg` | 744,949 | `a5b1e623ae97946e6ea6db1209c67a43181373b8ef495896c0c19995fea21b8e` | Handwritten decode of 1910.27.149 p1 |
| `CDLIV.2a.1910.27.149.0004.jpg` | 572,770 | `5c5cc2bed7b040cb65b291612e957e8d425b257235dc96fbbab549149f43cd26` | Handwritten decode of 1910.27.149 p2 |
