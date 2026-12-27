# Catalogue #10743 — Decipherment Report (`CEHM-Carso, XXI.1.112.1`, 21 April 1913)

- **Catalogue entry:** `#10743` — De la Garza to Carranza, number groups in a report from La Purísima
- **Archival source:** Centro de Estudios de Historia de México Carso, Fundación Carlos Slim (CEHM-Carso), Fondo XXI (*Manuscritos del Primer Jefe del Ejército Constitucionalista, Venustiano Carranza*), shelfmark **`XXI.1.112.1`**, [record 5689](https://www.cehm.org.mx/Buscador/FichaBasica/5689?Tipo=A), 4 handwritten pages (`XXI.1.112.1.0001.jpg`–`0004.jpg`)
- **Sender / Recipient:** Signed **`P. A. de la Garza.`** (**Pablo A. de la Garza**, 1876–1932; Constitutionalist commander, later Brigadier General, Provisional Governor of Nuevo León 1915–1917, and Attorney General of the Republic 1917–1918) → **Sr. Gobernador Constitucional D. Venustiano Carranza, P. Negras [Piedras Negras, Coahuila]**
- **Place / Date:** **Rancho La Purísima**, **21 April 1913** (26 days after the Plan de Guadalupe)
- **Publication status:** Both the coded plaintext and the April 1913 key are unpublished. The CEHM catalogue synopsis notes *"Contiene partes en clave"* without translating the coded words, and no decipherment appears on any of the four archival scans or in checked catalogues/editions (DECODE, HCPortal, Cryptiana, HistoCrypt, Cryptologia).
- **Method:** Ciphertext-only with respect to key material (clear-text Spanish letter body, sender, recipient, and date are present on the scans; no key sheet or contemporary decipherment exists).
- **Verdict:** **Decoded — `18/18` code groups (`100.0%` strict as-sent count; `0` slips; `0` editorial digit repairs; `0` holes).**
- **Attestation split:** **`12` active key entries = `5` attested `>= 2×` (`53`×3, `66`×2, `91`×2, `96`×2, `99`×2; covering `11/18 = 61.1%` of tokens) + `7` singletons (`1×`: `51, 58, 61, 80, 87, 97, 98`; covering `7/18 = 38.9%` of tokens); `0` zero-occurrence entries; `0` contradictions.**
- **Short-text disclosure:** The key rests on one 18-group letter (`7/12` codes occur once, and no second document in this exact April 1913 table was found across Fondo XXI or `CMXV.16.1557.1`). Validation rests on six exact cross-page/within-run repetition locks (including the exact 3-code cross-page palindrome `96-53-99` `ASE` ↔ `99-53-96` `ESA`), analytical coincidence probability `p = 1.76 × 10⁻⁷` (`IC^6`) / `1.89 × 10⁻⁷` (letter-specific), `0/100,000` hits in two independent Monte Carlo null controls, and unique `1/19,266` resolution in an exhaustive verb × northeast-Mexico-river domain test.
- **Attribution:** Google Gemini (via Google Antigravity) — Scoped MIT License.

---

## 1. Paleographic Audit (`5×`–`6×` Native-Resolution Ink Verification)

All four CEHM scans (`1770×2864` through `1767×2828` px) were inspected in full; cipher groups appear exclusively on Page 1 (line 8: Runs 1 and 2) and Page 2 (lines 21–22: Run 3). Every one of the 18 code groups (36 digits) was cropped and inspected side by side at `5×`–`6×` magnification against unambiguous numerals written by the same hand on the same leaves.

### Two Key Ink Findings

1. **Correction of `catalogue.json` tentative `67` → `61` (`G08`, Page 1, Run 2, pos. 4):**
   - `catalogue.json` tentatively transcribed Run 2 as `91-58-66-67-87`.
   - At `5×`–`6×` magnification, the second digit of `G08` is an unmistakable **plain uncrossed `1`** with the writer's characteristic upper-left entry hook and clean open straight diagonal stem—matching every other `1` in this hand (`G01 = 51`, `G05 = 91`, `G14 = 91`, p. 1 `12` directly above Run 2, p. 1 `18`, and p. 1 date `21`).
   - Every unambiguous `7` in the exact same hand—`G09 = 87` directly adjacent to `G08` on Page 1, and `G15 = 97` on Page 2—carries both a flat horizontal top bar and a prominent **mid-stroke horizontal crossbar**. `G08` has neither and reads **`61`** (`V` in `BRAVO`).

2. **Verification of `G16` as `80` rather than `81` (Page 2, Run 3, pos. 7):**
   - At `6×` magnification, compared side by side against `30x30` on the exact same page (`p. 2`, line 11) and `3,000` (`p. 4`, line 8), the second digit of `G16` is a **completely closed narrow oval `0`** with a rounded closed bottom and zero upper-left entry hook—an exact match to both `0`s in `30x30` and clearly distinct from every open diagonal hooked `1` (`51`, `91`, `61`, `12`, `18`, `21`).
   - Because `G16` is a singleton (`1×`) encoding `N` in `DE SABINAS`, the reading `80` (vs. the rejected alternative `81`) preserves all six repetition locks and changes no decoded letter.

3. **Additional stroke notes:**
   - `G02 = 96` (p. 1): the `6` is slightly heavier/re-inked in the lower loop, unambiguously `6`, matching `G07 = 66`, `G08 = 61`, `G13 = 96`, and `G17 = 66`.
   - `G11 = 99` (p. 2): the second `9` has a slightly open upper-left loop entry but lacks both the crossbar of `7` (`87`, `97`) and the mid-waist bowl of `3` (`53` immediately adjacent as `G12`).
   - `G14 = 91` (p. 2): the curved loop touching the right side of the `1` is the descender of `p` in `por` on line 20 above, not part of the numeral.

### Verbatim Ciphertext Runs (18 Groups Total)

| Run | Page / Line | Clear-Text Frame | Verbatim Ciphertext | Raw Decode | Spanish Reading |
|---|---|---|---|---|---|
| **R1** | p. 1, l. 8 | `el dia 12 del actual` ... `el` | `51-96-53-99` | `PASE` | *pasé* |
| **R2** | p. 1, l. 8 | `el` ... `con nueve partidarios y dos caballos` | `91-58-66-61-87` | `BRAVO` | *Bravo* |
| **R3** | p. 2, ll. 21–22 | `Sigo mi marcha por el Rio` ... `. y al estar` | `98-99-53-96-91-97-80-66-53` | `DESABINAS` | *de Sabinas* |

---

## 2. Recovered April 1913 Homophonic Key (`key.tsv`)

The 18 groups draw from **12 distinct two-digit codes** in the range `51`–`99`, mapping deterministically (zero contradictions) onto **11 Spanish plaintext letters** with a single homophone pair for the high-frequency vowel **`A = {66, 96}`** (spaced by `+30`, consistent with 1911–1916 Mexican revolutionary two-digit homophonic substitution tables).

| Code | Letter | Occ. | Tier | Positions | Plaintext Context |
|---:|:---:|---:|---|---|---|
| `51` | **P** | 1 | `singleton` | R1:1 (p. 1) | **`P`**`ASE` |
| `53` | **S** | **3** | `>=2x` | R1:3 (p. 1), R3:3 (p. 2), R3:9 (p. 2) | `PA`**`S`**`E`, `DE `**`S`**`ABINA`**`S`** |
| `58` | **R** | 1 | `singleton` | R2:2 (p. 1) | `B`**`R`**`AVO` |
| `61` | **V** | 1 | `singleton` | R2:4 (p. 1) | `BRA`**`V`**`O` *(fixes catalogue `67`)* |
| `66` | **A** | **2** | `>=2x` | R2:3 (p. 1), R3:8 (p. 2) | `BR`**`A`**`VO`, `DE SABIN`**`A`**`S` *(homophone of `96`)* |
| `80` | **N** | 1 | `singleton` | R3:7 (p. 2) | `DE SABI`**`N`**`AS` *(closed oval `0`)* |
| `87` | **O** | 1 | `singleton` | R2:5 (p. 1) | `BRAV`**`O`** |
| `91` | **B** | **2** | `>=2x` | R2:1 (p. 1), R3:5 (p. 2) | **`B`**`RAVO`, `DE SA`**`B`**`INAS` |
| `96` | **A** | **2** | `>=2x` | R1:2 (p. 1), R3:4 (p. 2) | `P`**`A`**`SE`, `DE S`**`A`**`BINAS` *(homophone of `66`)* |
| `97` | **I** | 1 | `singleton` | R3:6 (p. 2) | `DE SAB`**`I`**`NAS` |
| `98` | **D** | 1 | `singleton` | R3:1 (p. 2) | **`D`**`E SABINAS` |
| `99` | **E** | **2** | `>=2x` | R1:4 (p. 1), R3:2 (p. 2) | `PAS`**`E`**, `D`**`E`**` SABINAS` |

- **Attestation summary:** `12` active entries = `5` attested `>= 2×` (`11/18 = 61.1%` of tokens) + `7` singletons (`7/18 = 38.9%` of tokens); `0` unused entries; `0` contradictions.

---

## 3. Full Four-Page Spanish Transcription & English Translation

### Raw Unedited Coded-Run Output
- **R1 (p. 1, l. 8):** `51-96-53-99` → **`PASE`**
- **R2 (p. 1, l. 8):** `91-58-66-61-87` → **`BRAVO`**
- **R3 (p. 2, ll. 21–22):** `98-99-53-96-91-97-80-66-53` → **`DESABINAS`**

### Complete Four-Page Spanish Transcription *(orthography and capitalization as written; decoded runs in bold brackets)*

> **[p. 1, headed `1.`, stamped `112`]**
> Rancho La Purísima 21 de Abril de 1913
> Sr. Gobernador Constitucional
> D. Venustiano Carranza.
> P. Negras
>
> Mi respetable Jefe:
>
> Conforme con su indicación el dia 12 del actual **[PASÉ]** el **[BRAVO]** con nueve partidarios y dos caballos y el dia 16 se nos unió el Tte. Sotero Cruz y al dia siguiente se separó llevándose 5 de nuestros hombres entre ellos á Juan Manuel Lozano Ex-Administrador de la Aduana de Guerrero, porque en realidad toda esa gente que ahora forma una partida de 18 hombres no persiguen nuestro ideal sinó que
>
> **[p. 2]**
> bajo la bandera de Carrancistas incendian roban y cometen toda clase de atropellos, principalmente á sus enemigos personales ó en política local Municipal.
>
> Sin embargo de la separacion de los cinco á que antes me refiero cuento ya con 22 hombres armados con Mausser, carabinas 30x30 y 44 y sigo reclutando y recogiendo armas municiones caballos y Monturas.
>
> Ayer me acerqué á la línea del F.C. Nacional y ví Federales en Huizachito á quienes no batí por su superioridad en número y elementos. Sigo mi marcha por el Rio **[DE SABINAS]**. y al estar medio organi-
>
> **[p. 3, headed `-2-`, stamped `112`]**
> zado el Regimiento pasaré á donde Ud. se encuentre á pasar una revista en su presencia, mientras tanto me ocupo como ya tuve la satisfaccion de decirle en organizarme y ademas en destruir las comunicaciones con el centro de la República.
>
> Tengo agotados mis recursos particulares y mucho le agradeceria me mandara algo de dinero para que mi gente vea que se le paga algo y al mismo tiempo para comprar armas y municiones, pues cuento con gente útil para esa Comision.
>
> Me permito acor-
>
> **[p. 4]**
> dar á la consideracion de Ud. al Sr. Jesús Ramirez Quintanilla persona que con bastante sacrificio y por la gran simpatía que tiene á nuestra causa logró conseguir 5 carabinas 30x30 y 4 Mausser y 3,000 cartuchos de aquellas y pasó con migo figurando como 2º Jefe del Cuerpo que organizo.
>
> Con los deseos vehementes de que se conserve Ud. bueno para bien de la Patria, quedo en espera de sus órdenes su adicto subordinado y amigo fiel
>
> **P. A. de la Garza.**

### English Translation

> Rancho La Purísima, 21 April 1913
> Constitutional Governor Don Venustiano Carranza, Piedras Negras
>
> My respected Chief:
>
> In accordance with your instruction, on the 12th of the present month **[I CROSSED]** the **[BRAVO / Rio Grande]** with nine partisans and two horses, and on the 16th Lieutenant Sotero Cruz joined us, separating the following day and taking 5 of our men with him, among them Juan Manuel Lozano, former Customs Administrator of Guerrero [Tamaulipas], because in truth all those people—who now form a band of 18 men—do not pursue our ideal, but instead under the banner of Carrancistas burn, rob, and commit every sort of outrage, chiefly against their personal enemies or in local municipal politics.
>
> Notwithstanding the departure of the five men to whom I refer above, I already have 22 men armed with Mausers and .30-30 and .44 carbines, and I continue recruiting and gathering arms, ammunition, horses, and saddles.
>
> Yesterday [20 April] I approached the line of the National Railway (*F.C. Nacional*) and sighted Federal troops at Huizachito, whom I did not engage owing to their superiority in numbers and matériel. I continue my march along the Río **[DE SABINAS]**, and once the regiment is half-organized I shall proceed to wherever you may be to pass in review before you; meanwhile I am occupied, as I already had the satisfaction of telling you, in organizing myself and furthermore in destroying communications with the center of the Republic.
>
> My private funds are exhausted and I would be very grateful if you could send me some money so that my men see they are being paid something, and at the same time to buy arms and ammunition, as I have capable men for that commission.
>
> I take the liberty of commending [*ink: acor-dar*] to your consideration Mr. Jesús Ramírez Quintanilla, a man who with considerable sacrifice and out of great sympathy for our cause succeeded in procuring 5 .30-30 carbines, 4 Mausers, and 3,000 rounds for the former, and crossed over with me, serving as second-in-command of the corps I am organizing.
>
> With fervent wishes that you remain in good health for the good of the Fatherland, I remain awaiting your orders, your devoted subordinate and faithful friend,
>
> **P. A. de la Garza.**

---

## 4. Historical & Geographical Verification

Every historical, prosopographical, and geographical detail locks together tightly:
1. **Sender identification:** The CEHM record tentatively entered `Garza, P. A. [?] de la`. The clear autograph signature `P. A. de la Garza.` identifies **Pablo A. de la Garza** (1876–1932), a lawyer and Piedras Negras judge who joined Carranza's Constitutionalist uprising in spring 1913 (26 days after the 26 March 1913 Plan de Guadalupe), organized northeast frontier units alongside Jesús Ramírez Quintanilla (later Lt. Col., 1st Brigade), and subsequently served as Brigadier General, Provisional Governor of Nuevo León (1915–1917), and Attorney General of Mexico (1917–1918).
2. **Named contemporaries:** **Sotero Cruz** (early Constitutionalist recruiter/partisan noted in Manuel W. González, *Con Carranza*), **Juan Manuel Lozano** (former Customs Administrator of Guerrero, Tamaulipas, on the Río Bravo just below Nuevo Laredo), and **Jesús Ramírez Quintanilla** (Constitutionalist officer active across northern Nuevo León, Coahuila, and Tamaulipas in 1913–1914; also attested in CEHM Fondo XXI records `4833`, `4853`, `5330`).
3. **Exact corridor geography (12–21 April 1913):**
   - **12 April 1913:** Crosses the **Río Bravo** (`PASÉ el BRAVO`) into the Guerrero / northern Nuevo León–Coahuila frontier with 9 partisans and 2 horses.
   - **20 April 1913:** Reconnoiters the **Ferrocarril Nacional** (Nuevo Laredo–Monterrey main trunk line) and spots Federal garrisons at **Estación Huizachito** (municipality of Anáhuac, northern Nuevo León, on the rail corridor between Nuevo Laredo and Lampazos).
   - **21 April 1913:** Marches along the **Río de Sabinas** (`por el Río DE SABINAS` — the Sabinas / Salado river corridor directly linking the Huizachito–Lampazos rail line with Coahuila and Carranza's headquarters at **Piedras Negras**).

---

## 5. Fondo XXI & Mexican 1913 Sibling Sweep

To test for an out-of-sample second document using this exact April 1913 key, we conducted a systematic sweep across both `dbourdeau/cyphersolver` and CEHM-Carso:
1. **Live `catalogue.json` (`8,463` entries):** Checked all `33` Fondo XXI / Carranza entries, all `19` open Mexican 1913 entries, and all open items carrying hyphenated two-digit runs. **Zero other open catalogue items share this key:**
   - `#11452` (`CEHM XXI.33.3538.1`, 29 March 1915, Veracruz → Tehuacán: `38 84 32 94 60 64 / 55 64`) uses a different table (`0` overlap).
   - `#11449` (`CEHM CCCLXXX.1.73`, 23 October 1914, Oaxaca: `18..69`) uses a different table.
   - `#1465` (`CEHM LXVIII-1`, `targets/gonzalez1913/key.tsv`, December 1913) overlaps only on code `58` with a different letter (`Q` vs. `R`).
2. **All 65 existing Mexican `targets/*/key.tsv` tables** in `dbourdeau/cyphersolver`: none match this April 1913 key.
3. **CEHM-Carso online archive (`Buscador`) & `CMXV.16.1557.1`:** Queried CEHM for `partes en clave`, `en clave`, `cifrado`, `clave de letras`, `clave de números`, `Garza, P. A.`, `Pablo A. de la Garza`, `Ramírez Quintanilla`, `Huizachito`, and `Sotero Cruz`, and visually inspected **all 31 manuscript key sheets of `CMXV.16.1557.1`** (record `9076`, *Archivo Federico González Garza*). None of the 31 sheets matches this table, though sheets `p. 02` (*Clave No. 0*), `p. 20` (*Antero y Ar.*), and `p. 24` (*Clave de los reyistas*) illustrate the contemporary northern-Mexican two-digit homophonic tradition.
4. **Companion May 1913 Fondo XXI cipher correspondence:** Inspection of **`XXI.2.146.1`** (record `6173`, Brownsville, Tex., 11 May 1913, Agustín Garza González → Venustiano Carranza, Eagle Pass) reveals a handwritten postscript: *"La palabra para la clave de letras es 71. 82. 92. 42. 41. 91. 60. estos numeros son por la número 1, de números"*, confirming that Carranza's April–May 1913 headquarters issued numbered two-digit numeric keys alongside letter ciphers (though its units `{0, 1, 2}` belong to a distinct table); and **`XXI.2.204.1`** (record `6528`, 18 May 1913, J. N. González → Carranza, Piedras Negras) confirms active key rotation in May 1913 following compromise of cipher `"Alfredo"`.

---

## 6. Statistical Proof & Independent Null Controls (`verify_cat10743.py`)

Across the 18 groups, six repetition locks bind Page 1 to Page 2:
- `53`×3 (`R1:3 = R3:3 = R3:9 → S`), `96`×2 (`R1:2 = R3:4 → A`), `99`×2 (`R1:4 = R3:2 → E`), `91`×2 (`R2:1 = R3:5 → B`), `66`×2 (`R2:3 = R3:8 → A`).
- In particular, `R1[2..4] = 96-53-99` (`ASE`) is the **exact 3-code reverse** of `R3[2..4] = 99-53-96` (`ESA`).

All four checks below are reproduced deterministically by standalone `verify_cat10743.py` (standard library only, read-only):

1. **Analytical Spanish unigram coincidence probability:** With normalized RAE Spanish unigram frequencies (`IC = 0.07487`), the generic probability of six random equality locks holding simultaneously is **`IC^6 = 1.76 × 10⁻⁷`**, and the letter-specific probability `p_S² · p_A² · p_E · p_B` is **`1.89 × 10⁻⁷`**.
2. **100,000-trial seeded Monte Carlo (Spanish unigrams, `seed = 10743`):** **`0 / 100,000`** trials reach `6/6` locks (max `5/6`; histogram `{0: 62646, 1: 30526, 2: 6156, 3: 638, 4: 33, 5: 1}`; empirical **`p < 10⁻⁵`**).
3. **100,000-trial seeded Monte Carlo (real Spanish prose spans from the letter itself, `1,580` letters, `seed = 107430`):** Drawing random `(4, 5, 9)`-letter contiguous spans from Pablo A. de la Garza's own clear Spanish text (preserving natural Spanish bigrams, trigrams, and morphology) produces **`0 / 100,000`** hits at `6/6` locks (max `5/6`; histogram `{0: 63122, 1: 30062, 2: 6031, 3: 729, 4: 53, 5: 3}`; empirical **`p < 10⁻⁵`**).
4. **Exhaustive domain uniqueness test (`19,266` genuine Spanish triples):** Crossing `57` genuine 4-letter 1st-person singular preterite Spanish verbs × `13` genuine 5-letter Mexican rivers × `26` genuine 9-letter Mexican river names / `DE`-phrases yields **exactly `1 / 19,266`** triple satisfying all six locks: **`(PASÉ, BRAVO, DE SABINAS)`**, with a single homophone pair `A = {66, 96}`.

---

## 7. Primary Source SHA-256 Checksums

| Archival Scan File | Page | Dimensions | Bytes | SHA-256 | Source URL |
|---|---:|---|---:|---|---|
| `XXI.1.112.1.0001.jpg` | 1 | `1770×2864` | 2,359,891 | `82138d11c0a9d18472b6b69438dceb1b41254518afa68887c24edd3da3d4a9ee` | `https://visor.cehm.org.mx/assets/docx/fondos/jzd/XXI/1/112/1/XXI.1.112.1.0001.jpg` |
| `XXI.1.112.1.0002.jpg` | 2 | `1771×2867` | 2,344,900 | `6385903e52ba96db8580ac7e27b7f533b824918d43bbc097e61310411edf00b4` | `https://visor.cehm.org.mx/assets/docx/fondos/jzd/XXI/1/112/1/XXI.1.112.1.0002.jpg` |
| `XXI.1.112.1.0003.jpg` | 3 | `1768×2835` | 2,252,999 | `408e59b8cc46946d35e883245b1c404eaca28625b1c458b48b0e0c3a28dcf0e5` | `https://visor.cehm.org.mx/assets/docx/fondos/jzd/XXI/1/112/1/XXI.1.112.1.0003.jpg` |
| `XXI.1.112.1.0004.jpg` | 4 | `1767×2828` | 2,232,989 | `0f7756f8d945125f9df9975e02d511a4dedbae7890f552a286b3df0944c9da5b` | `https://visor.cehm.org.mx/assets/docx/fondos/jzd/XXI/1/112/1/XXI.1.112.1.0004.jpg` |
