# Cat #11500 — General Carlos Fuero, Monterrey, to the Minister of War (1 January 1876)

## Verdict: `TRAFFIC_CARD_ONLY` (with Full Decryption of 3 Companion Ramírez 1876 Numerical Telegrams in `exp. XI/481.4/11632`)

This archival cryptanalysis packet documents the 32-token part-cipher numerical telegram from General Carlos Fuero (`Monterey`, 1 January 1876) to the Minister of War in Mexico City, preserved in AHSEDENA, Fondo Operaciones Militares, `exp. XI/481.4/11632`, PDF p. 24 (red-ink folio `21`, pencil `42.`).

After exhausting all internal dossier leads, 13 sibling 1871–1879 Mexican War Ministry keys, `Cat #11478` (`exp. XI/481.4/10846`, Ceballos, 9 April 1876), mathematical/grid sweeps, and calibrated pure-Spanish dictionary/unicity tests, **Cat #11500 remains honestly unsolved (`TRAFFIC_CARD_ONLY`)** because 32 tokens under a static homophonic (or mixed homophonic/codeword) table are genuinely sub-unicity without a second same-key Fuero witness.

As part of the full dossier harvest of `exp. XI/481.4/11632`, this packet **fully transcribes, breaks, and deterministically verifies all three companion numerical telegrams in the same dossier** by Teniente Coronel Francisco M. Ramírez (Tula, Tamaulipas, 3 January, 17 March, and 30 April 1876; **692 tokens total**, `97.7%` covered by a 25-letter core key in `ramirez1876_key.tsv`), proving conclusively that Ramírez's key is disjoint from Fuero's (`0/6` gloss agreement and different handling of `ll`).

## Primary Source

- Archive: Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11632`, PDF pp. 4, 9, 18–19, 24.
- Target scan (`Cat #11500`, p. 24): `https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11632.pdf#page=24`
- Memórica record: `https://memoricamexico.gob.mx/swb/memorica/Cedula?oId=bpf2-X4B3NddnywVtcl4`
- PDF length: 34 pages, `18,652,369` bytes, SHA-256 `76cce7c5e2aad424d148400a14821fbd60908ed4c2101ff46c2fa9354d016439`.

## Part 1 — Cat #11500 Verbatim Transcription (PDF p. 24)

Form: `TELÉGRAFOS / DEL GOBIERNO FEDERAL. / OFICINA / en el Palacio Nacional.` — `TELÉGRAMA.`  
Marginal marks: pencil `42.` (top left), red ink `21` (top right).

- `Depositado en Monterey el 1° de Enero de 1876`
- `Recibido en México el ,, de ,, de 187,,`
- `á las 8 h. ,, min.s de la noche`
- `Ministro de Guerra.`

Body (line breaks preserved):

```text
En nada ha mejorado si
tuacion de estas fuerzas, los pesos
once mil que mandó Hacienda
el 25, se emplearon en pagar una
parte de lo que se debia y se remi
tió otra pequeña á las fuerzas
que se hallan fuera. Ayer 33. 18
44, 28. 71. 4. 98, 28. 7. 71. 4. 28. 20. 38. 8. 33. 89. 4.
71. 82. 8. 71. 8. 4. 44. 4. 98. 10. 28. 32. 18. 26. re
comiendo mucho se cumpla con lo
mandado. Suplico á U ordene se
me remitan recursos.
C. Fuero.
```

Ciphertext sequence (32 integer tokens, `0/32` visual transcription errors across 600 DPI crops):

```text
33 18 44 28 71 4 98 28 7 71 4 28 20 38 8 33 89 4 71 82 8 71 8 4 44 4 98 10 28 32 18 26
```

### Contemporary Pencil Glosses (Tokens 1–6 Only)

High-contrast enhancement of all three cipher lines confirms **zero hidden or erased pencil marks above tokens 7–32**. Six contemporary pencil letters appear directly above tokens 1–6 and stop immediately before `98`:

| Pos | Token | Pencil gloss | Notes |
|---|---|---|---|
| 1 | `33` | `ll` | Two tall thin loops; Spanish digraph `ll` |
| 2 | `18` | `e` | Tall cursive `e` |
| 3 | `44` | `g` | Descending loop (`g`, compare `q`) |
| 4 | `28` | `ó` | Small closed `o` with faint accent mark above |
| 5 | `71` | `m` / `n` | Medium ambiguity (two arches favor `n`, three strokes `m`) |
| 6 | `4` | `o` / `a` / `v` | Open upward-sweeping mark distinct from the closed `o` above `28` |

Read with `Ayer`, tokens 1–4 unmistakably confirm `Ayer llegó` (`33=ll, 18=e, 44=g, 28=o`) and establish in-place left-to-right reading order.

### Structural & Statistical Profile (Reproduced by `replay_cat11500.py`)

- Length: `32` tokens, `16` unique (`4..98`), `IC = 0.0585` (between random `~0.038` and Spanish monoalphabetic `~0.075`).
- Sharp even-parity dominance: **`24/32` (`75.0%`) tokens and `12/16` (`75.0%`) distinct codes are EVEN**; only four odd codes appear (`7, 33, 71, 89`).
- Unit-digit clustering: `{0:2, 1:4, 2:2, 3:2, 4:7, 5:0, 6:1, 7:1, 8:12, 9:1}`, `chi2 = 38.00` (`df = 9`, `p < 2e-5`). Five distinct codes end in `8` (`8, 18, 28, 38, 98`; `12/32 = 37.5%`), and two end in `4` (`4, 44`; `7/32 = 21.9%`).
- Tens-digit distribution: `{0:9, 1:3, 2:6, 3:4, 4:2, 5:0, 6:0, 7:4, 8:2, 9:2}`, `chi2 = 21.12` (`df = 9`); tens `5` and `6` are completely absent.
- Periodicity test: even-parity and unit-`8`/`4` bias persist across every positional residue `mod 2, 3, 4, 5` (repeat distance `gcd = 1`), ruling out polyalphabetic or running-key encryption.

### Exhaustive Negative Results & Calibrated Unicity Proof

1. **13 Mexican 1871–1879 Sibling Keys:** Tested `corona1871`, `corella1872`, `garciaguerra1871`, `diezgutierrez1878`, `diezgutierrez1878b`, `patino1878`, `canales1878`, `charles1878`, `trevino1878`, `trevino1878b`, `trevino1879`, `enriquez1879`, and `mierteran1879` directly, digit-reversed, and across all 100 additive shifts `mod 100`. Max crib hits: `2/4` (`0` solutions).
2. **External 1876 Sibling Check (`Cat #11478`, Ceballos, 9 April 1876):** Inspected `exp. XI/481.4/10846`, PDF pp. 37–39 (`SEDENA_AH_XI_481_4_10846.pdf`, `12,360,819` bytes, SHA-256 `28dba66a5a2d36ea466abc87b739a84f790c783c637d60168d3808030f85f56c`). Its cipher tokens lie strictly in `3..25` (`3, 6, 8, 10, 13, 15, 17, 19, 20, 21, 23, 24, 25`), disjoint from Cat #11500's `4..98` table.
3. **Exhaustive Modular/Affine & 3-Row Grid Sweeps:** `0` hits across `(a*x + b) mod M` (`M = 25..44`, normal and digit-reversed, 9 Spanish alphabets). Simulated annealing over 3-row x 10-column War Ministry tables (`std27`, `std28`, `no_k_no_ntilde_25`, `no_k_with_ntilde_26`) yielded only noise (best quadgram average `-9.87`).
4. **Calibrated Pure-Spanish Dictionary Trie Beam Search (`14,210` verified Spanish words):**
   - **Positive controls (`29` tokens starting `llego`):** Recovered synthetic monoalphabetic (`+4.26`) and 5-letter homophonic (`+12.12`, exact plaintext recovered) controls cleanly.
   - **Cat #11500 across all models:** Strict monoalphabetic anchored on `llego` (`-42.39`; `0` parses with `71=m`; `-36.95` with `71=n`), homophonic `<=4` (`-23.61` with `71=m,4=o`; `-15.54` with `71=n,4=o`), column-8 vowels (`125` combos of `{8, 38, 98} ⊆ {a,e,i,o,u}`, best `-0.96`), null/separator deletion (`4` deleted `+2.84` nonsense; `8` deleted `0` parses), mixed 1-letter + 2-letter Spanish syllables (`+6.41` overfitted nonsense), 1-slip tolerance across all 28 positions (`-2.32` / `-3.85`), tail-only bypass (`pos 18..31`), and unconstrained key-shift after `llego` (`-4.42`) all failed to produce grammatical Spanish.
   - **Conclusion:** Without an external second Fuero telegram in the same 1876 key, `Cat #11500` is genuinely sub-unicity and closed honestly as `TRAFFIC_CARD_ONLY`.

---

## Part 2 — Full Break of the 3 Companion Ramírez 1876 Numerical Telegrams (`exp. XI/481.4/11632`, pp. 4, 9, 18–19)

To test pooling inside `exp. XI/481.4/11632`, all three remaining numerical cipher telegrams in the dossier — signed by **Teniente Coronel Francisco M. Ramírez** (Tula, Tamaulipas → Minister of War Ignacio Mejía) — were fully transcribed and solved (`692` tokens total, `37` distinct codes, `IC = 0.0685` on `p04+p09`).

### Recovered Key (`ramirez1876_key.tsv`)

Arbitrary 1–99 monoalphabetic substitution with 25 core letters covering **`676 / 692` tokens (`97.7%`)**, plus 12 rare single- or double-occurrence clerk slips/variants (`16` tokens total):

```text
a=96  b=5   c=9   d=72  e=83  f=94  g=61  h=49  i=38  j=27  l=4   m=10  n=17
ñ=8   o=81  p=22  q=15  r=12  s=13  t=14  u=1   v=44  x=20  y=18  z=2
```

### Proof of Key Disjointness from Cat #11500

- **0/6 agreement** with Fuero's contemporary pencil glosses: `18` is `y` in Ramírez vs `e` in Fuero; `44` is `v` vs `g`; `4` is `l` vs `o/a/v`; and Fuero's codes `33, 28, 71` never occur in Ramírez's 692-token corpus.
- **Structural difference:** Ramírez encodes `ll` as double `4, 4` (`gavillas`, `llegó`, `allá`), whereas Fuero encodes `ll` as a single digraph token `33`.

### Verified Readings (All Replayed Deterministically by `replay_cat11500.py`)

1. **PDF p. 4 (red folio `3`) — 3 January 1876, Tula, Tamaulipas (`155` tokens):**
   - **Normalized Spanish:** *Sé por conductos fidedignos que en las elecciones de gobernador del estado va a haber una revolución local; qué debo hacer, yo espero sus órdenes porque el domingo es probable haya algo aquí.*
   - **English summary:** Reports reliable intelligence of a planned local uprising during the state gubernatorial elections and requests orders before Sunday.
   - **Clerk slips noted verbatim:** `8` for `83` (`ñleciones`), `82`/`43`/`86` for `83` (`del estado`, `haber`), `16` for `12` (`hacer`), `68` for `38` (`domingo`).

2. **PDF p. 9 (red folio `8`) — 17 March 1876, Tula, Tamaulipas (`108` tokens):**
   - **Normalized Spanish:** *No cabe duda que mañana se reúnen gavillas de Martínez en hacienda Buenavista; salgo esta noche a impedirlo, respondo de buen éxito.*
   - **English summary:** Confirms bands under Martínez are gathering at Hacienda Buenavista the next day; Ramírez departs that night to stop them and guarantees success.
   - **Clerk slip noted verbatim:** `45` for `5` (`buen`).

3. **PDF pp. 18–19 (red folio `17`) — 30 April 1876, Tula, Tamaulipas (`429` tokens):**
   - **Normalized Spanish:** *El veintiséis llegó a Victoria Licenciado Díaz Gutiérrez de Matamoros, tuvo conferencia con General Díaz, trajo armamento y parque, ignoro el número; dice va a ponerse a cabeza de sublevados de la Huasteca; cuenta que se pronunciarán en San Luis [nombres parciales/garbled: ... Arriaga, Jacobo ..., Matías Fernández]. Ayer mandé exploradores que vigilen puntos por donde debe pasar el armamento para aprehenderlo. Todos los pueblos piden fuerza. Mañana salgo para Morelos donde está reunión de sublevados.*
   - **English summary:** Reports Lic. Díaz Gutiérrez arrived at Ciudad Victoria from Matamoros on 26 April after meeting Porfirio Díaz, bringing arms and ammunition to lead insurgents in the Huasteca and announcing planned uprisings in San Luis Potosí; Ramírez dispatched scouts to intercept the arms shipment and leaves for Morelos the next day. (Ministerial endorsement on p. 19: *"Enterado de su parte en cifra. Se aprueban sus disposiciones. Mejía."*)
   - **Clerk variants/slips noted verbatim:** non-core slips/variants `48` for `v/b` (`veintiséis`, `debe`), `41` for `81` (`tuvo`), `43`/`93` for `83` (`conferencia`, `ponerse`, `reunión`), `47` for `44` (`va`), `84` for `38` (`Arriaga`), `31` for `13` (`todos`), split `8-1` for `81` (`esploradores`); raw-ink core-letter clerk slips preserved verbatim in `raw_core_decode`: `licenriado` (`12` for `9` in *licenciado*), `conoeneral` (`81` for `61` in *con General*), `desqlevados` / `cueqta` (`15` for `1`/`17` in *de sublevados* / *cuenta*), `seprronciaran` (extra `12` for `81` in *se pronunciarán*), and `fernardez` (`12` for `17` in *Fernández*).

## Verification

Run self-contained deterministic verification:

```bash
python -B replay_cat11500.py
python -B verify_cat11500.py
```

## License & Attribution

Licensed under the **MIT License** (`LICENSE`). Transcription, statistical cryptanalysis, positive-control unicity calibration, and companion Ramírez 1876 decryption assisted by Google Gemini (via Google Antigravity); primary archival scans are owned by AHSEDENA / Memórica México (linked above, not redistributed).
