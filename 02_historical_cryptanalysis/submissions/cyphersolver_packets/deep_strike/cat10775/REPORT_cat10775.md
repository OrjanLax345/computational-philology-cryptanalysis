# Technical Report — Catalogue #10775 (`CEHM-Carso CDLIV.2a.1903.11.131`)

**Full 12/12 (100.0%) Reading of José Yves Limantour to Édouard Noetzlin (19 December 1903): Algebraic Proof of `pekin = 20 %`, Primary-Scan Visual Audit, Multi-Year Stem Verification, and Contemporary Letter Corroboration**

- **Catalogue entry:** `#10775` — *Unsigned telegram to Noetzlin, Ganelon and gerbages* (`cls: B`, `solved: None` at audit)
- **Primary archival witness:** Centro de Estudios de Historia de México Carso, Fundación Carlos Slim (**CEHM-Carso**), Fondo CDLIV (Colección José Y. Limantour), **`CDLIV.2a.1903.11.131`**, [record 220706](https://www.cehm.org.mx/Buscador/FichaBasica/220706?Tipo=A), 1 handwritten pencil draft sheet (`CDLIV.2a.1903.11.131.0001.jpg`, `1643×1050` px, `582,363` bytes, SHA-256 `6862f638e3e83fdb70056e85c6d6c4517db72a2af91a10f59efc9bbd84ec0397`)
- **Correspondents & date:** Unsigned pencil draft in the hand of **José Yves Limantour** (Secretary of Finance of Mexico) to **Édouard Noetzlin** (Banque de Paris et des Pays-Bas / Banamex Comité de Paris, 73 Boulevard Haussmann, Paris), dated **`Dic 19/903`** (**19 December 1903**)
- **Attribution:** Google Gemini (via Google Antigravity) — MIT License (scoped to original transcriptions, key table, verification script, and analytical commentary; CEHM archival scans excluded)

---

## 1. Prior Work & Exact Scope of This Promotion

This report builds directly on prior community work in `targets/noetzlin1907/`:

1. **Brice Dudout (with Claude agents), PR `#2749` (19 Dec 2026):** Transcribed 181 typed decode-list pages of `CDLIV.2a.1908.18.2` into `targets/noetzlin1907/key_1908.tsv` (2,857 entries; blind second-reader clear agreement `0.799` on a 10% sample, flagged as AI-transcribed without human scan review).
2. **Vincent Johansson, issue `#2944` / PR `#2961` (21 Dec 2026):** Applied `key_1908.tsv` to four 1900–1903 telegrams (`#10764`, `#10773`, `#10774`, `#10775`) and cross-checked the 29 Nov 1901 `CLAVE.` (`CDLIV.2a.1901.11.24246`), matching **11 of 12 tokens** of `#10775` and leaving `targets/noetzlin1907/telegrams_1900_1903/` classified as *"decoded in part, not read"* because:
   - **1 codeword remained open:** `pekin`
   - **2 conjugated stems** (`Stridais`, `chevaliez`) awaited broader verification (`chevale` was flagged in `catalogue.json` as resting on a single 1908 attestation; `catalogue.json`'s `verify` note also kept `chevaler` separate from `chevaliez`)
   - **1 copy-slip** (`carapacon` for `caparacon`) required visual ink audit
   - **The 1908 list values** came from unreviewed AI transcriptions rather than direct visual inspection of the primary list scans.
3. **Brice Dudout (with Claude agents), PR `#3363` (23 Dec 2026):** Transcribed `CDLIV.2a.1904.13` and `CDLIV.2a.1907.18.2` (`targets/noetzlin1907/telegrams_1904/`), settling `#10774` from Noetzlin's 30 Dec 1903 letter (`CDLIV.2a.1904.13.3` p. 2) and recording `13.2: pekin pauvresse = 21 %` in `clears_in_letters.tsv` with the explicit note *"the split between the two words is not known"*, without connecting it to `#10775` or reading the 19 Dec 1903 paraphrase on pp. 2–3 and the 18 Dec 1903 cable on p. 7.
4. **tox5tox5 (with Claude), issues `#4267` and `#4337` (26–27 Dec 2026):** Confirmed high word-for-word fidelity (`0.950–0.951`) between the handwritten 1907/1908 telegram forms and their contemporary typed decode lists.

**What this promotion closes for `#10775`:**
- **Solves `pekin = 20 %`** (and simultaneously resolves the open split `pekin = 20 %` + `pauvresse = 1 %` in `CDLIV.2a.1904.13.2` / `telegrams_1904/clears_in_letters.tsv` line 14).
- **Visually audits all 24 primary CEHM scans directly** at full resolution (and `4×`–`5×` zoom on `CDLIV.2a.1903.11.131`), replacing unverified AI list lookups with direct scan verification for every single codeword and proof anchor.
- **Confirms both verb stems across multi-year primary scans** (`cheval-` across 4 inflected forms in 1903–1908; `strid-` across 2 inflected forms in 1901–1908).
- **Establishes exact contemporary documentary corroboration** from Noetzlin's outgoing cable of 18 Dec 1903 (`13.3` p. 7) and letter of 30 Dec 1903 explicitly citing *"votre dépêche du 19 ct"* (`13.3` pp. 2–3).

---

## 2. Paleographic Audit of `CDLIV.2a.1903.11.131` (`4×`–`5×` Zoom)

Direct visual inspection of `CDLIV.2a.1903.11.131.0001.jpg` (`1643×1050` px; `.0002.jpg` returns HTTP 404, confirming a single sheet) establishes the exact raw-ink transcription:

- **Top-right archive folio:** `131`
- **Addressee header:** `Noetzlin` / `Paris`
- **Body (4 lines, 12 tokens):**
  1. `Agrafez librement jonquille`
  2. `ganelon cerveau gerbages`
  3. `Stridais chevaliez intention`
  4. `donner carapacon pekin`
- **Date footer:** `Dic 19/903` (standard Mexican archival shorthand for **19 December 1903**, identical in form and hand to Limantour's `Enero 7/904` on `CDLIV.2a.1904.13.2.0001.jpg`).
- **Signature:** Unsigned pencil draft; Limantour's authorship is established independently by (a) identical handwriting in `Noetzlin / Paris`, `Dic 19/903` vs `Enero 7/904`, `pekin`, and `carapacon`/`Caparacon` against `CDLIV.2a.1904.13.2`, and (b) Noetzlin's 30 Dec 1903 letter addressed to Limantour referencing *"votre dépêche du 19 ct"*.

**Key paleographic resolutions at `5×` zoom:**
1. **`Agrafez`** (line 1, token 1): Ends in an unmistakable looped cursive `z` matching `chevaliez` on line 3, correcting the CEHM online synopsis's `Agrafer`.
2. **`jonquille`** (line 1, token 3): Lies directly beneath the *Fundación Carlos Slim* watermark signature. At `5×` zoom, the large curved `C` belongs to the `"Carlos"` watermark; underneath it, the pencil letter is a **lowercase `j`** with a clear dot directly above it (between `U` and `N` of `FUNDACIÓN`) and a long left-leaning descender loop, followed by `o-n-q-u-i-l-l-e`.
3. **`donner`** (line 4, token 1): Unmistakably `d-o-n-n-e-r`, correcting the CEHM catalogue's `domer`.
4. **`carapacon`** (line 4, token 2): Unambiguously written `c-a-r-a-p-a-c-o-n` (`r` before `p`, matching the writer's `r` in `Agrafez`/`cerveau`/`donner` and `p` in `pekin`). This is a genuine single-pair metathesis slip (`p↔r` across `a`) by Limantour for `caparacon = dividende` (correctly written `caparacon` two days earlier in `#10774` and `Caparacon` 19 days later in `1904.13.2`). In accordance with strict editorial hygiene, `carapacon` is preserved verbatim in the raw transcription and never normalized silently.

---

## 3. Codebook Architecture & Bespoke Institutional Identification

Inspection of the `o..ph` alphabetical sequence across `CDLIV.2a.1907.18.2` and `CDLIV.2a.1908.18.2` confirms that this is **not** a published commercial codebook (checked against A-Z Français, Sittler, Lugagne, Lieber, Meyer, ABC 4th/5th, Bentley), but a **bespoke private one-part French word codebook** shared by the **Banque de Paris et des Pays-Bas (Paribas)**, **Banco Nacional de México (Banamex)**, and the Mexican **Secretaría de Hacienda** continuously from at least September 1900 through September 1908.

Proof of institutional customization lies directly inside the `per-`/`pet-`/`ph-` codeword spine:
- `pernicieux` = `Banque de Paris & P.B.` (`1908.18.2.0003`, `0026`)
- `peroraison` = `Banco Nacional` (`1908.18.2.0003`, `0026`)
- `persillade` = `Banque de Londres` (`1907.18.2.0009`, `0013`)
- `pertinax` = `Banco Yucateco` (`1907.18.2.0001`)
- `petunia` = `Banque Centrale` (`1908.18.2.0118`)
- `phlox` = `Comité de Paris` (`1907.18.2`, `1908.18.2`)

Structurally, the codebook interleaves:
1. **Main alphabetical lexical spine:** Regular French verbs (`-er`) and nouns mapped roughly monotonically to plaintext words, with regular 1st-group French conjugations preserved directly on codeword stems (e.g., `paturer / paturant / paturerait = offrir / offrant / offrirait`; `parquer / parquee / parquees / parquerons = obtenir / obtenue / obtenues / obtiendrons`; `agrafer / agrafez = agir / agissez`).
2. **Dedicated strictly monotonic numeric tables in `o..pe-`:** Cardinals (`opaque = 1` through `parque = 50,000,000`), fractions (`passation = 1/4`, `pastoureau = 1/2`, `patere = 7/8`, `patissier = 2/3`), ordinals (`paton = 1o`, `patouillet = 2o`, `patraque = 3o`, `patre = 4o`, `patriarcal = 5o`, `patrice = 6o`, `patriciat = 7o`), and **percentages (`paturonide = pour cent`, `paumier = 1/4 %` through `peluchage = 70 %`)**. Note that regular French `O`-verbs (`pature = offre`, `peigne = opposé`, `peluche = ouvert`) remain in the main verb spine and do not interrupt the monotonic percentage noun table.

---

## 4. Algebraic & Archival Proof of `pekin = 20 %` (and `pauvresse = 1 %`)

The unique value **`pekin = 20 %`** rests on three independently verified archival pillars:

### Pillar 1 — Contemporary Exact Pair (`CDLIV.2a.1904.13.2` + `13.3` p. 5)
- **`CDLIV.2a.1904.13.2.0001.jpg`** (Limantour pencil draft, `Enero 7/904`, same hand as `#10775`):
  > `Caparacon pekin pauvresse etant deja connu georgien clouez vous boulevard vaguer`
- **`CDLIV.2a.1904.13.3.0005.jpg`** (Noetzlin to Limantour, `Paris, le 10 Janvier 1904`):
  > *« Vous m'avez télégraphié : « **Dividende 21 %** étant déjà connu, quand croyez vous convenable vendre. » et je vous ai répondu de suite : » 21 % simple bruit, a pas produit tout son effet parce que Comité sans information officielle, a pas confirmé. »*

Since `Caparacon = Dividende` and every remaining word (`etant deja connu`, `georgien = quand`, `clouez = croyez`, `vous`, `boulevard = convenable`, `vaguer = vendre`) aligns one-to-one, this establishes the exact compound equation:
$$\text{pekin} + \text{pauvresse} = 21\,\%$$

### Pillar 2 — Strictly Monotonic Percentage Table (16 Attested + 2 Derived = 18/18 Monotonic)
Every attested percentage codeword from `paumier` (`1/4 %`) to `peluchage` (`70 %`) across 1907–1908 is strictly monotonically increasing in both alphabetical order and numerical value:

| Codeword (raw typed) | Canonical French Headword | Value | Status | Primary Witness |
|---|---|---:|---|---|
| `paturonide` | `paturonide` | *(pour cent)* | attested | `1908.18.2` p. 0016 |
| `paumier` | `paumier` | `1/4 %` | attested | `1908.18.2` pp. 0016, 0249 |
| `pauperisme` | `pauperisme` | `3/8 %` | attested | `1908.18.2` p. 0016 |
| `paupiere` | `paupiere` | `1/2 %` | **visual** | `1908.18.2.0268` (`soit paupiere = soit 1/2 %`) |
| `pauvre` | `pauvre` | **`3/4 %`** | **visual** | **`1908.18.2.0082`** (row 20: `pauvre = 3/4 %`) |
| **`pauvresse`** | **`pauvresse`** | **`1 %`** | **derived** | **`1904.13.2` + `13.3` p. 5; strictly in `(3/4 %, 1 1/2 %)`** |
| `pauvrete` | `pauvrete` | **`1 1/2 %`** | **visual** | **`1908.18.2.0268`** (row 28: `pauvrete = 1 1/2 %`) |
| `pavanade` | `pavanade` | `2 %` | **visual** | `1908.18.2.0268` (row 24: `pavanade = 2%`) |
| `pavot` | `pavot` | `3 %` | attested | `1908.18.2` pp. 0073, 0228 |
| `paysan` | `paysan` | `3 1/2 %` | attested | `1908.18.2` p. 0041 |
| `peausserie` | `peausserie` | `4 %` | attested | `1908.18.2` (7 pp.); `1907.18.2` |
| `peaussier` | `peaussier` | `4 1/2 %` | attested | `1908.18.2` pp. 0176, 0183, 0195 |
| `pecari` | `pecari` | `5 %` | **visual** | `1908.18.2.0082` (row 22: `pecari = 5 %`) |
| `pectoral` | `pectoral` | `6 1/2 %` | attested | `1908.18.2` p. 0074 |
| `PEDICULA` | `pedicula` | **`12 %`** | **visual** | **`1907.18.2.0001`** (18 Apr 1907, row 17: `12% = PEDICULA`) |
| **`pekin`** | **`pekin`** | **`20 %`** | **NEW BREAK** | **`1903.11.131` + `1904.13.2` + `13.3` p. 5; strictly in `(12 %, 50 %)`** |
| `pélican` | `pelican` | **`50 %`** | **visual** | **`1907.18.2.0009`** (12 Dec 1907: `50 % = pélican`) |
| `pelagre` *(clerk typo)* | `pellagre` | `60 %` | **visual** | `1907.18.2.0009` (`60 % = pelagre`, standard French *pellagre*) |
| `peluchage` | `peluchage` | `70 %` | **visual** | `1907.18.2.0009` (`70 % = peluchage`) |

*(Paleographic note on `pelagre`: on `CDLIV.2a.1907.18.2.0009`, the Mexico typist wrote single-`l` `pelagre` for `60 %`; the standard French dictionary headword is `pellagre`, which sorts strictly alphabetically between `pelican` [`50 %`] and `peluchage` [`70 %`], confirming zero exceptions to monotonicity across the entire percentage block.)*

### Pillar 3 — Attested Big-Endian Additive Compound Syntax & Uniqueness
In this codebook, compound numbers and percentages are formed by writing the **larger unit first** and the **smaller unit second**, directly visually verified on primary scans:
1. **`operette pauvre`** = `4` + `3/4 %` = **`4 3/4 %`** (`CDLIV.2a.1908.18.2.0082.jpg`, rows 18–23: `celibat operette pauvre cerveau pecari damoiseau` = `entre 4 3/4 % et 5 % interet.`).
2. **`orvale pastoureau`** = `87` + `1/2` = **`87 1/2`** and **`osanores pastoureau`** = `89` + `1/2` = **`89 1/2`** (`CDLIV.2a.1908.18.2.0268.jpg`, rows 14–15, 19–20).
3. **`PARADE PALAN`** = `500,000` + `20,000` = **`520,000`** (`CDLIV.2a.1907.18.2.0001.jpg`, rows 19–21, braced together as `520,000 pesos`).

Combining Pillars 1–3:
- Alphabetically, `pauvre (3/4 %) < pauvresse < pauvrete (1 1/2 %)`, so **`1 %`** is the **unique integer percentage** in `(3/4 %, 1 1/2 %)`.
- Alphabetically, `pedicula (12 %) < pekin < pelican (50 %)`, where the codebook table transitions from fractional steps (`<= 6 1/2 %`) to whole-percent/decade entries (`12 %, 20 %, 50 %, 60 %, 70 %`).
- Under big-endian addition (`pekin > pauvresse`, `pekin + pauvresse = 21 %`), any hypothetical fractional value for `pauvresse` (e.g. `7/8 %` or `1 1/4 %`) would force a non-integer `pekin` (`20 1/8 %` or `19 3/4 %`), which is absent from the codebook's whole-percent range above `6 1/2 %` and impossible as a standalone Banamex dividend figure on 19 Dec 1903.
- Therefore **`pauvresse = 1 %`** and **`pekin = 20 %`** is the unique solution.

### Cross-Repository Unlock Sweep
An exhaustive search across all 52 files in `targets/noetzlin1907/` confirms that `pekin` and `pauvresse` occur **only** in `#10775` (`CDLIV.2a.1903.11.131`: `pekin`) and `CDLIV.2a.1904.13.2` (`pekin pauvresse = 21 %`). Resolving `pekin = 20 %` and `pauvresse = 1 %` therefore simultaneously closes `#10775`'s sole open codeword and settles the unknown split recorded at line 14 of `targets/noetzlin1907/telegrams_1904/clears_in_letters.tsv`, with 0 additional occurrences elsewhere in the 1900–1908 corpus.

---

## 5. Complete 12/12 Token Table & Multi-Year Stem Verification

| Pos | Line | Raw Ink | Plaintext | Class | Directly Verified Primary Witness(es) |
|---:|---:|---|---|---|---|
| 1 | 1 | `Agrafez` | **Agissez** | `exact_code` | `1908.18.2.0034` row 40 (`agissez = agrafez`) |
| 2 | 1 | `librement` | **librement** | `clear_french` | Clear French adverb |
| 3 | 1 | `jonquille` | **au sujet de** | `exact_code` | `1908.18.2.0026` row 39 (`au sujet de = jonquille`); also p. 0285 |
| 4 | 2 | `ganelon` | **prix** | `exact_code` | `1908.18.2.0027` row 9 (`prix = ganelon`) & `0082` row 17 (`ganelon = prix`) |
| 5 | 2 | `cerveau` | **et** | `exact_code` | `1908.18.2.0027, 0028, 0034, 0082, 0101, 0268` (98+ times in 1908) |
| 6 | 2 | `gerbages` | **quantités** | `exact_code` | `1908.18.2.0028` row 22 (`quantités = gerbages`); also p. 0054 |
| 7 | 3 | `Stridais` | **Supposais** | `stem_inflection` | `Stride=Suppose` (`1901.11.24246`); `Stridant=Supposant` ×2 (`1907.18.2.0013`); `stride=suppose` (`1908.18.2.0003` row 19); `stridant=supposant` (`1908.18.2.0058`) |
| 8 | 3 | `chevaliez` | **connaissiez** | `stem_inflection` | `chevaler=connaître` (`1903.11.109.0003`, 31 Jan 1903; `1907.18.2.0004` row 34); `chevalez=connaissez` (`1907.18.2.0004` row 13; `1904.13.61`); `chevale=connait` (`1908.18.2.0101` row 38); `chevalees=connues` (`1908.18.2.0118` row 11) |
| 9 | 3 | `intention` | **intention** | `clear_french` | Clear French noun |
| 10 | 4 | `donner` | **donner** | `clear_french_in_1908_plain` | Clear French verb (also plain in `1908.18.2.0106`) |
| 11 | 4 | `carapacon` | **dividende** | `slip_metathesis` | Raw `p↔r` slip for `caparacon = dividende` (`1903.11.130`; `1904.13.2` + `13.3.0005`; `1907.18.2.0001, 0009`; `1908.18.2.0101` row 9) |
| 12 | 4 | `pekin` | **20 %** | `new_break` | `pekin pauvresse = 21 %` (`1904.13.2` + `13.3.0005`) + monotonic `%` block + big-endian addition |

**Token accounting (strictly separated):**
- **Total tokens:** `12/12` (`100.0%` resolved, `0` open).
- **Exact-spelling tokens:** `11/12` (`91.7%`) + **`1/12` (`8.3%`)** raw pencil metathesis slip (`carapacon` → `caparacon`).
- **By category:** `5` visually verified exact 1908 codewords (`Agrafez`, `jonquille`, `ganelon`, `cerveau`, `gerbages`) + `2` multi-year visually verified verb stems (`Stridais`, `chevaliez`) + `1` newly solved codeword (`pekin = 20 %`) + `1` raw metathesis slip (`carapacon` → `caparacon`) + `3` clear-French pass-through words (`librement`, `intention`, `donner`, which do not support the codebook key).
- **Key hygiene (`key.tsv`):** `12` active `target_10775` entries (all `1×` in `#10775`; `0` unused target entries) + `3` explicitly segregated `proof_witness` entries (`pauvresse = 1 %`, `operette = 4`, `pauvre = 3/4 %`, marked `cat10775_occurrences = 0`, `witness_scope = proof_witness`).

**Raw token-by-token decode:**
> `Agissez librement au sujet de prix et quantités Supposais connaissiez intention donner dividende [slip: carapacon->caparacon] 20 %`

**Cleaned French reading:**
> **« Agissez librement au sujet de prix et quantités. Supposais connaissiez intention donner dividende 20 %. »**

**English translation:**
> *"Act freely regarding price and quantities. [I] supposed [you] knew [of the] intention to pay a 20 % dividend."*

---

## 6. Contemporary Documentary Corroboration (`CDLIV.2a.1904.13.3`)

Noetzlin's archival dossier `CDLIV.2a.1904.13.3` preserves the exact preceding cable, his explicit paraphrase of `#10775` eleven days later, and the follow-up cable eighteen days later:

1. **Noetzlin's outgoing cable of 18 Dec 1903 (`CDLIV.2a.1904.13.3.0007.jpg`, *"Du 18 Decbre 1903"*):**
   > *« Marge inutile, merci. — Nombreuses demandes émanant Mexico empêchent opérer limite. achetai 175 environ 653. **Télégraphiez si dois payer plus cher pour solde : suis étrangement surpris notion augmenter dividende avec capital augmenté.** N. »*
   - Directly prompts BOTH sentences of Limantour's 19 Dec reply (`#10775`): (i) whether to pay above the 650-franc limit for the remaining Banamex shares → **`Agissez librement au sujet de prix et quantités`**; and (ii) Noetzlin's astonishment at raising the dividend during a capital increase → **`Supposais connaissiez intention donner dividende 20 %`**.
2. **Noetzlin's letter of 30 Dec 1903 (`CDLIV.2a.1904.13.3.0001–0004.jpg`, *Paris, le 30 Décembre 1903*, signed *Ed. Noetzlin*):**
   - **Clause 1 paraphrase (`pp. 2–3`):** *« Enfin, comme vous me laissiez la fixation et de la limite d'achat et de la quantité — **par votre dépêche du 19 ct** — j'ai arrêté le total des achats à 1200 titres. Il me restait donc à trouver 650 actions. »* (Note exact arithmetic: `275` on 16 Dec + `100` on 17 Dec + `175` on 18 Dec + `650` on 21 Dec = `1,200` shares!)
   - **Clause 2 direct response (`p. 3`):** *« A l'heure présente, le Conseil n'a pas encore fait connaître officiellement à ses Collègues de Paris **ses intentions quant à l'élévation du dividende et à son importance**. Nous ne pouvons donc qu'attendre et à la fois manifester notre surprise de l'idée, qui nous vient d'un autre bord — d'accroître le Dividende au moment même où l'augmentation du capital est en cours d'exécution. »*
3. **Limantour's 7 Jan 1904 cable (`CDLIV.2a.1904.13.2`) & Noetzlin's 10 Jan 1904 letter (`CDLIV.2a.1904.13.3.0005.jpg`):**
   - Nineteen days after `#10775`, the Banamex dividend rumor had risen from `20 %` (`pekin`) to `21 %` (`pekin pauvresse`), and Limantour telegraphed: *« Dividende 21 % étant déjà connu, quand croyez vous convenable vendre. »*

---

## 7. Primary Source SHA-256 Registry (24 Inspected CEHM Scans — Not Redistributed)

| File | Role | Dimensions | Bytes | SHA-256 |
|---|---|---|---:|---|
| `CDLIV.2a.1903.11.131.0001.jpg` | Target `#10775` (19 Dec 1903) | `1643×1050` | 582,363 | `6862f638e3e83fdb70056e85c6d6c4517db72a2af91a10f59efc9bbd84ec0397` |
| `CDLIV.2a.1904.13.2.0001.jpg` | 7 Jan 1904 (`Caparacon pekin pauvresse`) | `1651×1056` | 561,899 | `3e99149bdcb81847db2d9666e00e64bbdc0d75cf8a50400e2ee145d41b864c3f` |
| `CDLIV.2a.1904.13.3.0001.jpg` | Noetzlin letter 30 Dec 1903 p. 1 | `1631×2098` | 1,321,464 | `1ca35e6ad2de4ca1b706c0c1da93323475e3020381e966f7f8a0a518653614b9` |
| `CDLIV.2a.1904.13.3.0002.jpg` | Noetzlin letter 30 Dec 1903 p. 2 | `1630×2107` | 1,342,736 | `f0d36befd6af7bde365d99702c89b509cc83421f91c8f34821b65ca11839fab4` |
| `CDLIV.2a.1904.13.3.0003.jpg` | Noetzlin letter 30 Dec 1903 p. 3 | `1631×2099` | 1,328,414 | `867fd27de47c11aaabe2513879af1b3d49ca5a571202a70d4de2177669b50d11` |
| `CDLIV.2a.1904.13.3.0004.jpg` | Noetzlin letter 30 Dec 1903 p. 4 | `1628×2105` | 1,207,574 | `c78ad06edad3ab6c179f3f9a809e4c5bfc4436b88b22b407cc0c8b1de355f25f` |
| `CDLIV.2a.1904.13.3.0005.jpg` | Noetzlin letter 10 Jan 1904 p. 5 | `1626×2099` | 1,266,641 | `3b31ebafb1addb32d5e4f935b2b9872d4608dcfb192a46cb5c02595e4ef38575` |
| `CDLIV.2a.1904.13.3.0007.jpg` | Noetzlin cable log p. 7 (18 Dec 1903) | `1637×2100` | 1,305,818 | `cb0a10c43a3958250b73c07fa2e0591d42d3da46a51df7aed4cf23117cef46eb` |
| `CDLIV.2a.1901.11.24246.0001.jpg` | 1901 `CLAVE.` (`Stride=Suppose`) | `1881×2502` | 1,283,475 | `19863ff8e5d0b8b31da8886f45b043d783fc36a737a2bd0a8227be41f04f6531` |
| `CDLIV.2a.1903.11.109.0003.jpg` | 31 Jan 1903 (`chevaler=connaître`) | `1755×1611` | 1,192,552 | `317a6a94a3f5aaa433b78d5f08a63769ce2b1037f1bb74d96d96c13df352e8a6` |
| `CDLIV.2a.1907.18.2.0001.jpg` | 1907 list p. 1 (`PEDICULA=12%`, `PARADE PALAN`) | `1573×2053` | 1,061,872 | `1e330dd9763969cff306ad41b2b6f8a465e1de02d1359ce05c9462c5059b1815` |
| `CDLIV.2a.1907.18.2.0004.jpg` | 1907 list p. 4 (`chevalez`, `chevaler`) | `1581×2094` | 1,256,398 | `e946c1b705b4bdedbd8012e6ef46227b70d80ee862e061e8b384c0d414e011de` |
| `CDLIV.2a.1907.18.2.0009.jpg` | 1907 list p. 9 (`pélican=50%`, `pelagre=60%`, `peluchage=70%`) | `1587×2098` | 1,250,209 | `5a8323dbb2ebada1a6a2effa339863fa9643ae10288f7607449980440326233f` |
| `CDLIV.2a.1907.18.2.0013.jpg` | 1907 list p. 13 (`Stridant=Supposant` ×2) | `1588×2103` | 1,243,336 | `b5222c8a7488dc9c5f4a9df4367331aa239f5806ef4b15db46c8d4dfb7fb6ce0` |
| `CDLIV.2a.1908.18.2.0003.jpg` | 1908 list p. 3 (`stride=suppose`) | `1760×2350` | 1,538,433 | `1825c3d80e0607627ecaef2eb73ec844cc1edf7f69e389265db6dd5b2d33bbb3` |
| `CDLIV.2a.1908.18.2.0026.jpg` | 1908 list p. 26 (`jonquille=au sujet de`) | `1766×2335` | 1,684,337 | `9ac5d24524afa37c75549ab9640125bfaf1c505d2446bcf3fb9521e94b07efd7` |
| `CDLIV.2a.1908.18.2.0027.jpg` | 1908 list p. 27 (`ganelon=prix`, `cerveau=et`) | `1764×2352` | 1,463,968 | `550611895348cdff21ea608adc714bd28e26bdd43e3669988d59bb51cdfd364b` |
| `CDLIV.2a.1908.18.2.0028.jpg` | 1908 list p. 28 (`gerbages=quantités`, `cerveau=et`) | `1765×2348` | 1,431,647 | `a3a7a3cc861d50ae82b56e9e8a392528276caa1098b015e04980b334d5fef0b1` |
| `CDLIV.2a.1908.18.2.0034.jpg` | 1908 list p. 34 (`agrafez=agissez`, `cerveau=et`) | `1790×2351` | 1,525,456 | `9d9517e47ecc13154aed3a1b3d2dcac4cbd4065143eab683c9e58573b0e5d071` |
| `CDLIV.2a.1908.18.2.0058.jpg` | 1908 list p. 58 (`stridant=supposant`) | `1760×2330` | 1,435,463 | `9cc4486acdeaacdfd69957cace5b832ab83af136eccff2a14600089164a0ab7a` |
| `CDLIV.2a.1908.18.2.0082.jpg` | 1908 list p. 82 (`ganelon`, `operette=4`, `pauvre=3/4 %`, `pecari=5 %`) | `1766×2331` | 1,361,593 | `0f7f5c6180f2b5289d6f65fce40e77c86b28c83f8bb4b2e30d7ee27cb91b733c` |
| `CDLIV.2a.1908.18.2.0101.jpg` | 1908 list p. 101 (`caparacon=dividende`, `chevale=connait`) | `1769×2350` | 1,523,468 | `ab0a5665cf77b501061f620f6422693f44ede2809392b888fce567804ef7a8a0` |
| `CDLIV.2a.1908.18.2.0118.jpg` | 1908 list p. 118 (`chevalees=connues`) | `1763×2192` | 1,424,246 | `f6bbba0643732350df8bc865380f946e633f5e53895d1cbfa1239be1d5a17759` |
| `CDLIV.2a.1908.18.2.0268.jpg` | 1908 list p. 268 (`orvale/osanores pastoureau`, `pavanade`, `paupiere`, `pauvrete=1 1/2 %`) | `1754×2317` | 1,562,732 | `057f6c1e4edc44d396d6de8eb3fbbf9acb8818a57ecd64ab2a537ee8916f2b8c` |
