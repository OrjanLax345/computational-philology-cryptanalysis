# Vetting reconciliation & complete key-sheet reading: Catalogue #1637 (HStA Darmstadt, D 4 Nr. 376/4) — Key sheet only (May 1697–December 1698), zero standalone ciphertext in bundle, 2 Nov vetting reconciled, and unread worked-example word solved (`fqxpqzbqo` = `wegreisen`)

*Note on prior work and reservation: `deansyme` (issue #2329, 14–15 Dec 2026; active reservation through 29 Dec 2026) first identified scans `100`–`101` as a key sheet (`AMORE` reciprocal alphabet, numeral table, 15 people, 5 places) and reported no ciphertext in scans `000`–`099`, leaving the last word of the second worked example unread at reduced resolution and leaving the 2 Nov 2026 vetting's report of ~25 symbol-script leaves unreconciled. This full-resolution audit of all **102 scans** (`000`–`101`) resolves every open item in `catalogue.json`.*

## Summary

Full-resolution visual inspection of **all 102 digitized scans** (`hstad_d_4_nr_376--4_000.jpg` through `_101.jpg`, 3500 × 2681 px, microfilm frames `0151`–`0252`, zero counter stalls, zero duplicates) of **Hessisches Staatsarchiv Darmstadt, D 4 Nr. 376/4** ([Archivportal-D](https://www.archivportal-d.de/item/2I3LIWQ7W7F4EXHIEHZ4ZIL6SFUKHWBR); [Arcinsys Hessen record `v2627846`](https://arcinsys.hessen.de/arcinsys/detailAction.action?detailid=v2627846)) settles all three open questions recorded in `catalogue.json`:

1. **Reconciliation of the 2 Nov 2026 vetting ("~25 symbol-script leaves", scan `040`) vs. issue #2329 ("no ciphertext"):** Both the contradiction and its cause are now completely explained. Scans `000`–`099` contain **zero** standalone ciphertext in the `AMORE` cipher, **zero** occurrences of any person or place pseudonym from scan `101`, and **zero** other enciphered passages. The leaves that the 2 Nov 2026 vetting took for *"a continuous symbol script"* (specifically citing scan `040`) are **32 scans** (`010`, `011` left, `039`–`059` left, `067`–`069`, `080`–`081`, `085`–`088` left) of autograph **plain German Kurrent** letters from Dorothea Charlotte's mother-in-law, **Landgravine Elisabeth Dorothea of Hesse-Darmstadt** (explicitly named on the archival wrapper `000`: *"zumeist von der Schwiegermutter Elis. Dorothea"*). Because the microfilmer oriented the bottom French address panel upright (`A Son Altesse Madame la Princesse Dorothe Carlotte Margrave de Brandenburg A Onoltzbach`), the tall, angular Kurrent letter body on the upper half of each unfolded bifolium appears **inverted 180°** on ~20 scans. Rotating scan `040` by 180° immediately yields ordinary 1687 German Kurrent (*"Darmstatt den 21. Aprill. 1687 / Durchläuchtige Fürstin, Hochgeehrte Frau Mutter Princessin Base und Tochter / Ew. L. güte hat mich mercklich getröstet ..."* and *"Darmstatt den 3. Januario 1687 / Ew. L. liebstes briefgen vom 26. Xber ..."*).
2. **Complete verbatim transcription of the contemporary key sheet (scans `100`–`101`) and first reading of the previously unread last word of Worked Example 2:** Scans `100` (right) and `101` (left) form a single two-page German key sheet for the ducal court of **Württemberg** containing:
   - A **24-letter reciprocal involutory `AMORE` alphabet** (`12` bijective pairs: `A m o r e b c d f g h i` ↔ `k l n p q s t u w x y z`; `j`/`i` and `v`/`u`/`w` merged, `h` written in German Kurrent).
   - An **11-entry numeral cipher** (`1`–`10`, `20` → `f. b. p. l. n. o s. q. m. fx. bx.`, with `x` encoding the zero digit `0`).
   - A **15-person nomenclator** (`15` single-letter codes + `15` numeric codes + `32` classical/pastoral pseudonyms = `62` atomic person code tokens) and a **5-place nomenclator** (`10` geographic pseudonyms), totaling **`107`** atomic key-table entries (`24` directed letter mappings + `11` numerals + `62` person codes + `10` place codes).
   - **Worked Example 1 (`100`, lines 13–21):** Plaintext `Gnad` → ciphertext **`xoku`** → mechanical decode **`gnad`** (`4/4` exact).
   - **Worked Example 2 (`100`, lines 26–31):** Plaintext line *"der Fürst v. Zollern wird in 3. Tagen von Stoutgard weg gehen."* → ciphertext line *"der **Hector** wird in **p.** **ckxqo** von **Tripoli** **fqxpqzbqo**."*
     - `Hector` → `Fürst v. Zollern` (person row 13); `p.` → `3.` (numeral table); `ckxqo` → **`tagen`** (`5/5` exact); `Tripoli` → `Stoutgard` (place row 1);
     - **`fqxpqzbqo`** *(left unread in #2329 at reduced resolution)* → **`wegreisen`** (`9/9` exact via `AMORE`: `f→w, q→e, x→g, p→r, q→e, z→i, b→s [Kurrent b], q→e, o→n`). When enciphering the example two lines below, the scribe substituted the exact German synonym *wegreisen* ("depart / travel away") for *weg gehen* in the plaintext line.
   - **Clean attestation split (`107` full key-sheet entries vs. active entries):**
     - **Active entries attested `>= 1×` in standalone letters (`000`–`099`):** **`0`** (zero standalone ciphertext in `D 4 Nr. 376/4`).
     - **Active entries attested `>= 1×` in the two worked examples (`100`):** **`13` active entries = `4` attested `>= 2×` (`q→e` 4×, `x→g` 3×, `o→n` 3×, `k→a` 2×) + `9` singletons (`1×`: `u→d`, `c→t`, `f→w`, `p→r`, `z→i`, `b→s`, `p.→3.`, `Hector→Fürst v. Zollern`, `Tripoli→Stoutgard`)**, covering `6` unmodified enciphered tokens (`3` whole AMORE words [`18/18` letters exact] + `1` numeral + `1` person + `1` place).
     - **Key-sheet-only entries (`0×` in any ciphertext in `D 4 Nr. 376/4`):** **`94`** entries (`14` directed AMORE mappings + `10` numerals + `61` person codes + `9` place codes).
3. **Genealogical dating of the key sheet (`May 1697 – December 1698`) and archival date verification (`1685–1704`):**
   - **Terminus post quem (`6/16 May 1697`):** The person table simultaneously lists **`Regirende Herzogin`** (Johanna Elisabeth of Baden-Durlach, 1680–1757, married Duke Eberhard Ludwig of Württemberg on 6/16 May 1697) and **`Verwittibte Herzogin`** (Dowager Duchess Magdalena Sibylla of Hesse-Darmstadt, 1652–1712, resident at **`Stetten`** im Remstal, sister-in-law of Dorothea Charlotte), alongside **`Durlach`** among the 5 coded places.
   - **Terminus ante quem (`20 December 1698`):** The table includes **`Herzog F. Carl.`** (Duke Friedrich Carl of Württemberg-Winnental, resident at **`Winnethal`**), who died on 20 December 1698. Independently corroborated by **`Fräulein v. Mentzingen`** (Friederike Auguste Freiin von Mentzingen, 1677–1754, unmarried court lady until her 1700 marriage to **`Staffort`** = Johann Friedrich von Staffhorst, 1653–1730) and the absence of a Hereditary Prince (*Erbprinz* Friedrich Ludwig was born 14 December 1698).
   - **Bundle date extent:** Although the modern archival wrapper (`000`) is labeled `1685/99`, scan `011` right holds a clear German/French letter of Landgrave Heinrich of Hesse-Darmstadt dated **`Lisbonna d. 5 May 1704`** (signed `HL`), confirming the Arcinsys bundle date range **`1685–1704`**.

---

## Recommended `catalogue.json` Updates

- **Reclassify as key sheet only (recommend `counted: false`):** No standalone ciphertext letter exists in `D 4 Nr. 376/4` (`0` cipher tokens across scans `000`–`099`); only the contemporary key sheet (`100`–`101`) with its two inline worked examples (`6` enciphered tokens) is present. Any actual correspondence enciphered with this Württemberg key would reside in another archival bundle (e.g., HStA Darmstadt or HStA Stuttgart correspondence of Dowager Duchess Magdalena Sibylla of Württemberg).
- **Close the open vetting contradiction:** Record that the ~25 leaves noted on 2 Nov 2026 (`040` etc.) are 32 scans of plain German Kurrent by Landgravine Elisabeth Dorothea of Hesse-Darmstadt photographed partly 180° inverted, reconciling the 2 Nov 2026 vetting with `deansyme`'s #2329 report.
- **Update key date and details:** Set the key sheet's genealogically verified date to **`May 1697 – December 1698`**, record the full solution of Worked Example 2 (`fqxpqzbqo` = `wegreisen`), and correct the 2 Nov vetting's `Derrira` reading to bare-ink **`Denira`** (with `Pelimene`, `H. Andrein`, `Silmene`, `V. 2.`, `Waldebuch`, and `Canada` verified at 4×–6× zoom).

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
PER_03_L	person_letter	D.	Verwittibte Herzogin		img_101_R03	0	0	key_sheet_only	Dowager Duchess Magdalena Sibylla of Wuerttemberg, nee Hesse-Darmstadt (1652-1712; sister-in-law of Dorothea Charlotte) | Bare ink clearly reads 'Denira' with i-dot (correcting prior 'Derrira' reading).
PER_03_N	person_number	10.	Verwittibte Herzogin		img_101_R03	0	0	key_sheet_only	Dowager Duchess Magdalena Sibylla of Wuerttemberg, nee Hesse-Darmstadt (1652-1712; sister-in-law of Dorothea Charlotte)
PER_03_P1	person_pseudonym	Diana	Verwittibte Herzogin		img_101_R03	0	0	key_sheet_only	Dowager Duchess Magdalena Sibylla of Wuerttemberg, nee Hesse-Darmstadt (1652-1712; sister-in-law of Dorothea Charlotte) | Bare ink clearly reads 'Denira' with i-dot (correcting prior 'Derrira' reading).
PER_03_P2	person_pseudonym	Denira	Verwittibte Herzogin		img_101_R03	0	0	key_sheet_only	Dowager Duchess Magdalena Sibylla of Wuerttemberg, nee Hesse-Darmstadt (1652-1712; sister-in-law of Dorothea Charlotte) | Bare ink clearly reads 'Denira' with i-dot (correcting prior 'Derrira' reading).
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
PER_08_L	person_letter	P.	Fraeulein v. Mentzingen		img_101_R08	0	0	key_sheet_only	Friederike Auguste Freiin von Mentzingen (1677-1754; unmarried court lady until her 1700 marriage to J. F. von Staffhorst) | Bare ink clearly shows 'Pelimene' with looped 'e' (editorial variant: Polimene).
PER_08_N	person_number	20.	Fraeulein v. Mentzingen		img_101_R08	0	0	key_sheet_only	Friederike Auguste Freiin von Mentzingen (1677-1754; unmarried court lady until her 1700 marriage to J. F. von Staffhorst)
PER_08_P1	person_pseudonym	Philis	Fraeulein v. Mentzingen		img_101_R08	0	0	key_sheet_only	Friederike Auguste Freiin von Mentzingen (1677-1754; unmarried court lady until her 1700 marriage to J. F. von Staffhorst) | Bare ink clearly shows 'Pelimene' with looped 'e' (editorial variant: Polimene).
PER_08_P2	person_pseudonym	Pelimene	Fraeulein v. Mentzingen		img_101_R08	0	0	key_sheet_only	Friederike Auguste Freiin von Mentzingen (1677-1754; unmarried court lady until her 1700 marriage to J. F. von Staffhorst) | Bare ink clearly shows 'Pelimene' with looped 'e' (editorial variant: Polimene).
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
PER_14_L	person_letter	S.	Fuerstin v. Zollern		img_101_R14	0	0	key_sheet_only	Princess of Hohenzollern (consort of the Prince of Hohenzollern) | Bare ink shows dotted 'i' in 'Silmene' vs 'e' in 'Selinda' at 4x zoom.
PER_14_N	person_number	19.	Fuerstin v. Zollern		img_101_R14	0	0	key_sheet_only	Princess of Hohenzollern (consort of the Prince of Hohenzollern)
PER_14_P1	person_pseudonym	Silmene	Fuerstin v. Zollern		img_101_R14	0	0	key_sheet_only	Princess of Hohenzollern (consort of the Prince of Hohenzollern) | Bare ink shows dotted 'i' in 'Silmene' vs 'e' in 'Selinda' at 4x zoom.
PER_14_P2	person_pseudonym	Selinda	Fuerstin v. Zollern		img_101_R14	0	0	key_sheet_only	Princess of Hohenzollern (consort of the Prince of Hohenzollern) | Bare ink shows dotted 'i' in 'Silmene' vs 'e' in 'Selinda' at 4x zoom.
PER_15_L	person_letter	V.	Staffort.		img_101_R15	0	0	key_sheet_only	Johann Friedrich von Staffhorst (1653-1730; Wuerttemberg tutor, Hofmarschall and Geheimrat) | Bare ink letter code is pointed 'V.' (early modern U/V) paired with Ulysses/Ursino.
PER_15_N	person_number	2.	Staffort.		img_101_R15	0	0	key_sheet_only	Johann Friedrich von Staffhorst (1653-1730; Wuerttemberg tutor, Hofmarschall and Geheimrat)
PER_15_P1	person_pseudonym	Ulysses	Staffort.		img_101_R15	0	0	key_sheet_only	Johann Friedrich von Staffhorst (1653-1730; Wuerttemberg tutor, Hofmarschall and Geheimrat) | Bare ink letter code is pointed 'V.' (early modern U/V) paired with Ulysses/Ursino.
PER_15_P2	person_pseudonym	Ursino	Staffort.		img_101_R15	0	0	key_sheet_only	Johann Friedrich von Staffhorst (1653-1730; Wuerttemberg tutor, Hofmarschall and Geheimrat) | Bare ink letter code is pointed 'V.' (early modern U/V) paired with Ulysses/Ursino.
PLC_01_P1	place_pseudonym	Tunis	Stoutgard		img_101_P01	0	0	key_sheet_only	Stuttgart (Wuerttemberg ducal capital) | Bare ink: 'Vor Stoutgard'.
PLC_01_P2	place_pseudonym	Tripoli	Stoutgard		img_101_P01	1	0	active_worked_example	Stuttgart (Wuerttemberg ducal capital) | Bare ink: 'Vor Stoutgard'.
PLC_02_P1	place_pseudonym	Memphis	Waldebuch		img_101_P02	0	0	key_sheet_only	Waldenbuch (Wuerttemberg ducal hunting palace) | Bare ink: 'Vor Waldebuch' (Kurrent -ch).
PLC_02_P2	place_pseudonym	Siam	Waldebuch		img_101_P02	0	0	key_sheet_only	Waldenbuch (Wuerttemberg ducal hunting palace) | Bare ink: 'Vor Waldebuch' (Kurrent -ch).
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
EX2_09	example_2	img_100_L31	fqxpqzbqo	amore_word	wegreisen	weg gehen	wegreisen	exact_synonym	Previously unread in #2329 at reduced res. 9/9 exact AMORE decode: f->w, q->e, x->g, p->r, q->e, z->i, b->s (Kurrent b), q->e, o->n = 'wegreisen' (synonym of plaintext line's 'weg gehen').
```

</details>

---

## Reproduction

Inspect `hstad_d_4_nr_376--4_000.jpg` through `_101.jpg` at [Arcinsys Hessen](https://digitalisate-he.arcinsys.de/hstad/d_4/376--4/): check `000` (wrapper naming *Elis. Dorothea*), `011` right (`Lisbonna d. 5 May 1704`), `021` right–`027` (Schröder's Oct 1698 Württemberg letters), `040` rotated 180° (plain 1687 German Kurrent of Elisabeth Dorothea), `100` right (German instructions, `AMORE` table, numerals, and both worked examples including `fqxpqzbqo` = `wegreisen`), and `101` left (15-person and 5-place tables). Run `python -B verify_cat1637.py` (stdlib-only, strictly read-only, runs standalone in an empty temp directory or in-place) to verify the involutory `AMORE` bijection, exact forward/backward decoding of all worked-example tokens, programmatic attestation counts (`13 = 4 >= 2x + 9 singletons`, `94` key-sheet-only), genealogical date bounds, and exact byte-for-byte parity with `key.tsv`, `tokens.tsv`, and the inline TSV blocks above.

---

*Prepared by Vincent Johansson, assisted by Google Gemini (via Google Antigravity).*
