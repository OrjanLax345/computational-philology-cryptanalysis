# CDLIV Libro 7 (6 March 1894): Limantour to Luis Camacho (`#11426`) — Full Transcription & Traffic Card

- **License:** MIT License (see `LICENSE`)
- **Attribution:** Analysis assisted by Google Gemini (via Google Antigravity)
- **Verdict:** `TRAFFIC_CARD_ONLY` (external-key sub-partial match: `3/9` unique codewords decoded verbatim from published Hacienda key, `0` new key entries claimed; archive-only)
- **Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), `CDLIV.Copiadores.Ministro-I.3.Libro7.168` (Ficha No. `250435`). Zero copyrighted scan images are redistributed; SHA-256 digests are recorded below.
- **Prior Project References:** `docs/solve/11426.html` (lists `#11426` as open, class B, *"not yet attempted by the project"*), `targets/nunez1899/key_frozen.tsv` (`90` entries, SHA-256 `0e2e0e2258cd0ddaf90d8f9566aec95502167782cc1d301954e12d8c26124740`), `targets/nunez1899/key.tsv` (`54` entries, SHA-256 `24c7cd984f0e3f034b0a8d96f9938ce5e06af4381e076068ba6261cdcb699996`), and `targets/nunez1899/camacho1900/clave_hacienda_1899_1900.tsv` (`185` entries, SHA-256 `d923ffcec97fab145650147f9e5efd525b1c3145d44622a60913868fae29863c`; `225` combined unique lowercase codewords).

## 1. Executive Summary

1. **Live Gate-1 Check (`dbourdeau/cyphersolver`):** Query `11426` returned **`0` hits** (`clean`).
2. **Full Pixel-Verified Transcription (`10` body tokens, single-page leaf):** Scan `CDLIV.Copiadores.Ministro-I.3.Libro7.168.0001.jpg` (`2302x3150`, `.0002.jpg` returns HTTP `404`) is a clear single-sided letterpress *copiador* copy dated `México, Marzo 6/94.` (faint mirrored `"6 Marzo"` at upper left is ink bleed-through from adjacent leaf `169`, confirmed via horizontal flip — no verso text).
3. **Two CEHM FichaBasica `250435` Transcription Corrections:**
   - `plano` → **`pleno`** (zoomed ink check shows looped `l` and curved `e`, confirmed as an exact match to `pleno = para` in `targets/nunez1899/key_frozen.tsv` L78).
   - `huespedes` → **`huespede`** (zoomed ink check shows terminal `e` followed by two dots `..`, no final `s`).
4. **Strict Programmatic Decode (`targets/nunez1899/key_frozen.tsv`, zero guesses):**
   - **`sabio = que`** (L1; `key_frozen.tsv` L84; attested in `9922,9929,9930`).
   - **`pleno = para`** (L1; `key_frozen.tsv` L78; attested in `9930`).
   - **`cultivo = cambio`** (L2; `key_frozen.tsv` L24; attested in `9922`).
   - **Strict totals:** `1` clear Spanish token (`se`) + `3` exact key-table decodes = **`4/10` (`40.0%`)** total body tokens; **`3/9` (`33.3%`)** coded tokens (`6/9` open undecoded).
   - **Partial reading (open tokens in brackets):** `que se [augura] para [malla] [rata] [emir] cambio [jefe] [huespede].`
5. **Statistical Significance (exact binomial upper tail for `>= 3/9` coded hits):**
   - Against `key_frozen.tsv` (`K = 90`): `p_10k = 5.880e-05`, `p_20k = 7.501e-06`, `p_50k = 4.859e-07`.
   - Against combined unique Hacienda key (`K = 225`): `p_10k = 8.642e-04`, `p_20k = 1.137e-04`, `p_50k = 7.501e-06`.
   - This firmly places `#11426` inside the **Secretaría de Hacienda dual-tier codebook (`nunez1899` / `camacho1900`)**.
6. **Cross-Target Recurrence (`emir`):** Open codeword **`emir`** (bracketed in `[embojo = definitivo, emulsion = deposito]`) also appears in `#11425` (`CDLIV.Copiadores.Ministro-I.3.Libro7.71`, 27 February 1894, seven days earlier: `... dictador infamas emir Nacional y ...`). It remains strictly **`UNDECODED`**.
7. **Companion Folder Sweep (`Libro7.166, 167, 169, 170` inspected; `165, 171, 172` HTTP `200` confirmed):**
   - `166` (5 March 1894) and `167` (5 March 1894): routine clear-Spanish domestic correspondence (Contreras; Gen. Manuel González Cosío).
   - `169` (6 March 1894): same-day **`Caslob, London`** English coded cablegram (`Alfred what eruginous from Roseberry pedagogue about matel...`, clipped on right margin; `.0002.jpg` HTTP `404`), using the separate `Caslob` codebook rather than the Spanish Hacienda table.
   - `170` (6 March 1894): routine clear-Spanish domestic letter (Alberto J. Huy, customs/Chiapas).
   - No cleartext parallel for `#11426` was found in adjacent leaves.

## 2. Verbatim Pixel Transcription

Header:
```text
Cablegrama
México, Marzo 6/94.
Camacho
Londres.
```

Body (`10` tokens, `3` lines):
```text
Sabio se augura pleno
malla rata emir cultivo jefe
huespede..
```

Signature: `Limantour` *(dash-loop flourish follows `jefe` at right margin; single-sided press copy)*.

## 3. Token-by-Token Table & Alphabetical Brackets (225-Entry Hacienda Key)

Full TSV: `cat11426_tokens.tsv`. Bracket bounds are strictly unverified single-word alphabetical neighbors from the 225-entry combined Hacienda codebook (`key_frozen.tsv`, `key.tsv`, `clave_hacienda_1899_1900.tsv`).

| # | Line | Raw Ink | Canonical | Class | Strict Decode | Bracket Lo | Bracket Hi | Note |
|---:|---:|---|---|---|---|---|---|---|
| 1 | L1 | `Sabio` | `sabio` | `exact_key_decode` | `que` | — | — | `key_frozen.tsv` L84 (`9922,9929,9930`) |
| 2 | L1 | `se` | `se` | `clear_spanish` | `se` | — | — | Clear Spanish reflexive/impersonal pronoun |
| 3 | L1 | `augura` | `augura` | `open_codeword` | `[augura]` | `ampida=[...]` | `baba=a` | Unverified alphabetical bracket |
| 4 | L1 | `pleno` | `pleno` | `exact_key_decode` | `para` | — | — | `key_frozen.tsv` L78 (`9930`); corrects Ficha `plano` |
| 5 | L2 | `malla` | `malla` | `open_codeword` | `[malla]` | `litiandose=interesandose` | `mason=Ley` | Unverified alphabetical bracket |
| 6 | L2 | `rata` | `rata` | `open_codeword` | `[rata]` | `punal=pero` | `raton=plazo` | Unverified alphabetical bracket |
| 7 | L2 | `emir` | `emir` | `open_codeword` | `[emir]` | `embojo=definitivo` | `emulsion=deposito` | Also attested in `#11425` (`Libro7.71`, 27 Feb 1894) |
| 8 | L2 | `cultivo` | `cultivo` | `exact_key_decode` | `cambio` | — | — | `key_frozen.tsv` L24 (`9922`) |
| 9 | L2 | `jefe` | `jefe` | `open_codeword` | `[jefe]` | `intitularse=se impriman` | `jirpee=indique` | Followed by marginal dash-loop flourish |
| 10 | L3 | `huespede..` | `huespede` | `open_codeword` | `[huespede]` | `hilazas=fondos` | `hullera=garantía` | Corrects Ficha `huespedes` |

## 4. Source Image SHA-256 Digests (Not Redistributed)

| File | Shelfmark | Date | Role | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| `CDLIV.Copiadores.Ministro-I.3.Libro7.168.0001.jpg` | `CDLIV.Copiadores.Ministro-I.3.Libro7.168` | 1894-03-06 | primary_cipher_cablegram | 2,091,696 | `e8a4acbe60ec368be0795aae82c8244634431fd3cc7ef46a914163b95d3114ad` |
| `CDLIV.Copiadores.Ministro-I.3.Libro7.166.0001.jpg` | `CDLIV.Copiadores.Ministro-I.3.Libro7.166` | 1894-03-05 | neighbor_clear_spanish | 2,141,689 | `c5c1f3a36cfd6510c8575f5dfe15a3f016df09f4bb57ff5369e72c09947fae61` |
| `CDLIV.Copiadores.Ministro-I.3.Libro7.167.0001.jpg` | `CDLIV.Copiadores.Ministro-I.3.Libro7.167` | 1894-03-05 | neighbor_clear_spanish | 2,101,490 | `2000ff071bbc5d40ba17c810649f111814a5f83222838fbef1681d48dddc2a84` |
| `CDLIV.Copiadores.Ministro-I.3.Libro7.169.0001.jpg` | `CDLIV.Copiadores.Ministro-I.3.Libro7.169` | 1894-03-06 | neighbor_caslob_coded | 1,991,163 | `6eee7966cdf19b927aa0bfe2473bff6b502a32f11e2050079e9805717006ef50` |
| `CDLIV.Copiadores.Ministro-I.3.Libro7.170.0001.jpg` | `CDLIV.Copiadores.Ministro-I.3.Libro7.170` | 1894-03-06 | neighbor_clear_spanish | 2,099,254 | `3e1cd67216393b9f1114d383420cf856eda8cd1c6f44229e9eff06bc4b95f3da` |

## 5. Escalation Assessment

All 5 protocol checks were executed and documented in `cat11426_verified.json`. Because this single-page cablegram contains only 6 remaining open codewords and lacks any cleartext parallel on adjacent leaves, no new key entries can be rigorously recovered here; `escalation_nomination.nominate` is set to `false` (`TRAFFIC_CARD_ONLY`).

## 6. Reproducibility

- `python -B replay_cat11426.py` (stdlib only, read-only; expects `REPLAY_OK: 0 errors`)
- `python -B verify_cat11426.py` (standalone mirror-safe verifier; expects `VERIFY_OK: 0 errors`)
