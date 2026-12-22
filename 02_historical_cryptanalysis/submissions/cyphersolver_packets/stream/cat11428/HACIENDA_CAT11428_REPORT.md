# CDLIV Libro 4 (27 August 1895): Limantour to Luis Camacho (`#11428`) — Full Transcription & Traffic Card

**Verdict:** `TRAFFIC_CARD_ONLY` (external-key sub-partial match: `4/21` exact codewords incl. `1` provisional, `0` new key entries recovered; archive-only; MIT License)  
**Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), *Copiadores Ministro-II.2, Libro 4* (27 August 1895), record `254252`. Zero copyrighted scan images are redistributed; SHA-256 digests are listed inline below.  
**Prior Project References:** `docs/solve/11428.html` (previewed only the first 9 words: *"Segregue roncos transmision horambre monjiles pero entupo hacer pedido"*); `targets/nunez1899/key_frozen.tsv` (`90` entries), `targets/nunez1899/key.tsv` (`130` entries), and `clave_hacienda_1899_1900.tsv` (`225` combined unique entries).

## 1. Executive Summary

1. **Live Gate-1 Check (`dbourdeau/cyphersolver`):** Query `11428` returned **`0` hits** (`clean`).
2. **Full Pixel-Verified Transcription (`31` body tokens, `+22` newly transcribed words beyond `docs/solve/11428.html`):** Leaf `CDLIV.Copiadores.Ministro-II.2.Libro4.366.0001.jpg` is a clear single-sided wet-transfer press copy (`.0002.jpg` returned `HTTP 404`). Notice the dual-tier Hacienda design (`Headwork`, `Voiring` alongside Spanish codewords) and repeated terms (`monjiles` ×2, `segreg*` ×2).
3. **Strict Programmatic Matches (existing external keys only, zero new entries claimed):**
   - **`Lagotee = informe`** (`clave_hacienda_1899_1900.tsv`, `10761` *camacho1900-cross*, confirmed; L6).
   - **`tinglar = ser`** (`clave_hacienda_1899_1900.tsv`, `10763` *camacho1900-single*, confirmed; L7).
   - **`mostrenco = mayor`** (`targets/nunez1899/key_frozen.tsv`, `9929`, confirmed; L8 — consecutive phrase `tinglar mostrenco` = *"ser mayor"*!).
   - **`zedilla = [tres?]`** (`clave_hacienda_1899_1900.tsv`, `10759` *camacho1900-phrase*, provisional tag preserved verbatim; L8).
   - **Strict totals:** `10` clear Spanish + `4` exact key matches (`3` confirmed + `1` provisional) = **`14/31` (`45.2%`)** body tokens (`13/31` = **`41.9%`** excl. provisional); **`4/21` (`19.0%`)** code occurrences (`3/21` = **`14.3%`** confirmed only).
4. **Statistical Significance (exact binomial upper tail vs `225`-entry combined Hacienda key):**
   - `4/21` exact (incl. provisional `zedilla`): `p_10k = 1.129e-03`, `p_20k = 8.225e-05`, `p_50k = 2.308e-06`.
   - `3/21` confirmed exact only: `p_10k = 1.119e-02`, `p_20k = 1.627e-03`, `p_50k = 1.141e-04`.
5. **Separate Inflectional Stem Matches (NOT counted in strict exact totals):**
   - `Segregué` (L1) & `segregó` (L5) ~ `segregar = recibir` (`10763`), `segregado/segregadas` (`10761`), `segregarte` (`9930`).
   - `roncos` (L1) ~ `ronco = proyecto` (`9930`).
   - Conservative note: `transmisión`, `dictar`, and `vino` are kept open rather than counted as clear Spanish (note `dictar` is adjacent to `dictador=con`, `transmisión` to `transitos=sorteos`).
6. **Neighbor Sweep (`Libro4.362–365, 367, 369–370`; `368` HTTP 404):** All 7 accessible leaves are routine clear-Spanish correspondence (Aug 23–27, 1895). Zero additional cipher leaves or clear parallels found.

## 2. Verbatim Transcript & Strict Key-Table Alignment

**Header:** `Agosto 27.` | **Addressee:** `Camacho` / `Londres` | **Signature:** `Limantour`

```text
Segregué roncos transmisión
horambre monjiles pero entupo
hacer pedido recreo dictar vino
aquí. Headwork pruebas monjiles
Voiring y si segregó placa-
grabado. Lagotee maño si
impávido placas rebujara tinglar
mostrenco zedilla nitrosos
```

**Strict key-table alignment (clear + exact key only; open/stem tokens in `[brackets]`):**

1. [Segregué] [roncos] [transmisión]
2. [horambre] [monjiles] pero [entupo]
3. hacer pedido [recreo] [dictar] [vino]
4. aquí. [Headwork] pruebas [monjiles]
5. [Voiring] y si [segregó] placa-grabado.
6. **informe** [maño] si
7. [impávido] placas [rebujara] **ser**
8. **mayor** **[tres?]** [nitrosos]

## 3. Token-by-Token Table & Alphabetical Brackets (225-Entry Hacienda Key)

Full TSV: `cat11428_tokens.tsv`. Brackets are unverified alphabetical bounds from the 225-entry Hacienda codebook.

| # | Line | Token | Class | Strict Decode | Bracket Lo | Bracket Hi |
|---:|---:|---|---|---|---|---|
| 1 | L1 | `Segregué` | `open_codeword` | — | segregarte=recibir | sifon=reduccion |
| 2 | L1 | `roncos` | `open_codeword` | — | ronco=proyecto | sabio=que |
| 3 | L1 | `transmisión` | `open_codeword` | — | transitos=sorteos | turbamos=suprimimos |
| 4 | L2 | `horambre` | `open_codeword` | — | hilazas=fondos | huge distillery=Por correo del 13 de Octubre |
| 5 | L2 | `monjiles` | `open_codeword` | — | mete=llama | morillo=mas |
| 6 | L2 | `pero` | `clear_spanish` | pero | — | — |
| 7 | L2 | `entupo` | `open_codeword` | — | enojaria=Desearía | estorbos=dificultades |
| 8 | L3 | `hacer` | `clear_spanish` | hacer | — | — |
| 9 | L3 | `pedido` | `clear_spanish` | pedido | — | — |
| 10 | L3 | `recreo` | `open_codeword` | — | rebuko=Puedo | redigamo=posible |
| 11 | L3 | `dictar` | `open_codeword` | — | dictador=con | digirian=consideraban |
| 12 | L3 | `vino` | `open_codeword` | — | villanos=Titulos | virar=tomar |
| 13 | L4 | `aquí.` | `clear_spanish` | aquí | — | — |
| 14 | L4 | `Headwork` | `open_codeword` | — | hassh=3 1/2 por ciento | hechizo=final |
| 15 | L4 | `pruebas` | `clear_spanish` | pruebas | — | — |
| 16 | L4 | `monjiles` | `open_codeword` | — | mete=llama | morillo=mas |
| 17 | L5 | `Voiring` | `open_codeword` | — | virar=tomar | zanjarse=traspasarse |
| 18 | L5 | `y` | `clear_spanish` | y | — | — |
| 19 | L5 | `si` | `clear_spanish` | si | — | — |
| 20 | L5 | `segregó` | `open_codeword` | — | segregarte=recibir | sifon=reduccion |
| 21 | L5 | `placa-grabado.` | `clear_spanish` | placa-grabado | — | — |
| 22 | L6 | `Lagotee` | `exact_key_decode` | informe | — | — |
| 23 | L6 | `maño` | `open_codeword` | — | litiandose=interesandose | mason=Ley |
| 24 | L6 | `si` | `clear_spanish` | si | — | — |
| 25 | L7 | `impávido` | `open_codeword` | — | igualo=Gobierno | impida=guarda |
| 26 | L7 | `placas` | `clear_spanish` | placas | — | — |
| 27 | L7 | `rebujara` | `open_codeword` | — | rebajara=podria | rebuko=Puedo |
| 28 | L7 | `tinglar` | `exact_key_decode` | ser | — | — |
| 29 | L8 | `mostrenco` | `exact_key_decode` | mayor | — | — |
| 30 | L8 | `zedilla` | `exact_key_provisional` | [tres?] | — | — |
| 31 | L8 | `nitrosos` | `open_codeword` | — | ninos=millones | oasis=modo |

## 4. Source Image SHA-256 Digests (Not Redistributed)

| File | Shelfmark | Date | Role | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| `CDLIV.Copiadores.Ministro-II.2.Libro4.366.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.366` | 1895-08-27 | primary_cipher_letter | 2,002,727 | `1127488fcb52209b82f44a09abf2701572f197fb385ddb1e7e68e43e845c5e6b` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.362.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.362` | 1895-08-26 | clear_spanish_letter | 1,909,048 | `2492b37a2cff7e22384a1d3407ca3b03eb5c2f30c616aca4f437b79d068786bc` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.363.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.363` | 1895-08-26 | clear_spanish_letter | 1,871,961 | `c01afeaf0a14a42db1279d7093ed3cb27655bd4da06ef55b9142597afbf578f2` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.364.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.364` | 1895-08-26 | clear_spanish_letter | 1,940,602 | `644c2827da26fe5ef6d4db81192418235e043c29f72f7ecf376affc598283c22` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.365.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.365` | 1895-08-23 | clear_spanish_letter | 1,944,571 | `31ed95a61f5c316e3277406f7ba1bd6d68d66309f4ae4d1668c22c7ec877753c` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.367.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.367` | 1895-08-27 | clear_spanish_letter | 2,062,174 | `482b9a3d8e150059e78641b3669878fbaff87cbb4f933c07a3879ab33260fe04` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.369.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.369` | 1895-08-27 | clear_spanish_letter | 2,166,352 | `55b7a024de4da368e61c7de6fc824437a5e15363230f7809179b1b4ab7985b95` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.370.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.370` | 1895-08-27 | clear_spanish_letter | 2,039,997 | `21179f2681656c70f7cdd4d283280c02fe2ded77c3f2ecafb8b8a82b05a73b4b` |

## 5. Reproducibility

- `python -B replay_cat11428.py` (stdlib only, read-only by default; expects `REPLAY_OK: 0 errors`)
- `python -B verify_cat11428.py` (standalone mirror-safe verifier; expects `VERIFY_OK: 0 errors`)
