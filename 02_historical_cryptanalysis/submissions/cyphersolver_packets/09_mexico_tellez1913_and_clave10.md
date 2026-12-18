# Cyphersolver Submission Packet — `tellez1913` (Catalogue 1468): Completing the División del Bravo Syllabary (`+24` Active Entries), Held-Out `DLXXIII.1.29.12-30`, and Cracking the Missed 10 July 1913 Letter (`DLXXIII.1.30.15-49`, `Clave #10` = `-1` Shift)

> **Amended 18 Dec 2026 (post-Round-14 native-scan red-team audit):** Includes complete line-by-line group transcriptions for `1.29.12-30`, `1.32.3-41` (both sheets), and `1.30.15-49` (Paragraph 3, all 33 runs); retracts the earlier "100.0% forward re-encryption" claim on `1.32.6-41` (`oct15`) to record all 6 ink-verified clerk slips (`39` for `30` 3×, `32` for `30`, `25` for `23`, `64` for `69`); corrects `130=or -> 131=or` (typed `13 1`), `1.32.3-41` p.2 L5 `no espere`, `de Matamoros`, and `1.29.12-30` `ENFERMOS` + `112 5 34 34` (`MAASS`); gives exact per-value provenance for all 24 new entries; and compares both `DLXXIII.1.28.8-23` (3×9 grid) and `DLXXIII.1.29.15-30` (Zacatecas `"ALFAVETO. / SILABAS."` `+14` template).

## 1. Prior-Work & Relationship to `targets/tellez1913/`
- **Destination target:** `targets/tellez1913/` (catalogue 1468; PR `#905`, Andrew Beling, 18–22 Nov 2026), currently listed as **`in progress (decoded, not read; no page)`**.
- **What is new here:**
  1. **24 new active syllabary values** beyond `targets/tellez1913/candidate15.tsv` (zero `0`-occurrence entries) bringing `1.32.5-41`, `1.32.6-41`, and `1.32.3-41` to continuous Spanish readings.
  2. **Held-out sibling telegram `DLXXIII.1.29.12-30`** (Fernando González -> Gen. Guillermo Rubio Navarrete, 1913, 34 tokens in 8 runs, 100% unglossed, absent from `targets/tellez1913/`).
  3. **Exact solution to the missed 10 July 1913 letter (`DLXXIII.1.30.15-49`, `Clave #10`):** every syllable/word code `>= 51` is an exact **`-1` shift** of División del Bravo (`46/46` exact matches, `0` conflicts on Paragraph 3 alone; `48/48`, `0` conflicts including Para 2 `194=fuerza` and p.2 L1 `137=po`).
  4. **Period sheet comparison:** `DLXXIII.1.28.8-23` (1 page) is a 3×9 Polybius coordinate grid (`Clave Nº 10 - Con Sria Gobernación`); the actual `"ALFAVETO. / SILABAS."` sheet in Fondo DLXXIII is **`DLXXIII.1.29.15-30`** (CEHM `137828`, Zacatecas Governor's table), which matches División del Bravo with `+11..+15` in the syllables (`118 OR -> 131 or`) and an **exact `+14` shift across all 5 overlapping military word codes** (`181->195 FUERZA`, `184->198 GENERAL`, `189->203 MARCH`, `192->206 NOTICIA`, `201->215 REBELDES`, and `+13` into `Clave #10`: `179->192 DESTAC`, `185->198 GUERRA`, `208->221 SECRETARIA`).

## 2. Mechanical Key Hygiene & Per-Value Provenance (Gate 2)
Full per-entry attestation tables (all `0`-occurrence keys pruned):
- [`tellez1913_active_key_attestation.tsv`](../../early_modern_wave3/data/tellez1913_active_key_attestation.tsv)
- [`clave10_1_30_15_49_attestation.tsv`](../../early_modern_wave3/data/clave10_1_30_15_49_attestation.tsv)

### Honest Per-Value Provenance of All 24 New Active Entries (+ `255=ciento`)
- **Cross-confirmed in `>= 2` unshifted División del Bravo telegrams (8 entries):** `23=l` (`32.6`, `29.12`), `52=z` (`32.6`, `29.12`), `89=ga` (`32.6`, `32.3`, `29.12` + Clave10), `92=gu` (`32.6`, `32.3` + Clave10), `119=ni` (`32.6`, `32.3`), `120=no` (`32.3` p.2 L5, `29.12` + Clave10), `154=so` (`32.3` p.1 L11, `29.12` + Clave10), `195=fuerza` (`32.6`, `32.3` + Clave10 Para 2).
- **Single unshifted telegram, independently confirmed at `-1` in `Clave #10` `1.30.15-49` (8 entries):** `63=ca` (`29.12` + C10 `62`), `109=li` (`32.6` + C10 `108`), `110=lo` (`29.12` + C10 `109`), `111=lu` (`29.12` + C10 `110`), `138=po` (`32.6` + C10 `137` p.2 L1), `152=se` (`32.3` + C10 `151`), `153=si` (`32.6` + C10 `152`), `215=rebeldes` (`32.6` + C10 `214`).
- **Single unshifted telegram, NOT yet seen in `1.30.15-49` Para 3 (8 entries — explicitly flagged single-doc):** `13=d` (`32.6`), `25=ll` (true `ll` only in `29.12`; clerk slip `25` for `23` in `32.6`), `42=x` (`32.6`), `99=im` (`32.6`; Zacatecas `86+13=99`), **`131=or`** *(fixed from `130`! `32.3` `13 1`; Zacatecas `118+13=131`)*, `137=pi` (`32.6`; Zacatecas `125+12=137`), `206=noticia` (`32.6`; Zacatecas `192+14=206`), `249=cincuenta` (`29.12`; immediately precedes `250=sesenta`).
- Plus **`255=ciento`** (vs `cien` in `candidate15.tsv`, directly attested by `114 23 255 249` = `mil ciento cincuenta` in `1.29.12-30` and `254` in `Clave #10`).

## 3. Scan-Verified Audit of `DLXXIII.1.32.6-41` (`oct15`, 103 Cipher Tokens)
Native 2× scan inspection confirms all **6 ink clerk slips** on `1.32.6-41` (retracting our earlier "100.0% forward re-encryption" claim) AND catches 1 blind-reader misread in `targets/tellez1913/oct15.runs` line 15:

| Run | Scan Pos | `oct15.runs` | True Ink on Scan | Literal Key Decode | Editorial Word | Note |
|---:|---|---|---|---|---|---|
| 6 | p.1 L6 | `32 33 39 137 39 133 4` | `32 33 39 137 39 133 4` | `prupiu para` | `propio para` | Clerk slip `39` for `30` (2×) |
| 7 | p.1 L6 | `33 39 13 ...` | `33 39 13 ...` | `rudriguez...` | `Rodríguez` | Clerk slip `39` for `30` (3rd on L6) |
| 7 | p.1 L7 | `107 ? 74 153` | `107 145 74 153` | `laredo sin` | `Laredo sin` | `145` crossed by ascender of `Esperar` |
| 9 | p.1 L9 | `81 99 138 153 9 25 14` | `81 99 138 153 9 25 14` | `es imposiblle` | `es imposible` | Clerk slip `25` for `23` |
| 11 | p.1 L11 | `? 74 153 26` | `141 74 153 26` | `quedo sin` | `quedo sin` | `141` overlapped by descender of `Nuestros` |
| 12 | p.1 L11–L12 | `112 119 32 9 33 ? ?` | `112 119 32 9 33 5 / 33` | `manipbrar` | `maniobrar` | Clerk slip `32` for `30` (clearly `32` in ink) |
| 15 | p.2 L3 | `203 ?` (`visual2`: `203 40`) | `203` + clear `yo.` | `marcha` + `yo.` | `marcha yo` | Clear Spanish `yo.` (cf. `pues yo` p.1 L10) -> true count `103`, not `104` |
| 19 | p.2 L5–L6 | `145 ? 34 38 33 39 67` | `145 64 34 38 33 39 67` | `re[64]strucion` | `reconstrución` | Clerk slip `64` for `69` (`con`) |

## 4. Scan-Verified Line-by-Line Group Transcriptions

### A. `DLXXIII.1.29.12-30` (1913, Fernando González -> Rubio; `34` tokens in 8 runs, 100% unglossed)
```text
p1 L3-L4 | 191 112 5 34 34        -> [191]maass          (Zacatecas +14 predicts 191=CORONEL -> "del [Coronel] Maass")
p1 L4    | 115 26 8 110 165       -> monclova
p1 L5    | 114 23 255 249         -> milcientocincuenta
p1 L6    | 63 34 154 110 135 52   -> cassolopez
p1 L6    | 151 23 161 25 30       -> saltillo
p1 L6-L7 | 239 255 34             -> [239]cientos        (followed by clear "ENFERMOS")
p1 L7    | 145 8 111 158 34       -> reclutas
p1 L8    | 89 120                 -> gano
```
- **Reading:** *No sé una palabra del `[191]` ⟦Maass⟧ [que] tuvo la bondad de anunciarme su entrada a ⟦Monclova⟧ ... y ni siquiera sé de los ⟦mil ciento cincuenta⟧ hombres que le prestó ⟦Casso López⟧ el ⟦Saltillo⟧ a cambio de `[239]`-⟦cientos⟧ enfermos ⟦reclutas⟧ que dejó a nuestro cuidado, y que son probablemente con los que ⟦ganó⟧ esa jornada de Téllez...*

### B. `DLXXIII.1.32.3-41` (8 Oct 1913, Téllez -> Rubio; both sheets `.0001` & `.0002`, `112` tokens in 16 runs)
*(Prior gloss disclosure: p.1 L4–L5 carry a faint contemporary pencil gloss over only the first half of Run 2; everything from `MONTERREY` onward across both sheets is unglossed.)*
```text
p1 L5     | 198 38 150 8 49                                                                     -> graltrucy
p1 L6-L7  | 141 198 34 9 143 171 116 26 95 5 14 165 70 4 149 163 35 14 30 26 69 163 71 107 [9]2 55 119 67 -> quegralsbravomunguiaevacuarontorreoncontodalaguarnicion
p1 L7     | 115 26 160 33 145 49                                                                -> monterrey
p1 L8     | 5 5 198 38 33 39 8 49                                                               -> aagraltrucy
p1 L8-L9  | 57 23                                                                               -> bal (23 slip for 26 n -> marchaban)
p1 L9-L10 | 107 34 195 34 72 163 35 14 30 26                                                    -> lasfuerzasdetorreon
p1 L10    | 152 145 13 1 89 119 176 144                                                         -> sereorganizaran (131=or typed "13 1")
p1 L11    | 154 145                                                                             -> sore (= so[b]re)
p1 L11    | 32 107 176 14 165 70 7 71 145 70 135 144 74 107 5 163 71 68 34 158                  -> plazaevacuadarecuperandolaatodacosta
p1 L12    | 37 150 8 49                                                                         -> trucy
p1 L12    | 237 255 34 227                                                                      -> [237]cientos[227]
p2 L1     | 147 167 148                                                                         -> ri[167]ro (open)
p2 L2     | 169 78 14                                                                           -> viene
p2 L2     | 163 33 145 30 26                                                                    -> torreon
p2 L3-L4  | 72 112 158 115 148 34                                                               -> dematamoros ("y la operación de Matamoros")
p2 L5     | 120 81 135 145                                                                      -> noespere ("no espere Ud. tropas." — unclipped!)
```

### C. `DLXXIII.1.30.15-49` (`Clave #10`, 10 July 1913, Téllez -> Rubio; Paragraph 3 all 33 runs, `231` tokens)
```text
p1 P3.L1      | 67 25 30 144 24 71 142                                                  -> comprendera
p1 P3.L1      | 79 7 55 158 159                                                         -> esbastante
p1 P3.L2      | 113 67 110 25 116 139 79                                                -> micolumnapues
p1 P3.L2-L3   | 134 140 124 35 192 112 24 162 35                                        -> pequeñasdestac[a]mentos
p1 P3.L3      | 67 25 30 147 112 158 114 35                                             -> comprometanmos (158 slip for 159)
p1 P3.L3      | 72 102                                                                  -> dije
p1 P3.L3      | 4 106 221 198                                                           -> alasecretariaguerra
p1 P3.L4      | 68 159 35 162 140 172 109                                               -> contestoqueyalo
p1 P3.L4      | 6 38 35 159 10                                                          -> austed
p1 P3.L4-L5   | 112 6 42 37 70 142                                                      -> meayudara
p1 P3.L5      | 10 76 90 58 78 119                                                      -> delgobierno
p1 P3.L5-L6   | 2 7 31 100 76 34 142 85 67 77 34 144 106 144 73 42 114 24 159 31 144 42 -> abrireltraficoentrelaredoymonterrey
p1 P3.L6      | 99 159 31 149 25 131 24                                                 -> interrumpan
p1 P3.L6-L7   | 117 63 152 157                                                          -> necesita
p1 P3.L7      | 71 37 24 12 84 9 162 114 142 21 115 42 16 143 71                        -> deunefectomoralmuygrande
p1 P3.L7-L8   | 76 81 34 143 102 147                                                    -> elextranjero
p1 P3.L8      | 109 35 11 13 36 38                                                      -> loseeuu
p1 P3.L8-L9   | 227 65 131 142 76 159 153 147                                           -> [227][65]paraeltesoro
p1 P3.L9      | 77 34 142 143                                                           -> entraran
p1 P3.L9      | 112 35 25 55 71 251 34 145 79                                           -> mesmasde[251]t[145]es
p1 P3.L9-L10  | 144 62 37 70 66                                                         -> recaudacion
p1 P3.L10     | 71 24 254 35 255 134 153 35                                             -> dencientosmilpesos (24 underlined)
p1 P3.L10-L11 | 71 35 114 142 108 175 66 71 109 35 214                                  -> desmoralizaciondelosrebeldes
p1 P3.L13     | 68 168 9 64 29 24                                                       -> conviccion
p1 P3.L13     | 114 168 113 77 162 35                                                   -> movimientos
p1 P3.L13     | 119 23 13 165                                                           -> nollevan
p1 P3.L13     | 30 106 24                                                               -> plan
p1 P3.L14     | 119                                                                     -> no
p1 P3.L14-L15 | 172 151 53 14 106 24 140 53 159 35                                      -> yaseanflanqueantes
p1 P3.L15     | 77 170 21 167 159 35                                                    -> envolventes
p1 P3.L15     | 6 90 158                                                                -> agotan
p1 P3.L16     | 119 144 155 76 167 106 152 163 4 66                                     -> noresuelvenlasituacion
p1 P3.L16-L17 | 23 13 88 31 6 147 10 146 91 12 49                                       -> llegararodriguez
```
- **Exact `-1` shift verification (`code >= 51`):** `46/46` exact matches (`0` conflicts) on Paragraph 3; `48/48` (`0` conflicts) including Para 2 L6 `194=fuerza` and p.2 L1 `137=po`.
