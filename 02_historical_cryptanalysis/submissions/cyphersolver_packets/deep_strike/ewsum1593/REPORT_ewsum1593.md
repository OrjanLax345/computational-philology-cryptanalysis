# Bare-Ink Paleographic Audit of `targets/ewsum1593/` (Cat #8924, #8925, #8926, #8928)

## 1. Executive Summary & Attribution

This report presents a native-resolution (`6x-10x` bare-ink) paleographic audit of four cipher letters from Willem Lodewijk of Nassau to Caspar van Ewsum (Groninger Archieven, 696 Familie van Ewsum, inv. 201, formerly 224) currently classified as `"read in part"` in `targets/ewsum1593/`: **Cat #8924** (scan 18, 26 June 1593), **Cat #8925** (scan 1, 12 July 1593), **Cat #8926** (scan 3, 3 August 1593), and **Cat #8928** (scan 7, 28 August 1593). We also inspected the native scans of **Cat #8929** (scan 12, 20 September 1593) and **Cat #8930** (scan 16, 3 May 1594) to verify their damage ceilings honestly without inflating coverage.

This audit builds directly on prior work and preserves exact upstream symbol nomenclature (`TL_0..LBR_2`, `NULL_*`, `NOM_GRONINGEN`) and strict unmodified word-scoring rules:

- **Daniel Bourdeau** (`PR #2206`, 12 December 2026; PR `#2229` review, 18 December 2026): located the seven cipher leaves in Groninger Archieven 696/201, linked them to *"Eusum"* in the KHA A23-311 inventory, identified the cell-for-cell identity between KHA A23-311 key 26 and the lower grid of `targets/nassaugrol1606/` (`C 667 frame 55`), and placed the write-up on procedural hold under the repository's **one-key-one-entry** rule pending merger of `targets/ewsum1593/` and `targets/nassaugrol1606/`.
- **Craig Vander Galien** (`PR #2229`, merged 18 December 2026): first full transcription, application of KHA A23-311 key 26 (`012`, `074-075`, `086-092`), bilingual Dutch/English edition, and `replay.py` / `words.tsv` / `control.tsv` verification suite (`403/481 = 83.8%` overall; `272/303 = 89.8%` across the four letters audited here).
- **Andrew Aymeloglu** (`targets/ewsum1593/aaymeloglu/`, 23 December 2026; `aaymeloglu/unsolved-ciphers`): independent blind second transcription from 4x enlargements without key or language context, which surfaced 21 disputed words in `words.tsv`, identified the omitted `u` in `8926 A.L05`, flagged four clear-text refinements, and established lower/upper word-share bounds.
- **Arnout Zeller**: earlier historical discussion of the Van Ewsum correspondence and decipherment of Johan van Ewsum's earlier register (`inv. 595`, `targets/ewsum1535/`).

**Scope & One-Key-One-Entry Context:** This packet resolves disputed bare-ink signs and upstream holes across Cat `#8924, #8925, #8926, #8928` and respects the maintainer's procedural hold: `ewsum1593` and `nassaugrol1606` share the identical 24-cell Pigpen box-and-dot grid (`KHA A23-311 key 26` = `C 667 frame 55` lower grid), so site publication awaits the maintainer's chosen merged folder structure.

## 2. Before vs. After Per-Letter Strict Scores

All scores apply the upstream strict rule: **only intact, unmodified, unbracketed alphabetic whole words in context count as firm**. Every clerk slip discovered on bare ink (`alse`, `em`, `enicr`, `edige`, `seloe`, `kngaende`, `iden`, `beslelt`, `an` for `uan`), the clerk's internal cancelled pen-slip stroke (`gesc[STRUCK]hieden`), and the whole-word nomenclator sign (`NOM_GRONINGEN` = `Groningen`) are excluded from the strict unmodified alphabetic numerator and logged explicitly.

| Cat | Scan & Written Date | Upstream `words.tsv` | Audited Strict Alphabetic | Delta | Excluded Non-Firm Items (Bare-Ink Verified) | Status |
|---|---|---:|---:|---:|---|---|
| **8924** | s18 · 26 Jun 1593 | 92 / 104 (88.5%) | **98 / 102 (96.1%)** | **+7.6 pp** | 3 clerk slips (`alse`, `em`, `enicr`) + 1 struck pen-slip (`gesc[STRUCK]hieden`); 99/102 (97.1%) if self-cancellation ignored | **>= 95.0% (`read`)** |
| **8925** | s01 · 12 Jul 1593 | 76 / 81 (93.8%) | **78 / 81 (96.3%)** | **+2.5 pp** | 3 clerk slips (`edige`, `seloe`, `kngaende`); 77/81 (95.1%) even if attested `derwers` is excluded as syncope | **>= 95.0% (`read`)** |
| **8926** | s03 · 3 Aug 1593 | 84 / 94 (89.4%) | **92 / 95 (96.8%)** | **+7.4 pp** | 3 clerk slips (`iden` for `luiden`, `beslelt`, `an` after `NULL_E` for `uan`); recovered omitted `u` at `A.L05.11` | **>= 95.0% (`read`)** |
| **8928** | s07 · 28 Aug 1593 | 20 / 24 (83.3%) | **23 / 24 (95.8%)** | **+12.5 pp** | 1 KHA-attested place sign (`NOM_GRONINGEN` = `Groningen`); **24/24 (100.0%)** including attested nomenclator | **>= 95.0% (`read`)** |
| **4-letter subtotal** | **Audited set** | **272 / 303 (89.8%)** | **291 / 302 (96.4%)** | **+6.6 pp** | 9 clerk slips, 1 cancelled stroke, 1 attested nomenclator | **4/4 >= 95.0%** |
| 8927 *(unchanged)* | s19 · 3 Aug 1593 | 28 / 29 (96.6%) | 28 / 29 (96.6%) | 0.0 pp | Already `read` upstream | `read` |
| 8929 *(honest hold)* | s11-12 · 20 Sep 1593 | 49 / 77 (63.6%) | Unchanged | — | Confirmed tears, smears, and 5-6 whole signs on scan 12 | Keep `read in part` |
| 8930 *(honest hold)* | s16 · 3 May 1594 | 54 / 72 (75.0%) | Unchanged | — | Confirmed faded/abraded postscript edge and whole signs on scan 16 | Keep `read in part` |
| **Full 7-letter dossier** | `8924-8930` | **403 / 481 (83.8%)** | **422 / 480 (87.9%)** | **+4.1 pp** | 5 of 7 letters at or above 95.0% strict alphabetic share | **5/7 `read`** |

## 3. Key System & Attestation Hygiene

- **Surviving Period Key:** Koninklijk Huisarchief (The Hague), `KHA A23-311`, key 26, scans `012` (row 1), `074` (*Eusum* alphabet, nulls, military/supply signs), `075` (*Eusum* places, personal names, numbers), and `086` (*Ewsum* alphabet and expanded nulls). Cell-for-cell identical to the 24-letter lower grid of `targets/nassaugrol1606/lower-grid.tsv` (`C 667 frame 55`).
- **Active Key Hygiene (`key.tsv`):** **42 active entries** attested across the 1,830 tokens of Cat `#8924, #8925, #8926, #8928`:
  - **22 letter signs** (`a-p, r-y`; `TR_1 = q` and `LBR_2 = z` do not occur in these four Dutch letters and are omitted from `key.tsv` so zero-occurrence count is strictly `0`). All 22 active letters occur `>= 2x`.
  - **18 null shapes** (16 attested `>= 2x`; 2 singletons: `NULL_LBAR` in `8924 A.L03`, `NULL_D` in `8928 B.L07`).
  - **1 nomenclator whole sign** (`NOM_GRONINGEN` = `Groningen`, singleton `1x` in `8928 B.L06.21`, directly attested on `KHA A23-311` scan `075` col. 2 line 7).
  - **1 cancelled ink marker** (`[STRUCK]`, singleton `1x` in `8924 B.L15` between `c` and `h` of `geschieden`).
  - **Attestation split:** `42 active entries = 38 attested >= 2x + 4 singletons (1x)`; **0 zero-occurrence entries**; 100% bijective on all 22 active letters.
  - **Resolution of `RB2` in `aaymeloglu/`:** Direct inspection of `KHA A23-311` scans `074` and `086` confirms that 2-dot glyphs terminate at `LBR_2 = z`; **no `BR_2` (`RB2`) cell exists in key 26**. On native `6x-10x` crops of `8926`, both `A.L01.5` (*syn*) and `E.L15.18` (*geschuts*) are `BR_1` (`s`) accompanied respectively by a stray speck above the glyph (`A.L01.5`) and a thickened inner nib-turn serif (`E.L15.18`).

## 4. Letter-by-Letter Bare-Ink Findings (6x-10x Native IIIF Scans)

### 4.1 Cat #8924 (Scan 18, `2503x3823`, 26 June 1593, Leeuwarden)
1. **Both `[BLOT]` holes eliminated on 10x bare ink:**
   - `A.L08.24` (previously `[BLOT]`): the complete iron-gall `NULL_TLRH` (crossbarred cap `A`) sits directly above the pale tan foxing stain, identical to `A.L08.23` immediately to its left.
   - `A.L09.25` (previously `[BLOT]`): the complete iron-gall `NULL_F` shines cleanly through the translucent stain, followed by `NULL_LBRH NULL_TLBV NULL_BOXV` and `uan runen`.
   - Eliminating these two phantom word slots reduces `8924`'s cipher word denominator from `104` to `102` and restores a completely continuous military sentence: *nemen oeck mede twe halue corteuwen om den uiant uan runen ende ter klenke te doen rumen* ("we are also taking along two half-culverins to make the enemy evacuate Ruinen and Ter Klencke").
2. **All 10 remaining upstream holes confirmed firm on bare ink:** `gnogsame` (`A.L07`, 16c eastern Dutch syncope for *genoegsame*), `twe`, `halue`, `corteuwen` (standard 16c artillery *kartouwen*), `uan`, `runen` (Ruinen, Drenthe), `ende`, `ter`, `klenke` (Ter Klencke fortified manor near Oosterhesselen, Drenthe), and `moders` (`C.L20`, plain Dutch noun *moders* in *steinwycks moders huis*; compare `Steenwycks huis` on `KHA 075` col. 2).
3. **5 upstream glyph/spelling misreadings corrected (all 5 valid 16c Dutch, remain firm):**
   - `A.L05.20-25`: `perden` (only one `TBLR_0 = e` on bare ink, not `peerden`).
   - `B.L11.10-14`: `uiant` (`TL_2 = t` with two vertical dots and no right leg, not `uiand`).
   - `B.L15.10-14`: `solde` (`TLB_1 = l` with one central dot, not `soude`).
   - `C.L17.6-15`: `uersterckt` (`TL_1 = k` with bold dot clearly present between `c` and `t`, not `uersterct`).
   - `C.L19.1-6`: `luiden` (`TLB_1 = l` three-wall left bracket with one central dot, not `guiden`; *condigen luiden* = "knowledgeable people").
   - `B.L13.28-33` (`konnen`) and `C.L18.11-13` (`tyt`) both verified firm on 6x bare ink (`TBLR_1 = o` has 1 dot; `TBLR_2 = y` has 2 crisp vertical dots).
4. **3 genuine clerk slips + 1 internal cancelled stroke logged and excluded from strict firm count:**
   - `B.L12.29`: `TBLR_0 = e` (0 dots) -> bare-ink **`alse`** (1-dot omission slip for *also*).
   - `B.L13.8`: `TBLR_0 = e` (0 dots) -> bare-ink **`em`** (1-dot omission slip for *om*).
   - `B.L14.37`: `TRB_1 = r` (1 bold dot inside `]`) -> bare-ink **`enicr`** (1-dot addition slip for *enich*).
   - `B.L15.28-29`: heavy vertical ink cancellation stroke between intact `LB_0` (`c`) and `TRB_0` (`h`) -> **`gesc[STRUCK]hieden`**, conservatively excluded from the `98/102 (96.1%)` strict count (`99/102 = 97.1%` if the clerk's self-cancellation is treated as deleted ink).
5. **Clear-text verification (5x):** `aldaer is verloepen` confirmed (correcting upstream `voorloopen`); closing `to rugge comende` confirmed; date `Datum Leuwarden den 26 Junij 1593.` and autograph signature `Wilhelm Ludwig Graeff zu Nassau.` verified.

### 4.2 Cat #8925 (Scan 1, `2469x3789`, 12 July 1593, Leeuwarden)
1. **All 5 upstream holes confirmed crisp on 6x bare ink and period-attested:**
   - `A.L03.1-7` (`derwers`): all 7 glyphs sharp; attested verbatim in 16c Dutch (*BMHG*, *derwers te trecken*).
   - `A.L05.9-11` (`den`): crisp `TLR_0 TBLR_0 TLR_1`; standard 16c Dutch dative plural relative pronoun (*soldaten, den die wegen ... kondich syn*).
   - `A.L07.25-27` (`opt`): crisp `TBLR_1 LBR_1 TL_2` with two distinct vertical dots inside `TL_2` (`t`), eliminating upstream `TL_2?`.
   - `B.L09.7-14` (`an besten`): all 8 glyphs sharp; attested verbatim in Egbert Alting's Groningen diary (*guederen an besten verwaert*; cf. Willem Lodewijk's clear *am/an besten* in `8929`).
2. **1 upstream misreading corrected (`D.PS03.8-14`):** Bare ink at 8x shows **`die uiant`** (`TLR_0 BR_0 TBLR_0` + `TLB_2 BR_0 TL_0 TLR_1 TL_2`), correcting upstream `de uiandt` (which skipped the unmistakable `BR_0 = i` and hallucinated a `TLR_0 = d` before `t`). A pale tan smudge touches the right side of `TL_2`, explaining why one blind reader in `aaymeloglu/` considered `LTR2`.
3. **3 genuine bare-ink clerk slips identified and excluded from strict firm count:**
   - `A.L04.16`: completely empty `TLR_0 = d` (0 dots) -> bare-ink **`edige`** (1-dot omission slip for *enige*).
   - `A.L07.18`: closed four-wall square with one dot `TBLR_1 = o` -> bare-ink **`seloe`** (clerk slip for *selue*).
   - `C.PS01.1`: bold interior iron-gall dot inside `TL_1 = k` -> bare-ink **`kngaende`** (1-dot addition slip for *angaende*).
   - Result: **78 / 81 (96.3%)** strict unmodified whole words (and still **77 / 81 = 95.1%** even if `derwers` is excluded as a syncopated variant of *derwerts*).
4. **Clear-text verification (4x):** Postscript `Wij hebben u meijnunge van Vlcke verstaen` confirmed cleanly (`Vlcke` intact, no `[?]`); `Twelck nadin wij nodich vinden` and date `Datum Leuwarden den 12 Julij. 1593.` verified.

### 4.3 Cat #8926 (Scan 3, `2552x3845`, 3 August 1593, Leeuwarden)
1. **1 omitted cipher word recovered (`A.L05.11`):** At 6x bare ink, `A.L05.11` is unambiguously `TLB_2` (`[.. = u`, two horizontal dots, open middle) rather than `NULL_E`, restoring **`by u te bescheiden`** ("to summon to you") and increasing `8926`'s word denominator from `94` to `95` while resolving upstream `[by?]`.
2. **8 of 10 upstream holes confirmed firm on bare ink:** `op` (`A.L02`, standard 16c Dutch *hier op te syn* = "to break camp / set out from here"), `die` (`A.L04`), `by` (`A.L05`, now joined to recovered `u`), `na` (`C.L09`), `an` (`C.L10`), `u` (`C.L10`), **`holt`** (`E.L14.28-31`, `TLB_1 = l` with single central dot, 16c eastern Dutch imperative *holt* = "hold/keep", correcting upstream `[hout?]`), and `twe` (`E.L14.32-34`).
3. **8 upstream glyph/spelling misreadings corrected (all valid 16c Dutch, remain firm):**
   - `A.L03.23`: `te` (`TBLR_0 = e`, empty square, not `to`).
   - `A.L04.44`: `graefschap` (`LBR_1 = p`, bold central dot inside cup, not `graefschaf`).
   - `A.L05.5`: `bentem` (`TBLR_0 = e`, empty square, not `bentom`).
   - `A.L06.4`: `uan` (`TLB_2 = u` with two clear dots, not `NULL_E` + `an`; *uan de wech*).
   - `B.L07B.8`: `swol` (`LB_2 = w` open top with two dots, not `suol`).
   - `C.L09.17` & `24`: `contschap wt` (`TL_2 = t` and `LB_2 = w`, plus a second vertical null `NULL_TLBV` after `NULL_M`; not `condschap ut`).
   - `D.L12.11`: `datelich` (`TRB_0 = h`, right-hand bracket with zero dots, valid 16c eastern Dutch, not `datelick`).
   - `E.L15.16-23`: **`geschuts`** (10x bare ink shows an unmistakable `BR_1 = s` immediately after `TL_2 = t`, restoring the grammatical genitive *stucken geschuts* missed upstream).
   - Also removed phantom `NULL_SHIN` at `C.L08B.23` (`diuerse` is followed directly by `personen` on bare ink).
4. **3 non-firm clerk slips honestly excluded from strict firm count:**
   - `A.L04.24-27` (`iden`): 10x bare ink shows two solid-bar `NULL_E` signs immediately before `iden` (clerk confusion of `[. [.. = lu` with `E E` in *luiden*).
   - `C.L08B.9` (`beslelt`): 6x bare ink shows `TLB_1 = l` (bottom bar + single dot) instead of `TL_2 = t` (clerk slip for *bestelt*).
   - `E.L14.37-39` (`an` for `uan`): 10x bare ink shows a continuous middle bar attached to the left spine on `E.L14.37` (`NULL_E`, matching `E.L14.45` on the same line, rather than two separate dots `TLB_2 = u`), leaving bare-ink `an` where syntax requires *uan* (*holt twe [u]an die beste stucken geschuts*).
   - Result: **92 / 95 (96.8%)** strict unmodified whole words.

### 4.4 Cat #8928 (Scan 7, `2670x3884`, 28 August 1593, Wedde)
1. **All 3 alphabetic upstream holes confirmed crisp on 5x-6x bare ink:**
   - `A.L04.19` (`het`): `TBLR_0` is a clean four-wall empty square (`e`).
   - `B.L06.3` (`des`): `BR_1` has a crisp single interior dot (`s`).
   - `B.L06.8` (`uiants`): `TL_2` has two crisp vertical interior dots (`t`).
2. **Nomenclator whole sign `B.L06.21` (`NOM_GRONINGEN`):** Crisp circle with central dot (`⊙`), matching `KHA A23-311` scan `075` col. 2 line 7 (`Groningen`) exactly. Counted outside the strict alphabetic-only denominator: **23 / 24 (95.8%)** alphabetic-only, **24 / 24 (100.0%)** including the KHA-attested place sign.
3. **Right-edge check & clear text:** Final sign of `B.L06.47` (`connen`) retains its right vertical leg near the paper edge (`TLR_1 = n`, confirming `connen`). Clear-text imperative `Ende schryff ons noch desen dach` (double-`f` crossbarred), date `Datum Wedde den 28 Augusti. 1593`, and autograph signature verified.

### 4.5 Honest Ceiling Check on Cat #8929 and #8930
- **Cat #8929 (scan 12, `4924x3893`):** Direct visual inspection confirms paper tears, smeared regions, and 5-6 whole-word nomenclator signs (`Jan van der Stappen`, `Gramsbergen` x2, `Coevorden`, `geschut`, `soldaten`). Honestly remains **`read in part`**.
- **Cat #8930 (scan 16, `2530x3700`):** Direct visual inspection confirms severe ink abrasion along the left edge of the postscript (`D.PS01-02`) alongside whole-word signs (`Emlcamp`, `die viandt`). Honestly remains **`read in part`**.

## 5. Raw Mechanical Output vs. Cleaned Early Modern Dutch & English Translations

Raw unedited mechanical output (with clerk slips and `[STRUCK]` preserved verbatim) is kept strictly separate from the cleaned diplomatic Dutch and English translations below.

### Cat #8924 (26 June 1593, Leeuwarden)
- **Raw unedited mechanical output:**
  - `Run A:` `wy hebben secours uan syn excellentie becomen ende stellen den tueden iuly to meppel to syn met acht compaignien perden ende uyftyn uendels to uoet om het huis met gnogsame noetdruft te uersien nemen oeck mede twe halue corteuwen om den uiant uan runen ende ter klenke te doen rumen`
  - `Run B:` `of die uiant den wech by schonebeck alse gemaeckt heft em daer ouer te konnen marcheren ende daerdeur ons enicr belet solde connen gesc[STRUCK]hieden`
  - `Run C:` `ofte hy sich oeck by schonebec uersterckt heft schickende ons tegen die tyt enige condigen luiden te gemoet die ons met het conuoy uerby steinwycks moders huis deurbrengen`
- **Cleaned Early Modern Dutch (with clear-text frame; editorial slip repairs bracketed):**
  Wilhelm Ludewich Graue to Nassouw, Catzenelbogen etc. Stadthouder in Vrieslandt etc. Edele Erentveste lieue besunder, ⟦wy hebben secours uan syn excellentie becomen ende stellen den tueden iuly to meppel to syn met acht compaignien perden ende uyftyn uendels to uoet, om het huis met gnogsame noetdruft te uersien, nemen oeck mede twe halue corteuwen om den uiant uan runen ende ter klenke te doen rumen.⟧ Wilt ons datelick aduerteren ⟦of die uiant den wech by schonebeck als[o] gemaeckt heft [o]m daer ouer te konnen marcheren ende daerdeur ons enic[h] belet solde connen geschieden.⟧ Oock wat middeler wijl bij den viandt aldaer is verloepen, ⟦ofte hy sich oeck by schonebec uersterckt heft, schickende ons tegen die tyt enige condigen luiden te gemoet die ons met het conuoy uerby steinwycks moders huis deurbrengen.⟧ Beveelt dese soldaten wat wech sy best, to rugge comende, nemen, op dat sy onser niet faillieren. Hiermede blyft Gode bevolen. Datum Leuwarden den 26 Junij 1593. Uwe seer goede vrundt, Wilhelm Ludwig Graeff zu Nassau.
- **English translation:**
  Willem Lodewijk, Count of Nassau, Katzenelnbogen etc., Stadtholder in Friesland etc. Noble, honourable, dear special [friend], ⟦we have received reinforcements from His Excellency and intend to be at Meppel on the second of July with eight companies of horse and fifteen ensigns of foot to supply the house with sufficient provisions; we are also taking along two half-culverins to make the enemy evacuate Ruinen and Ter Klencke.⟧ Inform us at once ⟦whether the enemy has so prepared the road by Schoonebeek as to be able to march across it and thereby cause us any hindrance.⟧ Also [inform us] what has transpired there with the enemy in the meantime, ⟦and whether he has also fortified himself by Schoonebeek, sending us by that time some knowledgeable men to meet us who can bring us through with the convoy past Steenwijck's mother's house.⟧ Instruct these soldiers which route they had best take on returning, so that they do not miss us. Herewith remain commended to God. Given at Leeuwarden on 26 June 1593. Your very good friend, Wilhelm Ludwig, Count of Nassau.

### Cat #8925 (12 July 1593, Leeuwarden)
- **Raw unedited mechanical output:**
  - `Run A:` `also wy uan meninge syn so haest die uiant ouer ryn comt enich uolck derwers te schicken tot uollencomene defencie des huises so sult gy edige uan de getrouste ende bekanste soldaten den die wegen ouer die morassen kondich syn so op die twente als die drente harwarts tot ons datelick schicken die het seloe uolck opt sekerste mogen geleiden`
  - `Run B:` `om sulx an besten te beleiden`
  - `Run C:` `kngaende een put by de poerte te maken`
  - `Run D:` `so haest die uiant ouer ryn comt`
- **Cleaned Early Modern Dutch (editorial slip repairs bracketed):**
  Wilhelm Ludewich Graeff to Nassouw, Catzenelbogen etc. Stadthouder in Vrieslandt etc. Edele Erentveste, lieue besunder, ⟦also wy uan meninge syn, so haest die uiant ouer ryn comt, enich uolck derwers te schicken tot uollencomene defencie des huises, so sult gy e[n]ige uan de getrouste ende bekanste soldaten, den die wegen ouer die morassen kondich syn so op die twente als die drente, harwarts tot ons datelick schicken, die het sel[u]e uolck opt sekerste mogen geleiden.⟧ Ende ons hiervan u aduyss to laten commen, ⟦om sulx an besten te beleiden.⟧ Hiermede blyft Gode bevolen. Datum Leuwarden den 12 Julij. 1593. U seer goede vrundt, Wilhelm Ludwig Graeff zu Nassau.
  [Postscript] Wij hebben u meijnunge van Vlcke verstaen ⟦[a]ngaende een put by de poerte te maken.⟧ Twelck nadin wij nodich vinden, sult ghij datelick ⟦so haest die uiant ouer ryn comt⟧ sulx te wercke stellen.
- **English translation:**
  Willem Lodewijk, Count of Nassau, Katzenelnbogen etc., Stadtholder in Friesland etc. Noble, honourable, dear special [friend], ⟦since we intend, as soon as the enemy crosses the Rhine, to send some troops thither for the full defence of the house, you shall at once send hither to us some of the most faithful and best-acquainted soldiers, to whom the routes across the marshes both towards Twente and towards Drenthe are known, so that they may guide those troops most safely.⟧ And let us receive your advice thereon, ⟦in order to direct this in the best manner.⟧ Herewith remain commended to God. Given at Leeuwarden on 12 July 1593. Your very good friend, Wilhelm Ludwig, Count of Nassau.
  [Postscript] We have understood your opinion from Ulcke ⟦concerning digging a well by the gate.⟧ Since we deem this necessary, you shall at once, ⟦as soon as the enemy crosses the Rhine,⟧ put it into effect.

### Cat #8926 (3 August 1593, Leeuwarden)
- **Raw unedited mechanical output:**
  - `Run A:` `wy syn uan meninge den uierden hier op te syn om den negenden deses tot swol an te comen waer tegen gy niet sult laten die iden wt die graefschap bentem by u te bescheiden die ons die anwysinge uan de wech op lingen doen mogen`
  - `Run B:` `op swol laten weten`
  - `Run C:` `oick beslelt diuerse personen die ons alle contschap wt het oldamt na couoorden ende an u sullen brengen`
  - `Run D:` `datelich op swol te gemote schicken`
  - `Run E:` `so die uiant met enige ruterie ouer het moer passeerde holt twe an die beste stucken geschuts tegen onse ancomste gereet`
- **Cleaned Early Modern Dutch (editorial slip repairs bracketed):**
  Wilhelm Ludewich Graue to Nassou, Catzenelbogen etc. Stadtholder in Vrieslandt etc. Edele Erentveste lieue besunder, ⟦wy syn uan meninge den uierden hier op te syn om den negenden deses tot swol an te comen, waer tegen gy niet sult laten die [lu]iden wt die graefschap bentem by u te bescheiden, die ons die anwysinge uan de wech op lingen doen mogen.⟧ Ende voort alle gelegenheit, na luyt onse vorige schriven, ⟦op swol laten weten.⟧ Wij hebben ⟦oick bes[t]elt diuerse personen die ons alle contschap wt het oldamt na couoorden ende an u sullen brengen.⟧ Wat ghij daervan ende sunst van den viandt verneemt, sult ghij ons ⟦datelich op swol te gemote schicken,⟧ insonderheyt oock ⟦so die uiant met enige ruterie ouer het moer passeerde. holt twe [u]an die beste stucken geschuts tegen onse ancomste gereet.⟧ Hiermede blyft Gode bevolen, Datum Leuwarden, den 3 Augusti 1593. U goede vrundt, Wilhelm Ludwig Graeff zu Nassau.
- **English translation:**
  Willem Lodewijk, Count of Nassau, Katzenelnbogen etc., Stadtholder in Friesland etc. Noble, honourable, dear special [friend], ⟦we intend to set out from here on the fourth in order to arrive at Zwolle on the ninth of this month, by which time you shall not fail to summon to you the men from the county of Bentheim who can show us the road to Lingen.⟧ And furthermore, according to our previous letter, ⟦let us know all circumstances at Zwolle.⟧ We have ⟦also appointed several persons who will bring all intelligence from the Oldambt to Coevorden and to you.⟧ Whatever you learn from this and otherwise about the enemy, you shall ⟦send at once to meet us at Zwolle,⟧ especially also ⟦if the enemy crossed the marsh with any cavalry. Keep two of the best pieces of artillery ready for our arrival.⟧ Herewith remain commended to God, Given at Leeuwarden, on 3 August 1593. Your good friend, Wilhelm Ludwig, Count of Nassau.

### Cat #8928 (28 August 1593, Wedde)
- **Raw unedited mechanical output:**
  - `Run A:` `dewyl wy gedenken met het leger derwerts te comen`
  - `Run B:` `of wy daer met den leger des uiants deurtocht na {Groningen} oeck sullen beletten connen`
- **Cleaned Early Modern Dutch:**
  Edele, Erentveste, lieue besunder. Wij begeren ghij wilt niet laten, ons alle uijren t'aduerteren, wat ghij van des viandts ouercompste ouer Rhijn verneemt, ⟦dewyl wy gedenken met het leger derwerts te comen.⟧ Ende schryff ons noch desen dach ⟦of wy daer met den leger des uiants deurtocht na {Groningen} oeck sullen beletten connen.⟧ Daerto wij ons verlaten etc. Hiermede Gode bevolen, Datum Wedde den 28 Augusti. 1593. U goede vrundt, Wilhelm Ludwig Graeff zu Nassau.
- **English translation:**
  Noble, honourable, dear special [friend]. We desire that you will not fail to advise us at all hours of what you learn concerning the enemy's crossing of the Rhine, ⟦since we intend to come thither with the army.⟧ And write to us this very day ⟦whether with the army there we shall also be able to block the enemy's passage towards Groningen.⟧ On this we rely etc. Herewith commended to God, Given at Wedde on 28 August 1593. Your good friend, Wilhelm Ludwig, Count of Nassau.

## 6. Reproducibility & License

Run `python -W error -B verify_ewsum1593.py` to mechanically replay all 56 cipher lines (1,830 tokens), confirm zero 0-occurrence keys, verify exact alignment against all 302 words, and check byte-identical TSV and SHA-256 parity. All original work in this directory is released under the scoped MIT License (`LICENSE`).
