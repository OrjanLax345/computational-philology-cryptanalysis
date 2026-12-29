# `targets/matignon1584c1/`: Complete 24-Line Bare-Ink Transcription & Reading of Marshal de Matignon's Dispatch (`BnF fr. 15567, f. 54r–v`, 29 January 1584)

Follow-up for `targets/matignon1584c1/` (`#4911` / `#4912`) using the exact unified ASCII shape-based token set of `targets/matignon1584c1/johansson/key.tsv` (incorporating 29 Dec 2026 maintainer review refinements `4d=pour`, `par2=par`, and `QUI2=qui`).

- **Manuscript:** `BnF, Département des Manuscrits, Français 15567, f. 54r–v` (old foliation `64` struck through; Gallica `ark:/12148/btv1b90639282`, IIIF views `f60` [right leaf = `f. 54r`] and `f61` [left leaf = `f. 54v`]).
- **Sender, Recipient & Date (6× bare-ink verified):** **Marshal Jacques II de Goyon de Matignon** (autograph subscription & signature on `f. 54v`) to **King Henry III** (*Sire, Vostre Majeste...*), dated **`A Bourdeaux ce xxixe Januier 1584`** (**29 January 1584** — corroborated stroke-for-stroke at 6× against Matignon's same-day companion letter to Catherine de' Medici on facing `f. 55r`, `A Bourx ce xxixe Januier 1584`, and `f. 54v` clear L09 references to royal letters of `xxje` and `xxe` January).
- **Extent & Status:** **Decoded** across both faces — **24 body cipher lines** (`f. 54r` L01–L19 + `f. 54v` L01–L05, which continues seamlessly across the page-bottom all-null filler line `f. 54r` L20!) plus **3 null-only boundary lines/segments** (`54r` L00 inline opener on clear L07, `54r` L20 26-token all-null line, `54v` L06 inline closer before clear text) = **`1063` bare-ink tokens** (`1025` cipher/code tokens + `38` null tokens; `0` blots), alongside all 17 clear-text opening, continuation, valediction, date, and signature lines (`C01`–`C17`). Over 85% of the 24 body cipher lines carries zero interlinear glosses (all partial 1584 glosses on `f. 54r` L01–L02, L09, L16–L18 are logged explicitly below). Raw unedited mechanical output is kept strictly separate from the cleaned 16th-century French reading and English translation.
- **Prior cryptanalytic work credited:** **Satoshi Tomokiyo** (*"French Ciphers during the Reigns of Charles IX and Henry III"*, Cryptiana `henryiii_Matignon1.png`, who first reconstructed `Matignon's Cipher-1` from `BnF fr. 15567 ff. 24, 54` and noted the all-null final line of `f. 54r`), **Brice Dudout** (`targets/matignon1584c1/siblings/`, partial test `E1` on `f. 54r` ll. 3–12, `44/83 = 53.0%` strict with `key_D.tsv`), **Viktor Kvant** (`targets/matignon1584c1/contributor_tydverk/`), and the unified `targets/matignon1584c1/johansson/key.tsv` (29 Dec 2026 review refinements from `#4911`/`#4912`).
- **Verified mechanical counts (programmatically generated):**
  - **Active key table (`key.tsv`):** **`82` active entries = `67` attested `>= 2×` + `15` singletons (`1×`)**, **`0` zero-occurrence entries** (`52` letters/digraphs + `10` nomenclator codes + `18` verified nulls + `2` unresolved/anomalous singletons `OV2` and `iT_x`).
  - **Strict unmodified received whole words:** **`240 / 256` (`93.8%`)** exact unmodified received whole words (`1139` raw non-space chars; **`1` unresolved nomenclator code** `OV2` after `Mr de` on `f. 54r` L18 and **`1` anomalous singleton slip** `iT_x` in `quil[?]` on `f. 54r` L13), excluding `12` bare-ink clerk-slip words (`lequil`, `tes`, `quilg`, `descuuers`, `sante`, `cestillon`, `uu`, `posse`, `may`, `soydat`, doubled `a`, `etre`), `1` anomalous slip (`quil[?]`), `1` scribal abbreviation (`lre`), `1` nomenclator article overlap (`le` in `au le roy`), and `1` unresolved singleton code (`[?]`).
- **Attribution & license:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — scoped MIT License for the original transcriptions, key table, token stream, verifier, and commentary (BnF scans and Tomokiyo table image excluded).

---

## Key Confirmations & Cross-Document Refinements

1. **Out-of-sample confirmation of all three `#4911`/`#4912` refinements (`targets/matignon1584c1/johansson/key.tsv`):**
   - `4d` = **`pour`** (`2/2`: `54r` L03 `pour sasseurer`, L15 `pour faire`).
   - `par2` = **`par`** (`1/1`: `54r` L02 `enuoye par le roy de nauarre`).
   - `QUI2` = **`qui`** (`5/5`: `54r` L12 `quilz ne bousgent`, L13 `et quil[?] lauertisent`, L18 `segur qui est`, L19 `en main qui ne se peult`, `54v` L04 `par qui il luy mandoit`).
2. **Cross-document confirmation of `o_h` = `h` (`confirmed`, `8/8` across 3 manuscripts, retroactively resolving `#2840`'s `o_slip`):**
   - The small plain unstroked oval (recorded as unresolved `o_slip` on `#2840` `f. 151v` L09 `c[o_h]eual`) reappears on `f. 54r` L06 pos 3 in `brant[o_h]ome` (spelled `branthome` with `pl`=`h` two lines earlier on L04) and `6/6` times glossed `h` on `BnF fr. 3255, f. 85r` (`chose` ×2, `lasche`, `atouche`, `recherche` ×2), giving **8/8 = `h` across 3 manuscripts** with `0` counterexamples.
3. **New/confirmed letter & digraph values:**
   - **`ft` = `f` (`3/3`, cursive crossed-`t` variant of `el` in `johansson/key.tsv`):** `54r` L15 `pour faire`, L17 `infailiblement` (glossed `infail` in 1584), L19 `fort empesche`.
   - **`4o` (Tomokiyo `f-r4`) = `ff` (`1×` on `f. 54r`, `2/2` across 2 manuscripts):** `54r` L10 `difficille`, jointly attested with `BnF fr. 3255, f. 85r` L03 `affin` (double-`f` digraph parallel to `rho`/`lp`=`ll` and `sh`=`ss`).
   - **`xk` = `x` (`4/4`)** in `preaulx` (×2), `perigueulx`, and the ciphered Roman numeral ordinal `w E xk X ^E 8 4h f oo` = **`le xue [XVe] mars`** (15 March, with superscript `E`!); **`xl` (`B`-loop) = `x` (`2/2`)** in `executer` (`54r` L06, `54v` L05, confirming `#2840` `f. 151r` L29).
   - **`6` = `m` (`6/6`) vs. `6b` = `p` (`14/14`)**, **`A` = `e` (`12/13` on `f. 54r–v`; `21/22` across 3 manuscripts)**, **`w3` = `par` (`5/5`)**, **`NAV` = `de nauarre` (`3/3`)**, **`e2` = `e` (`1×`)**, **`gu` = `u` (`3×`, incl. L15 `trouer` confirmed at 12×)**, **`ff` = `u` (`2×`)**, plus **18 verified nulls (`38` tokens)** anchored on the 26-token all-null line `54r` L20 (sharing `co_null`, `ox_null`, and `hh_null` with `BnF fr. 3255, f. 85r`).
4. **Two honest unresolved singletons:** `OV2` (double-barred oval on `54r` L18 after `Mr de`, before `Buzanual est retourne uers Segur`) and `iT_x` (crossed inverted-T on `54r` L13 pos 10 in `quil[?]`).

---

## Readings (Raw Unedited Mechanical Decode Strictly Separated from Cleaned French & Translation)

### 1. Raw Unedited Mechanical Decode (Zero Repairs, Word-Segmented — 256 Words)

```text
aprins par ung gentilhome lequil a de largent que ie luy baille mauertit il est enuoye par le roy de nauarre auecq letres de creance que iai ueues au conte de la rochefoucault pour sasseurer de luy et uers les sieurs de branthome la morye et preaulx et du bourdet la entreprinse de perigueulx laquele branthome a mise en auant et mande estre facille a executer mesmes que sil est besoing de trente compagnies de pied il les fera incontinent leuer par la morie et preaulx auquelz est mande de se tenir prestz quand lon tes aduertira que si lentreprise se troue difficille que lung des troys aille trouer le roy de nauarre mais au contraire que si elle est facille quilz ne bousgent de peur quilg ne soient descuuers et quil[?] lauertisent seulement il a escrit aussi a monferant lre prendre le gouernement de bragerac sante foy et cestillon a la cousture pour faire trouer que les eglises le xue mars a montauban ou il se doibt trouer et que auparauant uu au partir de la infailiblement il ira ueoir Mr de [?] buzanual est retourne uers segur qui est fort empesche de ce quil a en main qui ne se peult monter en tout que cent mil escus la contesse de guiche le posse au may tant quele peult ledit gentilhome ma dit auoir rencontre ung soydat que monferant enuoyoit a au le roy de nauarre par qui il luy mandoit auoir une entreprinse en main quil esperoit etre facille a executer iauertiz partout
```

### 2. Cleaned 16th-Century French Reading (Clear Text + Cipher)

[Ouverture en clair, f. 54r :] Sire, Vostre Majeste est si amplement informee des affaires de deca, tant par ce que Monsieur de Bellieure luy en a mande estant pres du Roy de Navarre que ce que luy ay escript maintenant de ce qu'il y a recongneu, que je n'y pourrois rien adjouster, fors la peyne et continuel travail en quoy les habitans de Bordeulx sont pour la grande garde qu'ilz sont contraintz de faire pour se garentir des surprinses que l'on brasse contre eulx. Ne voulant faillir a advertir Vostre Majeste de ce qui se faict presentement,

[Chiffre, f. 54r L01–L19 et f. 54v L01–L05 :] [j'ay] aprins par ung gentilhome — lequel a de l'argent que je luy baille — [qui] m'avertit [qu']il est envoye par le Roy de Navarre avecq letres de creance, que j'ai veues, au conte de La Rochefoucault pour s'asseurer de luy, et vers les sieurs de Branthome, La Morye et Preaulx et du Bourdet [pour] la entreprinse de Perigueulx, laquele Branthome a mise en avant et mande estre facille a executer, mesmes que s'il est besoing de trente compagnies de pied, il les fera incontinent lever par La Morie et Preaulx, auquelz est mande de se tenir prestz quand l'on [les] advertira : que si l'entreprise se trouve difficille, que l'ung des troys aille trouver le Roy de Navarre ; mais au contraire que si elle est facille, qu'ilz ne bousgent de peur qu'il[z] ne soient desc[o]uvers, et qu'il[z] l'avertisent seulement. Il a escrit aussi a Monferant l[ett]re [de] prendre le gouernement de Bragerac, Sa[i]nte-Foy et C[a]stillon a La Cousture [? ou : a la coustume], pour faire trouver que les eglises [se trouvent] le XVe mars a Montauban, ou il se doibt trouver, et que auparavant [ou] au partir de la infailiblement il ira veoir Mr de [CODE]. Buzanval est retourne vers Segur, qui est fort empesche de ce qu'il a en main qui ne se peult monter en tout que cent mil escus. La contesse de Guiche le pousse au ma[l] tant qu'elle peult. Ledit gentilhome m'a dit avoir rencontre ung so[l]dat que Monferant envoyoit au Roy de Navarre, par qui il luy mandoit avoir une entreprinse en main qu'il esperoit e[s]tre facille a executer. J'avertiz partout.

[Suite et cloture en clair, f. 54v :] Je viens de recevoir la lettre qu'il a pleu a Vostre Majeste me faire du XXIe du present, que aussy celle du XXe concernant le mandement de quelques compagnies de Vostre gendarmerie ; et suivant ce qu'il plaist a Vostre Majeste me commander par icelles, je n'obmetray rien de ce qui sera pour Vostre service. Sire, je supplie le Createur vous donner en tres parfaicte sante, tres bonne, tres longue et tres heureuse vie. A Bourdeaux ce XXIXe janvier 1584. Vostre treshumble et tresobeissant subiect et serviteur, Matignon.

### 3. English Translation

[Clear opening, f. 54r:] Sire, Your Majesty is so fully informed of affairs down here — both by what Monsieur de Bellièvre has written to you while staying with the King of Navarre and by what I have now written to you of what he observed there — that I could add nothing to it, save the hardship and ceaseless labor endured by the inhabitants of Bordeaux because of the heavy guard they are obliged to keep in order to protect themselves against the surprise attacks being plotted against them. Wishing not to fail to inform Your Majesty of what is presently taking place,

[Cipher, f. 54r L01–L19 and f. 54v L01–L05:] I have learned through a gentleman — who receives money that I give him — who warns me that he is being sent by the King of Navarre with letters of credence, which I have seen, to the Count of La Rochefoucauld to secure his allegiance, and to the Sieurs de Brantôme, La Morye, Préaulx, and du Bourdet concerning the enterprise against Périgueux, which Brantôme has proposed and reports to be easy to carry out; even declaring that if thirty foot companies are needed, he will raise them immediately through La Morye and Préaulx, who are instructed to hold themselves ready for when they are notified: that if the enterprise turns out to be difficult, one of the three should go find the King of Navarre; whereas on the contrary, if it is easy, they are not to stir for fear of being discovered, and should merely notify him. He has also written a letter to Montferrand [ordering him] to take over the government of Bergerac, Sainte-Foy, and Castillon at La Cousture [or: as usual, if a slip for coustume], in order to arrange for the [Reformed] churches [to assemble] on 15 March at Montauban, where he is to be present, and that beforehand or upon leaving there he will infallibly go to see Monsieur de [unresolved code]. Buzanval has returned to Ségur, who is greatly troubled because what he has in hand cannot amount in all to more than one hundred thousand écus. The Comtesse de Guiche [Diane d'Andoins, 'la belle Corisande'] pushes him toward mischief as much as she can. The said gentleman told me he met a soldier whom Montferrand was sending to the King of Navarre, by whom he was sending word that he had an enterprise in hand which he hoped would be easy to carry out. I am sending warnings everywhere.

[Clear continuation and closing, f. 54v:] I have just received the letter Your Majesty was pleased to send me dated the 21st of this month, as well as that of the 20th concerning the summons of several companies of your gendarmerie; and in accordance with what Your Majesty is pleased to command me therein, I shall omit nothing that may serve Your Majesty's service. Sire, I beseech the Creator to grant you, in most perfect health, a very good, very long, and very happy life. At Bordeaux, this 29th of January 1584. Your most humble and most obedient subject and servant, Matignon.

### 4. Diplomatic 6× Clear Text (`f. 54r` C01–C07 & `f. 54v` C08–C17) & Contemporary 1584 Glosses

- **`f. 54r` folio:** `54` beside struck-through `64`.
- **`f. 54r` clear opening (`C01`–`C07`):**
  - `C01`: `Sire / v[ost]re ma[jes]te est si amplement Informee des aff[air]es de deca, Tant par ce q[ue]`
  - `C02`: `monsieur de Bellieure luy en a mande estant pres du roy de na[uar]re / que ce`
  - `C03`: `que luy ay escript maintenant de ce quil y a recongneu, que Je ny`
  - `C04`: `pourrois rien adiouster fors la peyne & continuel trauail enquoy les`
  - `C05`: `habitans de Bordeulx sont po[ur] la grande garde quilz sont contraintz de`
  - `C06`: `faire pour se garentir des surprinses que lon brasse contre eulx`
  - `C07`: `Ne voulant faillir a aduertir v[ost]re ma[jes]te de ce [qui] sfaict p[rese]ntement [3 opening nulls]`
- **`f. 54v` clear continuation & closing (`C08`–`C17`):**
  - `C08`: `[3 closing nulls] Je viens de receuoir la l[ett]re q[u']il a pleu a v[ost]re ma[jes]te me faire du`
  - `C09`: `xxje du p[rese]nt / que aussy celle du xxe [con]cernant le mandem[en]t de quelques`
  - `C10`: `[con]pagnies de v[ost]re gendarmerie / Et suiuant ce q[u']il plaist a v[ost]re ma[jes]te`
  - `C11`: `me [con]mander par Icelles Je nobmetray rien de ce qui sera po[ur] v[ost]re`
  - `C12`: `seruice /`
  - `C13`: `Sire Je supplie le Createur vous donner en tres p[ar]faicte sante`
  - `C14`: `tres bonne tres longue & tres heureuse vie A Bourdeaux ce xxixe`
  - `C15`: `Januier 1584` *(underlined; crowned `BIBLIOTHEQUE ROYALE` stamp below)*
  - `C16`: `Vostre treshumble et tresobeissant [autograph]`
  - `C17`: `subiect et seruiteur / Matignon [autograph]`
- **Explicit 1584 interlinear glosses (`f. 54r` only; `f. 54v` is 100% unglossed):**
  - **`f. 54r` L01:** `a p r i n s` (over `car 6b f 7 3d Om`), `p[ar] u g e n t i l h o m m e` (over `w3 X sl 4 4 E 3d W y w pl sat lam E`), `l e q l` (over `hh 5 QUI w`), `a d e l a r g e n t` (over `dc dia E hh 4h f 4 E 3d N`), `q[ue] i e` (over `QU2 7 5`), with thin lighter-ink vertical word dividers `|` inserted between groups.
  - **`f. 54r` L02:** `l u y` (over `hh 3 a`), `b a i l l` (over `9 4h 7 lp 5`), `m a u e r t i t i l` (over `8 4h X E inf W 7 N 7 w`), and faint `e s t e n u o y e` (over `E Om N 5 3d X sat a E`).
  - **`f. 54r` L09:** `q u a n d` (tall looped `q` over `gam X 4h 3d dia`) and `l o n` (over `hh sat 3d`).
  - **`f. 54r` L16:** `p u n t a u b a n` / `m o n t a u b a n` (over `6 sat 3d N 4h w2 9 4h 3d`) and `o u i l` (over `sat X 7 hh`).
  - **`f. 54r` L17:** `q a u p a r a` (over `QUE dc X 6b 4h f dc X car`), `u u a u p a r t` (over `3 X 4h X w3 N 7`, confirming the clerk's bare-ink `3 X` = `uu` slip verbatim), `d e l a` (over `dia E hh 4h`), and `i n f a i l` (over `7 3d ft 4h iT w`, confirming `ft` = `f`).
  - **`f. 54r` L18:** `a n` (over `dc 3d` in `buzanual`), plus thin vertical word dividers `|` framing `est | retourne | uers | segur`.
  - **`f. 54r` bottom margin (below all-null line L20):** `mar mar sa` [or `mur mar sa`], written in the lighter gloss hand.
  - **Extent of glossing:** Roughly 85% of the 24 body cipher lines (`f. 54r` L03–L08, L10–L15, L19, and ALL 5 body cipher lines of `f. 54v` L01–L05) carries **zero** interlinear glosses.

---

<details>
<summary>Inline <code>key.tsv</code> (byte-identical, 82 active entries = 67 >= 2x + 15 singletons, 0 zero-occurrence)</summary>

```tsv
symbol	value	category	tomokiyo_ref	provenance	confidence	raw_count	repaired_count	shape_notes
4h	a	letter	a-r1 (hooked 4 / Jupiter)	tomokiyo_confirmed	confirmed	55	56	Hooked-top 4 (Jupiter-like)
car	a	letter	a-r2 (^)	tomokiyo_confirmed	confirmed	4	4	Caret / inverted V (aprins, la entreprinse, a montauban, auparauant)
dc	a	letter	a-r3 (double-barred cross)	tomokiyo_confirmed	confirmed	22	21	Double-barred vertical cross (a de largent, auecq, iai, branthome, a mise, auant, a executer, au, facille, aussi a, a la cousture, auparauant, buzanual, la contesse, mal, tant, ma dit, monferant, a au)
4d	pour	nomenclator	a-r5 (double-barred 4h, reclassified)	confirmed_johansson_key	confirmed	2	2	Double-barred Jupiter 4: 2/2 = pour on f.54r (L03 pour sasseurer, L15 pour faire), independently confirming targets/matignon1584c1/johansson/key.tsv (#4911/#4912)
9	b	letter	b-r1 (9)	tomokiyo_confirmed	confirmed	6	6	Tall descender 9 (6/6 = b: baille, bourdet, besoing, bousgent, montauban, infailiblement)
tri	b	letter	b-r2 (triangle)	tomokiyo_confirmed	confirmed	5	5	Triangle / Delta (branthome x2, bragerac, doibt, buzanual)
c	c	letter	c-r1 (angular c)	tomokiyo_confirmed	confirmed	24	24	Small angular c / vertical ticked stem
g	c	letter	c-r2 (circled g, uncertain)	tomokiyo_confirmed	confirmed	3	3	Plain curved lowercase g without 3-tail (L02 creance, L03 rochefoucault, f.54v L01 guiche)
dia	d	letter	d-r1 (diamond)	tomokiyo_confirmed	confirmed	26	26	Diamond / lozenge
T	d	letter	d-r2 (T)	tomokiyo_confirmed	confirmed	5	5	Capital T (L02 de, L09 mande, L10 des, f.54v L01 de)
E	e	letter	e-r1 (epsilon)	tomokiyo_confirmed	confirmed	148	148	Greek epsilon (including superscript E for ordinal -e in L16 xue)
5	e	letter	e-r2 (small 5/s)	tomokiyo_confirmed	confirmed	25	25	Small curved 5/s squiggle
A	e	letter	a-r4 (capital A, reclassified)	tomokiyo_reclassified	confirmed	13	12	Capital A: reads e 12/13 on f.54r-v (creance, ueues, se x3, gouernement, bragerac, et, trouer, infailiblement, contesse, executer; bare-ink slip in cestillon), confirming #2840 (8/8) and BnF fr. 3255 f.85r (1/1)
e2	e	letter	unlisted (cursive 2-shaped e)	f24r_confirmed_f54r	confirmed	1	1	Cursive 2/Z-shaped e (1x: f.54r L16 que les eglises), confirming #2838 f.24r L06
Y	f	letter	f-r1 (forked Y)	tomokiyo_confirmed	confirmed	8	8	Forked Y with cup-shaped top (rochefoucault, facille x3, fera, monferant x2, foy)
ft	f	letter	f-r2 (crossed curve / t-like f)	newly_resolved_f54r	confirmed	3	3	Compact crossed t-like f allograph (cursive variant of el in johansson/key.tsv): 3/3 = f on f.54r (L15 pour faire, L17 infailiblement [glossed infail], L19 fort empesche)
4o	ff	digraph	f-r4 (4o, listed under f)	tomokiyo_refined_ff	confirmed	1	1	Digraph 4o (Tomokiyo col f row 4): 1x on f.54r L10 difficille = double-f, jointly attested with BnF fr. 3255 f.85r L03 affin (2/2 = ff across 2 manuscripts; parallel to ll digraphs rho/lp and ss digraph sh)
4	g	letter	g-r1 (plain 4)	tomokiyo_confirmed	confirmed	16	15	Plain angular 4 without top hook (ung x2, gentilhome x2, largent, perigueulx, besoing, compagnies, lung, bousgent, gouernement, bragerac, eglises, segur, guiche; plus bare-ink slip in L12 quilg)
pl	h	letter	h-r1 (+)	tomokiyo_confirmed	confirmed	6	6	Cross / plus sign (gentilhome x2, rochefoucault, branthome L04, empesche, guiche)
o_h	h	letter	unlisted (small plain closed oval o)	confirmed_3mss	confirmed	1	1	Small plain unstroked closed oval o without sat ascender or QUI2 diagonal slash (recorded as unresolved o_slip in johansson/key.tsv on #2840 f.151v L09 cheual): 1x on f.54r L06 branthome, unified with 6/6 glossed attestations on BnF fr. 3255 f.85r (8/8 = h across 3 independent manuscripts, 0 counterexamples)
y	i	letter	i-r1 (cursive y)	tomokiyo_confirmed	confirmed	5	5	Cursive y (i/y: gentilhome, iai, incontinent, morie, difficille)
7	i	letter	i-r2 (7)	tomokiyo_confirmed	confirmed	53	53	Digit 7 (i/j)
iT	i	letter	i-r3 (inverted T)	tomokiyo_confirmed	confirmed	9	9	Inverted T (tenir, difficille, lauertisent, cestillon, doibt, infailiblement, enuoyoit, facille, iauertiz)
w	l	letter	l-r1 (omega)	tomokiyo_confirmed	confirmed	26	28	Omega / rounded w
hh	l	letter	l-r2 (# / tt)	tomokiyo_confirmed	confirmed	31	32	Compact double-cross / tt
rho	ll	digraph	l-r4 (rho-loop, listed as l)	tomokiyo_refined_ll	confirmed	1	1	Tall looped rho-like sign (1x: f.54r L06 facille), confirming #2838 and #2840
lp	ll	digraph	l-r5 (int+, listed as l)	tomokiyo_refined_ll	confirmed	7	7	Crossed integral sign (double-l: baille, difficille, aille, elle, facille x2, cestillon)
6	m	letter	p-r1 (plain 6, m in #2840 and f.54r-v)	cat2840_confirmed_f54r	confirmed	6	6	Smooth unhooked digit 6: 6/6 = m on f.54r-v (L06 mande, L07 mesmes, L16 montauban, L19 main, f.54v L01 mil, L03 monferant), confirming #2840
8	m	letter	m-r2 (8)	tomokiyo_confirmed	confirmed	19	19	Digit 8
lam	m	letter	m-r3 (lambda)	tomokiyo_confirmed	confirmed	4	4	Greek lambda (gentilhome x2, branthome x2)
3d	n	letter	n-r1 (three dots)	tomokiyo_confirmed	confirmed	54	54	Three-dot triangle
sl	n	letter	n-r2 (slashed H / //)	tomokiyo_confirmed	confirmed	15	15	Slanted double-bar / slashed H
sat	o	letter	o-r1 (Saturn/h3)	tomokiyo_confirmed	confirmed	40	42	Hooked Saturn-like o
sp	o	letter	o-r2 (spiral G)	tomokiyo_confirmed	confirmed	8	8	Spiral G-like o (rochefoucault, trouer, fort, tout, contesse, monferant, enuoyoit, partout)
6b	p	letter	p-r2 (hooked 6)	tomokiyo_confirmed	confirmed	14	14	Digit 6 with distinct top-right hook/flag (aprins, preaulx x2, entreprinse x2, compagnies, prestz, peur, prendre, auparauant, empesche, posse, peult, esperoit)
ls	p	letter	p-r3 (tall integral)	tomokiyo_confirmed	confirmed	4	4	Tall integral stroke (perigueulx, pied, lentreprise, peult)
gam	q	letter	q-r1 (gamma/q loop)	tomokiyo_confirmed	confirmed	3	3	Looped gamma/q (auecq, auquelz, quand)
f	r	letter	r-r1 (f)	tomokiyo_confirmed	confirmed	57	57	Crossed cursive f
inf	r	letter	r-r2 (infinity loop)	tomokiyo_confirmed	confirmed	19	19	Sideways figure-8 / double-loop with sweeping upper curl
oo	s	letter	s-r1 (o-o)	tomokiyo_confirmed	confirmed	43	43	Two linked small circles
Om	s	letter	s-r2 (capital Omega)	tomokiyo_confirmed	confirmed	14	14	Capital Greek Omega
sh	ss	digraph	s-r5 (capped cross, listed as s)	tomokiyo_refined_ss	confirmed	4	4	Capped cross/ankh sign (double-s: sasseurer, aussi, contesse, posse)
W	t	letter	t-r1 (box W)	tomokiyo_confirmed	confirmed	51	51	Three-pronged boxed W / Sha
N	t	letter	t-r2 (arched N / ||)	tomokiyo_confirmed	confirmed	34	33	Double-stemmed arched N
X	u	letter	u-r1 (hourglass X)	tomokiyo_confirmed	confirmed	46	46	Hourglass / crossed X (u/v, including Roman numeral V in L16 xue)
w2	u	letter	u-r2 (double wave)	tomokiyo_confirmed	confirmed	15	14	Double horizontal wave (u/v)
3	u	letter	u-r3 (3)	tomokiyo_confirmed	confirmed	7	6	Digit 3 (u/v: luy x2, uers x2, auecq, leuer, uu [glossed uu])
gu	u	letter	u-r4 (circled g, uncertain)	tomokiyo_confirmed	confirmed	3	3	Hooked-tail g/u (3/3 = u: L11 trouer, L14 gouernement, L15 trouer), confirming #2840
ff	u	letter	u-r5 (double-f / H)	tomokiyo_confirmed	confirmed	2	2	Double vertical crossed stroke (L10 troue, L17 trouer), confirming #2838 and #2840
xk	x	letter	x (blank in Tomokiyo)	cat2840_confirmed_f54r	confirmed	4	4	Straight-stemmed flat-capped b-like x: 4/4 on f.54r (L05 preaulx, L05 perigueulx, L08 preaulx, L16 Roman numeral X in xue [15e mars]), confirming #2840
xl	x	letter	x (blank in Tomokiyo)	cat2840_confirmed_f54r	confirmed	2	2	Stacked-loop B-like / ribbon-loop x: 2/2 on f.54r-v (L06 executer, f.54v L05 executer), confirming #2840 f.151r L29 executer
a	y	letter	y-r1 (lowercase a)	tomokiyo_confirmed	confirmed	10	8	Lowercase a (luy x3, enuoye, morye, troys, foy, enuoyoit; plus 2 bare-ink a-for-w slips in f.54v L02 may and L03 soydat)
g3	z	letter	z (blank in Tomokiyo)	f24r_cat2840_confirmed_f54r	confirmed	5	7	g with attached 3-tail (auquelz, prestz, quilz, buzanual, iauertiz)
w3	par	nomenclator	nulls-r1 (triple wave, reclassified)	tomokiyo_reclassified	confirmed	5	5	Triple wavy line: 5/5 = par on f.54r-v (L01 par ung, L08 par la morie, L17 partir, f.54v L04 par qui, L05 partout), absent from L20 null line
par2	par	nomenclator	unlisted (tall int + o loop)	confirmed_johansson_key	confirmed	1	1	Tall integral stroke with attached small loop: 1x on f.54r L02 par le roy de nauarre, independently confirming targets/matignon1584c1/johansson/key.tsv (#4911/#4912)
ROY	le roy	nomenclator	nomenclator (barred oval)	tomokiyo_confirmed	confirmed	3	3	Horizontally barred oval (3x on f.54r-v, all followed by NAV = de nauarre)
NAV	de nauarre	nomenclator	unlisted (+4 / +2+ suffix)	cat2840_confirmed_f54r	confirmed	3	3	Compound +4 / +2+ suffix immediately following ROY (3x: f.54r L02, L11, f.54v L03 = le roy de nauarre), confirming #2840
QUE	que	nomenclator	nomenclator (curly g)	tomokiyo_confirmed	confirmed	10	11	Curly g with horizontal bar
QU2	que	nomenclator	nomenclator (cup-Y / X)	tomokiyo_confirmed	confirmed	2	2	Horned/curled Y-like que variant (2x: f.54r L01 que ie [glossed q ie], L10 que lung)
QUI	qui	nomenclator	unlisted (curled B/3-loop)	f24r_cat2840_confirmed_f54r	confirmed	4	3	Curled B/3-loop sign (4x: L01 lequil [slip for que], L12 quilg, L19 quil, f.54v L04 quil)
QUI2	qui	nomenclator	unlisted (long diagonal slash + loop)	confirmed_johansson_key	confirmed	5	5	Small loop with long diagonal upper-left stroke: 5/5 = qui on f.54r-v (L12 quilz, L13 quil[?], L18 segur qui est, L19 main qui ne se peult, f.54v L04 par qui il), independently confirming targets/matignon1584c1/johansson/key.tsv (#4911/#4912)
MR	Mr	nomenclator	unlisted (open square box)	f24r_cat2840_confirmed_f54r	confirmed	1	1	Open square box (1x: f.54r L18 Mr de [?])
OV2	[?]	unresolved_code	unlisted (double-barred oval)	unresolved_singleton_f54r	unresolved	1	1	Oval with two parallel horizontal bars (1x: f.54r L18 after Mr de before Buzanval); unresolved singleton nomenclator code for a senior nobleman
iT_x	[?]	anomalous_slip	unlisted (crossed inverted T)	anomalous_clerk_slip_f54r	unresolved	1	0	Inverted T with middle crossbar (1x: f.54r L13 pos 10 in et quil[?] lauertisent where g3=z is expected); kept unresolved in raw decode
hh_null	[NULL]	null	f.54r L20 null #1 (wide bold #)	confirmed_null_f54r	confirmed	3	3	Large wide bold # null (L00 opener, L20 #1, f.54v L06 closer; also f.151r L01, f.24r L10, BnF fr. 3255 f.85r L02)
arr	[NULL]	null	f.54r L20 null #2 (feathered arrow)	confirmed_null_f54r	confirmed	2	2	Feathered right-pointing arrow null (L20 #2, f.54v L05 closer; also f.24r L01)
s_null	[NULL]	null	f.54r L20 null #3, #23 (s-null)	confirmed_null_f54r	confirmed	3	3	Tall s-like null paired before ox_null (L01 opener, L20 #3, L20 #23)
ox_null	[NULL]	null	f.54r L20 null #4, #12, #18, #24 (crossed loop)	confirmed_null_f54r	confirmed	5	5	Crossed fish/alpha loop null (L01 opener, L20 x4; also BnF fr. 3255 f.85r L13)
xx_null	[NULL]	null	f.54r L20 null #5 (crossed =)	confirmed_null_f54r	confirmed	3	3	Double-bar crossed X null (L00 opener, L20 #5, f.54v L05 closer)
sec_null	[NULL]	null	f.54r L20 null #6, #22 (section/8-curl)	confirmed_null_f54r	confirmed	3	3	Section-mark / stacked 8-curl null (L20 #6, L20 #22, f.54v L06 closer)
z_null	[NULL]	null	f.54r L20 null #7 (crossed Z)	confirmed_null_f54r	confirmed	1	1	Crossed italic Z null (L20 #7)
q_null	[NULL]	null	f.54r L20 null #8 (looped q-null)	confirmed_null_f54r	confirmed	1	1	Looped q-null (L20 #8; also f.151r L16, f.24r L01)
C	[NULL]	null	f.54r L20 null #9, #17, #26 (capital C)	confirmed_null_f54r	confirmed	4	4	Large capital C null (L01 opener, L20 x3; also f.24r L01, L06)
Ao	[NULL]	null	f.54r L20 null #10, #19 (digraph Ao)	confirmed_null_f54r	confirmed	2	2	Digraph Ao null (L20 #10, L20 #19; also f.151r L16, f.24r L12)
int_a_null	[NULL]	null	f.54r L20 null #11 (int+@)	confirmed_null_f54r	confirmed	1	1	Tall integral + spiral loop null (L20 #11)
co_null	[NULL]	null	f.54r L20 null #13 (6o / co pair)	confirmed_null_f54r	confirmed	1	1	Paired loop 6o/co null (L20 #13; also BnF fr. 3255 f.85r L01, L11)
M	[NULL]	null	f.54r L20 null #14, #25 (capital M)	confirmed_null_f54r	confirmed	2	2	Capital M null (L20 #14, L20 #25; also f.151r L17, f.24r L12)
o_bar_null	[NULL]	null	f.54r L20 null #15 (o|)	confirmed_null_f54r	confirmed	1	1	Small circle with vertical bar o| null (L20 #15)
v_null	[NULL]	null	f.54r L00 inline opener (tall V-hook)	confirmed_null_f54r	confirmed	1	1	Tall upright sweeping V-hook null closing clear L07 opener triad (L00 #3)
v_curl	[NULL]	null	f.54r L20 null #16 (curled v-tail)	confirmed_null_f54r	confirmed	2	2	Flat curled loop with sweeping right tail (L01 opener #1, L20 #16)
pl_o_pl	[NULL]	null	f.54r L20 null #20 (+o+)	confirmed_null_f54r	confirmed	1	1	Compound +o+ null (L20 #20; also f.24r L01)
bar_ooo	[NULL]	null	f.54r L20 null #21 (overbarred ooo)	confirmed_null_f54r	confirmed	2	2	Overbarred triple-circle ooo null (L20 #21, f.54v L06 closer)
```

</details>

<details>
<summary>Inline <code>tokens.tsv</code> (byte-identical, 1063 bare-ink tokens across f. 54r L00–L20 and f. 54v L01–L06)</summary>

```tsv
folio	line	pos	raw_ink	repaired_symbol	raw_decode	editorial_decode	slip_note
54r	0	1	hh_null	hh_null	[NULL]	[NULL]	
54r	0	2	xx_null	xx_null	[NULL]	[NULL]	
54r	0	3	v_null	v_null	[NULL]	[NULL]	
54r	1	1	v_curl	v_curl	[NULL]	[NULL]	
54r	1	2	C	C	[NULL]	[NULL]	
54r	1	3	s_null	s_null	[NULL]	[NULL]	
54r	1	4	ox_null	ox_null	[NULL]	[NULL]	
54r	1	5	car	car	a	a	
54r	1	6	6b	6b	p	p	
54r	1	7	f	f	r	r	
54r	1	8	7	7	i	i	
54r	1	9	3d	3d	n	n	
54r	1	10	Om	Om	s	s	
54r	1	11	w3	w3	par	par	
54r	1	12	X	X	u	u	
54r	1	13	sl	sl	n	n	
54r	1	14	4	4	g	g	
54r	1	15	4	4	g	g	
54r	1	16	E	E	e	e	
54r	1	17	3d	3d	n	n	
54r	1	18	W	W	t	t	
54r	1	19	y	y	i	i	
54r	1	20	w	w	l	l	
54r	1	21	pl	pl	h	h	
54r	1	22	sat	sat	o	o	
54r	1	23	lam	lam	m	m	
54r	1	24	E	E	e	e	
54r	1	25	hh	hh	l	l	
54r	1	26	5	5	e	e	
54r	1	27	QUI	QUE	qui	que	clerk_slip: bare-ink QUI for QUE in lequil (lequel); 1584 gloss reads leql
54r	1	28	w	w	l	l	
54r	1	29	dc	dc	a	a	
54r	1	30	dia	dia	d	d	
54r	1	31	E	E	e	e	
54r	1	32	hh	hh	l	l	
54r	1	33	4h	4h	a	a	
54r	1	34	f	f	r	r	
54r	1	35	4	4	g	g	
54r	1	36	E	E	e	e	
54r	1	37	3d	3d	n	n	
54r	1	38	N	N	t	t	
54r	1	39	QU2	QU2	que	que	
54r	1	40	7	7	i	i	
54r	1	41	5	5	e	e	
54r	2	1	hh	hh	l	l	
54r	2	2	3	3	u	u	
54r	2	3	a	a	y	y	
54r	2	4	9	9	b	b	
54r	2	5	4h	4h	a	a	
54r	2	6	7	7	i	i	
54r	2	7	lp	lp	ll	ll	
54r	2	8	5	5	e	e	
54r	2	9	8	8	m	m	
54r	2	10	4h	4h	a	a	
54r	2	11	X	X	u	u	
54r	2	12	E	E	e	e	
54r	2	13	inf	inf	r	r	
54r	2	14	W	W	t	t	
54r	2	15	7	7	i	i	
54r	2	16	N	N	t	t	
54r	2	17	7	7	i	i	
54r	2	18	w	w	l	l	
54r	2	19	E	E	e	e	
54r	2	20	Om	Om	s	s	
54r	2	21	N	N	t	t	
54r	2	22	5	5	e	e	
54r	2	23	3d	3d	n	n	
54r	2	24	X	X	u	u	
54r	2	25	sat	sat	o	o	
54r	2	26	a	a	y	y	
54r	2	27	E	E	e	e	
54r	2	28	par2	par2	par	par	
54r	2	29	ROY	ROY	le roy	le roy	
54r	2	30	NAV	NAV	de nauarre	de nauarre	
54r	2	31	dc	dc	a	a	
54r	2	32	3	3	u	u	
54r	2	33	E	E	e	e	
54r	2	34	c	c	c	c	
54r	2	35	gam	gam	q	q	
54r	2	36	hh	hh	l	l	
54r	2	37	5	5	e	e	
54r	2	38	W	W	t	t	
54r	2	39	f	f	r	r	
54r	2	40	E	E	e	e	
54r	2	41	oo	oo	s	s	
54r	2	42	T	T	d	d	
54r	2	43	E	E	e	e	
54r	2	44	g	g	c	c	
54r	2	45	f	f	r	r	
54r	2	46	E	E	e	e	
54r	3	1	4h	4h	a	a	
54r	3	2	3d	3d	n	n	
54r	3	3	c	c	c	c	
54r	3	4	A	A	e	e	
54r	3	5	QUE	QUE	que	que	
54r	3	6	7	7	i	i	
54r	3	7	dc	dc	a	a	
54r	3	8	y	y	i	i	
54r	3	9	X	X	u	u	
54r	3	10	5	5	e	e	
54r	3	11	w2	w2	u	u	
54r	3	12	A	A	e	e	
54r	3	13	oo	oo	s	s	
54r	3	14	4h	4h	a	a	
54r	3	15	w2	w2	u	u	
54r	3	16	c	c	c	c	
54r	3	17	sat	sat	o	o	
54r	3	18	sl	sl	n	n	
54r	3	19	W	W	t	t	
54r	3	20	5	5	e	e	
54r	3	21	dia	dia	d	d	
54r	3	22	E	E	e	e	
54r	3	23	hh	hh	l	l	
54r	3	24	4h	4h	a	a	
54r	3	25	f	f	r	r	
54r	3	26	sp	sp	o	o	
54r	3	27	g	g	c	c	
54r	3	28	pl	pl	h	h	
54r	3	29	E	E	e	e	
54r	3	30	Y	Y	f	f	
54r	3	31	sat	sat	o	o	
54r	3	32	X	X	u	u	
54r	3	33	c	c	c	c	
54r	3	34	4h	4h	a	a	
54r	3	35	w2	w2	u	u	
54r	3	36	hh	hh	l	l	
54r	3	37	W	W	t	t	
54r	3	38	4d	4d	pour	pour	
54r	3	39	oo	oo	s	s	
54r	3	40	4h	4h	a	a	
54r	3	41	sh	sh	ss	ss	
54r	3	42	E	E	e	e	
54r	3	43	X	X	u	u	
54r	3	44	f	f	r	r	
54r	4	1	5	5	e	e	
54r	4	2	inf	inf	r	r	
54r	4	3	dia	dia	d	d	
54r	4	4	E	E	e	e	
54r	4	5	hh	hh	l	l	
54r	4	6	X	X	u	u	
54r	4	7	a	a	y	y	
54r	4	8	E	E	e	e	
54r	4	9	W	W	t	t	
54r	4	10	3	3	u	u	
54r	4	11	5	5	e	e	
54r	4	12	f	f	r	r	
54r	4	13	oo	oo	s	s	
54r	4	14	hh	hh	l	l	
54r	4	15	5	5	e	e	
54r	4	16	oo	oo	s	s	
54r	4	17	oo	oo	s	s	
54r	4	18	7	7	i	i	
54r	4	19	E	E	e	e	
54r	4	20	X	X	u	u	
54r	4	21	f	f	r	r	
54r	4	22	Om	Om	s	s	
54r	4	23	dia	dia	d	d	
54r	4	24	E	E	e	e	
54r	4	25	tri	tri	b	b	
54r	4	26	f	f	r	r	
54r	4	27	4h	4h	a	a	
54r	4	28	3d	3d	n	n	
54r	4	29	W	W	t	t	
54r	4	30	pl	pl	h	h	
54r	4	31	sat	sat	o	o	
54r	4	32	lam	lam	m	m	
54r	4	33	E	E	e	e	
54r	4	34	hh	hh	l	l	
54r	4	35	4h	4h	a	a	
54r	4	36	8	8	m	m	
54r	4	37	sat	sat	o	o	
54r	4	38	f	f	r	r	
54r	4	39	a	a	y	y	
54r	4	40	E	E	e	e	
54r	4	41	E	E	e	e	
54r	4	42	N	N	t	t	
54r	4	43	6b	6b	p	p	
54r	4	44	f	f	r	r	
54r	4	45	E	E	e	e	
54r	4	46	4h	4h	a	a	
54r	4	47	X	X	u	u	
54r	4	48	hh	hh	l	l	
54r	5	1	xk	xk	x	x	
54r	5	2	E	E	e	e	
54r	5	3	W	W	t	t	
54r	5	4	dia	dia	d	d	
54r	5	5	X	X	u	u	
54r	5	6	9	9	b	b	
54r	5	7	sat	sat	o	o	
54r	5	8	w2	w2	u	u	
54r	5	9	f	f	r	r	
54r	5	10	dia	dia	d	d	
54r	5	11	E	E	e	e	
54r	5	12	W	W	t	t	
54r	5	13	w	w	l	l	
54r	5	14	car	car	a	a	
54r	5	15	E	E	e	e	
54r	5	16	3d	3d	n	n	
54r	5	17	N	N	t	t	
54r	5	18	inf	inf	r	r	
54r	5	19	E	E	e	e	
54r	5	20	6b	6b	p	p	
54r	5	21	f	f	r	r	
54r	5	22	7	7	i	i	
54r	5	23	3d	3d	n	n	
54r	5	24	oo	oo	s	s	
54r	5	25	E	E	e	e	
54r	5	26	T	T	d	d	
54r	5	27	E	E	e	e	
54r	5	28	ls	ls	p	p	
54r	5	29	E	E	e	e	
54r	5	30	f	f	r	r	
54r	5	31	7	7	i	i	
54r	5	32	4	4	g	g	
54r	5	33	w2	w2	u	u	
54r	5	34	E	E	e	e	
54r	5	35	X	X	u	u	
54r	5	36	hh	hh	l	l	
54r	5	37	xk	xk	x	x	
54r	5	38	hh	hh	l	l	
54r	5	39	4h	4h	a	a	
54r	5	40	QUE	QUE	que	que	
54r	5	41	hh	hh	l	l	
54r	5	42	E	E	e	e	
54r	5	43	tri	tri	b	b	
54r	5	44	inf	inf	r	r	
54r	5	45	dc	dc	a	a	
54r	6	1	3d	3d	n	n	
54r	6	2	N	N	t	t	
54r	6	3	o_h	o_h	h	h	
54r	6	4	sat	sat	o	o	
54r	6	5	lam	lam	m	m	
54r	6	6	E	E	e	e	
54r	6	7	dc	dc	a	a	
54r	6	8	8	8	m	m	
54r	6	9	7	7	i	i	
54r	6	10	oo	oo	s	s	
54r	6	11	E	E	e	e	
54r	6	12	5	5	e	e	
54r	6	13	3d	3d	n	n	
54r	6	14	4h	4h	a	a	
54r	6	15	w2	w2	u	u	
54r	6	16	dc	dc	a	a	
54r	6	17	sl	sl	n	n	
54r	6	18	N	N	t	t	
54r	6	19	E	E	e	e	
54r	6	20	N	N	t	t	
54r	6	21	6	6	m	m	
54r	6	22	4h	4h	a	a	
54r	6	23	3d	3d	n	n	
54r	6	24	dia	dia	d	d	
54r	6	25	E	E	e	e	
54r	6	26	5	5	e	e	
54r	6	27	oo	oo	s	s	
54r	6	28	N	N	t	t	
54r	6	29	f	f	r	r	
54r	6	30	E	E	e	e	
54r	6	31	Y	Y	f	f	
54r	6	32	4h	4h	a	a	
54r	6	33	c	c	c	c	
54r	6	34	7	7	i	i	
54r	6	35	rho	rho	ll	ll	
54r	6	36	E	E	e	e	
54r	6	37	dc	dc	a	a	
54r	6	38	E	E	e	e	
54r	6	39	xl	xl	x	x	
54r	6	40	5	5	e	e	
54r	6	41	c	c	c	c	
54r	6	42	X	X	u	u	
54r	6	43	W	W	t	t	
54r	6	44	E	E	e	e	
54r	6	45	inf	inf	r	r	
54r	7	1	6	6	m	m	
54r	7	2	E	E	e	e	
54r	7	3	oo	oo	s	s	
54r	7	4	8	8	m	m	
54r	7	5	5	5	e	e	
54r	7	6	Om	Om	s	s	
54r	7	7	QUE	QUE	que	que	
54r	7	8	oo	oo	s	s	
54r	7	9	7	7	i	i	
54r	7	10	hh	hh	l	l	
54r	7	11	E	E	e	e	
54r	7	12	Om	Om	s	s	
54r	7	13	N	N	t	t	
54r	7	14	9	9	b	b	
54r	7	15	E	E	e	e	
54r	7	16	oo	oo	s	s	
54r	7	17	sat	sat	o	o	
54r	7	18	7	7	i	i	
54r	7	19	3d	3d	n	n	
54r	7	20	4	4	g	g	
54r	7	21	dia	dia	d	d	
54r	7	22	E	E	e	e	
54r	7	23	W	W	t	t	
54r	7	24	f	f	r	r	
54r	7	25	E	E	e	e	
54r	7	26	3d	3d	n	n	
54r	7	27	N	N	t	t	
54r	7	28	5	5	e	e	
54r	7	29	c	c	c	c	
54r	7	30	sat	sat	o	o	
54r	7	31	8	8	m	m	
54r	7	32	6b	6b	p	p	
54r	7	33	4h	4h	a	a	
54r	7	34	4	4	g	g	
54r	7	35	3d	3d	n	n	
54r	7	36	7	7	i	i	
54r	7	37	E	E	e	e	
54r	7	38	oo	oo	s	s	
54r	7	39	dia	dia	d	d	
54r	7	40	E	E	e	e	
54r	7	41	ls	ls	p	p	
54r	7	42	7	7	i	i	
54r	7	43	E	E	e	e	
54r	7	44	dia	dia	d	d	
54r	8	1	7	7	i	i	
54r	8	2	w	w	l	l	
54r	8	3	hh	hh	l	l	
54r	8	4	5	5	e	e	
54r	8	5	oo	oo	s	s	
54r	8	6	Y	Y	f	f	
54r	8	7	E	E	e	e	
54r	8	8	f	f	r	r	
54r	8	9	4h	4h	a	a	
54r	8	10	7	7	i	i	
54r	8	11	3d	3d	n	n	
54r	8	12	c	c	c	c	
54r	8	13	sat	sat	o	o	
54r	8	14	sl	sl	n	n	
54r	8	15	N	N	t	t	
54r	8	16	y	y	i	i	
54r	8	17	3d	3d	n	n	
54r	8	18	E	E	e	e	
54r	8	19	sl	sl	n	n	
54r	8	20	W	W	t	t	
54r	8	21	w	w	l	l	
54r	8	22	E	E	e	e	
54r	8	23	3	3	u	u	
54r	8	24	E	E	e	e	
54r	8	25	f	f	r	r	
54r	8	26	w3	w3	par	par	
54r	8	27	hh	hh	l	l	
54r	8	28	4h	4h	a	a	
54r	8	29	8	8	m	m	
54r	8	30	sat	sat	o	o	
54r	8	31	f	f	r	r	
54r	8	32	y	y	i	i	
54r	8	33	E	E	e	e	
54r	8	34	E	E	e	e	
54r	8	35	W	W	t	t	
54r	8	36	6b	6b	p	p	
54r	8	37	f	f	r	r	
54r	8	38	E	E	e	e	
54r	8	39	4h	4h	a	a	
54r	8	40	X	X	u	u	
54r	8	41	hh	hh	l	l	
54r	8	42	xk	xk	x	x	
54r	8	43	dc	dc	a	a	
54r	8	44	X	X	u	u	
54r	9	1	gam	gam	q	q	
54r	9	2	w2	w2	u	u	
54r	9	3	E	E	e	e	
54r	9	4	hh	hh	l	l	
54r	9	5	g3	g3	z	z	
54r	9	6	E	E	e	e	
54r	9	7	Om	Om	s	s	
54r	9	8	W	W	t	t	
54r	9	9	8	8	m	m	
54r	9	10	4h	4h	a	a	
54r	9	11	3d	3d	n	n	
54r	9	12	T	T	d	d	
54r	9	13	E	E	e	e	
54r	9	14	dia	dia	d	d	
54r	9	15	5	5	e	e	
54r	9	16	Om	Om	s	s	
54r	9	17	A	A	e	e	
54r	9	18	N	N	t	t	
54r	9	19	E	E	e	e	
54r	9	20	3d	3d	n	n	
54r	9	21	iT	iT	i	i	
54r	9	22	inf	inf	r	r	
54r	9	23	6b	6b	p	p	
54r	9	24	f	f	r	r	
54r	9	25	E	E	e	e	
54r	9	26	Om	Om	s	s	
54r	9	27	W	W	t	t	
54r	9	28	g3	g3	z	z	
54r	9	29	gam	gam	q	q	
54r	9	30	X	X	u	u	
54r	9	31	4h	4h	a	a	
54r	9	32	3d	3d	n	n	
54r	9	33	dia	dia	d	d	
54r	9	34	hh	hh	l	l	
54r	9	35	sat	sat	o	o	
54r	9	36	3d	3d	n	n	
54r	9	37	N	hh	t	l	clerk_slip: bare-ink N (t) for hh (l) in tes (les)
54r	9	38	E	E	e	e	
54r	9	39	oo	oo	s	s	
54r	9	40	4h	4h	a	a	
54r	9	41	dia	dia	d	d	
54r	10	1	w2	w2	u	u	
54r	10	2	E	E	e	e	
54r	10	3	f	f	r	r	
54r	10	4	W	W	t	t	
54r	10	5	7	7	i	i	
54r	10	6	f	f	r	r	
54r	10	7	4h	4h	a	a	
54r	10	8	QUE	QUE	que	que	
54r	10	9	Om	Om	s	s	
54r	10	10	7	7	i	i	
54r	10	11	w	w	l	l	
54r	10	12	5	5	e	e	
54r	10	13	3d	3d	n	n	
54r	10	14	W	W	t	t	
54r	10	15	f	f	r	r	
54r	10	16	E	E	e	e	
54r	10	17	ls	ls	p	p	
54r	10	18	inf	inf	r	r	
54r	10	19	7	7	i	i	
54r	10	20	Om	Om	s	s	
54r	10	21	E	E	e	e	
54r	10	22	oo	oo	s	s	
54r	10	23	A	A	e	e	
54r	10	24	W	W	t	t	
54r	10	25	f	f	r	r	
54r	10	26	sat	sat	o	o	
54r	10	27	ff	ff	u	u	
54r	10	28	5	5	e	e	
54r	10	29	dia	dia	d	d	
54r	10	30	7	7	i	i	
54r	10	31	4o	4o	ff	ff	
54r	10	32	y	y	i	i	
54r	10	33	c	c	c	c	
54r	10	34	iT	iT	i	i	
54r	10	35	lp	lp	ll	ll	
54r	10	36	E	E	e	e	
54r	10	37	QU2	QU2	que	que	
54r	10	38	w	w	l	l	
54r	10	39	X	X	u	u	
54r	10	40	3d	3d	n	n	
54r	10	41	4	4	g	g	
54r	10	42	T	T	d	d	
54r	10	43	E	E	e	e	
54r	11	1	Om	Om	s	s	
54r	11	2	N	N	t	t	
54r	11	3	inf	inf	r	r	
54r	11	4	sat	sat	o	o	
54r	11	5	a	a	y	y	
54r	11	6	oo	oo	s	s	
54r	11	7	4h	4h	a	a	
54r	11	8	7	7	i	i	
54r	11	9	lp	lp	ll	ll	
54r	11	10	E	E	e	e	
54r	11	11	W	W	t	t	
54r	11	12	inf	inf	r	r	
54r	11	13	sat	sat	o	o	
54r	11	14	gu	gu	u	u	
54r	11	15	E	E	e	e	
54r	11	16	inf	inf	r	r	
54r	11	17	ROY	ROY	le roy	le roy	
54r	11	18	NAV	NAV	de nauarre	de nauarre	
54r	11	19	8	8	m	m	
54r	11	20	4h	4h	a	a	
54r	11	21	7	7	i	i	
54r	11	22	oo	oo	s	s	
54r	11	23	dc	dc	a	a	
54r	11	24	X	X	u	u	
54r	11	25	c	c	c	c	
54r	11	26	sat	sat	o	o	
54r	11	27	3d	3d	n	n	
54r	11	28	N	N	t	t	
54r	11	29	f	f	r	r	
54r	11	30	4h	4h	a	a	
54r	11	31	7	7	i	i	
54r	11	32	inf	inf	r	r	
54r	11	33	E	E	e	e	
54r	11	34	QUE	QUE	que	que	
54r	11	35	Om	Om	s	s	
54r	11	36	7	7	i	i	
54r	11	37	E	E	e	e	
54r	11	38	lp	lp	ll	ll	
54r	11	39	E	E	e	e	
54r	11	40	5	5	e	e	
54r	12	1	oo	oo	s	s	
54r	12	2	W	W	t	t	
54r	12	3	Y	Y	f	f	
54r	12	4	dc	dc	a	a	
54r	12	5	c	c	c	c	
54r	12	6	7	7	i	i	
54r	12	7	lp	lp	ll	ll	
54r	12	8	E	E	e	e	
54r	12	9	QUI2	QUI2	qui	qui	
54r	12	10	hh	hh	l	l	
54r	12	11	g3	g3	z	z	
54r	12	12	3d	3d	n	n	
54r	12	13	E	E	e	e	
54r	12	14	9	9	b	b	
54r	12	15	sat	sat	o	o	
54r	12	16	X	X	u	u	
54r	12	17	oo	oo	s	s	
54r	12	18	4	4	g	g	
54r	12	19	E	E	e	e	
54r	12	20	3d	3d	n	n	
54r	12	21	W	W	t	t	
54r	12	22	dia	dia	d	d	
54r	12	23	E	E	e	e	
54r	12	24	6b	6b	p	p	
54r	12	25	E	E	e	e	
54r	12	26	w2	w2	u	u	
54r	12	27	f	f	r	r	
54r	12	28	QUI	QUI	qui	qui	
54r	12	29	w	w	l	l	
54r	12	30	4	g3	g	z	clerk_slip: bare-ink plain 4 (g) for g3 (z) in quilg (quilz)
54r	12	31	sl	sl	n	n	
54r	12	32	E	E	e	e	
54r	12	33	Om	Om	s	s	
54r	12	34	sat	sat	o	o	
54r	12	35	7	7	i	i	
54r	12	36	E	E	e	e	
54r	12	37	3d	3d	n	n	
54r	12	38	W	W	t	t	
54r	12	39	dia	dia	d	d	
54r	12	40	E	E	e	e	
54r	12	41	oo	oo	s	s	
54r	12	42	c	c	c	c	
54r	13	1	w2	sat	u	o	clerk_slip: bare-ink w2 (u) for sat (o) in descuuers (descouers; same uu-for-ou clerk slip as L17 uu)
54r	13	2	X	X	u	u	
54r	13	3	E	E	e	e	
54r	13	4	f	f	r	r	
54r	13	5	oo	oo	s	s	
54r	13	6	5	5	e	e	
54r	13	7	N	N	t	t	
54r	13	8	QUI2	QUI2	qui	qui	
54r	13	9	w	w	l	l	
54r	13	10	iT_x	g3	[?]	z	anomalous_slip: bare-ink crossed inverted-T iT_x where g3 (z) is expected in quil[?] (quilz)
54r	13	11	hh	hh	l	l	
54r	13	12	4h	4h	a	a	
54r	13	13	X	X	u	u	
54r	13	14	E	E	e	e	
54r	13	15	f	f	r	r	
54r	13	16	N	N	t	t	
54r	13	17	iT	iT	i	i	
54r	13	18	oo	oo	s	s	
54r	13	19	E	E	e	e	
54r	13	20	3d	3d	n	n	
54r	13	21	W	W	t	t	
54r	13	22	oo	oo	s	s	
54r	13	23	5	5	e	e	
54r	13	24	w2	w2	u	u	
54r	13	25	hh	hh	l	l	
54r	13	26	E	E	e	e	
54r	13	27	8	8	m	m	
54r	13	28	E	E	e	e	
54r	13	29	3d	3d	n	n	
54r	13	30	W	W	t	t	
54r	13	31	7	7	i	i	
54r	13	32	hh	hh	l	l	
54r	13	33	4h	4h	a	a	
54r	13	34	E	E	e	e	
54r	13	35	oo	oo	s	s	
54r	13	36	c	c	c	c	
54r	13	37	f	f	r	r	
54r	13	38	7	7	i	i	
54r	13	39	N	N	t	t	
54r	13	40	4h	4h	a	a	
54r	13	41	X	X	u	u	
54r	13	42	sh	sh	ss	ss	
54r	13	43	7	7	i	i	
54r	13	44	dc	dc	a	a	
54r	14	1	8	8	m	m	
54r	14	2	sat	sat	o	o	
54r	14	3	3d	3d	n	n	
54r	14	4	Y	Y	f	f	
54r	14	5	E	E	e	e	
54r	14	6	f	f	r	r	
54r	14	7	4h	4h	a	a	
54r	14	8	sl	sl	n	n	
54r	14	9	W	W	t	t	
54r	14	10	w	w	l	l	
54r	14	11	inf	inf	r	r	
54r	14	12	E	E	e	e	
54r	14	13	6b	6b	p	p	
54r	14	14	f	f	r	r	
54r	14	15	5	5	e	e	
54r	14	16	sl	sl	n	n	
54r	14	17	dia	dia	d	d	
54r	14	18	f	f	r	r	
54r	14	19	E	E	e	e	
54r	14	20	w	w	l	l	
54r	14	21	E	E	e	e	
54r	14	22	4	4	g	g	
54r	14	23	sat	sat	o	o	
54r	14	24	gu	gu	u	u	
54r	14	25	E	E	e	e	
54r	14	26	inf	inf	r	r	
54r	14	27	3d	3d	n	n	
54r	14	28	E	E	e	e	
54r	14	29	8	8	m	m	
54r	14	30	A	A	e	e	
54r	14	31	sl	sl	n	n	
54r	14	32	W	W	t	t	
54r	14	33	dia	dia	d	d	
54r	14	34	E	E	e	e	
54r	14	35	tri	tri	b	b	
54r	14	36	f	f	r	r	
54r	14	37	4h	4h	a	a	
54r	14	38	4	4	g	g	
54r	14	39	A	A	e	e	
54r	14	40	f	f	r	r	
54r	14	41	4h	4h	a	a	
54r	14	42	c	c	c	c	
54r	14	43	oo	oo	s	s	
54r	14	44	4h	4h	a	a	
54r	15	1	sl	sl	n	n	
54r	15	2	N	N	t	t	
54r	15	3	E	E	e	e	
54r	15	4	Y	Y	f	f	
54r	15	5	sat	sat	o	o	
54r	15	6	a	a	y	y	
54r	15	7	A	A	e	e	
54r	15	8	N	N	t	t	
54r	15	9	c	c	c	c	
54r	15	10	A	4h	e	a	clerk_slip: bare-ink A (e) for a in cestillon (Castillon)
54r	15	11	oo	oo	s	s	
54r	15	12	W	W	t	t	
54r	15	13	iT	iT	i	i	
54r	15	14	lp	lp	ll	ll	
54r	15	15	sat	sat	o	o	
54r	15	16	3d	3d	n	n	
54r	15	17	dc	dc	a	a	
54r	15	18	w	w	l	l	
54r	15	19	4h	4h	a	a	
54r	15	20	c	c	c	c	
54r	15	21	sat	sat	o	o	
54r	15	22	w2	w2	u	u	
54r	15	23	oo	oo	s	s	
54r	15	24	N	N	t	t	
54r	15	25	X	X	u	u	
54r	15	26	inf	inf	r	r	
54r	15	27	E	E	e	e	
54r	15	28	4d	4d	pour	pour	
54r	15	29	ft	ft	f	f	
54r	15	30	4h	4h	a	a	
54r	15	31	7	7	i	i	
54r	15	32	f	f	r	r	
54r	15	33	E	E	e	e	
54r	15	34	N	N	t	t	
54r	15	35	inf	inf	r	r	
54r	15	36	sp	sp	o	o	
54r	15	37	gu	gu	u	u	
54r	15	38	A	A	e	e	
54r	15	39	f	f	r	r	
54r	16	1	QUE	QUE	que	que	
54r	16	2	hh	hh	l	l	
54r	16	3	e2	e2	e	e	
54r	16	4	oo	oo	s	s	
54r	16	5	E	E	e	e	
54r	16	6	4	4	g	g	
54r	16	7	w	w	l	l	
54r	16	8	7	7	i	i	
54r	16	9	Om	Om	s	s	
54r	16	10	E	E	e	e	
54r	16	11	oo	oo	s	s	
54r	16	12	w	w	l	l	
54r	16	13	E	E	e	e	
54r	16	14	xk	xk	x	x	
54r	16	15	X	X	u	u	
54r	16	16	E	E	e	e	
54r	16	17	8	8	m	m	
54r	16	18	4h	4h	a	a	
54r	16	19	f	f	r	r	
54r	16	20	oo	oo	s	s	
54r	16	21	car	car	a	a	
54r	16	22	6	6	m	m	
54r	16	23	sat	sat	o	o	
54r	16	24	3d	3d	n	n	
54r	16	25	N	N	t	t	
54r	16	26	4h	4h	a	a	
54r	16	27	w2	w2	u	u	
54r	16	28	9	9	b	b	
54r	16	29	4h	4h	a	a	
54r	16	30	3d	3d	n	n	
54r	16	31	sat	sat	o	o	
54r	16	32	X	X	u	u	
54r	16	33	7	7	i	i	
54r	16	34	hh	hh	l	l	
54r	16	35	oo	oo	s	s	
54r	16	36	E	E	e	e	
54r	16	37	dia	dia	d	d	
54r	16	38	sat	sat	o	o	
54r	16	39	iT	iT	i	i	
54r	16	40	tri	tri	b	b	
54r	16	41	W	W	t	t	
54r	16	42	W	W	t	t	
54r	16	43	f	f	r	r	
54r	16	44	sat	sat	o	o	
54r	17	1	ff	ff	u	u	
54r	17	2	E	E	e	e	
54r	17	3	f	f	r	r	
54r	17	4	E	E	e	e	
54r	17	5	W	W	t	t	
54r	17	6	QUE	QUE	que	que	
54r	17	7	dc	dc	a	a	
54r	17	8	X	X	u	u	
54r	17	9	6b	6b	p	p	
54r	17	10	4h	4h	a	a	
54r	17	11	f	f	r	r	
54r	17	12	dc	dc	a	a	
54r	17	13	X	X	u	u	
54r	17	14	car	car	a	a	
54r	17	15	3d	3d	n	n	
54r	17	16	N	N	t	t	
54r	17	17	3	sat	u	o	clerk_slip: bare-ink 3 (u) for sat (o) in uu (ou); 1584 gloss confirms bare-ink u u
54r	17	18	X	X	u	u	
54r	17	19	4h	4h	a	a	
54r	17	20	X	X	u	u	
54r	17	21	w3	w3	par	par	
54r	17	22	N	N	t	t	
54r	17	23	7	7	i	i	
54r	17	24	f	f	r	r	
54r	17	25	dia	dia	d	d	
54r	17	26	E	E	e	e	
54r	17	27	hh	hh	l	l	
54r	17	28	4h	4h	a	a	
54r	17	29	7	7	i	i	
54r	17	30	3d	3d	n	n	
54r	17	31	ft	ft	f	f	
54r	17	32	4h	4h	a	a	
54r	17	33	iT	iT	i	i	
54r	17	34	w	w	l	l	
54r	17	35	7	7	i	i	
54r	17	36	9	9	b	b	
54r	17	37	hh	hh	l	l	
54r	17	38	E	E	e	e	
54r	17	39	8	8	m	m	
54r	17	40	A	A	e	e	
54r	17	41	3d	3d	n	n	
54r	17	42	W	W	t	t	
54r	17	43	7	7	i	i	
54r	17	44	hh	hh	l	l	
54r	18	1	7	7	i	i	
54r	18	2	f	f	r	r	
54r	18	3	4h	4h	a	a	
54r	18	4	X	X	u	u	
54r	18	5	E	E	e	e	
54r	18	6	sat	sat	o	o	
54r	18	7	7	7	i	i	
54r	18	8	f	f	r	r	
54r	18	9	MR	MR	Mr	Mr	
54r	18	10	dia	dia	d	d	
54r	18	11	E	E	e	e	
54r	18	12	OV2	OV2	[?]	[?]	
54r	18	13	tri	tri	b	b	
54r	18	14	X	X	u	u	
54r	18	15	g3	g3	z	z	
54r	18	16	dc	dc	a	a	
54r	18	17	3d	3d	n	n	
54r	18	18	X	X	u	u	
54r	18	19	4h	4h	a	a	
54r	18	20	w	w	l	l	
54r	18	21	E	E	e	e	
54r	18	22	oo	oo	s	s	
54r	18	23	W	W	t	t	
54r	18	24	f	f	r	r	
54r	18	25	E	E	e	e	
54r	18	26	W	W	t	t	
54r	18	27	sat	sat	o	o	
54r	18	28	X	X	u	u	
54r	18	29	f	f	r	r	
54r	18	30	sl	sl	n	n	
54r	18	31	E	E	e	e	
54r	18	32	3	3	u	u	
54r	18	33	E	E	e	e	
54r	18	34	inf	inf	r	r	
54r	18	35	oo	oo	s	s	
54r	18	36	oo	oo	s	s	
54r	18	37	E	E	e	e	
54r	18	38	4	4	g	g	
54r	18	39	X	X	u	u	
54r	18	40	f	f	r	r	
54r	18	41	QUI2	QUI2	qui	qui	
54r	18	42	E	E	e	e	
54r	18	43	oo	oo	s	s	
54r	18	44	W	W	t	t	
54r	19	1	ft	ft	f	f	
54r	19	2	sp	sp	o	o	
54r	19	3	f	f	r	r	
54r	19	4	N	N	t	t	
54r	19	5	E	E	e	e	
54r	19	6	8	8	m	m	
54r	19	7	6b	6b	p	p	
54r	19	8	E	E	e	e	
54r	19	9	oo	oo	s	s	
54r	19	10	c	c	c	c	
54r	19	11	pl	pl	h	h	
54r	19	12	E	E	e	e	
54r	19	13	dia	dia	d	d	
54r	19	14	E	E	e	e	
54r	19	15	c	c	c	c	
54r	19	16	E	E	e	e	
54r	19	17	QUI	QUI	qui	qui	
54r	19	18	hh	hh	l	l	
54r	19	19	4h	4h	a	a	
54r	19	20	E	E	e	e	
54r	19	21	3d	3d	n	n	
54r	19	22	6	6	m	m	
54r	19	23	4h	4h	a	a	
54r	19	24	7	7	i	i	
54r	19	25	3d	3d	n	n	
54r	19	26	QUI2	QUI2	qui	qui	
54r	19	27	3d	3d	n	n	
54r	19	28	E	E	e	e	
54r	19	29	oo	oo	s	s	
54r	19	30	A	A	e	e	
54r	19	31	ls	ls	p	p	
54r	19	32	E	E	e	e	
54r	19	33	X	X	u	u	
54r	19	34	w	w	l	l	
54r	19	35	W	W	t	t	
54r	19	36	8	8	m	m	
54r	19	37	sat	sat	o	o	
54r	19	38	3d	3d	n	n	
54r	19	39	N	N	t	t	
54r	19	40	E	E	e	e	
54r	19	41	f	f	r	r	
54r	19	42	E	E	e	e	
54r	19	43	sl	sl	n	n	
54r	20	1	hh_null	hh_null	[NULL]	[NULL]	
54r	20	2	arr	arr	[NULL]	[NULL]	
54r	20	3	s_null	s_null	[NULL]	[NULL]	
54r	20	4	ox_null	ox_null	[NULL]	[NULL]	
54r	20	5	xx_null	xx_null	[NULL]	[NULL]	
54r	20	6	sec_null	sec_null	[NULL]	[NULL]	
54r	20	7	z_null	z_null	[NULL]	[NULL]	
54r	20	8	q_null	q_null	[NULL]	[NULL]	
54r	20	9	C	C	[NULL]	[NULL]	
54r	20	10	Ao	Ao	[NULL]	[NULL]	
54r	20	11	int_a_null	int_a_null	[NULL]	[NULL]	
54r	20	12	ox_null	ox_null	[NULL]	[NULL]	
54r	20	13	co_null	co_null	[NULL]	[NULL]	
54r	20	14	M	M	[NULL]	[NULL]	
54r	20	15	o_bar_null	o_bar_null	[NULL]	[NULL]	
54r	20	16	v_curl	v_curl	[NULL]	[NULL]	
54r	20	17	C	C	[NULL]	[NULL]	
54r	20	18	ox_null	ox_null	[NULL]	[NULL]	
54r	20	19	Ao	Ao	[NULL]	[NULL]	
54r	20	20	pl_o_pl	pl_o_pl	[NULL]	[NULL]	
54r	20	21	bar_ooo	bar_ooo	[NULL]	[NULL]	
54r	20	22	sec_null	sec_null	[NULL]	[NULL]	
54r	20	23	s_null	s_null	[NULL]	[NULL]	
54r	20	24	ox_null	ox_null	[NULL]	[NULL]	
54r	20	25	M	M	[NULL]	[NULL]	
54r	20	26	C	C	[NULL]	[NULL]	
54v	1	1	W	W	t	t	
54v	1	2	sp	sp	o	o	
54v	1	3	X	X	u	u	
54v	1	4	N	N	t	t	
54v	1	5	QUE	QUE	que	que	
54v	1	6	c	c	c	c	
54v	1	7	E	E	e	e	
54v	1	8	3d	3d	n	n	
54v	1	9	W	W	t	t	
54v	1	10	6	6	m	m	
54v	1	11	7	7	i	i	
54v	1	12	w	w	l	l	
54v	1	13	E	E	e	e	
54v	1	14	oo	oo	s	s	
54v	1	15	c	c	c	c	
54v	1	16	X	X	u	u	
54v	1	17	oo	oo	s	s	
54v	1	18	w	w	l	l	
54v	1	19	dc	dc	a	a	
54v	1	20	c	c	c	c	
54v	1	21	sp	sp	o	o	
54v	1	22	3d	3d	n	n	
54v	1	23	W	W	t	t	
54v	1	24	E	E	e	e	
54v	1	25	sh	sh	ss	ss	
54v	1	26	A	A	e	e	
54v	1	27	T	T	d	d	
54v	1	28	E	E	e	e	
54v	1	29	4	4	g	g	
54v	1	30	X	X	u	u	
54v	1	31	7	7	i	i	
54v	1	32	g	g	c	c	
54v	1	33	pl	pl	h	h	
54v	1	34	E	E	e	e	
54v	1	35	w	w	l	l	
54v	1	36	E	E	e	e	
54v	1	37	6b	6b	p	p	
54v	1	38	sat	sat	o	o	
54v	1	39	sh	sh	ss	ss	
54v	1	40	5	5	e	e	
54v	2	1	4h	4h	a	a	
54v	2	2	X	X	u	u	
54v	2	3	8	8	m	m	
54v	2	4	dc	dc	a	a	
54v	2	5	a	w	y	l	clerk_slip: bare-ink cursive a (y) for w (l) in may (au mal)
54v	2	6	N	N	t	t	
54v	2	7	dc	dc	a	a	
54v	2	8	3d	3d	n	n	
54v	2	9	W	W	t	t	
54v	2	10	QUE	QUE	que	que	
54v	2	11	w	w	l	l	
54v	2	12	E	E	e	e	
54v	2	13	6b	6b	p	p	
54v	2	14	E	E	e	e	
54v	2	15	w2	w2	u	u	
54v	2	16	w	w	l	l	
54v	2	17	N	N	t	t	
54v	2	18	w	w	l	l	
54v	2	19	E	E	e	e	
54v	2	20	dia	dia	d	d	
54v	2	21	7	7	i	i	
54v	2	22	W	W	t	t	
54v	2	23	4	4	g	g	
54v	2	24	E	E	e	e	
54v	2	25	sl	sl	n	n	
54v	2	26	W	W	t	t	
54v	2	27	7	7	i	i	
54v	2	28	w	w	l	l	
54v	2	29	pl	pl	h	h	
54v	2	30	sat	sat	o	o	
54v	2	31	lam	lam	m	m	
54v	2	32	E	E	e	e	
54v	2	33	8	8	m	m	
54v	2	34	dc	dc	a	a	
54v	2	35	dia	dia	d	d	
54v	2	36	7	7	i	i	
54v	2	37	W	W	t	t	
54v	2	38	4h	4h	a	a	
54v	2	39	X	X	u	u	
54v	2	40	sat	sat	o	o	
54v	2	41	7	7	i	i	
54v	2	42	f	f	r	r	
54v	2	43	f	f	r	r	
54v	2	44	E	E	e	e	
54v	2	45	3d	3d	n	n	
54v	3	1	c	c	c	c	
54v	3	2	sat	sat	o	o	
54v	3	3	3d	3d	n	n	
54v	3	4	W	W	t	t	
54v	3	5	f	f	r	r	
54v	3	6	E	E	e	e	
54v	3	7	X	X	u	u	
54v	3	8	3d	3d	n	n	
54v	3	9	4	4	g	g	
54v	3	10	oo	oo	s	s	
54v	3	11	sat	sat	o	o	
54v	3	12	a	w	y	l	clerk_slip: bare-ink cursive a (y) for w (l) in soydat (soldat)
54v	3	13	dia	dia	d	d	
54v	3	14	4h	4h	a	a	
54v	3	15	N	N	t	t	
54v	3	16	QUE	QUE	que	que	
54v	3	17	6	6	m	m	
54v	3	18	sp	sp	o	o	
54v	3	19	3d	3d	n	n	
54v	3	20	Y	Y	f	f	
54v	3	21	E	E	e	e	
54v	3	22	inf	inf	r	r	
54v	3	23	dc	dc	a	a	
54v	3	24	3d	3d	n	n	
54v	3	25	W	W	t	t	
54v	3	26	E	E	e	e	
54v	3	27	sl	sl	n	n	
54v	3	28	X	X	u	u	
54v	3	29	sat	sat	o	o	
54v	3	30	a	a	y	y	
54v	3	31	sp	sp	o	o	
54v	3	32	iT	iT	i	i	
54v	3	33	W	W	t	t	
54v	3	34	dc	[DEL]	a	[DEL]	clerk_slip: doubled preposition dc (a) before 4h X (au) in a au le roy de nauarre
54v	3	35	4h	4h	a	a	
54v	3	36	X	X	u	u	
54v	3	37	ROY	ROY	le roy	le roy	
54v	3	38	NAV	NAV	de nauarre	de nauarre	
54v	4	1	w3	w3	par	par	
54v	4	2	QUI2	QUI2	qui	qui	
54v	4	3	7	7	i	i	
54v	4	4	hh	hh	l	l	
54v	4	5	w	w	l	l	
54v	4	6	3	3	u	u	
54v	4	7	a	a	y	y	
54v	4	8	8	8	m	m	
54v	4	9	4h	4h	a	a	
54v	4	10	3d	3d	n	n	
54v	4	11	dia	dia	d	d	
54v	4	12	sat	sat	o	o	
54v	4	13	7	7	i	i	
54v	4	14	N	N	t	t	
54v	4	15	4h	4h	a	a	
54v	4	16	X	X	u	u	
54v	4	17	sat	sat	o	o	
54v	4	18	7	7	i	i	
54v	4	19	f	f	r	r	
54v	4	20	X	X	u	u	
54v	4	21	3d	3d	n	n	
54v	4	22	E	E	e	e	
54v	4	23	E	E	e	e	
54v	4	24	3d	3d	n	n	
54v	4	25	W	W	t	t	
54v	4	26	inf	inf	r	r	
54v	4	27	E	E	e	e	
54v	4	28	6b	6b	p	p	
54v	4	29	f	f	r	r	
54v	4	30	7	7	i	i	
54v	4	31	3d	3d	n	n	
54v	4	32	oo	oo	s	s	
54v	4	33	E	E	e	e	
54v	4	34	E	E	e	e	
54v	4	35	sl	sl	n	n	
54v	4	36	8	8	m	m	
54v	4	37	4h	4h	a	a	
54v	4	38	7	7	i	i	
54v	4	39	3d	3d	n	n	
54v	4	40	QUI	QUI	qui	qui	
54v	4	41	hh	hh	l	l	
54v	4	42	E	E	e	e	
54v	4	43	oo	oo	s	s	
54v	4	44	6b	6b	p	p	
54v	4	45	E	E	e	e	
54v	4	46	f	f	r	r	
54v	5	1	sat	sat	o	o	
54v	5	2	7	7	i	i	
54v	5	3	W	W	t	t	
54v	5	4	E	E	e	e	
54v	5	5	W	W	t	t	
54v	5	6	inf	inf	r	r	
54v	5	7	E	E	e	e	
54v	5	8	Y	Y	f	f	
54v	5	9	4h	4h	a	a	
54v	5	10	c	c	c	c	
54v	5	11	iT	iT	i	i	
54v	5	12	lp	lp	ll	ll	
54v	5	13	E	E	e	e	
54v	5	14	dc	dc	a	a	
54v	5	15	5	5	e	e	
54v	5	16	xl	xl	x	x	
54v	5	17	A	A	e	e	
54v	5	18	c	c	c	c	
54v	5	19	X	X	u	u	
54v	5	20	W	W	t	t	
54v	5	21	E	E	e	e	
54v	5	22	f	f	r	r	
54v	5	23	7	7	i	i	
54v	5	24	4h	4h	a	a	
54v	5	25	w2	w2	u	u	
54v	5	26	E	E	e	e	
54v	5	27	f	f	r	r	
54v	5	28	W	W	t	t	
54v	5	29	iT	iT	i	i	
54v	5	30	g3	g3	z	z	
54v	5	31	w3	w3	par	par	
54v	5	32	N	N	t	t	
54v	5	33	sp	sp	o	o	
54v	5	34	X	X	u	u	
54v	5	35	W	W	t	t	
54v	5	36	xx_null	xx_null	[NULL]	[NULL]	
54v	5	37	arr	arr	[NULL]	[NULL]	
54v	6	1	sec_null	sec_null	[NULL]	[NULL]	
54v	6	2	bar_ooo	bar_ooo	[NULL]	[NULL]	
54v	6	3	hh_null	hh_null	[NULL]	[NULL]	
```

</details>
