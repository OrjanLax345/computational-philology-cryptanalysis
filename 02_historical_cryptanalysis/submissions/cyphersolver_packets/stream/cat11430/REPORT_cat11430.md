# CDLIV Libro 4 (25 September 1895): Limantour to Luis Camacho (`#11430`) — Full Transcription & Traffic Card

- **License:** MIT License (see `LICENSE`)
- **Attribution:** Analysis assisted by Google Gemini (via Google Antigravity)
- **Verdict:** `TRAFFIC_CARD_ONLY` (external-key partial decode: `3/5` coded tokens and `7/9` total body tokens read verbatim from published Hacienda keys; `0` new key entries claimed; archive-only)
- **Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), `CDLIV.Copiadores.Ministro-II.2.Libro4.591` (Ficha No. `254464`). Zero copyrighted scan images are redistributed; SHA-256 digests are listed below.
- **Prior Project References:** `docs/solve/11430.html` (lists `#11430` as open, class B, *"not yet attempted by the project"*), `targets/nunez1899/key_frozen.tsv` (`90` entries, SHA-256 `0e2e0e2258cd0ddaf90d8f9566aec95502167782cc1d301954e12d8c26124740`), `targets/nunez1899/key.tsv` (`54` entries, SHA-256 `24c7cd984f0e3f034b0a8d96f9938ce5e06af4381e076068ba6261cdcb699996`), and `targets/nunez1899/camacho1900/clave_hacienda_1899_1900.tsv` (`185` entries, SHA-256 `d923ffcec97fab145650147f9e5efd525b1c3145d44622a60913868fae29863c`; `225` combined unique lowercase codewords).

## 1. Executive Summary

1. **Live Gate-1 Check (`dbourdeau/cyphersolver`):** Query `11430` returned **`0` hits** (`clean`).
2. **Full Pixel-Verified Transcription (`9` body tokens, single-page leaf):** Scan `CDLIV.Copiadores.Ministro-II.2.Libro4.591.0001.jpg` (`2302x3094`, `.0002.jpg` returns HTTP `404`) is a sharp single-sided press copy dated `Septiembre 25.` (`1895`). CEHM FichaBasica `254464` gives only *"Mensaje cifrado.[Texto al reverso del documento]."* (no verso scan exists); all 9 tokens are newly transcribed here.
3. **Strict Programmatic Decode (published Hacienda keys only, zero guesses):**
   - **`abrego = Ud.`** (L1; `targets/nunez1899/key_frozen.tsv` L9; source `9930`).
   - **`crimenes = Bonos`** (L2; `targets/nunez1899/key_frozen.tsv` L21; source `9930`).
   - **`raton = plazo`** (L3; `targets/nunez1899/camacho1900/clave_hacienda_1899_1900.tsv` L147; `camacho1900-cross`, sources `10759,10761`).
   - **Strict totals:** `4` clear Spanish (`Reclame`, `de`, `dentro`, `de`) + `3` exact key-table decodes = **`7/9` (`77.8%`)** total body tokens; **`3/5` (`60.0%`)** coded tokens (`2/5` open undecoded).
   - **Partial reading (open tokens in brackets):** `Reclame Ud. [rematante] de Bonos dentro de plazo [doblo].`
   - *Conservative sensitivity note:* `Reclame` is grammatically natural clear Spanish imperative (*"Claim"*), yielding `n = 5` coded tokens. Its alphabetical bracket (`rebuko=Puedo .. redigamo=posible`) is also recorded in case it were a codeword (`n = 6`).
4. **Statistical Significance (matched table/count binomial upper tails, `n = 5` coded):**
   - `key_frozen.tsv` (`2/5` hits, `K = 90`): `p_10k = 7.955e-04`, `p_20k = 2.007e-04`, `p_50k = 3.228e-05`.
   - `clave_hacienda_1899_1900.tsv` (`3/5` hits, `K = 185`): `p_10k = 6.157e-05`, `p_20k = 7.805e-06`, `p_50k = 5.037e-07`.
   - Combined unique Hacienda key (`3/5` hits, `K = 225`): `p_10k = 1.101e-04`, `p_20k = 1.400e-05`, `p_50k = 9.051e-07`.
   - (Under `n = 6` coded sensitivity: `combined K=225, p_10k = 2.165e-04`.)
5. **Companion Folder Sweep (`Libro4.589–594`, 6 leaves inspected; `595` HTTP `200` probed):**
   - `589` (24 Sept 1895, Camacho / Londres — `#11429`): dual-tier Hacienda cablegram (`Injustice si cange pasillo rafao faultless restantes se ha faldeado ya.`).
   - `590` (24 Sept 1895, Camacho / Paris, "Hotel Términos" — unlisted): short cablegram (`Prefiero esperar tiempo necesario para ángulos`).
   - `592` (25 Sept 1895, Sen. Guillermo de Landa y Escandón), `593` (25 Sept 1895, Ricardo Guenther, Velardeña), and `594` (25 Sept 1895, Gen. Luis C. Curiel, Gov. of Jalisco): routine clear-Spanish correspondence.
   - No cleartext parallel for `#11430` was found in adjacent leaves.

## 2. Verbatim Pixel Transcription

Header:
```text
Septiembre 25.
Camacho
Londres
```

Body (`9` tokens, `3` lines):
```text
Reclame abrego
rematante de crímenes dentro
de ratón doblo.
```

Signature: `Limantour` *(single-sided press copy; `.0002.jpg` returns HTTP `404`)*.

## 3. Token-by-Token Table & Alphabetical Brackets (225-Entry Hacienda Key)

Full TSV: `cat11430_tokens.tsv`. Brackets are unverified single-word alphabetical bounds from the 225-entry combined Hacienda codebook.

| # | Line | Raw Ink | Canonical | Class | Strict Decode | Key Source | Bracket Lo | Bracket Hi | Note |
|---:|---:|---|---|---|---|---|---|---|---|
| 1 | L1 | `Reclame` | `reclame` | `clear_spanish` | `Reclame` | — | `rebuko=Puedo` | `redigamo=posible` | Clear imperative ("Claim"); bracket noted conservatively |
| 2 | L1 | `abrego` | `abrego` | `exact_key_decode` | `Ud.` | `key_frozen.tsv:L9 (9930)` | — | — | Exact Hacienda key hit |
| 3 | L2 | `rematante` | `rematante` | `open_codeword` | `[rematante]` | — | `rehuyenme=me preguntan` | `remero=Presidente` | Unverified alphabetical bracket |
| 4 | L2 | `de` | `de` | `clear_spanish` | `de` | — | — | — | Preposition |
| 5 | L2 | `crímenes` | `crimenes` | `exact_key_decode` | `Bonos` | `key_frozen.tsv:L21 (9930)` | — | — | Exact Hacienda key hit |
| 6 | L2 | `dentro` | `dentro` | `clear_spanish` | `dentro` | — | — | — | Adverb/preposition |
| 7 | L3 | `de` | `de` | `clear_spanish` | `de` | — | — | — | Preposition |
| 8 | L3 | `ratón` | `raton` | `exact_key_decode` | `plazo` | `clave_hacienda_1899_1900.tsv:L147 (10759,10761)` | — | — | Exact Hacienda key hit |
| 9 | L3 | `doblo.` | `doblo` | `open_codeword` | `[doblo]` | — | `doblame=pareceme` | `doncel=costo` | Adjacent to `doblame=pareceme` (`key_frozen.tsv` L36); kept open |

## 4. Source Image SHA-256 Digests (Not Redistributed)

| File | Shelfmark | Date | Role | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| `CDLIV.Copiadores.Ministro-II.2.Libro4.591.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.591` | 1895-09-25 | primary_cipher_cablegram | 1,865,410 | `6ee521c479e2a2dc497ad7e2aa45add1ad0627526b47e5ad8aa1259a85aa6ad4` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.589.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.589` | 1895-09-24 | neighbor_coded_cat11429 | 1,645,431 | `42c47a4c5d451bc3ec79041e16601d31114620ceaaaa0bae2d187b0316d869ad` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.590.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.590` | 1895-09-24 | neighbor_coded_unlisted | 1,878,584 | `8c5d8147638f6abfa1a6cd7fc51a1b1315ea75c5143ed20f1254f5489034a475` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.592.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.592` | 1895-09-25 | neighbor_clear_spanish | 963,280 | `8cbd41415e7d355e439412df0ae3fb10baa025863e475ba2aeea37b0db83568a` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.593.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.593` | 1895-09-25 | neighbor_clear_spanish | 1,999,878 | `85570677ad87cbc9a473a7b5ebc5bf8831e55822facbce42daee976b63567437` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.594.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.594` | 1895-09-25 | neighbor_clear_spanish | 1,866,095 | `db101e677ba24016587d9fd9ccf6a1b378dc36fbe14bff537022822d0fdbe314` |

## 5. Escalation Assessment

All 5 protocol checks were executed and documented in `cat11430_verified.json`. Because this 9-token cablegram already decodes `7/9` (`77.8%`) body tokens via existing published Hacienda keys and only `2` open words remain (`rematante`, `doblo`) without any cleartext parallel on adjacent leaves, no new key entries can be rigorously recovered here; `escalation_nomination.nominate` is set to `false` (`TRAFFIC_CARD_ONLY`).

## 6. Reproducibility

- `python -B replay_cat11430.py` (stdlib only, read-only; expects `REPLAY_OK: 0 errors`)
- `python -B verify_cat11430.py` (standalone mirror-safe verifier; expects `VERIFY_OK: 0 errors`)
