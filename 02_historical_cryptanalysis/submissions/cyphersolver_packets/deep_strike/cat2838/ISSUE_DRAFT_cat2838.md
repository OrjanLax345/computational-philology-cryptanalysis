# Catalogue #2838: Full Bare-Ink Edition, Boxed-Lacuna Recovery (`bon nom`), Provenance Corrections & Complete Key Table for Marshal de Matignon's Memoir (`BnF fr. 15567, f. 24r–v`, 15 January 1584)

- **Catalogue entry:** `#2838` (`cls: A`, currently `open`) — `BnF, Manuscrits, Français 15567, f. 24r–v` (Gallica `ark:/12148/btv1b90639282`, IIIF views `f29`–`f30`).
- **Upfront archival disclosure:** 6× native-resolution inspection of `f. 24r` establishes that the 10-line clear French paragraph on the lower half of the leaf is **a contemporary 1584 *mise en clair* decipherment of the 12-line cipher block above it**, **not** a separate clear closing paragraph as `catalogue.json` `#2838` recorded. Accordingly, this submission is framed strictly as a **catalogue-correction + full bare-ink cipher/decipherment edition + boxed-lacuna recovery (`bon nom`) + complete `Matignon's Cipher-1` key reconstruction** supporting the undeciphered 70-line sibling dispatch `#2840` (`BnF fr. 15568, ff. 151r–152r`).
- **Prior cryptanalytic work credited:** **Satoshi Tomokiyo**, *"French Ciphers during the Reigns of Charles IX and Henry III"* (Cryptiana, `https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1`, table `henryiii_Matignon1.png`), first reconstructed `Matignon's Cipher-1` from `BnF fr. 15567 ff. 24, 54` without printing a transcription or reading of `f. 24r`.
- **Key catalogue & provenance corrections:**
  - **Sender:** **Marshal Jacques II de Goyon de Matignon** (Lieutenant-General in Guyenne), endorsed `Memoire en Chiffre de Mr de Matignon` on `f. 24v` and already identified in Omont & Auvray (1898, vol. I, p. 82: *"Dépêches chiffrées orig. de Matignon (fol. 24)"*), not `"unknown writer"`.
  - **Recipient:** **French Royal Court (Henry III / Villeroy)**, **not** Pomponne de Bellièvre — the memoir names Bellièvre in the third person as Matignon's colleague on the ground in Bordeaux (*"à Mr de Bellièvre et moy"*, L10–L11; corroborated by `f. 30r`, 20 Jan 1584, reporting Bellièvre left Bordeaux ~16 Jan 1584).
  - **Exact receipt date (`f. 24v`):** **`R[ecu]e le xve Janvier 1584` = 15 January 1584** (not `"Jan-Mar 1584"`), verified stroke-for-stroke against the same chancery clerk's `xve Janvier 1584` on `f. 28v` (view `f34` left leaf, conjugate address leaf of `f. 25r` internally dated `le xve de Janvier 1584`; `f. 25v` on view `f31` is blank), corroborated by `f. 29v` (view `f36` left leaf, Joyeuse endorsement `du xve Janvier / Re le xxiie 1584`) and chronological binding between `f. 23` (14 Jan) and `f. 25` (15 Jan).
  - **Proper names & extent:** **12 cipher lines** (`500` tokens, not 10 lines); **`la Marque`** (cipher L3 `mar-que`, NOT *"Mayenne"*); **`regiment d'Oraison`**; **`chasteau du Ha`** (Bordeaux); **`Jollet`** = **Pierre de Malras, baron d'Yolet** (envoy of Henry of Navarre; clear L8 reads `a semé`, not *"a faim"*).
- **1584 boxed lacuna recovered:** On clear line 6, the contemporary decipherer drew a blank rectangle after `qui ayent bonne [        ]`. The cipher (`L7–L8`: `tri sat sl / 3d sp 8`) reads **`bon nom`** (*"a good name/reputation"*) — showing why the 1584 clerk stalled (he read `n / n` across the line break as feminine `bonn[e]`, leaving an opaque `om` before `VOUS`).
- **Verified mechanical counts (`f. 24r`, 12 cipher lines, 500 bare-ink tokens):**
  - **Active key table (`key.tsv`):** **`68` active symbols = `45` attested `>= 2×` + `23` singletons (`1×`)**, **`0` zero-occurrence entries**.
  - **Strict unmodified received whole words & character denominator:** **`121/126` (`96.0%`)** exact unmodified received whole words (`128` raw space-split tokens when `2×` `du le roy` is split on spaces), excluding `3` single-character bare-ink clerk slips (`danes` L7, `prouinmes` L7, `bellieurc` L11) and `2` nomenclator `du [le] roy` article overlaps (`L6`, `L10`), with **`0` unresolved words**. On the `554` raw decoded characters (excluding spaces; `557` including the `3` internal spaces of `ROY="le roy"`), **`547/554` (`98.7%`)** are strictly unmodified received characters excluding both the `3` clerk-slip chars and the `4` intrusive `le`+`le` overlap chars from `2×` `du [le] roy` — or **`551/554` (`99.5%`)** excluding only the `3` bare-ink clerk-slip chars (`547/550 = 99.5%` on the 550-char target excluding the `4` overlap chars).
- **Attribution & license:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — scoped MIT License (original transcription, key table, verifier, and commentary; BnF scans excluded).

---

## Matignon's Cipher-1 Refinements & New Recoveries (Shared Notation with `#2840`)

1. **`w3` (`≋`, triple wavy line) = `par` (`3/3` confirmed, NOT a null):** Tomokiyo listed `≋` under `nulls`, but on `f. 24r` it decodes deterministically to `par` in `par ce` (L6), `par ceste` (L9), and `party` (L12), and is absent from the all-null last line of `f. 54r`.
2. **Newly resolved nomenclator & letter codes:** `VOUS` (`2×`, L5/L8) = `uous`; `NOUS` (`ooo`, `1×`, L10) = `nous`; `MR` (`□`, `1×`, L10) = `Mr`; `AVEC` (`∫o`, `1×`, L8) = `auec`; `VOSTRE` (`12`, `1×`, L8) = `uostre`; `QUI` (`4×`, L3/L4/L6/L11) + `o_q` (`1×` faded, L6) + `gam` (`1×`, L7) = `qui`; `qu_arc` (`1×`, L2) = `qu`; `g3` (`4×`) & `g` (`1×`) = `z`; `e2` (`2×`, L6) & `e9` (`1×`, L11) = `e`.
3. **Digraph refinements & null verification:** `rho` (`5×`) & `lp` (`2×`) = `ll`; `sh` (`2×`) = `ss`; `ff` (`1×`, L7 `prouinces`) confirmed as `u`/`v`; `Y` (`5×`, incl. L11 `feust`) confirmed as `f`. Nine nulls (`C`, `pl_o_pl`, `arr`, `dc`, `q_null`, `ls`, `hh_null`, `Ao`, `M`) are independently confirmed verbatim on the all-null closing line of `BnF fr. 15567 f. 54r` (view `f60`), alongside Tomokiyo's `ex` (`!`, L5).

---

## Readings (Raw Unedited Output Strictly Separated from Cleaned French & Translation)

### Raw Unedited Mechanical Decode (Zero Repairs, Word-Segmented)

```text
il court ici ung bruit dont beaucoup de gens de bien se sont scandalisez qui est que le roy ueult faire bailler le regiment doraison a la marque les ocasions quilz men ont dict sont quil est preuenu de faire uolleries et dauoir uoullu faire surprendre le chasteau du ha ie uous en ai bien uoullu auertir par ce quil importe a le seruice du le roy et quil ne fault emploier danes ses prouinmes que gens qui aient bon nom uous en userez auec uostre prudence acoustumee iollet pasant par ceste uille a seme beaucoup de meschans bruictz contre lhonneur du le roy que lon nous a raportez a Mr de bellieurc et moy si ien eusse este aduerti premier quil feust party ie leusse fait arester
```

*(3 bare-ink clerk slips kept verbatim above: L7 `danes` for `dans`, L7 `prouinmes` for `prouinces`, L11 `bellieurc` for `bellieure`; 2 nomenclator `du [le] roy` article overlaps on L6 & L10 from `du` + `ROY="le roy"`.)*

### Cleaned 16th-Century French Reading

> Il court ici ung bruit dont beaucoup de gens de bien se sont scandalisez, qui est que le Roy veult faire bailler le regiment d'Oraison a la Marque. Les occasions qu'ilz m'en ont dict sont qu'il est prevenu de faire volleries et d'avoir voullu faire surprendre le chasteau du Ha. Je vous en ai bien voullu avertir, par ce qu'il importe a le service du Roy et qu'il ne fault emploier dans ces provinces que gens qui aient bon nom. Vous en userez avec vostre prudence acoustumee. Jollet, pasant par ceste ville, a seme beaucoup de meschans bruictz contre l'honneur du Roy, que l'on nous a raportez a Mr de Bellieure et moy; si j'en eusse este adverti premier qu'il feust party, je l'eusse fait arester.

### English Translation

> A rumor is circulating here at which many honest people are scandalized, namely that the King wishes to have the regiment of Oraison given to La Marque. The reasons they have given me for this [scandal] are that he is accused of committing robberies and of having tried to have the Château du Hâ taken by surprise. I have wished to warn you of this, because it matters to the King's service and because in these provinces one must employ only men who have a good name [reputation]. You will act upon this with your customary prudence. Jollet [Pierre de Malras, baron d'Yolet], passing through this city [Bordeaux], has spread many wicked rumors against the King's honor, which have been reported to M. de Bellièvre and myself; had I been informed of it before he departed, I would have had him arrested.

### Contemporary 1584 Decipherment (`f. 24r` Lower 10 Lines, Diplomatic Bare-Ink) & `f. 24v` Endorsement

```text
[f. 24r lower 10 lines — contemporary 1584 decipherment, diplomatic bare-ink]
C01: Il c[ou]rt icy ung bruit don beaucoup de gens de bien se sont
C02: scandalisez. qui est q[ue] le Roy veult f[air]e bailler le regiment dorayson
C03: a la Marque  Les occasions q[ui]lz men ont dit sont q[ui]l est prevenu, de
C04: f[air]e les volleries et davoir voullu f[air]e surprendre le chasteau du Ha, Je
C05: vo[u]s en ay bien voulu advertir, p[ar] ce q[ui]l importe a le service du Roy et q[ui]l
C06: ne fault employer [dassez -> interlinear: en ces] provinces q[ue] gens qui ayent bonne [        ]
C07: vo[u]s en userez avecq v[ost]re prudence accoustumee, Jollet passant p[ar] ceste
C08: ville a semé, beaucoup de meschans bruitz [con]tre lhonneur du Roy q[ue] lon no[us]
C09: a raporté a Mr de bellieure et moy Si jen eusse esté adverti premier
C10: q[ui]l feust p[ar]ti je leusse fait arrester

[f. 24v endorsement — view f30]
Memoire en / Chiffre de Mr / de Matignon / R[ecu]e le xve Janvier / 1584
```

*(Diplomatic bare-ink convention above: manuscript abbreviations expanded in `[brackets]`, Tironian `9` expanded as `[con]`, original lack of apostrophes preserved verbatim as `dorayson`, `davoir`, `dassez`, `lhonneur`, `jen`, `leusse`, `q[ui]l`; apostrophe-supplied editorial rendering appears only in the Cleaned 16th-Century French Reading above.)*

---

## Verified Historical & Bibliographic Citations

- **Henri Omont & Lucien Auvray**, *Catalogue général des manuscrits français. Ancien Saint-Germain français*, vol. I (`Nos 15370–17058`, Paris: Ernest Leroux, 1898), **pp. 81–82**, entry `XXVIII (15567)` (`Saint-Germain, Harlay 329^7`; p. 82: *"Dépêches chiffrées orig. de Matignon (fol. 24)"*).
- **Gustave Baguenault de Puchesse** (ed.), *Lettres de Catherine de Médicis*, **t. VIII (1582–1585)** (Paris: Imprimerie Nationale, 1901), **p. 163** (24 Dec 1583 to Matignon, fn. 1 identifying **Pierre de Malras, baron d'Yolet**) and **pp. 164–165** (26 Dec 1583 to Bellièvre, spelling **`Iollet`** and citing *Lettres missives de Henri IV*, **t. I**, **p. 606**).
- **BnF, Manuscrits, Français 15567** (`ark:/12148/btv1b90639282`): `f. 24r–v` (views `f29`–`f30`, target); `f. 25r`, `f. 28v` (views `f30`, `f34`, Pont-Saint-Esprit letter and conjugate address leaf `f. 28v` with same-clerk `xve Janvier 1584` numeral control; `f. 25v` on view `f31` is blank); `f. 29v`, `f. 30r` (view `f36`, left leaf `f. 29v` Joyeuse endorsement `du xve Janvier / Re le xxiie 1584` + right leaf `f. 30r` Ferrand from Agen 20 Jan 1584 confirming Bellièvre in Bordeaux until ~16 Jan 1584); `f. 54r` (view `f60`, Matignon Cipher-1 all-null closing line).
- **Satoshi Tomokiyo**, *"French Ciphers during the Reigns of Charles IX and Henry III"*, Cryptiana (`https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1`).

---

<details>
<summary>Inline <code>key.tsv</code> (byte-identical, 68 active entries, 0 zero-occurrence)</summary>

```tsv
symbol	value	category	tomokiyo_ref	provenance	confidence	raw_count	repaired_count	shape_notes
4h	a	letter	a-r1 (hooked 4 / Jupiter)	tomokiyo_confirmed	confirmed	25	25	Hooked-top 4 (Jupiter-like)
car	a	letter	a-r2 (^)	tomokiyo_confirmed	confirmed	8	8	Caret / inverted V
4d	a	letter	a-r5 (double-barred 4h)	tomokiyo_confirmed	confirmed	1	1	Double-barred Jupiter 4 (L6 a le)
9	b	letter	b-r1 (9)	tomokiyo_confirmed	confirmed	5	5	Tall descender 9
tri	b	letter	b-r2 (triangle)	tomokiyo_confirmed	confirmed	4	4	Triangle (Delta)
c	c	letter	c-r1 (angular c)	tomokiyo_confirmed	confirmed	17	17	Angular lowercase c
dia	d	letter	d-r1 (diamond)	tomokiyo_confirmed	confirmed	14	14	Diamond / lozenge
T	d	letter	d-r2 (T)	tomokiyo_confirmed	confirmed	3	3	Capital T
E	e	letter	e-r1 (epsilon)	tomokiyo_confirmed	confirmed	66	67	Greek epsilon
5	e	letter	e-r2 (small 5/s)	tomokiyo_confirmed	confirmed	15	14	Small curved 5/s squiggle
e2	e	letter	unlisted (2-shaped e)	newly_resolved_f24r	confirmed	2	2	Cursive 2-shaped e (L6 a le, ne)
e9	e	letter	unlisted (looped-top e)	newly_resolved_f24r	probable	1	1	Closed-top curved e (L11 este)
Y	f	letter	f-r1 (forked Y)	tomokiyo_confirmed	confirmed	5	5	Forked Y with curled left arm (incl. L11 feust)
el	f	letter	f-r2 (lunate E)	tomokiyo_confirmed	confirmed	1	1	Rounded lunate E (L6 fault)
4	g	letter	g-r1 (plain 4)	tomokiyo_confirmed	confirmed	4	4	Plain angular 4
pl	h	letter	h-r1 (+)	tomokiyo_confirmed	confirmed	4	4	Cross / plus sign
y	i	letter	i-r1 (cursive y)	tomokiyo_confirmed	confirmed	2	2	Cursive y (i/y: L1 il, L7 emploier)
7	i	letter	i-r2 (7)	tomokiyo_confirmed	confirmed	30	30	Digit 7 (i/j)
iT	i	letter	i-r3 (inverted T)	tomokiyo_confirmed	confirmed	3	3	Inverted T (i/j: L1 ici, L4 uolleries, L8 iollet)
Z	i	letter	i-r4 (Z)	tomokiyo_confirmed	confirmed	1	1	Z-shaped i (L2 qui)
w	l	letter	l-r1 (omega)	tomokiyo_confirmed	confirmed	7	7	Omega / rounded w
hh	l	letter	l-r2 (# / tt)	tomokiyo_confirmed	confirmed	11	11	Compact double-cross / tt
rho	ll	digraph	l-r4 (rho-loop, listed as l)	tomokiyo_refined_ll	confirmed	5	5	Tall looped rho-like sign (double-l: uolleries, uoullu x2, iollet, uille)
lp	ll	digraph	l-r5 (int+, listed as l)	tomokiyo_refined_ll	confirmed	2	2	Crossed integral sign (double-l: bailler, bellieure)
I	m	letter	m-r1 (serif I)	tomokiyo_confirmed	confirmed	2	1	Serif capital I (L3 marque; +1x slip for c in L7 prouinces)
8	m	letter	m-r2 (8)	tomokiyo_confirmed	confirmed	10	10	Digit 8
3d	n	letter	n-r1 (three dots)	tomokiyo_confirmed	confirmed	27	27	Three-dot triangle
sl	n	letter	n-r2 (slashed H / //)	tomokiyo_confirmed	confirmed	5	5	Slanted slashed oval / double-bar (gens, bien, dan[e]s, bon, lhonneur)
sat	o	letter	o-r1 (Saturn/h3)	tomokiyo_confirmed	confirmed	25	25	Hooked Saturn-like o
sp	o	letter	o-r2 (spiral G)	tomokiyo_confirmed	confirmed	2	2	Spiral G-like o (L3 doraison, L8 nom)
6	p	letter	p-r1/r2 (6 / hooked 6)	tomokiyo_confirmed	confirmed	11	11	Digit 6 with curved/hooked top (all 11x on f. 24r read p)
f	r	letter	r-r1 (f)	tomokiyo_confirmed	confirmed	26	26	Crossed cursive f
inf	r	letter	r-r2 (infinity loop)	tomokiyo_confirmed	confirmed	8	8	Sideways infinity/figure-8 loop with upper curl
oo	s	letter	s-r1 (o-o)	tomokiyo_confirmed	confirmed	26	26	Two linked small circles
Om	s	letter	s-r2 (capital Omega)	tomokiyo_confirmed	confirmed	6	6	Capital Greek Omega
sh	ss	digraph	s-r5 (capped cross, listed as s)	tomokiyo_refined_ss	confirmed	2	2	Capped cross/ankh sign (double-s: L11 eusse, L12 leusse)
W	t	letter	t-r1 (box W)	tomokiyo_confirmed	confirmed	22	22	Three-pronged boxed W / Sha
N	t	letter	t-r2 (arched N / ||)	tomokiyo_confirmed	confirmed	9	9	Double-stemmed arched N
mu	t	letter	t-r3 (underlined m)	tomokiyo_confirmed	confirmed	1	1	Underlined cursive m (L1 court)
X	u	letter	u-r1 (hourglass X)	tomokiyo_confirmed	confirmed	17	17	Hourglass / crossed X (u/v)
w2	u	letter	u-r2 (double wave)	tomokiyo_confirmed	confirmed	21	21	Double horizontal wave (u/v)
3	u	letter	u-r3 (3)	tomokiyo_confirmed	confirmed	1	1	Digit 3 (L1 bruit)
ff	u	letter	u-r5 (double-f / H)	tomokiyo_confirmed	confirmed	1	1	Double vertical crossed stroke (u/v: L7 prouinces)
a	y	letter	y-r1 (lowercase a)	tomokiyo_confirmed	confirmed	2	2	Lowercase a (L11 moy, L12 party)
g	z	letter	c-r2/u-r4 (circled g, uncertain)	newly_resolved_f24r	confirmed	1	1	Curved-tail lowercase g without trailing 3 (L2 scandalisez)
g3	z	letter	unlisted (g+3 ligature)	newly_resolved_f24r	confirmed	4	4	g with attached 3-tail (quilz, userez, bruictz, raportez)
w3	par	nomenclator	nulls-r1 (triple wave, mislisted)	tomokiyo_reclassified	confirmed	3	3	Triple wavy line: 3/3 = par (L6 par ce, L9 par ceste, L12 party); not a null
ROY	le roy	nomenclator	le roy (barred oval)	tomokiyo_confirmed	confirmed	3	3	Horizontally barred oval (L2 que le roy; L6 & L10 du [le] roy)
QUE	que	nomenclator	que-r1 (crossed curly g)	tomokiyo_confirmed	confirmed	4	4	Curly g with horizontal bar (L2/L7/L10 que, L3 marque)
QUI	qui	nomenclator	unlisted (B/3-curl)	newly_resolved_f24r	confirmed	4	4	Curled B/3-loop sign (4x: L3 quilz, L4/L6/L11 quil)
o_q	qui	nomenclator	unlisted (abbreviated/faded o)	newly_resolved_f24r	probable	1	1	Small faded oval before hh in L6 par ce [qui]l importe (abbreviated QUI)
qu_arc	qu	nomenclator	unlisted (tall sweeping C-hook)	newly_resolved_f24r	probable	1	1	Tall sweeping left-curving hook before Z in L2 qui
gam	qui	nomenclator	q-r1 (gamma/q loop)	tomokiyo_refined_qui	confirmed	1	1	Looped q with vertical descender standing alone for qui (L7 gens | qui | aient)
VOUS	uous	nomenclator	unlisted (tall curvy g/f-loop)	newly_resolved_f24r	confirmed	2	2	Tall sinuous g/f-loop (2x: L5 ie uous en ai, L8 nom uous en userez)
NOUS	nous	nomenclator	unlisted (triple linked circle)	newly_resolved_f24r	confirmed	1	1	Three linked small circles between bars (L10 que lon | nous | a)
MR	Mr	nomenclator	unlisted (square box)	newly_resolved_f24r	confirmed	1	1	Open square box (L10 a Mr de bellieure)
AVEC	auec	nomenclator	unlisted (tall integral + o loop)	newly_resolved_f24r	confirmed	1	1	Tall integral stroke with right o-loop (L8 userez | auec uostre prudence)
VOSTRE	uostre	nomenclator	unlisted (digits 12)	newly_resolved_f24r	confirmed	1	1	Two-digit code 12 (L8 auec uostre prudence)
C	[NULL]	null	unlisted (bold capital C)	confirmed_null_f54r	confirmed	2	2	Large capital C opener/filler (L1 start, L6 end; on f. 54r null line)
pl_o_pl	[NULL]	null	unlisted (+o+)	confirmed_null_f54r	confirmed	1	1	Compound +o+ null (L1 start; verbatim on f. 54r null line)
arr	[NULL]	null	unlisted (feathered arrow >>)	confirmed_null_f54r	confirmed	1	1	Feathered right-pointing arrow (L1 start; on f. 54r null line)
dc	[NULL]	null	a-r3? (large diagonal double-cross)	confirmed_null_f54r	confirmed	2	2	Large bold double-barred cross (L1 after il, L7 start; on f. 54r null line)
q_null	[NULL]	null	unlisted (q-null before ls)	confirmed_null_f54r	confirmed	1	1	Looped q-null paired with ls (L1 after il; paired on f. 54r null line)
ls	[NULL]	null	p-r3 (tall hooked integral)	confirmed_null_f54r	confirmed	1	1	Tall hooked integral paired with q_null (L1 after il; on f. 54r null line)
ex	[NULL]	null	nulls-r2 (!)	tomokiyo_confirmed	confirmed	1	1	Exclamation-mark null (L5 end)
hh_null	[NULL]	null	unlisted (large bold #)	confirmed_null_f54r	confirmed	1	1	Large wide bold # (L10 before du roy; 1st sign of f. 54r null line)
Ao	[NULL]	null	unlisted (Ao)	confirmed_null_f54r	confirmed	1	1	Digraph Ao (L12 end; twice on f. 54r null line)
M	[NULL]	null	unlisted (capital M)	confirmed_null_f54r	confirmed	1	1	Capital M (L12 end; twice on f. 54r null line)
```

</details>

<details>
<summary>Inline <code>tokens.tsv</code> (byte-identical, 500 bare-ink tokens across 12 lines)</summary>

```tsv
token_id	folio	line	line_pos	bar_after	raw_ink	raw_decode	repaired_symbol	editorial_decode	category	confidence	slip_type	slip_note
1	24r	1	1	0	C	[NULL]	C	[NULL]	null	confirmed		
2	24r	1	2	1	pl_o_pl	[NULL]	pl_o_pl	[NULL]	null	confirmed		
3	24r	1	3	1	arr	[NULL]	arr	[NULL]	null	confirmed		
4	24r	1	4	0	y	i	y	i	letter	confirmed		
5	24r	1	5	0	w	l	w	l	letter	confirmed		
6	24r	1	6	0	dc	[NULL]	dc	[NULL]	null	confirmed		
7	24r	1	7	0	q_null	[NULL]	q_null	[NULL]	null	confirmed		
8	24r	1	8	0	ls	[NULL]	ls	[NULL]	null	confirmed		
9	24r	1	9	0	c	c	c	c	letter	confirmed		
10	24r	1	10	0	sat	o	sat	o	letter	confirmed		
11	24r	1	11	0	X	u	X	u	letter	confirmed		
12	24r	1	12	0	f	r	f	r	letter	confirmed		
13	24r	1	13	0	mu	t	mu	t	letter	confirmed		
14	24r	1	14	0	7	i	7	i	letter	confirmed		
15	24r	1	15	0	c	c	c	c	letter	confirmed		
16	24r	1	16	0	iT	i	iT	i	letter	confirmed		
17	24r	1	17	0	w2	u	w2	u	letter	confirmed		
18	24r	1	18	0	3d	n	3d	n	letter	confirmed		
19	24r	1	19	1	4	g	4	g	letter	confirmed		
20	24r	1	20	0	9	b	9	b	letter	confirmed		
21	24r	1	21	0	inf	r	inf	r	letter	confirmed		
22	24r	1	22	0	3	u	3	u	letter	confirmed		
23	24r	1	23	0	7	i	7	i	letter	confirmed		
24	24r	1	24	1	N	t	N	t	letter	confirmed		
25	24r	1	25	0	dia	d	dia	d	letter	confirmed		
26	24r	1	26	0	sat	o	sat	o	letter	confirmed		
27	24r	1	27	0	3d	n	3d	n	letter	confirmed		
28	24r	1	28	1	W	t	W	t	letter	confirmed		
29	24r	1	29	0	tri	b	tri	b	letter	confirmed		
30	24r	1	30	0	E	e	E	e	letter	confirmed		
31	24r	1	31	0	4h	a	4h	a	letter	confirmed		
32	24r	1	32	0	w2	u	w2	u	letter	confirmed		
33	24r	1	33	0	c	c	c	c	letter	confirmed		
34	24r	1	34	0	sat	o	sat	o	letter	confirmed		
35	24r	1	35	0	X	u	X	u	letter	confirmed		
36	24r	1	36	0	6	p	6	p	letter	confirmed		
37	24r	1	37	0	T	d	T	d	letter	confirmed		
38	24r	1	38	0	E	e	E	e	letter	confirmed		
39	24r	1	39	0	4	g	4	g	letter	confirmed		
40	24r	1	40	0	5	e	5	e	letter	confirmed		
41	24r	1	41	0	sl	n	sl	n	letter	confirmed		
42	24r	1	42	1	oo	s	oo	s	letter	confirmed		
43	24r	1	43	0	T	d	T	d	letter	confirmed		
44	24r	1	44	0	E	e	E	e	letter	confirmed		
45	24r	1	45	0	tri	b	tri	b	letter	confirmed		
46	24r	1	46	0	7	i	7	i	letter	confirmed		
47	24r	2	1	0	E	e	E	e	letter	confirmed		
48	24r	2	2	0	sl	n	sl	n	letter	confirmed		
49	24r	2	3	0	oo	s	oo	s	letter	confirmed		
50	24r	2	4	1	5	e	5	e	letter	confirmed		
51	24r	2	5	0	Om	s	Om	s	letter	confirmed		
52	24r	2	6	0	sat	o	sat	o	letter	confirmed		
53	24r	2	7	0	3d	n	3d	n	letter	confirmed		
54	24r	2	8	1	W	t	W	t	letter	confirmed		
55	24r	2	9	0	oo	s	oo	s	letter	confirmed		
56	24r	2	10	0	c	c	c	c	letter	confirmed		
57	24r	2	11	0	4h	a	4h	a	letter	confirmed		
58	24r	2	12	0	3d	n	3d	n	letter	confirmed		
59	24r	2	13	0	dia	d	dia	d	letter	confirmed		
60	24r	2	14	0	4h	a	4h	a	letter	confirmed		
61	24r	2	15	0	hh	l	hh	l	letter	confirmed		
62	24r	2	16	0	7	i	7	i	letter	confirmed		
63	24r	2	17	0	oo	s	oo	s	letter	confirmed		
64	24r	2	18	0	5	e	5	e	letter	confirmed		
65	24r	2	19	0	g	z	g	z	letter	confirmed		
66	24r	2	20	0	qu_arc	qu	qu_arc	qu	nomenclator	probable		
67	24r	2	21	0	Z	i	Z	i	letter	confirmed		
68	24r	2	22	0	E	e	E	e	letter	confirmed		
69	24r	2	23	0	oo	s	oo	s	letter	confirmed		
70	24r	2	24	0	N	t	N	t	letter	confirmed		
71	24r	2	25	0	QUE	que	QUE	que	nomenclator	confirmed		
72	24r	2	26	0	ROY	le roy	ROY	le roy	nomenclator	confirmed		
73	24r	2	27	0	w2	u	w2	u	letter	confirmed		
74	24r	2	28	0	E	e	E	e	letter	confirmed		
75	24r	2	29	0	X	u	X	u	letter	confirmed		
76	24r	2	30	0	w	l	w	l	letter	confirmed		
77	24r	2	31	1	W	t	W	t	letter	confirmed		
78	24r	2	32	0	Y	f	Y	f	letter	confirmed		
79	24r	2	33	0	4h	a	4h	a	letter	confirmed		
80	24r	2	34	0	7	i	7	i	letter	confirmed		
81	24r	2	35	0	f	r	f	r	letter	confirmed		
82	24r	2	36	1	E	e	E	e	letter	confirmed		
83	24r	2	37	0	9	b	9	b	letter	confirmed		
84	24r	2	38	0	car	a	car	a	letter	confirmed		
85	24r	2	39	0	7	i	7	i	letter	confirmed		
86	24r	2	40	0	lp	ll	lp	ll	digraph	confirmed		
87	24r	2	41	0	E	e	E	e	letter	confirmed		
88	24r	2	42	1	f	r	f	r	letter	confirmed		
89	24r	2	43	0	w	l	w	l	letter	confirmed		
90	24r	2	44	1	E	e	E	e	letter	confirmed		
91	24r	2	45	0	f	r	f	r	letter	confirmed		
92	24r	2	46	0	E	e	E	e	letter	confirmed		
93	24r	2	47	0	4	g	4	g	letter	confirmed		
94	24r	3	1	0	7	i	7	i	letter	confirmed		
95	24r	3	2	0	8	m	8	m	letter	confirmed		
96	24r	3	3	0	E	e	E	e	letter	confirmed		
97	24r	3	4	0	3d	n	3d	n	letter	confirmed		
98	24r	3	5	1	N	t	N	t	letter	confirmed		
99	24r	3	6	0	dia	d	dia	d	letter	confirmed		
100	24r	3	7	0	sp	o	sp	o	letter	confirmed		
101	24r	3	8	0	inf	r	inf	r	letter	confirmed		
102	24r	3	9	0	car	a	car	a	letter	confirmed		
103	24r	3	10	0	7	i	7	i	letter	confirmed		
104	24r	3	11	0	oo	s	oo	s	letter	confirmed		
105	24r	3	12	0	sat	o	sat	o	letter	confirmed		
106	24r	3	13	1	3d	n	3d	n	letter	confirmed		
107	24r	3	14	1	4h	a	4h	a	letter	confirmed		
108	24r	3	15	0	w	l	w	l	letter	confirmed		
109	24r	3	16	0	4h	a	4h	a	letter	confirmed		
110	24r	3	17	0	I	m	I	m	letter	confirmed		
111	24r	3	18	0	car	a	car	a	letter	confirmed		
112	24r	3	19	0	f	r	f	r	letter	confirmed		
113	24r	3	20	1	QUE	que	QUE	que	nomenclator	confirmed		
114	24r	3	21	0	w	l	w	l	letter	confirmed		
115	24r	3	22	0	E	e	E	e	letter	confirmed		
116	24r	3	23	0	oo	s	oo	s	letter	confirmed		
117	24r	3	24	0	sat	o	sat	o	letter	confirmed		
118	24r	3	25	0	c	c	c	c	letter	confirmed		
119	24r	3	26	0	4h	a	4h	a	letter	confirmed		
120	24r	3	27	0	oo	s	oo	s	letter	confirmed		
121	24r	3	28	0	7	i	7	i	letter	confirmed		
122	24r	3	29	0	sat	o	sat	o	letter	confirmed		
123	24r	3	30	0	3d	n	3d	n	letter	confirmed		
124	24r	3	31	1	oo	s	oo	s	letter	confirmed		
125	24r	3	32	0	QUI	qui	QUI	qui	nomenclator	confirmed		
126	24r	3	33	0	hh	l	hh	l	letter	confirmed		
127	24r	3	34	1	g3	z	g3	z	letter	confirmed		
128	24r	3	35	0	8	m	8	m	letter	confirmed		
129	24r	3	36	0	E	e	E	e	letter	confirmed		
130	24r	3	37	0	3d	n	3d	n	letter	confirmed		
131	24r	3	38	0	sat	o	sat	o	letter	confirmed		
132	24r	3	39	0	3d	n	3d	n	letter	confirmed		
133	24r	3	40	1	W	t	W	t	letter	confirmed		
134	24r	3	41	0	dia	d	dia	d	letter	confirmed		
135	24r	3	42	0	7	i	7	i	letter	confirmed		
136	24r	3	43	0	c	c	c	c	letter	confirmed		
137	24r	3	44	0	W	t	W	t	letter	confirmed		
138	24r	4	1	0	oo	s	oo	s	letter	confirmed		
139	24r	4	2	0	sat	o	sat	o	letter	confirmed		
140	24r	4	3	0	3d	n	3d	n	letter	confirmed		
141	24r	4	4	0	N	t	N	t	letter	confirmed		
142	24r	4	5	0	QUI	qui	QUI	qui	nomenclator	confirmed		
143	24r	4	6	1	hh	l	hh	l	letter	confirmed		
144	24r	4	7	0	E	e	E	e	letter	confirmed		
145	24r	4	8	0	Om	s	Om	s	letter	confirmed		
146	24r	4	9	1	W	t	W	t	letter	confirmed		
147	24r	4	10	0	6	p	6	p	letter	confirmed		
148	24r	4	11	0	f	r	f	r	letter	confirmed		
149	24r	4	12	0	E	e	E	e	letter	confirmed		
150	24r	4	13	0	w2	u	w2	u	letter	confirmed		
151	24r	4	14	0	E	e	E	e	letter	confirmed		
152	24r	4	15	0	3d	n	3d	n	letter	confirmed		
153	24r	4	16	1	X	u	X	u	letter	confirmed		
154	24r	4	17	0	dia	d	dia	d	letter	confirmed		
155	24r	4	18	0	E	e	E	e	letter	confirmed		
156	24r	4	19	0	Y	f	Y	f	letter	confirmed		
157	24r	4	20	0	4h	a	4h	a	letter	confirmed		
158	24r	4	21	0	7	i	7	i	letter	confirmed		
159	24r	4	22	0	f	r	f	r	letter	confirmed		
160	24r	4	23	1	E	e	E	e	letter	confirmed		
161	24r	4	24	0	X	u	X	u	letter	confirmed		
162	24r	4	25	0	sat	o	sat	o	letter	confirmed		
163	24r	4	26	0	rho	ll	rho	ll	digraph	confirmed		
164	24r	4	27	0	E	e	E	e	letter	confirmed		
165	24r	4	28	0	f	r	f	r	letter	confirmed		
166	24r	4	29	0	iT	i	iT	i	letter	confirmed		
167	24r	4	30	0	5	e	5	e	letter	confirmed		
168	24r	4	31	1	Om	s	Om	s	letter	confirmed		
169	24r	4	32	0	E	e	E	e	letter	confirmed		
170	24r	4	33	1	W	t	W	t	letter	confirmed		
171	24r	4	34	0	T	d	T	d	letter	confirmed		
172	24r	4	35	0	4h	a	4h	a	letter	confirmed		
173	24r	4	36	0	w2	u	w2	u	letter	confirmed		
174	24r	4	37	0	sat	o	sat	o	letter	confirmed		
175	24r	4	38	0	7	i	7	i	letter	confirmed		
176	24r	4	39	1	f	r	f	r	letter	confirmed		
177	24r	4	40	0	X	u	X	u	letter	confirmed		
178	24r	4	41	0	sat	o	sat	o	letter	confirmed		
179	24r	4	42	0	w2	u	w2	u	letter	confirmed		
180	24r	4	43	0	rho	ll	rho	ll	digraph	confirmed		
181	24r	5	1	1	X	u	X	u	letter	confirmed		
182	24r	5	2	0	Y	f	Y	f	letter	confirmed		
183	24r	5	3	0	4h	a	4h	a	letter	confirmed		
184	24r	5	4	0	7	i	7	i	letter	confirmed		
185	24r	5	5	0	inf	r	inf	r	letter	confirmed		
186	24r	5	6	1	E	e	E	e	letter	confirmed		
187	24r	5	7	0	oo	s	oo	s	letter	confirmed		
188	24r	5	8	0	X	u	X	u	letter	confirmed		
189	24r	5	9	0	f	r	f	r	letter	confirmed		
190	24r	5	10	0	6	p	6	p	letter	confirmed		
191	24r	5	11	0	f	r	f	r	letter	confirmed		
192	24r	5	12	0	E	e	E	e	letter	confirmed		
193	24r	5	13	0	3d	n	3d	n	letter	confirmed		
194	24r	5	14	0	dia	d	dia	d	letter	confirmed		
195	24r	5	15	0	inf	r	inf	r	letter	confirmed		
196	24r	5	16	1	E	e	E	e	letter	confirmed		
197	24r	5	17	0	hh	l	hh	l	letter	confirmed		
198	24r	5	18	1	5	e	5	e	letter	confirmed		
199	24r	5	19	0	c	c	c	c	letter	confirmed		
200	24r	5	20	0	pl	h	pl	h	letter	confirmed		
201	24r	5	21	0	car	a	car	a	letter	confirmed		
202	24r	5	22	0	oo	s	oo	s	letter	confirmed		
203	24r	5	23	0	N	t	N	t	letter	confirmed		
204	24r	5	24	0	5	e	5	e	letter	confirmed		
205	24r	5	25	0	4h	a	4h	a	letter	confirmed		
206	24r	5	26	1	w2	u	w2	u	letter	confirmed		
207	24r	5	27	0	dia	d	dia	d	letter	confirmed		
208	24r	5	28	1	w2	u	w2	u	letter	confirmed		
209	24r	5	29	0	pl	h	pl	h	letter	confirmed		
210	24r	5	30	0	car	a	car	a	letter	confirmed		
211	24r	5	31	0	7	i	7	i	letter	confirmed		
212	24r	5	32	0	E	e	E	e	letter	confirmed		
213	24r	5	33	0	VOUS	uous	VOUS	uous	nomenclator	confirmed		
214	24r	5	34	0	E	e	E	e	letter	confirmed		
215	24r	5	35	0	3d	n	3d	n	letter	confirmed		
216	24r	5	36	0	4h	a	4h	a	letter	confirmed		
217	24r	5	37	0	7	i	7	i	letter	confirmed		
218	24r	5	38	0	9	b	9	b	letter	confirmed		
219	24r	5	39	0	7	i	7	i	letter	confirmed		
220	24r	5	40	0	E	e	E	e	letter	confirmed		
221	24r	5	41	1	3d	n	3d	n	letter	confirmed		
222	24r	5	42	0	X	u	X	u	letter	confirmed		
223	24r	5	43	0	sat	o	sat	o	letter	confirmed		
224	24r	5	44	0	w2	u	w2	u	letter	confirmed		
225	24r	5	45	0	rho	ll	rho	ll	digraph	confirmed		
226	24r	5	46	0	X	u	X	u	letter	confirmed		
227	24r	5	47	0	ex	[NULL]	ex	[NULL]	null	confirmed		
228	24r	6	1	0	car	a	car	a	letter	confirmed		
229	24r	6	2	0	w2	u	w2	u	letter	confirmed		
230	24r	6	3	0	E	e	E	e	letter	confirmed		
231	24r	6	4	0	inf	r	inf	r	letter	confirmed		
232	24r	6	5	0	W	t	W	t	letter	confirmed		
233	24r	6	6	0	7	i	7	i	letter	confirmed		
234	24r	6	7	1	f	r	f	r	letter	confirmed		
235	24r	6	8	0	w3	par	w3	par	nomenclator	confirmed		
236	24r	6	9	0	c	c	c	c	letter	confirmed		
237	24r	6	10	1	E	e	E	e	letter	confirmed		
238	24r	6	11	0	o_q	qui	o_q	qui	nomenclator	probable		
239	24r	6	12	1	hh	l	hh	l	letter	confirmed		
240	24r	6	13	0	7	i	7	i	letter	confirmed		
241	24r	6	14	0	8	m	8	m	letter	confirmed		
242	24r	6	15	0	6	p	6	p	letter	confirmed		
243	24r	6	16	0	sat	o	sat	o	letter	confirmed		
244	24r	6	17	0	f	r	f	r	letter	confirmed		
245	24r	6	18	0	N	t	N	t	letter	confirmed		
246	24r	6	19	1	5	e	5	e	letter	confirmed		
247	24r	6	20	0	4d	a	4d	a	letter	confirmed		
248	24r	6	21	0	w	l	w	l	letter	confirmed		
249	24r	6	22	0	e2	e	e2	e	letter	confirmed		
250	24r	6	23	0	Om	s	Om	s	letter	confirmed		
251	24r	6	24	0	5	e	5	e	letter	confirmed		
252	24r	6	25	0	inf	r	inf	r	letter	confirmed		
253	24r	6	26	0	w2	u	w2	u	letter	confirmed		
254	24r	6	27	0	7	i	7	i	letter	confirmed		
255	24r	6	28	0	c	c	c	c	letter	confirmed		
256	24r	6	29	0	E	e	E	e	letter	confirmed		
257	24r	6	30	0	dia	d	dia	d	letter	confirmed		
258	24r	6	31	0	w2	u	w2	u	letter	confirmed		
259	24r	6	32	1	ROY	le roy	ROY	le roy	nomenclator	confirmed		
260	24r	6	33	0	E	e	E	e	letter	confirmed		
261	24r	6	34	0	W	t	W	t	letter	confirmed		
262	24r	6	35	0	QUI	qui	QUI	qui	nomenclator	confirmed		
263	24r	6	36	0	hh	l	hh	l	letter	confirmed		
264	24r	6	37	0	3d	n	3d	n	letter	confirmed		
265	24r	6	38	1	e2	e	e2	e	letter	confirmed		
266	24r	6	39	0	el	f	el	f	letter	confirmed		
267	24r	6	40	0	4h	a	4h	a	letter	confirmed		
268	24r	6	41	0	X	u	X	u	letter	confirmed		
269	24r	6	42	0	w	l	w	l	letter	confirmed		
270	24r	6	43	0	N	t	N	t	letter	confirmed		
271	24r	6	44	0	C	[NULL]	C	[NULL]	null	confirmed		
272	24r	7	1	0	dc	[NULL]	dc	[NULL]	null	confirmed		
273	24r	7	2	0	E	e	E	e	letter	confirmed		
274	24r	7	3	0	8	m	8	m	letter	confirmed		
275	24r	7	4	0	6	p	6	p	letter	confirmed		
276	24r	7	5	0	hh	l	hh	l	letter	confirmed		
277	24r	7	6	0	sat	o	sat	o	letter	confirmed		
278	24r	7	7	0	y	i	y	i	letter	confirmed		
279	24r	7	8	0	E	e	E	e	letter	confirmed		
280	24r	7	9	0	f	r	f	r	letter	confirmed		
281	24r	7	10	0	dia	d	dia	d	letter	confirmed		
282	24r	7	11	0	4h	a	4h	a	letter	confirmed		
283	24r	7	12	0	sl	n	sl	n	letter	confirmed		
284	24r	7	13	0	5	e	[DEL]	[DEL]	letter	confirmed	intrusive_letter	Extra 5=e after blotted sl=n in dan[e]s (= dans); contemporary decipherer first misread dassez then crossed out for en ces
285	24r	7	14	0	Om	s	Om	s	letter	confirmed		
286	24r	7	15	0	oo	s	oo	s	letter	confirmed		
287	24r	7	16	0	5	e	5	e	letter	confirmed		
288	24r	7	17	1	Om	s	Om	s	letter	confirmed		
289	24r	7	18	0	6	p	6	p	letter	confirmed		
290	24r	7	19	0	f	r	f	r	letter	confirmed		
291	24r	7	20	0	sat	o	sat	o	letter	confirmed		
292	24r	7	21	0	ff	u	ff	u	letter	confirmed		
293	24r	7	22	0	7	i	7	i	letter	confirmed		
294	24r	7	23	0	3d	n	3d	n	letter	confirmed		
295	24r	7	24	0	I	m	c	c	letter	confirmed	glyph_substitution	Bare ink shows upright serif I=m for c in prouin[m]es (= prouinces); interlinear gloss reads prouinces
296	24r	7	25	0	E	e	E	e	letter	confirmed		
297	24r	7	26	0	oo	s	oo	s	letter	confirmed		
298	24r	7	27	1	QUE	que	QUE	que	nomenclator	confirmed		
299	24r	7	28	0	4	g	4	g	letter	confirmed		
300	24r	7	29	0	E	e	E	e	letter	confirmed		
301	24r	7	30	0	3d	n	3d	n	letter	confirmed		
302	24r	7	31	1	oo	s	oo	s	letter	confirmed		
303	24r	7	32	1	gam	qui	gam	qui	nomenclator	confirmed		
304	24r	7	33	0	4h	a	4h	a	letter	confirmed		
305	24r	7	34	0	7	i	7	i	letter	confirmed		
306	24r	7	35	0	E	e	E	e	letter	confirmed		
307	24r	7	36	0	3d	n	3d	n	letter	confirmed		
308	24r	7	37	1	W	t	W	t	letter	confirmed		
309	24r	7	38	0	tri	b	tri	b	letter	confirmed		
310	24r	7	39	0	sat	o	sat	o	letter	confirmed		
311	24r	7	40	0	sl	n	sl	n	letter	confirmed		
312	24r	8	1	0	3d	n	3d	n	letter	confirmed		
313	24r	8	2	0	sp	o	sp	o	letter	confirmed		
314	24r	8	3	0	8	m	8	m	letter	confirmed		
315	24r	8	4	0	VOUS	uous	VOUS	uous	nomenclator	confirmed		
316	24r	8	5	0	E	e	E	e	letter	confirmed		
317	24r	8	6	0	3d	n	3d	n	letter	confirmed		
318	24r	8	7	0	X	u	X	u	letter	confirmed		
319	24r	8	8	0	oo	s	oo	s	letter	confirmed		
320	24r	8	9	0	5	e	5	e	letter	confirmed		
321	24r	8	10	0	f	r	f	r	letter	confirmed		
322	24r	8	11	0	E	e	E	e	letter	confirmed		
323	24r	8	12	1	g3	z	g3	z	letter	confirmed		
324	24r	8	13	0	AVEC	auec	AVEC	auec	nomenclator	confirmed		
325	24r	8	14	0	VOSTRE	uostre	VOSTRE	uostre	nomenclator	confirmed		
326	24r	8	15	0	6	p	6	p	letter	confirmed		
327	24r	8	16	0	f	r	f	r	letter	confirmed		
328	24r	8	17	0	X	u	X	u	letter	confirmed		
329	24r	8	18	0	dia	d	dia	d	letter	confirmed		
330	24r	8	19	0	E	e	E	e	letter	confirmed		
331	24r	8	20	0	3d	n	3d	n	letter	confirmed		
332	24r	8	21	0	c	c	c	c	letter	confirmed		
333	24r	8	22	1	E	e	E	e	letter	confirmed		
334	24r	8	23	0	4h	a	4h	a	letter	confirmed		
335	24r	8	24	0	c	c	c	c	letter	confirmed		
336	24r	8	25	0	sat	o	sat	o	letter	confirmed		
337	24r	8	26	0	w2	u	w2	u	letter	confirmed		
338	24r	8	27	0	oo	s	oo	s	letter	confirmed		
339	24r	8	28	0	W	t	W	t	letter	confirmed		
340	24r	8	29	0	X	u	X	u	letter	confirmed		
341	24r	8	30	0	8	m	8	m	letter	confirmed		
342	24r	8	31	0	E	e	E	e	letter	confirmed		
343	24r	8	32	1	5	e	5	e	letter	confirmed		
344	24r	8	33	0	iT	i	iT	i	letter	confirmed		
345	24r	8	34	0	sat	o	sat	o	letter	confirmed		
346	24r	8	35	0	rho	ll	rho	ll	digraph	confirmed		
347	24r	8	36	0	E	e	E	e	letter	confirmed		
348	24r	8	37	1	W	t	W	t	letter	confirmed		
349	24r	8	38	0	6	p	6	p	letter	confirmed		
350	24r	8	39	0	4h	a	4h	a	letter	confirmed		
351	24r	8	40	0	oo	s	oo	s	letter	confirmed		
352	24r	8	41	0	car	a	car	a	letter	confirmed		
353	24r	8	42	0	3d	n	3d	n	letter	confirmed		
354	24r	8	43	0	W	t	W	t	letter	confirmed		
355	24r	9	1	0	w3	par	w3	par	nomenclator	confirmed		
356	24r	9	2	0	c	c	c	c	letter	confirmed		
357	24r	9	3	0	E	e	E	e	letter	confirmed		
358	24r	9	4	0	oo	s	oo	s	letter	confirmed		
359	24r	9	5	0	W	t	W	t	letter	confirmed		
360	24r	9	6	1	E	e	E	e	letter	confirmed		
361	24r	9	7	0	X	u	X	u	letter	confirmed		
362	24r	9	8	0	7	i	7	i	letter	confirmed		
363	24r	9	9	0	rho	ll	rho	ll	digraph	confirmed		
364	24r	9	10	0	E	e	E	e	letter	confirmed		
365	24r	9	11	0	4h	a	4h	a	letter	confirmed		
366	24r	9	12	0	oo	s	oo	s	letter	confirmed		
367	24r	9	13	0	5	e	5	e	letter	confirmed		
368	24r	9	14	0	8	m	8	m	letter	confirmed		
369	24r	9	15	0	E	e	E	e	letter	confirmed		
370	24r	9	16	0	tri	b	tri	b	letter	confirmed		
371	24r	9	17	0	E	e	E	e	letter	confirmed		
372	24r	9	18	0	4h	a	4h	a	letter	confirmed		
373	24r	9	19	0	w2	u	w2	u	letter	confirmed		
374	24r	9	20	0	c	c	c	c	letter	confirmed		
375	24r	9	21	0	sat	o	sat	o	letter	confirmed		
376	24r	9	22	0	X	u	X	u	letter	confirmed		
377	24r	9	23	0	6	p	6	p	letter	confirmed		
378	24r	9	24	0	dia	d	dia	d	letter	confirmed		
379	24r	9	25	0	E	e	E	e	letter	confirmed		
380	24r	9	26	0	8	m	8	m	letter	confirmed		
381	24r	9	27	0	E	e	E	e	letter	confirmed		
382	24r	9	28	0	oo	s	oo	s	letter	confirmed		
383	24r	9	29	0	c	c	c	c	letter	confirmed		
384	24r	9	30	0	pl	h	pl	h	letter	confirmed		
385	24r	9	31	0	4h	a	4h	a	letter	confirmed		
386	24r	9	32	0	3d	n	3d	n	letter	confirmed		
387	24r	9	33	0	oo	s	oo	s	letter	confirmed		
388	24r	9	34	0	9	b	9	b	letter	confirmed		
389	24r	9	35	0	f	r	f	r	letter	confirmed		
390	24r	9	36	0	X	u	X	u	letter	confirmed		
391	24r	9	37	0	7	i	7	i	letter	confirmed		
392	24r	9	38	0	c	c	c	c	letter	confirmed		
393	24r	9	39	0	N	t	N	t	letter	confirmed		
394	24r	9	40	0	g3	z	g3	z	letter	confirmed		
395	24r	10	1	0	c	c	c	c	letter	confirmed		
396	24r	10	2	0	sat	o	sat	o	letter	confirmed		
397	24r	10	3	0	3d	n	3d	n	letter	confirmed		
398	24r	10	4	0	W	t	W	t	letter	confirmed		
399	24r	10	5	0	f	r	f	r	letter	confirmed		
400	24r	10	6	1	E	e	E	e	letter	confirmed		
401	24r	10	7	0	hh	l	hh	l	letter	confirmed		
402	24r	10	8	0	pl	h	pl	h	letter	confirmed		
403	24r	10	9	0	sat	o	sat	o	letter	confirmed		
404	24r	10	10	0	sl	n	sl	n	letter	confirmed		
405	24r	10	11	0	3d	n	3d	n	letter	confirmed		
406	24r	10	12	0	E	e	E	e	letter	confirmed		
407	24r	10	13	0	w2	u	w2	u	letter	confirmed		
408	24r	10	14	1	f	r	f	r	letter	confirmed		
409	24r	10	15	0	hh_null	[NULL]	hh_null	[NULL]	null	confirmed		
410	24r	10	16	0	dia	d	dia	d	letter	confirmed		
411	24r	10	17	0	w2	u	w2	u	letter	confirmed		
412	24r	10	18	1	ROY	le roy	ROY	le roy	nomenclator	confirmed		
413	24r	10	19	0	QUE	que	QUE	que	nomenclator	confirmed		
414	24r	10	20	0	hh	l	hh	l	letter	confirmed		
415	24r	10	21	0	sat	o	sat	o	letter	confirmed		
416	24r	10	22	1	3d	n	3d	n	letter	confirmed		
417	24r	10	23	1	NOUS	nous	NOUS	nous	nomenclator	confirmed		
418	24r	10	24	1	car	a	car	a	letter	confirmed		
419	24r	10	25	0	f	r	f	r	letter	confirmed		
420	24r	10	26	0	4h	a	4h	a	letter	confirmed		
421	24r	10	27	0	6	p	6	p	letter	confirmed		
422	24r	10	28	0	sat	o	sat	o	letter	confirmed		
423	24r	10	29	0	f	r	f	r	letter	confirmed		
424	24r	10	30	0	W	t	W	t	letter	confirmed		
425	24r	10	31	0	E	e	E	e	letter	confirmed		
426	24r	10	32	1	g3	z	g3	z	letter	confirmed		
427	24r	10	33	0	4h	a	4h	a	letter	confirmed		
428	24r	10	34	1	MR	Mr	MR	Mr	nomenclator	confirmed		
429	24r	10	35	0	dia	d	dia	d	letter	confirmed		
430	24r	10	36	0	E	e	E	e	letter	confirmed		
431	24r	10	37	0	9	b	9	b	letter	confirmed		
432	24r	10	38	0	E	e	E	e	letter	confirmed		
433	24r	10	39	0	lp	ll	lp	ll	digraph	confirmed		
434	24r	10	40	0	7	i	7	i	letter	confirmed		
435	24r	10	41	0	E	e	E	e	letter	confirmed		
436	24r	10	42	0	w2	u	w2	u	letter	confirmed		
437	24r	11	1	0	inf	r	inf	r	letter	confirmed		
438	24r	11	2	1	c	c	E	e	letter	confirmed	glyph_substitution	Bare ink shows angular c for E=e at final letter of bellieur[c] (= bellieure)
439	24r	11	3	0	E	e	E	e	letter	confirmed		
440	24r	11	4	1	W	t	W	t	letter	confirmed		
441	24r	11	5	0	8	m	8	m	letter	confirmed		
442	24r	11	6	0	sat	o	sat	o	letter	confirmed		
443	24r	11	7	1	a	y	a	y	letter	confirmed		
444	24r	11	8	0	oo	s	oo	s	letter	confirmed		
445	24r	11	9	0	7	i	7	i	letter	confirmed		
446	24r	11	10	0	7	i	7	i	letter	confirmed		
447	24r	11	11	0	E	e	E	e	letter	confirmed		
448	24r	11	12	1	3d	n	3d	n	letter	confirmed		
449	24r	11	13	0	E	e	E	e	letter	confirmed		
450	24r	11	14	0	w2	u	w2	u	letter	confirmed		
451	24r	11	15	0	sh	ss	sh	ss	digraph	confirmed		
452	24r	11	16	1	E	e	E	e	letter	confirmed		
453	24r	11	17	0	e9	e	e9	e	letter	probable		
454	24r	11	18	0	oo	s	oo	s	letter	confirmed		
455	24r	11	19	0	W	t	W	t	letter	confirmed		
456	24r	11	20	1	5	e	5	e	letter	confirmed		
457	24r	11	21	0	4h	a	4h	a	letter	confirmed		
458	24r	11	22	0	dia	d	dia	d	letter	confirmed		
459	24r	11	23	0	w2	u	w2	u	letter	confirmed		
460	24r	11	24	0	E	e	E	e	letter	confirmed		
461	24r	11	25	0	f	r	f	r	letter	confirmed		
462	24r	11	26	0	W	t	W	t	letter	confirmed		
463	24r	11	27	1	7	i	7	i	letter	confirmed		
464	24r	11	28	0	6	p	6	p	letter	confirmed		
465	24r	11	29	0	f	r	f	r	letter	confirmed		
466	24r	11	30	0	E	e	E	e	letter	confirmed		
467	24r	11	31	0	8	m	8	m	letter	confirmed		
468	24r	11	32	0	7	i	7	i	letter	confirmed		
469	24r	11	33	0	E	e	E	e	letter	confirmed		
470	24r	11	34	0	f	r	f	r	letter	confirmed		
471	24r	11	35	0	QUI	qui	QUI	qui	nomenclator	confirmed		
472	24r	11	36	1	hh	l	hh	l	letter	confirmed		
473	24r	11	37	0	Y	f	Y	f	letter	confirmed		
474	24r	11	38	0	E	e	E	e	letter	confirmed		
475	24r	11	39	0	w2	u	w2	u	letter	confirmed		
476	24r	11	40	0	oo	s	oo	s	letter	confirmed		
477	24r	11	41	0	N	t	N	t	letter	confirmed		
478	24r	12	1	0	w3	par	w3	par	nomenclator	confirmed		
479	24r	12	2	0	W	t	W	t	letter	confirmed		
480	24r	12	3	0	a	y	a	y	letter	confirmed		
481	24r	12	4	0	7	i	7	i	letter	confirmed		
482	24r	12	5	0	E	e	E	e	letter	confirmed		
483	24r	12	6	0	hh	l	hh	l	letter	confirmed		
484	24r	12	7	0	5	e	5	e	letter	confirmed		
485	24r	12	8	0	w2	u	w2	u	letter	confirmed		
486	24r	12	9	0	sh	ss	sh	ss	digraph	confirmed		
487	24r	12	10	1	E	e	E	e	letter	confirmed		
488	24r	12	11	0	Y	f	Y	f	letter	confirmed		
489	24r	12	12	0	4h	a	4h	a	letter	confirmed		
490	24r	12	13	0	7	i	7	i	letter	confirmed		
491	24r	12	14	0	W	t	W	t	letter	confirmed		
492	24r	12	15	0	4h	a	4h	a	letter	confirmed		
493	24r	12	16	0	f	r	f	r	letter	confirmed		
494	24r	12	17	0	E	e	E	e	letter	confirmed		
495	24r	12	18	0	oo	s	oo	s	letter	confirmed		
496	24r	12	19	0	W	t	W	t	letter	confirmed		
497	24r	12	20	0	E	e	E	e	letter	confirmed		
498	24r	12	21	0	inf	r	inf	r	letter	confirmed		
499	24r	12	22	0	Ao	[NULL]	Ao	[NULL]	null	confirmed		
500	24r	12	23	0	M	[NULL]	M	[NULL]	null	confirmed		
```

</details>

<details>
<summary>Primary-scan SHA-256 visual verification anchors (BnF IIIF v3 &amp; Cryptiana)</summary>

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

</details>
