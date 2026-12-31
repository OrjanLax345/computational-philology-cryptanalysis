# Catalogue cleanup & bare-ink verification plate: Catalogue #1637 (HStA Darmstadt, D 4 Nr. 376/4) — closing `catalogue.json` after `#2329` reservation expiry and resolving remaining `#737` open readings

*Note on prior work and credit: This cleanup note builds directly on five earlier contributions in the repository and issue tracker:*
- ***WAINUT*** *(`research/wainut_leads_2026-11-03/README.md`, 3 Nov 2026): first noted that Catalogue #1637 is a key sheet with clear letters rather than ciphertext.*
- ***Andrew Beling (`ajbeling`, issues #737 and #892, 16–23 Nov 2026; `research/vetting_2026-11-16_ajbeling/1637/`)***: *completed the full `not_cipher` vetting, rotated scan `040` by 180° to identify Landgravine Elisabeth Dorothea's clear German Kurrent letters, transcribed the key sheet (`100`–`101`), and proposed the 1697–98 dating.*
- ***`minimumnz` (issue #1838, 11 Dec 2026)***: *corrected the Arcinsys bundle date to `1685–1704`; **first solved** Worked Example 2's final cipher word (`fqxpqzbqo` → `weg reisen`, confirming the looped Kurrent `b` on full-size scan `100`); favored `q` for numeral `8` and noted the matching `b`-glyph for `2` and `20`; proposed Friedrich Wilhelm of Hohenzollern-Hechingen for `Hector`, Johann Friedrich von Staffhorst for `Staffort`, and Waldenbuch for `Waldebug`; established the `16 May 1697 – 20 December 1698` outside bounds; and noted that `Verwittibte Herzogin` could refer to either Magdalena Sibylla or Maria Dorothea Sophia (widow of Eberhard III).*
- ***`deansyme` (issue #2329, 14–15 Dec 2026; reservation expired 29 Dec 2026)***: *independently confirmed zero ciphertext across `000`–`101` at reduced resolution.*
- ***`Luca43` (#2329 comment, 17 Dec 2026)***: *flagged `#737`'s 180°-rotated Kurrent reading of scan `040` for the catalogue record.*

*Because `catalogue.json` entry `1637` still remains `counted: true` with the 2 Nov 2026 vs. `#2329` discrepancy listed under `open` and `deansyme`'s reservation expired on 29 Dec 2026, this follow-up supplies a bare-ink plate resolving the remaining open cells from `#737`, a complete 102-scan microfilm-frame census, and a machine-checked `key.tsv`/`tokens.tsv` package.*

## What This Audit Adds (Beyond `#737`, `#1838`, and `#2329`)

1. **Bare-ink plate resolving the remaining open cells from `#737` (`key_reconciliation.md`) and confirming `#1838`:**
   - **Person row 3 (`Verwittibte Herzogin`):** **`Denira`** (clear dot over `i`, settling `#737`'s `Denira / Derrira` and the 2 Nov vetting's `Derrira`). As `#1838` noted, *Verwittibte Herzogin* could refer either to Magdalena Sibylla of Hesse-Darmstadt (resident at `Stetten`) or to Maria Dorothea Sophia of Oettingen (widow of Eberhard III).
   - **Person row 8 (`P. 20. Philis. Pelimene.`):** Bare ink reads **`Fräulein v. Menzingen`** (Kurrent `z` matching `Herzog`/`Zollern`, no `t` on ink, settling `#737`'s `Menkingen / Menzingen`). Historically **Friederike Auguste Freiin von Mentzingen** (1677–1754), unmarried Württemberg court lady until her **1700 marriage to `Staffort`** (Johann Friedrich von Staffhorst, row 15, identified in `#1838`), independently corroborating the pre-1700 window.
   - **Person row 9 (`E. 16. Eris. Eromena.`):** **`H. Andrein`** (clear `H.` matching `Herzog`/`H. 30.` and clear `-ein` with i-dot, settling `#737`'s `Andrein / Andreä`).
   - **Place row 4 (`Vor Winnethal`):** **`Goa Canada.`** (the `n` of `Canada` is crossed by the descending `g`-loop of `Agra.` directly above it, settling `#737`'s `Cabada / Cadoda`).
   - **Bare-ink confirmation of `#1838` readings:** The plate also visually confirms `#1838`'s readings **`fqxpqzbqo` → `wegreisen`** (`9/9` exact via `AMORE`, including Kurrent `b → s`), numeral signs **`2 = b.`**, **`8 = q.`**, **`20 = bx.`** (contrasting with `#737`'s `h`/`hx` and doubtful `8`), and **`Vor Waldebug`** (bare-ink final `-g` matching `Stoutgard` and `Agra`, distinct from Kurrent `-ch` in `brauche` and `Vor Durlach`, identifying Waldenbuch as in `#1838`).
2. **Additional genealogical corroboration within `#1838`'s `16 May 1697 – 20 December 1698` bounds:**
   - Independently backed by the absence of a Hereditary Prince (*Erbprinz* Friedrich Ludwig was born **14 December 1698**) and by `Fräulein v. Menzingen` (Mentzingen) still being unmarried prior to her **1700** marriage to `Staffort`.
3. **Full-resolution 102-scan microfilm-frame census (`0151`–`0252`) closing the 2 Nov 2026 vs. `#2329` discrepancy:**
   - Direct inspection of all **102 scans** (`000`–`101`, frames `0151`–`0252`, zero counter stalls, zero duplicate frames) confirms **zero standalone ciphertext** anywhere in `000`–`099`, accounts for all **32 scans** of Landgravine Elisabeth Dorothea's clear German Kurrent (`010`, `011` left, `039`–`059` left, `067`–`069`, `080`–`081`, `085`–`088` left; ~20 photographed 180° inverted so the bottom French address reads upright), and locates Landgrave Heinrich's `Lisbonna d. 5 May 1704` letter (`011` right) fixing the `1704` upper bound of `#1838`'s `1685–1704` bundle extent.

![Catalogue 1637 bare-ink key-sheet plate (scans 100-101)](https://raw.githubusercontent.com/OrjanLax345/computational-philology-cryptanalysis/main/02_historical_cryptanalysis/verification_plates/plate_cat1637_key_resolutions.png)
*(Small cropped excerpts from public Arcinsys Hessen scans 100–101 strictly for sign-level verification; full archival pages are not redistributed.)*

## Summary of Key-Sheet Counts (`100`–`101`)

- **Total atomic key-sheet entries:** **`107`** (`24` directed `AMORE` letter mappings + `11` numerals + `62` person codes [`15` letters + `15` numbers + `32` pseudonyms] + `10` place pseudonyms).
- **Active entries attested `>= 1×` in standalone letters (`000`–`099`):** **`0`** (zero standalone ciphertext in `D 4 Nr. 376/4`).
- **Active entries attested `>= 1×` in the two worked examples (`100`):** **`13` active entries = `4` attested `>= 2×` (`q→e` 4×, `x→g` 3×, `o→n` 3×, `k→a` 2×) + `9` singletons (`1×`: `u→d`, `c→t`, `f→w`, `p→r`, `z→i`, `b→s`, `p.→3.`, `Hector→Fürst v. Zollern`, `Tripoli→Stoutgard`)**, covering `6` unmodified enciphered tokens (`3` whole AMORE words [`18/18` letters exact] + `1` numeral + `1` person + `1` place).
- **Key-sheet-only entries (`0×` in any ciphertext in `D 4 Nr. 376/4`):** **`94`** entries (`14` directed AMORE mappings + `10` numerals + `61` person codes + `9` place codes).

---

## Recommended `catalogue.json` Updates

- **Reclassify as key sheet only (recommend `counted: false`):** Close the open 2 Nov 2026 vs. `#2329` discrepancy in `catalogue.json` now that `#2329`'s reservation expired on 29 Dec 2026 (confirming WAINUT, `#737`, `#1838`, `#2329`, and `Luca43`: no standalone ciphertext exists in `D 4 Nr. 376/4`, and the ~25 leaves noted on 2 Nov 2026 are 32 scans of Elisabeth Dorothea's clear German Kurrent photographed partly 180° inverted).
- **Record resolved key details:** Update the key date to **`May 1697 – December 1698`** (crediting `#737` and `#1838`), record Worked Example 2's solved final word (`fqxpqzbqo` = `wegreisen`, first solved in `#1838`), and record the bare-ink resolutions (`2=b.`, `8=q.`, `20=bx.`, `Denira`, `Menzingen`, `H. Andrein`, `Waldebug`, `Canada`) alongside `research/vetting_2026-11-16_ajbeling/1637/`.

---

## Complete Contemporary Key Table (`100`–`101`) & Worked-Example Token Stream

<details>
<summary>Complete contemporary key table (scans 100–101) — byte-identical <code>key.tsv</code> (107 atomic entries: 13 active in worked examples [4 >= 2x + 9 singletons], 94 key-sheet-only [0x in bundle], 0 in scans 000–099)</summary>

```tsv
entry_id	layer	cipher_token	plaintext_value	reciprocal_pair	scan_ref	attestation_examples	attestation_letters_000_099	status	notes
AMORE_T01	amore_alphabet	a	k	a<->k	img_100_L04-L05	0	0	key_sheet_only	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_T02	amore_alphabet	m	l	m<->l	img_100_L04-L05	0	0	key_sheet_only	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_T03	amore_alphabet	o	n	o<->n	img_100_L04-L05	3	0	active_worked_example	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_T04	amore_alphabet	r	p	r<->p	img_100_L04-L05	0	0	key_sheet_only	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_T05	amore_alphabet	e	q	e<->q	img_100_L04-L05	0	0	key_sheet_only	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_T06	amore_alphabet	b	s	b<->s	img_100_L04-L05	1	0	active_worked_example	Top row (A m o r e b c d f g h i) -> bottom row (b in German Kurrent)
AMORE_T07	amore_alphabet	c	t	c<->t	img_100_L04-L05	1	0	active_worked_example	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_T08	amore_alphabet	d	u	d<->u	img_100_L04-L05	0	0	key_sheet_only	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_T09	amore_alphabet	f	w	f<->w	img_100_L04-L05	1	0	active_worked_example	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_T10	amore_alphabet	g	x	g<->x	img_100_L04-L05	0	0	key_sheet_only	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_T11	amore_alphabet	h	y	h<->y	img_100_L04-L05	0	0	key_sheet_only	Top row (A m o r e b c d f g h i) -> bottom row (h in German Kurrent)
AMORE_T12	amore_alphabet	i	z	i<->z	img_100_L04-L05	0	0	key_sheet_only	Top row (A m o r e b c d f g h i) -> bottom row
AMORE_B01	amore_alphabet	k	a	a<->k	img_100_L04-L05	2	0	active_worked_example	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B02	amore_alphabet	l	m	m<->l	img_100_L04-L05	0	0	key_sheet_only	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B03	amore_alphabet	n	o	o<->n	img_100_L04-L05	0	0	key_sheet_only	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B04	amore_alphabet	p	r	r<->p	img_100_L04-L05	1	0	active_worked_example	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B05	amore_alphabet	q	e	e<->q	img_100_L04-L05	4	0	active_worked_example	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B06	amore_alphabet	s	b	b<->s	img_100_L04-L05	0	0	key_sheet_only	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B07	amore_alphabet	t	c	c<->t	img_100_L04-L05	0	0	key_sheet_only	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B08	amore_alphabet	u	d	d<->u	img_100_L04-L05	1	0	active_worked_example	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B09	amore_alphabet	w	f	f<->w	img_100_L04-L05	0	0	key_sheet_only	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B10	amore_alphabet	x	g	g<->x	img_100_L04-L05	3	0	active_worked_example	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B11	amore_alphabet	y	h	h<->y	img_100_L04-L05	0	0	key_sheet_only	Bottom row (k l n p q s t u w x y z) -> top row
AMORE_B12	amore_alphabet	z	i	i<->z	img_100_L04-L05	1	0	active_worked_example	Bottom row (k l n p q s t u w x y z) -> top row
NUM_01	numeral_cipher	f.	1.		img_100_L25	0	0	key_sheet_only	Digit/number code for 1
NUM_02	numeral_cipher	b.	2.		img_100_L25	0	0	key_sheet_only	Digit/number code for 2
NUM_03	numeral_cipher	p.	3.		img_100_L25	1	0	active_worked_example	Digit/number code for 3
NUM_04	numeral_cipher	l.	4.		img_100_L25	0	0	key_sheet_only	Digit/number code for 4
NUM_05	numeral_cipher	n.	5.		img_100_L25	0	0	key_sheet_only	Digit/number code for 5
NUM_06	numeral_cipher	o	6.		img_100_L25	0	0	key_sheet_only	Digit/number code for 6
NUM_07	numeral_cipher	s.	7.		img_100_L25	0	0	key_sheet_only	Digit/number code for 7
NUM_08	numeral_cipher	q.	8.		img_100_L25	0	0	key_sheet_only	Digit/number code for 8
NUM_09	numeral_cipher	m.	9.		img_100_L25	0	0	key_sheet_only	Digit/number code for 9
NUM_10	numeral_cipher	fx.	10.		img_100_L25	0	0	key_sheet_only	Digit/number code for 10 ('x' encodes zero digit)
NUM_11	numeral_cipher	bx.	20.		img_100_L25	0	0	key_sheet_only	Digit/number code for 20 ('x' encodes zero digit)
PER_01_L	person_letter	L.	Regirende Herzog		img_101_R01	0	0	key_sheet_only	Duke Eberhard Ludwig of Wuerttemberg (1676-1733; ruled in person 1693-1733)
PER_01_N	person_number	24.	Regirende Herzog		img_101_R01	0	0	key_sheet_only	Duke Eberhard Ludwig of Wuerttemberg (1676-1733; ruled in person 1693-1733)
PER_01_P1	person_pseudonym	Lisander	Regirende Herzog		img_101_R01	0	0	key_sheet_only	Duke Eberhard Ludwig of Wuerttemberg (1676-1733; ruled in person 1693-1733)
PER_01_P2	person_pseudonym	Lycaon	Regirende Herzog		img_101_R01	0	0	key_sheet_only	Duke Eberhard Ludwig of Wuerttemberg (1676-1733; ruled in person 1693-1733)
PER_01_P3	person_pseudonym	Leontes	Regirende Herzog		img_101_R01	0	0	key_sheet_only	Duke Eberhard Ludwig of Wuerttemberg (1676-1733; ruled in person 1693-1733)
PER_02_L	person_letter	A.	Herzog F. Carl.		img_101_R02	0	0	key_sheet_only	Duke Friedrich Carl of Wuerttemberg-Winnental (1652-1698; died 20 Dec 1698)
PER_02_N	person_number	12.	Herzog F. Carl.		img_101_R02	0	0	key_sheet_only	Duke Friedrich Carl of Wuerttemberg-Winnental (1652-1698; died 20 Dec 1698)
PER_02_P1	person_pseudonym	Apollo	Herzog F. Carl.		img_101_R02	0	0	key_sheet_only	Duke Friedrich Carl of Wuerttemberg-Winnental (1652-1698; died 20 Dec 1698)
PER_02_P2	person_pseudonym	Arideno	Herzog F. Carl.		img_101_R02	0	0	key_sheet_only	Duke Friedrich Carl of Wuerttemberg-Winnental (1652-1698; died 20 Dec 1698)
PER_02_P3	person_pseudonym	Atreus	Herzog F. Carl.		img_101_R02	0	0	key_sheet_only	Duke Friedrich Carl of Wuerttemberg-Winnental (1652-1698; died 20 Dec 1698)
PER_03_L	person_letter	D.	Verwittibte Herzogin		img_101_R03	0	0	key_sheet_only	Dowager Duchess of Wuerttemberg (Magdalena Sibylla, 1652-1712, or Maria Dorothea Sophia, as noted in #1838)
PER_03_N	person_number	10.	Verwittibte Herzogin		img_101_R03	0	0	key_sheet_only	Dowager Duchess of Wuerttemberg (Magdalena Sibylla, 1652-1712, or Maria Dorothea Sophia, as noted in #1838)
PER_03_P1	person_pseudonym	Diana	Verwittibte Herzogin		img_101_R03	0	0	key_sheet_only	Dowager Duchess of Wuerttemberg (Magdalena Sibylla, 1652-1712, or Maria Dorothea Sophia, as noted in #1838)
PER_03_P2	person_pseudonym	Denira	Verwittibte Herzogin		img_101_R03	0	0	key_sheet_only	Dowager Duchess of Wuerttemberg (Magdalena Sibylla or Maria Dorothea Sophia) | Bare ink clearly reads 'Denira' with i-dot (resolving #737 Denira/Derrira).
PER_04_L	person_letter	M.	Regirende Herzogin		img_101_R04	0	0	key_sheet_only	Duchess Johanna Elisabeth of Baden-Durlach (1680-1757; married Eberhard Ludwig 6/16 May 1697)
PER_04_N	person_number	13.	Regirende Herzogin		img_101_R04	0	0	key_sheet_only	Duchess Johanna Elisabeth of Baden-Durlach (1680-1757; married Eberhard Ludwig 6/16 May 1697)
PER_04_P1	person_pseudonym	Medea	Regirende Herzogin		img_101_R04	0	0	key_sheet_only	Duchess Johanna Elisabeth of Baden-Durlach (1680-1757; married Eberhard Ludwig 6/16 May 1697)
PER_04_P2	person_pseudonym	Melinda	Regirende Herzogin		img_101_R04	0	0	key_sheet_only	Duchess Johanna Elisabeth of Baden-Durlach (1680-1757; married Eberhard Ludwig 6/16 May 1697)
PER_05_L	person_letter	I.	Prinzessin		img_101_R05	0	0	key_sheet_only	Princess of Wuerttemberg (Eberhardine Luise, 1675-1707, or Magdalena Wilhelmine, 1677-1742)
PER_05_N	person_number	9.	Prinzessin		img_101_R05	0	0	key_sheet_only	Princess of Wuerttemberg (Eberhardine Luise, 1675-1707, or Magdalena Wilhelmine, 1677-1742)
PER_05_P1	person_pseudonym	Irene	Prinzessin		img_101_R05	0	0	key_sheet_only	Princess of Wuerttemberg (Eberhardine Luise, 1675-1707, or Magdalena Wilhelmine, 1677-1742)
PER_05_P2	person_pseudonym	Juno	Prinzessin		img_101_R05	0	0	key_sheet_only	Princess of Wuerttemberg (Eberhardine Luise, 1675-1707, or Magdalena Wilhelmine, 1677-1742)
PER_06_L	person_letter	C.	Prinz v. Anhalt.		img_101_R06	0	0	key_sheet_only	Prince of Anhalt (visiting/connected to the Stuttgart court)
PER_06_N	person_number	15.	Prinz v. Anhalt.		img_101_R06	0	0	key_sheet_only	Prince of Anhalt (visiting/connected to the Stuttgart court)
PER_06_P1	person_pseudonym	Cadmus	Prinz v. Anhalt.		img_101_R06	0	0	key_sheet_only	Prince of Anhalt (visiting/connected to the Stuttgart court)
PER_06_P2	person_pseudonym	Carion	Prinz v. Anhalt.		img_101_R06	0	0	key_sheet_only	Prince of Anhalt (visiting/connected to the Stuttgart court)
PER_07_L	person_letter	F.	dess Prinz Hoffmeister		img_101_R07	0	0	key_sheet_only	Hofmeister (tutor/steward) of the Prince of Anhalt | Bare ink: 'deß Prinz Hoffmeister'.
PER_07_N	person_number	18.	dess Prinz Hoffmeister		img_101_R07	0	0	key_sheet_only	Hofmeister (tutor/steward) of the Prince of Anhalt
PER_07_P1	person_pseudonym	Foca	dess Prinz Hoffmeister		img_101_R07	0	0	key_sheet_only	Hofmeister (tutor/steward) of the Prince of Anhalt | Bare ink: 'deß Prinz Hoffmeister'.
PER_07_P2	person_pseudonym	Florindo	dess Prinz Hoffmeister		img_101_R07	0	0	key_sheet_only	Hofmeister (tutor/steward) of the Prince of Anhalt | Bare ink: 'deß Prinz Hoffmeister'.
PER_08_L	person_letter	P.	Fraeulein v. Menzingen		img_101_R08	0	0	key_sheet_only	Friederike Auguste Freiin von Mentzingen (1677-1754; bare ink 'Menzingen'; unmarried court lady until her 1700 marriage to J. F. von Staffhorst)
PER_08_N	person_number	20.	Fraeulein v. Menzingen		img_101_R08	0	0	key_sheet_only	Friederike Auguste Freiin von Mentzingen (1677-1754; bare ink 'Menzingen'; unmarried court lady until her 1700 marriage to J. F. von Staffhorst)
PER_08_P1	person_pseudonym	Philis	Fraeulein v. Menzingen		img_101_R08	0	0	key_sheet_only	Friederike Auguste Freiin von Mentzingen (1677-1754; bare ink 'Menzingen'; unmarried court lady until her 1700 marriage to J. F. von Staffhorst)
PER_08_P2	person_pseudonym	Pelimene	Fraeulein v. Menzingen		img_101_R08	0	0	key_sheet_only	Friederike Auguste Freiin von Mentzingen (1677-1754; bare ink 'Menzingen') | Bare ink clearly shows 'Pelimene' with looped 'e' (editorial variant: Polimene).
PER_09_L	person_letter	E.	H. Andrein		img_101_R09	0	0	key_sheet_only	Court lady / Hofmeisterin(?) Andreae ('Andrein', feminine German surname suffix -in) | Initial capital matches 'H.' in 'Herzog' and 'H. 30.' at 6x zoom (not 'F.').
PER_09_N	person_number	16.	H. Andrein		img_101_R09	0	0	key_sheet_only	Court lady / Hofmeisterin(?) Andreae ('Andrein', feminine German surname suffix -in)
PER_09_P1	person_pseudonym	Eris	H. Andrein		img_101_R09	0	0	key_sheet_only	Court lady / Hofmeisterin(?) Andreae ('Andrein', feminine German surname suffix -in) | Initial capital matches 'H.' in 'Herzog' and 'H. 30.' at 6x zoom (not 'F.').
PER_09_P2	person_pseudonym	Eromena	H. Andrein		img_101_R09	0	0	key_sheet_only	Court lady / Hofmeisterin(?) Andreae ('Andrein', feminine German surname suffix -in) | Initial capital matches 'H.' in 'Herzog' and 'H. 30.' at 6x zoom (not 'F.').
PER_10_L	person_letter	B.	Oberjaegermeisterin		img_101_R10	0	0	key_sheet_only	Wife of the Wuerttemberg Oberjaegermeister (Master of the Hunt) | Bare ink: 'Oberjägermeisterin'.
PER_10_N	person_number	7.	Oberjaegermeisterin		img_101_R10	0	0	key_sheet_only	Wife of the Wuerttemberg Oberjaegermeister (Master of the Hunt)
PER_10_P1	person_pseudonym	Bellona	Oberjaegermeisterin		img_101_R10	0	0	key_sheet_only	Wife of the Wuerttemberg Oberjaegermeister (Master of the Hunt) | Bare ink: 'Oberjägermeisterin'.
PER_10_P2	person_pseudonym	Belinda	Oberjaegermeisterin		img_101_R10	0	0	key_sheet_only	Wife of the Wuerttemberg Oberjaegermeister (Master of the Hunt) | Bare ink: 'Oberjägermeisterin'.
PER_11_L	person_letter	O.	Geismarin		img_101_R11	0	0	key_sheet_only	Frau/Fraeulein von Geismar at the Wuerttemberg court
PER_11_N	person_number	3.	Geismarin		img_101_R11	0	0	key_sheet_only	Frau/Fraeulein von Geismar at the Wuerttemberg court
PER_11_P1	person_pseudonym	Orelia	Geismarin		img_101_R11	0	0	key_sheet_only	Frau/Fraeulein von Geismar at the Wuerttemberg court
PER_11_P2	person_pseudonym	Ortensia	Geismarin		img_101_R11	0	0	key_sheet_only	Frau/Fraeulein von Geismar at the Wuerttemberg court
PER_12_L	person_letter	N.	General Lieutenant		img_101_R12	0	0	key_sheet_only	Wuerttemberg / Swabian Circle Generalleutnant | Bare ink: 'General Lieütenant'.
PER_12_N	person_number	40.	General Lieutenant		img_101_R12	0	0	key_sheet_only	Wuerttemberg / Swabian Circle Generalleutnant
PER_12_P1	person_pseudonym	Ninus	General Lieutenant		img_101_R12	0	0	key_sheet_only	Wuerttemberg / Swabian Circle Generalleutnant | Bare ink: 'General Lieütenant'.
PER_12_P2	person_pseudonym	Nero	General Lieutenant		img_101_R12	0	0	key_sheet_only	Wuerttemberg / Swabian Circle Generalleutnant | Bare ink: 'General Lieütenant'.
PER_13_L	person_letter	H.	Fuerst v. Zollern		img_101_R13	0	0	key_sheet_only	Prince of Hohenzollern (Friedrich Wilhelm I of Hohenzollern-Hechingen, 1663-1735, or Meinrad II of Sigmaringen) | Bare ink: 'Furst v. Zollern'.
PER_13_N	person_number	30.	Fuerst v. Zollern		img_101_R13	0	0	key_sheet_only	Prince of Hohenzollern (Friedrich Wilhelm I of Hohenzollern-Hechingen, 1663-1735, or Meinrad II of Sigmaringen)
PER_13_P1	person_pseudonym	Hector	Fuerst v. Zollern		img_101_R13	1	0	active_worked_example	Prince of Hohenzollern (Friedrich Wilhelm I of Hohenzollern-Hechingen, 1663-1735, or Meinrad II of Sigmaringen) | Bare ink: 'Furst v. Zollern'.
PER_13_P2	person_pseudonym	Heron	Fuerst v. Zollern		img_101_R13	0	0	key_sheet_only	Prince of Hohenzollern (Friedrich Wilhelm I of Hohenzollern-Hechingen, 1663-1735, or Meinrad II of Sigmaringen) | Bare ink: 'Furst v. Zollern'.
PER_14_L	person_letter	S.	Fuerstin v. Zollern		img_101_R14	0	0	key_sheet_only	Princess of Hohenzollern (consort of the Prince of Hohenzollern)
PER_14_N	person_number	19.	Fuerstin v. Zollern		img_101_R14	0	0	key_sheet_only	Princess of Hohenzollern (consort of the Prince of Hohenzollern)
PER_14_P1	person_pseudonym	Silmene	Fuerstin v. Zollern		img_101_R14	0	0	key_sheet_only	Princess of Hohenzollern (consort of the Prince of Hohenzollern) | Bare ink shows dotted 'i' in 'Silmene' vs 'e' in 'Selinda' at 4x zoom.
PER_14_P2	person_pseudonym	Selinda	Fuerstin v. Zollern		img_101_R14	0	0	key_sheet_only	Princess of Hohenzollern (consort of the Prince of Hohenzollern)
PER_15_L	person_letter	V.	Staffort.		img_101_R15	0	0	key_sheet_only	Johann Friedrich von Staffhorst (1653-1730; Wuerttemberg tutor, Hofmarschall and Geheimrat) | Bare ink letter code is pointed 'V.' (early modern U/V) paired with Ulysses/Ursino.
PER_15_N	person_number	2.	Staffort.		img_101_R15	0	0	key_sheet_only	Johann Friedrich von Staffhorst (1653-1730; Wuerttemberg tutor, Hofmarschall and Geheimrat)
PER_15_P1	person_pseudonym	Ulysses	Staffort.		img_101_R15	0	0	key_sheet_only	Johann Friedrich von Staffhorst (1653-1730; Wuerttemberg tutor, Hofmarschall and Geheimrat) | Bare ink letter code is pointed 'V.' (early modern U/V) paired with Ulysses/Ursino.
PER_15_P2	person_pseudonym	Ursino	Staffort.		img_101_R15	0	0	key_sheet_only	Johann Friedrich von Staffhorst (1653-1730; Wuerttemberg tutor, Hofmarschall and Geheimrat) | Bare ink letter code is pointed 'V.' (early modern U/V) paired with Ulysses/Ursino.
PLC_01_P1	place_pseudonym	Tunis	Stoutgard		img_101_P01	0	0	key_sheet_only	Stuttgart (Wuerttemberg ducal capital) | Bare ink: 'Vor Stoutgard'.
PLC_01_P2	place_pseudonym	Tripoli	Stoutgard		img_101_P01	1	0	active_worked_example	Stuttgart (Wuerttemberg ducal capital) | Bare ink: 'Vor Stoutgard'.
PLC_02_P1	place_pseudonym	Memphis	Waldebug		img_101_P02	0	0	key_sheet_only	Waldenbuch (Wuerttemberg ducal hunting palace; identified in #1838) | Bare ink: 'Vor Waldebug' (final -g matching Stoutgard/Agra).
PLC_02_P2	place_pseudonym	Siam	Waldebug		img_101_P02	0	0	key_sheet_only	Waldenbuch (Wuerttemberg ducal hunting palace; identified in #1838) | Bare ink: 'Vor Waldebug' (final -g matching Stoutgard/Agra).
PLC_03_P1	place_pseudonym	Mecca	Stetten		img_101_P03	0	0	key_sheet_only	Stetten im Remstal (dower castle / Witwensitz of Dowager Duchess Magdalena Sibylla) | Bare ink: 'Vor Stetten'.
PLC_03_P2	place_pseudonym	Agra	Stetten		img_101_P03	0	0	key_sheet_only	Stetten im Remstal (dower castle / Witwensitz of Dowager Duchess Magdalena Sibylla) | Bare ink: 'Vor Stetten'.
PLC_04_P1	place_pseudonym	Goa	Winnethal		img_101_P04	0	0	key_sheet_only	Schloss Winnental (residence of Duke Friedrich Carl of Wuerttemberg-Winnental) | Bare ink: 'Vor Winnethal' | 'Goa' 'Canada.' (n crossed by descender of 'Agra' above).
PLC_04_P2	place_pseudonym	Canada	Winnethal		img_101_P04	0	0	key_sheet_only	Schloss Winnental (residence of Duke Friedrich Carl of Wuerttemberg-Winnental) | Bare ink: 'Vor Winnethal' | 'Goa' 'Canada.' (n crossed by descender of 'Agra' above).
PLC_05_P1	place_pseudonym	Roma	Durlach		img_101_P05	0	0	key_sheet_only	Durlach (capital of Baden-Durlach, home of Duchess Johanna Elisabeth) | Bare ink: 'Vor Durlach'.
PLC_05_P2	place_pseudonym	Athen	Durlach		img_101_P05	0	0	key_sheet_only	Durlach (capital of Baden-Durlach, home of Duchess Johanna Elisabeth) | Bare ink: 'Vor Durlach'.
```

</details>

<details>
<summary>Worked-example token stream (scan 100, lines 21 &amp; 30–31) — byte-identical <code>tokens.tsv</code> (10 tokens: 6 enciphered [3 AMORE words = 18/18 letters exact, 1 numeral, 1 person, 1 place] + 4 cleartext)</summary>

```tsv
token_id	example_id	scan_line	raw_ink_token	token_kind	raw_mechanical_decode	plaintext_line_parallel	editorial_reading	match_status	notes
EX1_01	example_1	img_100_L21	xoku	amore_word	gnad	gnad	Gnad	exact	Demonstrated step-by-step on lines 13-21: g->x, n->o, a->k, d->u.
EX2_01	example_2	img_100_L30	der	cleartext	der	der	der	clear	Unenciphered German article.
EX2_02	example_2	img_100_L30	Hector	person_code	Fuerst v. Zollern	Fuerst v. Zollern	Fürst v. Zollern	exact	Person row 13 on img_101 (H. / 30. / Hector. / Heron.).
EX2_03	example_2	img_100_L30	wird	cleartext	wird	wird	wird	clear	Unenciphered German auxiliary verb.
EX2_04	example_2	img_100_L30	in	cleartext	in	in	in	clear	Unenciphered German preposition.
EX2_05	example_2	img_100_L30	p.	numeral_code	3.	3.	3.	exact	Numeral table on img_100 line 25 (3. -> p.).
EX2_06	example_2	img_100_L30	ckxqo	amore_word	tagen	Tagen	Tagen	exact	AMORE reciprocal substitution: c->t, k->a, x->g, q->e, o->n (5/5 exact).
EX2_07	example_2	img_100_L30	von	cleartext	von	von	von	clear	Unenciphered German preposition.
EX2_08	example_2	img_100_L30	Tripoli	place_code	Stoutgard	Stoutgard	Stuttgart	exact	Place row 1 on img_101 (Vor Stoutgard | Tunis. Tripoli.).
EX2_09	example_2	img_100_L31	fqxpqzbqo	amore_word	wegreisen	weg gehen	wegreisen	exact_synonym	Unread in #737 and #2329; first solved by minimumnz in #1838 and confirmed on bare ink here. 9/9 exact AMORE decode: f->w, q->e, x->g, p->r, q->e, z->i, b->s (Kurrent b), q->e, o->n = 'wegreisen' (synonym of plaintext line's 'weg gehen').
```

</details>

---

## Reproduction

Inspect `hstad_d_4_nr_376--4_000.jpg` through `_101.jpg` at [Arcinsys Hessen](https://digitalisate-he.arcinsys.de/hstad/d_4/376--4/): check `000` (wrapper naming *Elis. Dorothea*), `011` right (`Lisbonna d. 5 May 1704`), `021` right–`027` (Schröder's Oct 1698 Württemberg letters), `040` rotated 180° (plain 1687 German Kurrent of Elisabeth Dorothea), `100` right (German instructions, `AMORE` table, numerals, and both worked examples including `fqxpqzbqo` = `wegreisen`), and `101` left (15-person and 5-place tables). Run `python -B verify_cat1637.py` (stdlib-only, strictly read-only, runs standalone in an empty temp directory or in-place) to verify the involutory `AMORE` bijection, exact forward/backward decoding of all worked-example tokens, programmatic attestation counts (`13 = 4 >= 2x + 9 singletons`, `94` key-sheet-only), genealogical date bounds, and exact byte-for-byte parity with `key.tsv`, `tokens.tsv`, and the inline TSV blocks above.

---

*Prepared by Vincent Johansson, assisted by Google Gemini (via Google Antigravity).*
