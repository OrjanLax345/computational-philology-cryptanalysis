# Limantour (`Ring`) ↔ Hugo Scherer Jr. 1905 (cat. #10826–#10827): full contemporary break of #10827 (`14/14`), partial read of #10826 (`5/14`), and 42-entry private codebook

**Status:**
- **Cat. #10827** (`CEHM-Carso, CDLIV.2a.1905.9.44` p. 3, Oct 1905): **`FULL_BREAK`** — **14/14 (`100.0%`)** coded occurrences matched by **two contemporary primary witnesses** recovered in `CDLIV.2a.1906.8.150` (p. 1 typed `Translation of Telegrams` dated *October 30th. 1905*; p. 2 handwritten Spanish pencil draft signed `Ring`).
- **Cat. #10826** (`CEHM-Carso, CDLIV.2a.1905.9.44` pp. 1–2, summer 1905): **decoded in part, not read** (`5/14` coded occurrences via `CDLIV.2a.1906.8.149` / cat. `232610`, plus `3` clear German/Spanish banking terms).
- **Reconstructed partial key (`clave_scherer_1905.tsv`):** **42 unique code–meaning pairs** (`30` from `1906.8.149` pp. 1–3 + `12` new from `1906.8.150` p. 1; `1` shared `alma = Mexican Government / Gobierno Mexicano`).

**License:** All transcripts, key tables, JSON data, and the standalone replay script accompanying this note are released under the **MIT License**. No CEHM-Carso images are attached or redistributed.  
**Credit:** Primary archive — Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), open online viewer.

---

## 1. Cat. #10827 (`CDLIV.2a.1905.9.44` p. 3) — Full Contemporary Decode (`14/14`)

- **Recipient:** `SCHERER, Hotel Mercedes, PARIS.` | **Signed:** `Ring.` (Limantour's alias)
- **Ciphertext (verbatim):**
  > `ACCLAMIEZ SPULRAD IF TREIBSTOCK POUR PARLERS BETWEEN GROUPE VOLKSSPIEL AND ZOBELMAUS SOBRE FUSION RAILROADS BECAUSE SPALTUNGEN THAT ZOBELMAUS OCULTANDOME SOMETHING STOP STEINBLUME [caret: SINGLENESS] VERY FOMENTAR IRRIGACION ENTERPRISES AS ALMA UMSTIMMUNG TO TARAMBANA THEM AND WILL SPELBOEK SUBVENTION RIBON LEFT PETIOLARY KIND REGARDS.`
- **Original Spanish pencil draft (`CDLIV.2a.1906.8.150` p. 2, signed `Ring.`):**
  > *"Recibí su carta 15 de Octubre. Ruégole procure informarse si hay pour parlers entre grupo del Ferrocarril Central y Speyer sobre fusion ferrocarriles porque temo Sepeyer [sic] me esté ocultando algo. stop. Conviene fomentar empresas sobre irrigacion porque Gobierno está resuelto protegerlas y subvencionarlas. Ribon salió hace cuatro dias. Saludos afectuosos. Ring."*

| # | Codeword (`#10827`) | Translation (`1906.8.150` p. 1) | Note |
|---:|---|---|---|
| 1 | `ACCLAMIEZ` | `Refer to your letter of the 15th.` | exact |
| 2 | `SPULRAD` | `can you inform us` | clerk typed `Spultad` |
| 3 | `TREIBSTOCK` | `there are` | adjacent to `treibjagd = there` (`1906.8.149`) |
| 4 | `VOLKSSPIEL` | `Mexican Central` | exact |
| 5 | `ZOBELMAUS` | `Speyer and Co.` | exact (1st occ) |
| 6 | `SPALTUNGEN` | `fear` | exact |
| 7 | `ZOBELMAUS` | `Speyer & Co.` | exact (2nd occ) |
| 8 | `STEINBLUME` | `it is` | clerk typed `Steimblume` |
| 9 | `SINGLENESS` | `convenient` | caret insertion on `#10827` |
| 10 | `ALMA` | `Gobierno Mexicano` | also `Mexican Government` in `1906.8.149` p. 2, p. 3 |
| 11 | `UMSTIMMUNG` | `are willing` | exact |
| 12 | `TARAMBANA` | `protect` | clerk typed `Taranbana` |
| 13 | `SPELBOEK` | `give` | exact |
| 14 | `PETIOLARY` | `October 27th.` | exact |

---

## 2. Cat. #10826 (`CDLIV.2a.1905.9.44` pp. 1–2) — Partial Read (`5/14` Coded + `3` Clear DE/ES Terms)

- **Recipient:** `SCHERER, SCHLOSS WINDSOR, MARIENBAD.`
- **Ciphertext (verbatim):**
  > `TERRONTERA [del] RING STAALBOEK IF RUSSIAN GOVERNMENT STUTZBART KNEADING FOR PRAEGUNGSZWECKE AND SPRAAK SO SITZGELD NOT BETTER TRUCIDANDO KOPFPUTZ SO SAVING COSTO AFINACION AND CONSEQUENTLY ALLOWING ALMA AND RUSSIAN GOVERNMENT TO DIVIDE ECONOMIES WHICH WOULD RESULT BY AVOIDING ABOVE FEES SPOTTNAME IS AS RUSSIAN DOLLARS OSTEOCOLLA FINE KOPFPUTZ 902 FINE ONLY SMELTING IS NEEDED RUSSIA SAVING MISCHUNGSZUSATZ AND REFINING BY BUYING KOPFPUTZ INSTEAD KNEADING. SUBUMBONAL.`
- **Matched from `CDLIV.2a.1906.8.149` p. 2 (cat. `232610`, Nov 27, 1905):**
  - **`ALMA`** = `Mexican Government` (exact)
  - **`KOPFPUTZ`** = `Mexican Dollars` (2× exact)
  - **`KNEADING`** ~ `kneaded` = `silver` (2× morphological `-ing`/`-ed` stem)
- **Clear German/Spanish technical banking terms:** `PRAEGUNGSZWECKE` (*minting purposes*), `COSTO AFINACION` (*refining cost*), `MISCHUNGSZUSATZ` (*alloying additive*).
- **Context:** Neighbor `CDLIV.2a.1905.9.43` (22 July 1905) confirms Limantour invited Hugo Scherer Jr. to discuss *"compra-venta de barras de plata"* (silver bars) during Mexico's 1905 Monetary Reform.
- **Open codewords (9):** `terrontera`, `staalboek`, `stutzbart`, `spraak`, `sitzgeld`, `trucidando`, `spottname`, `osteocolla` (likely fineness number, e.g. 900), `subumbonal`.

---

## 3. Codebook Structure

The `42` unique entries in `clave_scherer_1905.tsv` draw codewords from the **Berne 1894 Official Vocabulary** (overlapping *Western Union 1901* and *ABC 5th Ed. 1901* wordlists) repurposed into a custom private bilingual banking code (e.g., `parishes=25M`, `parladillo=35M`, `parleying=75M`, `paloteando=3M`, `paludinous=5-1/4M`, `pathetisme=20 years`, `pathognomy=50 years`, `raubstaat=4% p.a.`, `raubwolf=5% p.a.`, `vorbildung=5% Bonos Mex. I/IV serie`, `vorblasen=5% Bonos Mex. V serie`).

## 4. Source Image SHA-256 Hashes (Not Redistributed)

| Leaf | SHA-256 |
|---|---|
| `CDLIV.2a.1905.9.44` p. 1 (`#10826`) | `5e91ca675d225eec779c16c61dc8e12f9861fe2102e0a83f37cc0e07319b9679` |
| `CDLIV.2a.1905.9.44` p. 2 (`#10826`) | `7af2ebaf8f29ff05e41a839c3f84c9f3909bf505f84aad6bb7d201b0116fc57b` |
| `CDLIV.2a.1905.9.44` p. 3 (`#10827`) | `3c7b25c3381648cb4fddfc309b0a536c8d9f1452ed7799e727736f6535a74ecd` |
| `CDLIV.2a.1906.8.149` p. 1 (`232610`) | `1fa5f33c73fbc037565bea21b03fc8b701c45a850c7ed1c8f951f9580f4beb55` |
| `CDLIV.2a.1906.8.149` p. 2 (`232610`) | `0fd56a0a1d79d5b455a9f27d85b2aa91be8cb1b04bc202bb9165efed44ae7d9b` |
| `CDLIV.2a.1906.8.149` p. 3 (`232610`) | `a9deb2598e28209e6a2dc514a497d9561cd644311f7820dcc45111559d5b45f9` |
| `CDLIV.2a.1906.8.150` p. 1 (typed `Translation of Telegrams`, Oct 30, 1905) | `56ac8c845c9d9cf3aec0c6413591ce041aa1b090b83edd241146dc1c068f6e42` |
| `CDLIV.2a.1906.8.150` p. 2 (Limantour Spanish pencil draft signed `Ring`) | `789d374c9c3610150d2eb313ddad5a005ddc768f0d90fb26d87346ffaf1faa8b` |

Happy to contribute a small text/JSON/TSV-only PR under `targets/` (zero images, MIT License) if useful.
