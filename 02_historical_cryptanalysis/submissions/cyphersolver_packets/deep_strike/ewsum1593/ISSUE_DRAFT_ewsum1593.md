# Bare-Ink Audit of `targets/ewsum1593/` (Cat #8924, #8925, #8926, #8928): Four Letters Verified Above 95% Strict Unmodified Whole Words

## Summary & Respect for Prior Work

This submission reports a native-resolution (`6x-10x` bare-ink) visual audit of the four promotable Willem Lodewijk of Nassau to Caspar van Ewsum cipher letters (`Groninger Archieven, 696 Familie van Ewsum, inv. 201`, formerly `224`) currently marked `"read in part"` in `targets/ewsum1593/`: **Cat #8924** (scan 18, 26 June 1593), **Cat #8925** (scan 1, 12 July 1593), **Cat #8926** (scan 3, 3 August 1593), and **Cat #8928** (scan 7, 28 August 1593).

**Prior Contributors Credited:**
- **Daniel Bourdeau** (`PR #2206`; PR `#2229` review): located the seven cipher leaves, linked them to KHA A23-311 key 26 (*Eusum*), and established the cell-for-cell identity with the lower grid of `targets/nassaugrol1606/` (`C 667 frame 55`).
- **Craig Vander Galien** (`PR #2229`, merged 18 December 2026): first full transcription, application of key 26, bilingual edition, and `replay.py` / `words.tsv` / `control.tsv` verification harness.
- **Andrew Aymeloglu** (`targets/ewsum1593/aaymeloglu/`, 23 December 2026): independent blind second transcription from 4x enlargements, which surfaced the 21 disputed firm words, recovered `u` at `8926 A.L05`, and noted clear-text improvements.
- **Arnout Zeller**: prior archival scholarship on the Van Ewsum correspondence and decipherment of Johan van Ewsum's earlier register (`inv. 595`).

**Procedural Context (`one-key-one-entry`):** We acknowledge the maintainer's 18 December 2026 hold: `targets/ewsum1593/` and `targets/nassaugrol1606/` share the identical 24-cell Pigpen box-and-dot grid (`KHA A23-311 key 26` = `C 667 frame 55` lower grid) and are slated to be joined into a single entry before site write-up. These bare-ink resolutions are offered as verified transcription updates ready whenever the combined entry is assembled.

## Before vs. After Per-Letter Strict Scores

Scoring follows upstream `targets/ewsum1593/replay.py` strictly: **only intact, unmodified, unbracketed alphabetic whole words count as firm**. Every clerk slip confirmed on bare ink (`alse`, `em`, `enicr`, `edige`, `seloe`, `kngaende`, `iden`, `beslelt`, `an` after `NULL_E`), the clerk's internal cancelled pen-slip stroke (`gesc[STRUCK]hieden`), and the whole-word nomenclator sign (`NOM_GRONINGEN`) are excluded from the strict alphabetic numerator.

| Catalogue | Scan & Date | Upstream `words.tsv` | Audited Strict Alphabetic | Delta | Excluded Non-Firm Words | Classification |
|---|---|---:|---:|---:|---|---|
| **8924** | s18 · 26 Jun 1593 | 92 / 104 (88.5%) | **98 / 102 (96.1%)** | **+7.6 pp** | `alse`, `em`, `enicr`, `gesc[STRUCK]hieden` (99/102 = 97.1% excl. cancellation) | **>= 95.0% (`read`)** |
| **8925** | s01 · 12 Jul 1593 | 76 / 81 (93.8%) | **78 / 81 (96.3%)** | **+2.5 pp** | `edige`, `seloe`, `kngaende` (77/81 = 95.1% if `derwers` excl.) | **>= 95.0% (`read`)** |
| **8926** | s03 · 3 Aug 1593 | 84 / 94 (89.4%) | **92 / 95 (96.8%)** | **+7.4 pp** | `iden`, `beslelt`, `an` (for `uan`) | **>= 95.0% (`read`)** |
| **8928** | s07 · 28 Aug 1593 | 20 / 24 (83.3%) | **23 / 24 (95.8%)** | **+12.5 pp** | `{Groningen}` (`NOM_GRONINGEN`; **24/24 = 100.0%** w/ attested sign) | **>= 95.0% (`read`)** |
| **4-letter total** | **Audited batch** | **272 / 303 (89.8%)** | **291 / 302 (96.4%)** | **+6.6 pp** | 9 clerk slips, 1 cancelled stroke, 1 attested nomenclator | **4/4 >= 95.0%** |
| 8929 *(checked)* | s11-12 · 20 Sep 1593 | 49 / 77 (63.6%) | Unchanged | — | Tears/smears and 5-6 whole signs confirmed on scan 12 | Keep `read in part` |
| 8930 *(checked)* | s16 · 3 May 1594 | 54 / 72 (75.0%) | Unchanged | — | Abraded postscript edge and whole signs confirmed on scan 16 | Keep `read in part` |

## Key Bare-Ink Resolutions

- **8924 (`A.L08.24` & `A.L09.25`):** At `10x`, both upstream `[BLOT]` tokens are legible null signs (`NULL_TLRH` directly above the tan stain; `NULL_F` visible through the stain), removing two phantom word slots (denominator `104 -> 102`) and uniting the continuous clause *nemen oeck mede twe halue corteuwen om den uiant uan runen ende ter klenke te doen rumen*. Five bare-ink spelling corrections (`perden`, `uiant`, `solde`, `uersterckt`, `luiden`) and three bare-ink clerk slips (`alse`, `em`, `enicr`, plus struck stroke in `gesc[STRUCK]hieden`) are documented. Clear text confirmed as `verloepen`.
- **8925:** All five upstream holes (`derwers`, `den`, `opt` with crisp two-dot `TL_2`, `an`, `besten`) are crisp on bare ink and period-attested; `D.PS03` is corrected to `die uiant` (restoring `BR_0 = i` and removing phantom `d`); three bare-ink clerk slips (`edige`, `seloe`, `kngaende`) are honestly demoted from firm. Clear postscript name verified as `Vlcke`.
- **8926:** Recovers omitted `u` (`TLB_2`) at `A.L05.11` (*by u te bescheiden*, denominator `94 -> 95`), restores final `s` at `E.L15.23` (*stucken geschuts*), settles `holt` (`TLB_1`), `te`, `graefschap`, `bentem`, `uan` (`A.L06`), `swol`, `contschap wt`, and `datelich`, and resolves `RB2` (absent from KHA `074`/`086`: both `A.L01.5` and `E.L15.18` are `BR_1 = s`). Three bare-ink clerk slips (`iden`, `beslelt`, `an` after `NULL_E` at `E.L14.37`) stay excluded.
- **8928:** `het`, `des`, and `uiants` are all crisp at `5x-6x`; `B.L06.21` (`⊙`) matches `KHA A23-311` scan `075` col. 2 line 7 (`Groningen`); final `TLR_1 = n` of `connen` is intact near the paper edge.

## Key Hygiene & Mechanical Verification

- **Active key table (`key.tsv`):** **42 active entries** (`22` letters, `18` nulls, `1` nomenclator `NOM_GRONINGEN`, `1` cancelled pen-slip `[STRUCK]`) = **38 attested `>= 2x` + 4 singletons (`1x`)**, **0 zero-occurrence entries** across the 1,830 tokens of the four audited letters.
- **Standalone verifier (`verify_ewsum1593.py`):** stdlib-only, read-only, exits `0` with `0` stderr bytes under `python -W error -B` both in-place and in an empty temporary directory.

## Raw Mechanical Output (Unedited) vs. Cleaned Reading & English Translation

### Cat #8924 (26 June 1593, Leeuwarden)
- **Raw unedited decode:**
  - `A:` `wy hebben secours uan syn excellentie becomen ende stellen den tueden iuly to meppel to syn met acht compaignien perden ende uyftyn uendels to uoet om het huis met gnogsame noetdruft te uersien nemen oeck mede twe halue corteuwen om den uiant uan runen ende ter klenke te doen rumen`
  - `B:` `of die uiant den wech by schonebeck alse gemaeckt heft em daer ouer te konnen marcheren ende daerdeur ons enicr belet solde connen gesc[STRUCK]hieden`
  - `C:` `ofte hy sich oeck by schonebec uersterckt heft schickende ons tegen die tyt enige condigen luiden te gemoet die ons met het conuoy uerby steinwycks moders huis deurbrengen`
- **Cleaned Dutch (repairs bracketed) & English:**
  Wilhelm Ludewich Graue to Nassouw, Catzenelbogen etc. Stadthouder in Vrieslandt etc. Edele Erentveste lieue besunder, ⟦wy hebben secours uan syn excellentie becomen ende stellen den tueden iuly to meppel to syn met acht compaignien perden ende uyftyn uendels to uoet, om het huis met gnogsame noetdruft te uersien, nemen oeck mede twe halue corteuwen om den uiant uan runen ende ter klenke te doen rumen.⟧ Wilt ons datelick aduerteren ⟦of die uiant den wech by schonebeck als[o] gemaeckt heft [o]m daer ouer te konnen marcheren ende daerdeur ons enic[h] belet solde connen geschieden.⟧ Oock wat middeler wijl bij den viandt aldaer is verloepen, ⟦ofte hy sich oeck by schonebec uersterckt heft, schickende ons tegen die tyt enige condigen luiden te gemoet die ons met het conuoy uerby steinwycks moders huis deurbrengen.⟧ Beveelt dese soldaten wat wech sy best, to rugge comende, nemen, op dat sy onser niet faillieren. Hiermede blyft Gode bevolen. Datum Leuwarden den 26 Junij 1593. Uwe seer goede vrundt, Wilhelm Ludwig Graeff zu Nassau.
  *(English: We have received reinforcements from His Excellency and intend to be at Meppel on 2 July with eight companies of horse and fifteen ensigns of foot to supply the house with sufficient provisions; we also take along two half-culverins to make the enemy evacuate Ruinen and Ter Klencke. Inform us at once whether the enemy has so prepared the road by Schoonebeek as to be able to march across it and thereby hinder us, and what has transpired there with the enemy in the meantime, and whether he has fortified himself by Schoonebeek, sending knowledgeable men to meet us and guide us with the convoy past Steenwijck's mother's house.)*

### Cat #8925 (12 July 1593, Leeuwarden)
- **Raw unedited decode:**
  - `A:` `also wy uan meninge syn so haest die uiant ouer ryn comt enich uolck derwers te schicken tot uollencomene defencie des huises so sult gy edige uan de getrouste ende bekanste soldaten den die wegen ouer die morassen kondich syn so op die twente als die drente harwarts tot ons datelick schicken die het seloe uolck opt sekerste mogen geleiden`
  - `B:` `om sulx an besten te beleiden`
  - `C:` `kngaende een put by de poerte te maken`
  - `D:` `so haest die uiant ouer ryn comt`
- **Cleaned Dutch (repairs bracketed) & English:**
  Wilhelm Ludewich Graeff to Nassouw, Catzenelbogen etc. Stadthouder in Vrieslandt etc. Edele Erentveste, lieue besunder, ⟦also wy uan meninge syn, so haest die uiant ouer ryn comt, enich uolck derwers te schicken tot uollencomene defencie des huises, so sult gy e[n]ige uan de getrouste ende bekanste soldaten, den die wegen ouer die morassen kondich syn so op die twente als die drente, harwarts tot ons datelick schicken, die het sel[u]e uolck opt sekerste mogen geleiden.⟧ Ende ons hiervan u aduyss to laten commen, ⟦om sulx an besten te beleiden.⟧ Hiermede blyft Gode bevolen. Datum Leuwarden den 12 Julij. 1593. U seer goede vrundt, Wilhelm Ludwig Graeff zu Nassau. [Postscript] Wij hebben u meijnunge van Vlcke verstaen ⟦[a]ngaende een put by de poerte te maken.⟧ Twelck nadin wij nodich vinden, sult ghij datelick ⟦so haest die uiant ouer ryn comt⟧ sulx te wercke stellen.
  *(English: Since we intend, as soon as the enemy crosses the Rhine, to send troops thither for the full defence of the house, send us at once some of the most faithful and best-acquainted soldiers who know the marsh routes towards Twente and Drenthe to guide those troops most safely; and let us have your advice to direct this in the best way. PS: We have understood your opinion from Ulcke about digging a well by the gate; since we deem it necessary, put it into effect as soon as the enemy crosses the Rhine.)*

### Cat #8926 (3 August 1593, Leeuwarden)
- **Raw unedited decode:**
  - `A:` `wy syn uan meninge den uierden hier op te syn om den negenden deses tot swol an te comen waer tegen gy niet sult laten die iden wt die graefschap bentem by u te bescheiden die ons die anwysinge uan de wech op lingen doen mogen`
  - `B:` `op swol laten weten`
  - `C:` `oick beslelt diuerse personen die ons alle contschap wt het oldamt na couoorden ende an u sullen brengen`
  - `D:` `datelich op swol te gemote schicken`
  - `E:` `so die uiant met enige ruterie ouer het moer passeerde holt twe an die beste stucken geschuts tegen onse ancomste gereet`
- **Cleaned Dutch (repairs bracketed) & English:**
  Wilhelm Ludewich Graue to Nassou, Catzenelbogen etc. Stadtholder in Vrieslandt etc. Edele Erentveste lieue besunder, ⟦wy syn uan meninge den uierden hier op te syn om den negenden deses tot swol an te comen, waer tegen gy niet sult laten die [lu]iden wt die graefschap bentem by u te bescheiden, die ons die anwysinge uan de wech op lingen doen mogen.⟧ Ende voort alle gelegenheit, na luyt onse vorige schriven, ⟦op swol laten weten.⟧ Wij hebben ⟦oick bes[t]elt diuerse personen die ons alle contschap wt het oldamt na couoorden ende an u sullen brengen.⟧ Wat ghij daervan ende sunst van den viandt verneemt, sult ghij ons ⟦datelich op swol te gemote schicken,⟧ insonderheyt oock ⟦so die uiant met enige ruterie ouer het moer passeerde. holt twe [u]an die beste stucken geschuts tegen onse ancomste gereet.⟧ Hiermede blyft Gode bevolen, Datum Leuwarden, den 3 Augusti 1593. U goede vrundt, Wilhelm Ludwig Graeff zu Nassau.
  *(English: We intend to set out from here on the fourth to arrive at Zwolle on the ninth of this month, by which time summon to you the men from the county of Bentheim who can show us the road to Lingen, and let us know all circumstances at Zwolle. We have also appointed several persons to bring all intelligence from the Oldambt to Coevorden and to you; send whatever you learn at once to meet us at Zwolle, especially if the enemy crossed the marsh with any cavalry. Keep two of the best pieces of artillery ready for our arrival.)*

### Cat #8928 (28 August 1593, Wedde)
- **Raw unedited decode:**
  - `A:` `dewyl wy gedenken met het leger derwerts te comen`
  - `B:` `of wy daer met den leger des uiants deurtocht na {Groningen} oeck sullen beletten connen`
- **Cleaned Dutch & English:**
  Edele, Erentveste, lieue besunder. Wij begeren ghij wilt niet laten, ons alle uijren t'aduerteren, wat ghij van des viandts ouercompste ouer Rhijn verneemt, ⟦dewyl wy gedenken met het leger derwerts te comen.⟧ Ende schryff ons noch desen dach ⟦of wy daer met den leger des uiants deurtocht na {Groningen} oeck sullen beletten connen.⟧ Daerto wij ons verlaten etc. Hiermede Gode bevolen, Datum Wedde den 28 Augusti. 1593. U goede vrundt, Wilhelm Ludwig Graeff zu Nassau.
  *(English: Advise us at all hours of what you learn about the enemy's crossing of the Rhine, since we intend to come thither with the army. And write to us this very day whether with the army there we shall also be able to block the enemy's passage towards Groningen.)*

## Checksums (SHA-256)

| File / Scan | Bytes | SHA-256 |
|---|---:|---|
| `key.tsv` | 2621 | `a46330fb1be9bddcace60c0710dc2532706bb557e40f0dfb69da048b46539daf` |
| `tokens.tsv` | 15159 | `d75e5d5e825b9d2f68496ad9f3b7333111b2274279567e0de409ddb8b93a5fcd` |
| `diff_audit.tsv` | 11198 | `2b69037275421d0ce7903e7d4a04939c02dfbe857990a3a43793840127f813c9` |
| `REPORT_ewsum1593.md` | 26140 | `6f22135c99591b68d778ed39ebe3afdac8d840d6ec68bb33ca6aacd5790d9f7b` |
| `verify_ewsum1593.py` | 56593 | `c86c839ed56dcc932692d33d81ac87467dab20e88047c7c917fbcf126fe45814` |
| `LICENSE` | 1968 | `8f530c02b72133b26de83fbd51b9af0367143f0d22c966dc15f0ec413f0d8e8a` |
| `8924_s18_full.jpg` (2503x3823) | 1682480 | `9fe97f522c75dd672bcc3f3a655800c112ff539ba2a933534fd92a876dd24460` |
| `8925_s01_full.jpg` (2469x3789) | 1557336 | `ca534fae50aadd4d6b4ec27f1c83f91bc7c7ca0d5a654d62575f8252268d13a5` |
| `8926_s03_full.jpg` (2552x3845) | 1704714 | `024447b49e1d9ff1fde1e4cf0fe307a77771fcdf8e157214d7ee3d9295f091c6` |
| `8928_s07_full.jpg` (2670x3884) | 1725869 | `7e1446844a9c256c6eedeea919907a1219f287bf4c28f437cad33cde0d79352f` |
| `kha_074_eusum.jpg` (1313x2017) | 366254 | `242168825b3abe247c2a80abbd5f5ebf431e0c59f1e55882c58004a89f9748f9` |
| `kha_075_eusum.jpg` (2497x2009) | 674224 | `5858df66c24487086b30dff517cee2d314013273801547291e2049980e82adfb` |
| `kha_086_ewsum.jpg` (1781x1221) | 251273 | `09b509015ece8996653f0d3161278f630ab176a8fc14e8f80ccf933a7886020e` |

## Machine-Readable Tables (Byte-Identical to Packet TSVs)

<details>
<summary>Full key.tsv (42 active entries, 0 zero-occurrence)</summary>

```tsv
token	kind	value	source_scans	occ_8924	occ_8925	occ_8926	occ_8928	total_occ	attestation	notes
TL_0	letter	a	074,086,012r1	13	17	19	3	52	ge2x	┌ no dot
TLB_0	letter	b	074,086,012r1	10	4	6	1	21	ge2x	[ no dot
LB_0	letter	c	074,086,012r1	25	13	14	4	56	ge2x	└ no dot
TLR_0	letter	d	074,086,012r1	26	22	22	7	77	ge2x	⊓ no dot
TBLR_0	letter	e	074,086,012r1	109	72	86	25	292	ge2x	□ no dot
LBR_0	letter	f	074,086,012r1	6	1	1	1	9	ge2x	⊔ no dot
TR_0	letter	g	074,086,012r1	10	8	14	3	35	ge2x	┐ no dot
TRB_0	letter	h	074,086,012r1	17	9	11	2	39	ge2x	] no dot
BR_0	letter	i	074,086,012r1	20	20	22	1	63	ge2x	┘ no dot (i/j)
TL_1	letter	k	074,086,012r1	10	10	3	2	25	ge2x	┌ 1 dot
TLB_1	letter	l	074,086,012r1	13	13	16	6	48	ge2x	[ 1 dot
LB_1	letter	m	074,086,012r1	17	8	10	3	38	ge2x	└ 1 dot
TLR_1	letter	n	074,086,012r1	58	35	48	11	152	ge2x	⊓ 1 dot
TBLR_1	letter	o	074,086,012r1	31	27	28	5	91	ge2x	□ 1 dot
LBR_1	letter	p	074,086,012r1	4	4	8	0	16	ge2x	⊔ 1 dot
TRB_1	letter	r	074,086,012r1	21	14	14	6	55	ge2x	] 1 dot
BR_1	letter	s	074,086,012r1	24	29	28	4	85	ge2x	┘ 1 dot
TL_2	letter	t	074,086,012r1	37	29	33	10	109	ge2x	┌ 2 dots
TLB_2	letter	u	074,086,012r1	25	15	14	3	57	ge2x	[ 2 dots (u/v)
LB_2	letter	w	074,086,012r1	5	5	11	4	25	ge2x	└ 2 dots
TLR_2	letter	x	074,086,012r1	1	1	0	0	2	ge2x	⊓ 2 dots
TBLR_2	letter	y	074,086,012r1	13	7	6	3	29	ge2x	□ 2 dots
NULL_BOXV	null		074,086	23	0	8	0	31	ge2x	box with vertical central bar
NULL_BOXH	null		074,086	7	0	1	0	8	ge2x	box with horizontal central bar
NULL_TRBV	null		074,086	12	0	4	0	16	ge2x	] with vertical bar
NULL_LBRH	null		074,086	16	3	10	2	31	ge2x	⊔ with horizontal bar
NULL_TLRH	null		074,086	32	6	10	4	52	ge2x	⊓ with horizontal bar
NULL_TLBV	null		074,086	22	3	13	2	40	ge2x	[ with vertical bar
NULL_REV_E	null		074,086	4	0	10	0	14	ge2x	reversed E / ∃
NULL_SHIN	null		074,086	8	2	10	3	23	ge2x	Ш (trident/E-up)
NULL_E	null		074,086	13	3	15	2	33	ge2x	E
NULL_M	null		074,086	35	6	16	2	59	ge2x	m (square m)
NULL_F	null		074,086	36	6	23	5	70	ge2x	F
NULL_REV_F	null		074,086	10	0	6	0	16	ge2x	reversed F
NULL_LBAR	null		074,086	1	0	0	0	1	1x_singleton	L with crossbar
NULL_P	null		086	1	1	0	0	2	ge2x	square p/q/b/d forms on 086
NOM_GRONINGEN	place	Groningen	075,090	0	0	0	1	1	1x_singleton	circle with central dot
NULL_B	null		086	20	1	10	3	34	ge2x	left ascender
NULL_D	null		086	0	0	0	1	1	1x_singleton	right ascender
NULL_Q	null		086	16	0	0	0	16	ge2x	right descender
NULL_SLASHBOX	null		086	2	0	3	0	5	ge2x	diagonal in square
[STRUCK]	cancelled		8924s18	1	0	0	0	1	1x_singleton	clerk vertical strike-through cancelling a pen slip between c and h in geschieden
```

</details>

<details>
<summary>Full tokens.tsv (56 lines, 1,830 tokens across Cat #8924, #8925, #8926, #8928)</summary>

```tsv
line_id	catalogue	run	line	token_count	tokens	raw_decode
8924:A.L01	8924	A	A.L01	16	NULL_BOXH NULL_BOXH NULL_F NULL_E LB_2 TBLR_2 TRB_0 TBLR_0 TLB_0 TLB_0 TBLR_0 TLR_1 NULL_TLRH NULL_B NULL_REV_F NULL_Q	wyhebben
8924:A.L02	8924	A	A.L02	41	NULL_TLRH NULL_REV_F BR_1 TBLR_0 LB_0 TBLR_1 TLB_2 TRB_1 BR_1 NULL_M NULL_F NULL_M NULL_Q TLB_2 TL_0 TLR_1 BR_1 TBLR_2 TLR_1 NULL_B NULL_TLBV NULL_TLRH NULL_E TBLR_0 TLR_2 LB_0 TBLR_0 TLB_1 TLB_1 TBLR_0 TLR_1 TL_2 BR_0 TBLR_0 NULL_SLASHBOX NULL_B NULL_P NULL_REV_F NULL_F NULL_M NULL_F	secoursuansynexcellentie
8924:A.L03	8924	A	A.L03	39	TLB_0 TBLR_0 LB_0 TBLR_1 LB_1 TBLR_0 TLR_1 NULL_TRBV NULL_F NULL_F NULL_Q TBLR_0 TLR_1 TLR_0 TBLR_0 BR_1 TL_2 TBLR_0 TLB_1 TLB_1 TBLR_0 TLR_1 NULL_LBAR NULL_SHIN NULL_F NULL_TRBV TLR_0 TBLR_0 TLR_1 TL_2 TLB_2 TBLR_0 TLR_0 TBLR_0 TLR_1 NULL_F NULL_M NULL_BOXV NULL_E	becomenendestellendentueden
8924:A.L04	8924	A	A.L04	38	BR_0 TLB_2 TLB_1 TBLR_2 NULL_BOXV NULL_Q NULL_B NULL_TRBV TL_2 TBLR_1 LB_1 TBLR_0 LBR_1 LBR_1 TBLR_0 TLB_1 NULL_F NULL_BOXH NULL_TLRH NULL_REV_F TL_2 TBLR_1 BR_1 TBLR_2 TLR_1 NULL_M NULL_M NULL_B NULL_SLASHBOX LB_1 TBLR_0 TL_2 TL_0 LB_0 TRB_0 TL_2 NULL_E NULL_TLBV	iulytomeppeltosynmetacht
8924:A.L05	8924	A	A.L05	37	NULL_REV_E NULL_TRBV NULL_TLRH LB_0 TBLR_1 LB_1 LBR_1 TL_0 BR_0 TR_0 TLR_1 BR_0 TBLR_0 TLR_1 NULL_M NULL_F NULL_TLRH NULL_BOXV NULL_B LBR_1 TBLR_0 TRB_1 TLR_0 TBLR_0 TLR_1 NULL_F NULL_LBRH NULL_BOXV NULL_F NULL_TRBV TBLR_0 TLR_1 TLR_0 TBLR_0 TLB_2 TBLR_2 LBR_0	compaignienperdenendeuyf
8924:A.L06	8924	A	A.L06	39	TL_2 TBLR_2 TLR_1 TLB_2 TBLR_0 TLR_1 TLR_0 TBLR_0 TLB_1 BR_1 NULL_TLRH NULL_BOXV NULL_F NULL_BOXH TL_2 TBLR_1 NULL_TLRH NULL_TLBV NULL_F TLB_2 TBLR_1 TBLR_0 TL_2 NULL_M NULL_F NULL_M NULL_B TBLR_1 LB_1 TRB_0 TBLR_0 TL_2 TRB_0 TLB_2 BR_0 BR_1 NULL_F NULL_TLRH NULL_Q	tynuendelstouoetomhethuis
8924:A.L07	8924	A	A.L07	39	LB_1 TBLR_0 TL_2 TR_0 TLR_1 TBLR_1 TR_0 BR_1 TL_0 LB_1 TBLR_0 NULL_BOXV NULL_F NULL_TLRH NULL_TLBV TLR_1 TBLR_1 TBLR_0 TL_2 TLR_0 TRB_1 TLB_2 LBR_0 TL_2 NULL_Q NULL_Q NULL_SHIN NULL_TLBV TL_2 TBLR_0 TLB_2 TBLR_0 TRB_1 BR_1 BR_0 TBLR_0 TLR_1 NULL_SHIN NULL_TLBV	metgnogsamenoetdruftteuersien
8924:A.L08	8924	A	A.L08	37	NULL_TLRH NULL_F TLR_1 TBLR_0 LB_1 TBLR_0 TLR_1 NULL_F NULL_REV_F NULL_REV_F NULL_LBRH NULL_B TBLR_1 TBLR_0 LB_0 TL_1 LB_1 TBLR_0 TLR_0 TBLR_0 NULL_BOXV NULL_F NULL_TLRH NULL_TLRH TL_2 LB_2 TBLR_0 TRB_0 TL_0 TLB_1 TLB_2 TBLR_0 NULL_TLRH NULL_M NULL_TLBV NULL_F NULL_BOXV	nemenoeckmedetwehalue
8924:A.L09	8924	A	A.L09	39	LB_0 TBLR_1 TRB_1 TL_2 TBLR_0 TLB_2 LB_2 TBLR_0 TLR_1 NULL_F NULL_TLRH NULL_E NULL_BOXV NULL_LBRH TBLR_1 LB_1 TLR_0 TBLR_0 TLR_1 TLB_2 BR_0 TL_0 TLR_1 TL_2 NULL_F NULL_LBRH NULL_TLBV NULL_BOXV TLB_2 TL_0 TLR_1 TRB_1 TLB_2 TLR_1 TBLR_0 TLR_1 NULL_Q NULL_BOXV NULL_SHIN	corteuwenomdenuiantuanrunen
8924:A.L10	8924	A	A.L10	39	NULL_F NULL_E NULL_LBRH NULL_BOXV TBLR_0 TLR_1 TLR_0 TBLR_0 TL_2 TBLR_0 TRB_1 NULL_LBRH NULL_TLRH NULL_B NULL_E TL_1 TLB_1 TBLR_0 TLR_1 TL_1 TBLR_0 NULL_M NULL_E NULL_LBRH NULL_TLBV TL_2 TBLR_0 TLR_0 TBLR_1 TBLR_0 TLR_1 TRB_1 TLB_2 LB_1 TBLR_0 TLR_1 NULL_TLBV NULL_TLRH NULL_B	endeterklenketedoenrumen
8924:B.L11	8924	B	B.L11	21	NULL_TLBV NULL_BOXV NULL_F NULL_REV_F TBLR_1 LBR_0 TLR_0 BR_0 TBLR_0 TLB_2 BR_0 TL_0 TLR_1 TL_2 NULL_LBRH NULL_F NULL_M NULL_REV_E TLR_0 TBLR_0 TLR_1	ofdieuiantden
8924:B.L12	8924	B	B.L12	41	LB_2 TBLR_0 LB_0 TRB_0 TLB_0 TBLR_2 NULL_BOXH NULL_LBRH NULL_TLBV NULL_F BR_1 LB_0 TRB_0 TBLR_1 TLR_1 TBLR_0 TLB_0 TBLR_0 LB_0 TL_1 NULL_TLBV NULL_TLRH NULL_F NULL_TRBV NULL_REV_F TL_0 TLB_1 BR_1 TBLR_0 TR_0 TBLR_0 LB_1 TL_0 TBLR_0 LB_0 TL_1 TL_2 NULL_E NULL_M NULL_TLBV NULL_TLRH	wechbyschonebeckalsegemaeckt
8924:B.L13	8924	B	B.L13	37	NULL_M NULL_SHIN NULL_BOXV TRB_0 TBLR_0 LBR_0 TL_2 TBLR_0 LB_1 TLR_0 TL_0 TBLR_0 TRB_1 NULL_M NULL_TLBV NULL_SHIN NULL_TLBV TBLR_1 TLB_2 TBLR_0 TRB_1 NULL_BOXV NULL_B NULL_Q NULL_TLBV TL_2 TBLR_0 TL_1 TBLR_1 TLR_1 TLR_1 TBLR_0 TLR_1 NULL_LBRH NULL_TRBV NULL_BOXH NULL_Q	heftemdaerouertekonnen
8924:B.L14	8924	B	B.L14	37	LB_1 TL_0 TRB_1 LB_0 TRB_0 TBLR_0 TRB_1 TBLR_0 TLR_1 NULL_F NULL_M NULL_LBRH NULL_SHIN TBLR_0 TLR_1 TLR_0 TBLR_0 TLR_0 TL_0 TBLR_0 TRB_1 TLR_0 TBLR_0 TLB_2 TRB_1 NULL_M NULL_TRBV NULL_TLRH NULL_Q TBLR_1 TLR_1 BR_1 TBLR_0 TLR_1 BR_0 LB_0 TRB_1	marcherenendedaerdeuronsenicr
8924:B.L15	8924	B	B.L15	38	NULL_TLRH NULL_LBRH NULL_BOXV NULL_Q TLB_0 TBLR_0 TLB_1 TBLR_0 TL_2 BR_1 TBLR_1 TLB_1 TLR_0 TBLR_0 NULL_B NULL_BOXV NULL_REV_E NULL_TLRH LB_0 TBLR_1 TLR_1 TLR_1 TBLR_0 TLR_1 TR_0 TBLR_0 BR_1 LB_0 [STRUCK] TRB_0 BR_0 TBLR_0 TLR_0 TBLR_0 TLR_1 NULL_E NULL_TLRH NULL_M	beletsoldeconnengesc[STRUCK]hieden
8924:C.L16	8924	C	C.L16	34	NULL_M NULL_BOXV NULL_TRBV NULL_B TBLR_1 LBR_0 TL_2 TBLR_0 TRB_0 TBLR_2 BR_1 BR_0 LB_0 TRB_0 TBLR_1 TBLR_0 LB_0 TL_1 NULL_F NULL_M NULL_B NULL_M NULL_BOXV TLB_0 TBLR_2 BR_1 LB_0 TRB_0 TBLR_1 TLR_1 TBLR_0 TLB_0 TBLR_0 LB_0	oftehysichoeckbyschonebec
8924:C.L17	8924	C	C.L17	40	NULL_TRBV NULL_TLRH NULL_BOXV NULL_Q NULL_REV_F TLB_2 TBLR_0 TRB_1 BR_1 TL_2 TBLR_0 TRB_1 LB_0 TL_1 TL_2 TRB_0 TBLR_0 LBR_0 TL_2 NULL_E NULL_TLRH NULL_LBRH NULL_F NULL_M BR_1 LB_0 TRB_0 BR_0 LB_0 TL_1 TBLR_0 TLR_1 TLR_0 TBLR_0 TBLR_1 TLR_1 BR_1 NULL_F NULL_M NULL_B	uerstercktheftschickendeons
8924:C.L18	8924	C	C.L18	37	NULL_SHIN NULL_TRBV TL_2 TBLR_0 TR_0 TBLR_0 TLR_1 TLR_0 BR_0 TBLR_0 TL_2 TBLR_2 TL_2 NULL_M NULL_E NULL_E NULL_Q TBLR_0 TLR_1 BR_0 TR_0 TBLR_0 LB_0 TBLR_1 TLR_1 TLR_0 BR_0 TR_0 TBLR_0 TLR_1 NULL_TLBV NULL_LBRH NULL_TLRH NULL_F NULL_M NULL_B NULL_M	tegendietytenigecondigen
8924:C.L19	8924	C	C.L19	37	TLB_1 TLB_2 BR_0 TLR_0 TBLR_0 TLR_1 TL_2 TBLR_0 NULL_LBRH NULL_TLBV NULL_TLBV NULL_BOXH TR_0 TBLR_0 LB_1 TBLR_1 TBLR_0 TL_2 TLR_0 BR_0 TBLR_0 NULL_M NULL_Q NULL_B NULL_M NULL_B NULL_M TBLR_1 TLR_1 BR_1 NULL_M NULL_TLRH LB_1 TBLR_0 TL_2 NULL_TLRH NULL_F	luidentegemoetdieonsmet
8924:C.L20	8924	C	C.L20	38	TRB_0 TBLR_0 TL_2 LB_0 TBLR_1 TLR_1 TLB_2 TBLR_1 TBLR_2 TLB_2 TBLR_0 TRB_1 TLB_0 TBLR_2 NULL_M NULL_B NULL_TRBV NULL_TLRH BR_1 TL_2 TBLR_0 BR_0 TLR_1 LB_2 TBLR_2 LB_0 TL_1 BR_1 NULL_F NULL_TLRH NULL_BOXV LB_1 TBLR_1 TLR_0 TBLR_0 TRB_1 BR_1 NULL_TLRH	hetconuoyuerbysteinwycksmoders
8924:C.L21	8924	C	C.L21	30	NULL_M NULL_Q NULL_BOXV TRB_0 TLB_2 BR_0 BR_1 NULL_TLRH NULL_BOXV NULL_F NULL_REV_E NULL_M TLR_0 TBLR_0 TLB_2 TRB_1 TLB_0 TRB_1 TBLR_0 TLR_1 TR_0 TBLR_0 TLR_1 NULL_B NULL_M NULL_TLBV NULL_LBRH NULL_M NULL_TLBV NULL_REV_F	huisdeurbrengen
8925:A.L01	8925	A	A.L01	16	NULL_M NULL_E NULL_LBRH TL_0 TLB_1 BR_1 TBLR_1 LB_2 TBLR_2 TLB_2 TL_0 TLR_1 NULL_F NULL_TLRH NULL_F NULL_B	alsowyuan
8925:A.L02	8925	A	A.L02	46	LB_1 TBLR_0 TLR_1 BR_0 TLR_1 TR_0 TBLR_0 BR_1 TBLR_2 TLR_1 BR_1 TBLR_1 TRB_0 TL_0 TBLR_0 BR_1 TL_2 TLR_0 BR_0 TBLR_0 TLB_2 BR_0 TL_0 TLR_1 TL_2 TBLR_1 TLB_2 TBLR_0 TRB_1 TRB_1 TBLR_2 TLR_1 LB_0 TBLR_1 LB_1 TL_2 TBLR_0 TLR_1 BR_0 LB_0 TRB_0 TLB_2 TBLR_1 TLB_1 LB_0 TL_1	meningesynsohaestdieuiantouerryncomtenichuolck
8925:A.L03	8925	A	A.L03	45	TLR_0 TBLR_0 TRB_1 LB_2 TBLR_0 TRB_1 BR_1 TL_2 TBLR_0 BR_1 LB_0 TRB_0 BR_0 LB_0 TL_1 TBLR_0 TLR_1 TL_2 TBLR_1 TL_2 TLB_2 TBLR_1 TLB_1 TLB_1 TBLR_0 TLR_1 LB_0 TBLR_1 LB_1 TBLR_0 TLR_1 TBLR_0 TLR_0 TBLR_0 LBR_0 TBLR_0 TLR_1 LB_0 BR_0 TBLR_0 TLR_0 TBLR_0 BR_1 NULL_M NULL_TLBV	derwersteschickentotuollencomenedefenciedes
8925:A.L04	8925	A	A.L04	45	TRB_0 TLB_2 BR_0 BR_1 TBLR_0 BR_1 BR_1 TBLR_1 BR_1 TLB_2 TLB_1 TL_2 TR_0 TBLR_2 TBLR_0 TLR_0 BR_0 TR_0 TBLR_0 TLB_2 TL_0 TLR_1 TLR_0 TBLR_0 TR_0 TBLR_0 TL_2 TRB_1 TBLR_1 TLB_2 BR_1 TL_2 TBLR_0 TBLR_0 TLR_1 TLR_0 TBLR_0 TLB_0 TBLR_0 TL_1 TL_0 TLR_1 BR_1 TL_2 TBLR_0	huisessosultgyedigeuandegetrousteendebekanste
8925:A.L05	8925	A	A.L05	46	BR_1 TBLR_1 TLB_1 TLR_0 TL_0 TL_2 TBLR_0 TLR_1 TLR_0 TBLR_0 TLR_1 TLR_0 BR_0 TBLR_0 LB_2 TBLR_0 TR_0 TBLR_0 TLR_1 TBLR_1 TLB_2 TBLR_0 TRB_1 TLR_0 BR_0 TBLR_0 LB_1 TBLR_1 TRB_1 TL_0 BR_1 BR_1 TBLR_0 TLR_1 TL_1 TBLR_1 TLR_1 TLR_0 BR_0 LB_0 TRB_0 BR_1 TBLR_2 TLR_1 BR_1 TBLR_1	soldatendendiewegenouerdiemorassenkondichsynso
8925:A.L06	8925	A	A.L06	45	TBLR_1 LBR_1 TLR_0 BR_0 TBLR_0 TL_2 LB_2 TBLR_0 TLR_1 TL_2 TBLR_0 TL_0 TLB_1 BR_1 TLR_0 BR_0 TBLR_0 TLR_0 TRB_1 TBLR_0 TLR_1 TL_2 TBLR_0 TRB_0 TL_0 TRB_1 LB_2 TL_0 TRB_1 TL_2 BR_1 TL_2 TBLR_1 TL_2 TBLR_1 TLR_1 BR_1 TLR_0 TL_0 TL_2 TBLR_0 TLB_1 BR_0 LB_0 TL_1	opdietwentealsdiedrenteharwartstotonsdatelick
8925:A.L07	8925	A	A.L07	44	BR_1 LB_0 TRB_0 BR_0 LB_0 TL_1 TBLR_0 TLR_1 TLR_0 BR_0 TBLR_0 TRB_0 TBLR_0 TL_2 BR_1 TBLR_0 TLB_1 TBLR_1 TBLR_0 TLB_2 TBLR_1 TLB_1 LB_0 TL_1 TBLR_1 LBR_1 TL_2 BR_1 TBLR_0 TL_1 TBLR_0 TRB_1 BR_1 TL_2 TBLR_0 LB_1 TBLR_1 TR_0 TBLR_0 TLR_1 TR_0 TBLR_0 TLB_1 TBLR_0	schickendiehetseloeuolckoptsekerstemogengele
8925:A.L08	8925	A	A.L08	8	BR_0 TLR_0 TBLR_0 TLR_1 NULL_TLRH NULL_M NULL_SHIN NULL_TLBV	iden
8925:B.L08B	8925	B	B.L08B	2	NULL_TLRH NULL_F	-
8925:B.L09	8925	B	B.L09	30	TBLR_1 LB_1 BR_1 TLB_2 TLB_1 TLR_2 TL_0 TLR_1 TLB_0 TBLR_0 BR_1 TL_2 TBLR_0 TLR_1 TL_2 TBLR_0 TLB_0 TBLR_0 TLB_1 TBLR_0 BR_0 TLR_0 TBLR_0 TLR_1 NULL_SHIN NULL_M NULL_F NULL_TLBV NULL_TLRH NULL_P	omsulxanbestentebeleiden
8925:C.PS01	8925	C	C.PS01	13	TL_1 TLR_1 TR_0 TL_0 TBLR_0 TLR_1 TLR_0 TBLR_0 TBLR_0 TBLR_0 TLR_1 NULL_E NULL_F	kngaendeeen
8925:C.PS02	8925	C	C.PS02	23	LBR_1 TLB_2 TL_2 TLB_0 TBLR_2 TLR_0 TBLR_0 LBR_1 TBLR_1 TBLR_0 TRB_1 TL_2 TBLR_0 TL_2 TBLR_0 LB_1 TL_0 TL_1 TBLR_0 TLR_1 NULL_M NULL_F NULL_TLRH	putbydepoertetemaken
8925:D.PS03	8925	D	D.PS03	31	BR_1 TBLR_1 TRB_0 TL_0 TBLR_0 BR_1 TL_2 TLR_0 BR_0 TBLR_0 TLB_2 BR_0 TL_0 TLR_1 TL_2 TBLR_1 TLB_2 TBLR_0 TRB_1 TRB_1 TBLR_2 TLR_1 LB_0 TBLR_1 LB_1 TL_2 NULL_M NULL_LBRH NULL_E NULL_LBRH NULL_TLRH	sohaestdieuiantouerryncomt
8926:A.L01	8926	A	A.L01	14	NULL_TLRH NULL_F LB_2 TBLR_2 BR_1 TBLR_2 TLR_1 TLB_2 TL_0 TLR_1 NULL_TLRH NULL_B NULL_M NULL_F	wysynuan
8926:A.L02	8926	A	A.L02	46	LB_1 TBLR_0 TLR_1 BR_0 TLR_1 TR_0 TBLR_0 NULL_SHIN NULL_B TLR_0 TBLR_0 TLR_1 TLB_2 BR_0 TBLR_0 TRB_1 TLR_0 TBLR_0 TLR_1 NULL_REV_E NULL_F TRB_0 BR_0 TBLR_0 TRB_1 TBLR_1 LBR_1 TL_2 TBLR_0 BR_1 TBLR_2 TLR_1 NULL_REV_E NULL_TLRH NULL_B TBLR_1 LB_1 TLR_0 TBLR_0 TLR_1 NULL_M TLR_1 TBLR_0 TR_0 TBLR_0 TLR_1	meningedenuierdenhieroptesynomdennegen
8926:A.L03	8926	A	A.L03	46	TLR_0 TBLR_0 TLR_1 TLR_0 TBLR_0 BR_1 TBLR_0 BR_1 NULL_F NULL_SHIN TL_2 TBLR_1 TL_2 BR_1 LB_2 TBLR_1 TLB_1 NULL_LBRH NULL_TLBV TL_0 TLR_1 TL_2 TBLR_0 LB_0 TBLR_1 LB_1 TBLR_0 TLR_1 NULL_TLBV NULL_E NULL_M LB_2 TL_0 TBLR_0 TRB_1 TL_2 TBLR_0 TR_0 TBLR_0 TLR_1 NULL_BOXV NULL_F NULL_TLRH TR_0 TBLR_2 NULL_E	dendesestotswolantecomenwaertegengy
8926:A.L04	8926	A	A.L04	47	TLR_1 BR_0 TBLR_0 TL_2 BR_1 TLB_2 TLB_1 TL_2 NULL_REV_F NULL_SHIN NULL_E TLB_1 TL_0 TL_2 TBLR_0 TLR_1 NULL_E NULL_B TLR_0 BR_0 TBLR_0 NULL_E NULL_E BR_0 TLR_0 TBLR_0 TLR_1 LB_2 TL_2 TLR_0 BR_0 TBLR_0 NULL_TLRH NULL_BOXV TR_0 TRB_1 TL_0 TBLR_0 LBR_0 BR_1 LB_0 TRB_0 TL_0 LBR_1 NULL_E NULL_SLASHBOX NULL_F	nietsultlatendieidenwtdiegraefschap
8926:A.L05	8926	A	A.L05	47	TLB_0 TBLR_0 TLR_1 TL_2 TBLR_0 LB_1 NULL_F NULL_LBRH TLB_0 TBLR_2 TLB_2 NULL_TLRH NULL_REV_F TL_2 TBLR_0 TLB_0 TBLR_0 BR_1 LB_0 TRB_0 TBLR_0 BR_0 TLR_0 TBLR_0 TLR_1 NULL_SHIN NULL_M TLR_0 BR_0 TBLR_0 TBLR_1 TLR_1 BR_1 NULL_TLBV NULL_BOXV TLR_0 BR_0 TBLR_0 TL_0 TLR_1 LB_2 TBLR_2 BR_1 BR_0 TLR_1 TR_0 TBLR_0	bentembyutebescheidendieonsdieanwysinge
8926:A.L06	8926	A	A.L06	34	NULL_REV_E NULL_F NULL_SHIN TLB_2 TL_0 TLR_1 TLR_0 TBLR_0 LB_2 TBLR_0 LB_0 TRB_0 NULL_LBRH NULL_M TBLR_1 LBR_1 TLB_1 BR_0 TLR_1 TR_0 TBLR_0 TLR_1 TLR_0 TBLR_1 TBLR_0 TLR_1 LB_1 TBLR_1 TR_0 TBLR_0 TLR_1 NULL_TLBV NULL_F NULL_BOXV	uandewechoplingendoenmogen
8926:B.L07B	8926	B	B.L07B	18	NULL_E NULL_E NULL_TLBV NULL_SHIN TBLR_1 LBR_1 BR_1 LB_2 TBLR_1 TLB_1 NULL_M NULL_B NULL_REV_F TLB_1 TL_0 TL_2 TBLR_0 TLR_1	opswollaten
8926:B.L08	8926	B	B.L08	8	LB_2 TBLR_0 TL_2 TBLR_0 TLR_1 NULL_LBRH NULL_E NULL_TRBV	weten
8926:C.L08B	8926	C	C.L08B	32	NULL_REV_E TBLR_1 BR_0 LB_0 TL_1 TLB_0 TBLR_0 BR_1 TLB_1 TBLR_0 TLB_1 TL_2 NULL_F NULL_REV_E NULL_TRBV TLR_0 BR_0 TLB_2 TBLR_0 TRB_1 BR_1 TBLR_0 LBR_1 TBLR_0 TRB_1 BR_1 TBLR_1 TLR_1 TBLR_0 TLR_1 NULL_F NULL_M	oickbesleltdiuersepersonen
8926:C.L09	8926	C	C.L09	46	TLR_0 BR_0 TBLR_0 TBLR_1 TLR_1 BR_1 TL_0 TLB_1 TLB_1 TBLR_0 NULL_BOXV NULL_REV_E NULL_LBRH LB_0 TBLR_1 TLR_1 TL_2 BR_1 LB_0 TRB_0 TL_0 LBR_1 NULL_M NULL_TLBV LB_2 TL_2 TRB_0 TBLR_0 TL_2 TBLR_1 TLB_1 TLR_0 TL_0 LB_1 TL_2 NULL_F NULL_LBRH NULL_F TLR_1 TL_0 LB_0 TBLR_1 TLB_2 TBLR_1 TBLR_1 TRB_1	dieonsallecontschapwthetoldamtnacouoor
8926:C.L10	8926	C	C.L10	33	TLR_0 TBLR_0 TLR_1 NULL_REV_F NULL_SLASHBOX NULL_M NULL_B TBLR_0 TLR_1 TLR_0 TBLR_0 TL_0 TLR_1 TLB_2 NULL_E NULL_TLBV BR_1 TLB_2 TLB_1 TLB_1 TBLR_0 TLR_1 TLB_0 TRB_1 TBLR_0 TLR_1 TR_0 TBLR_0 TLR_1 NULL_SHIN NULL_BOXH NULL_TLBV NULL_F	denendeanusullenbrengen
8926:D.L11B	8926	D	D.L11B	1	NULL_M	-
8926:D.L12	8926	D	D.L12	44	NULL_REV_E NULL_E NULL_LBRH TLR_0 TL_0 TL_2 TBLR_0 TLB_1 BR_0 LB_0 TRB_0 NULL_E NULL_F NULL_TRBV TBLR_1 LBR_1 NULL_TLBV NULL_SHIN BR_1 LB_2 TBLR_1 TLB_1 NULL_BOXV NULL_SHIN TL_2 TBLR_0 TR_0 TBLR_0 LB_1 TBLR_1 TL_2 TBLR_0 NULL_TLBV NULL_BOXV BR_1 LB_0 TRB_0 BR_0 LB_0 TL_1 TBLR_0 TLR_1 NULL_TRBV NULL_TLRH	datelichopswoltegemoteschicken
8926:E.L13	8926	E	E.L13	32	NULL_M NULL_B BR_1 TBLR_1 TLR_0 BR_0 TBLR_0 TLB_2 BR_0 TL_0 TLR_1 TL_2 NULL_M NULL_B LB_1 TBLR_0 TL_2 TBLR_0 TLR_1 BR_0 TR_0 TBLR_0 NULL_LBRH NULL_F NULL_REV_E TRB_1 TLB_2 TL_2 TBLR_0 TRB_1 BR_0 TBLR_0	sodieuiantmetenigeruterie
8926:E.L14	8926	E	E.L14	46	NULL_M NULL_F TBLR_1 TLB_2 TBLR_0 TRB_1 TRB_0 TBLR_0 TL_2 NULL_F NULL_LBRH NULL_TLRH LB_1 TBLR_1 TBLR_0 TRB_1 LBR_1 TL_0 BR_1 BR_1 TBLR_0 TBLR_0 TRB_1 TLR_0 TBLR_0 NULL_TLBV NULL_F TRB_0 TBLR_1 TLB_1 TL_2 TL_2 LB_2 TBLR_0 NULL_SLASHBOX NULL_M NULL_E TL_0 TLR_1 TLR_0 BR_0 TBLR_0 NULL_F NULL_B NULL_E NULL_LBRH	ouerhetmoerpasseerdeholttweandie
8926:E.L15	8926	E	E.L15	47	TLB_0 TBLR_0 BR_1 TL_2 TBLR_0 BR_1 TL_2 TLB_2 LB_0 TL_1 TBLR_0 TLR_1 NULL_REV_F NULL_TLRH NULL_BOXV TR_0 TBLR_0 BR_1 LB_0 TRB_0 TLB_2 TL_2 BR_1 NULL_M NULL_F TL_2 TBLR_0 TR_0 TBLR_0 TLR_1 NULL_SHIN NULL_TLRH TBLR_1 TLR_1 BR_1 TBLR_0 TL_0 TLR_1 LB_0 TBLR_1 LB_1 BR_1 TL_2 TBLR_0 NULL_F NULL_TLBV NULL_REV_E	bestestuckengeschutstegenonseancomste
8926:E.L16	8926	E	E.L16	12	TR_0 TBLR_0 TRB_1 TBLR_0 TBLR_0 TL_2 NULL_M NULL_TLBV NULL_B NULL_REV_F NULL_REV_E NULL_F	gereet
8928:A.L03	8928	A	A.L03	8	NULL_TLRH NULL_B NULL_LBRH TLR_0 TBLR_0 LB_2 TBLR_2 TLB_1	dewyl
8928:A.L04	8928	A	A.L04	45	NULL_SHIN NULL_E LB_2 TBLR_2 TR_0 TBLR_0 TLR_0 TBLR_0 TLR_1 TL_1 TBLR_0 TLR_1 NULL_F NULL_TLRH LB_1 TBLR_0 TL_2 TRB_0 TBLR_0 TL_2 NULL_M TLB_1 TBLR_0 TR_0 TBLR_0 TRB_1 TLR_0 TBLR_0 TRB_1 LB_2 TBLR_0 TRB_1 TL_2 BR_1 TL_2 TBLR_0 LB_0 TBLR_1 LB_1 TBLR_0 TLR_1 NULL_B NULL_SHIN NULL_TLBV NULL_F	wygedenkenmethetlegerderwertstecomen
8928:B.L05	8928	B	B.L05	22	NULL_SHIN NULL_F NULL_LBRH TBLR_1 LBR_0 LB_2 TBLR_2 TLR_0 TL_0 TBLR_0 TRB_1 LB_1 TBLR_0 TL_2 TLR_0 TBLR_0 TLR_1 TLB_1 TBLR_0 TR_0 TBLR_0 TRB_1	ofwydaermetdenleger
8928:B.L06	8928	B	B.L06	47	TLR_0 TBLR_0 BR_1 TLB_2 BR_0 TL_0 TLR_1 TL_2 BR_1 TLR_0 TBLR_0 TLB_2 TRB_1 TL_2 TBLR_1 LB_0 TRB_0 TL_2 TLR_1 TL_0 NOM_GRONINGEN NULL_TLRH NULL_E TBLR_1 TBLR_0 LB_0 TL_1 BR_1 TLB_2 TLB_1 TLB_1 TBLR_0 TLR_1 TLB_0 TBLR_0 TLB_1 TBLR_0 TL_2 TL_2 TBLR_0 TLR_1 LB_0 TBLR_1 TLR_1 TLR_1 TBLR_0 TLR_1	desuiantsdeurtochtna{Groningen}oecksullenbelettenconnen
8928:B.L07	8928	B	B.L07	7	NULL_F NULL_TLBV NULL_B NULL_TLRH NULL_D NULL_F NULL_M	-
```

</details>

<details>
<summary>Full diff_audit.tsv (54 bare-ink audit rows)</summary>

```tsv
audit_id	catalogue	coordinate	change_type	upstream_token	audited_token	upstream_reading	aaymeloglu_reading	summary	bare_ink_evidence
8924:A.L05.21	8924	A.L05.21	token_delete	TBLR_0	(deleted)	peerden	perden	peerden -> perden	6x bare ink shows only one empty square (TBLR_0=e) between p (LBR_1) and r (TRB_1); valid 16c Dutch 'perden'
8924:A.L07.4-11	8924	A.L07.4-11	hole_resolved	TR_0..TBLR_0	unchanged	[gnogsame?]	gnogsame	gnogsame confirmed firm	6x bare ink confirms all 8 signs sharp; attested 16c eastern Dutch syncope for genoegsame
8924:A.L08.24	8924	A.L08.24	token_edit	[BLOT]	NULL_TLRH	[...]	N_A (null)	[BLOT] -> NULL_TLRH	10x bare ink shows intact crossbarred cap (NULL_TLRH) directly above light tan stain; identical to A.L08.23
8924:A.L08.25-A.L09.9	8924	A.L08.25-A.L09.9	hole_resolved	TL_2..TLR_1	unchanged	[twe?] [halue?] [corteuwen?]	twe halue corteuwen	twe halue corteuwen confirmed firm	6x-10x bare ink confirms all signs crisp once A.L08.24 is resolved as NULL_TLRH; standard 16c artillery term
8924:A.L09.25	8924	A.L09.25	token_edit	[BLOT]	NULL_F	[...]	N_F (null)	[BLOT] -> NULL_F	10x bare ink shows complete F-shaped null (NULL_F) through translucent stain; eliminates second phantom blot hole
8924:A.L09.29-A.L10.21	8924	A.L09.29-A.L10.21	hole_resolved	TLB_2..TBLR_0	unchanged	[uan?] [runen?] [ende?] [ter?] [klenke?]	uan runen ende ter klenke	uan runen ende ter klenke confirmed firm	6x-10x bare ink confirms all signs crisp once A.L09.25 is resolved as NULL_F; Drenthe sites Ruinen and Ter Klencke
8924:A.L09.37	8924	A.L09.37	token_edit	NULL_Q?	NULL_Q	NULL_Q?	N_Q (null)	NULL_Q? -> NULL_Q	8x bare ink confirms right-descender null (NULL_Q) cleanly at right margin
8924:B.L11.14	8924	B.L11.14	token_edit	TLR_0	TL_2	uiand	uiant	uiand -> uiant	6x bare ink shows TL_2 (top-left corner with two vertical dots, no right leg); valid 16c Dutch 'uiant'
8924:B.L12.29	8924	B.L12.29	token_edit	TBLR_1	TBLR_0	also	?alse	also -> alse (clerk slip)	6x bare ink shows empty square (TBLR_0=e, zero interior dot); 1-dot clerk slip for 'also', excluded from firm count
8924:B.L13.28-33	8924	B.L13.28-33	dispute_confirmed	TL_1 TBLR_1..	unchanged	konnen	^konnen	konnen confirmed firm	6x bare ink shows single central dot in TBLR_1 (o), no second dot
8924:B.L13.8	8924	B.L13.8	token_edit	TBLR_1	TBLR_0	om	?em	om -> em (clerk slip)	6x bare ink shows empty square (TBLR_0=e, zero interior dot); 1-dot clerk slip for 'om', excluded from firm count
8924:B.L14.37	8924	B.L14.37	token_edit	TRB_0	TRB_1	enich	?enicr	enich -> enicr (clerk slip)	6x bare ink shows single interior dot inside right bracket (TRB_1=r); 1-dot clerk slip for 'enich', excluded from firm count
8924:B.L15.12	8924	B.L15.12	token_edit	TLB_2	TLB_1	soude	solde	soude -> solde	6x bare ink shows single central dot inside left bracket (TLB_1=l); valid 16c eastern Dutch 'solde'
8924:B.L15.28-29	8924	B.L15.28-29	token_insert	(absent)	[STRUCK]	geschieden	?gesc_hieden	geschieden -> gesc[STRUCK]hieden	8x bare ink shows intact LB_0 (c) and TRB_0 (h) separated by a heavy vertical cancellation stroke; conservatively excluded from strict unmodified count
8924:C.L17.13-14	8924	C.L17.13-14	token_insert	(absent)	TL_1	uersterct	uersterckt	uersterct -> uersterckt	8x bare ink shows unmistakable TL_1 (top-left corner with bold central dot=k) between c and t; valid 16c Dutch 'uersterckt'
8924:C.L18.11-13	8924	C.L18.11-13	dispute_confirmed	TL_2 TBLR_2 TL_2	unchanged	tyt	^tyt	tyt confirmed firm	6x bare ink shows two crisp vertical dots inside TBLR_2 (y)
8924:C.L19.1	8924	C.L19.1	token_edit	TR_0	TLB_1	guiden	luiden	guiden -> luiden	8x bare ink shows three-wall left bracket with single central dot (TLB_1=l); valid 16c Dutch 'condigen luiden'
8924:C.L20.32-37	8924	C.L20.32-37	hole_resolved	LB_1..BR_1	unchanged	[moders?]	moders	moders confirmed firm	8x bare ink confirms all 6 signs sharp; plain 16c Dutch noun 'moders' (Steenwycks huis is on KHA 075)
8925:A.L03.1-7	8925	A.L03.1-7	hole_resolved	TLR_0..BR_1	unchanged	[derwers?]	derwers	derwers confirmed firm	6x bare ink confirms all 7 signs crisp; attested verbatim in 16c Dutch (BMHG 'derwers te trecken')
8925:A.L04.16	8925	A.L04.16	token_edit	TLR_1	TLR_0	enige	?edige	enige -> edige (clerk slip)	6x bare ink shows empty cap (TLR_0=d, zero dot vs bold dot in uan four signs right); clerk slip for 'enige', excluded from firm count
8925:A.L05.9-11	8925	A.L05.9-11	hole_resolved	TLR_0 TBLR_0 TLR_1	unchanged	[den?]	den	den confirmed firm	6x bare ink confirms all 3 signs crisp; standard 16c Dutch dative plural relative pronoun
8925:A.L07.18	8925	A.L07.18	token_edit	TLB_2	TBLR_1	selue	?seloe	selue -> seloe (clerk slip)	6x bare ink shows closed four-wall square with one central dot (TBLR_1=o); clerk slip for 'selue', excluded from firm count
8925:A.L07.27	8925	A.L07.27	token_edit	TL_2?	TL_2	[opt?]	opt	opt? -> opt (resolved)	6x bare ink shows two crisp vertical dots inside top-left corner (TL_2=t); resolves upstream hole 'opt'
8925:B.L09.7-14	8925	B.L09.7-14	hole_resolved	TL_0..TLR_1	unchanged	[an?] [besten?]	an besten	an besten confirmed firm	5x bare ink confirms all 8 signs crisp; attested verbatim in Egbert Alting's Groningen diary
8925:C.PS01.1	8925	C.PS01.1	token_edit	TL_0	TL_1	angaende	?kngaende	angaende -> kngaende (clerk slip)	8x bare ink shows bold iron-gall dot inside top-left corner (TL_1=k vs empty TL_0 three signs right); clerk slip for 'angaende', excluded from firm count
8925:D.PS03.14	8925	D.PS03.14	token_delete	TLR_0	(deleted)	uiandt	^uiant	uiandt -> uiant	8x bare ink shows only one sign (TL_2=t, light tan smudge on right) after TLR_1 (n), no d before t; valid 16c Dutch 'uiant' matching A.L02
8925:D.PS03.8-9	8925	D.PS03.8-9	token_insert	(absent)	BR_0	de	die	de -> die	8x bare ink shows unmistakable BR_0 (i) between TLR_0 (d) and TBLR_0 (e); restores 'die'
8926:A.L01.5-7	8926	A.L01.5-7	dispute_confirmed	BR_1 TBLR_2 TLR_1	unchanged	syn	^syn	syn confirmed firm	6x bare ink shows single interior dot in BR_1 (s) plus stray speck outside above corner; key 26 has no BR_2
8926:A.L02.26-27	8926	A.L02.26-27	hole_resolved	TBLR_1 LBR_1	unchanged	[op?]	op	op confirmed firm	6x bare ink confirms TBLR_1 LBR_1 sharp; standard 16c Dutch 'hier op te syn' (to set out from here)
8926:A.L02.30-32	8926	A.L02.30-32	dispute_confirmed	BR_1 TBLR_2 TLR_1	unchanged	syn	^syn	syn confirmed firm	6x bare ink shows clean BR_1 (s), TBLR_2 (y), TLR_1 (n) with no crossbar
8926:A.L03.23	8926	A.L03.23	token_edit	TBLR_1	TBLR_0	to	te	to -> te	6x bare ink shows empty square (TBLR_0=e); valid 16c Dutch 'an te comen'
8926:A.L04.19-27	8926	A.L04.19-27	partial_resolve	TLR_0..TLR_1	unchanged	[die?] [iden?]	die ?iden	die firm; iden kept excluded (clerk slip)	10x bare ink shows crisp 'die', two solid-bar NULL_E signs, then 'iden'; clerk confused l/u with NULL_E -> iden stays excluded
8926:A.L04.44	8926	A.L04.44	token_edit	LBR_0	LBR_1	graefschaf	graefschap	graefschaf -> graefschap	8x bare ink shows bold central dot inside cup (LBR_1=p vs empty LBR_0=f earlier in same word); valid 16c Dutch 'graefschap'
8926:A.L05.11	8926	A.L05.11	token_edit	NULL_E	TLB_2	(omitted as NULL_E)	u	NULL_E -> u (recovered word)	6x bare ink shows two horizontal dots inside left bracket (TLB_2=u, no middle bar); restores grammatical 'by u te bescheiden' (+1 firm word)
8926:A.L05.5	8926	A.L05.5	token_edit	TBLR_1	TBLR_0	bentom	bentem	bentom -> bentem	6x bare ink shows empty square (TBLR_0=e); valid 16c Dutch 'bentem' (Bentheim)
8926:A.L05.9-10	8926	A.L05.9-10	hole_resolved	TLB_0 TBLR_2	unchanged	[by?]	by	by confirmed firm	6x bare ink confirms 'by' followed by restored 'u' (A.L05.11): grammatical 'by u te bescheiden'
8926:A.L06.4	8926	A.L06.4	token_edit	NULL_E	TLB_2	an	uan	an -> uan	6x bare ink shows two clear interior dots inside left bracket (TLB_2=u, no middle bar); valid 16c Dutch 'uan de wech'
8926:B.L07B.8	8926	B.L07B.8	token_edit	TLB_2	LB_2	suol	swol	suol -> swol	6x bare ink shows open-top LB_2 (w, two vertical dots, no top bar); matches 'swol' in A.L03 and D.L12
8926:C.L08B.23	8926	C.L08B.23	token_delete	NULL_SHIN	(deleted)	NULL_SHIN	(absent)	phantom NULL_SHIN removed	6x bare ink shows diuerse followed directly by personen with no intervening NULL_SHIN
8926:C.L08B.9	8926	C.L08B.9	token_edit	TL_2	TLB_1	bestelt	?beslelt	bestelt -> beslelt (clerk slip)	6x bare ink shows heavy bottom bar and single central dot (TLB_1=l, matching pos 11); clerk slip for 'bestelt', excluded from firm count
8926:C.L09.17	8926	C.L09.17	token_edit	TLR_0	TL_2	condschap	contschap	condschap -> contschap	6x bare ink shows TL_2 (two vertical dots, open right); valid 16c Dutch 'contschap'
8926:C.L09.23-24	8926	C.L09.23-24	token_insert	(absent)	NULL_TLBV	(omitted)	N_TL_V (null)	insert second null after NULL_M	5x bare ink shows a second barred vertical null between NULL_M and LB_2 (wt)
8926:C.L09.24	8926	C.L09.24	token_edit	TLB_2	LB_2	ut	wt	ut -> wt	5x bare ink shows open-top LB_2 (w, two vertical dots); matches 'wt' in A.L04
8926:C.L09.38-39	8926	C.L09.38-39	hole_resolved	TLR_1 TL_0	unchanged	[na?]	na	na confirmed firm	5x bare ink confirms TLR_1 TL_0 crisp ('na couoorden')
8926:C.L10.12-14	8926	C.L10.12-14	hole_resolved	TL_0 TLR_1 TLB_2	unchanged	[an?] [u?]	an u	an u confirmed firm	6x bare ink confirms TL_0 TLR_1 TLB_2 crisp ('ende an u sullen brengen')
8926:D.L12.11	8926	D.L12.11	token_edit	TL_1	TRB_0	datelick	datelich	datelick -> datelich	6x bare ink shows right-hand bracket with zero dots (TRB_0=h); valid 16c eastern Dutch 'datelich'
8926:E.L14.30	8926	E.L14.30	token_edit	TLB_2	TLB_1	[hout?]	holt	hout? -> holt (resolved)	5x bare ink shows single central dot inside left bracket (TLB_1=l); valid 16c eastern Dutch imperative 'holt' (cf. holden in 8929)
8926:E.L14.32-39	8926	E.L14.32-39	partial_resolve	TL_2..TLR_1	unchanged	[twe?] [an?]	twe uan	twe firm; E.L14.37=NULL_E so 'an' kept excluded	10x bare ink shows crisp 'twe' and solid middle bar on E.L14.37 (NULL_E, not TLB_2=u); bare-ink 'an' (for 'uan') stays excluded
8926:E.L15.22-23	8926	E.L15.22-23	token_insert	(absent)	BR_1	geschut	?ge_chuts	geschut -> geschuts	10x bare ink shows crisp BR_1 (s) directly after TL_2 (t); restores grammatical genitive 'stucken geschuts' (E.L15.18 is BR_1=s; key 26 has no BR_2)
8928:A.L04.19	8928	A.L04.19	token_edit	TBLR_0?	TBLR_0	h[e?]t	het	h[e?]t -> het (resolved)	6x bare ink shows crisp four-wall empty square (TBLR_0=e); resolves upstream hole 'het'
8928:B.L06.21	8928	B.L06.21	nomenclator_confirmed	NOM_GRONINGEN	unchanged	[Groningen?]	groningen	NOM_GRONINGEN confirmed on KHA 075	5x bare ink shows crisp dotted ring matching KHA A23-311 scan 075 col. 2 line 7 ('Groningen'); counted outside alphabetic-only strict share
8928:B.L06.3	8928	B.L06.3	token_edit	BR_1?	BR_1	de[s?]	des	de[s?] -> des (resolved)	5x bare ink shows crisp single interior dot inside BR_1 (s); resolves upstream hole 'des'
8928:B.L06.42-47	8928	B.L06.42-47	dispute_confirmed	LB_0..TLR_1	unchanged	connen	connen (LTR1/TL1)	connen confirmed firm	6x bare ink shows intact right leg on final TLR_1 (n) near right paper edge
8928:B.L06.8	8928	B.L06.8	token_edit	TL_2?	TL_2	uian[t?]s	uiants	uian[t?]s -> uiants (resolved)	5x bare ink shows two crisp vertical dots inside TL_2 (t); resolves upstream hole 'uiants'
```

</details>

## License

MIT License (Scoped): Copyright (c) 2026 Vincent Johansson, assisted by Google Gemini (via Google Antigravity). Applies solely to the original audit tables, verification script, and commentary; excludes Groninger Archieven (`696/201`) scans, Koninklijk Huisarchief (`A23-311`) scans, and prior upstream files.
