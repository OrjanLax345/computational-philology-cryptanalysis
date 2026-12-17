# Cyphersolver Submission Packet — `tellez1913` (Catalogue 1468): Completing the División del Bravo Syllabary (`+24` Active Entries), Held-Out `DLXXIII.1.29.12-30`, and Cracking the Missed 10 July 1913 Letter (`DLXXIII.1.30.15-49`, `Clave #10` = `-1` Shift)

## 1. Prior-Work & Relationship to `targets/tellez1913/`
- **Destination target:** `targets/tellez1913/` (catalogue 1468; PR `#905`, Andrew Beling, 18–22 Nov 2026), currently listed as **`in progress (decoded, not read; no page)`** with:
  - `DLXXIII.1.32.5-41` (14 Oct 1913): `7 of 16` cipher words read under `candidate15.tsv` (`78` entries);
  - `DLXXIII.1.32.6-41` (15 Oct 1913): `3 of 29` cipher words read under `candidate15.tsv`;
  - `DLXXIII.1.32.3-41` (8 Oct 1913): used only for 13 training values, no continuous reading published;
  - `NOTES.md` line 77 explicitly records: **`"(an earlier test on a 10 July letter missed)"`** (referring to **`DLXXIII.1.30.15-49`**).
- **What is new here:**
  1. **24 new active syllabary values** (beyond `targets/tellez1913/candidate15.tsv`, with zero `0`-occurrence entries) that bring **`1.32.5-41`**, **`1.32.6-41`**, and **`1.32.3-41`** to continuous Spanish readings.
  2. **Brand-new held-out sibling telegram `DLXXIII.1.29.12-30`** (Fernando González -> Gen. Guillermo Rubio Navarrete, 1913, completely unglossed and absent from `targets/tellez1913/`), independently confirming 10 of the newly added values (`23=l, 25=ll, 52=z, 63=ca, 89=ga, 110=lo, 111=lu, 120=no, 154=so, 249=cincuenta`) in fluent Spanish (`MONCLOVA`, `MIL CIENTO CINCUENTA`, `CASSO LÓPEZ`, `SALTILLO`, `CIENTO RECLUTAS`, `GANÓ`).
  3. **Exact structural solution to why the 10 July 1913 letter (`DLXXIII.1.30.15-49`) missed:** it uses **`Clave #10`**, in which **every syllable and word code `>= 51` is an exact `-1` index shift** of the División del Bravo `1..255` syllabary (`52..255` -> `51..254`; **`46/46` overlapping codes match `-1` with zero exceptions**), paired with a shifted letter block `1..50`. Applying `Clave #10` cleanly decodes the unglossed Paragraph 3 (`177` tokens, `key_perm z = +6.35σ`, `char_perm z = +12.96σ`).

## 2. Mechanical Key Hygiene & Attestation Splits (Gate 2)
Full per-entry attestation tables (all `0`-occurrence keys pruned):
- [`tellez1913_active_key_attestation.tsv`](../../early_modern_wave3/data/tellez1913_active_key_attestation.tsv)
- [`clave10_1_30_15_49_attestation.tsv`](../../early_modern_wave3/data/clave10_1_30_15_49_attestation.tsv)

| Table | Documents Covered | Total Tokens | Active Entries (`count >= 1`) | Attested `>= 2×` | Singletons (`1×`) | Zero-Occ Dropped |
|---|---|---:|---:|---:|---:|---:|
| **División del Bravo (unshifted)** | `1.32.5-41`, `1.32.6-41`, `1.32.3-41`, `1.29.12-30` | `279` | **`85`** (`24` new vs `candidate15.tsv`) | **`55`** | **`30`** | `19` pruned |
| **`Clave #10` (`-1` shifted)** | `1.30.15-49` (Paragraph 3, 10 Jul 1913) | `177` | **`83`** (`46/46` `>=51` exact `-1` shift) | **`45`** | **`38`** | `36` pruned |

### The 24 New Active Entries Beyond `targets/tellez1913/candidate15.tsv`
`13=d (1×)`, `23=l (4×)`, `25=ll (1×)`, `42=x (1×)`, `52=z (2×)`, `63=ca (1×)`, `89=ga (3×)`, `92=gu (2×)`, `99=im (1×)`, `109=li (1×)`, `110=lo (2×)`, `111=lu (1×)`, `119=ni (4×)`, `120=no (1×)`, `130=or (1×)`, `137=pi (1×)`, `138=po (1×)`, `152=se (1×)`, `153=si (4×)`, `154=so (1×)`, `195=fuerza (4×)`, `206=noticia (1×)`, `215=rebeldes (1×)`, `249=cincuenta (1×)` (plus `255=ciento` vs `cien` in `candidate15.tsv`, directly attested by `114-23-255-249` = `mil ciento cincuenta` in `1.29.12-30`).

## 3. Document-by-Document Raw Decodes, Readings & Visual Ink Notes (Gates 3–5)

### A. `DLXXIII.1.32.5-41` (14 Oct 1913, Rubio -> Téllez; `53` tokens, unglossed, `100.0%` forward re-encryption)
- **Raw unedited decode:** `materialdoreparacion | lareparacion | laredo | deesaplaza | trenreparacion | conpletamentedestruida | desviasen | puentes`
- **Reading (`⟦ ⟧` = cipher):** *Hónrome en comunicarle carecer de ⟦material de [raw `74=do`, slip for `72=de`] reparación⟧ suficiente para llevar ⟦la reparación⟧ hasta ⟦Laredo⟧. Yo trabajaré con toda actividad día y noche, pero ruego a usted que ⟦de esa plaza⟧ parta otro ⟦tren [de] reparación⟧. He tenido el tráfico al sur interrumpido y la línea telegráfica ⟦conpletamente destruida⟧; por esta razón carecía de comunicaciones. Antier quedó la vía lista y ayer noche el telégrafo. Repararé la vía haciendo ⟦desvías en⟧ vez de ⟦puentes⟧ y espero que pronto restableceremos el tráfico. Respetuosamente, Guillermo Rubio.*
- **Visual note:** Crisp blue typewriter ribbon, zero glosses; `72-34-170-34-78` literally spells `de-s-via-s-en` (followed by clear `vez de`), i.e., `desvías [for desvíos] en vez de puentes`.

### B. `DLXXIII.1.32.6-41` (15 Oct 1913, Rubio -> Jefe Div. Bravo; `103` tokens, unglossed, `100.0%` forward re-encryption)
- **Raw unedited decode:** `estadestruida | fuerza | mande | relevara | detenida | propiopara | rodriguezmarchalaredosin | relevo | esimposible | elementos | quedosin | maniobrar | fuerzaenpleada | amagado | marcha | auxilio | fuerzas | rebeldes | reconstrucion | temo | sinnoticias`
- **Reading:** *Hónrome comunicar a Ud. que la vía ⟦está destruida⟧ a Rodríguez. ⟦Fuerza⟧ que ⟦mandé⟧ para que ⟦relevara⟧ destacamento Rodríguez está ⟦detenida⟧ en Mesa. Ya mandé ⟦propio para⟧ decir a ⟦Rodríguez marcha [for marche a] Laredo sin⟧ esperar ⟦relevo⟧. Creo que tráfico ⟦es imposible⟧ con nuestros ⟦elementos⟧, pues yo ⟦quedo sin⟧ poder ⟦maniobrar⟧ a causa de tener toda ⟦fuerza enpleada⟧ [en] reparación. Si está Ud. ⟦amagado⟧ suplícole ⟦marcha [for marche]⟧ yo con ⟦auxilio⟧; con ⟦fuerzas⟧ [de] Lampazos destrocemos ⟦rebeldes⟧ y después es fácil ⟦reconstrución⟧, pues ⟦temo⟧ quedar ⟦sin noticias⟧ de Ud. Resp., G. Rubio.*
- **Visual note (Gate 3):** Handwritten ink on p. 1 line 8 (`es imposible`) writes `9-25-14` (cursive `25`/`23` loop — if read strictly as `25=ll`, it is a 1-digit slip for `23=l`; on p. 2 line 1 `32-23-14-7-71` clearly uses `23=l`). On p. 1 line 10 `maniobrar` uses a cursive `30` (`o`) that resembles `32`.

### C. `DLXXIII.1.32.3-41` (8 Oct 1913, Téllez -> Rubio; `95` core tokens verified; `3` numeral/word codes left open)
- **Visual note (Gate 3 — Prior Gloss Disclosure):** Page 1 lines 4–5 carry a **faint contemporary pencil gloss** only over the first half of Run 2 (`Gral`, `que ... Bravo munguia evacuaron Torreon toda la`). Everything from `MONTERREY` onward across both pages is completely unglossed. Typewriter faded `9` in `92` (`gu`, p. 1 line 5) and faint `0` in `130` (`or`, p. 1 line 8); left margin of p. 2 line 5 clips `[81]` before `135 145` (`[es]pere`). Three isolated higher codes (`237`, `227`, `167`) plus `72-115-148-34` (`de mo ro s`?) are left explicitly open.
- **Raw unedited decode (12 core runs):** `graltrucy | quegralsbravomunguiaevacuarontorreotodalaguarnicion | monterrey | aagraltrucy | ba | lasfuerzasdetorre | sereorganizaran | plazaevacuadarecuperandolaatodacosta | trucy | viene | torreon | pere`
- **Reading:** *[...] Como este Cuartel Gral. dirigía la marcha de columna ⟦Gral. Trucy⟧, tuvo conocimiento oportunamente ⟦que Grals. Bravo [y] Munguía evacuaron Torreó[n] toda la guarnición⟧ y se dirigían a ⟦Monterrey⟧. Anticipadamente todo el Gral. Ocaranza se incorporó ⟦a [a] Gral. Trucy⟧ marcha⟦ba⟧ [en] combinación como movimiento iniciado por ⟦las fuerzas de Torre[ón]⟧. Dispuse que todas estas fuerzas ⟦se reorganizaran⟧ y volvieran [a] la ⟦plaza evacuada recuperándola a toda costa⟧. Reforcé columna ⟦Trucy⟧ con `[237]`-cientos `[227]` Primer Batallón e igual núm. `[147-167-148]`. A la vez fuerzas de Chihuahua que derrotaron partidas de bandoleros en Camargo ⟦viene[n]⟧ sobre ⟦Torreón⟧. Mis determinaciones fueron aprobadas por la Sría. de Guerra y la operación `[72-115-148-34]` solamente se suspenderá unos días. En consecuencia de todo esto [es]⟦pere⟧ Ud. tropas. — Téllez.*

### D. `DLXXIII.1.29.12-30` (1913, Fernando González -> Rubio; `28` core tokens, **100% unglossed, NEW held-out sibling**)
- **Raw unedited decode:** `monclova | milcientocincuenta | cassolopez | saltillo | cientoreclutas | gano`
- **Reading:** *No sé una palabra del `[191]` [que] tuvo la bondad de anunciarme su entrada a ⟦Monclova⟧ a raíz [...] después ha hecho mutis y ni siquiera sé de los ⟦mil ciento cincuenta⟧ hombres [que] le prestó ⟦Casso López⟧ [en] el ⟦Saltillo⟧ a cambio de `[239]`-⟦ciento[s] reclutas⟧ que dejó a nuestro cuidado, y que son probablemente los que ⟦ganó⟧ esa jornada de Téllez. Solo sé que ha venido reparando vía [...]. — Fernando González.*
- **Open codes honestly flagged:** `[191]` (title/person code) and `[239]` (single-digit multiplier before `255=ciento`).

### E. `DLXXIII.1.30.15-49` (10 July 1913, Téllez -> Rubio, **`Clave #10` = exact `-1` shift**, Paragraph 3: `177` tokens verified, unglossed)
- **Key discovery:** Every syllable and word code `>= 51` equals `(División del Bravo code) - 1` (`46/46` exact matches; `0` exceptions), e.g., `67=co` (`68-1`), `71=de` (`72-1`), `106=la` (`107-1`), `112=me` (`113-1`), `144=re` (`145-1`), `214=rebeldes` (`215-1`), `254=ciento` (`255-1`), `255=mil`.
- **Visual ink notes (Gate 3):**
  1. Line 3 of para 3 (`comprometemos`) physically types `67-25-30-147-112-158-114-35` (`158` = `tan`, 1-digit clerk slip for `159` = `te`, giving raw `comprometanmos` -> `comprometemos`).
  2. Line 9 of para 3 (`mayor 71-24-254-35-255-134-153-35`) physically types `24` (`n`, underlined in pencil on the scan) before `254-35-255` (`cientos mil pesos`), raw `dencientosmilpesos` (likely clerk slip/omission before `cientos`, left explicitly flagged).
  3. Several shorter interleaved runs in para 3 (e.g., `72-102` = `dije`, `134-140-124-35-...` = `pequeñas ...`, `2-7-31-100-76-34-142-85-67-77-34-144-...` = `abrir el tráfico entre Laredo y Monterrey`) and Paragraphs 1–2 on pp. 1–2 decode under the exact same `Clave #10` table and are ready for full-letter extension.
- **Raw unedited decode (27 verified runs of para 3):** `comprendera | esbastante | micolumnapues | comprometanmos [158 for 159] | contestoqueyalo | austed | meayudara | delgobierno | interrumpan | necesita | deunefectomoralmuygrande | loseeuu | paraeltesoro | entraran | recaudacion | dencientosmilpesos | desmoralizaciondelosrebeldes | conviccion | movimientos | nollevan | plan | no | yaseanflanqueantes | envolventes | agotan | noresuelvenlasituacion | llegararodriguez`
- **Null controls (`es16_lm.npz`, `N = 2,000`):** Pooled unshifted 4 telegrams `char_perm z = +14.81σ` (`p = 0.0005`); `Clave #10` `1.30.15-49` para 3 `key_perm z = +6.35σ`, `char_perm z = +12.96σ` (`p = 0.0005`).
