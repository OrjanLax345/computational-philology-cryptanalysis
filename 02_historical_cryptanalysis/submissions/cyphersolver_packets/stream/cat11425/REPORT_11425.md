# Technical Report: CEHM-Carso `CDLIV.Copiadores.Ministro-I.3.Libro7.71` (Catalogue #11425)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), `CDLIV.Copiadores.Ministro-I.3.Libro7.71` (Ficha No. `250344`)
- **Date & Place:** `27 February 1894`, `Mexico`
- **Sender / Recipient:** José Y. Limantour → Luis Camacho (`Londres`)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (internal: `full_transcript_same_day_parallel_traffic_card`; `external_key_matched`, `archive_mirror_only`)
- **Codebook Identified:** Secretaría de Hacienda dual-tier Spanish/English word code (nunez1899 / clave_hacienda)

## 1. Executive Summary & Coverage

1. **Verdict Rationale (`TRAFFIC_CARD_ONLY`):** Only `1/14 (7.1%)` coded tokens (`dictador = con`) decodes verbatim via an already-linked external key (`targets/nunez1899/key_frozen.tsv` L32), with `0` new key entries claimed and `13/14` codewords strictly undecoded. This record is therefore filed honestly as **`TRAFFIC_CARD_ONLY`** (no `STAGED_ISSUE_*.md`).
2. **Full 25-Token Transcript (+15 Beyond Upstream Preview) & 4 FichaBasica Corrections:**
   - Upstream `docs/solve/11425.html` lists `#11425` as open, class B, *"not yet attempted by the project"*, and prints only a 10-word preview (*"Compito su resollar Sirvase mollar mi quejido agradecimiento a"*). Our blind high-resolution audit transcribes all **`25`** body tokens (`24` if line-end `enjulio-` + `el` is joined as `enjulioel`).
   - Fixes `4` CEHM FichaBasica `250344` errors: `querido` → **`quejido`**, `informas` → **`infamas`**, `Macional` → **`Nacional`**, `pulgasos` → **`pulgosos`**. Also notes FichaBasica states *"Texto al reverso del documento. Mensaje cifrado"*, whereas `.0002.jpg` returns HTTP 404 (single-sided press-copy).
3. **Same-Day Clear-English Archival Parallel (`Libro7.75` / CEHM `250348`):**
   - Our neighbor sweep of `Libro7.67–75` uncovered a **same-day (`Febrero 27/94`) clear-English cablegram from Limantour to `Caslob, Londres`**: **`"Diario Oficial denied two days ago"`**.
   - This directly parallels `#11425`'s second sentence **`"Diario Oficial olvidó enjulio- el ..."`**. Remarkably, **`olvidó`** lies in Tier-1 alphabetical bracket **`[oda = mucho, opio = no]`** — the exact alphabetical slot of Spanish **`negó`** (*"denied"*). Following our strict discipline, `olvidó` is retained as **`OPEN_PARALLEL_CANDIDATE` (`UNDECODED`)** and is NOT counted in strict coverage.
4. **Exact Key Reuse (`dictador = con`):**
   - Exact row in `targets/nunez1899/key_frozen.tsv` **L32** (`dictador\tcon\t9929`) and `clave_hacienda_1899_1900.tsv` **L52**.
   - Notice `dictador` precedes `infamas` (`"con [infamas]"`). Combined `Libro7` triptych (`#11423` 23 Feb, `#11424` 26 Feb, `#11425` 27 Feb 1894) shows uninterrupted dual-tier Hacienda code use in late February 1894 (`1893-08 (Libro 2) -> 1894-02-23 (#11423) -> 1894-02-26 (#11424) -> 1894-02-27 (#11425, Libro 7) -> 1895-11 (Libro 5) -> 1899-08 (nunez1899) -> 1900-12 (Camacho 1900)`).

| Metric | Value |
|---|---:|
| Total body tokens (`enjulio-` + `el` separate) | 25 (`24` if joined as `enjulioel`) |
| Clear Spanish tokens | 11 |
| Exact decoded codeword tokens | 1/14 (7.1%) (`dictador = con`) |
| Open undecoded codewords | 13/14 |
| Strict read body tokens | 12/25 (48.0%) |
| FichaBasica `250344` errors corrected | 4 (`querido→quejido`, `informas→infamas`, `Macional→Nacional`, `pulgasos→pulgosos`) |
| Binomial `P(≥1 hit in 14 | K=90, N=10k / 50k)` | `0.11889` / `0.02491` |

## 2. Verbatim Pixel Transcription

Header (faint oval stamp upper left: `MINISTERIO DE HACIENDA / 27 FEBR 94 / MEXICO / SECRETARIA PARTICULAR`; folio `71` stamped upper left):
```text
Cablegrama.
Mexico Febrero 27/94
Camacho.
Londres
```

Body (25 tokens, 5 lines):
```text
Compito su resollar. Sírvase
mollar mi quejido agradecimiento á Reuter
          Diario Oficial olvidó enjulio-
el descendant vina solidaridad dictador
infamas emir Nacional y pistas pulgosos.
```

Signature: `Limantour` *(single-sided press-copy; `.0002.jpg` returns HTTP 404)*.

## 3. Strict Programmatic Decode vs. Same-Day Parallel Note

**Strict programmatic decode** (clear Spanish + attested `dictador = con` only; zero guesses):

> [Compito: UNDECODED] su [resollar: UNDECODED]. Sírvase [mollar: UNDECODED] mi [quejido: UNDECODED] agradecimiento á Reuter Diario Oficial [olvidó: UNDECODED] [enjulio-: UNDECODED] el [descendant: UNDECODED] [vina: UNDECODED] [solidaridad: UNDECODED] con [infamas: UNDECODED] [emir: UNDECODED] Nacional y [pistas: UNDECODED] [pulgosos: UNDECODED].

**Same-day parallel (`CDLIV.Copiadores.Ministro-I.3.Libro7.75`, CEHM `250348`, `Caslob, Londres`, `Febrero 27/94`):**
```text
Caslob
Londres
Diario Oficial denied two days ago
Limantour
Febrero 27/94
```
- `olvidó` bracketed in `[oda = mucho, opio = no]` aligns structurally with Spanish **`negó`** (*"denied"*); `descendant` is a Tier-2 English word (present in WU 1901, ABC 4th Ed. 1881, Slater 1888) or Tier-1 slot `[como, competencia]`. Neither is counted as decoded.

## 4. Complete 25-Token Table

| # | Line | Raw Ink | Canonical | Kind | Strict Reading |
|---:|---|---|---|---|---|
| 1 | L1 | `Compito` | `Compito` | `codeword_open` | [Compito: UNDECODED] |
| 2 | L1 | `su` | `su` | `clear_spanish` | su |
| 3 | L1 | `resollar.` | `resollar` | `codeword_open` | [resollar: UNDECODED] |
| 4 | L1 | `Sírvase` | `Sírvase` | `clear_spanish` | Sírvase |
| 5 | L2 | `mollar` | `mollar` | `codeword_open` | [mollar: UNDECODED] |
| 6 | L2 | `mi` | `mi` | `clear_spanish` | mi |
| 7 | L2 | `quejido` | `quejido` | `codeword_open` | [quejido: UNDECODED] |
| 8 | L2 | `agradecimiento` | `agradecimiento` | `clear_spanish` | agradecimiento |
| 9 | L2 | `á` | `á` | `clear_spanish` | á |
| 10 | L2 | `Reuter` | `Reuter` | `clear_spanish` | Reuter |
| 11 | L3 | `Diario` | `Diario` | `clear_spanish` | Diario |
| 12 | L3 | `Oficial` | `Oficial` | `clear_spanish` | Oficial |
| 13 | L3 | `olvidó` | `olvidó` | `codeword_open` | [olvidó: UNDECODED] |
| 14 | L3 | `enjulio-` | `enjulio` | `codeword_open` | [enjulio-: UNDECODED] |
| 15 | L4 | `el` | `el` | `clear_spanish` | el |
| 16 | L4 | `descendant` | `descendant` | `codeword_open` | [descendant: UNDECODED] |
| 17 | L4 | `vina` | `vina` | `codeword_open` | [vina: UNDECODED] |
| 18 | L4 | `solidaridad` | `solidaridad` | `codeword_open` | [solidaridad: UNDECODED] |
| 19 | L4 | `dictador` | `dictador` | `codeword_decoded` | con |
| 20 | L5 | `infamas` | `infamas` | `codeword_open` | [infamas: UNDECODED] |
| 21 | L5 | `emir` | `emir` | `codeword_open` | [emir: UNDECODED] |
| 22 | L5 | `Nacional` | `Nacional` | `clear_spanish` | Nacional |
| 23 | L5 | `y` | `y` | `clear_spanish` | y |
| 24 | L5 | `pistas` | `pistas` | `codeword_open` | [pistas: UNDECODED] |
| 25 | L5 | `pulgosos.` | `pulgosos` | `codeword_open` | [pulgosos: UNDECODED] |

## 5. Tier-1 Alphabetical Bracket Table (`14` Coded Tokens)

Full machine-readable table: `codebook_brackets_11425.tsv` (`0` meta/zero-occurrence rows).

| Codeword | Status | Strict Gloss | Tier-1 Lower Anchor | Tier-1 Upper Anchor | Witness |
|---|---|---|---|---|---|
| `Compito` | `OPEN_UNDECODED` | UNDECODED | `columna` = *ano* | `confio` = *arreglo* | none |
| `resollar` | `OPEN_UNDECODED` | UNDECODED | `repizco` = *primero* | `resonante` = *proceso* | none |
| `mollar` | `OPEN_UNDECODED` | UNDECODED | `mete` = *llama* | `morillo` = *mas* | none |
| `quejido` | `OPEN_UNDECODED` | UNDECODED | `punal` = *pero* | `raton` = *plazo* | none |
| `olvidó` | `OPEN_PARALLEL_CANDIDATE` | UNDECODED | `oda` = *mucho* | `opio` = *no* | Libro7.75 (250348, same-day Caslob parallel: 'Diario Oficial denied two days ago') |
| `enjulio` | `OPEN_UNDECODED` | UNDECODED | `emulsiones` = *depositos* | `enojan` = *desean* | none |
| `descendant` | `OPEN_UNDECODED` | UNDECODED | `desalado` = *como* | `desgracia` = *competencia* | none |
| `vina` | `OPEN_UNDECODED` | UNDECODED | `villanos` = *Titulos* | `virar` = *tomar* | none |
| `solidaridad` | `OPEN_UNDECODED` | UNDECODED | `sigile` = *reduzca* | `sonsacado` = *remitido* | none |
| `dictador` | `DECODED_EXACT` | con | `desvario` = *conducto* | `digirian` = *consideraban* | targets/nunez1899/key_frozen.tsv L32 (9929); clave_hacienda_1899_1900.tsv L52 |
| `infamas` | `OPEN_UNDECODED` | UNDECODED | `indice` = *Hoy* | `insuden` = *importen* | none |
| `emir` | `OPEN_UNDECODED` | UNDECODED | `embojo` = *definitivo* | `emulsion` = *deposito* | none |
| `pistas` | `OPEN_UNDECODED` | UNDECODED | `pisar` = *otorgar* | `pizquen` = *pacten* | none |
| `pulgosos` | `OPEN_UNDECODED` | UNDECODED | `presta` = *pide* | `punal` = *pero* | none |

## 6. Commercial Codebook Screening (Negative Check)

| Source | Exact Hits (of 14) | Matched Tokens | Verdict |
|---|---:|---|---|
| `WesternUnionTelegraphicCode (1901)` | 1 | `descendant` | `NEGATIVE` |
| `ABC 4th Ed. (1881, abcuniversalco00clau)` | 1 | `descendant` | `NEGATIVE` |
| `Slater (1888, telegraphiccodet00slatuoft)` | 1 | `descendant` | `NEGATIVE` |
| `ABC 5th Ed. (1901, abcuniversalcom00clau)` | 0 | — | `NEGATIVE` |
| `Lieber's (1896, liebers01)` | 0 | — | `NEGATIVE` |

## 7. Archival Neighbor Sweep & Source Scans SHA-256 (NOT Redistributed)

- Probed `CDLIV.Copiadores.Ministro-I.3.Libro7` folios `67–75` (all HTTP 200) and FichaBasica records `250340–250348`, uncovering same-day English parallel `Libro7.75` (`250348`).
- Raw scans are strictly excluded from this repository and referenced solely by archival shelfmark and SHA-256 digest:

| File | Shelfmark | Bytes | SHA-256 | Role |
|---|---|---:|---|---|
| `CDLIV.Copiadores.Ministro-I.3.Libro7.71.0001.jpg` | `CDLIV.Copiadores.Ministro-I.3.Libro7.71` | 2163710 | `687983e9b8226f6cc73f379084ca446f360f89260bacce6dd0086a55d94d404e` | Primary press-copy cablegram leaf |
| `Libro7.75.0001.jpg` | `CDLIV.Copiadores.Ministro-I.3.Libro7.75` | 2000448 | `ab6ab1f35ece282f425cc896b9bd2a1f19dddb88fc4f45d66416cd3ba6ab205c` | Same-day clear-English parallel (`Caslob, Londres`) |

## 8. Reproducibility

- `python -B replay_11425.py` (read-only by default; stdlib only; `EXIT 0`)
- `python -B verify_11425.py` (standalone verifier with `STATIC_WHITELIST` fallback; `EXIT 0`)
