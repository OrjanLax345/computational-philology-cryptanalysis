# STAGED ISSUE — Catalogue #10758 (`FULL_BREAK`): Complete Contemporary Decode Recovered at `CDLIV.2a.1910.27.150` (+ `ANGLOVAL` `1910.27.136`, +25 Codewords)

> **STAGED ARCHIVE-ONLY** — Do not file on upstream until existing open issues have been reviewed.

**License:** All text, transcriptions, codebook TSV, JSON dataset, and the replay script are released under the **MIT License**. **Zero archival images are embedded or redistributed**; source scans are referenced by CEHM-Carso shelfmark and SHA-256 digest only.  
**Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), Sección 2a, `1910.27`.

## Summary

Sweeping neighboring folders of `CDLIV.2a.1910.27` recovered two major primary witnesses in José Yves Limantour's 1912–1913 Paris exile `VANGLO`/`ANGLOVAL` (*via Anglo*) cable channel:

1. **Catalogue `#10758` (`CDLIV.2a.1910.27.145.0001.jpg`) — Upgraded to `FULL_BREAK` (`45/45` space-separated tape tokens; `47` declared cable words):**
   - The **complete contemporary handwritten decode** sits five folders away at **`CDLIV.2a.1910.27.150.0001.jpg`**.
   - Adds **`21` new unique codewords** (total **`+25`** with `1910.27.136`), re-verifies **`6`** previously recovered `#10758` codewords (`mellaceil`, `wipplank`, `vlasboer`, `glutinar`, `risogni`, and divergent `trowsers`), and expands the reconstructed `VANGLO` codebook from **`102` → `127` unique codewords** with **`0` collisions** against all 9 other repository/project key tables (`scherer_1905`, `nunez1899` key & frozen, `clave_hacienda_1899_1900`, `limantour1905` key & frozen, `clave_speyer_1904_1907_1908`, `noetzlin1907/key_1908`, `bunkerhill1899`).
   - **Verified Date Correction:** The CEHM catalogue lists `8 Oct 1912`, and a clipped inverted stamp on `145.0001` initially suggested `24 Oct 1912`. The clear envelope postmark on **`CDLIV.2a.1910.27.145.0002.jpg`** reads **`PARIS 75 / R. LA PEROUSE, 8:35, [1]8 du 10 12`** (**Friday 18 October 1912**, matching the opening **`JUEVES` = Thursday 17 October 1912**!). This is independently corroborated by Hugo Scherer Jr.'s (*"Hugonior"*) cover letter at **`CDLIV.2a.1910.27.148.0001.jpg`** (`México, Octubre 18 de 1912`), reporting Félix Díaz's seizure of Veracruz and severed telegraph lines.
2. **`CDLIV.2a.1910.27.136.0001.jpg` (`Biarritz, 14 Sep 1912`, `MEXICO 169 9 = VIA ANGLOVAL`) — `FULL_BREAK` (`5/5` body tokens):**
   - Handwritten decode directly below the cipher tape adds **`4` new codewords** (`misellae`, `sicelia`, `tamuge`, `sitemos`), all conservatively flagged `NEW_AMBIGUOUS_SPAN` pending a second witness to verify clause split boundaries.

## 1. Catalogue `#10758` Verbatim Ciphertext & Complete Contemporary Decode

- **Header:** `PARIS MEXICO 195 47 VANGLO`
- **Sent / Received:** Thursday **17 October 1912** (`JUEVES`) → Paris **18 October 1912, 08:35** (`PARIS 75 / R. LA PEROUSE`)
- **Ciphertext (`1910.27.145.0001.jpg`, `45` space-separated tokens):**
  > `JUEVES MELLACEIL ONLY ADMITS ORTUEUD PULTIBUS WIPPLANK VLASBOERIS TURABULA NEVEU GENNADE WIPPLANK GLUTINAR STANIUM RECOVER VLASBOER WIRKUNG VLASBOER PERNOCHA TRIGGER ORTONA IMMORIOR VLASBOR ENTIRELY MERLOTTA NEVEU TURNAGRA SLIGHTEST TROWSERS FIRING STOP ENORMOUS NIVELABA RISOGNI PHYSIS IMMERSAO PELAMIDE GENNADE SIMILAR PELAMIDES MARSOUINED OTHER MEASAHAB REPNCERS MINIMANT`
- **Contemporary Handwritten Decode (`1910.27.150.0001.jpg`):**
  > *Govern. only admits part of federal army of Veracruz is with neveu and federal army has been sent recover V. C. telegraphic communications interrupted V. C. Notwithstanding up to the present moment it is certain V. C. entirely in the hands neveu without slightest war firing. Enormous excitement continues public opinion caused by movement and similar movements expected other places Will keep you informed*

### Key Linguistic & Verification Notes
- **Billing joins, typos & inflection:** `VLASBOERIS` = 10-letter billing join (`vlasboer` + clear `is`); `VLASBOR` = telegraph typo for `vlasboer`; `PELAMIDE` / `PELAMIDES` = base/plural pair (`movement` / `movements`); `MARSOUINED` = English `-ed` suffix on codebook root (`expected`); `GENNADE` occurs **2×** (`and`).
- **Conservative Divergence Flag (`TROWSERS`):** On `1910.27.147.0002.jpg` (`17 Oct 1912`), `ABERMALS TROWSERS` is glossed **`3 warships`**, whereas on `1910.27.150.0001.jpg`, `SLIGHTEST TROWSERS FIRING` is glossed **`slightest war firing.`**. It is therefore explicitly tagged **`MULTI_WITNESS_DIVERGENT`** (`war (150p1) / warships (147p2)`), not collapsed silently.
- **Span Boundaries:** Multi-word pairs without a second witness (`ortueud`/`pultibus` = `part of`, `repncers`/`minimant` = `Will keep you informed`, and all 4 codewords on `1910.27.136.0001.jpg`) are conservatively flagged `NEW_AMBIGUOUS_SPAN`.

## 2. `CDLIV.2a.1910.27.136` Verbatim Ciphertext & Decode

- **Header:** `MEXICO 169 9 = VIA ANGLOVAL` (`Biarritz, 14-9-12`)
- **Ciphertext (`5` body tokens):** `VENDREDI MISELLAE SICELIA TAMUGE SITEMOS`
- **Contemporary Handwritten Decode:** *Will follow instructions. Report was signed satisfactory to us.*

## 3. Reconstructed Addition Counts (`clave_docena_vanglo_sortie35a.tsv`)

| Category | Count |
|---|---:|
| Total rows in `clave_docena_vanglo_sortie35a.tsv` | **31** |
| New unique codewords (`21` from `#10758`/`150p1` + `4` from `136p1`) | **25** |
| — `NEW_MULTI_WITNESS_VERIFIED` (`gennade`, `pelamide`, `pelamides`) | 3 |
| — `NEW_SINGLE_WITNESS_EXACT` | 14 |
| — `NEW_AMBIGUOUS_SPAN` (`ortueud`, `pultibus`, `repncers`, `minimant`, + 4 from `136p1`) | 8 |
| Re-verified `#10758` codewords (`mellaceil` upgraded, `wipplank`, `vlasboer`, `glutinar`, `risogni`) | 5 |
| `MULTI_WITNESS_DIVERGENT` (`trowsers`: `war` / `warships`) | 1 |
| Combined `VANGLO` unique codeword union (`102 + 25`) | **127** |
| Collisions against 9 non-`VANGLO` project key TSVs | **0** |

## 4. Source Image SHA-256 Table (11 CEHM-Carso Scans, Not Redistributed)

| CEHM Filename | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `CDLIV.2a.1910.27.145.0001.jpg` | 1,045,528 | `f3036f03404fada0442b1b2e9b79f247b7979852baace2b653e04077b74344c8` | Cat #10758 cipher telegram (PARIS MEXICO 195 47 VANGLO, Jueves 17 Oct 1912) |
| `CDLIV.2a.1910.27.145.0002.jpg` | 847,871 | `42ac56fa3d28b810b9d9b87de86c806470bb3264b0a2691f14aef0c093d93541` | Cat #10758 envelope (PARIS 75 R. LA PEROUSE 8:35, 18 du 10 12) |
| `CDLIV.2a.1910.27.150.0001.jpg` | 703,900 | `719810b35c0b25fd5586973aa23d70fdce291a9fd369d9ad5fb3ac17583db9d4` | COMPLETE contemporary handwritten decode of Cat #10758 (45/45 tape tokens) |
| `CDLIV.2a.1910.27.136.0001.jpg` | 1,193,363 | `8e79a3e75e738cc7f9b16ca3d6a52a9a2a24487a272655205baacc5a33ac7a85` | Cipher telegram + handwritten decode (MEXICO 169 9 = VIA ANGLOVAL, Biarritz 14 Sep 1912) |
| `CDLIV.2a.1910.27.136.0002.jpg` | 1,061,753 | `4089ac905e07df60d1ea8ef8012826deb871d46a8de7a8700354298ddb91d006` | Envelope of 1910.27.136 (Biarritz 14-9-12) |
| `CDLIV.2a.1910.27.147.0002.jpg` | 1,196,239 | `0683d6bbd8e295d1c47be67d41fce5dc30c3d7c7dd3833b9d4983fe6d0a9529a` | 17 Oct 1912 cipher+decode confirming wipplank, vlasboer, and divergent trowsers='warships' |
| `CDLIV.2a.1910.27.148.0001.jpg` | 1,557,955 | `f5c8cba6dec7f65a4b619c159d45ed9b369f638cb0a6c8d516435168a06fd7f8` | Hugo Scherer Jr. ('Hugonior') letter of 18 Oct 1912 confirming Felix Diaz Veracruz revolt timeline |
| `CDLIV.2a.1910.27.151.0001.jpg` | 1,448,254 | `b515ecd9ea3f4ca81172f529595cc5b0f4bfc27bafd35d18a6516fa3344b7f06` | Clear English telegram 22 Oct 1912 (Limantour to Hugonior, Mexico) |
| `CDLIV.2a.1910.27.155.0001.jpg` | 853,667 | `476f41fc52a89f9e3571e7e77569d5ff8211a7012393b272019f02f687b6d33e` | Clear English typed decode/draft (Hugonior; E. M., M. M., Carlitos; no cipher sheet in folder) |
| `CDLIV.2a.1910.18.99.0002.jpg` | 1,033,674 | `0127efe6196f31827df88451e90ea0012fb06db2332162c5139afaeedee00f8e` | Negative control: clear Spanish cable (WESTUNION, 21 Feb 1913) |
| `CDLIV.2a.1910.18.118.0002.jpg` | 1,073,520 | `50293472a9a4ef480a26a0c0f16479adfc94e48b8168a6da300fd9722c652f2d` | Negative control: clear Spanish cable (ANGLO, 18 Jun 1914) |

## 5. Reproducibility

Run `python replay_vanglo_35a.py` (MIT, stdlib only; expects `REPLAY_OK: 0 errors`) or `python verify_hunt35a.py` (`VERIFY_OK: 0 errors`).
