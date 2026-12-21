# Sortie 27A — *Fondo CDLIV* Double Archival Break (`Scherer 1905` + `Hacienda 1893–1895`)

**Date:** `2026-12-21`  
**Verdicts:**
1. **`Cat #10827` (`CDLIV.2a.1905.9.44` p. 3, Limantour/`Ring` → Hugo Scherer Jr., Paris, Oct 1905):** **`FULL_BREAK` (`14/14 = 100.0%` coded occurrences)** via TWO contemporary witnesses uncovered in `CDLIV.2a.1906.8.150` (p. 1 typed `Translation of Telegrams`, Oct 30, 1905; p. 2 original Spanish pencil draft signed `Ring`).
2. **`Cat #10826` (`CDLIV.2a.1905.9.44` pp. 1–2, Limantour/`Ring` → Hugo Scherer Jr., Marienbad, summer 1905):** **`PARTIAL_BREAK` (`5/14` coded occurrences via `CDLIV.2a.1906.8.149` / `cat. 232610` + `3` clear German/Spanish banking terms)**.
3. **Private 1905 Codebook Reconstructed (`clave_scherer_1905.tsv`):** **`42` unique code–meaning pairs** (`30` from `1906.8.149` pp. 1–3 + `12` new from `1906.8.150` p. 1; `1` shared `alma = Mexican Government / Gobierno Mexicano`).
4. **Cluster A1 — *Copiadores* Hacienda Spanish (`Cat #10820, #10823, #10824, #10825`, Aug 1893 & Nov 1895):** **`ARCHIVAL_CONTINUITY_PARTIAL_BREAK`** — **`7` exact occurrences (`6` unique exact types / `52` tested) + `5` strict stems** against `clave_hacienda_1899_1900.tsv` ∪ `targets/nunez1899/` (`225` combined entries; **`p_10k = 1.088e-03`, `p_50k = 1.416e-07`**), proving **8-year continuous use (`1893 → 1895 → 1899 → 1900`)**.
5. **Cluster A2 (*Caslob*, `#10821–#10822`) & A3 (*Borthwick*, `#10828–#10829`):** Honest negative commercial-codebook check (`ABC 4th Ed. 1881`, `ABC 5th Ed. 1901`, `WU 1901` — lexical overlap only; raw definitions fail grammar/context → private bank code over ABC/WU wordlists).

---

## 1. Gate-1 Live `gh api` Novelty (`16` Space-Encoded Queries)

- **15 / 16 queries returned `0` raw hits (`0` exact):** `10826`, `10827`, `CDLIV.2a.1905.9.44`, `CDLIV.2a.1906.8.149`, `CDLIV.2a.1906.8.150`, `232610`, `KOPFPUTZ`, `Zobelmaus`, `Volksspiel`, `Acclamiez`, `10820`, `10823`, `10824`, `10825`, `tornaguia`.
- **`abrego`:** `1` raw hit (`#2942`, our own Camacho 1900 break — confirms continuity!).
- **Status:** `CLEAN_UNPUBLISHED` on all targets (`#10826–#10827`, `#10820`, `#10823–#10825`, and both `1906.8.149/150` decode leaves).

---

## 2. Target 1 — Hugo Scherer Jr. 1905 (`Cat #10826–#10827`)

- **Verification Plate:** `renders/scherer1905_verification_plate.png` (`1960×1420`, local QA only — zero images embedded in public issue draft).
- **`Cat #10827` (`FULL_BREAK`, `14/14` coded occurrences + clear text):**
  - Verbatim cipher (`CDLIV.2a.1905.9.44` p. 3, `SCHERER, Hotel Mercedes, PARIS.`, signed `Ring.`):
    > `ACCLAMIEZ SPULRAD IF TREIBSTOCK POUR PARLERS BETWEEN GROUPE VOLKSSPIEL AND ZOBELMAUS SOBRE FUSION RAILROADS BECAUSE SPALTUNGEN THAT ZOBELMAUS OCULTANDOME SOMETHING STOP STEINBLUME [caret: SINGLENESS] VERY FOMENTAR IRRIGACION ENTERPRISES AS ALMA UMSTIMMUNG TO TARAMBANA THEM AND WILL SPELBOEK SUBVENTION RIBON LEFT PETIOLARY KIND REGARDS.`
  - Contemporary typed decode (`CDLIV.2a.1906.8.150` p. 1, *México, October 30th. 1905*) matches **all 14 coded occurrences**, including caret insertion **`SINGLENESS = convenient`**, repeated **`ZOBELMAUS = Speyer and Co.`**, and shared **`ALMA = Gobierno Mexicano`**, while preserving three clerk typos on the typed sheet (`Spultad → SPULRAD`, `Steimblume → STEINBLUME`, `Taranbana → TARAMBANA`).
  - Contemporary handwritten Spanish pencil draft (`CDLIV.2a.1906.8.150` p. 2, signed `Ring.`):
    > *"Recibí su carta 15 de Octubre. Ruégole procure informarse si hay pour parlers entre grupo del Ferrocarril Central y Speyer sobre fusion ferrocarriles porque temo Sepeyer me esté ocultando algo. stop. Conviene fomentar empresas sobre irrigacion porque Gobierno está resuelto protegerlas y subvencionarlas. Ribon salió hace cuatro dias. Saludos afectuosos. Ring."*
- **`Cat #10826` (`PARTIAL_BREAK`, `5/14` coded occurrences + `3` clear DE/ES banking terms):**
  - Matched via `CDLIV.2a.1906.8.149` p. 2 (`key_232610`): **`ALMA = Mexican Government`**, **`KOPFPUTZ = Mexican Dollars`** (2×), **`KNEADING ~ kneaded = silver`** (2×).
  - Clear technical German/Spanish banking terms: **`PRAEGUNGSZWECKE`** (*minting purposes*), **`COSTO AFINACION`** (*refining cost*), **`MISCHUNGSZUSATZ`** (*alloying additive*).
  - Neighbor `CDLIV.2a.1905.9.43` (22 July 1905) provides exact historical context: Limantour invites Hugo Scherer Jr. to discuss *"compra-venta de barras de plata"* (silver bars) during Mexico's 1905 Monetary Reform.
  - `9` remaining Berne-vocabulary words retained honestly as `open`: `terrontera, staalboek, stutzbart, spraak, sitzgeld, trucidando, spottname, osteocolla, subumbonal`.
- **Codebook identification:** `clave_scherer_1905.tsv` (`42` unique pairs) repurposes **Berne 1894 Official Vocabulary** words (overlapping both *Western Union 1901* and *ABC 5th Ed. 1901* wordlists) into a custom private bilingual banking code. Note the adjacent pair `treibjagd = there` (`1906.8.149`) vs `Treibstock = there are` (`1906.8.150`).

---

## 3. Target 2 — Cluster A1 Hacienda *Copiadores* (`Cat #10820, #10823, #10824, #10825`)

- **Verification Plate:** `renders/copiadores1893_a1_verification_plate.png` (`1960×1260`, local QA only).
- **Combined reference key (`225` unique entries):** `clave_hacienda_1899_1900.tsv` (`#2942`, `185` entries) ∪ `targets/nunez1899/{key_frozen.tsv, key.tsv}` (`130` entries).
- **Exact matches (`7` occ / `6` unique types):**
  - `#10820` (11 Aug 1893): `abrego = Ud.` (**2×**, `nunez1899` `9930`)
  - `#10823` (14 Aug 1893): `desvario = conducto` (`9922`), `consulto = asunto` (`9929`), `impulsar = hacer` (`clave_hacienda` `10763`)
  - `#10824` (15 Aug 1893): **`tornaguia = situacion`** (`nunez1899/key.tsv` `9928`!)
  - `#10825` (19 Nov 1895): `baba = a` (`9930`)
- **Strict inflectional stems (`5` occ):** `imprima ~ imprimen = hable` (`#10820`), `imprimale ~ imprimen = háblele` (`#10823`), `divaga ~ divagaria = conviene` (`#10823`), `emaneme ~ emanarle = dígame` (`#10823`), `cocen ~ cocer = aluden` (`#10823`).
- **Statistical check:** `6/52` unique non-clear types vs `225` combined keys → **`p_10k = 1.088e-03`, `p_50k = 1.416e-07`**.
- **Negative commercial-codebook check (`A2` *Caslob* `#10821–#10822`, `A3` *Borthwick* `#10828–#10829`):** Tested against `ABC` 4th Ed. (1881, `abcuniversalco00clau`) and `ABC` 5th Ed. (1901, `abcuniversalcom02thuegoog`). Raw commercial definitions fail English grammar in context (`jaspear="If you will not join"`, `anthem="Shall I (we) submit the matter to arbitration"`, `aloud="I (we) will allow you"`, `sibilant="I (we) sent it (them) on board and were refused"`, `quandary="Quality cannot be guaranteed"`), ruling out raw commercial ABC.

---

## 4. Deliverables & Deterministic Replay

- `clave_scherer_1905.tsv` (`42` unique pairs)
- `scherer1905_verified.json`
- `copiadores1893_verified.json`
- `hunt27a_breaks_results.json` (live Gate-1 log + SHA-256 manifest)
- `replay_hunt27a_scherer_and_a1.py` (MIT License, stdlib only, `REPLAY_OK: 0 errors`)
- `DRAFT_ISSUE_SCHERER1905.md` & `DRAFT_ISSUE_COPIADORES1893_A1.md` (MIT License, zero copyrighted images, zero internal labels)
- `verify_hunt27a.py` (exit `0`)

*Credit: Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (CEHM-Carso), open online viewer (`HTTP 200`, zero auth bypasses); Hacienda reference keys from `targets/nunez1899/` and `#2942` (`clave_hacienda_1899_1900.tsv`).*
