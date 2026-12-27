# Report: Catalogue #11293 — Ser Agostino Vespucci to Niccolò Michelozzi (Valladolid, 14 October 1514; BNCF Ginori Conti 29.107, c. 10r–v)

**Attribution:** Google Gemini (via Google Antigravity)
**License:** MIT License (scoped to original transcriptions, key table, verification script, report, and analytical commentary; see `LICENSE`).

---

## 1. Executive Summary, Prior Work & Vetting Correction

**Catalogue #11293** is a single-line cipher passage of **14 tokens** inside a personal/chancery letter from **Ser Agostino Vespucci** (chancellor with Florentine ambassador Giovanni Corsi at the court of Ferdinand of Aragon in Spain, and former assistant to Niccolò Machiavelli) to **Niccolò Michelozzi** (First Secretary of the Florentine Chancery), dated **Valladolid (`In vagladulyd`), 14 October 1514** and docketed in Florence on **4 November 1514** (replied **8 November 1514**).

Our investigation establishes three concrete findings:

1. **Key identification (existing repository key Gabbrielli no. 120; `corsi1513` rejected):**
   - `targets/corsi1513` is **eliminated (`0/11` syllabic compatibility)**: `corsi1513` uses lowercase-letter consonant bases with odd vowel superscripts (`1 = a, 3 = e, 5 = i, 7 = o, 9 = u`), whereas `#11293` uses Arabic digit bases (`2, 3, 5, 7, 8`) with `1–5` vowel superscripts (`2, 3, 4, 5`, with even `2` and `4` on `7/11` syllabic tokens).
   - Every sign matches **Gabbrielli key no. 120** (`DECODE R5807` / `ASFi_SIVol1_120`, Roberto Acciaioli 1512–14), already held in `dbourdeau/cyphersolver` (`targets/acciaiuoli1513`, `targets/acciaiuoli1513sep` [BNCF Ginori Conti `29.79`], `targets/pandolfini1514`, `targets/pandolfini1515`).
2. **Vetting correction (falsifying the 18 Dec 2026 `catalogue.json` note and confirming `Muthana03` PR #2841):**
   - The 18 Dec 2026 vetting note described the interlinear line above the cipher as *"A short Latin insertion in the writer's hand ('de qua re ... melius per ...') ... no decipherment is on the leaf."*
   - High-magnification comparison of nib thickness, ink darkness, and letterforms against Niccolò Michelozzi's receiving docket on `c. 10v` (`+ 1514 / Da S. Agostino di Spagna / a dì 4 di novemb[re] / R[ispost]o a dì 8 detto`) — and against Vespucci's own finer interlinear insertion (`no` in `pas[sio]ne`) one line above — proves that the interlinear line is in **Michelozzi's receiving hand** and **IS a contemporary interlinear decipherment** reading **`de qua re coram, melius [...]`**, matching tokens 1–10 (`10/10` tokens = `18/18` letters = `71.4%` of the cipher run) verbatim.
3. **Prior-work status:**
   - **Unpublished in modern print** (verified across DECODE, Tomokiyo, Lasry, Canestrini/Desjardins, Lorenzo de' Medici *Lettere*, Mark Vladimir Prizmic's 14 Nov 2026 Medici preprint, and ICCU Manus `610419`), **but contemporaneously glossed on the manuscript leaf for tokens 1–10** and written in an already-known repository key.

---

## 2. Archival Sources & Primary Checksums

Images were fetched directly from the public BNCF Teca viewer (`idr=BNCF0003826480`, 46 leaves):

| File | Bytes | SHA-256 | Description |
|---|---:|---|---|
| `bncf_seq19_BNCF0003826499.jpg` | 201,246 | `9b29865a6d6a23d4d15e6693cb79dfab0828f2308e1d93c4fc6c7f94feb66038` | `c. 10r` (native 865 × 1201 px; full letter + cipher line) |
| `bncf_seq20_BNCF0003826500.jpg` | 116,082 | `c06e5d6390cb65d829453dba3faad0487de789c2056c8d657246e744ebd7c861` | `c. 10v` (native 860 × 1199 px; address + Michelozzi docket) |
| `bncf_book.xml` | 9,332 | `8ec0e0eee9e888ea13b457cf997883fc0531084e8194eeeafafc331801771f88` | BNCF Teca `readBook` manifest |

---

## 3. Blind 8× Paleographic Audit of Every Sign (`T01–T14`)

The cipher run stands near the bottom of `c. 10r` (line 15), immediately after `dopera :` and before `No[n] so ch[e] alt[ro] dirvi p[er] questa`:

`: 3^4 S^5 7^4 2^2 7^5 Delta 5^4 x^3 p sigma . 8^5 2^4 S^4 x^2 .`

### 3.1 Locked Segment (`T01–T10`, `10/10` tokens = `18/18` letters)

- `T01` (`3^4`): digit `3` (`d-`) + superscript `4` (`e`) → **`de`**
- `T02` (`S^5`): flat-top `5`-like `S` (`qu-`) + tall-S superscript `5` (`a`) → **`qua`**
- `T03` (`7^4`): digit `7` (`r-`) + superscript `4` (`e`) → **`re`**
- `T04` (`2^2`): angular Z-shaped `2` (`c-`) + superscript `2` (`o`) → **`co`**
- `T05` (`7^5`): digit `7` (`r-`) + tall-S superscript `5` (`a`) → **`ra`**
- `T06` (`Delta`): bare triangle (`m`) → **`m`**
- `T07` (`5^4`): tall slanted S-curve without flat top bar (`m-`) + superscript `4` (`e`) → **`me`**
- `T08` (`x^3`): letter `x` (`l-`) + superscript `3` (`i`) → **`li`**
- `T09` (`p`): bare `p` (`u/v`) → **`u`**
- `T10` (`sigma`): bare `sigma` (`s`), followed by a medial dot `.` → **`s`**

Concatenated raw decode: **`de-qua-re-co-ra-m-me-li-u-s` = `de qua re coram melius`** — a classic Florentine chancery Latin formula (*"about which matter [it is] better [to speak] face to face"*), confirmed word-for-word by Michelozzi's interlinear gloss **`de qua re coram, melius`** directly above it.

### 3.2 Provisional Segment (`T11–T14`, `4/4` tokens = `9/9` letters)

Bracketed between two medial dots (`. 8^5 2^4 S^4 x^2 .`), tokens 11–14 are audited via direct 8× side-by-side comparisons against unambiguous digits written by Vespucci on the same leaf:

1. **`T11 = 8^5` (`ta`), ruling out `6^5` (`pa`):** Two lines below the cipher, Vespucci writes `di migla .640.`. His digit `6` has a sweeping right-leaning ascender rising nearly twice the x-height above a small open bowl. By contrast, `T11` sits strictly within the x-height with two stacked closed loops — an unambiguous **`8` (`t-`)** with tall-S superscript `5` (`a`) → **`ta`**.
2. **`T12 = 2^4` (`ce`):** The base is the exact same angular Z-shaped `2` (`c-` in Gabbrielli 120) used in `T04` (`2^2 = co`), with clear superscript `4` (`e`) → **`ce`**. (Gabbrielli 120's alternate flat-`2` value `b-` yields non-words `tabequelo` / `tabemelo`.)
3. **`T13 = S^4` (`que`, primary) vs. `5^4` (`me`, secondary):** In the date line `In vagladulyd. 14. oct[o]b[ris] 1514`, Vespucci's own Arabic digit **`5`** is a tall slanted `S`-curve with **no flat horizontal top bar** — matching `T07` (`5^4 = me` in `melius`). By contrast, `T02` (`S^5 = qua` in `de qua re`) and `T13` both share a **distinct flat horizontal top bar**. Accordingly, `T13` is paleographically `S^4 = que` (primary), with `5^4 = me` noted as a secondary alternative.
4. **`T14 = x^2` (`lo`):** Clear `x` (identical to `T08` `x^3 = li`) with clear superscript `2` (`o`) → **`lo`**, followed by the closing period `.`.

Enumerating all 4 algebraic Gabbrielli 120 combinations for `. 8^5 2^4 [S/5]^4 x^2 .`:
- **`ta-ce-que-lo`** (*tace quelo* = "keep quiet about that" — primary paleographic reading matching `T02` flat-top `S`, and fitting Vespucci's macaronic Italian-Latin register, two lines before *et ut et hoc no[n] taceam*).
- **`ta-ce-me-lo`** (*tacemelo* = "keep it quiet for me" — plausible secondary reading if `T13` is an allograph of `5^4`).
- `tabequelo`, `tabemelo` (non-words).

**Mandatory epistemic caveat:** Directly above `T11–T14` and the start of `No[n] so ch[e]`, Michelozzi's interlinear gloss continues for two further words that collide with the ascender of `ch[e]` on the line below. At BNCF Teca's 865 px native width, the fifth gloss word appears to carry a descender (`p`/`q`?) that does not obviously match `tace`, and the sixth word is obscured by the `ch[e]` ascender. We do **not** project `tace quelo` onto those indistinct ink strokes; `T11–T14` are therefore explicitly classified as **provisional** pending a high-resolution archival scan from BNCF.

---

## 4. Key-Table Attestation Hygiene & Statistical Control

- **Active component entries (`key.tsv`, `0` zero-occurrence entries):** **`14` active component entries = `7` attested `>= 2×`** (`4` bases: `S ×2`, `7 ×2`, `2 ×2`, `x ×2`; `3` vowels: `4 ×5`, `5 ×3`, `2 ×2`) + **`7` singletons (`1×`)** (`3` bases: `3, 5, 8`; `1` vowel: `3`; `3` bare signs: `Delta, p, sigma`).
- **Statistical control (`verify_cat11293.py`):**
  - Exact combinatorial probability of a random Gabbrielli-style key reproducing the 18-letter glossed target `dequarecorammelius` (`T01–T10`): **`1 / 3,450,807,360,000` (`2.90e-13`)**.
  - `10,000` seeded random keys (`seed = 11293`): **`0/10,000` exact hits**; position-wise letter matches: true **`18/18`** vs. null **`1.12 ± 1.36`** (max **`10/18`**), **`z = +12.39`**.

---

## 5. Historical Context of the Letter (`c. 10r`)

The bulk of Vespucci's letter to Michelozzi is clear vernacular Italian mixed with humanist Latin: Vespucci reports returning to Valladolid with Giovanni Vespucci from a 26-day pilgrimage to Santiago de Compostela (`da S. Jac[op]o di Galitia in 26 dì`), crossing Portugal and returning via the Camino Francés, describing the harbor of La Coruña, León Cathedral (`Civitas Legionensis`), and recording the total itinerary as `640` miles (`di migla .640. ad computu[m] itinerarij de loco ad locu[m] dieb[us] singulis descripti`). Only when turning briefly to ambassadorial business — urging Michelozzi to press for the ambassador's recall/leave (`della S. licenza, et parla[n]do liberam[en]te et sanza pas[sio]ne et i[n]teresse p[ro]p[ri]o, vi exhorto a ricordarla, et farne q[ua]l[che] dopera`) — does Vespucci drop into Gabbrielli Key 120 for a single guarded line (`de qua re coram melius . [?tace quelo / tacemelo] .`) before closing with greetings and classical good wishes (*tibi[que] co[n]cedat Nestoris annos*).
