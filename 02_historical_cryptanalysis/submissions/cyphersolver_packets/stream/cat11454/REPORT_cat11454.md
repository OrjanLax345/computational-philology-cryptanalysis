# Report: Catalogue #11454 — S. Aguirre to Col. Juan Barragán (25 March 1916)

- **Verdict:** `TRAFFIC_CARD_ONLY` (clean closure; `nominate: false` — below reliable unicity constraint without a longer same-key sibling or the referenced 4 March enclosure).
- **Archive & Shelfmark:** Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo XXI (*Manuscritos del Primer Jefe del Ejército Constitucionalista, 1889–1920*), `XXI.71.7820.1`, record `18291`.
- **Date & Correspondents:** Mexico City, 25 March 1916 — S. Aguirre (*Director de la Oficina Impresora de Estampillas*) to Col. Juan Barragán (*Jefe del Estado Mayor del C. Primer Jefe del E.C.*), Querétaro, Qro.
- **Language:** Spanish.
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity). License: MIT.

---

## 1. Document Summary & Verbatim Transcription

Aguirre writes on printed personal stationery of the *Director de la Oficina Impresora de Estampillas* complaining that a telegram received from Barragán on 23 March 1916 contains unintelligible cipher groups even after he requested a telegraph rectification:

> *Antier recibí tu mensaje de fecha 23 que dice: "SU MENSAJE DEL 2 RECTIFICADO ANTIER JONWO MOWOM TNIKM IKJTT WXHTC PWO SALUDOLO AFECTUOSAMENTE" &/ Como verás, las palabras en clave no corresponden a ella, ¿que pasará en el telegrafo? pedí la rectificación y me dieron otra vez lo mismo, te suplico el favor de decirme si las palabras pues en clave son las mismas puestas por tí.*

Aguirre adds that he sent no message on 2 March (it was dated 4 March) and notes he is enclosing a deciphered copy under certified cover (*"llendo bajo cubierta certificada"*); that enclosure is not digitized with `XXI.71.7820.1`.

### Verified Ciphertext (28 Letters)
Inspected on native `1948 × 2476 px` scan (`XXI.71.7820.1.0001.jpg`, SHA-256 `0c6a58a7e2d33d3665436974eabd66ce3af05001f11167b8d09a0a5f4c83ab49`) and `2×` zoom crop:

```
JONWO MOWOM TNIKM IKJTT WXHTC PWO
```

- **Continuous stream (`28` letters):** `JONWOMOWOMTNIKMIKJTTWXHTCPWO` (`5+5+5+5+5+3`, characteristic of continuous cipher text grouped in fives rather than a whole-group codebook).
- **Glyph note:** All 28 letters are crisp blue typewriter ink; in `PWO`, the left ribbon strike is slightly lighter, but `P` shows a clear upper bowl and vertical stem without a middle bar or lower leg.

---

## 2. Statistical Profile (Reproduced by `replay_cat11454.py`)

| Metric | Observed | Null / Reference Calibration |
| --- | ---: | --- |
| Length | `28` | — |
| Unique letters | `12` (`CHIJKMNOPTWX`) | Uniform-26 MC (`20,000` trials, seed 42): `p = 0.00125`; Spanish 1-gram MC: `p = 0.35940` |
| Index of Coincidence (`IC`) | `0.076720` | Uniform-26 MC (`20,000` trials, seed 42): `p = 0.00325`; Spanish 1-gram MC: `p = 0.43245` |
| Letter frequencies | `O:5 W:4 T:4 M:3 J:2 N:2 I:2 K:2 X:1 H:1 C:1 P:1` | `4` singletons (`C, H, P, X`) |
| Repeated n-grams | `WO (3)`, `OM (2)`, `IK (2)`, `WOM (2)` | — |
| Periodic IC (`p = 2..8`, `5,000` shuffles) | Max at `p = 3` (`0.0704`, raw `p = 0.5938`) | Bonferroni (`×7`): `p = 1.0000` for all `p = 2..8` |

The observed `IC = 0.076720` and `12` unique letters match Spanish monoalphabetic entropy closely while rejecting both uniform random text (`p = 0.00325`) and polyalphabetic periodicity (`Bonferroni p = 1.0000`). That aligns well with the **1915–1916 Mexican Constitutionalist reciprocal letter-pair cipher family** (used in `cabrera1916`, `washington1916`, `garcia1916`, and `carranza1915`).

---

## 3. Five Escalation Checks & Negative Controls

1. **Check 1 — Companion & Neighboring Records (`RUN`):** `XXI.71.7820.1` is a single leaf (`0002.jpg` returns HTTP 404). CEHM record `18291` carries no decipherment. Adjacent records `18288–18290` and `18292–18294` were queried (`18288` is `XXI.71.7819.1`, Obregón to Carranza, 25 March 1916, clear text). No copy of the 4 March enclosure is attached.
2. **Check 2 — Numeric Digit Permutations (`NOT_APPLICABLE`):** Pure alphabetic 28-letter text (`0` digits).
3. **Check 3 — Block / Route Transpositions (`RUN`):** Swept all `6` rectangular factorizations of `28` (`1×28`, `2×14`, `4×7`, `7×4`, `14×2`, `28×1`) and block divisors against Spanish scoring; top candidate (`7×4` `spiral_cw_in`, `JONWJTTOKOWMIWXOMPHWKCTOINTM`, score `0.363`) is non-Spanish.
4. **Check 4 — Sibling Target Lookup & Key Sweep (`RUN`):** Queried `1916` Mexican/CEHM/Carranza siblings and screened `25` solved 1912–1923 Mexican key tables/settings (`23` target folders) from `dbourdeau/cyphersolver`:
   - **6 solved 1915–1916 reciprocal letter-pair tables** (`cabrera1916`, `washington1916`, `garcia1916`, `carranza1915` `1.29.1`, `1.39.1`, `1.32.1`): all negative directly and across all **`2,210` complete pre/post Caesar-shift pairs**.
   - **1 periodic letter cipher** (`alvarado1916`, keyword `"marte"`, offsets `[12,0,18,20,4]` mod 27): both subtract and add are non-Spanish.
   - **Classic shifts:** Atbash (`QLMDLNLDLNGMRPNRPQGGDCSGXKDL`) and all **`312` affine ciphers** mod 26 are non-Spanish.
   - **18 numeric/codebook siblings** (`aguilar1915/b`, `barragan1920`, `calles1916`, `carranza1914`, `carranza1916`, `castro1916`, `estrada1916`, `fuentes1914`, `gonzalez1913`, `gonzalez1916`, `gutierrez1923`, `medina1915`, `murguia1914`, `pablogonzalez1916`, `pesqueira1917`, `saltillo1912`, `alvarez1920`): incompatible numeric/codebook formats.
5. **Check 5 — Unicity & Full Corpus (`RUN`):** `1/1` page transcribed (`28/28` letters). At `28` letters with `12` unique symbols and `4` singletons (`C, H, P, X`), simulated annealing produces multiple non-unique Spanish-looking anagrams under both general monoalphabetic and fixed-point-free involution models. Without an external key or a second message in the same alphabet, no unique reading can be claimed.

---

## 4. Archival Sources & Next Lead

- Primary scan: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/XXI/71/7820/1/XXI.71.7820.1.0001.jpg` (`2,087,970` bytes, SHA-256 `0c6a58a7e2d33d3665436974eabd66ce3af05001f11167b8d09a0a5f4c83ab49`)
- Catalogue card: `https://www.cehm.org.mx/Buscador/FichaBasica/18291?Tipo=A` (`31,073` bytes, SHA-256 `06b6462caf4846a2adebfbc55d17d34e0b160df1d0d464a2039544fcc43995f5`)
- **Physical lead:** Locating Barragán's 23 March 1916 draft or Aguirre's 4 March 1916 certified enclosure in CEHM Fondo XXI or the *Archivo Juan Barragán* would immediately supply the crib needed to verify a single unique 13-pair key.
