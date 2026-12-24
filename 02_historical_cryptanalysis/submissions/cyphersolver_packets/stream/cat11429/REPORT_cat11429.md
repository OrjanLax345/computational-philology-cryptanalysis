# CDLIV Libro 4 (24 September 1895): Limantour to Luis Camacho (`#11429`) — Full Transcription & Traffic Card

- **License:** MIT License (see `LICENSE`)
- **Attribution:** Analysis assisted by Google Gemini (via Google Antigravity)
- **Verdict:** `TRAFFIC_CARD_ONLY` (0 exact key-table hits; dual-tier Hacienda codebook confirmed via exact `Injustice` recurrence in `#11424` and neighboring `#11430`; `0` new key entries claimed; archive-only)
- **Archive Credit:** Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (**CEHM-Carso**), `CDLIV.Copiadores.Ministro-II.2.Libro4.589` (Ficha No. `254462`). Zero copyrighted scan images are redistributed; SHA-256 digests are listed below.
- **Prior Project References:** `docs/solve/11429.html` (lists `#11429` as open, class B, *"not yet attempted by the project"*), `targets/nunez1899/key_frozen.tsv` (`90` entries, SHA-256 `0e2e0e2258cd0ddaf90d8f9566aec95502167782cc1d301954e12d8c26124740`), `targets/nunez1899/key.tsv` (`54` entries, SHA-256 `24c7cd984f0e3f034b0a8d96f9938ce5e06af4381e076068ba6261cdcb699996`), and `targets/nunez1899/camacho1900/clave_hacienda_1899_1900.tsv` (`185` entries, SHA-256 `d923ffcec97fab145650147f9e5efd525b1c3145d44622a60913868fae29863c`; `225` combined unique lowercase codewords).

## 1. Executive Summary

1. **Live Gate-1 Check (`dbourdeau/cyphersolver`):** Query `11429` returned **`0` hits** (`clean`).
2. **Full Pixel-Verified Transcription (`11` body tokens, single-page leaf):** Scan `CDLIV.Copiadores.Ministro-II.2.Libro4.589.0001.jpg` (`2302x3074`, `.0002.jpg` returns HTTP `404`) is a sharp single-sided press copy dated `Sepbre 24` (`1895`). CEHM FichaBasica `254462` gives only *"Mensaje cifrado."*, so all 11 tokens are newly transcribed here.
   - Paleographic note on token 5: raw ink closes into an oval matching `o` (`pasillo`, `faldeado`), read as **`rafao`**; **`rafas`** is recorded as a minor reading variant.
3. **Codebook Identification (Dual-Tier Secretaría de Hacienda Codebook):**
   - **Exact Cross-Target Recurrence (`Injustice`):** Opens both **`#11429`** (24 Sept 1895) and **`#11424`** (`CDLIV.Copiadores.Ministro-I.3.Libro7.54`, 26 Feb 1894, 19 months earlier — same sender/recipient Limantour → Camacho, Londres).
   - **Dual-Tier Signature:** Interleaves Tier-2 English codewords (`Injustice`, `faultless`) with Tier-1 Spanish codewords (`pasillo`, `rafao`, `faldeado`) and clear Spanish (`si`, `cange` [= *canje*], `restantes`, `se`, `ha`, `ya`).
   - **Strict Key-Table Coverage:** `0/5` exact key-table hits among the `5` open codewords (`Injustice`, `pasillo`, `rafao`, `faultless`, `faldeado`), alongside `5` unmistakable clear-Spanish tokens (`si`, `restantes`, `se`, `ha`, `ya`) and `1` probable clear-Spanish token (`cange`, 19th-century orthography for *canje* = "exchange", with its alphabetical bracket recorded as a precaution). Total: `11` body tokens (`6/11` = `54.5%` clear/probable-clear, `0/5` = `0.0%` coded hits).
4. **Companion Folder Sweep (`Libro4.587–593`, 7 leaves inspected):**
   - `587` (24 Sept 1895): clear-Spanish letter to Col. Luis G. Gil (Fundición Nac. de Artillería, Chapultepec).
   - `588` (24 Sept 1895): clear-Spanish telegram to José Romero (Timbre, Oaxaca).
   - **`590` (24 Sept 1895, Camacho / Paris, "Hotel Términos"):** **Unlisted** short cablegram: *"Prefiero esperar tiempo necesario para ángulos"* (`ángulos` bracketed in `[ampida=[...], baba=a]`).
   - **`591` (25 Sept 1895, Camacho / Londres — Catalogue `#11430`):** Open Hacienda-code cablegram: *"Reclame abrego rematante de crímenes dentro de ratón doblo."* — **`2/5` exact hits in `key_frozen.tsv`** (`abrego=Ud.`, `crimenes=Bonos`; `P(>=2/5 | K=90, N=10k) = 7.955e-04`) and **`3/5` exact hits in the combined Hacienda key** (adds `raton=plazo` from `clave_hacienda_1899_1900.tsv` L147; `P(>=3/5 | K=185, N=10k) = 6.157e-05`, `P(>=3/5 | K=225, N=10k) = 1.101e-04`), confirming active Hacienda codebook use on consecutive days.
   - `592` (25 Sept 1895): clear-Spanish letter to Sen. Guillermo de Landa y Escandón.
   - `593` (25 Sept 1895): clear-Spanish letter to Ricardo Guenther (Velardeña, Durango).

## 2. Verbatim Pixel Transcription

Header:
```text
Sepbre 24
Camacho
Londres
```

Body (`11` tokens, `2` lines):
```text
Injustice si cange pasillo rafao
faultless restantes se ha faldeado ya.
```

Signature: `Limantour` *(single-sided press copy; `.0002.jpg` returns HTTP `404`)*.

## 3. Token-by-Token Table & Alphabetical Brackets (225-Entry Hacienda Key)

Full TSV: `cat11429_tokens.tsv`. Token count: **`11`** (`5` unmistakable clear Spanish + `1` probable clear Spanish 19th-c. orthography `cange` = *canje* + `5` open codewords). Strict reading:

> `[Injustice] si cange [pasillo] [rafao] [faultless] restantes se ha [faldeado] ya.`

| # | Line | Raw Ink | Canonical | Class | Tier | Bracket Lo | Bracket Hi | Note |
|---:|---:|---|---|---|---|---|---|---|
| 1 | L1 | `Injustice` | `injustice` | `open_codeword` | Tier-2 English | `indice=Hoy` | `insanar=decir` | Exact recurrence opening `#11424` (`Libro7.54`, 26 Feb 1894) |
| 2 | L1 | `si` | `si` | `clear_spanish` | Clear Spanish | — | — | Conditional conjunction |
| 3 | L1 | `cange` | `cange` | `clear_spanish_probable` | Clear Spanish (alt. Tier-1) | `caflo=acordo` | `cardo=adelanto` | 19th-c. orthography for *canje* (exchange); bracket listed as check |
| 4 | L1 | `pasillo` | `pasillo` | `open_codeword` | Tier-1 Spanish | `pareciendo..=ocasionandonos` | `pinche=origine` | Unverified alphabetical bracket |
| 5 | L1 | `rafao` | `rafao` | `open_codeword` | Tier-1 Spanish | `punal=pero` | `raton=plazo` | Closed terminal `o`; minor reading variant `rafas` (same bracket) |
| 6 | L2 | `faultless` | `faultless` | `open_codeword` | Tier-2 English | `falange=efectivo` | `fausta=ella` | Dual-tier English codeword |
| 7 | L2 | `restantes` | `restantes` | `clear_spanish` | Clear Spanish | — | — | Plural adjective ("remaining") |
| 8 | L2 | `se` | `se` | `clear_spanish` | Clear Spanish | — | — | Passive/impersonal pronoun |
| 9 | L2 | `ha` | `ha` | `clear_spanish` | Clear Spanish | — | — | Auxiliary verb ("has") |
| 10 | L2 | `faldeado` | `faldeado` | `open_codeword` | Tier-1 Spanish | `falange=efectivo` | `fausta=ella` | Past participle agreeing with `se ha ... ya` |
| 11 | L2 | `ya.` | `ya` | `clear_spanish` | Clear Spanish | — | — | Adverb ("already") |

## 4. Source Image SHA-256 Digests (Not Redistributed)

| File | Shelfmark | Date | Role | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| `CDLIV.Copiadores.Ministro-II.2.Libro4.589.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.589` | 1895-09-24 | primary_cipher_cablegram | 1,645,431 | `42c47a4c5d451bc3ec79041e16601d31114620ceaaaa0bae2d187b0316d869ad` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.587.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.587` | 1895-09-24 | neighbor_clear_spanish | 1,879,426 | `9822d58434d48816fd196dcd311941ffcf3f11f13d1956c0b166cf15eb81e8a5` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.588.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.588` | 1895-09-24 | neighbor_clear_spanish | 2,063,765 | `0ee84bf90c58d45f782b7b878efc37654157e8cf0b3ec5bfd8afa11fdd08a19a` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.590.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.590` | 1895-09-24 | neighbor_coded_unlisted | 1,878,584 | `8c5d8147638f6abfa1a6cd7fc51a1b1315ea75c5143ed20f1254f5489034a475` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.591.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.591` | 1895-09-25 | neighbor_coded_cat11430 | 1,865,410 | `6ee521c479e2a2dc497ad7e2aa45add1ad0627526b47e5ad8aa1259a85aa6ad4` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.592.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.592` | 1895-09-25 | neighbor_clear_spanish | 963,280 | `8cbd41415e7d355e439412df0ae3fb10baa025863e475ba2aeea37b0db83568a` |
| `CDLIV.Copiadores.Ministro-II.2.Libro4.593.0001.jpg` | `CDLIV.Copiadores.Ministro-II.2.Libro4.593` | 1895-09-25 | neighbor_clear_spanish | 1,999,878 | `85570677ad87cbc9a473a7b5ebc5bf8831e55822facbce42daee976b63567437` |

## 5. Escalation Assessment

All 5 protocol checks were executed and recorded in `cat11429_verified.json`. Because this 11-token cablegram has 0 exact key hits and no cleartext parallel on adjacent leaves, no new key entries can be rigorously recovered here; `escalation_nomination.nominate` is set to `false` (`TRAFFIC_CARD_ONLY`). Neighboring leaf `590` (unlisted) and `591` (`#11430`, `3/5` exact Hacienda hits) are documented for future catalogue work.

## 6. Reproducibility

- `python -B replay_cat11429.py` (stdlib only, read-only; expects `REPLAY_OK: 0 errors`)
- `python -B verify_cat11429.py` (standalone mirror-safe verifier; expects `VERIFY_OK: 0 errors`)
