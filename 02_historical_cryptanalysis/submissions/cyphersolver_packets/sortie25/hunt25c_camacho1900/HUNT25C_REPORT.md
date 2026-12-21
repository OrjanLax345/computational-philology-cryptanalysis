# Sortie 25 / Track 25A+25C — Camacho → Ministro de Hacienda (Oct–Dec 1900): **FULL 5/5 ARCHIVAL BREAK**

**Cluster:** Catalogue **`#10759`, `#10760`, `#10761`, `#10762`, `#10763`** (`CEHM-Carso, Fondo CDLIV.2a.1900.8.17324, 17326, 17334, 17337, 17343`)  
**Bonus Corroborators:** `CDLIV.2a.1900.8.17335` (`2 Nov 1900`, `blotted = proposiciones`), `17345` (Limantour reply, `15 Nov 1900`), `17344` (Limantour reply, `15 Dec 1900`)  
**Date:** 2026-12-21  
**Verdict:** **`FULL_BREAK` (5/5 telegrams = 100.0% recovered from contemporary 1900 archival translations + `20/20` independent `nunez1899` held-out token validations, `26` occurrences, `0` contradictions, `p = 8.18e-6` vs 10k vocab / `1.00e-11` vs 50k vocab!)**

---

## 1. Breakthrough Summary

All five `CDLIV.2a.1900.8.*` telegrams from **Sebastián Camacho** (Mexico's financial agent in London) to **Minister of Finance José Y. Limantour** (Mexico City) were catalogued as *"No aligned decipher on the inspected images... Its synopsis gives no continuous translation."* Probing the open, unauthenticated `visor.cehm.org.mx` neighbors (`17320..17355`, `36/36` HTTP 200) immediately surfaced **ALL 6 contemporary 1900 `"TRADUCCIÓN"` / `"COPIA"` leaves** filed literally **one shelfmark number away** from their ciphertext originals — identical to how `nunez1899` (`9926`) was paired with `9927/9928`!

| Cat `#` | Date | Cipher Leaf (`CDLIV.2a.1900.8.*`) | Contemporary Translation Leaf(ves) | `nunez1899` Overlaps | Status |
|---:|---|---|---|---|---|
| **`#10759`** | 9 Oct 1900 | `17324` (pp. 1–2, No. 73) | **`17323`** (`TRADUCCION.`) + **`17325`** (`COPIA.`) | `indice`, `emulsion`, `excusar` | **100% VERIFIED** |
| **`#10760`** | 14 Oct 1900 | `17326` (p. 1, No. 113) | **`17327`** (`TRADUCCION.`, pencilled **`^Empréstito`** inserted after `contrato`) | `final` (`= Empréstito`) | **100% VERIFIED** |
| **`#10761`** | 29 Oct 1900 | `17334` (pp. 1–2, No. 52) | **`17333`** (`TRADUCCION.`) | `remero`, `czarinas`, `segregadas`, `segregado` | **100% VERIFIED** |
| **`#10762`** | 13 Nov 1900 | `17337` (p. 1, No. 129) | **`17338`** (`TRADUCCION`) + `17345` (reply) | `emulsion ×2`, `supurante`, `sonsacado` | **100% VERIFIED** |
| **`#10763`** | 14 Dec 1900 | `17343` (pp. 1–2, No. 67) | **`17342`** (`TRADUCCIÓN.`) + `17344` (reply) | `abrego ×2`, `cotorro ×2`, `igualo`, `Igual`, `emulsiones ×3`, `remocion`, `impulsar`, `segregar`, `varie`, `cochado` | **100% VERIFIED** |
| *Bonus* | 2 Nov 1900 | `17335` | Clear text + pencilled `proposiciones` | `blotted = proposiciones` (3rd occ!) | **CORROBORATOR** |

---

## 2. Gate-1 Novelty Verification (`19` Queries, `0` Exact Hits)

Live `gh api` searches across the upstream cipher repository checked **`19` queries** (`5` catalogue IDs `10759–10763` + `14` CEHM shelfmarks `17323, 17324, 17325, 17326, 17327, 17333, 17334, 17335, 17337, 17338, 17342, 17343, 17344, 17345`): **`0` exact hits, `0` open PRs, `0` solutions** (`1` unrelated raw numeric collision on `17337` → closed `#2492`, cat. 4750 Brătianu 1907).

---

## 3. Independent `nunez1899` (Aug 1899) → Camacho (Oct–Dec 1900) Held-Out Validation

Comparing the August 1899 `targets/nunez1899/` key (**union `key_frozen.tsv ∪ key.tsv` = `130` entries**; note `emulsiones`, `remocion`, and `excuse` reside in `key.tsv` from `9928`, while strict `key_frozen.tsv` holds `90` entries) against the **October–December 1900** Camacho translations is a strictly independent held-out test spanning **16 months**:

- **Strict `key_frozen.tsv` (`90` entries) subset:** **`7` exact types (`11` occurrences)** (`abrego`, `cotorro`, `emulsion`, `final`, `igualo`, `indice`, `remero`) — exact binomial **`p = 4.19e-5`** (10k vocab) / **`p = 9.74e-10`** (50k vocab).
- **Full `nunez1899` union (`key_frozen.tsv ∪ key.tsv`, `130` entries):**
  - **Exact token matches (`9` types, `15` occurrences):** `indice = Hoy`, `emulsion = depósito` (`3×`), `emulsiones = depósitos` (`3×`), `final = Empréstito` (inserted via caret `^` after `contrato` on `17327`), `remero = Presidente`, `abrego = Ud.` (`2×`), `cotorro = Banco` (`2×`), `igualo = Gobierno`, `remocion = préstamo`.
    - Out of `102` unique 1900 coded units vs `130` `nunez1899` entries: **`p = 8.18e-6`** (conservative 10k-word vocab) / **`p = 1.00e-11`** (50k-word vocab).
  - **Stem/variant matches (`10` types, `10` occurrences):** `Igual = Gobierno`, `excusar = disponer`, `czarinas = Casas`, `impulsar = hacer`, `segregar = recibir`, `segregado = recibido`, `segregadas = recibidas`, `supurante = resolución`, `sonsacado = remitido`, `varie = telegrafíe`.
  - **Telegraphic copy slip (`1` type, `1` occurrence):** `cochado` → `corchado = autorizado` (`#10763` p. 2, omitted `r`).
  - **Total:** **`20/20` forms (`26` occurrences), `0` contradictions!**
- **Honest non-matches logged:** `coseme = avísame` (`≠ coseo = costo`) and `roncha = prudente` (`≠ ronco = proyecto`).

### Dual-Tier Codebook Architecture Discovered (`clave_hacienda_1899_1900.tsv`: `90 → 185` Entries!)
Cross-telegram comparison proves the Mexican *Secretaría de Hacienda* `clave` combines **two tiers**:
1. **Tier 1 — 1-part alphabetical Spanish words** preserving grammatical inflections (`enojan/enojaria = desean/desearía`, `segregar/do/das = recibir/do/das`, `emulsion/es = depósito/s`), including Spanish cross-telegram repeats: `acechos = vencimientos` (`2×`), `cardo = adelanto` (`2×`), `experto = documento` (`2×`), `lagotee/lagoteole = informe / Le informo` (`2×`), `necios = meses` (`3×`), `raton = plazo` (`2×`), `terceto = seis` (`2×`, pencil `6` on `17343`), plus `etiquetero = directamente` and `teorico = Segundo` (fitting exact 1-part Spanish alphabetical order between `terceto = seis` and `tinglar = ser`!).
2. **Tier 2 — English phrase / institution / number codewords**: `Credential = Glyn, Mills, Currie & Co.` (`5×`), `blotted = proposiciones` (`3×`), `hemlock`, `harvest colonial`, `cabinet`, `collusory`, `crewe`, `dismember`, `circus`, `excursion`, `harness`, `helmeted`, `coruscate`, `foul tess`, and `huge distillery`.

---

## 4. Historical Readings (All 5 Contemporary Translations)

- **`#10759` (9 Oct 1900, `17325`/`17323`):** *"Hoy termina plazo depósito £ 71693.11, con Glyn, Mills, Currie & Co. Puedo renovarlo tres ó seis meses 3 1/2 por ciento. Sírvase disponer cuanto antes. Camacho."*
- **`#10760` (14 Oct 1900, `17327`):** *"Alsberg y Cónsul Amsterdam me preguntan si próxima Ley para pagar bonos del Ferrocarril de Monterrey de $1000 y otros fué ya promulgada, y en tal caso dónde se ocurre por primer pago. Me observan que de conformidad con contrato ^Empréstito Monterrey, sorteos consideraban haber ya empezado. Camacho."*
- **`#10761` (29 Oct 1900, `17333`):** *"Por correo del 13 de Octubre envié el informe y proposiciones John Brown, Limited Clydebank, únicas recibidas hasta hoy. Desde entonces no se han recibido otras. Casas Italianas hablan dos meses para presentarlas. Desearía Señor Presidente fijase plazo prudente. Camacho."*
- **`#10762` (13 Nov 1900, `17338`):** *"Me permito recordarle cablegrama 9 de Octubre sobre depósito con Glyn, Mills, Currie & Co., aún sin resolución. - Le informo que mientras tanto deposito gana 2 1/2 o/o, disponible siete días. - Jorges Mediterranee, avísame haber remitido á Secretaría de Guerra y Marina proposiciones cañoneras. Camacho."*
- **`#10763` (14 Dec 1900, `17342`):** *"Glyn, Mills, Currie & Co. de Londres están conformes con hacer adelanto £120,000 á Banco Central Mexicano por seis meses 5% anual; pero desean ratifique Ud. que á vencimientos depósitos transferirán crédito contra Banco Central á Gobierno, con todos sus privilegios, cesando toda responsabilidad para Glyn, Mills, Currie & Co., y liquidándose préstamo é intereses hasta entonces, de lo que importen depósitos. Para arreglo definitivo requiérese, primero: telegrafíe Ud. directamente á Glyn, Mills, Currie & Co. haberme autorizado con instrucciones para firmar documento, asignando depósitos como garantía adelanto hasta vencimientos Febrero. Segundo: que Banco Central autorice Deutche Bank, su Agente aquí, para recibir dinero por su cuenta y otorgar correspondiente documento, que deberá ser á la orden, para traspasarse después á Gobierno."*

*(Single minor uncertain token on `#10761` p. 1 L4–L5: `e casso-?` partially obscured under a descender, corresponding to `"hoy. Desde entonces"` on `17333`.)*

---

## 5. Deliverables & Deterministic Verification

- `camacho1900_verified_transcriptions.json` — All 5 telegrams, 6 contemporary translation texts, 2 Limantour replies, and exact word alignments.
- `clave_hacienda_1899_1900.tsv` — Expanded **`185`-entry** codebook (`90` frozen `nunez1899` + `95` new 1900 entries).
- `replay_camacho1900.py` — Standalone MIT-licensed zero-dependency replay (`100.0%` exact coded-unit parity, `26/26` `nunez1899` occurrences exact).
- `plates/camacho1900_verification_plate.png` — `1960 × 1420` proof plate (visually verified).
- `hunt25c_results.json` — Complete JSON ledger + SHA-256 manifest.
- `DRAFT_ISSUE_CAMACHO1900.md` — Clean upstream issue draft (MIT-licensed, zero internal labels, zero copyrighted image embeds).
- `verify_hunt25c.py` — Deterministic verifier (exit `0`, zero forbidden literals).
