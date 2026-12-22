# CDLIV Libro 2 (August 1893): Borthwick & Caslob London Cables — Codebook-Family Identification & Negative Decode Report

**Status:** `UNSOLVED_NEGATIVE_RESULT_WITH_CODEBOOK_FAMILY_ID` (archive-only; no plaintext break claimed)  
**License:** All transcripts, structured JSON, TSV matrix, and Python verification scripts are released under the **MIT License**.  
**Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), *Copiadores Ministro-I.1, Libro 2* (August 1893). Zero copyrighted scan images are redistributed; SHA-256 digests are recorded inline below.

## 1. Executive Summary

1. **Live Gate-1 Check (`dbourdeau/cyphersolver`):** All 7 queries (`Borthwick`, `Caslob`, `Libro2`, `10821`, `10822`, `10828`, `10829`) returned `total_count = 1`, pointing solely to Issue `#2976` (which logged only a negative raw check against ABC 4th/5th Ed. and Western Union 1901). Zero solution or extraction PRs exist.
2. **Primary Finding — `Caslob` (`#10821–#10822`) Wordlist Family Identified (`A.B.C. 4th Ed., 1880/1881`):**
   - Across **28 sources** (19 commercial telegraphic codebooks + 9 project key TSVs), **`abcuniversalco00clau`** (*A.B.C. Universal Commercial Electric Telegraphic Code*, 4th Ed., 1881, `28,946` unique 4–16 letter tokens) matches **`15/19` (`78.9%`)** rare codewords in `#10821–#10822`, including multilingual entries such as Spanish `jaspear` (`#07576`), botanical `alecost`, `swingingly`, `tithable` (`#14351`), `militated`, `sunlit` (`#13901`), `lacerating`, `paroxysm`, `lurid` (`#08275`), `aloud`, `anthem` (`#01048`), `adventurer`, `incursion`, `initiative`, and `offset`.
   - Combining **`abcuniversalco00clau` (1881)** with **`abcuniversalcom02thuegoog` (1880 4th Ed. reprint, IA metadata misdated 1901)** adds OCR-witnessed `Weepin^y` (`weepingly`), `TithabU` (`tithable`), and stem `Verminate` (`verminates`), giving **`16/19` exact (`17/19` incl. stem)** — leaving only `cendre` (French, 2x in `#10821`, also present in `targets/noetzlin1907/key_1908.tsv`) and `viceregent` outside ABC 4th Ed.
   - **Binomial significance (upper tail):**
     - `15/19` vs `WU_1901` hit rate (`2/19 = 0.105`, `172,290` unique tokens): **`p = 5.325e-12`**
     - `15/19` vs `McNeill_1895` / `AngloAm_1891` hit rate (`4/19 = 0.211`): **`p = 1.176e-07`**
     - `15/19` vs conservative `p0 = 0.250`: **`p = 1.243e-06`**
     - `17/19` (union incl. `verminate` stem) vs `p0 = 0.105`: **`p = 3.181e-15`**; vs `p0 = 0.250`: **`p = 5.810e-09`**
   - **Stark Edition Contrast:** `ABC 5th Ed. (1901)` (`98,825` unique tokens) matches only **`1/19` (`5.3%`)** because Clauson-Thue replaced the 4th-edition vocabulary in 1901.
   - **Why Still Unsolved:** Raw ABC 4th Ed. meanings fail English grammar in context (e.g., `jaspear` = *"If you will not join"* inside *"friendly jaspear between you and cendre"*). Small shifts (`K ∈ ±1..±10`), round banker shifts (`±50`, `±100`, `±500`, `±1000`, `±2000`, `+3000`, `+5000`), complements, and crib-derived cyclic deltas (`+7722`, `+6375`, `+4148`, `-2517`, `-6896`, `-6426`) tested on the cleanly OCR-parsed subset (`2,680–5,219` entries) yielded no consistent constant offset. This indicates either a **private/permuted codebook table over ABC 4th Ed. (1880/1881)**, a **superenciphered ABC 4th Ed. key**, or an undigitized derivative such as **Clauson-Thue's *A1 Code* (1888)** (not available full-text on Archive.org or HathiTrust).
3. **Secondary Finding — `Borthwick` (`#10828–#10829`) Uses a Distinct Unsolved Codebook:**
   - Maximum overlap across all 28 sources is only **`6/12` (`50.0%`)** (`AngloAm_1891`, `MoreingNeal_1893`, `McNeill_1895`), vs **`5/12`** in `WU_1901`, **`3/12`** in `ABC_4ed_1881`, and **`0/12`** across all 9 project key TSVs (`nunez1899`, `clave_hacienda_1899_1900`, `limantour1905`, `clave_scherer_1905`, `clave_speyer_1904_1907_1908`, `bunkerhill1899`, `noetzlin1907`).
   - Historical context: `#10828` uses the London Stock Exchange term `making up-price`, pointing to **Borthwick, Wark & Co.** (Bartholomew House / Copthall Court, London).
4. **Archival Neighbor Sweep (26 `Libro 2` Leaves, All HTTP 200):**
   - Swept `Libro2.320`, `338–341`, `344–348`, `369`, `416–419`, `421–425`, `427–432` (plus `.0002.jpg`/`.0003.jpg` verso checks for `342`, `343`, `420`, `426` — all HTTP 404, confirming single-sided tissue press-copies).
   - **`Libro2.320` (8 Aug 1893, Limantour → Camacho, London)** is a same-day clear-Spanish thematic parallel to **`#10829` (`Libro2.343`, 8 Aug 1893, Limantour → Borthwick, London)**: *"Rumores de que Gobierno ha resuelto pagar proximo cupon en plata o reduciendo redito son falsos. -- Puede publicar lo anterior si no teme inconvenientes."* This aligns structurally with `#10829`'s `Government ... twaddle [2x] concerning payment ... in historical or reduction sibilant ... twaddle ...` (structural parallel only — not a verified codebook table).
   - **`Libro2.369` (10 Aug 1893, Limantour → Agente financiero, London)** is the clear-Spanish follow-up instructing Camacho not to issue further denials.
   - **`Libro2.427` (`#10823`, 14 Aug 1893)** was confirmed intact on disk (same SHA-256 as Issue `#2976`).

## 2. Verbatim Pixel-Verified Transcripts

- **`#10828` (`CDLIV.Copiadores.Ministro-I.1.Libro2.342`, 8 Aug 1893, Borthwick, London, CEHM 248572):**  
  `Deliver next underverse patchwork hackney against payment making up-price a biedermann company. votaries.`
- **`#10829` (`CDLIV.Copiadores.Ministro-I.1.Libro2.343`, 8 Aug 1893, Borthwick, London, CEHM 248571):**  
  `Government lets reward twaddle concerning payment feasibly in historical or reduction sibilant believed here twaddle emanating from quandary unexplored patented hackney canhook.`
- **`#10821` (`CDLIV.Copiadores.Ministro-I.1.Libro2.420`, 12 Aug 1893, Caslob, London, CEHM 248629):**  
  `Henry adventurer cendre anthem to me a breach at most tithable militated may be sunlit diverse wardens notwithstanding would be incursion friendly jaspear between you and cendre were I previously alecost about probabilities constant accrue governments wardens transmitted by noetz lacerating.`
- **`#10822` (`CDLIV.Copiadores.Ministro-I.1.Libro2.426`, 14 Aug 1893, Caslob, London, CEHM 248636):**  
  `Alfred swingingly and will viceregent Constants verminates warn you offset am strongly solicited on all sides lurid aloud paroxysm sixes initiative Camacho weepingly confer with you.`

### Key Clear-Spanish Neighbor Parallels

- **`Libro2.320` (8 Aug 1893, Camacho, London, CEHM 248551):**  
  `Rumores de que Gobierno ha resuelto pagar proximo cupon en plata o reduciendo redito son falsos. -- Puede publicar lo anterior si no teme inconvenientes.`
- **`Libro2.369` (10 Aug 1893, Agente financiero de Mexico en Londres):**  
  `Limitese Ud. a publicar, que el Gobierno Mexicano en vista de tan diversos y fantasticos rumores que en estos dias han circulado sobre supuestas determinaciones suyas, concernientes al servicio de la Deuda nacional, no cree necesario, por ahora, desmentirlos ni hacer rectificacion alguna.`

## 3. Source-Codebook Overlap Summary (Top Commercial & All Editions)

Full 28-row matrix: see `codebook_matrix_28sources.tsv` and `limantour1893_verified.json`.

| Source ID | Year | Uniq 4–16 Tokens | Borthwick (`12` rare) | Caslob (`19` rare) |
|---|---:|---:|---:|---:|
| `ABC_4ed_1881` (`abcuniversalco00clau`) | 1881 | 28,946 | 3/12 | **15/19 (78.9%)** |
| `ABC_4ed_1880_02` (`abcuniversalcom02thuegoog`) | 1880 | 34,854 | 3/12 | **15/19 (incl. OCR; 13 exact)** |
| `ABC_2ed_1874` (`abcuniversalcom04thuegoog`) | 1874 | 22,893 | 2/12 | 9/19 |
| `ABC_3ed_1876` (`abcuniversalcom03thuegoog`) | 1876 | 23,211 | 3/12 | 7/19 |
| `Slater_1888` (`telegraphiccodet00slatuoft`) | 1888 | 24,623 | 4/12 | 10/19 (dictionary list) |
| `Moreing_1888` (`telegraphicminin00morerich`) | 1888 | 21,174 | 4/12 | 6/19 |
| `MoreingNeal_1893` (`newgeneralmining00morerich`) | 1893 | 42,285 | **6/12** | 6/19 |
| `AngloAm_1891` (`angloamericante00yorkgoog`) | 1891 | 32,082 | **6/12** | 4/19 |
| `McNeill_1895` (`mcneillscodearra00mcnerich`) | 1895 | 58,419 | **6/12** | 4/19 |
| `WU_1901` (`WesternUnionTelegraphicCode`) | 1901 | 172,290 | 5/12 | 2/19 |
| `Liebers_1896` (`liebers01`) | 1896 | 80,923 | 2/12 | 2/19 |
| `ABC_5ed_1901` (`abcuniversalcom00clau`) | 1901 | 98,825 | 3/12 | **1/19 (5.3%)** |
| All 9 project key TSVs (col-0 codewords only) | 1899–1908 | — | **0/12 each** | 0/19 (`Noetzlin1908`: 1/19, `cendre` only) |

*(Note on tokenization: the 19 commercial DjVu scans are scanned across full OCR text — which is conservative with respect to baseline `p0`, while all 15 `ABC_4ed_1881` + 2 `ABC_4ed_1880_02` Caslob hits were individually confirmed in the **Code Word column**. All 9 `project_key_tsv` files are parsed on **column 0 (codeword column) only**, excluding plaintext glosses and metadata; e.g., in `Noetzlin1908`, `cendre` is a col-0 codeword while `initiative` occurred only in a French plaintext gloss and is excluded.)*

## 4. Source Image SHA-256 Digests (Not Redistributed)

| File | Cat # | Shelfmark | Date | Bytes | SHA-256 |
|---|---:|---|---|---:|---|
| `c10828_p1.jpg` | 10828 | `CDLIV.Copiadores.Ministro-I.1.Libro2.342` | 1893-08-08 | 1,058,678 | `454b97345f8289ae7e69d0ea1e8bbadd733e3675e9ea69b753d2816407222dc8` |
| `c10829_p1.jpg` | 10829 | `CDLIV.Copiadores.Ministro-I.1.Libro2.343` | 1893-08-08 | 1,058,075 | `eb7faade778174202ed775da8c19d1532f0ec386bd66423a7bd7360aece6f3e6` |
| `c10821_p1.jpg` | 10821 | `CDLIV.Copiadores.Ministro-I.1.Libro2.420` | 1893-08-12 | 1,194,035 | `d365bc3101a8e362d49921cbac5c59bdd3ad2a79e08b26b8b1719f19170dca71` |
| `c10822_p1.jpg` | 10822 | `CDLIV.Copiadores.Ministro-I.1.Libro2.426` | 1893-08-14 | 1,191,515 | `4aa0afa9531557a98d29fd02ae8311987b15f4e69565ef1123788389c19c6ff4` |
| `libro2_320.jpg` | — | `CDLIV.Copiadores.Ministro-I.1.Libro2.320` | 1893-08-08 | 1,147,380 | `0e4e845b3a2305306c12dc5e884a2777d5f7cc5e182d935d50db9ec573abf5e6` |
| `libro2_369.jpg` | — | `CDLIV.Copiadores.Ministro-I.1.Libro2.369` | 1893-08-10 | 1,186,159 | `9bfa97abb818ffea5f0423911760f362caf746f6323102256ed624393c99d66f` |
| `libro2_427.jpg` | 10823 | `CDLIV.Copiadores.Ministro-I.1.Libro2.427` | 1893-08-14 | 1,071,309 | `813f87a7f1fdcab92289eb0f5292ef7df0e9338be78542c9e783b80543c3bbaf` |

## 5. Reproducibility

Run `python replay_limantour1893.py` (stdlib only; expects `REPLAY_OK: 0 errors`) or `python verify_hunt34a.py` (`VERIFY_OK: 0 errors`).

## 6. Recommended Next Archival Lead

Locate a full-text/physical copy of **W. Clauson-Thue, *The A1 Universal Commercial Electric Telegraphic Code* (1888, Eden Fisher & Co., London)** — e.g., Harvard Cabot Science Library `Eng 4348.88.3` — or a clean image-based OCR of *A.B.C. 4th Ed.* (1880/1881) to test full-table cyclic/additive superencipherment on `#10821–#10822`, and check Banamex/Paribas correspondence for Edouard Noetzlin's 1893 London relay (`Caslob`).
