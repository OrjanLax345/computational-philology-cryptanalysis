# Hunt 9A Dossier — Cat 8705: Matthew Prior to James Vernon (15 October 1698 N.S.)

- **Catalogue ID:** `8705` (Paris, `1698, Oct. 15. [N.S.]`, English surrounding text, `cls=B`)
- **Archive Citation:** Longleat House, Prior Papers XI, fols. 239–241 (`Copy`); printed in *Calendar of the Manuscripts of the Marquis of Bath, Preserved at Longleat, Wiltshire*, Vol. III: *Prior Papers* (HMC, 1908), pp. 274–275
- **Verdict:** **`PARTIAL_OUT_OF_SAMPLE_BREAK`** — **`6/21` token occurrences (`28.6%`)** and **`6/19` distinct codes (`31.6%`)** decoded strictly **out-of-sample** (zero fitting, zero seeds), leaving **`15/21` occurrences (`71.4%`) / `13/19` distinct codes (`68.4%`) unresolved**. **NOT a full decipherment.**
- **Key Discovery:** `L. G. Wickham Legg` (1921), *Matthew Prior: A Study of His Public Career and Correspondence* (Cambridge UP), **Appendix B, No. 31, p. 303** (Middleton Park MSS, Prior to the Earl of Jersey, `15/25 July 1699`) uses the **exact same 1698–1699 Paris Embassy nomenclator** (`Cipher A`, hypergeometric overlap test **`p = 1.907e-05`** at `N = 1595`), directly unlocking **`5` new codes** in `Cat 8705` (`540=went`, `637=this`, `865=week`, `1035=the King`, `1454=England`) **and** overriding **two conjectural glosses** in `HMC Bath III` p. 370 (`1127`: `[Calais]` → **`France`**; `833`: `[to parties of horse]` → **`our`**).
- **Proof Plate:** `fig_8705_prior_vernon_plate.png` (`1900×1460`, `1,108,717` B, SHA-256 `a9dc9dff2432c86235bcbd05e096c12d7e4c3ffc24884761c4f30f216c43fc71`)

---

## 1. Gate 1 — Prior-Work Sweep & Operational Provenance

- **Existing catalogue status (`catalogue.json`):** Notes that searching Legg's Matthew Prior study for `"Brocard"` and cipher references yielded no reading of the run. That keyword sweep missed **`Legg (1921)` Appendix B, `No. 31` (p. 303)** because `No. 31` does **not** mention `"Brocard"` — yet it uses the identical nomenclator (`Cipher A`) nine months later!
- **Companion edition sweeps (local `_djvu.txt` files verified by SHA-256):**
  - *HMC Bath III* (`calendarofmanusc03grea`, `1,958,079` B): Printed primary source (`pp. 274–275`) plus cross-referenced letters (`pp. 281, 284, 297, 307, 325, 329–330, 359–360, 370, 390`). All cited pages downloaded and **visually verified off original scans**.
  - *Legg (1921)* (`matthewpriorstud00legguoft`, `865,433` B): Unlocks **Appendix B, No. 30** (`22 July 1699`, p. 303 top) and **Appendix B, No. 31** (`15/25 July 1699`, p. 303), from the **Middleton Park MSS** (Earl of Jersey's papers). No hits on `859, 480, 1339, 447, 832, 494, 429, 489, 465, 525, 1123` (`209` and `127` appear only as book page numbers in the Index).
  - *Vernon Letters* (`Vol. 1`: `864,420` B; `Vol. 2`: `851,293` B; `Vol. 3`: `581,307` B): Zero matching cipher runs containing any `Cat 8705` code.
  - *Grimblot, Letters of William III and Louis XIV* (`1,082,710` B): Zero matching cipher runs.
- **Web sweep:** Queries for `"Matthew Prior" cipher "1478" OR "1479" OR "1035" OR "1454" OR "859, 480"`, `"Prior" "Brocard" "Vernon" "1698"`, `"Bath" "III" "274" "Brocard" "859" OR "1339" OR "1123d"`, and `"1038" "1479" "1454" "1035" "Sandwich" "Middleton" "Prior"` returned **no** prior published decipherment of `Cat 8705`.
- **Identity of "Brocard":** In *HMC Bath III*, p. 360 (visual scan `bath3_p360_n0379.jpg`, Prior to Jersey, `24 June 1699 N.S.`), Prior explicitly reveals: *"Brocard, as we call him, is Tr . . . , an Irishman encouraged by Mr. Vernon; his pretended business is merchandise of English things, as stockings, hats, etc., under which notion he gives our friends at St. Germains an account of things in England; he is well with them, and particularly with my Lord Middleton's party."* Legg (1921, p. 78 & Index p. 331) expands the name to **`Tr(ant)`** / **`Trant, informer`**.
- **Operational link inside `Cat 8705` itself:** On *HMC Bath III*, p. 275 (`bath3_n0294.jpg`), the very same letter notes *"The Higgens, and some other of that gang are here: I think their bringing horses from England is only to sell them advantageously here"* — linking directly to **`Higgins`** (`158 (hi) 42 (g) 44 (g) 483 (in) 89 (s)`) in `Legg No. 31` nine months later!

---

## 2. Verbatim Target Text (`HMC Bath III`, p. 274 — `bath3_n0293.jpg`)

> **MATTHEW PRIOR to JAMES VERNON.**  
> **1698, Oct. 15. [N.S.] Paris.**—"Brocard has again been with me : he tells me `859, 480, 9, 1339, 1035, 209, 127, 1123d, 447, 832, 494, 429, 540, 209, 1454 489, 865, 465, 637, 1339.` He knows not `525`, but hopes he shall in some time. I know not what to make of him."

Printed editorial footnote (`*`, visually verified on `bath3_n0293.jpg`):
> `* Cf. pp. 281, 284, 297, 307, 325, infra. The decipher, so far as positively ascertained, is :— a, 9, b, 15, d, 27, e, 32, g, 42, h, 45, i or j, 50, l, 55, 58, m, 63, n, 68, o, 72, r, 84, 85, s, 89, t, 95, u or v, 102, y, 114. Some of the numbers are not resoluble into the cipher, nor otherwise interpretable.`

Notable typographical details preserved faithfully:
- **`21` total cipher token occurrences**: `20` in Sentence 1 + `1` (`525`) in Sentence 2.
- **`19` distinct numeric codes**: **`209`** appears twice (`#6`, `#14`); **`1339`** appears twice (`#4`, `#20`).
- **`1123d`** (`#8`) carries an attached plain English past-tense/participle suffix `-d`.
- **No comma** is printed between **`1454`** (`#15`) and **`489`** (`#16`).

---

## 3. Raw Mechanical Out-of-Sample Readout & Quantitative Proof

Applying **only** the verified `Legg (1921) App. B No. 31` (`p. 303`) key and `HMC Bath III` p. 274 footnote — **zero fitting, zero seeds, zero conjectural p. 370 entries**:

> **Raw mechanical readout:**  
> `"Brocard has again been with me : he tells me [859], [480], a, [1339], the King, [209], [127], [1123d], [447], [832], [494], [429], went, [209], England, [489], week, [465], this, [1339]. He knows not [525], but hopes he shall in some time."`

### Statistical Proof That `Cat 8705` and `Legg No. 31` Share the Same Codebook
Exact one-sided hypergeometric tail test comparing `Legg No. 31` (**`K = 31`** distinct codes) against `Cat 8705` (**`n = 19`** distinct codes), observing **`k_obs = 5`** exact matches (`{540, 637, 865, 1035, 1454}`):

| Universe `N` (max code) | `K` (`Legg No. 31`) | `n` (`Cat 8705`) | Expected by Chance | Observed `k` | Exact Hypergeometric `p` |
|---:|---:|---:|---:|---:|---:|
| `1595` (max in `No. 31`) | `31` | `19` | `0.3693` | `5` | **`1.907e-05`** |
| `1600` | `31` | `19` | `0.3681` | `5` | **`1.878e-05`** |
| `2000` | `31` | `19` | `0.2945` | `5` | **`6.390e-06`** |

Adding `9 = a` from the `HMC Bath III` p. 274 footnote brings the total strictly out-of-sample decode to:
- **Occurrences:** **`6 / 21` (`28.6%`)** decoded (`5` from `Legg No. 31` + `1` from `HMC Bath III` p. 274 fn.) | **`15 / 21` (`71.4%`)** unknown
- **Distinct codes:** **`6 / 19` (`31.6%`)** decoded | **`13 / 19` (`68.4%`)** unknown

---

## 4. Token-by-Token Alignment Table (`Cat 8705` — Raw vs Verified)

| Pos | Sent | Raw Token | Code | Suffix | Status | Verified Gloss | Evidence Source |
|---:|---:|---|---:|---|---|---|---|
| 1 | 1 | `859` | `859` | — | `UNKNOWN` | — | Unresolved |
| 2 | 1 | `480` | `480` | — | `UNKNOWN` | — | Unresolved |
| 3 | 1 | `9` | `9` | — | `DECODED_OUT_OF_SAMPLE` | `a` | HMC Bath III p. 274 fn. |
| 4 | 1 | `1339` | `1339` | — | `UNKNOWN` | — | Unresolved (2×) |
| 5 | 1 | `1035` | `1035` | — | `DECODED_OUT_OF_SAMPLE` | `the King` | Legg (1921) App. B No. 31, p. 303 |
| 6 | 1 | `209` | `209` | — | `UNKNOWN` | — | Unresolved (2×) |
| 7 | 1 | `127` | `127` | — | `UNKNOWN` | — | Unresolved |
| 8 | 1 | `1123d` | `1123` | `d` | `UNKNOWN` | — | Unresolved (`-d` suffix) |
| 9 | 1 | `447` | `447` | — | `UNKNOWN` | — | Unresolved |
| 10 | 1 | `832` | `832` | — | `UNKNOWN` | — | Unresolved |
| 11 | 1 | `494` | `494` | — | `UNKNOWN` | — | Unresolved |
| 12 | 1 | `429` | `429` | — | `UNKNOWN` | — | Unresolved |
| 13 | 1 | `540` | `540` | — | `DECODED_OUT_OF_SAMPLE` | `went` | Legg (1921) App. B No. 31, p. 303 |
| 14 | 1 | `209` | `209` | — | `UNKNOWN` | — | Unresolved (2×) |
| 15 | 1 | `1454` | `1454` | — | `DECODED_OUT_OF_SAMPLE` | `England` | Legg (1921) App. B No. 31, p. 303 |
| 16 | 1 | `489` | `489` | — | `UNKNOWN` | — | Unresolved (no comma after `1454`) |
| 17 | 1 | `865` | `865` | — | `DECODED_OUT_OF_SAMPLE` | `week` | Legg (1921) App. B No. 31, p. 303 |
| 18 | 1 | `465` | `465` | — | `UNKNOWN` | — | Unresolved |
| 19 | 1 | `637` | `637` | — | `DECODED_OUT_OF_SAMPLE` | `this` | Legg (1921) App. B No. 31, p. 303 |
| 20 | 1 | `1339` | `1339` | — | `UNKNOWN` | — | Unresolved (2×) |
| 21 | 2 | `525` | `525` | — | `UNKNOWN` | — | Unresolved |

### Strictly Separated Structural Notes (NOT Decoded Values)
- **`209`** appears both after `the King` (`1035, 209, 127, 1123d`) and between `went` and `England` (`540, 209, 1454`), suggesting a short preposition or relational function word, **but no value is assigned without primary key evidence**.
- **`1454, 489, 865, 465, 637, 1339`** reads `England [489] week [465] this [1339]`, indicating a temporal phrase framing an event reported to repeat/recur (`1339` appears twice: `a [1339] the King ... this [1339]`). Again, **no gloss is asserted for `489`, `465`, or `1339`**.
- **Nomenclator range check:** Single letters occupy `1–114` (homophones confirmed: `b=15`, `g=42/44`, `l=55/58`, `r=84/85`); short syllables/common words occupy `~127–999` (`158=hi, 368=her, 439=an, 454=com, 483=in, 540=went, 637=this, 774=audience, 833=our, 865=week, 889=bring, 917=hath had, 965=three`); proper nouns, titles, and key vocabulary occupy `~1000–1600` (`1035=the King, 1038=Lady, 1059=protes, 1127=France, 1237=French, 1255=French King, 1454=England, 1478=late King, 1479=late queen, 1494=overture, 1595=Middleton`). Notably, codes `>= 1000` are **not** strictly alphabetical.

---

## 5. Complete Verified Key Table — `Legg (1921)` Appendix B, `No. 31` (`p. 303`)

Verified character-by-character off native page scan `legg_pages/legg_n0316.jpg` (`31` distinct codes):

> *Verbatim:* `Uncipher the 2 next lines yourself, pray, my Lord. 1038 (Lady) 199, 68, 27, 538, (Sandwich) 540 (went) 637 (this) 865 (week) to 1479 (late queen) and 917 (hath had) 774 (audience) of 965 (three) 45 (h) 833 (our) 89 (s)—158 (hi) 42 (g) 44 (g) 483 (in) 89 (s) did 889, (bring) 368, (her) 1038, (lady) 1595 (Middleton) is 454 (com)ing to 1127 (France) with an 1494 (overture) from the 1059 (protes) 439, (an)ts, in 1454 (England) to 1478 (late King) in relation to 1035 (the King)` ... *(final paragraph:)* `the 1237 (French) will get in and laugh at us.`

*(Also on `p. 303` top, `No. 30`, `22 July 1699`: `1255 (French King) can 1385 (? do for) them.`)*

| Code | Gloss | Type | Note |
|---:|---|---|---|
| `27` | `d` | `letter` | Confirms Bath III p. 274 fn. |
| `42` | `g` | `letter` | Confirms Bath III p. 274 fn. |
| `44` | `g` | `letter` | **New homophone** (not in Bath III p. 274 fn.) |
| `45` | `h` | `letter` | Confirms Bath III p. 274 fn. |
| `68` | `n` | `letter` | Confirms Bath III p. 274 fn. |
| `89` | `s` | `letter` | Confirms Bath III p. 274 fn. (2× in No. 31) |
| `158` | `hi` | `syllable` | In `Higgins` |
| `199` | `[sa] (in Sandwich)` | `inferred_syllable` | Composite group `199, 68, 27, 538` |
| `368` | `her` | `word` | — |
| `439` | `an` | `syllable` | In `1059 (protes) 439, (an)ts` |
| `454` | `com` | `syllable` | In `454 (com)ing` |
| `483` | `in` | `syllable_or_word` | In `Higgins` |
| `538` | `[wich] (in Sandwich)` | `inferred_syllable` | Composite group `199, 68, 27, 538` |
| `540` | `went` | `word` | **Match in Cat 8705 (#13)** |
| `637` | `this` | `word` | **Match in Cat 8705 (#19)** |
| `774` | `audience` | `word` | — |
| `833` | `our` | `syllable_or_word` | In `hours` — **overrides Bath III p. 370** |
| `865` | `week` | `word` | **Match in Cat 8705 (#17)** |
| `889` | `bring` | `word` | — |
| `917` | `hath had` | `phrase` | — |
| `965` | `three` | `word` | — |
| `1035` | `the King` | `nomenclator` | William III — **Match in Cat 8705 (#5)** |
| `1038` | `Lady` | `word` | Appears 2× (`Lady`, `lady`) |
| `1059` | `protes` | `syllable` | Printed `1059 (protes) 439, (an)ts` |
| `1127` | `France` | `nomenclator` | **Overrides Bath III p. 370 `[Calais]`** |
| `1237` | `French` | `nomenclator` | Confirms Bath III p. 370 |
| `1454` | `England` | `nomenclator` | **Match in Cat 8705 (#15)**; confirms Bath III p. 370 |
| `1478` | `late King` | `nomenclator` | King James; confirms Bath III pp. 274, 281, 284, 297 |
| `1479` | `late queen` | `nomenclator` | Queen Mary; confirms Bath III pp. 274, 281, 297 |
| `1494` | `overture` | `word` | — |
| `1595` | `Middleton` | `nomenclator` | — |

---

## 6. Audit of `HMC Bath III` p. 370 Conjectural Glosses & Cipher A vs. Cipher B

On `HMC Bath III` p. 370 (`bath3_p370_n0389.jpg`, Prior to Jersey, `1699, July 18. [N.S.] Paris`), the HMC editor appended the caveat: *"`*` The interpretation of the cipher is perforce conjectural."* Auditing it against `Legg (1921)` `No. 30–31` yields **two overrides** and **three confirmations**:

| Code | `HMC Bath III` p. 370 Conjecture | `Legg (1921)` Verified Value | Status |
|---:|---|---|---|
| `1127` | `[Calais]` | `France` (`No. 31`) | `OVERRIDDEN` |
| `833` | `[to parties of horse]` (for `221 833 414 221`) | `our` (in `45 (h) 833 (our) 89 (s)` = `hours`, `No. 31`) | `OVERRIDDEN` |
| `1454` | `[England]` | `England` (`No. 31`) | `CONFIRMED` |
| `1237` | `[French]` | `French` (`No. 31`, final para.) | `CONFIRMED` |
| `1255` | `[the French King's]` (`1255s`) | `French King` (`No. 30`, p. 303 top) | `CONFIRMED` |

### Critical Forensic Separation: `Cipher A` (1698–1699) vs. `Cipher B` (1700)
- **`Cipher A` (Prior's 1698–1699 Embassy Cipher — `Cat 8705`):** `late King = 1478`, `late queen = 1479`, `French King = 1255`, `the King = 1035`, `England = 1454`, `France = 1127`, `went = 540`, `this = 637`, `week = 865`, `our = 833`.
- **`Cipher B` (Manchester's 1700 Embassy Cipher — `HMC Bath III` p. 390, `bath3_p390_n0409.jpg`):** Completely **different** nomenclator used in Earl of Manchester → Jersey (`13 Jan 1700 N.S.`, Father Cosmo / Clerk): `late King = 1776`, `went = 887`, `him = 798`, `Majesty = 1621`. Excluded strictly from `Cipher A`.
- **Other unresolved `Cipher A` codes in *HMC Bath III*:** `1438` & `984` (p. 274), `1055` & `583, 588` (p. 325), `330` & `1129` (p. 330), `1228` (p. 370), plus `1487 [sic]` on p. 297 (likely scribal/print transposition of `1478`).

---

## 7. Next Steps to Complete the Break (Archive Pointers)

The `1698–1699` Paris Embassy nomenclator (`Cipher A`) codebook or additional contemporaneously deciphered dispatches should be consulted in:
1. **UK National Archives (`S.P. France`, vols. `154, 157–159`)** — cited in `Legg (1921)` source bibliography (and `S.P. 104/198–199` Foreign Entry Books).
2. **Longleat House, Prior Papers `XI–XII`** — originals behind `HMC Bath III` pp. 274, 284, 297, 307, 325, 329–330, 370 (to confirm whether `1454 489` lacks a comma and whether `1123d` carries `-d` in MS).
3. **Middleton Park MSS** (Earl of Jersey's papers) — source of `Legg (1921)` Appendix B `No. 31` (`15/25 July 1699`), where Jersey was asked to *"Uncipher the 2 next lines yourself"* and contemporaneous interlineations may survive on adjacent letters.

---

## 8. Primary-Source SHA-256 Manifest (`source_hashes.json`, `25` files)

| File | Bytes | SHA-256 |
|---|---:|---|
| `hmc_bath3_djvu.txt` | `1,958,079` | `3278039cfd6e82f8b5e63f64a534fc472901be6a77dcdeaf8ba58c090fa6974e` |
| `legg_prior_djvu.txt` | `865,433` | `d1733b598397d35aef3ebf1f2c58dbc7214d32bc71a6a5f4d5d92d83ea01b1c7` |
| `vernon_v1_djvu.txt` | `864,420` | `45839def7c9e7e05eda3b54cd49d1c0d561a449bcb2927498de1303435d0fe34` |
| `vernon_v2_djvu.txt` | `851,293` | `d2a4a50bd6e69d5f861a299fc64db6613e2f5f8ed340e0b27c23564999aa5fa8` |
| `vernon_v3_djvu.txt` | `581,307` | `e31b6f3f38323a0d7fd6dc28d2b4bdc59a2b5e3b1ec91b7d7c4f993dbba1e1cc` |
| `grimblot_djvu.txt` | `1,082,710` | `4d5858229102153786a37ba23dab5cf46ab8899722b462fb0457045cb74ffc00` |
| `bath3_p274_brocard_fn_2x.png` | `3,489,373` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_n0293.jpg` (p. 274) | `680,167` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_n0294.jpg` (p. 275) | `567,583` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p281_n0300.jpg` (p. 281) | `558,585` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p284_n0303.jpg` (p. 284) | `654,250` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p297_n0316.jpg` (p. 297) | `550,929` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p307_n0326.jpg` (p. 307) | `573,344` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p325_n0344.jpg` (p. 325) | `574,103` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p329_n0348.jpg` (p. 329) | `612,335` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p330_n0349.jpg` (p. 330) | `711,464` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p359_n0378.jpg` (p. 359) | `582,750` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p360_n0379.jpg` (p. 360) | `745,691` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p370_n0389.jpg` (p. 370) | `698,452` | *(verified in `source_hashes.json`)* |
| `hmc_bath3_pages/bath3_p390_n0409.jpg` (p. 390) | `756,512` | *(verified in `source_hashes.json`)* |
| `legg_pages/legg_n0313.jpg` (p. 300) | `758,635` | *(verified in `source_hashes.json`)* |
| `legg_pages/legg_n0315.jpg` (p. 302) | `740,387` | *(verified in `source_hashes.json`)* |
| `legg_pages/legg_n0316.jpg` (p. 303, No. 31) | `696,118` | *(verified in `source_hashes.json`)* |
| `legg_pages/legg_n0317.jpg` (p. 304) | `749,757` | *(verified in `source_hashes.json`)* |
| `legg_pages/legg_n0318.jpg` (p. 305) | `758,954` | *(verified in `source_hashes.json`)* |
| `fig_8705_prior_vernon_plate.png` (proof plate) | `1,108,717` | `a9dc9dff2432c86235bcbd05e096c12d7e4c3ffc24884761c4f30f216c43fc71` |
