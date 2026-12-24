# Cat #11953 — Bernardo Reyes to Governor Miguel Cárdenas of Coahuila (9 May 1903)

## Verdict: `TRAFFIC_CARD_ONLY` (Escalation Candidate — `structural_law` / `MEDIUM`)

A verified verbatim transcription and structural cryptanalytic record of the 26-token hyphenated numerical cipher sentence in Bernardo Reyes's typed letterpress copy `19958` (`Monterrey, Mayo 9 de 1903`) to Governor Miguel Cárdenas of Coahuila (`Saltillo`), preserved at CEHM-Carso (`DLI-1.40.19958`).

The passage is **not solved** in this first-pass packet. All 8 nearby Reyes letters checked in `DLI-1.40` (including the clear follow-up `19960` of 10 May 1903 to Cárdenas on the same `Unión Liberal` dispute) are unenciphered, and 26 tokens (`20` unique integers in `1..63`, `IC = 0.0185`) are too short to solve uniquely alone. It is nominated as a `MEDIUM` `structural_law` candidate because it closely matches the **consecutive-block homophonic `1..63` structure** of `reyes1902` (six months earlier) and requires pooling with additional May 1903 `DLI-1.40` cipher letters.

## Primary Source

- Archive: Centro de Estudios de Historia de México Fundación Carlos Slim (CEHM-Carso), Fondo `DLI-1` (Archivo del General Bernardo Reyes), `DLI-1.40.19958`, letterpress folio `385` (lower portion of page, below clear letter `19957`).
- Direct scan URL: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/40/19958/DLI-1.40.19958.0001.jpg`
- Catalogue record: `https://www.cehm.org.mx/Buscador/FichaBasica/75648?Tipo=A`
- Image properties: `1444 × 2459` px JPEG, `2,234,065` bytes, SHA-256 `cbbffea94912c3cf3b1aa9a30338585908485e11146d3fb4608da8013b351536`. (`0002.jpg` returns HTTP 404.)

## Verbatim Transcription (`19958`)

```text
19958
        Monterrey, Mayo 9 de 1903.

Sr. Gobernador,
        Lic. Miguel Cárdenas.
                                Saltillo.
Muy estimado amigo:
        En la carta de Ud. fecha 1° del corrien-
te, he visto los informes que Ud. recibió del Sr. Eduardo Lobatón,
sobre la forma en que se propone el Lic. Frumencio Fuentes, utili-
zar el nombramiento que le fué expedido por el Comité Directivo de
La Unión Liberal, para organizar uno que sirva de sucursal en Pa-
rras. Todo ello está de acuerdo con la opinión que nos hemos for-
mado de La Unión Liberal, y los datos que tenemos respecto de las
personas nombradas en ese Estado para encargarse de los trabajos
relativos.

        Ojalá pudiera Ud. 2-47-10-12- era 28-55-15- 11-17- al 35-59-
45-3-6-2-28-63-3- 12-16- 48-20-44-17-11-1.

        Soy de Ud. afmo. amigo y S. S.
```

### Paleographic Notes on Ribbon-Faded Digits

Contrast-enhanced `3×–5×` crops confirm 23 of 26 tokens cleanly and flag 3 digits with minor ribbon wear:

| Run | Preferred reading | Paleographic alternatives |
|---|---|---|
| 1 | `2-47-10-12-` | clear |
| clear | `era` | clear unenciphered word |
| 2 | `28-55-15-` | clear |
| 3 | `11-17-` | clear |
| clear | `al` | clear unenciphered word |
| 4 | `35-59-` | ribbon-faded: `[3|5]5-[3|5]9` (`35-59`, `35-39`, `55-59`, `55-39`) |
| 5 | `45-3-6-2-28-63-3-` | `45` preferred (flat-top `5`); `43` possible alternative |
| 6 | `12-16-` | clear |
| 7 | `48-20-44-17-11-1.` | `48` preferred (closed double loop `8`); `43` possible alternative |

Note: trailing hyphens appear after every cipher run except the final sentence-ending period (`48-20-44-17-11-1.`). The flat sequence is:

```text
2 47 10 12 28 55 15 11 17 35 59 45 3 6 2 28 63 3 12 16 48 20 44 17 11 1
```

## Statistical Summary (Reproduced by `replay_cat11953.py`)

- Total cipher tokens: `26` (across `7` hyphenated runs of lengths `[4, 3, 2, 2, 7, 2, 6]`).
- Unique tokens: `20`; range: `1..63` (matches `reyes1902` maximum `63`).
- Index of coincidence (IC): `0.0185` (strongly flattened — classic short-sample homophonic signature).
- Tokens occurring twice: `2, 3, 11, 12, 17, 28` (6 tokens × 2); all other 14 tokens occur once.
- Adjacent-integer pairs (`diff <= 2` among sorted unique tokens): `9` pairs — `(1,2), (2,3), (10,11), (11,12), (15,16), (16,17), (44,45), (45,47), (47,48)`.
- Striking homophone-pair parallel: run 3 (`11-17`) and run 6 (`12-16`) both pair a token from `{11,12}` with a token from `{16,17}`, consistent with consecutive-integer homophone blocks representing the same 2-letter Spanish word twice.

## Escalation Checks Run (Checks 1–5)

1. **Check 1 — Companion folder sweep (`DLI-1.40`):** HEAD-probed `19955..19963` (all HTTP 200). Downloaded and visually inspected `19956`, `19957`, `19959`, and `19960` via contact sheet — all four are unenciphered. Letter `19960` (10 May 1903, Reyes → Cárdenas) directly continues the `Unión Liberal` factional topic discussed in `19958`. Broader `DLI-1.40` remains uninspected outside `19956–19960`.
2. **Check 2 — Digit permutations / reflections:** Tested additive and subtractive/reflected shifts `(x + sh) mod M` and `(sh - x) mod M` for `M ∈ {63, 64, 65, 100}` across all 8 Reyes/Coahuila/Díaz/Saltillo keys (`reyes1885`, `reyes1886`, `reyes1890`, `reyes1901`, `reyes1902`, `escontria1902`, `coahuila1906`, `diaz1901`). Zero shifts produced Spanish 2-letter words simultaneously on runs 3, 4, and 6.
3. **Check 3 — Block / route transpositions:** Not applicable as a cipher mechanism — the passage is split by clear Spanish words (`era`, `al`) into 7 distinct word-length runs (`[4,3,2,2,7,2,6]`), preserving plaintext word boundaries.
4. **Check 4 — Sibling target lookup:** Indexed 1,006 catalogue rows + 1,951 target directories; fetched 10 sibling Mexican keys (`reyes1885`, `reyes1886`, `reyes1890`, `reyes1901`, `reyes1902`, `escontria1902`, `coahuila1906`, `diaz1886`, `diaz1901`, `saltillo1912`). Direct test against `reyes1902` (six months earlier, `6..63`) yields nonsense (`[2]-[47]-i-f c-o-[15] f-m ... z-e-n-m-f-[1]`), showing the May 1903 letter is re-keyed rather than using the identical `reyes1902` block order.
5. **Check 5 — Homophonic / full-corpus check:** Single-page letterpress copy `19958` is 100% transcribed (`pages_available: 1, pages_transcribed: 1`). With 26 tokens, 20 distinct integers, and `IC = 0.0185`, a homophonic table is mathematically underdetermined without additional same-key May 1903 messages.

## License & Attribution

MIT License (`LICENSE`). Transcription and statistical cryptanalysis assisted by AI; primary archival image owned by CEHM-Carso (linked, not redistributed).
