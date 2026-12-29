# `targets/matignon1584c1/`: Full Bare-Ink Edition, 1584 Interlinear Gloss Audit & Unified Key Extensions for `BnF fr. 3255, f. 85r-v`

- **Target family:** `targets/matignon1584c1/` (Matignon's Cipher-1, 1584; follow-up to `#4911` / `#4912` on `BnF fr. 15568 ff. 151r-152r` and `BnF fr. 15567 f. 24r`).
- **Manuscript:** `BnF, Manuscrits, Francais 3255, f. 85r-v` (Gallica `ark:/12148/btv1b9059888k`: IIIF view `f88` right leaf = `f. 85r`; view `f89` left leaf = `f. 85v`, completely blank verso with faint bleed-through only). Facing `f. 84v` (`f88` left leaf, `"Au Roy de Nauarre."`) was verified via `f. 83r` (`f86`) and blank `f. 84r` (`f87`) to be the conjugate address leaf of `ff. 83-84`, unrelated to `f. 85r`; `f. 86r` (`f89` right leaf) is an unrelated Quercy nobility roll.
- **Upfront archival disclosure:** As noted in `targets/matignon1584c1/NOTES.md` and `siblings/PREREG-E.md`, `f. 85r` carries a **contemporary 1584 interlinear decipherment** over almost every lexical word (never previously transcribed). This submission does **not** claim an unglossed first reading; it supplies the first complete bare-ink transcription of both the 16-line cipher stream (`457` tokens) and the 1584 interlinear gloss, evaluates the unified `targets/matignon1584c1/johansson/key.tsv` strictly on the bare ink, resolves two new Matignon Cipher-1 homophones independently confirmed by the 1584 glosses (including a retroactive resolution of `o_slip` on `f. 151v`), and documents seven specific discrepancies (plus six unglossed null clusters) in the 1584 interlinear hand.
- **Prior work credited:**
  - **Satoshi Tomokiyo** (*Cryptiana*, `https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1`, `henryiii_Matignon1.png`) identified `fr. 3255 f. 85` under Matignon's Cipher-1 and listed `4o` at `f-r4` without publishing a transcription or reading.
  - **Brice Dudout (with Claude Opus 5.5)** (`targets/matignon1584c1/`, PR `#709`, `siblings/PREREG-E.md`, `siblings/transcription/E2_portion_final.txt`) ran pre-registered blind test E2 (`456` labels, `205/456 = 45.0%` under the early `key.tsv`) and logged the interlinear gloss in `profile.json`.
  - **Viktor Kvant** (`targets/matignon1584c1/contributor_tydverk/`, PR `#1720`, issue `#1721`) split crossed `4` (`a`) vs plain `4` (`g`) and contributed full readings of `ff. 151r-152r` and `f. 24r`.
  - **`targets/matignon1584c1/johansson/`** (issues `#4911`, `#4912`, and review of 29 Dec 2026) provided the unified ASCII shape-based token set (`key.tsv`, `replay.py`, incl. `4d=pour`, `par2=par`, `QUI2=qui`) preserved verbatim here.
- **Verified mechanical counts (`f. 85r`, 16 cipher lines, `457` bare-ink tokens):**
  - **Active key table (`key.tsv`):** **`54` active entries = `35` attested `>= 2x` + `19` singletons (`1x`), `0` zero-occurrence entries.**
  - **Nulls:** `12` null tokens (`9` types; `5` matching the all-null closing line of `BnF fr. 15567 f. 54r` directly, plus `qls_null` combining a `q`-loop with a hooked integral stroke).
  - **Strict unmodified received whole words:** **`99/102` (`97.1%`)**, excluding `3` bare-ink clerk slips kept verbatim in raw output (`lentrenprinse` L01, `monmieur` L09, `a touche` L12), with **`0` unresolved words** (`461/463` = `99.6%` unmodified raw decoded characters excluding the `2` wrong/intrusive raw chars).
- **Attribution & license:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — scoped MIT License (original transcriptions, key table, verifier, and commentary; BnF scans and Tomokiyo's chart excluded).

---

## Key Extensions & Cross-Document Confirmations for `targets/matignon1584c1/`

1. **New `h` homophone `o_h = h` (`6/6` on `f. 85r`) — retroactively resolves `o_slip` on `BnF fr. 15568, f. 151v` (`#2840`) and unifies with `BnF fr. 15567, f. 54r`:** Small plain closed oval `o_h` reads `h` in `chose` (L08), `lasche` (L09), `chose` (L12), `atouche` (L12), and `recherche` (L14, twice), all `6/6` confirmed by the 1584 glosses. This resolves the sole anomalous `o_slip = [?]` in `cheual` on `fr. 15568 f. 151v L9 pos 32` and unifies with `fr. 15567 f. 54r` L06 `branthome` (**`8x` across three independent manuscripts**).
2. **New `g` homophone `pi_g = g` (`1/1`, L03 `personages`):** Greek `pi`-shaped sign (`6b E f oo sp sl 4h pi_g 5 Om`), independently confirmed by the 1584 gloss `personages`.
3. **Tomokiyo `4o` (`f-r4`) refined as `ff` (`1/1`, L03 `affin`; joint attestation with `f. 54r` L10 `difficille`):** Joint attestation of Tomokiyo's `4o` (`dc 4o 7 sl`, glossed `affyn`) alongside `BnF fr. 15567, f. 54r` L10 (`difficille`), `2/2` across two manuscripts, completing Tomokiyo's bottom-row doubled-consonant triad (`4o=ff`, `rho`/`lp=ll`, `sh=ss`).
4. **Independent 1584-gloss confirmation of `johansson/key.tsv` extensions:** `NAV = de nauarre` (L10 `. NAV .` after `le roi`, glossed `de na[uar]re`), `A = e` (L08 `preste`, `21/22` across three manuscripts alongside `8/8` on `ff. 151r-152r` and `12/13` on `fr. 15567 f. 54r-v`), `VOUS = uous` (L12 `ie uous`, glossed `Je uous`), `dc = a` (`17/17`), `ls = p` (`4/4`), `gam = q` (`5/5`), `lam = m` (`1/1` L03 `nomer`), `lp = ll` (`2/2`), `xk = x` (`1/1`), `Z = i` (`2/2`), `iT = i` (`2/2`). (`4d=pour`, `par2=par`, `QUI2=qui` do not appear on `f. 85r` because this scribe spells out `pour` L15 and `quil` L06 alphabetically.)
5. **Why the 1584 decipherer tripped 3x on `d->m` (`T` vs `I`) & other gloss discrepancies:**
   - This scribe draws capital `T` (`d`) with a bottom serif across L01-L09 and L14 (dropping it on L12-L14 `delicate`, `donne`, `dici`, `de`), causing visual convergence with serif `I` (`m`, L09 `monmieur`). Consequently, the 1584 decipherer misread `T` as `m` three times: **L03 `me`** (for `de`: *prie de ne nomer*), **L05 `meu`** (for `deu`: *et n'ai deu*), and **L06 `conmuyre`** (for `conduire`: *requis de conduire le faict*).
   - **L01:** Cipher reads `de lentrenprinse` (intrusive `sl=n` clerk slip); the 1584 gloss crossed out its opening and wrote `de la renprinse`, which entered the BnF catalogue as *"la renprynse de Perigueux"*.
   - **L09:** Cipher clerk wrote `8=m` for `s` (`monmieur`), echoed verbatim in the 1584 gloss (`monmyeur`); gloss also wrote `quil que` where bare ink shows `E=e` (`quelque`).
   - **L14:** Cipher reads `ledict`; 1584 gloss paraphrased as `le sr.`.
   - **Unglossed null clusters:** All `6` unglossed spans (`L01 co_null ss_null qls_null`, `L02 hh_null 67_null`, `L05 f8_null`, `L08 U_null t_null`, `L11 67_null co_null`, `L13 ox_null qls_null`) sit at opening/clause/sentence boundaries, with `co_null`, `hh_null`, `ox_null`, `ss_null` (single `s_null` 2x), and `f8_null`'s ribbon-`8` (`sec_null` 2x) matching the `f. 54r` null line directly, while `qls_null` pairs a `q`-loop (related to standalone `q_null` on `f. 54r` L20 #8 / `f. 151r` L16 / `f. 24r` L01) with a hooked integral stroke. Caveat on `L05 f8_null`: marked `probable` because *"et n'ai deu aultrement"* is slightly elliptical and an obscure 2-sign clerk garble skipped by the 1584 decipherer cannot be completely ruled out.
   - **Explanation of E2 (`45.0%`):** Dudout's 17 Nov 2026 `key.tsv` lacked `dc=a` (`17x`), `sl=n` (`19x`), serif-footed `T=d` (`12x`), `o_h=h` (`6x`), `inf=r` (`6x`), `gam=q` (`5x`), `lp=ll` (`2x`), `4o=ff`, `pi_g=g`, `VOUS`, and `NAV`, split single `6b` (`p`) into two labels, and transcribed two L11 interlinear gloss long-`s` descenders (`sommer`, `sa`) as cipher signs.

---

## Line-by-Line Raw Cipher Decode vs. 1584 Interlinear Gloss

| Line | Raw Unedited Cipher Decode (Zero Repairs) | Contemporary 1584 Interlinear Gloss (Diplomatic Bare-Ink) |
|---|---|---|
| L01 | `ieuousaiescrictdelentrenprinse` | `Je  Vous  ay  escrict  de  la  [crossed-out] renprinse` |
| L02 | `deperigueuxiaydepuisesteprie` | `de  perigueux  [blank over hh_null 67_null]  Jay  depuis  este  prye` |
| L03 | `denenomerlespersonagesaffin` | `me  ne  nommer  les  personages  affyn` |
| L04 | `deneriengasterieuousauoisdesia` | `de  ne  rien  gaster  Je  uous  auois  desia` |
| L05 | `escrictetnaideuaultrementiecriuois` | `escrict  et  nay  meu  [blank over f8_null]  aultrement  /  Je cryuois` |
| L06 | `quilestoitrequisdeconduirele` | `quil  estoit  requis  de  conmuyre  le` |
| L07 | `faictsecretementiestimequecenest` | `faict  secretement  Jestime  q[ue]  ce nest` |
| L08 | `paschosepresteonmadictque` | `pas  chose  preste  on  ma  dict  q[ue]  [blank over U_null t_null]` |
| L09 | `monmieurdaubeterrealaschequelque` | `monmyeur  daubeterre  a  la  sche  quil que` |
| L10 | `parolledeseruirleroide nauarreetqueon` | `parolle  de  seruir  le  roi  de na[uar]re  /  et  que  on.` |
| L11 | `leueultsommerdesaparollecest` | `le  ueult  sommer  de  sa  parolle  [aborted stroke over 67_null; blank over co_null]  cest` |
| L12 | `chosebiendelicateatouchemaisieuous` | `chose  [q?] bien.  delicate  atouche  mais  Je uous` |
| L13 | `donneaduisdetoutcardiciapeu` | `donne  aduis  de  tout  [blank over ox_null qls_null]  car  dyci  a  peu` |
| L14 | `deioursledictdaubeterreserarecherche` | `de  iours  le sr.  daubeterre  sera  recherche` |
| L15 | `pourscauoirsilcontinueenceste` | `pour  scauoir  sil  continue[crossed-out]  en  ceste  [crossed-out word]` |
| L16 | `uolunte` | `volunte` |

---

## Readings (Raw Unedited Output Strictly Separated from Cleaned French & Translation)

### Raw Unedited Mechanical Decode (Word-Segmented, Zero Repairs)

```text
ie uous ai escrict de lentrenprinse de perigueux iay depuis este prie de ne nomer les personages affin de ne rien gaster ie uous auois desia escrict et nai deu aultrement iecriuois quil estoit requis de conduire le faict secretement iestime que ce nest pas chose preste on ma dict que monmieur daubeterre a lasche quelque parolle de seruir le roi de nauarre et que on le ueult sommer de sa parolle cest chose bien delicate a touche mais ie uous donne aduis de tout car dici a peu de iours ledict daubeterre sera recherche pour scauoir sil continue en ceste uolunte
```

### Cleaned 16th-Century French Reading

> Je vous ai escrict de l'entreprinse de Perigueux. J'ay depuis este prie de ne nomer les personages affin de ne rien gaster. Je vous avois desia escrict et n'ai deu aultrement; j'ecrivois qu'il estoit requis de conduire le faict secretement. J'estime que ce n'est pas chose preste. On m'a dict que mon[s]ieur d'Aubeterre a lasche quelque parolle de servir le roi de Navarre et que on le veult sommer de sa parolle. C'est chose bien delicate a touche[r], mais je vous donne advis de tout, car d'ici a peu de iours ledict d'Aubeterre sera recherche pour scavoir s'il continue en ceste volunte.

### English Translation

> I have written to you concerning the enterprise on Perigueux. I have since been asked not to name the persons involved so as not to spoil anything. I had already written to you and ought not [to do/say] otherwise; I was writing that it was necessary to conduct the affair secretly. I judge that it is not a matter ready [for execution]. I have been told that Monsieur d'Aubeterre has let slip some word of serving the King of Navarre and that they wish to call him to account on his word. It is a very delicate matter to touch upon, but I am giving you notice of everything, for within a few days the said d'Aubeterre will be sounded out to find out whether he persists in this intention.

---

<details>
<summary>Inline <code>key.tsv</code> (byte-identical, 54 active entries, 0 zero-occurrence)</summary>

```tsv
symbol	value	category	tomokiyo_ref	provenance	confidence	raw_count	repaired_count	shape_notes
4h	a	letter	a-r1 (hooked 4 / Jupiter)	tomokiyo_confirmed	confirmed	9	9	Hooked-top 4 (Jupiter-like); matches johansson/key.tsv
dc	a	letter	a-r3 (double-barred cross)	johansson_f151_confirmed_gloss	confirmed	17	17	Double-barred vertical cross; confirms value_f151=a in johansson/key.tsv (17/17 on f. 85r)
car	a	letter	a-r2 (^)	tomokiyo_confirmed	confirmed	1	1	Tall curved caret / inverted V (L12 atouche)
9	b	letter	b-r1 (9)	tomokiyo_confirmed	confirmed	3	3	Tall descender 9 (daubeterre x2, bien)
c	c	letter	c-r1 (angular c / ticked stem)	tomokiyo_confirmed	confirmed	24	24	Short vertical stem with top/bottom ticks; matches johansson/key.tsv
dia	d	letter	d-r1 (diamond)	tomokiyo_confirmed	confirmed	9	9	Diamond / lozenge
T	d	letter	d-r2 (capital T)	tomokiyo_confirmed	confirmed	12	12	Capital T; this scribe adds a bottom foot/serif on L01-L09 and L14 (visually converging with serif capital I=m, causing 3x d->m misreadings by the 1584 decipherer: me L03, meu L05, conmuyre L06) while dropping the foot on L12-L14 (delicate, donne, dici, de)
E	e	letter	e-r1 (epsilon)	tomokiyo_confirmed	confirmed	75	75	Greek epsilon
5	e	letter	e-r2 (small 5/s)	tomokiyo_confirmed	confirmed	13	13	Small curved 5/s squiggle
A	e	letter	a-r4 (capital A, mislisted as a)	johansson_f151_confirmed_gloss	confirmed	1	1	Capital A: L08 preste (glossed preste in 1584); 21/22 = e across three manuscripts alongside 8/8 on fr. 15568 ff. 151r-152r and 12/13 on fr. 15567 f. 54r-v
Y	f	letter	f-r1 (forked Y)	tomokiyo_confirmed	confirmed	1	1	Forked Y with cup-shaped top (L07 faict)
4o	ff	digraph	f-r4 (4o, listed under f)	tomokiyo_refined_ff	confirmed	1	1	Triangular 4/Delta with small right circle (Tomokiyo f-r4); reads double-f in L03 affin (glossed affyn in 1584), jointly attested with BnF fr. 15567 f. 54r L10 difficille (2/2 = ff across two manuscripts, completing the bottom-row doubled-consonant triad with rho/lp=ll and sh=ss)
4	g	letter	g-r1 (plain 4)	tomokiyo_confirmed	confirmed	2	2	Plain angular 4 without crossbar (L02 perigueux, L04 gaster)
pi_g	g	letter	unlisted (Greek pi)	newly_resolved_f85r	confirmed	1	1	Greek pi-shaped sign in L03 personages (6b E f oo sp sl 4h pi_g 5 Om); independently confirmed by 1584 gloss personages
o_h	h	letter	unlisted (plain small oval o)	confirmed_3mss	confirmed	6	6	Small plain closed oval o: 6/6=h on f. 85r (chose L08, lasche L09, chose L12, atouche L12, recherche x2 L14), all 6 confirmed by 1584 glosses; retroactively resolves o_slip in cheual on fr. 15568 f. 151v L9 pos 32 and unifies with fr. 15567 f. 54r L06 branthome (8/8 = h across three manuscripts)
7	i	letter	i-r2 (7)	tomokiyo_confirmed	confirmed	31	31	Digit 7 (i/j)
y	i	letter	i-r1 (cursive y)	tomokiyo_confirmed	confirmed	6	6	Cursive y with curled descender tail (i/y: ai L01, prie L02, nai L05, conduire L06, roi L10, dici L13)
iT	i	letter	i-r3 (inverted T)	tomokiyo_confirmed	confirmed	2	2	Inverted T (L07 iestime, L13 aduis)
Z	i	letter	i-r4 (Z/L-shape)	tomokiyo_confirmed	confirmed	2	2	L/Z-shaped i (L13 dici, L14 ledict)
hh	l	letter	l-r2 (# / tt)	tomokiyo_confirmed	confirmed	13	13	Compact double-cross / tt
w	l	letter	l-r1 (omega / rounded w)	tomokiyo_confirmed	confirmed	1	1	Rounded omega / w (L11 le)
lp	ll	digraph	l-r5 (crossed integral, listed as l)	tomokiyo_refined_ll	confirmed	2	2	Crossed integral / p-loop sign (double-l: L10 parolle, L11 parolle)
8	m	letter	m-r2 (8)	tomokiyo_confirmed	confirmed	8	7	Digit 8 (incl. 1x bare-ink clerk slip m-for-s in L09 monmieur)
I	m	letter	m-r1 (serif capital I)	tomokiyo_confirmed	confirmed	1	1	Tall serif capital I (L09 monmieur); visually converges with this scribe's serif-footed T=d on L01-L09
lam	m	letter	m-r3 (Greek lambda/arch)	johansson_f151_confirmed_gloss	confirmed	1	1	Tall arched Greek lambda/pi-like m in L03 nomer (distinct from low flat-footed Om=s in adjacent L03 les); confirms value_f151=m
3d	n	letter	n-r1 (three dots)	tomokiyo_confirmed	confirmed	5	5	Three-dot triangle
sl	n	letter	n-r2 (slashed H / //)	tomokiyo_confirmed	confirmed	19	18	Slanted double-bar // (14x, incl. 1x intrusive nasal slip in L01 lentrenprinse) and slashed-oval variant (5x: L04 ne, L07 secretement, L09 monmieur, L12 bien, L13 donne)
sat	o	letter	o-r1 (tall-stemmed h3 / Saturn o)	tomokiyo_confirmed	confirmed	1	1	Tall-stemmed h3 / hooked Saturn-like o (1x: L12 pos 3 chose); matches johansson/key.tsv o-r1
sp	o	letter	o-r2 (spiral G)	tomokiyo_confirmed	confirmed	24	24	Spiral G-like o with sweeping upper overhang (24x); matches johansson/key.tsv o-r2
6b	p	letter	p-r2 (hooked 6)	johansson_f151_confirmed_gloss	confirmed	7	7	Digit 6 with pronounced right 3-curl/hook (7/7=p: lentrenprinse, depuis, personages, pas, parolle x2, peu); distinct from smooth unhooked 6 in null digraphs co_null and 67_null
ls	p	letter	p-r3 (tall integral stroke)	johansson_f151_confirmed_gloss	confirmed	4	4	Tall integral stroke (4/4=p: L02 perigueux, L02 prie, L08 preste, L15 pour); confirms value_f151=p
gam	q	letter	q-r1 (looped gamma/q)	johansson_f151_confirmed_gloss	confirmed	5	5	Looped q/gamma with horizontal crossbar on descender (5/5=q: L06 quil, L06 requis, L09 quelque x2, L10 que); confirms value_f151=q
f	r	letter	r-r1 (crossed cursive f)	tomokiyo_confirmed	confirmed	28	29	Crossed cursive f
inf	r	letter	r-r2 (infinity loop)	tomokiyo_confirmed	confirmed	6	6	Sideways figure-8 / double-loop with sweeping upper curl (L02 perigueux, L09 monmieur, L09 daubeterre, L10 parolle, L10 seruir, L14 daubeterre)
oo	s	letter	s-r1 (o-o)	tomokiyo_confirmed	confirmed	21	22	Two linked small circles
Om	s	letter	s-r2 (capital Omega)	tomokiyo_confirmed	confirmed	14	14	Low wide capital Greek Omega with flat horizontal feet
mu	t	letter	t-r3 (underlined cursive m)	tomokiyo_confirmed	confirmed	17	17	Underlined cursive m
N	t	letter	t-r2 (arched double-stem N)	tomokiyo_confirmed	confirmed	13	13	Double-stemmed arched N / tall double-integral
3	u	letter	u-r3 (3)	tomokiyo_confirmed	confirmed	27	27	Digit 3 (u/v)
X	u	letter	u-r1 (hourglass X)	tomokiyo_confirmed	confirmed	6	6	Hourglass / crossed X (u/v)
xk	x	letter	unlisted (beta/b-like x)	johansson_f151_confirmed_gloss	confirmed	1	1	Straight-stemmed beta/capped-b-like x in L02 perigueux; confirms value_f151=x
a	y	letter	y-r1 (lowercase a)	tomokiyo_confirmed	confirmed	1	1	Lowercase a (L02 iay)
QUE	que	nomenclator	que-r1 (curly g with 3-tail)	tomokiyo_confirmed	confirmed	2	2	Looped d/g with attached 3-tail (L07, L08); confirmed by 1584 gloss abbreviation q[ue]
VOUS	uous	nomenclator	unlisted (tall sinuous g/f-loop)	johansson_f151_confirmed_gloss	confirmed	1	1	Tall sinuous g/f-loop (L12 ie uous); independently confirmed by 1584 gloss Je uous (3rd manuscript with f. 151r and f. 24r)
NAV	de nauarre	nomenclator	unlisted (compound +4h+)	johansson_f151_confirmed_gloss	confirmed	1	1	Compound +4h+ sign framed by baseline dots immediately after spelled-out le roi on L10; independently confirmed by 1584 gloss de na[uar]re
co_null	[NULL]	null	unlisted (smooth 6/c + o digraph)	confirmed_null_f54r	confirmed	2	2	Two-stroke null digraph (smooth unhooked 6/c + o) on L01 opening and L11 before cest; unglossed in 1584 and matches co_null on fr. 15567 f. 54r L20 #13
ss_null	[NULL]	null	unlisted (paired small ss)	confirmed_null_f54r	confirmed	1	1	Two-stroke null digraph (paired small s s) on L01 opening; unglossed in 1584 (single s_null appears 2x on f. 54r L20)
qls_null	[NULL]	null	unlisted (q + hooked-integral null digraph)	confirmed_null_f85r	confirmed	2	2	Two-stroke null ligature/digraph (looped q + tall hooked integral ls-like stroke, joined in one stroke on L01, adjacent on L13) on L01 opening and L13 between tout and car; unglossed in 1584 (distinct from standalone looped q_null on f. 54r L20 #8, f. 151r L16, and f. 24r L01, which lacks the separate integral stroke)
hh_null	[NULL]	null	unlisted (large wide bold #)	confirmed_null_f54r	confirmed	1	1	Large wide bold # between perigueux and iay on L02; unglossed in 1584 and 1st sign on f. 54r null line and f. 151r L1
67_null	[NULL]	null	unlisted (smooth 6 + 7 digraph)	confirmed_null_f85r	confirmed	2	2	Two-stroke null digraph (smooth unhooked 6 + 7) at two sentence boundaries: L02 (perigueux | iay, unglossed) and L11 (parolle | cest, lone aborted pen stroke above 6 before skipping)
f8_null	[NULL]	null	unlisted (f + ribbon-8 digraph)	probable_null_f54r	probable	1	1	Two-stroke sequence (crossed f + open-top ribbon-8) on L05 between deu and aultrement; left blank by the 1584 decipherer and ribbon-8 (sec_null) appears 2x on f. 54r null line (caveat: clause et nai deu aultrement is slightly elliptical, so an obscure 2-sign clerk garble skipped by the 1584 decipherer cannot be completely ruled out)
U_null	[NULL]	null	unlisted (knobbed open-U loop)	probable_null_f85r	probable	1	1	Sweeping open-U loop with thick horizontal entry and knobbed top-right at L08 end after que; unglossed in 1584, zero missing French words between que and L09 mon[s]ieur
t_null	[NULL]	null	unlisted (wide crossed double-stroke)	probable_null_f85r	probable	1	1	Wide crossed double-stroke with top bar at L08 end after U_null; unglossed in 1584, zero missing French words between que and L09 mon[s]ieur
ox_null	[NULL]	null	unlisted (crossed alpha-loop)	confirmed_null_f54r	confirmed	1	1	Crossed fish/alpha loop null on L13 immediately after period following tout, before qls_null; unglossed in 1584 and matches ox_null (4x on f. 54r L20 + 1x L01)
```

</details>

<details>
<summary>Inline <code>tokens.tsv</code> (byte-identical, 457 bare-ink tokens across 16 lines)</summary>

```tsv
token_id	folio	line	line_pos	bar_after	raw_ink	raw_decode	repaired_symbol	editorial_decode	category	confidence	slip_type	slip_note
1	85r	1	1	0	co_null	[NULL]	co_null	[NULL]	null	confirmed		
2	85r	1	2	0	ss_null	[NULL]	ss_null	[NULL]	null	confirmed		
3	85r	1	3	0	qls_null	[NULL]	qls_null	[NULL]	null	confirmed		
4	85r	1	4	0	7	i	7	i	letter	confirmed		
5	85r	1	5	0	E	e	E	e	letter	confirmed		
6	85r	1	6	0	3	u	3	u	letter	confirmed		
7	85r	1	7	0	sp	o	sp	o	letter	confirmed		
8	85r	1	8	0	X	u	X	u	letter	confirmed		
9	85r	1	9	0	oo	s	oo	s	letter	confirmed		
10	85r	1	10	0	dc	a	dc	a	letter	confirmed		
11	85r	1	11	0	y	i	y	i	letter	confirmed		
12	85r	1	12	0	E	e	E	e	letter	confirmed		
13	85r	1	13	0	Om	s	Om	s	letter	confirmed		
14	85r	1	14	0	c	c	c	c	letter	confirmed		
15	85r	1	15	0	f	r	f	r	letter	confirmed		
16	85r	1	16	0	7	i	7	i	letter	confirmed		
17	85r	1	17	0	c	c	c	c	letter	confirmed		
18	85r	1	18	0	mu	t	mu	t	letter	confirmed		
19	85r	1	19	0	T	d	T	d	letter	confirmed		
20	85r	1	20	0	E	e	E	e	letter	confirmed		
21	85r	1	21	0	hh	l	hh	l	letter	confirmed		
22	85r	1	22	0	E	e	E	e	letter	confirmed		
23	85r	1	23	0	3d	n	3d	n	letter	confirmed		
24	85r	1	24	0	mu	t	mu	t	letter	confirmed		
25	85r	1	25	0	f	r	f	r	letter	confirmed		
26	85r	1	26	0	E	e	E	e	letter	confirmed		
27	85r	1	27	0	sl	n		[DEL]	letter	confirmed	intrusive_letter	Extra sl=n inserted after entre in lentrenprinse (= lentreprinse); 1584 gloss reads la [crossed-out] renprinse
28	85r	1	28	0	6b	p	6b	p	letter	confirmed		
29	85r	1	29	0	f	r	f	r	letter	confirmed		
30	85r	1	30	0	7	i	7	i	letter	confirmed		
31	85r	1	31	0	sl	n	sl	n	letter	confirmed		
32	85r	1	32	0	oo	s	oo	s	letter	confirmed		
33	85r	1	33	0	E	e	E	e	letter	confirmed		
34	85r	2	1	0	dia	d	dia	d	letter	confirmed		
35	85r	2	2	0	E	e	E	e	letter	confirmed		
36	85r	2	3	0	ls	p	ls	p	letter	confirmed		
37	85r	2	4	0	E	e	E	e	letter	confirmed		
38	85r	2	5	0	inf	r	inf	r	letter	confirmed		
39	85r	2	6	0	7	i	7	i	letter	confirmed		
40	85r	2	7	0	4	g	4	g	letter	confirmed		
41	85r	2	8	0	3	u	3	u	letter	confirmed		
42	85r	2	9	0	E	e	E	e	letter	confirmed		
43	85r	2	10	0	X	u	X	u	letter	confirmed		
44	85r	2	11	0	xk	x	xk	x	letter	confirmed		
45	85r	2	12	0	hh_null	[NULL]	hh_null	[NULL]	null	confirmed		
46	85r	2	13	0	67_null	[NULL]	67_null	[NULL]	null	confirmed		
47	85r	2	14	0	7	i	7	i	letter	confirmed		
48	85r	2	15	0	dc	a	dc	a	letter	confirmed		
49	85r	2	16	0	a	y	a	y	letter	confirmed		
50	85r	2	17	0	T	d	T	d	letter	confirmed		
51	85r	2	18	0	E	e	E	e	letter	confirmed		
52	85r	2	19	0	6b	p	6b	p	letter	confirmed		
53	85r	2	20	0	3	u	3	u	letter	confirmed		
54	85r	2	21	0	7	i	7	i	letter	confirmed		
55	85r	2	22	0	oo	s	oo	s	letter	confirmed		
56	85r	2	23	0	5	e	5	e	letter	confirmed		
57	85r	2	24	0	Om	s	Om	s	letter	confirmed		
58	85r	2	25	0	mu	t	mu	t	letter	confirmed		
59	85r	2	26	0	E	e	E	e	letter	confirmed		
60	85r	2	27	0	ls	p	ls	p	letter	confirmed		
61	85r	2	28	0	f	r	f	r	letter	confirmed		
62	85r	2	29	0	y	i	y	i	letter	confirmed		
63	85r	2	30	0	E	e	E	e	letter	confirmed		
64	85r	3	1	0	T	d	T	d	letter	confirmed		
65	85r	3	2	0	E	e	E	e	letter	confirmed		
66	85r	3	3	0	sl	n	sl	n	letter	confirmed		
67	85r	3	4	0	E	e	E	e	letter	confirmed		
68	85r	3	5	0	3d	n	3d	n	letter	confirmed		
69	85r	3	6	0	sp	o	sp	o	letter	confirmed		
70	85r	3	7	0	lam	m	lam	m	letter	confirmed		
71	85r	3	8	0	E	e	E	e	letter	confirmed		
72	85r	3	9	0	f	r	f	r	letter	confirmed		
73	85r	3	10	0	hh	l	hh	l	letter	confirmed		
74	85r	3	11	0	E	e	E	e	letter	confirmed		
75	85r	3	12	0	Om	s	Om	s	letter	confirmed		
76	85r	3	13	0	6b	p	6b	p	letter	confirmed		
77	85r	3	14	0	E	e	E	e	letter	confirmed		
78	85r	3	15	0	f	r	f	r	letter	confirmed		
79	85r	3	16	0	oo	s	oo	s	letter	confirmed		
80	85r	3	17	0	sp	o	sp	o	letter	confirmed		
81	85r	3	18	0	sl	n	sl	n	letter	confirmed		
82	85r	3	19	0	4h	a	4h	a	letter	confirmed		
83	85r	3	20	0	pi_g	g	pi_g	g	letter	confirmed		
84	85r	3	21	0	5	e	5	e	letter	confirmed		
85	85r	3	22	0	Om	s	Om	s	letter	confirmed		
86	85r	3	23	0	dc	a	dc	a	letter	confirmed		
87	85r	3	24	0	4o	ff	4o	ff	digraph	confirmed		
88	85r	3	25	0	7	i	7	i	letter	confirmed		
89	85r	3	26	0	sl	n	sl	n	letter	confirmed		
90	85r	4	1	0	dia	d	dia	d	letter	confirmed		
91	85r	4	2	0	5	e	5	e	letter	confirmed		
92	85r	4	3	0	sl	n	sl	n	letter	confirmed		
93	85r	4	4	0	5	e	5	e	letter	confirmed		
94	85r	4	5	0	f	r	f	r	letter	confirmed		
95	85r	4	6	0	7	i	7	i	letter	confirmed		
96	85r	4	7	0	E	e	E	e	letter	confirmed		
97	85r	4	8	0	3d	n	3d	n	letter	confirmed		
98	85r	4	9	0	4	g	4	g	letter	confirmed		
99	85r	4	10	0	dc	a	dc	a	letter	confirmed		
100	85r	4	11	0	Om	s	Om	s	letter	confirmed		
101	85r	4	12	0	mu	t	mu	t	letter	confirmed		
102	85r	4	13	0	E	e	E	e	letter	confirmed		
103	85r	4	14	1	f	r	f	r	letter	confirmed		
104	85r	4	15	0	7	i	7	i	letter	confirmed		
105	85r	4	16	0	E	e	E	e	letter	confirmed		
106	85r	4	17	0	X	u	X	u	letter	confirmed		
107	85r	4	18	0	sp	o	sp	o	letter	confirmed		
108	85r	4	19	0	3	u	3	u	letter	confirmed		
109	85r	4	20	0	oo	s	oo	s	letter	confirmed		
110	85r	4	21	0	4h	a	4h	a	letter	confirmed		
111	85r	4	22	0	3	u	3	u	letter	confirmed		
112	85r	4	23	0	sp	o	sp	o	letter	confirmed		
113	85r	4	24	0	7	i	7	i	letter	confirmed		
114	85r	4	25	0	oo	s	oo	s	letter	confirmed		
115	85r	4	26	0	dia	d	dia	d	letter	confirmed		
116	85r	4	27	0	E	e	E	e	letter	confirmed		
117	85r	4	28	0	Om	s	Om	s	letter	confirmed		
118	85r	4	29	0	7	i	7	i	letter	confirmed		
119	85r	4	30	0	dc	a	dc	a	letter	confirmed		
120	85r	5	1	0	E	e	E	e	letter	confirmed		
121	85r	5	2	0	Om	s	Om	s	letter	confirmed		
122	85r	5	3	0	c	c	c	c	letter	confirmed		
123	85r	5	4	0	f	r	f	r	letter	confirmed		
124	85r	5	5	0	7	i	7	i	letter	confirmed		
125	85r	5	6	0	c	c	c	c	letter	confirmed		
126	85r	5	7	0	mu	t	mu	t	letter	confirmed		
127	85r	5	8	0	E	e	E	e	letter	confirmed		
128	85r	5	9	0	mu	t	mu	t	letter	confirmed		
129	85r	5	10	0	sl	n	sl	n	letter	confirmed		
130	85r	5	11	0	dc	a	dc	a	letter	confirmed		
131	85r	5	12	0	y	i	y	i	letter	confirmed		
132	85r	5	13	0	T	d	T	d	letter	confirmed		
133	85r	5	14	0	E	e	E	e	letter	confirmed		
134	85r	5	15	0	3	u	3	u	letter	confirmed		
135	85r	5	16	0	f8_null	[NULL]	f8_null	[NULL]	null	probable		
136	85r	5	17	0	dc	a	dc	a	letter	confirmed		
137	85r	5	18	0	3	u	3	u	letter	confirmed		
138	85r	5	19	0	hh	l	hh	l	letter	confirmed		
139	85r	5	20	0	mu	t	mu	t	letter	confirmed		
140	85r	5	21	0	f	r	f	r	letter	confirmed		
141	85r	5	22	0	E	e	E	e	letter	confirmed		
142	85r	5	23	0	8	m	8	m	letter	confirmed		
143	85r	5	24	0	E	e	E	e	letter	confirmed		
144	85r	5	25	0	3d	n	3d	n	letter	confirmed		
145	85r	5	26	0	mu	t	mu	t	letter	confirmed		
146	85r	5	27	0	7	i	7	i	letter	confirmed		
147	85r	5	28	0	E	e	E	e	letter	confirmed		
148	85r	5	29	0	c	c	c	c	letter	confirmed		
149	85r	5	30	0	f	r	f	r	letter	confirmed		
150	85r	5	31	0	7	i	7	i	letter	confirmed		
151	85r	5	32	0	3	u	3	u	letter	confirmed		
152	85r	5	33	0	sp	o	sp	o	letter	confirmed		
153	85r	5	34	0	7	i	7	i	letter	confirmed		
154	85r	5	35	0	oo	s	oo	s	letter	confirmed		
155	85r	6	1	0	gam	q	gam	q	letter	confirmed		
156	85r	6	2	0	3	u	3	u	letter	confirmed		
157	85r	6	3	0	7	i	7	i	letter	confirmed		
158	85r	6	4	0	hh	l	hh	l	letter	confirmed		
159	85r	6	5	0	E	e	E	e	letter	confirmed		
160	85r	6	6	0	oo	s	oo	s	letter	confirmed		
161	85r	6	7	0	mu	t	mu	t	letter	confirmed		
162	85r	6	8	0	sp	o	sp	o	letter	confirmed		
163	85r	6	9	0	7	i	7	i	letter	confirmed		
164	85r	6	10	0	N	t	N	t	letter	confirmed		
165	85r	6	11	0	f	r	f	r	letter	confirmed		
166	85r	6	12	0	E	e	E	e	letter	confirmed		
167	85r	6	13	0	gam	q	gam	q	letter	confirmed		
168	85r	6	14	0	3	u	3	u	letter	confirmed		
169	85r	6	15	0	7	i	7	i	letter	confirmed		
170	85r	6	16	0	oo	s	oo	s	letter	confirmed		
171	85r	6	17	0	dia	d	dia	d	letter	confirmed		
172	85r	6	18	0	5	e	5	e	letter	confirmed		
173	85r	6	19	0	c	c	c	c	letter	confirmed		
174	85r	6	20	0	sp	o	sp	o	letter	confirmed		
175	85r	6	21	0	sl	n	sl	n	letter	confirmed		
176	85r	6	22	0	T	d	T	d	letter	confirmed		
177	85r	6	23	0	3	u	3	u	letter	confirmed		
178	85r	6	24	0	y	i	y	i	letter	confirmed		
179	85r	6	25	0	f	r	f	r	letter	confirmed		
180	85r	6	26	0	E	e	E	e	letter	confirmed		
181	85r	6	27	0	hh	l	hh	l	letter	confirmed		
182	85r	6	28	0	E	e	E	e	letter	confirmed		
183	85r	7	1	0	Y	f	Y	f	letter	confirmed		
184	85r	7	2	0	dc	a	dc	a	letter	confirmed		
185	85r	7	3	0	7	i	7	i	letter	confirmed		
186	85r	7	4	0	c	c	c	c	letter	confirmed		
187	85r	7	5	0	N	t	N	t	letter	confirmed		
188	85r	7	6	0	Om	s	Om	s	letter	confirmed		
189	85r	7	7	0	E	e	E	e	letter	confirmed		
190	85r	7	8	0	c	c	c	c	letter	confirmed		
191	85r	7	9	0	f	r	f	r	letter	confirmed		
192	85r	7	10	0	E	e	E	e	letter	confirmed		
193	85r	7	11	0	mu	t	mu	t	letter	confirmed		
194	85r	7	12	0	E	e	E	e	letter	confirmed		
195	85r	7	13	0	8	m	8	m	letter	confirmed		
196	85r	7	14	0	5	e	5	e	letter	confirmed		
197	85r	7	15	0	sl	n	sl	n	letter	confirmed		
198	85r	7	16	0	N	t	N	t	letter	confirmed		
199	85r	7	17	0	iT	i	iT	i	letter	confirmed		
200	85r	7	18	0	E	e	E	e	letter	confirmed		
201	85r	7	19	0	oo	s	oo	s	letter	confirmed		
202	85r	7	20	0	N	t	N	t	letter	confirmed		
203	85r	7	21	0	7	i	7	i	letter	confirmed		
204	85r	7	22	0	8	m	8	m	letter	confirmed		
205	85r	7	23	0	E	e	E	e	letter	confirmed		
206	85r	7	24	0	QUE	que	QUE	que	nomenclator	confirmed		
207	85r	7	25	0	c	c	c	c	letter	confirmed		
208	85r	7	26	0	E	e	E	e	letter	confirmed		
209	85r	7	27	0	sl	n	sl	n	letter	confirmed		
210	85r	7	28	0	5	e	5	e	letter	confirmed		
211	85r	7	29	0	oo	s	oo	s	letter	confirmed		
212	85r	7	30	0	N	t	N	t	letter	confirmed		
213	85r	8	1	0	6b	p	6b	p	letter	confirmed		
214	85r	8	2	0	dc	a	dc	a	letter	confirmed		
215	85r	8	3	0	oo	s	oo	s	letter	confirmed		
216	85r	8	4	0	c	c	c	c	letter	confirmed		
217	85r	8	5	0	o_h	h	o_h	h	letter	confirmed		
218	85r	8	6	0	sp	o	sp	o	letter	confirmed		
219	85r	8	7	0	Om	s	Om	s	letter	confirmed		
220	85r	8	8	0	E	e	E	e	letter	confirmed		
221	85r	8	9	0	ls	p	ls	p	letter	confirmed		
222	85r	8	10	0	f	r	f	r	letter	confirmed		
223	85r	8	11	0	5	e	5	e	letter	confirmed		
224	85r	8	12	0	oo	s	oo	s	letter	confirmed		
225	85r	8	13	0	N	t	N	t	letter	confirmed		
226	85r	8	14	0	A	e	A	e	letter	confirmed		
227	85r	8	15	0	sp	o	sp	o	letter	confirmed		
228	85r	8	16	0	sl	n	sl	n	letter	confirmed		
229	85r	8	17	0	8	m	8	m	letter	confirmed		
230	85r	8	18	0	4h	a	4h	a	letter	confirmed		
231	85r	8	19	0	T	d	T	d	letter	confirmed		
232	85r	8	20	0	7	i	7	i	letter	confirmed		
233	85r	8	21	0	c	c	c	c	letter	confirmed		
234	85r	8	22	0	mu	t	mu	t	letter	confirmed		
235	85r	8	23	0	QUE	que	QUE	que	nomenclator	confirmed		
236	85r	8	24	0	U_null	[NULL]	U_null	[NULL]	null	probable		
237	85r	8	25	0	t_null	[NULL]	t_null	[NULL]	null	probable		
238	85r	9	1	0	I	m	I	m	letter	confirmed		
239	85r	9	2	0	sp	o	sp	o	letter	confirmed		
240	85r	9	3	0	sl	n	sl	n	letter	confirmed		
241	85r	9	4	0	8	m	oo	s	letter	confirmed	glyph_substitution	Bare ink shows 8=m where s is expected in monmieur (= monsieur); 1584 gloss faithfully echoed the bare-ink slip as monmyeur
242	85r	9	5	0	7	i	7	i	letter	confirmed		
243	85r	9	6	0	E	e	E	e	letter	confirmed		
244	85r	9	7	0	3	u	3	u	letter	confirmed		
245	85r	9	8	0	inf	r	inf	r	letter	confirmed		
246	85r	9	9	0	T	d	T	d	letter	confirmed		
247	85r	9	10	0	4h	a	4h	a	letter	confirmed		
248	85r	9	11	0	3	u	3	u	letter	confirmed		
249	85r	9	12	0	9	b	9	b	letter	confirmed		
250	85r	9	13	0	E	e	E	e	letter	confirmed		
251	85r	9	14	0	mu	t	mu	t	letter	confirmed		
252	85r	9	15	0	5	e	5	e	letter	confirmed		
253	85r	9	16	0	f	r	f	r	letter	confirmed		
254	85r	9	17	0	inf	r	inf	r	letter	confirmed		
255	85r	9	18	0	E	e	E	e	letter	confirmed		
256	85r	9	19	0	dc	a	dc	a	letter	confirmed		
257	85r	9	20	0	hh	l	hh	l	letter	confirmed		
258	85r	9	21	0	4h	a	4h	a	letter	confirmed		
259	85r	9	22	0	oo	s	oo	s	letter	confirmed		
260	85r	9	23	0	c	c	c	c	letter	confirmed		
261	85r	9	24	0	o_h	h	o_h	h	letter	confirmed		
262	85r	9	25	0	E	e	E	e	letter	confirmed		
263	85r	9	26	0	gam	q	gam	q	letter	confirmed		
264	85r	9	27	0	3	u	3	u	letter	confirmed		
265	85r	9	28	0	E	e	E	e	letter	confirmed		
266	85r	9	29	0	hh	l	hh	l	letter	confirmed		
267	85r	9	30	0	gam	q	gam	q	letter	confirmed		
268	85r	9	31	0	X	u	X	u	letter	confirmed		
269	85r	9	32	0	5	e	5	e	letter	confirmed		
270	85r	10	1	0	6b	p	6b	p	letter	confirmed		
271	85r	10	2	0	dc	a	dc	a	letter	confirmed		
272	85r	10	3	0	inf	r	inf	r	letter	confirmed		
273	85r	10	4	0	sp	o	sp	o	letter	confirmed		
274	85r	10	5	0	lp	ll	lp	ll	digraph	confirmed		
275	85r	10	6	0	E	e	E	e	letter	confirmed		
276	85r	10	7	0	dia	d	dia	d	letter	confirmed		
277	85r	10	8	0	E	e	E	e	letter	confirmed		
278	85r	10	9	0	Om	s	Om	s	letter	confirmed		
279	85r	10	10	0	E	e	E	e	letter	confirmed		
280	85r	10	11	0	f	r	f	r	letter	confirmed		
281	85r	10	12	0	3	u	3	u	letter	confirmed		
282	85r	10	13	0	7	i	7	i	letter	confirmed		
283	85r	10	14	0	inf	r	inf	r	letter	confirmed		
284	85r	10	15	0	hh	l	hh	l	letter	confirmed		
285	85r	10	16	0	E	e	E	e	letter	confirmed		
286	85r	10	17	0	f	r	f	r	letter	confirmed		
287	85r	10	18	0	sp	o	sp	o	letter	confirmed		
288	85r	10	19	0	y	i	y	i	letter	confirmed		
289	85r	10	20	0	NAV	de nauarre	NAV	de nauarre	nomenclator	confirmed		
290	85r	10	21	0	E	e	E	e	letter	confirmed		
291	85r	10	22	0	mu	t	mu	t	letter	confirmed		
292	85r	10	23	0	gam	q	gam	q	letter	confirmed		
293	85r	10	24	0	3	u	3	u	letter	confirmed		
294	85r	10	25	0	E	e	E	e	letter	confirmed		
295	85r	10	26	0	sp	o	sp	o	letter	confirmed		
296	85r	10	27	0	sl	n	sl	n	letter	confirmed		
297	85r	11	1	0	w	l	w	l	letter	confirmed		
298	85r	11	2	0	E	e	E	e	letter	confirmed		
299	85r	11	3	0	3	u	3	u	letter	confirmed		
300	85r	11	4	0	E	e	E	e	letter	confirmed		
301	85r	11	5	0	X	u	X	u	letter	confirmed		
302	85r	11	6	0	hh	l	hh	l	letter	confirmed		
303	85r	11	7	0	mu	t	mu	t	letter	confirmed		
304	85r	11	8	0	Om	s	Om	s	letter	confirmed		
305	85r	11	9	0	sp	o	sp	o	letter	confirmed		
306	85r	11	10	0	8	m	8	m	letter	confirmed		
307	85r	11	11	0	8	m	8	m	letter	confirmed		
308	85r	11	12	0	E	e	E	e	letter	confirmed		
309	85r	11	13	0	f	r	f	r	letter	confirmed		
310	85r	11	14	0	dia	d	dia	d	letter	confirmed		
311	85r	11	15	0	5	e	5	e	letter	confirmed		
312	85r	11	16	0	oo	s	oo	s	letter	confirmed		
313	85r	11	17	0	dc	a	dc	a	letter	confirmed		
314	85r	11	18	0	6b	p	6b	p	letter	confirmed		
315	85r	11	19	0	4h	a	4h	a	letter	confirmed		
316	85r	11	20	0	f	r	f	r	letter	confirmed		
317	85r	11	21	0	sp	o	sp	o	letter	confirmed		
318	85r	11	22	0	lp	ll	lp	ll	digraph	confirmed		
319	85r	11	23	0	E	e	E	e	letter	confirmed		
320	85r	11	24	0	67_null	[NULL]	67_null	[NULL]	null	confirmed		
321	85r	11	25	0	co_null	[NULL]	co_null	[NULL]	null	confirmed		
322	85r	11	26	0	c	c	c	c	letter	confirmed		
323	85r	11	27	0	E	e	E	e	letter	confirmed		
324	85r	11	28	0	oo	s	oo	s	letter	confirmed		
325	85r	11	29	0	N	t	N	t	letter	confirmed		
326	85r	12	1	0	c	c	c	c	letter	confirmed		
327	85r	12	2	0	o_h	h	o_h	h	letter	confirmed		
328	85r	12	3	0	sat	o	sat	o	letter	confirmed		
329	85r	12	4	0	oo	s	oo	s	letter	confirmed		
330	85r	12	5	0	E	e	E	e	letter	confirmed		
331	85r	12	6	0	9	b	9	b	letter	confirmed		
332	85r	12	7	0	7	i	7	i	letter	confirmed		
333	85r	12	8	0	E	e	E	e	letter	confirmed		
334	85r	12	9	0	sl	n	sl	n	letter	confirmed		
335	85r	12	10	0	T	d	T	d	letter	confirmed		
336	85r	12	11	0	E	e	E	e	letter	confirmed		
337	85r	12	12	0	hh	l	hh	l	letter	confirmed		
338	85r	12	13	0	7	i	7	i	letter	confirmed		
339	85r	12	14	0	c	c	c	c	letter	confirmed		
340	85r	12	15	0	dc	a	dc	a	letter	confirmed		
341	85r	12	16	0	N	t	N	t	letter	confirmed		
342	85r	12	17	0	E	e	E	e	letter	confirmed		
343	85r	12	18	0	car	a	car	a	letter	confirmed		
344	85r	12	19	0	N	t	N	t	letter	confirmed		
345	85r	12	20	0	sp	o	sp	o	letter	confirmed		
346	85r	12	21	0	3	u	3	u	letter	confirmed		
347	85r	12	22	0	c	c	c	c	letter	confirmed		
348	85r	12	23	0	o_h	h	o_h	h	letter	confirmed		
349	85r	12	24	0	E	e	E+f	er	letter	confirmed	omitted_final_letter	Infinitive final r (f) omitted in bare ink in a touche (= a toucher); 1584 gloss also writes atouche
350	85r	12	25	0	8	m	8	m	letter	confirmed		
351	85r	12	26	0	dc	a	dc	a	letter	confirmed		
352	85r	12	27	0	7	i	7	i	letter	confirmed		
353	85r	12	28	0	oo	s	oo	s	letter	confirmed		
354	85r	12	29	0	7	i	7	i	letter	confirmed		
355	85r	12	30	0	E	e	E	e	letter	confirmed		
356	85r	12	31	0	VOUS	uous	VOUS	uous	nomenclator	confirmed		
357	85r	13	1	0	T	d	T	d	letter	confirmed		
358	85r	13	2	0	sp	o	sp	o	letter	confirmed		
359	85r	13	3	0	sl	n	sl	n	letter	confirmed		
360	85r	13	4	0	3d	n	3d	n	letter	confirmed		
361	85r	13	5	0	E	e	E	e	letter	confirmed		
362	85r	13	6	0	4h	a	4h	a	letter	confirmed		
363	85r	13	7	0	dia	d	dia	d	letter	confirmed		
364	85r	13	8	0	3	u	3	u	letter	confirmed		
365	85r	13	9	0	iT	i	iT	i	letter	confirmed		
366	85r	13	10	0	oo	s	oo	s	letter	confirmed		
367	85r	13	11	0	dia	d	dia	d	letter	confirmed		
368	85r	13	12	0	E	e	E	e	letter	confirmed		
369	85r	13	13	0	mu	t	mu	t	letter	confirmed		
370	85r	13	14	0	sp	o	sp	o	letter	confirmed		
371	85r	13	15	0	3	u	3	u	letter	confirmed		
372	85r	13	16	0	N	t	N	t	letter	confirmed		
373	85r	13	17	0	ox_null	[NULL]	ox_null	[NULL]	null	confirmed		
374	85r	13	18	0	qls_null	[NULL]	qls_null	[NULL]	null	confirmed		
375	85r	13	19	0	c	c	c	c	letter	confirmed		
376	85r	13	20	0	dc	a	dc	a	letter	confirmed		
377	85r	13	21	0	f	r	f	r	letter	confirmed		
378	85r	13	22	0	T	d	T	d	letter	confirmed		
379	85r	13	23	0	y	i	y	i	letter	confirmed		
380	85r	13	24	0	c	c	c	c	letter	confirmed		
381	85r	13	25	0	Z	i	Z	i	letter	confirmed		
382	85r	13	26	0	dc	a	dc	a	letter	confirmed		
383	85r	13	27	0	6b	p	6b	p	letter	confirmed		
384	85r	13	28	0	E	e	E	e	letter	confirmed		
385	85r	13	29	0	3	u	3	u	letter	confirmed		
386	85r	14	1	0	T	d	T	d	letter	confirmed		
387	85r	14	2	0	E	e	E	e	letter	confirmed		
388	85r	14	3	0	7	i	7	i	letter	confirmed		
389	85r	14	4	0	sp	o	sp	o	letter	confirmed		
390	85r	14	5	0	3	u	3	u	letter	confirmed		
391	85r	14	6	0	f	r	f	r	letter	confirmed		
392	85r	14	7	0	Om	s	Om	s	letter	confirmed		
393	85r	14	8	0	hh	l	hh	l	letter	confirmed		
394	85r	14	9	0	E	e	E	e	letter	confirmed		
395	85r	14	10	0	T	d	T	d	letter	confirmed		
396	85r	14	11	0	Z	i	Z	i	letter	confirmed		
397	85r	14	12	0	c	c	c	c	letter	confirmed		
398	85r	14	13	0	mu	t	mu	t	letter	confirmed		
399	85r	14	14	0	dia	d	dia	d	letter	confirmed		
400	85r	14	15	0	4h	a	4h	a	letter	confirmed		
401	85r	14	16	0	3	u	3	u	letter	confirmed		
402	85r	14	17	0	9	b	9	b	letter	confirmed		
403	85r	14	18	0	E	e	E	e	letter	confirmed		
404	85r	14	19	0	mu	t	mu	t	letter	confirmed		
405	85r	14	20	0	5	e	5	e	letter	confirmed		
406	85r	14	21	0	f	r	f	r	letter	confirmed		
407	85r	14	22	0	inf	r	inf	r	letter	confirmed		
408	85r	14	23	0	E	e	E	e	letter	confirmed		
409	85r	14	24	0	Om	s	Om	s	letter	confirmed		
410	85r	14	25	0	E	e	E	e	letter	confirmed		
411	85r	14	26	0	f	r	f	r	letter	confirmed		
412	85r	14	27	0	4h	a	4h	a	letter	confirmed		
413	85r	14	28	0	f	r	f	r	letter	confirmed		
414	85r	14	29	0	E	e	E	e	letter	confirmed		
415	85r	14	30	0	c	c	c	c	letter	confirmed		
416	85r	14	31	0	o_h	h	o_h	h	letter	confirmed		
417	85r	14	32	0	E	e	E	e	letter	confirmed		
418	85r	14	33	0	f	r	f	r	letter	confirmed		
419	85r	14	34	0	c	c	c	c	letter	confirmed		
420	85r	14	35	0	o_h	h	o_h	h	letter	confirmed		
421	85r	14	36	0	E	e	E	e	letter	confirmed		
422	85r	15	1	0	ls	p	ls	p	letter	confirmed		
423	85r	15	2	0	sp	o	sp	o	letter	confirmed		
424	85r	15	3	0	3	u	3	u	letter	confirmed		
425	85r	15	4	0	f	r	f	r	letter	confirmed		
426	85r	15	5	0	oo	s	oo	s	letter	confirmed		
427	85r	15	6	0	c	c	c	c	letter	confirmed		
428	85r	15	7	0	dc	a	dc	a	letter	confirmed		
429	85r	15	8	0	3	u	3	u	letter	confirmed		
430	85r	15	9	0	sp	o	sp	o	letter	confirmed		
431	85r	15	10	0	7	i	7	i	letter	confirmed		
432	85r	15	11	0	f	r	f	r	letter	confirmed		
433	85r	15	12	0	Om	s	Om	s	letter	confirmed		
434	85r	15	13	0	7	i	7	i	letter	confirmed		
435	85r	15	14	0	hh	l	hh	l	letter	confirmed		
436	85r	15	15	0	c	c	c	c	letter	confirmed		
437	85r	15	16	0	sp	o	sp	o	letter	confirmed		
438	85r	15	17	0	sl	n	sl	n	letter	confirmed		
439	85r	15	18	0	N	t	N	t	letter	confirmed		
440	85r	15	19	0	7	i	7	i	letter	confirmed		
441	85r	15	20	0	sl	n	sl	n	letter	confirmed		
442	85r	15	21	0	3	u	3	u	letter	confirmed		
443	85r	15	22	0	E	e	E	e	letter	confirmed		
444	85r	15	23	0	5	e	5	e	letter	confirmed		
445	85r	15	24	0	sl	n	sl	n	letter	confirmed		
446	85r	15	25	0	c	c	c	c	letter	confirmed		
447	85r	15	26	0	E	e	E	e	letter	confirmed		
448	85r	15	27	0	oo	s	oo	s	letter	confirmed		
449	85r	15	28	0	N	t	N	t	letter	confirmed		
450	85r	15	29	0	E	e	E	e	letter	confirmed		
451	85r	16	1	0	3	u	3	u	letter	confirmed		
452	85r	16	2	0	sp	o	sp	o	letter	confirmed		
453	85r	16	3	0	hh	l	hh	l	letter	confirmed		
454	85r	16	4	0	X	u	X	u	letter	confirmed		
455	85r	16	5	0	sl	n	sl	n	letter	confirmed		
456	85r	16	6	0	N	t	N	t	letter	confirmed		
457	85r	16	7	0	E	e	E	e	letter	confirmed		
```

</details>
