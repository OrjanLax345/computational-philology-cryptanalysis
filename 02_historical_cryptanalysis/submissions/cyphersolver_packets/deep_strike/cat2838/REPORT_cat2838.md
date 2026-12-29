# Technical & Paleographic Report — Catalogue #2838 (`BnF Français 15567, f. 24r–v`, 15 January 1584)

## 1. Executive Summary & Archival Classification

- **Catalogue entry:** `#2838` (`cls: A`, currently `open` in `catalogue.json`) — Marshal Jacques II de Goyon de Matignon to the French Royal Court (King Henry III / Villeroy), Bordeaux, received **15 January 1584** (`BnF, Manuscrits, Français 15567, f. 24r–v`, old folio `30`, Gallica `ark:/12148/btv1b90639282`, IIIF views `f29`–`f30`).
- **Upfront archival disclosure:** High-resolution 6× bare-ink inspection of the 10-line clear French paragraph on the lower half of `f. 24r` establishes that it is **a contemporary 1584 *mise en clair* decipherment of the 12-line cipher block above it**, **not** a separate clear closing paragraph as `catalogue.json` `#2838` recorded (the 15 Nov 2026 vetter did not read the 16th-century secretary hand and misread `la Marque` as *"Mayenne"*). Accordingly, `#2838` is presented strictly as a **catalogue-correction, full bare-ink cipher/decipherment edition, boxed-lacuna recovery (`bon nom`), and complete `Matignon's Cipher-1` key reconstruction** paired with the undeciphered 70-line sibling dispatch `Cat #2840` (`BnF fr. 15568 ff. 151r–152r`, June 1584).
- **Prior cryptanalytic work credited:** **Satoshi Tomokiyo**, *"French Ciphers during the Reigns of Charles IX and Henry III"* (`https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1`, table `henryiii_Matignon1.png`), first reconstructed `Matignon's Cipher-1` from `BnF fr. 15567 ff. 24` and `54` without printing a transcription or reading of `f. 24r`.
- **Headline mechanical counts (`f. 24r`, 12 cipher lines, 500 bare-ink tokens):**
  - **Active key table (`key.tsv`):** **`68` active symbols = `45` attested `>= 2×` + `23` singletons (`1×`)**, **`0` zero-occurrence entries** (`46` homophonic letters/digraphs + `12` syllable/nomenclator codes + `10` verified nulls).
  - **Strict unmodified received whole words & character denominator:** **`121/126` (`96.0%`)** exact unmodified received whole words (`128` raw space-split tokens when `2×` `du le roy` is split on spaces), excluding `3` single-character bare-ink clerk slips (`danes` L7, `prouinmes` L7, `bellieurc` L11) and `2` nomenclator article-overlap occurrences (`du le roy` from `du` + `ROY="le roy"` on L6 and L10), with **`0` unresolved words**. On the `554` raw decoded characters (excluding spaces; `557` including the `3` internal spaces inside `ROY="le roy"`), **`547/554` (`98.7%`)** are strictly unmodified received characters excluding both the `3` bare-ink clerk-slip characters and the `4` intrusive `le`+`le` article-overlap characters from `2×` `du [le] roy` — or **`551/554` (`99.5%`)** excluding only the `3` bare-ink clerk-slip characters (`547/550 = 99.5%` against the 550-character target excluding the `4` overlap characters).
  - **1584 boxed lacuna recovered:** On clear line 6, the contemporary decipherer wrote `qui ayent bonne [        ]` with a drawn blank rectangle. Our bare-ink cipher decode recovers **`bon nom`** (`tri sat sl / 3d sp 8`, L7–L8) — explaining exactly why the 1584 secretary stalled: he misread the line-break `n / n` of `bon / nom` as feminine `bonn[e]`, leaving an opaque `om` (`sp 8`) before the nomenclator sign `VOUS`.

---

## 2. Provenance & Catalogue Metadata Corrections (`catalogue.json` `#2838`)

| Field | `catalogue.json` (15 Nov 2026) | Verified 6× Archival Finding |
|---|---|---|
| **Extent** | "ten lines of cipher signs, then a clear paragraph" | **12 cipher lines** (`500` tokens, vertical word bars `|`, sparse interlinear glosses) + **10-line contemporary 1584 decipherment** of those 12 lines |
| **Sender** | `unknown writer (signature not read)` | **Jacques II de Goyon, seigneur de Matignon, maréchal de France** (`f. 24v`: `Memoire en Chiffre de Mr de Matignon`; already listed in Omont & Auvray 1898, vol. I, p. 82: *"Dépêches chiffrées orig. de Matignon (fol. 24)"*) |
| **Recipient** | `Pomponne de Bellievre` | **French Royal Court (Henry III / Villeroy)** — NOT Bellièvre, whom the memoir names in the third person as Matignon's colleague on the ground in Bordeaux (*"à Mr de Bellièvre et moy"*, L10–L11) |
| **Date** | `Jan-Mar 1584` | **Received 15 January 1584** (`f. 24v`: `R[ecu]e le xve Janvier 1584`), confirmed by same-clerk control `xve Janvier 1584` on `f. 28v` (view `f34`, conjugate address leaf of `f. 25r`; `f. 25v` on view `f31` is blank) matching `f. 25r` internal date `le xve de Janvier 1584`, corroborated by `f. 29v` (view `f36`, Joyeuse endorsement `du xve Janvier / Re le xxiie 1584`) and chronological binding between `f. 23` (14 Jan 1584) and `f. 25` (15 Jan 1584). The `"14 de Janv. 84"` / Villeroy address on view `f29` left belongs to preceding `f. 23` (`Bellièvre Hautefort`, Grenoble). |
| **Place / Persons** | `Guyenne (Mayenne named in the clear)` | **Bordeaux** (`chasteau du Ha`, `pasant par ceste uille`); **`la Marque`** (NOT Mayenne; cipher L3 `I car f QUE` = `marque`, underlined in clear L3); **`regiment d'Oraison`**; **`Jollet`** = **Pierre de Malras, baron d'Yolet** (envoy of Henry of Navarre; clear L8 reads `a semé`, not *"a faim"*) |

---

## 3. Cryptanalytic & Key Table Advances (`Matignon's Cipher-1`)

Building directly on Satoshi Tomokiyo's `henryiii_Matignon1.png` reconstruction and adopting the shared value-neutral shape-based ASCII token set coordinated with Cat `#2840`, `f. 24r` and the all-null closing line of `f. 54r` (`view 60`) establish the following verified refinements and additions:

1. **Reclassification of `w3` (`≋`, triple wavy line) from null to `par` (`3/3` confirmed):** Tomokiyo listed `≋` as row 1 under `nulls`. On `f. 24r`, `w3` occurs three times and decodes **100% consistently to `par`**: `w3 c E` = `par ce` (L6, matching clear L5 `p[ar] ce`), `w3 c E oo W E` = `par ceste` (L9, matching clear L7 `p[ar] ceste`), and `w3 W a` = `party` (L12, matching clear L10 `p[ar]ti`). Moreover, `w3` does **not** appear in the all-null closing line of `f. 54r`.
2. **Double-letter digraph refinements:** `rho` (`ρ`, Tomokiyo `l-r4`) and `lp` (`∫+`, Tomokiyo `l-r5`) consistently encode **`ll`** on `f. 24r` (`uolleries`, `uoullu` ×2, `iollet`, `uille`, `bailler`, `bellieure`), and `sh` (capped cross, Tomokiyo `s-r5`) encodes **`ss`** (`eusse` L11, `leusse` L12).
3. **Newly resolved nomenclator codes & letter homophones (unlisted or uncertain in Tomokiyo):**
   - `VOUS` (tall sinuous `g`/`f`-loop, `2×`: L5 `ie uous en ai`, L8 `nom uous en userez`) = **`uous`** (*vous*)
   - `NOUS` (`ooo`, triple linked circle between vertical bars, `1×`: L10 `que lon | nous | a raportez`) = **`nous`**
   - `MR` (`□`, open square box, `1×`: L10 `a Mr de bellieure`) = **`Mr`** (*Monsieur*)
   - `AVEC` (`∫o`, tall integral + right `o`-loop, `1×`: L8 `userez | auec uostre prudence`) = **`auec`** (*avecq*)
   - `VOSTRE` (`12`, two-digit code, `1×`: L8 `auec uostre prudence`) = **`uostre`** (*vostre*)
   - `QUI` (curled `B`/`3`-loop, `4×`: L3 `quilz`, L4/L6/L11 `quil`) + `o_q` (faded/abbreviated oval before `hh` in L6 `par ce [qui]l importe`, `1×`, `probable`) + `gam` (standalone `q`-loop in L7 `gens | qui | aient`, `1×`) + `qu_arc` (tall sweeping hook before `Z` in L2 `qui`, `1×`, `probable`)
   - `g3` (`g` with attached `3`-tail, `4×`: L3 `quilz`, L8 `userez`, L9 `bruictz`, L10 `raportez`) and bare `g` (`1×`: L2 `scandalisez`) = **`z`** (filling Tomokiyo's empty `z` column!)
   - `e2` (cursive `2`-shaped `e`, `2×`: L6 `a le`, L6 `ne`) and `e9` (closed-top curved `e`, `1×`, `probable`: L11 `este`) = **`e`**
   - `ff` (`u-r5`, double vertical crossed stroke, `1×`: L7 `prouinces`) confirmed as **`u`/`v`**; `Y` (`f-r1`) confirmed at 6× zoom (`5×` total, incl. L11 `feust`; open top cup, not `9`).
4. **External archival verification of nulls (`BnF fr. 15567 f. 54r`, view 60):** Tomokiyo noted that the last line of `f. 54r` is all nulls. Native-resolution zoom of `f. 54r` directly confirms **`C`**, **`pl_o_pl`** (`+o+`), **`arr`** (`>>`), **`dc`** (`⧧`), **`q_null` + `ls`**, **`hh_null`** (large bold `#`), **`Ao`**, and **`M`** verbatim on that null line, leaving only `ex` (`!`, Tomokiyo `nulls-r2`, L5 end) outside it (`10` active null types, `12` total null tokens on `f. 24r`).

---

## 4. Complete Line-by-Line Cipher Transcription & Raw Unedited Decode (`f. 24r`)

| Line | Toks | Verbatim Bare-Ink Tokens (`|` = ink word bar) | Raw Unedited Mechanical Decode |
|---|---:|---|---|
| L01 | 46 | `C pl_o_pl | arr | y w dc q_null ls c sat X f mu 7 c iT w2 3d 4 | 9 inf 3 7 N | dia sat 3d W | tri E 4h w2 c sat X 6 T E 4 5 sl oo | T E tri 7` | `ilcourticiungbruitdontbeaucoupdegensdebi` |
| L02 | 47 | `E sl oo 5 | Om sat 3d W | oo c 4h 3d dia 4h hh 7 oo 5 g qu_arc Z E oo N QUE ROY w2 E X w W | Y 4h 7 f E | 9 car 7 lp E f | w E | f E 4` | `ensesontscandalisezquiestquele royueultfairebaillerlereg` |
| L03 | 44 | `7 8 E 3d N | dia sp inf car 7 oo sat 3d | 4h | w 4h I car f QUE | w E oo sat c 4h oo 7 sat 3d oo | QUI hh g3 | 8 E 3d sat 3d W | dia 7 c W` | `imentdoraisonalamarquelesocasionsquilzmenontdict` |
| L04 | 43 | `oo sat 3d N QUI hh | E Om W | 6 f E w2 E 3d X | dia E Y 4h 7 f E | X sat rho E f iT 5 Om | E W | T 4h w2 sat 7 f | X sat w2 rho` | `sontquilestpreuenudefaireuolleriesetdauoiruoull` |
| L05 | 47 | `X | Y 4h 7 inf E | oo X f 6 f E 3d dia inf E | hh 5 | c pl car oo N 5 4h w2 | dia w2 | pl car 7 E VOUS E 3d 4h 7 9 7 E 3d | X sat w2 rho X ex` | `ufairesurprendrelechasteauduhaieuousenaibienuoullu` |
| L06 | 44 | `car w2 E inf W 7 f | w3 c E | o_q hh | 7 8 6 sat f N 5 | 4d w e2 Om 5 inf w2 7 c E dia w2 ROY | E W QUI hh 3d e2 | el 4h X w N C` | `auertirparcequilimportealeseruicedule royetquilnefault` |
| L07 | 40 | `dc E 8 6 hh sat y E f dia 4h sl 5 Om oo 5 Om | 6 f sat ff 7 3d I E oo QUE | 4 E 3d oo | gam | 4h 7 E 3d W | tri sat sl` | `emploierdanessesprouinmesquegensquiaientbon` |
| L08 | 43 | `3d sp 8 VOUS E 3d X oo 5 f E g3 | AVEC VOSTRE 6 f X dia E 3d c E | 4h c sat w2 oo W X 8 E 5 | iT sat rho E W | 6 4h oo car 3d W` | `nomuousenuserezauecuostreprudenceacoustumeeiolletpasant` |
| L09 | 40 | `w3 c E oo W E | X 7 rho E 4h oo 5 8 E tri E 4h w2 c sat X 6 dia E 8 E oo c pl 4h 3d oo 9 f X 7 c N g3` | `parcesteuilleasemebeaucoupdemeschansbruictz` |
| L10 | 42 | `c sat 3d W f E | hh pl sat sl 3d E w2 f | hh_null dia w2 ROY | QUE hh sat 3d | NOUS | car | f 4h 6 sat f W E g3 | 4h MR | dia E 9 E lp 7 E w2` | `contrelhonneurdule royquelonnousaraportezaMrdebellieu` |
| L11 | 41 | `inf c | E W | 8 sat a | oo 7 7 E 3d | E w2 sh E | e9 oo W 5 | 4h dia w2 E f W 7 | 6 f E 8 7 E f QUI hh | Y E w2 oo N` | `rcetmoysiieneusseesteaduertipremierquilfeust` |
| L12 | 23 | `w3 W a 7 E hh 5 w2 sh E | Y 4h 7 W 4h f E oo W E inf Ao M` | `partyieleussefaitarester` |

### Raw Unedited Word-Segmented Stream (Zero Repairs)

```text
il court ici ung bruit dont beaucoup de gens de bien se sont scandalisez qui est que le roy ueult faire bailler le regiment doraison a la marque les ocasions quilz men ont dict sont quil est preuenu de faire uolleries et dauoir uoullu faire surprendre le chasteau du ha ie uous en ai bien uoullu auertir par ce quil importe a le seruice du le roy et quil ne fault emploier danes ses prouinmes que gens qui aient bon nom uous en userez auec uostre prudence acoustumee iollet pasant par ceste uille a seme beaucoup de meschans bruictz contre lhonneur du le roy que lon nous a raportez a Mr de bellieurc et moy si ien eusse este aduerti premier quil feust party ie leusse fait arester
```

### Bare-Ink Clerk-Slip & Nomenclator Overlap Audit (Kept Strictly Separate)

1. **`L07 pos 13` (`5` -> `[DEL]`):** `dia 4h sl 5 Om` decodes raw as `danes` (intrusive `5=e` after a dark/blotted `sl=n`) for `dans` (*dans ces provinces*). This slip directly explains why the 1584 decipherer first wrote `dassez` on clear line 6, then crossed it out and wrote `en ces` above it.
2. **`L07 pos 24` (`I` -> `c`):** `6 f sat ff 7 3d I E oo` decodes raw as `prouinmes` (bare ink shows upright serif `I=m` for `c` in `prouinces`; the faint contemporary interlinear gloss reads `prouinces`).
3. **`L11 pos 2` (`c` -> `E`):** `inf c` decodes raw as `[bellieu]rc` (bare ink shows angular `c` for `E=e` at the final letter of `bellieure`).
4. **Nomenclator article overlap (`L06`, `L10`):** `dia w2 ROY` (`du` + `le roy`) produces raw `du le roy` twice for `du roy` (standard 16th-century nomenclator behavior when a standalone `le roy` code follows `du`; counted strictly as `2` non-unmodified words in `121/126` and `4` intrusive `le`+`le` characters in `547/554 = 98.7%`, versus `551/554 = 99.5%` when excluding only the `3` bare-ink clerk-slip characters).

---

## 5. Cleaned 16th-Century French Reading & English Translation

### Cleaned 16th-Century French Reading

> Il court ici ung bruit dont beaucoup de gens de bien se sont scandalisez, qui est que le Roy veult faire bailler le regiment d'Oraison a la Marque. Les occasions qu'ilz m'en ont dict sont qu'il est prevenu de faire volleries et d'avoir voullu faire surprendre le chasteau du Ha. Je vous en ai bien voullu avertir, par ce qu'il importe a le service du Roy et qu'il ne fault emploier dans ces provinces que gens qui aient bon nom. Vous en userez avec vostre prudence acoustumee. Jollet, pasant par ceste ville, a seme beaucoup de meschans bruictz contre l'honneur du Roy, que l'on nous a raportez a Mr de Bellieure et moy; si j'en eusse este adverti premier qu'il feust party, je l'eusse fait arester.

### English Translation

> A rumor is circulating here at which many honest people are scandalized, namely that the King wishes to have the regiment of Oraison given to La Marque. The reasons they have given me for this [scandal] are that he is accused of committing robberies and of having tried to have the Château du Hâ taken by surprise. I have wished to warn you of this, because it matters to the King's service and because in these provinces one must employ only men who have a good name [reputation]. You will act upon this with your customary prudence. Jollet [Pierre de Malras, baron d'Yolet], passing through this city [Bordeaux], has spread many wicked rumors against the King's honor, which have been reported to M. de Bellièvre and myself; had I been informed of it before he departed, I would have had him arrested.

---

## 6. Contemporary 1584 Decipherment (`f. 24r` Lower 10 Lines) & `f. 24v` Endorsement

### Diplomatic 6× Bare-Ink Transcription of Lower 10 Lines (`f. 24r`)

*(Diplomatic convention: manuscript abbreviations are expanded in `[brackets]`, Tironian `9` is expanded as `[con]`, and the original absence of apostrophes is preserved verbatim as `dorayson`, `davoir`, `dassez`, `lhonneur`, `jen`, `leusse`, `q[ui]l`; apostrophe-supplied editorial rendering appears only in the Cleaned 16th-Century French Reading above.)*

| Line | Diplomatic 6× Bare-Ink Transcription |
|---|---|
| C01 | `Il c[ou]rt icy ung bruit don beaucoup de gens de bien se sont` |
| C02 | `scandalisez. qui est q[ue] le Roy veult f[air]e bailler le regiment dorayson` |
| C03 | `a la Marque  Les occasions q[ui]lz men ont dit sont q[ui]l est prevenu, de` |
| C04 | `f[air]e les volleries et davoir voullu f[air]e surprendre le chasteau du Ha, Je` |
| C05 | `vo[u]s en ay bien voulu advertir, p[ar] ce q[ui]l importe a le service du Roy et q[ui]l` |
| C06 | `ne fault employer [dassez -> interlinear: en ces] provinces q[ue] gens qui ayent bonne [        ]` |
| C07 | `vo[u]s en userez avecq v[ost]re prudence accoustumee, Jollet passant p[ar] ceste` |
| C08 | `ville a semé, beaucoup de meschans bruitz [con]tre lhonneur du Roy q[ue] lon no[us]` |
| C09 | `a raporté a Mr de bellieure et moy Si jen eusse esté adverti premier` |
| C10 | `q[ui]l feust p[ar]ti je leusse fait arrester` |

**Collation notes (Cipher vs. 1584 Decipherment):**
- **Boxed lacuna (Clear L6):** `bonne [        ]` vs. Cipher L7–L8 **`bon nom`** (`tri sat sl / 3d sp 8`).
- **Correction (Clear L6):** `[dassez -> en ces]` vs. Cipher L7 `dan[e]s ses`.
- **Orthographic / lexical divergences confirming independent encoding vs. fair-copy decipherment:** Cipher `dont` / `doraison` / `dict` / `de faire uolleries` / `auertir` / `acoustumee` / `pasant` / `bruictz` / `raportez` / `party` / `arester` vs. Decipherment `don` / `dorayson` / `dit` / `de f[air]e les volleries` (adding article `les`, both double-`l`) / `advertir` / `accoustumee` / `passant` / `bruitz` / `raporté` / `p[ar]ti` / `arrester` (both read `fait` on L12/C10).

### Diplomatic 6× Transcription of `f. 24v` Endorsement (View `f30`)

```text
Memoire en
Chiffre de Mr
de Matignon
R[ecu]e le xve Janvier
1584
```

**Paleographic control for `xve` (`15 January 1584`):** Comparing the day numeral at 6× against the exact same receiving clerk's endorsement on `BnF fr. 15567 f. 28v` (view `f34` left leaf, conjugate address leaf of the Pont-Saint-Esprit consuls' letter on `f. 25r` internally dated `le xve de Janvier 1584`; actual `f. 25v` on view `f31` left is blank) and `f. 29v` (view `f36` left leaf, Joyeuse endorsement `du xve Janvier / Re le xxiie 1584`) shows stroke-for-stroke identity: one cursive `x` + one closed-base chancery `v` (resembling `b`/`6` to modern eyes) + superscript `e`. Chronological binding (`f. 23` = 14 Jan 1584; `f. 25` = 15 Jan 1584; `f. 27` = 16 Jan 1584) independently corroborates **15 January 1584**.

---

## 7. Verified Historical & Bibliographic References

1. **Henri Omont & Lucien Auvray**, *Bibliothèque nationale. Catalogue général des manuscrits français. Ancien Saint-Germain français*, vol. I (`Nos 15370–17058 du fonds français`, Paris: Ernest Leroux, 1898), **pp. 81–82**, entry `XXVIII (15567). Règne de Henri III (1584, janvier–mars)` (former shelfmark `Saint-Germain, Harlay 329^7`; p. 82 explicitly records *"Dépêches chiffrées orig. de Matignon (fol. 24)"*).
2. **Gustave Baguenault de Puchesse** (ed.), *Lettres de Catherine de Médicis*, Collection de documents inédits sur l'histoire de France, **tome VIII (1582–1585)** (Paris: Imprimerie Nationale, 1901):
   - **p. 163** (Catherine de Médicis to Marshal de Matignon, Saint-Germain-en-Laye, 24 December 1583, and footnote 1 identifying **Pierre de Malras, baron d'Yolet**, envoy of Henry of Navarre in the Marguerite de Valois / Guyenne negotiations);
   - **pp. 164–165** (Catherine de Médicis to Pomponne de Bellièvre, 26 December 1583, spelling the envoy **`Iollet`** and citing *Recueil des lettres missives de Henri IV*, ed. Jules Berger de Xivrey, **t. I**, **p. 606**, for Henry of Navarre's 26 December 1583 letter dispatching the sieur d'Yolet to the King).
3. **Primary archival witnesses in `BnF, Manuscrits, Français 15567` (`ark:/12148/btv1b90639282`):**
   - `f. 24r–v` (views `f29`–`f30`): Target memoir of Marshal de Matignon, received 15 January 1584.
   - `f. 25r`, `f. 28v` (views `f30`, `f34`): Consuls of Pont-Saint-Esprit, `15 January 1584` (`f. 28v` conjugate address leaf carrying the `xve Janvier 1584` same-clerk numeral control; `f. 25v` on view `f31` is blank).
   - `f. 29v`, `f. 30r` (view `f36`): Left leaf `f. 29v` (Joyeuse endorsement `du xve Janvier / Re le xxiie 1584`, additional same-clerk `xve` control); right leaf `f. 30r` (Sieur Ferrand from Agen, `20 January 1584`, confirming Pomponne de Bellièvre had departed Bordeaux four days earlier (~16 January 1584) to negotiate with Henry of Navarre — matching Matignon's reference to `Mr de Bellieure et moy` in Bordeaux).
   - `f. 54r` (view `f60`): Matignon cipher letter in `Matignon's Cipher-1` closing with an all-null line verifying the null inventory.
4. **Satoshi Tomokiyo**, *"French Ciphers during the Reigns of Charles IX and Henry III"*, Cryptiana (`https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1`), first reconstruction of `Matignon's Cipher-1` from `BnF fr. 15567 ff. 24, 54`.

---

## 8. Primary-Scan SHA-256 Anchors

| Reference File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `f24r_full_2400.jpg` | BnF fr. 15567 f. 24r (full recto leaf, 2400px IIIF region) | 376,727 | `03907d3fffb70bd8e29885fbeafa751df604bb7ebe620185471ed834e82e704a` |
| `t_cip_L01_04_L.jpg` | BnF fr. 15567 f. 24r cipher lines 1-4 left (native IIIF tile) | 130,716 | `6601066bfe4bb76cbcff3d2556457107cedd2b32586a0ef2fc55f3b5229bce4b` |
| `t_cip_L01_04_R.jpg` | BnF fr. 15567 f. 24r cipher lines 1-4 right (native IIIF tile) | 133,336 | `c233a81a95e246a3d4925cebd8d6a9e1380119a5594d01327ebd566f510bf745` |
| `t_cip_L05_08_L.jpg` | BnF fr. 15567 f. 24r cipher lines 5-8 left (native IIIF tile) | 125,544 | `9a69faf17a2d7d864709c7a5a03482e6ef84677df8e99af421d2655ca3209727` |
| `t_cip_L05_08_R.jpg` | BnF fr. 15567 f. 24r cipher lines 5-8 right (native IIIF tile) | 127,980 | `5f44b272edc39cfc8af3763a5f3c2b8d48aa0fba733bb96c071bd079401eb433` |
| `t_cip_L09_12_L.jpg` | BnF fr. 15567 f. 24r cipher lines 9-12 left (native IIIF tile) | 112,138 | `005bc66a0513fc0400c310695e45241fb2fbfac2665b5b951e73cf74a747f30c` |
| `t_cip_L09_12_R.jpg` | BnF fr. 15567 f. 24r cipher lines 9-12 right (native IIIF tile) | 108,444 | `4117fd82ae9b2544b258611c0deb22c94979babcf316d6c6e8ada8751bacdaea` |
| `t_f24v_endorse_horiz_1x.jpg` | BnF fr. 15567 f. 24v endorsement rotated 270 deg (native IIIF tile) | 166,264 | `618de9596fa2668cb2bd0bed03e9c129248f82b828940d6245ddfe2e5700e4ff` |
| `ref_f54r_nulls_zoom.jpg` | BnF fr. 15567 f. 54r all-null closing line (native IIIF tile) | 90,505 | `c0de3b675943928ca5949a2aa0c73ae2803deae88dfcdbe7276153fd1ba50166` |
| `ref_f34_end.jpg` | BnF fr. 15567 f. 28v same-clerk xve=15 Jan 1584 control (native IIIF tile) | 97,026 | `b47552c2634b6528c49155eb77c18373a239b58aa396034e7bb516676d24eff2` |
| `tomokiyo_henryiii_Matignon1.png` | Satoshi Tomokiyo Cryptiana Matignon Cipher-1 table | 48,106 | `59411471957819b7f66934b1123ff93613451a2507059ed23f553b49b622dbda` |
