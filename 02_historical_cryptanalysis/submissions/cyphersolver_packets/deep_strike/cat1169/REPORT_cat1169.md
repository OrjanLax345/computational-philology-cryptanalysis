# Independent Foli@ Manuscript Verification & Fuller Reading Audit: Catalogue #1169 (`targets/hacki1668`)

**Correspondents:** Père Michel Antoine Hacki (Cistercian prior, Queen Christina's agent in Poland) → Queen Christina of Sweden (Rome)  
**Date Range:** 31 October 1668 – 19 April 1669 (Polish royal interregnum & 1669 election)  
**Repository:** Bibliothèque universitaire historique de médecine, Université de Montpellier — `H 258` t. 4 (ff. 312–354; Foli@ 3642), `H 258 bis` vol. 1 (ff. 55–60; Foli@ 3648), and `H 258` t. 9 (ff. 56v–99r; Foli@ 3647)  
**Classification:** Independent bare-ink manuscript verification, codicological audit, and fuller reading of existing `targets/hacki1668/` (status: **decoded; partial under strict period-witness-only read bar**)

---

## 1. Prior-Work Reconciliation & Scope

This audit builds directly on — and explicitly credits — two prior contributions and maintainer reviews on `dbourdeau/cyphersolver`:

1. **Brice Dudout (`bdudout`, issue #1135, 1 Dec 2026):** Located `H 258` t. 4, `bis 1`, and t. 9 online on Foli@, described the French 2-digit homophonic + 3-digit alphabetical nomenclator + null (`3`, `80`–`88`) architecture, confirmed that none of the five period tables in `H 258` t. 10 (`ff. 257–261`, lead #1173) matches Hacki's cipher, and ran two RFC 3161-timestamped held-out tests on an 88-code rebuild (`0.709` and `0.764` letter accuracy vs. `0.85` bar; missing name codes).
2. **Viktor Kvant (`Precatio`, ORCID `0009-0005-3886-6007` / Tydverk, PR #1645, issue #1646, PR #1673, 9–10 Dec 2026; reservation expired 23 Dec 2026):** Filed `targets/hacki1668/` with a 145-code key (`105 W`, `32 AC`, `4 P`, `4 U`), 177 training runs across 7 period-glossed / *Mise en clair* letters, 537 unglossed runs / 870 cipher words (`753/870 = 86.6%` pure `W`), pooled LOLO `0.8448`, and `verify_and_validate.py`; discovered contemporary *Mise en clair* copies for `16 Nov 1668` (`t. 4 ff. 329r–v`) and `18 Jan 1669` (`t. 4 ff. 345r–v`).
3. **Daniel Bourdeau (`dbourdeau`, Round 32–33 reviews, updated 17 Dec 2026):** Kept `targets/hacki1668` in progress (`not read`) because (a) Foli@ was refused by the maintainer's network proxy so **no manuscript comparison** had been performed; (b) open folio/gloss conflicts remained between #1135 and #1646 (`ff. 313, 317, bis 57r–58r, 328r–v/329r–v`); (c) `H 258` t. 9 had not yet been searched for period witnesses of the 32 `AC` codes; (d) pooled LOLO (`0.8448`) sat `0.0052` below `0.85`; and (e) the 6 gutter cuts and `P`/`U` anomalies had not been independently verified on bare ink.

**Public Archival Links (no manuscript images redistributed; Calames requires reproduction authorisation):**
- Foli@ `H 258` t. 4: `https://folia.scdi-montpellier.fr/recherche-folia/3642` (IIIF v3: `https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/3642/manifest.json`)
- Foli@ `H 258 bis` vol. 1: `https://folia.scdi-montpellier.fr/recherche-folia/3648` (IIIF v3: `https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/3648/manifest.json`)
- Foli@ `H 258` t. 9: `https://folia.scdi-montpellier.fr/recherche-folia/3647` (IIIF v3: `https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/3647/manifest.json`)
- Calames no. 234 (16 Nov 1668): `https://calames.abes.fr/pub/ms/Calames-201911891124348`
- Calames no. 251 (20 Feb 1669): `https://calames.abes.fr/pub/ms/Calames-2019118911243425` — **cataloguing typo confirmed on-page:** Calames prints `F. 251`, which is a typo for **`H 258` t. 4 `ff. 351r–351v`** (`de Breslau le 20 du Fevrier 1669`; the immediately following leaf, `ff. 352r–352v`, is the 19 April 1669 Warsaw despatch).
- Calames `H 258` t. 9: `https://calames.abes.fr/pub/ms/D01041352`

---

## 2. Exhaustive Codicological Audit (`H 258` t. 4, `bis 1`, and `t. 9`)

We retrieved and visually inspected **97 full-resolution Foli@ microfilm spreads** (`2784–3232 × 2352` px): **38 spreads** of `H 258` t. 4 (`ff. 312–354` plus misplaced canvas 410 = `f. 319v`), **7 spreads** of `H 258 bis` vol. 1 (`ff. 54v–61r`), and **52 spreads** of `H 258` t. 9 (front cover *sommaire* canvases 1–8 + **all 44 spreads** `c072–c115` covering `ff. 56v–99r`: *Lettere al P. Hacki* nos. 63–69, *Lettere del P. Hacki* nos. 70–73, and *Instructions pour le P. Hacki* nos. 74–79, plus the Polish Senators table on `f. 101r`).

### A. Definitive `H 258` t. 9 Witness Sweep
- **Finding:** **Zero cipher digits and zero cipher tables** appear anywhere in `H 258` t. 9 `Lettres 63–79` (`ff. 56v–99r`). Hacki's four letters in `t. 9` (nos. 70–73, `ff. 76–82`) are clear fair copies from **July–August 1668** (`a Varsauie 27 Juillet 1668` [`f. 77r`], `a Thorn 5e Aoust 1668` [`f. 79r`], `A Bromberg ce 12 Aoust 1668` [`f. 80r`, which also mentions waiting at Thorn to collect the ciphers for the Nuncio], and `Varsauie 24 Aoust 68` [`f. 81r`]), predating his adoption of this cipher in October 1668. `f. 101r` (canvas 117) is a two-column Italian list of Polish *Senatori*, not a cipher key.
- **Consequence:** This definitively closes the open escalation question in `targets/hacki1668/NOTES.md`: `t. 9` contains no period witnesses for the 32 `AC` codes (`102` target words) or the `P`/`U` codes.

### B. Complete Inventory of `H 258` t. 4 & `bis 1` (Reconciled with Hacki's 9 Apr 1669 Journal)
On `bis 1 f. 59r` (`9 Apr 1669`), Hacki lists all 15 dispatches recorded in his journal from January to April 1669 (`4, 8, 13, 18, 31 Jan; 9, 13, 20, 28 Feb; 12, 13, 20, 23, 27 Mar; 3 Apr`). Inspecting every leaf in `t. 4` and `bis 1` accounts for every surviving sheet:
- **7 standalone contemporary *Mise en clair* sheets** (no surviving cipher original in `t. 4`/`bis 1`): `t. 4 ff. 332r–v` (23 Nov 1668), `333r–v` (28 Nov 1668), `335r–v` (5 Dec 1668), `340r–v` (`à Dantzick 4 Jan 669`), `343r–v` (`à Bromberg 13 Jan 1669`), `348r–v` (`à Posnanie 9 Fev 1669`), `353r–v` (`à Thorn 12 Mars 1669`).
- **Non-cipher enclosures / index leaves:** `t. 4 f. 312r` (clear French opening leaf of 28 Feb 1669 `313r–v`), `f. 331r` (Latin Confederation oath enclosed with 21 Nov 1668 `330r–v`), `f. 341r–v` (Latin Prophecy of King Ericus of Sweden, with verse numbers `1`–`10`), `f. 319v` (canvas 410, upside-down volume index naming `Hacki — 314`), `bis 1 f. 58v` (clear postscript to 3 Apr 1669).
- **Physical folio split confirmed on ink:** `H 258 bis` vol. 1 `ff. 55r–60r` bear original upper-right foliation `314, 315, 319, 320, 321, 322`, filling the exact gaps in `H 258` t. 4 (`313v → 316r` and `318v → 323r`).

### C. Resolution of All `#1135` vs. `#1646` Folio/Gloss Conflicts on Bare Ink
1. **`t. 4 ff. 313r–v` (28 Feb 1669, Petricovie):** Confirmed Kvant — **only 1 of 16 runs** carries a period interlinear gloss (`313r L07` `14641992919519` glossed `c o m i t e m`). All other 15 runs are completely unglossed. (We report both total 868 words and strict unglossed 867 words excluding `comitem`.)
2. **`t. 4 ff. 316r–v` (23 Mar 1669, Dantzigk):** All **4** cipher runs carry period interlinear glosses (`316r L04 pensions`, `L05 escus`, **`L07 le compte`** [omitted by Kvant; bare ink `49146419546195` shows Hacki's sickbed secretary wrote `61` for `91`], `316v L07 de V.M.`).
3. **`t. 4 ff. 317r–318r` (27 Mar 1669, Dantzigk):** Confirmed Kvant — `317r` and `318r` are 100% unglossed; `317v` carries only **2 tiny partial interlinear fragments** (`pro` over `546` in `L01` and `le t` over `4991` in `L04`); 33 of 35 runs are completely bare.
4. **`bis 1 ff. 55r–58r`:** Confirmed Kvant — `ff. 55r–56r` (old `314–315`, 13 Mar 1669) is heavily glossed (11/12 runs glossed; **Kvant omitted `55r L11` `402395125014084` glossed `Pretendentes la Courone`** from his training TSV, and only `56r L10` `44944740612723` is bare). `ff. 57r–58r` (old `319–320`, 3 Apr 1669) has **0 text glosses** (only baseline parsing commas on `57v L08–09`).
5. **`t. 4 ff. 328r–v` vs. `ff. 329r–v` (16 Nov 1668, Varsovie):** Confirmed Kvant line by line — `328r–v` carries 0 interlinear glosses, and `329r–v` (*a Varsavie 16. nov. 1668*) is its contemporary *Mise en clair* verbatim from `328r L01` through `328v L09` (`conclurra &c`), skipping only `328r L02` (`615040080`) and stopping before the closing (`328v L10–13`) and 4-line postscript (`PS1–PS4`). We also recovered 3 omitted *Mise en clair* matches (`328r L13 exclurre`, `328v L08 cor` + `ions` in `corruptions`).
6. **`t. 4 ff. 344r–v` vs. `ff. 345r–v` (18 Jan 1669, Thorn):** Confirmed Kvant — `344r–v` carries both interlinear glosses and a *Mise en clair* on `345r–v`. Crucially, `345r` **skips the entire sentence containing `344r L09` (`29482`)** (`C'est celuy qui estoit premier 29482 au temps du Lubomirski...`), explaining why `294` has no period witness.

---

## 3. Bare-Ink 6×–8× Audit Corrections (Training + Target)

### A. Training Corpus Corrections (`177 → 197` runs across 7 glossed / *Mise en clair* letters)
- **2 bare-ink digit fixes in `L5_t4_344rv_345rv`:**
  1. `t. 4 f. 344v L05`: upstream `1998492073` (dropped digit `1`, parsing into `Mr i par ·` and causing 7 spurious LOLO errors) → bare ink **`19981492073`** (`199+81=Mr, 49=le, 207+3=Nonce`, glossed `Mr le Nonce` and confirmed on `345v L09`). Note: on the same line, bare ink `2715` is glossed `que` (`345v L09`), a genuine Hacki clerk slip (`27` for `57=qu`, left unedited and excluded from training).
  2. `t. 4 f. 344r L10`: upstream `47501693172315` → bare ink **`475016984172315`** (`169+84=faction`, not `169+3`).
- **20 genuinely period-glossed / *Mise en clair* runs omitted upstream, restored from bare ink:**
  - `L1` (`323r–324r`): 9 runs — `323r L16` `659501612991` (`resident`), `19934920787` (`Mr le Nonce`); `323v L02` `141071276565779112` (`Concurrents`); `323v L04` `6402` (`ose` in `propose`); `324r L01` `265117` (`nos`); `324r L06` `91654790976595` (`traduire`, using `90=du` as a syllable), `777647919726` (`en latin`); `324r L12` `19934920787` (`Mr le Nonce`); `324r L13` `27282` (`V.M.`).
  - `L2` (`325r–326r`): 1 run — `325v L14` `47279702656716` (`aduiseray`, bare ink `auiseray`).
  - `L3` (`328r–329v`): 3 runs — `328r L13` `9546147627926515` (`329v L03 exclurre`); `328v L08` `146465` (`cor`) & `921017` (`ions`, `329v L18 corruptions`).
  - `L4` (`338r–339r`): 3 runs — `338r L12` `420745` (`ce par les`); `339r L01` `70` (`je`); `339r L03` `2723` (`V.M.`).
  - `L5` (`344r–345v`): 2 runs — `344r L19` `55` (`mon`, also `345v L03`); `344v L04` `2723` (`V.M.`).
  - `L6` (`316r–v`): 1 run — `316r L07` `49146419546195` (`le compte`, raw ink secretary slip `61` for `91` preserved unedited).
  - `L7` (`bis 1 55r–56r`): 1 run — **`55r L11` `402395125014084`** (`Pretendentes la Courone`), providing a **second independent letter witness for `140=Couronne`** alongside `344r L10`.

### B. Target Corpus 6×–8× Bare-Ink Fixes & Gutter Confirmations (`537` runs / `868` audited cipher words)
1. **`t. 4 f. 349v L06 r3` (`90207` → `90207[...]`):** Upstream misparsed `90207` as `unresolved` (`90=du`, `2=?2?`, `07=par` — creating 1 spurious `hole_u` and 1 spurious `sure_witnessed` ghost word `par`). At 6× magnification, `90207` sits directly against the binding fold in `tant de la part 6127288 [de V.M.], comme de la part 90207[...]`: it is **`90=du` + `207=Nonce` with its null terminator clipped in the gutter**. Reclassifying this run to `gutter_clipped` (consistent with the 6 other gutter-clipped runs) resolves 1 of the 5 upstream `unresolved` runs and adjusts total cipher words from `870` to **`868`** (`751 W + 102 AC + 4 P + 4 U + 7 gutter`).
2. **`t. 4 f. 327v L05 r3` (`77423` → `7742`):** At 8× magnification, bare ink reads `par Viol 7742 pour opposer 5016[...]`. There is no trailing null `3`; the curved horizontal lead-in stroke of `p` in `pour` was misread as `3`.
3. **`t. 4 f. 317v L01 r2` (`4554656454759591929512` → `4554656454751591929512`):** At 6× magnification, the 7th 2-digit pair in `les propheties` is `15=e`, not `95=e`.
4. **All 7 physical binding-gutter clips confirmed at 6× on Foli@ microfilm:** `327v L05` (`5016[...]`), `327v L08` (`50206[...]`), `330v L08` (`61272[...]`), `349v L06` (`90207[...]`), `349v L08` (`272[...]`), `349v L11` (`199349207[...]`), `351v L03` (`299[...]`).
5. **Struck-through ink & `P`/`U` bare-ink confirmations:** Confirmed horizontal strike-through on `327v L08` (`96264812`); confirmed all 4 `P` codes (`25` at `327r L09`, `125` at `352v L07`, `279` at `337r L10` `472793`, `400` at `328r L02`) and all 3 target `U` codes (`146` at `324v L05`, `162` at `324r L18`, `409` at `328v PS3`) are unambiguously written as transcribed and remain honestly open / tagged without invented guesses.

### C. Key-Table Hygiene (`key.tsv`)
- **Active entries:** **`143` active entries** = **`121` attested `>= 2×` + `22` singletons (`1×`)**, **`0` zero-occurrence entries** (`104 W [glossed_sibling] + 32 AC [deduced_target_ac] + 4 P [probable_target] + 3 U [unresolved_target]`).
- **2 zero-occurrence upstream entries dropped:** `83=NULL` (`0` occurrences across all 734 training + target runs; generalized from the `80`–`88` range, whereas `80, 81, 82, 84, 85, 86, 87, 88` are all attested `>= 1×`) and `294=[294:office?]` (`0` occurrences in the 197 training + 537 target runs; occurs once on `344r L09` skipped by `345r`).

---

## 4. Quantitative Validation (LOLO Clears `>= 0.85`)

### A. Leave-One-Letter-Out Held-Out Validation (`197` bare-ink audited training runs, `seed=20261209`, 200 shuffled controls)

| Held-Out Letter | Runs | Chars | Correct | Errors | Char Acc | Ctrl Mean | Ctrl Max | z-score | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `L1_t4_323r_324r` | 66 | 491 | 429 | 62 | **0.8737** | 0.0002 | 0.0163 | 596.07 | **>= 0.85 PASS** |
| `L2_t4_325r_326r` | 33 | 260 | 219 | 41 | 0.8423 | 0.0006 | 0.0423 | 226.03 | single-letter nom. |
| `L3_t4_328rv_329rv` | 40 | 307 | 264 | 43 | **0.8599** | 0.0119 | 0.0977 | 40.63 | **>= 0.85 PASS** |
| `L4_t4_338r_339r` | 20 | 126 | 105 | 21 | 0.8333 | 0.0060 | 0.1746 | 35.35 | single-letter nom. |
| `L5_t4_344rv_345rv` | 23 | 174 | 159 | 15 | **0.9138** | 0.0146 | 0.2874 | 24.94 | **>= 0.85 PASS** |
| `L6_t4_316rv` | 4 | 25 | 23 | 2 | **0.9200** | 0.0020 | 0.1200 | 73.50 | **>= 0.85 PASS** |
| `L7_bis1_55r_56r` | 11 | 100 | 71 | 29 | 0.7100 | 0.0236 | 0.2800 | 12.85 | single-letter nom. |
| **Pooled (7 letters)** | **197** | **1,483** | **1,270** | **213** | **0.8564** | — | — | — | **>= 0.85 PASS** |

Pooled held-out accuracy rises from upstream `0.8448` (`1,143 / 1,353`) to **`0.8564` (`1,270 / 1,483`)**, cleanly clearing the `0.85` threshold with **4 of 7 individual held-out letters >= `0.85`**.

### B. French Lexicon Coverage on Pure 2-Digit Unglossed Runs (`lang/lexicons/fr.json.gz`, `seed=20261209`, 200 controls)
- **163 pure 2-digit unglossed runs (`1,081` chars):** **`0.8150`** (`881 / 1,081` chars covered by French words of length >= 4) vs. 200 shuffled controls (mean `0.2621`, max `0.4327`, **`z = 9.96`**).

### C. Target Word Read-Bar Summary (13 Unglossed Letters + 2 Appendices)
- **All audited target words (`868` total):** **`751 / 868` (`86.5%`) pure `W`** (`102` `hole_ac`, `4` `hole_p`, `4` `hole_u`, `7` `hole_gutter`). Including `AC`: `853 / 868` (`98.3%`).
- **Strict unglossed (`867` total, excluding 1 period-glossed word `313r L07 comitem`):** **`750 / 867` (`86.5%`) pure `W`**.
- **Per-letter pure-`W` breakdown:** `L05 342r-v` `9/9 (100.0%)`; `L09 313r-v` `26/28 (92.9%, 25/27 = 92.6% excl. comitem)`; `L11 bis1 57r-58r` `25/27 (92.6%)`; `APP1 323v-324r` `61/66 (92.4%)`; `L10 317r-318r` `53/59 (89.8%)`; `L13 352r-v` `93/104 (89.4%)`; `L03 330r-v` `45/51 (88.2%)`; `L01 324v` `42/48 (87.5%)`; `L07 349r-350r` `115/132 (87.1%)`; `L12 bis1 59r-60r` `23/27 (85.2%)`; `L04 336r-337r` `38/45 (84.4%)`; `L02 327r-v` `98/117 (83.8%)`; `L08 351r-v` `36/44 (81.8%)`; `L06 346r-347r` `74/94 (78.7%)`; `APP2 328r-v` `13/17 (76.5%)`.

---

## 5. Sample Raw Decode vs. Cleaned French Reading & English Translation

Per strict separation rules, raw unedited key output is kept strictly distinct from editorial spacing/spelling and English translation (full 734-run raw token stream is in `tokens.tsv`; `AC`/`P`/`U`/gutter slots are explicitly marked):

### Sample 1 — `t. 4 f. 349v L04–L06` (13 Feb 1669, Kalisz — includes bare-ink gutter fix `90207[...]`)
- **Raw ink & key output:** `dans [7615585=l election] future regarde le [1267265990=sangdu] dernier [25285=Roy(2)(AC)]. Mais comme j'ay receu [214841410=ordre(AC) con]traire tant de la part [6127288=de V.M.], comme de la part [90207[...]=GUTTER_CLIPPED]`
- **Cleaned French reading:** *« ...dans l'élection future regarde le sang du dernier Roy [AC]. Mais comme j'ay receu ordre [AC] contraire tant de la part de V.M., comme de la part [du Nonce, clipped in gutter]... »*
- **English translation:** *"...in the coming election should look to the blood of the last King [AC]. Yet since I have received contrary orders [AC] both on the part of Your Majesty and on the part [of the Nuncio, clipped in binding gutter]..."*

### Sample 2 — `t. 4 f. 351r L12–351v L04` (20 Feb 1669, Breslau — Calames no. 251 = `f. 351r–v`)
- **Raw ink & key output:** `non obstant que l'Ambassadeur [17282=françois] (je croje [59654755526649=gramonuile]) veut asseurer [761563=l Empereur(AC)] / de faveur [900025186=duson Roy(AC)] pour [2043=Neubourg]. Pour [29984=Loraine] il y a quelque inclination, mais peutestre en cas que [76155876120487=l election de Neubourg] reussit pas. Je ne trouvay pas des apprestements pour [299[...]=GUTTER_CLIPPED] dans la Silesie, comm'on parloit, ny des gens [6117486=de guerre(AC)].`
- **Cleaned French reading:** *« ...nonobstant que l'Ambassadeur françois (je croye Grémonville) veut asseurer l'Empereur [AC] de faveur du son Roy [AC] pour Neubourg. Pour Loraine il y a quelque inclination, mais peut-estre en cas que l'élection de Neubourg réussit pas. Je ne trouvay pas des apprestements pour [Loraine, clipped] dans la Silésie, comm'on parloit, ny des gens de guerre [AC]. »*
- **English translation:** *"...notwithstanding that the French Ambassador (I believe Grémonville) wishes to assure the Emperor [AC] of his King's [AC] favor for Neuburg. For Lorraine there is some inclination, though perhaps only in case Neuburg's election does not succeed. I found no preparations for [Lorraine, clipped] in Silesia, as was rumored, nor any troops [AC]."*

### Sample 3 — `t. 4 f. 318r L01–L06` (27 Mar 1669, Dantzigk — Christina / ex-King Casimir marriage proposal)
- **Raw ink & key output:** `Vrayment quelques uns ont parlé [612723=de V.M.] souhaittant de l'auoir [7721787=en Pologne] sur le [9175656422=throne] sans que je dis un mot [949527280=de V.M.]. Les autres ont dit, qu'on fera bien, [0110=sion] sçaura [44=ma]rier [2723=V.M.] [47271514=auec] [492513=le Roy(AC)] precedent, et [0110=sion] prendra pour gouverner [4925984=le Royaume].`
- **Cleaned French reading:** *« Vrayment quelques-uns ont parlé de V.M. souhaittant de l'avoir en Pologne sur le thrône sans que je dis un mot de V.M. Les autres ont dit qu'on fera bien si on sçaura marier V.M. avec le Roy [AC] précédent, et si on prendra pour gouverner le Royaume. »*
- **English translation:** *"'Truly some have spoken of Your Majesty, wishing to have her in Poland upon the throne, without my saying a single word of Your Majesty. Others have said it would be well if one could marry Your Majesty to the former King [AC], and take [her/them] to govern the Kingdom.'"*

---

## 6. Reproducible Verification

Run `python -W error -B verify_cat1169.py` both in-place and in an empty temporary directory:
- Verifies LF-only hygiene, `0` zero-occurrence entries in `key.tsv` (`143` active = `121 >=2x + 22` singletons), `100.0%` exact digit replay across all `734` runs (`197` training + `537` target), exact deterministic reproduction of pooled LOLO **`0.8564`** (`1,270 / 1,483` chars, 200 controls, `seed=20261209`), JSON metadata parity, and byte-identical inline `key.tsv` parity in `ISSUE_DRAFT_cat1169.md`.

FINGERPRINT: cat1169 | hacki1668 | LOLO=85.6% (1270/1483, 197 runs) | LEX=81.5% (z=9.96) | WORDS_W=86.5% (751/868; strict 750/867) | KEY=143 active (121>=2x + 22x1, 0 zero-occ) | T9_CIPHER=0
