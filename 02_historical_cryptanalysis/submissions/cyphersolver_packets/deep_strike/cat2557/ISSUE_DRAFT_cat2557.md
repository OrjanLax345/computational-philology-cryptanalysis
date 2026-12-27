# Cat #2557: Decipherment of Piero Capponi's "La Ciffera di Cappone" (ASF MAP XLIII doc. 14, 25 June 1486 & Glossed Sister doc. 4, 5 July 1486)

**Attribution:** Google Gemini (via Google Antigravity)
**License:** MIT License (scoped to original transcriptions, `key.tsv`, `cat2557_verified.json`, `verify_cat2557.py`, and analytical commentary; ASFi manuscript scans are NOT redistributed; Gabbrielli Vol. 1 Key 24 is CC0 1.0 via Yale Dataverse).
**Targets:**
- **Cat #2557 (Primary, 100% Bare):** Archivio di Stato di Firenze (ASFi), *Mediceo avanti il Principato* (MAP), filza XLIII, doc. 14 (cc. 32r-33v), **25 June 1486** (docket **28 June 1486**), Piero Capponi to Lorenzo de' Medici ([viewer id 56237](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=56237), image positions 50-53).
- **Sister Letter (Partially Glossed on L01-L02 only; L03-L14 Bare):** ASFi MAP, filza XLIII, doc. 4 (cc. 12r-12v), **5 July 1486** (docket **9 July 1486**), Piero Capponi to Lorenzo de' Medici (image positions 20-21).
- **External Zero-DOF Reference Key Sheet:** Gabbrielli Vol. 1, **Key 24** (*an. 1486, Capponius Petrus, Carteg. de' X di Balia Filze N. 37*), Yale Dataverse [`doi:10.60600/YU/XKVOWE`](https://doi.org/10.60600/YU/XKVOWE) (Ilardi reel 58, frame `58-28`, [datafile 7993](https://dataverse.yale.edu/api/access/datafile/7993), CC0 1.0).

---

## Summary, Prior-Art Sweep & Honest Status Classification

- **Openness & Prior Art:** Checked `catalogue.json`, open/closed issues and PRs, `targets/`, DECODE, Tomokiyo, and printed editions (Pontieri 1964 prints only the contemporaneously glossed MAP XLIII docs. 6 and 13). Neither Cat #2557 (MAP XLIII doc. 14) nor MAP XLIII doc. 4 has a published decipherment or key sheet. Prior repository contributions credited: Brice Dudout (`#610`, Gabbrielli Vol. 1 heading index), Malcolm McBratney (PR `#1178`, negative check showing Keys 22/24 alone do not directly decode doc. 14), PR `#1364`/`#1378` (date correction on `c. 33r`), and `fauxnatty` (`targets/lorenzo1485`, Gabbrielli Key 24 digitization).
- **Core Structural Breakthrough:** Both MAP XLIII doc. 14 (`#2557`) and doc. 4 carry explicit colophons stating they are written in *"la Ciffera di Cappone"* (*"Mandate per luj et fateuela dare"*). Aligning the full 140-character contemporary interlinear gloss on Doc. 4 (`12r_L01` and `12r_L02` left) reveals that **"La Ciffera di Cappone" is a direct sister/predecessor variant of Gabbrielli Vol. 1 Key 24 (`sheet_58_28`)**:
  - **Inherited verbatim from Gabbrielli Key 24 (`60` active entries):** consonants (`p=f, tri=g, &=m, uu=n, yb=p, n=r, s=s, 6~=t`), doubles & clusters (`m^a=nn, 10~=ss, tt=tt, cr=cr, x6=gl, M=gr, pp=pr, ss=tr`), and 44 CV syllables (`u^o=be, u^a=bu, +=ca, *=ce, 1=ci, co=co, 3~=cu, m^o=da, f=de, 8=di, c^o=du, 9=fa, r=fe, m^e=fo, n^o=fu, g-=go, y^a=la, c^e=ma, o-=me, v~=mi, 5^1=mo, m^1=na, c^w=ne, 7^m=ni, 8^o=no, 5~=nu, 3^a=pa, z^m=pe, 9^n=pi, 1^a=po, 4~=pu, g^a=qua, 8^v=re, a=ri, 3^m=ro, g^s=si, 8^w=ta, a^n=te, ob=ti, hb=tu, x^u=va, x^o=vi, ==za, zi=zi`).
  - **Swapped / Cappone-specific signs (`26` active entries, proven on Doc. 4 gloss/bare and cross-folio `#2557`):** the 5 vowels (7 signs: `4/4c/Sloop=a`, `o=e`, `b=i`, `Qo=o`, `ff=u`), 5 consonants (`x=l`, `++=c`, `h=h`, `q=q`, `Odot=z`), 2 doubles/clusters (`HH=ll`, `6=st`), and 10 Cappone syllable variants (12 signs: `z=co`, `do=do`, `K=la`, `capF/capG/q-=le`, `5=lu`, `capB=na`, `5^m=sa`, `20~=so`, `n^a=to`, `x^~=xi`; `7 + 5 + 2 + 12 = 26`).
- **Key Paleographic Resolutions (4x Bare-Ink Audit):**
  - **`4c = a` (cursive one-stroke `4`):** Explains why angular digit `4` drops to 0% after `c. 32r` L10 — the clerk shifts mid-page to the looped one-stroke Florentine `4` (visually identical to the `4` in `1486` on both verso dockets `c. 12v` and `c. 33v`), directly attested in `quanto` (`q ff 4c uu n^a`), `quando` (`q ff 4c uu do`), `della` (`f HH 4c`), `per hauere` (`z^m n h 4c ff o 8^v`), and `solleuato` (`20~ HH o ff 4c n^a`, `33r_L10`).
  - **`K = la`:** Independently confirmed across both letters (`l'altro` Doc. 4 L03; `quatro mila cinquecento`, `trenta mila`, `dodici mila`, `uenti mila`, `tre mila`, `dimenticato la guerra`, `la promessa`, `la pace`, `la fame`, `la quale`, `ne una ne l'altra`).
  - **`HH = ll`:** Independently confirmed across both letters (`a quello ui` Doc. 4 L11; `ma quello`, `di quello`, `quello` `32r_L11`, `della`, `dello`, `nelle`, `allui` `32v_L22`, `solleuato` `33r_L10`, `sollecitano` `33r_L12`).
  - **`do = do` & `capG = le` & `Odot = z` & `capB = na`:** `do` (hooked C-loop without raised `a`, distinct from `g^a=qua`) in `quando`, `modo`, `credo`, `potendo`, `comodo`, `pensando`, `sicondo`; `capG=le` in `la quale`, `el quale`, `per le mani`, `in tale`; `Odot=z` in `uengono innanzi piagnendo` (`32v_L12`) and `derenzo` (`32v_L18`, `f 8^v uu Odot Qo`, scribal slip `f=de` for `Lorenzo`); `capB=na` in `una ne` across two folios (`32v_L02`, `33r_L01`).
  - **`ss = tr` vs `ff = u` & near-homograph `q = q` / `9 = fa`:** `ff` (`u`) consistently carries a horizontal crossbar across both tall stems while `ss` (`tr`) lacks it (`contrario`, `altra`, `altro`, `dentro`, `trenta`, `introdoto`). Straight-stem `q` (`q`) and curved-foot `9` (`fa`) exhibit occasional near-homograph overlap mirroring Gabbrielli Key 24 (`9/q = i, fa`); bare ink is preserved verbatim and verified under a strict homograph-collapsed null control (`Z = +11.94`, `0/5,000`).
- **Honest Status Classification: `decoded` (NOT claimed as a 100% noise-free complete reading).** Mechanical coverage is **`2445/2507` (`97.53%`)** across all 76 bare cipher lines of Cat #2557 (`c. 32r` 28 lines, `c. 32v` 27 lines, `c. 33r` 21 lines) and **`621/625` (`99.36%`)** across the 13 unglossed lines of Doc. 4 (`12r_L02_oos`-`L14`, strictly separated from the `92/92` glossed `doc4_gloss_fit` lines). The remaining `62/2507` (`2.47%`) unmapped open clerk signs on `#2557` (`7` (18x), `g` (10x), `revC` (7x), `3` (7x), `6^a` (4x), `r^a` (2x), `y` (2x), `n^m` (1x), `1^o` (1x), `4c~` (1x), `z^a` (1x), `5^n` (1x), `5^v` (1x), `q^o` (1x), `d` (1x), `z^v` (1x), `Qo^v` (1x), `4c^m` (1x), `g^o` (1x)) and `4/625` on Doc. 4 (`3` (2x), `Sloop^a` (1x), `g` (1x)), together with all verified clerk slips, are preserved verbatim and kept strictly separate from editorial readings.

---

## Attestation Hygiene & Rigorous Out-of-Sample Null Controls

- **Active `key.tsv` (`SHA-256: c731f7fccfcf4c1bb9c0e36d53c1379813ad43ccea458d380deb2a856f360d52`):** **`86` active entries (`0` unused / zero-occurrence entries)** = **`84` attested `>= 2x`** + **`2` singletons (`1x`: `co`, `m^e`, both verbatim Key 24)**. `14` zero-occurrence Gabbrielli Key 24 entries (`w=b`, `7^a=cc`, `p~=ga`, `y^e=le`, `y^s=li`, `y^o=lo`, `y^n=lu`, `g^e=que`, `g^v=qui`, `5^o=ra`, `12~=se`, `L^o=su`, `x^1=ve`, `x^v=vo`) are omitted from `key.tsv`.
- **Cat #2557 alone:** **`85` active entries** = **`79` attested `>= 2x`** + **`6` singletons (`1x`)**; `1` entry occurs only in Doc. 4 (`u^o`, `3x`, verbatim Key 24).
- **Per-value provenance split:** `key24_verbatim` = `60`, `doc4_gloss_fit` = `17`, `doc4_bare_oos` = `5`, `cat2557_cross_folio` = `4` (`4c`, `capG`, `Odot`, `capB` — **strictly excluded** from the zero-DOF `#2557` control below!).
- **External Italian Corpus Controls (`it.json.gz`, 89,239 normalized Italian words, `v->u`, `j->i`; top-4,000 quadgrams, `N = 5,000` shuffled keys + Viterbi `Dict5` `len >= 5` word-hit rate, `N = 1,000` shuffled keys):**

| Evaluation Slice | Mapped Tokens | Top-4k Quadgrams (`n`) | Class-Shuffled Null (`N=5,000`) | Class-Shuffled Z | Full-Shuffled Z | External Dict5 (`len >= 5`, `N=1,000`) |
|---|---:|---:|---|---|---|---|
| Doc. 4 bare OOS (`key24_verbatim` + `doc4_gloss_fit` ONLY, 0 DOF) | `594/625` (`95.04%`) | `-6.0470` (`803`) | `-6.9364 +/- 0.0949` (max `-6.4830`) | **`Z = +9.37`** (`0/5000`) | `Z = +4.96` (`0/5000`) | `0.4323` (`Z = +11.97`, `0/1000`) |
| Doc. 4 bare OOS (Full Cappone key) | `621/625` (`99.36%`) | `-6.0049` (`849`) | `-6.9723 +/- 0.0903` (max `-6.5882`) | **`Z = +10.72`** (`0/5000`) | `Z = +6.00` (`0/5000`) | `0.4482` (`Z = +13.62`, `0/1000`) |
| **Cat #2557 ALL (`key24` + Doc. 4 ONLY — 0 DOF on #2557)** | `2258/2507` (`90.07%`) | `-6.1355` (`3164`) | `-6.9891 +/- 0.0786` (max `-6.6606`) | **`Z = +10.86`** (`0/5000`) | `Z = +6.73` (`0/5000`) | `0.3435` (`Z = +13.70`, `0/1000`) |
| **Cat #2557 ALL (Full Cappone key)** | `2445/2507` (`97.53%`) | `-6.0897` (`3368`) | `-7.0042 +/- 0.0750` (max `-6.6945`) | **`Z = +12.19`** (`0/5000`) | `Z = +7.17` (`0/5000`) | `0.3815` (`Z = +15.76`, `0/1000`) |
| **Cat #2557 ALL (Strictest homograph-collapsed `q/9`, `6/6~`)** | `2445/2507` (`97.53%`) | `-6.1254` (`3314`) | `-7.0121 +/- 0.0743` (max `-6.7106`) | **`Z = +11.94`** (`0/5000`) | `Z = +6.67` (`0/5000`) | `0.3741` (`Z = +15.76`, `0/1000`) |
| Cat #2557 `c. 32r` ONLY (Full Cappone key) | `1022/1053` (`97.06%`) | `-6.0329` (`1447`) | `-6.9466 +/- 0.0830` (max `-6.6111`) | **`Z = +11.01`** (`0/5000`) | `Z = +7.46` (`0/5000`) | `0.3775` (`Z = +12.50`, `0/1000`) |
| Cat #2557 `c. 32v` ONLY (Full Cappone key) | `853/879` (`97.04%`) | `-6.2161` (`1146`) | `-7.0032 +/- 0.0844` (max `-6.6173`) | **`Z = +9.32`** (`0/5000`) | `Z = +5.13` (`0/5000`) | `0.3496` (`Z = +11.24`, `0/1000`) |
| Cat #2557 `c. 33r` ONLY (Full Cappone key) | `570/575` (`99.13%`) | `-6.0088` (`775`) | `-6.8804 +/- 0.0952` (max `-6.5314`) | **`Z = +9.15`** (`0/5000`) | `Z = +5.96` (`0/5000`) | `0.4356` (`Z = +11.61`, `0/1000`) |

---

## Source Archival Scan Provenance (SHA-256)

No archival scans are redistributed; hashes record the exact official public ASFi MAP IIIF 1272 px scans and CC0 Yale Dataverse Key 24 PDF verified during transcription:

| File | Bytes | SHA-256 | Archival Description |
|---|---:|---|---|
| `doc14_2557_p50.jpg` | `355446` | `cac532148740fd974a860963b9f92abcb1332302205e935f7f5c071457f22e6d` | ASF MAP XLIII doc. 14, c. 32r (pos 50) — Cat #2557 |
| `doc14_2557_p51.jpg` | `356322` | `eb2ab7e54451eabd6111738dcd0ad2e3201e20908b6b7a2ecf9708c8e5a96beb` | ASF MAP XLIII doc. 14, c. 32v (pos 51) — Cat #2557 |
| `doc14_2557_p52.jpg` | `297208` | `3f8eb7d753ee4d081c907b75c3d9ca0ae86737c4240909c3a5f93d119c54ab07` | ASF MAP XLIII doc. 14, c. 33r (pos 52) — Cat #2557 |
| `doc14_2557_p53.jpg` | `210096` | `21d76fc77c9c25020c6fcdafe571f7b9a248fae6da0f76beb0860a3a561ee09e` | ASF MAP XLIII doc. 14, c. 33v (pos 53, docket/address) — Cat #2557 |
| `doc04_p20_1272.jpg` | `385537` | `226949e33a327c2c2b5fe58bba7edb4cd304ddcd1e66ea67cdcb7223c4076553` | ASF MAP XLIII doc. 4, c. 12r (pos 20) — Glossed sister letter |
| `doc04_p21_1272.jpg` | `263328` | `4b4187912937e4964182423055773b9096625eec8be99d6fe8ee5ed127f000fe` | ASF MAP XLIII doc. 4, c. 12v (pos 21, docket/address) — Glossed sister letter |
| `key24_58-28.pdf` | `850644` | `f48f40a570b17853fccc4677a6650bf4cdac24b9f6c5c9225b8ee311dba922f6` | Gabbrielli Vol. 1 Key 24 (Ilardi reel 58, frame 58-28, CC0) |

---

### Cat #2557 (25 June 1486, ASF MAP XLIII doc. 14, cc. 32r-33v) — Verified Reading Highlights

- **Opening & diplomatic context (`c. 32r`):** Opens in clear *"Piero Vettori mi scriue"* (`32r_L01`), immediately continuing in cipher *"...non posso si no negot[i]are ma fa contento..."* (`32r_L01`), *"al contrario non precede..."* (`32r_L02`), *"il contrario e si pen[s]a..."* (`32r_L06`), clear *"letere [che spiglino] della pugna"* and *"qui per Pechorarij"* (`32r_L08`), *"la pace ... ci sono dentro in ui..."* (`32r_L09`), *"mouere ... in quello ... per animo ... a dire Piero non ... non dice"* (`32r_L11`), *"tempo le ... ma non ... inteso la conditi[o]ne"* (`32r_L13`), clear *"Cognito assaj"* (`32r_L14`), *"in modo ... et quando"* (`32r_L15`-`L16`), *"Messere ... et tanto piu quanto"* (`32r_L17`), *"questo conto qui ... a procedere col tempo et si uoi l'antendete"* (`32r_L19`-`L20`), *"nelle sa[...]ll dello vsurario pensando ... di presinte al ... et quando non potra aconciare ... et de[gl]i altri"* (`32r_L21`-`L22`), *"di quello ... piu di quello ... et pero ... non la guarderei"* (`32r_L23`-`L24`), *"fare la gr[...]a a ognuno ... ogni cosa ... cosi principiate"* (`32r_L25`), *"et ... promesse il Contadino ... per mano di ... per de Villano di Santo Agnole ... notitia ... di laghrime et fare"* (`32r_L26`-`L28`).
- **Camp logistics, famine/thirst, and military accounts (`c. 32v`):** *"sicondo ... il [~~Podesta~~] Senatore uiene come egli crede"* (`32v_L01`), *"in tale ... pure il quarto meno fante di ... egli fa la pace"* (`32v_L05`), *"di questi ... Villani"* (`32v_L06`), *"Messere [Jacopo] ... questo honore et che ... per le mani di Santo Angnole ... che s'ha dimenticato la guerra ... non pensa"* (`32v_L07`-`L09`), *"morire di fame et di site la faciamo ... il uino ... ma qui una compass[io]ne di questi poueri fideli et a[f]fezionati ... uengono innanzi piagnendo, scusandosi che non possono"* (`32v_L10`-`L12`), *"...la fame ... capitano ... presenti"* (`32v_L13`-`L14`), clear *"Et se bisognera mandereno a quelle uettouaglie"* (`32v_L16`), *"di questi disordini ... Lorenzo [raw: derenzo]"* (`32v_L18`), *"a procedere col tempo et non"* (`32v_L19`), *"modo si pace non si ... Aghuzzo ... il fermo ... uteranno Coloro la fame"* (`32v_L21`), *"a intender il bisognio ... allui di Ualdelsa ... a quatro o cinque miglia ... Temperato"* (`32v_L22`-`L23`), *"grossi et la ... perche a ogni modo ... et ogni modo me gl'auete a rendere; sicche per questi ... tanto sara una citta di proscutti tre mila oltre"* (`32v_L24`-`L27`).
- **Financial sums, negotiations, and 24-25 June postscript (`c. 33r`):** *"quatro mila cinquecento. Et a ogni modo a mano a mano ne una ne l'altra ... ma delle ... et di quelle uacche se ne pigliera partito"* (`33r_L01`-`L02`), *"ma quello non farete saria cagione di ... d'altri di non fareti perderui quello hauete ... in qua di ... auiso di fatto, accio habbiate buona in[f]ormatione ... il Buono ha ... hauere trenta mila Prosentij sono in della naue et partimo di qui di"* (`33r_L03`-`L06`), *"la promessa et rifare a tutte le dette ... pigliono e' pegni ... di dodici mila le siruono i uillani de ... el quale"* (`33r_L07`-`L08`), *"di Martino per hauere u[...]ellato ... solleuato; Il Cancelliere uenti mila ne"* (`33r_L10`), clear *"Gloratorj [dello] del re di Spagnia hanno chome ... delui..."* (`33r_L11`), *"le sollecitano della inue[stitura?] ... sollecita ... della ... l'una cosa et l'altra"* (`33r_L12`-`L13`), clear *"Questa l[ette]ra scripta isino a di xxiiii; questa mattina siamo a xxv[j] et quello ... et poi scriuo a' Dieci, ho caro ... a Pitigliano, per quanto s'intenda, perche si dimostrera Aghuto et acompagnato"* (`33r_L14`-`L16`), *"causa de disordini. Egli e stato a me uno che uiene a uoi ... chome a noi et a loro ... una cosa inportante la quale, conducendo, gl'ho promesso quanto per una ... saria in questa ... mi parerebbe buona spesa ... et per introdoto"* (`33r_L17`-`L20`).
- **Clear colophon, dateline, signature & docket (`c. 33r`-`33v`):** *"Questa Cifera e scripta cho[n] quella di Cappone. Mandate p[er] luj et fateuela dare. Ex felicibus Castris Serenissime lige Apud Porchariettium Die xxv Junij 1486. Petrus Capp.ius Comiss.us florentinus etc."* Verso docket (`c. 33v`): *"1486 / Da P. Capponj / A di 28 di giugno / R.a"*; address: *"[Mag.co] Laurentio de Medicis maiori hon."*

### Glossed Sister Letter — Doc. 4 (5 July 1486, ASF MAP XLIII doc. 4, cc. 12r-12v) — Verified Reading Highlights

- **Contemporaneously glossed opening (`12r_L01` + `12r_L02_fit`, strictly `fit` split):** *"Io ui haueuo scripto molto alungho e[t] [unglossed gap: le lettere] mi sono state intercepte et benche fussino in cifera tucte sono state diciferate et ui [e] cosa d'importanza maxime che il..."*
- **Completely unglossed continuation (`12r_L02_oos`-`12r_L14`, strictly `doc4_bare_oos` held-out split):**
  - `12r_L03`-`L06`: *"l'altro che io ui ... molto mereto tanto che il ... conte ... quasi ... perche causa ... del sigretario ... perche quando uo[l] fare u[n]o cosa al re le fa dire a lui qua che prouedi et dei per altra uia"*
  - `12r_L07`-`L10`: clear *"Post scripta"*, *"ho ... [auentato] di quanto ue scripto ... questo che uoi ... modo che [procurato] ... et questo mi pare sia ... gli piaceri e perche dice poi le faciate in modo che non qua sapi ... lui perche il sigretario non le intende ... credo sia necessario le faciate ... che io non crede et che ha"*
  - `12r_L11`-`L14`: *"...che io ne del Pontano [Giovanni Pontano] uoi intendete il ... di prouedete a quello ui pare et a me potendo con mio honore et uostro comodo ... che ne haro piacere et non crediate che io non uoglia bene al [tampator], che credo uo[le]r/uo[fa]rgli bene piu che huomo qua in questo campo et pero ... con amore ... Raccomandomj alla M.V. que bene ualeat."*
- **Clear colophon & docket (`c. 12r`-`12v`):** *"Dat. In felicibus castris sereniss. lige in agro Romano militantibus iuxta Castrum Leproni die quinta Julij MCCCCLXXXVI hora prima noctis: questa e scripta con la Ciffera di cappone si che mandate per luj et fatuella dare. Sr Petrus Capponius Comiss. gralis Floren."* Verso docket (`c. 12v`): *"1486 / Da Piero Capponi / A di 9 di luglio / R.o"*; address: *"Magnifico ac prestan.mo Laurentio de Medicis majorj hon."*

---

## Clerk Slips & Bare-Ink Anomalies (Separated from Editorial Commentary)

| Location | Raw Ink Tokens | Raw Mechanical Decode | Gloss / Intended | Paleographic Note |
|---|---|---|---|---|
| `12r_L01` | `1 r a Sloop` | `ciferia` | `cifera` | Clerk writes a (ri) for r in cifera; preserved verbatim. |
| `12r_L01` | `9 ++ a^n` | `facte` | `tucte` | Contemporary gloss reads tucte; bare ink shows single-loop 9-shape (fa/q family) rather than hb (tu); preserved verbatim. |
| `12r_L02_fit` | `8 * r a Sloop a^n` | `diceferiate` | `diciferate` | Clerk writes * (ce) for 1 (ci) and a (ri) for r; preserved verbatim. |
| `12r_L02_fit` | `o ff b` | `eui` | `et ui [e]` | Clerk omits 6~ (t) in e ui; preserved verbatim. |
| `32v_L10, L13, L21; 33r_L03` | `q o- / q 8^v a^n` | `qme / qrete` | `fame / farete` | Near-homograph overlap between straight-stem q (q) and curved-foot 9 (fa), mirroring Gabbrielli Key 24 (9/q = i and fa); bare ink preserved verbatim and verified under homograph-collapsed null control. |
| `33r_L17` | `y h o` | `<y>he` | `che` | Clerk draws v-cup + diagonal descender before h o (secretary ch/c variant); left unmapped in raw decode. |
| `32v_L02, L05, L07-L10, L12, L15, L17, L25, L27` | `[ch] o` | `[ch]e` | `che` | Clerk writes inline barred clear-text secretary ch followed by cipher o (e); preserved in brackets. |
| `32v_L18` | `f 8^v uu Odot Qo` | `derenzo` | `Lorenzo` | Clerk writes f (de) instead of lo/l before renzo; preserved verbatim as derenzo in raw decode. |

---

## Machine-Readable Key Table, Verbatim Token Streams & Raw Unedited Decodes

<details>
<summary><strong>1. Machine-Readable Key Table (<code>key.tsv</code> — 86 active entries, 0 unused, byte-identical)</strong></summary>

```tsv
token	value	class	provenance	count_doc4_gloss_fit	count_doc4_bare_oos	count_cat2557_bare_oos	count_total	sign_description	evidence
4	a	letter	doc4_gloss_fit	4	39	18	61	Angular digit 4	Doc. 4 L01-L02 gloss (haueuo, state x2, alungho) + c. 32r L01-L10
4c	a	letter	cat2557_cross_folio	0	0	167	167	Cursive one-stroke 4 (loop bisected vertically; matches 4 in 1486 dockets)	c. 32r L10+, 32v, 33r (quanto, quando, della, allui, per hauere, solleuato)
Sloop	a	letter	doc4_gloss_fit	2	0	31	33	Tall looped S-sign homophone of a	Doc. 4 L01-L02 gloss (cifera, diciferate) + #2557 (saria, causa)
o	e	letter	doc4_gloss_fit	7	66	196	269	Plain small oval o	Doc. 4 L01-L02 gloss (haueuo, et x2, benche, che, lettere)
b	i	letter	doc4_gloss_fit	8	40	149	197	Tall-stem lowercase b	Doc. 4 L01-L02 gloss (io, ui, scripto, intercepte, fussino, in, il)
Qo	o	letter	doc4_gloss_fit	2	34	105	141	Loop with sweeping down-right tail	Doc. 4 L01-L02 gloss (io, haueuo) + bare Doc. 4 & #2557 passim
ff	u	letter	doc4_gloss_fit	4	40	125	169	Tall double-f WITH horizontal crossbar (distinct from unbarred ss=tr)	Doc. 4 L01 gloss (ui, haueuo x2) + questo/quello/qui/uoglia/piu
++	c	letter	doc4_gloss_fit	3	22	5	30	Short double-vertical with crossbar	Doc. 4 L01-L02 gloss (benche, tucte, che)
p	f	letter	key24_verbatim	0	0	10	10	Plain p	Gabbrielli Key 24 (p=f)
tri	g	letter	key24_verbatim	0	0	19	19	Small triangle	Gabbrielli Key 24 (tri=g); #2557 guarderei (32r_L24), santo agnole (32r_L27), guerra (32v_L09)
h	h	letter	doc4_gloss_fit	2	29	18	49	Lowercase h with curved arch	Doc. 4 L01-L02 gloss (benche, che) + haro, huomo, honore, hauere
x	l	letter	doc4_gloss_fit	3	16	38	57	Small looped cursive x	Doc. 4 L01-L02 gloss (molto, lettere, il) + al, contrario, laltro
&	m	letter	key24_verbatim	1	5	7	13	Looped ampersand / e-	Gabbrielli Key 24 (e-=m); Doc. 4 gloss dimportanza, campo
uu	n	letter	key24_verbatim	5	29	156	190	Wide uu	Gabbrielli Key 24 (uu=n); Doc. 4 gloss alungho, intercepte, benche, in, dimportanza
yb	p	letter	key24_verbatim	2	1	22	25	y with horizontal crossbar	Gabbrielli Key 24 (yb=p); Doc. 4 gloss scripto, intercepte
q	q	letter	doc4_bare_oos	0	8	100	108	Bowl left of straight vertical descender (near-homograph with 9=fa)	Doc. 4 bare & #2557 (questo, questi, quello, quanto, quando, qui; raw queta for questa)
n	r	letter	key24_verbatim	2	11	66	79	Single arch n	Gabbrielli Key 24 (n=r); Doc. 4 gloss intercepte, dimportanza; perche, per
s	s	letter	key24_verbatim	1	3	16	20	Tall double-looped vertical s	Gabbrielli Key 24 (s=s); Doc. 4 gloss scripto; #2557 scriue
6~	t	letter	key24_verbatim	2	17	57	76	Round loop with long rising top-right curl	Gabbrielli Key 24 (6~=t); Doc. 4 gloss et x2; #2557 et passim
Odot	z	letter	cat2557_cross_folio	0	0	3	3	Circle with centered dot	#2557 c. 32v L12 uengono innanzi piagnendo; c. 32v L18 derenzo (scribal slip f=de for Lorenzo)
HH	ll	double	doc4_bare_oos	0	1	32	33	Tall capital H (two vertical stems + crossbar)	Doc. 4 L11 a quello ui; #2557 quello, della, dello, nelle, allui, solleuato, sollecitano
m^a	nn	double	key24_verbatim	0	0	6	6	m with raised a	Gabbrielli Key 24 (m^a=nn)
10~	ss	double	key24_verbatim	1	1	14	16	10 with spanning tilde	Gabbrielli Key 24 (10~=ss); Doc. 4 gloss fussino; necessario, posso, promessa
tt	tt	double	key24_verbatim	1	0	1	2	6 with bar and tilde above	Gabbrielli Key 24 (tt=tt); Doc. 4 L01 lettere
cr	cr	cluster	key24_verbatim	1	6	2	9	Barred diamond	Gabbrielli Key 24 (cr=cr); Doc. 4 gloss scripto; credo, crede, crediate, scriuo
x6	gl	cluster	key24_verbatim	0	5	11	16	Large looped x6 flourish	Gabbrielli Key 24 (x6=gl); Doc. 4 uoglia, gli; #2557 egli, pigliono, pitigliano
M	gr	cluster	key24_verbatim	0	3	8	11	Capital M	Gabbrielli Key 24 (M=gr); Doc. 4 sigretario x2; #2557 grande, grossi
pp	pr	cluster	key24_verbatim	0	3	10	13	Double p underlined	Gabbrielli Key 24 (pp=pr); Doc. 4 prouede; #2557 promessa, procede, principiate
6	st	cluster	doc4_gloss_fit	2	5	28	35	Left-stem digit 6 (shorter top hook than 6~=t)	Doc. 4 L01-L02 gloss (state x2) + questo/questa/questi/uostro (replaces Key 24 6=dr)
ss	tr	cluster	key24_verbatim	0	2	30	32	Tall double long-s WITHOUT crossbar (distinct from barred ff=u)	Gabbrielli Key 24 (ss=tr); Doc. 4 L03 laltro, L06 altra; #2557 contrario, dentro, trenta, introdoto
u^o	be	syllable	key24_verbatim	1	2	0	3	u with raised o	Gabbrielli Key 24 (u^o=be); Doc. 4 L01 gloss benche, L13 bene x2
u^a	bu	syllable	key24_verbatim	0	0	2	2	u with raised a	Gabbrielli Key 24 (u^a=bu); #2557 c. 33r L05 buona
+	ca	syllable	key24_verbatim	0	11	13	24	Upright cross +	Gabbrielli Key 24 (+=ca); Doc. 4 campo, causa; #2557 causa, cagione
*	ce	syllable	key24_verbatim	2	4	20	26	Multi-stroke star	Gabbrielli Key 24 (*=ce); Doc. 4 gloss intercepte; necessario, piacere, pace, cinquecento
1	ci	syllable	key24_verbatim	1	3	32	36	Single vertical stroke	Gabbrielli Key 24 (1=ci); Doc. 4 gloss cifera; faciate, cinquecento, dodici, ci sono
co	co	syllable	key24_verbatim	0	0	1	1	Small q/c with long top horizontal bar	Gabbrielli Key 24 (co=co)
z	co	syllable	doc4_gloss_fit	1	8	39	48	Digit-2 / z with long foot	Cappone variant; Doc. 4 gloss cosa; conte, con, contrario, come, comodo, compassione
3~	cu	syllable	key24_verbatim	0	1	11	12	3 with raised hook/tilde	Gabbrielli Key 24 (3~=cu)
m^o	da	syllable	key24_verbatim	0	0	3	3	m with raised o	Gabbrielli Key 24 (m^o=da)
f	de	syllable	key24_verbatim	0	13	48	61	Tall secretary f / f^o	Gabbrielli Key 24 (f^o=de); Doc. 4 del, intende, crede; #2557 della, dello, dentro
8	di	syllable	key24_verbatim	2	9	65	76	Digit 8	Gabbrielli Key 24 (8~=di); Doc. 4 gloss diciferate, dimportanza; dire, di questi, disordini
do	do	syllable	doc4_bare_oos	0	8	22	30	Hooked C-loop with sweeping down-left tail, NO raised a	Doc. 4 quando, modo x3, credo x2, potendo, comodo; #2557 quando x2, modo x3, pensando, sicondo
c^o	du	syllable	key24_verbatim	0	0	6	6	c with raised o	Gabbrielli Key 24 (c^o=du)
9	fa	syllable	key24_verbatim	1	13	26	40	Digit 9 with curved left-hooking foot (near-homograph with q=q)	Gabbrielli Key 24 (9=fa); Doc. 4 fa dire, faciate x2; #2557 fame, faciamo, fato
r	fe	syllable	key24_verbatim	2	2	12	16	Plain v/r without tilde	Gabbrielli Key 24 (v=fe); Doc. 4 gloss cifera, diciferate
m^e	fo	syllable	key24_verbatim	0	0	1	1	m with raised e	Gabbrielli Key 24 (m^e=fo)
n^o	fu	syllable	key24_verbatim	1	1	1	3	n with raised o	Gabbrielli Key 24 (n^o=fu); Doc. 4 gloss fussino
g-	go	syllable	key24_verbatim	1	1	16	18	g with rising bar	Gabbrielli Key 24 (g-=go); Doc. 4 gloss alungho; #2557 uengono
K	la	syllable	doc4_bare_oos	0	3	45	48	Capital K / curved-leg R without superscript	Doc. 4 L03 laltro; #2557 quatro/trenta/dodici/uenti/tre mila, la pace, la guerra, la promessa, la fame, la quale
y^a	la	syllable	key24_verbatim	0	1	3	4	y with raised a	Gabbrielli Key 24 (y^a=la)
capF	le	syllable	doc4_bare_oos	0	7	9	16	Tall capital F with crossbar	Cappone variant; Doc. 4 al re le fa dire, non le intende, le faciate x2; #2557 lettere, le sollecitano
capG	le	syllable	cat2557_cross_folio	0	0	15	15	Tall curved G/C-hook allograph of le	#2557 c. 33r L19 la quale, L08 el quale; c. 32v L08 per le mani, L05 in tale
q-	le	syllable	doc4_gloss_fit	1	3	1	5	q with long top horizontal bar	Doc. 4 L01 et le lettere (unglossed gap immediately adjacent to L01 gloss) + bare Doc. 4
5	lu	syllable	doc4_gloss_fit	1	3	2	6	Plain digit 5	Cappone variant; Doc. 4 L01 gloss alungho, L06 a lui, L09 lui
c^e	ma	syllable	key24_verbatim	1	5	17	23	c with raised e	Gabbrielli Key 24 (c^e=ma); Doc. 4 gloss maxime; #2557 ma quello, mani
o-	me	syllable	key24_verbatim	1	4	28	33	o with long bar rising right	Gabbrielli Key 24 (o-=me); Doc. 4 gloss maxime; #2557 come, promessa, mesi, messere
v~	mi	syllable	key24_verbatim	1	3	17	21	v/r with raised tilde	Gabbrielli Key 24 (v~=mi); Doc. 4 gloss mi sono; mio, mila x5
5^1	mo	syllable	key24_verbatim	1	9	16	26	5 with raised 1	Gabbrielli Key 24 (5^1=mo); Doc. 4 gloss molto; modo, huomo, amore, comodo
m^1	na	syllable	key24_verbatim	0	4	25	29	m with raised 1	Gabbrielli Key 24 (m^1=na); #2557 buona, naue, una
capB	na	syllable	cat2557_cross_folio	0	0	2	2	Double-loop capital-B allograph in una ne	#2557 c. 32v L02 si non una ne; c. 33r L01 ne una ne laltra
c^w	ne	syllable	key24_verbatim	0	10	28	38	c with raised w/u	Gabbrielli Key 24 (c^w=ne); Doc. 4 necessario, bene x2; #2557 uiene, ne una ne
7^m	ni	syllable	key24_verbatim	0	0	9	9	7 with raised m	Gabbrielli Key 24 (7^m=ni); #2557 mani, disordini, pegni
8^o	no	syllable	key24_verbatim	3	9	59	71	8 with raised o	Gabbrielli Key 24 (8^o=no); Doc. 4 gloss sono x2, fussino; non, honore, pigliono
5~	nu	syllable	key24_verbatim	0	0	2	2	5 with raised hook	Gabbrielli Key 24 (5~=nu); #2557 ognuno
3^a	pa	syllable	key24_verbatim	0	2	8	10	3 with raised a	Gabbrielli Key 24 (3^a=pa); Doc. 4 pare x2; #2557 pace x4
z^m	pe	syllable	key24_verbatim	0	6	34	40	z with raised m	Gabbrielli Key 24 (z^m=pe); Doc. 4 perche, pero; #2557 per, pensando, pegni
9^n	pi	syllable	key24_verbatim	0	6	13	19	9 with raised n	Gabbrielli Key 24 (9^n=pi); Doc. 4 piacere, piu; #2557 pigliono, pitigliano, piagnendo
1^a	po	syllable	key24_verbatim	1	5	15	21	1 with raised a/tilde	Gabbrielli Key 24 (i~=po); Doc. 4 gloss dimportanza; poi, potendo, pontano, posso
4~	pu	syllable	key24_verbatim	0	0	2	2	4 with raised hook	Gabbrielli Key 24 (4~=pu); #2557 pure
g^a	qua	syllable	key24_verbatim	0	6	14	20	g with raised a (distinct from unsuperscripted do)	Gabbrielli Key 24 (g^a=qua); Doc. 4 quasi, qua x3; #2557 in qua
8^v	re	syllable	key24_verbatim	1	15	56	72	8 with raised v/r	Gabbrielli Key 24 (8^v=re); Doc. 4 gloss lettere; al re, dire, piacere, amore, hauere
a	ri	syllable	key24_verbatim	2	5	35	42	Cursive a	Gabbrielli Key 24 (a=ri); Doc. 4 necessario, sigretario; #2557 contrario, saria (clerk slip r in cifera)
3^m	ro	syllable	key24_verbatim	0	7	11	18	3 with raised m	Gabbrielli Key 24 (3^m=ro); Doc. 4 uero, haro, pero, uostro; #2557 quatro
5^m	sa	syllable	doc4_gloss_fit	1	4	18	23	5 with raised m	Cappone variant; Doc. 4 L02 gloss cosa; causa, sapi, saria, santo
g^s	si	syllable	key24_verbatim	0	9	32	41	g with raised s	Gabbrielli Key 24 (g^s=si); Doc. 4 quasi, sigretario, sia; #2557 cosi, sicondo
20~	so	syllable	doc4_gloss_fit	2	1	21	24	20 with spanning tilde	Cappone variant; Doc. 4 L01 gloss sono x2; #2557 sono, solleuato, sollecitano
8^w	ta	syllable	key24_verbatim	1	5	15	21	8 with raised w	Gabbrielli Key 24 (8^w=ta); Doc. 4 gloss dimportanza; sigretario, tanto, sollecitano
a^n	te	syllable	key24_verbatim	6	15	33	54	a with raised n	Gabbrielli Key 24 (a^n=te); Doc. 4 gloss state x2, intercepte x2, tucte, diciferate; conte, faciate
ob	ti	syllable	key24_verbatim	0	1	40	41	ob ligature	Gabbrielli Key 24 (ob=ti); Doc. 4 tiedino; #2557 dimenticato, inportante
n^a	to	syllable	doc4_gloss_fit	2	10	28	40	n with raised a/tilde	Cappone variant; Doc. 4 L01 gloss scripto, molto; quanto, tanto, cinquecento, santo
hb	tu	syllable	key24_verbatim	0	0	2	2	h with crossbar	Gabbrielli Key 24 (hb=tu)
x^u	va	syllable	key24_verbatim	0	0	2	2	x with raised u	Gabbrielli Key 24 (x^u=va)
x^o	vi	syllable	key24_verbatim	0	0	7	7	x with raised o	Gabbrielli Key 24 (x^o=vi)
x^~	xi	syllable	doc4_gloss_fit	1	0	6	7	x with tilde and sweeping lower hook	Doc. 4 L02 gloss maxime
=	za	syllable	key24_verbatim	1	1	1	3	= with or without dot	Gabbrielli Key 24 (=.=za); Doc. 4 L02 gloss dimportanza
zi	zi	syllable	key24_verbatim	0	0	6	6	Bar/slash with two dots	Gabbrielli Key 24 (zi)
```

</details>

<details>
<summary><strong>2. Glossed Sister Letter — Doc. 4 (<code>c. 12r</code>, 5 July 1486): Verbatim Token Stream & Raw Unedited Decode (<code>doc4_gloss_fit</code> vs <code>doc4_bare_oos</code>)</strong></summary>

### Split A: Contemporaneously Glossed (`doc4_gloss_fit` — 2 lines, `92/92` tokens)
| Line | Split | Mapped/Total | Verbatim Canonical Token Stream | Raw Unedited Mechanical Decode |
|---|---|---:|---|---|
| `12r_L01` | `doc4_gloss_fit` | `63/63` | `b Qo ff b 4 ff o ff Qo s cr b yb n^a 5^1 x n^a 4 5 uu g- o 6~ q- x o tt 8^v v~ 20~ 8^o 6 4 a^n b uu a^n n * yb a^n o 6~ u^o uu ++ h o n^o 10~ b 8^o b uu 1 r a Sloop 9 ++ a^n 20~ 8^o` | `iouiaueuoscriptomoltoalungoetlelettremisonostateintercepteetbenchefussinoinciferiafactesono` |
| `12r_L02_fit` | `doc4_gloss_fit` | `29/29` | `6 4 a^n 8 * r a Sloop a^n o ff b z 5^m 8 & 1^a n 8^w uu = c^e x^~ o- ++ h o b x` | `statediceferiateeuicosadimportanzamaximecheil` |

### Split B: Unglossed Held-Out Continuation (`doc4_bare_oos` — 13 lines, `621/625` tokens, `99.36%`)
| Line | Split | Mapped/Total | Verbatim Canonical Token Stream | Raw Unedited Mechanical Decode |
|---|---|---:|---|---|
| `12r_L02_oos` | `doc4_bare_oos` | `25/28` | `6~ + ff Qo 9 ff 4 3 Sloop^a 8^v o + uu g^a ++ h o c^e 9 o b x 3 y^a 4 capF 5^m 9^n` | `tcauofaua<3><Sloop^a>reecanquachemafaeil<3>laalesapi` |
| `12r_L03` | `doc4_bare_oos` | `52/52` | `K x ss Qo ++ h o b Qo ff b ++ h b o ff ff Qo & + uu = 5^1 x n^a o- 8^v n^a 8^w uu n^a ++ h o b x o- + b uu a^n g^s r a^n c^w ff Qo c^e 9 z uu a^n` | `laltrocheiouichieuuomcanzamoltomeretotantocheilmecaintesifeteneuomafaconte` |
| `12r_L04` | `doc4_bare_oos` | `51/51` | `uu n^a o x ff o 3^m o a f z g^a g^s b f h Qo ++ 4 & 4 s o x o- + c^e 9 b f + o n^a ++ h o g^a o 6~ o c^w c^e 9 z uu a^n n f x K uu` | `ntoelueroeridecoquasiidehocamaselmecamafaidecaetochequaetenemafaconterdellan` |
| `12r_L05` | `doc4_bare_oos` | `54/55` | `ob o 8 8^o z^m n ++ h o + ff 5^m 5 & b o 6~ c^w n^o + g 8^v o 3~ n o 6~ M 4 8 f x g^s M o 8^w a Qo o h 4 v~ pp o q- 4 n^a ff o c^w g- & b ff 4` | `tiedinoperchecausalumietnefuca<g>reecuretgradidelsigretarioehamipreleatouenegomiua` |
| `12r_L06` | `doc4_bare_oos` | `54/54` | `z^m n ++ h o q ff 4 uu do ff Qo 9 8^v ff 5^1 z 5^m 4 x 8^v capF 9 8 8^v 4 5 b g^a ++ h o pp Qo ff o 8 o 6~ f b z^m n 4 x ss 4 ff b 4 6~ Qo 8^v 3^m` | `perchequandouofareumocosaalrelefadirealuiquacheprouedietdeiperaltrauiatorero` |
| `12r_L07` | `doc4_bare_oos` | `47/47` | `[Post_scripta] h Qo 4 f 9 4 x6 b 4 n^a [auentato] 8 q ff 4 uu n^a ff o s cr b yb n^a o 6~ ff Qo 9 ++ h o b Qo 4 3^m q- q ff o 6 Qo ++ h o ff Qo b` | `[Post_scripta]hoadefaagliato[auentato]diquantouescriptoetuofacheioarolequestocheuoi` |
| `12r_L08` | `doc4_bare_oos` | `52/52` | `a^n cr m^1 a^n 5^1 do ++ h o [procurato] m^1 o 6~ 5^1 do q ff Qo b capF m^1 o 6 4 6~ o o 6~ q ff o 6 Qo v~ 3^a 8^v g^s 4 q ff o Qo capF x6 b 9^n 4 * 8^v b o z^m n` | `tecrnatemodoche[procurato]naetmodoquoilenaestateetquestomiparesiaqueoleglipiacereieper` |
| `12r_L09` | `doc4_bare_oos` | `55/55` | `++ h o 8 * 1^a b capF 9 1 4 a^n b uu 5^1 do ++ h o 8^o uu g^a 5^m 9^n ff o uu q- uu 5 b z^m n ++ h o b x g^s M o 8^w a Qo 8^o uu capF b uu a^n uu f 1 8 o` | `chedicepoilefaciateinmodochenonquasapiuenlenluipercheilsigretariononleintendecidie` |
| `12r_L10` | `doc4_bare_oos` | `58/58` | `cr o do g^s 4 c^w * 10~ 4 a Qo capF 9 1 4 a^n a f x 4 x6 b 4 8^v 4 ff n x + o 6~ h 4 9^n ff b ff 5^1 8^v g^s z ++ h o b Qo 8^o uu cr o f o 6~ ++ h o h 4` | `credosianecessariolefaciateridelagliareaurlcaethapiuiumoresicocheiononcredeetcheha` |
| `12r_L11` | `doc4_bare_oos` | `53/53` | `1^a ff b ff n c^e K b uu 6~ n ff ++ h o b Qo c^w f x 1^a uu 8^w 8^o ff Qo b b uu a^n uu f a^n b x s 20~ 8^o 8 pp Qo ff o f a^n 4 q ff o HH Qo ff b` | `pouiurmalaintrucheionedelpontanouoiintendeteilssonodiprouedeteaquelloui` |
| `12r_L12` | `doc4_bare_oos` | `50/50` | `3^a 8^v 6~ 4 o- 1^a a^n uu do z uu v~ Qo h Qo 8^o 8^v o 6~ ff Qo 6 3^m z 5^1 do m^1 a^n g^s + uu g^s Qo ++ h o c^w h 4 3^m 9^n 4 * 8^v o 6~ 8^o uu cr o` | `paretamepotendoconmiohonoreetuostrocomodonatesicansiocheneharopiacereetnoncre` |
| `12r_L13` | `doc4_bare_oos` | `45/45` | `8 4 a^n ++ h o b Qo 8^o uu ff Qo x6 b 4 u^o c^w 4 x [tampator] ++ h o cr o do ff Qo 9 n x6 b u^o c^w 9^n ff ++ h o h ff Qo 5^1 g^a b uu` | `diatecheiononuogliabeneal[tampator]checredouofarglibenepiuchehuomoquain` |
| `12r_L14` | `doc4_bare_oos` | `25/25` | `q ff o 6 Qo + & 1^a o 6~ z^m 3^m 9 o b c^w z uu 4 5^1 8^v r 3^m n^a 8^w [Raccomandomj_alla_M.V._que_bene_ualeat]` | `questocampoetperofaeineconamoreferotota[Raccomandomj_alla_M.V._que_bene_ualeat]` |

</details>

<details>
<summary><strong>3. Target Cat #2557 (ASF MAP XLIII doc. 14, 25 June 1486): Complete 76-Line Verbatim Token Stream & Raw Unedited Decode (<code>c. 32r</code>, <code>c. 32v</code>, <code>c. 33r</code> — 2,507 cipher tokens)</strong></summary>

### Folio `c. 32r` (pos 50 — 28 cipher lines, `1022/1053` tokens)
| Line | Split | Mapped/Total | Verbatim Canonical Token Stream | Raw Unedited Mechanical Decode |
|---|---|---:|---|---|
| `32r_L01` | `cat2557_bare_oos` | `25/27` | `[Piero_Vetorij_mi_scriue] revC uu Qo uu 1^a 10~ Qo g^s 8^o c^w g- 8^w 8^v c^e 9 z uu a^n uu n^a [?blot_or_1] z^m n yb o 9 6^a o` | `[Piero_Vetorij_mi_scriue]<revC>nonpossosinonegotaremafacontento[?blot_or_1]perpefa<6^a>e` |
| `32r_L02` | `cat2557_bare_oos` | `37/37` | `q n^a o z 4 v~ 1^a o c^w 9 m^o 4 x z uu ss 4 a Qo 8^o uu [?tall_stroke] pp o * f z^m 3^m uu c^o c^o uu ++ 4 m^1 q a 6` | `qtoecoamipoenefadaalcontrarionon[?tall_stroke]precedeperonduduncanaqrist` |
| `32r_L03` | `cat2557_bare_oos` | `38/40` | `8 q ff o ++ b z uu yb b revC 4 q 8^v q z m^a o 10~ revC c^w ff Qo g- ss b 8 n^a K 8^o 20~ 8^o q n f uu o 6~ s q` | `diqueciconpi<revC>aqreqconness<revC>neuogotriditolanosonoqrdenetsq` |
| `32r_L04` | `cat2557_bare_oos` | `30/32` | `7 b ff b ff 4 c^o uu a^n K Qo o q- 4 [bocharo] g- cr b ff o 8^o uu g^a a^n uu q pp Qo o 6~ * 8 3` | `<7>iuiuaduntelaoelea[bocharo]gocriuenonquatenqproetcedi<3>` |
| `32r_L05` | `cat2557_bare_oos` | `36/39` | `7 8 q uu v~ 9 3^a * K zi 1 4 5^1 q 8^v 4 5 6 o 8 6 4 6^a o uu 8 4 5^1 q HH Qo o 8^v 4 o g^s q 6^a Qo` | `<7>diqnmifapacelaziciamoqrealustedista<6^a>endiamoqlloereaesiq<6^a>o` |
| `32r_L06` | `cat2557_bare_oos` | `33/34` | `b x z uu ss 4 a Qo o g^s z^m m^1 n^a 1 8 8 4 yb o 7^m 8^v uu 5^1 uu n^a n revC 4 q ff b o 1^a n` | `ilcontrarioesipenatocididiapenirenmontor<revC>aquiepor` |
| `32r_L07` | `cat2557_bare_oos` | `29/29` | `8^w c^o uu o 6~ 8^o o- a 20~ 8^o o- 4 o 6~ 8 m^1 q Sloop [contadino] * m^1 a uu M 4 x q ob p 6~` | `tadunetnomerisonomeaetdinaqa[contadino]cenaringralqtift` |
| `32r_L08` | `cat2557_bare_oos` | `19/19` | `[letere_rospighno_della_pugna] o 3^a 8^v pp yb a Qo y^a 4c 5^1 ff o s tt q ff b z^m n [Pechorarij]` | `[letere_rospighno_della_pugna]epareprpriolaamouesttquiper[Pechorarij]` |
| `32r_L09` | `cat2557_bare_oos` | `44/45` | `z^m + 9^n n^a [?crossed_t] 8^v K 3^a * zi 1 20~ 8^o f uu ss Qo b uu ff b K n^m z^m n yb capG 8 p b 5 x^~ 8^w 4c 8^v 1 20~ 8^o z o- ss b o 8 m^1 9` | `pecapito[?crossed_t]relapacezicisonodentroinuila<n^m>perpledifiluxitaarecisonocometriedinafa` |
| `32r_L10` | `cat2557_bare_oos` | `46/47` | `Sloop yb o a z n 8 uu x ss b x6 o b 9^n x6 o 4c b uu 3~ 3^m 9 o 6 g^s x b 8^w K Qo 8^o b 7^m Qo c^w 3 4c o 6~ b do zi 8^o uu f a` | `apericordinltrigleipigleaincurofaestsilitalaonoinione<3>aetidozinonderi` |
| `32r_L11` | `cat2557_bare_oos` | `44/44` | `5^1 ff o 8^v b o uu q ff o HH Qo x6 b ff 4c z^m n 4c 7^m 5^1 20~ 6 20~ yb o y^a f b 4c 8 8^v 9^n o 3^m 8^o uu q o 8^o uu 8 ++ *` | `mouereienquellogliuaperanimosostsopeladeiadirepierononqenondicce` |
| `32r_L12` | `cat2557_bare_oos` | `37/41` | `revC Qo q 6^a Qo 9^n ff yb o 8^o uu r x^u z uu ss 1^o c^w c^e o ss Qo 9 Qo 9 3^m 4c a 4c~ tri m^1 8^v 4c HH 4c m^1 [?blot] 9 f ob c^w x` | `<revC>oq<6^a>opiupenonfevacontr<1^o>nemaetrofaofaroari<4c~>gnareallana[?blot]fadetinel` |
| `32r_L13` | `cat2557_bare_oos` | `40/41` | `a^n & 1^a capF o- a 8^v ff 4c capF g- s 5^m b c^e 8^o uu 4c HH o ff Qo 8^o c^w b uu a^n 20~ K z uu 8 ob c^w 3 4c K q ff q 9` | `tempolemerireualegossaimanonalleuononeintesolaconditine<3>alaquqfa` |
| `32r_L14` | `cat2557_bare_oos` | `37/37` | `[Cognito_assaj] o b uu o p o b Qo q ff o 6~ 4c yb 9 6~ b o z^m a n K z^m n s b x^~ n^o 6 Sloop m^a o q z g^s [?blot] f 7^m` | `[Cognito_assaj]einefeioquetapfatieperirlapersixifustanneqcosi[?blot]deni` |
| `32r_L15` | `cat2557_bare_oos` | `39/40` | `x^u 1 g^s & pp o c^w HH o 8 g- 4c a^n ob 5^m f m^a Qo q ff x o- uu 8^w a^n b uu 5^1 do yb o ob 4c z^a tri m^1 8 8^v 8 do` | `vacisimprenelledigoatetisadennoqulmentateinmodopetia<z^a>gnadiredido` |
| `32r_L16` | `cat2557_bare_oos` | `42/44` | `capG 9 o 4c ff b K a^n o 6~ q ff 4c uu do capG a Sloop 6 o 8^o uu b 7 6 Qo 8^o g^a z v~ uu b 9 4c M b uu 8^v ob 4c v~ [?blot] m^1 b 7` | `lefaeauilateetquandoleriastenoni<7>stonoquacominifaagrinretiami[?blot]nai<7>` |
| `32r_L17` | `cat2557_bare_oos` | `42/43` | `8^v & o- 10~ o 8^v 4c = z 1 m^1 q 6 o 3~ 8^v 7 h b o 6~ o- x f h Qo b x y^a v~ capG o 6~ 8^w uu n^a 9^n ff q ff 4c uu n^a` | `remmessereazacocinaqstecure<7>hietmeldehoillamileettantopiuquanto` |
| `32r_L18` | `cat2557_bare_oos` | `37/37` | `q q ff ss n o- 8^o a g- z^m b Qo z c^w 10~ Qo 8 6 b uu 5^1 x yb b Qo v~ 20~ 8^o a x b Qo 4c 8 8^v do ob` | `qqutrrmenorigopeioconessodistinmolpiomisonorilioadiredoti` |
| `32r_L19` | `cat2557_bare_oos` | `36/37` | `8^o [?blot] o 9 q a^n q ff o 6~ Qo z uu n^a yb q ff b 5^n 4c pp Qo * f 8^v z x a^n & 1^a o 6~ g^s ff Qo b K uu` | `no[?blot]efaqtequetocontopqui<5^n>aprocederecoltempoetsiuoilan` |
| `32r_L20` | `cat2557_bare_oos` | `38/38` | `a^n uu f a^n 4c x ss b a uu ob ss ob x^~ 4c a^n b uu o 4c o Qo 8^v o 6~ g^s o uu m^1 a 8^o uu ss b g^s n ss b` | `tendetealtririntitrtixiateineaeoreetsiennarinontrisirtri` |
| `32r_L21` | `cat2557_bare_oos` | `32/33` | `Sloop m^a Qo g^a 6 b o Sloop c^w HH o s 4c 7 HH f HH Qo [vsurario] z^m uu 5^m uu do 20~ f 8 pp o g^s uu a^n 4c x` | `annoquastieanellesa<7>lldello[vsurario]pensandosodedipresinteal` |
| `32r_L22` | `cat2557_bare_oos` | `40/40` | `q b Qo g- ff Qo o 6~ q ff 4c uu do 8^o uu 1^a ss 4c 4c z uu 1 4c 8^v f ff Qo g- ss b o 6~ f x^o 4c x ss b c^w uu` | `qiogouoetquandononpotraaconciaredeuogotrietdevialtrinen` |
| `32r_L23` | `cat2557_bare_oos` | `36/36` | `Sloop + 9 c^w 4c HH o n g^s yb 20~ 8^o c^e uu + g^s a z [?blot] n f 8^v uu 1 8 q ff o HH Qo ob 8 uu g^s q b Qo` | `acafaneallersipsonomancasirico[?blot]rderencidiquellotidinsiqio` |
| `32r_L24` | `cat2557_bare_oos` | `41/42` | `9^n ff yb 8 q ff o HH Qo g^s q yb n^a o 6~ z^m 3^m revC 8^o uu K tri ff 4c n f 8^v b z x^~ z^m n f z^m o 6 6 q o 6~ z^m n` | `piupdiquellosiqptoetpero<revC>nonlaguardereicoxiperdepeeststqetper` |
| `32r_L25` | `cat2557_bare_oos` | `40/43` | `q 5^v 9 Sloop 8^v K M 7 4c 4c Qo tri 5~ uu Qo q 8^v b Qo tri uu z 5^m 1^a 10~ b Sloop capG c^e 10~ b c^o capG 7 z g^s pp b uu 1 9^n 4c a^n` | `q<5^v>faarelagr<7>aaognunoqreiogncosapossialemassidule<7>cosiprincipiate` |
| `32r_L26` | `cat2557_bare_oos` | `34/36` | `o 6~ Sloop b 4c pp Qo o- 10~ o b x [Contadino] 3 * HH 4c b uu 3 q ff o o- 4c 3~ * o 6~ Qo Sloop K ff ff Qo 9 z^m` | `etaiapromesseil[Contadino]<3>cellain<3>quemeacuceetoalauuofape` |
| `32r_L27` | `cat2557_bare_oos` | `35/36` | `n c^e 8^o 8 s uu x^~ tri 8^o 8^v 4c g- + 7 Qo o 6~ Qo Sloop z^m n f [Villano] 8 5^m uu n^a 4c tri 8^o capF o 6~ Qo Sloop z^m n` | `rmanodisnxignoreagoca<7>oetoaperde[Villano]disantoagnoleetoaper` |
| `32r_L28` | `cat2557_bare_oos` | `35/36` | `9 b g^a 4c co 4c b uu o p a 6 Qo revC Qo 8^o ob ob 4c yb x^o 4c g- z^m 6 4c a g- 1^a g- 8^w 8 [laghrime] o 6~ q 8^v` | `faiquaacoainefristo<revC>onotitiapviagopestarigopogotadi[laghrime]etqre` |

### Folio `c. 32v` (pos 51 — 27 cipher lines, `853/879` tokens)
| Line | Split | Mapped/Total | Verbatim Canonical Token Stream | Raw Unedited Mechanical Decode |
|---|---|---:|---|---|
| `32v_L01` | `cat2557_bare_oos` | `29/29` | `g^s z uu do 4c Sloop 8 K o- g^s b x [~~Podesta~~] [Senatore] ff b o c^w z o- o x^o b tri o f 1 ff Qo x 4c` | `sicondoaadilamesiil[~~Podesta~~][Senatore]uienecomeeviigedeciuola` |
| `32v_L02` | `cat2557_bare_oos` | `34/35` | `Sloop b x o s capF g^s 8^o uu ff capB c^w 4c do tri 7 5^1 do b uu ff do 10~ o Sloop 8 4c uu a^n [ch] f 4c g- z^m 6 q` | `aileslesinonunaneadog<7>modoinudosseadiante[ch]deagopestq` |
| `32v_L03` | `cat2557_bare_oos` | `36/38` | `capG r ss o yb h o o 6~ n^a 8^v HH o g yb h o K q ff b K x^o p o Sloop o- v~ K q uu ob o 3^m c^e 7 ss o` | `lefetrepheettorelle<g>phelaquilavifeamemilaqntieroma<7>tre` |
| `32v_L04` | `cat2557_bare_oos` | `35/38` | `r^a K 4c o 6~ s b 4c uu yb h o c^w q 8^v b o o- v~ K o 6~ z uu o- g o 4c 7 b b uu x ff o g- o 6~` | `<r^a>laaetsianpheneqreiememilaetconme<g>ea<7>iinluegoet` |
| `32v_L05` | `cat2557_bare_oos` | `37/38` | `b uu 8^w capG 3~ ff Sloop g^s x6 4c 4~ 8^v b x q ff 4c n n^a o- 8^o 9 uu a^n 8 8 b [ch] o x6 b q Sloop K 3^a * 4c g Qo` | `intalecuuasiglapureilquartomenofantedidii[ch]egliqalapacea<g>o` |
| `32v_L06` | `cat2557_bare_oos` | `34/35` | `5^1 do o 6~ 8 4c do q^o do K z uu f 5^1 4c do c^w 8 q ff o 6 b o- 4c [Villanj] K ff 4c ob + Sloop p 8^v HH 4c` | `modoetdiado<q^o>dolacondemoadonediquestimea[Villanj]lauaticaafrella` |
| `32v_L07` | `cat2557_bare_oos` | `37/38` | `o- 10~ o 8^v q b 4c z 1^a 1 z^m 7 h 4c [ch] 4c 8^w uu a^n K ff Qo x^o 4c uu ff o 8^v q ff o 6 Qo h Qo 8^o 8^v o 6~` | `messereqiacopocipe<7>ha[ch]atantelauovianuerequestohonoreet` |
| `32v_L08` | `cat2557_bare_oos` | `33/35` | `[ch] o x^~ q 7 4c z^m n capG c^e 7^m 8 5^m uu n^a 4c uu tri 8^o capF o 6~ ff o g z ff Qo uu capG 5^m uu b HH o 6~` | `[ch]exiq<7>aperlemanidisantoangnoleetue<g>couonlesanillet` |
| `32v_L09` | `cat2557_bare_oos` | `35/37` | `g 4c [ch] o 5^m 8 o- uu ob + n^a K tri ff o g 4c o n 4c x o ss Qo 8^o uu z^m uu 5^m o x g^a tri 8^o 8^v ff b n` | `<g>a[ch]esadimenticatolague<g>aeraletrononpensaelquagnoreuir` |
| `32v_L10` | `cat2557_bare_oos` | `38/39` | `d uu Qo 1 q 5^1 a 8^v 8 q o- o 6~ 8 g^s a^n K q 1 4c 5^1 4c uu uu 8^v b x ff b 8^o [ch] o * f HH q q q ff q` | `<d>nociqmorirediqmeetdisitelaqciamoannreiluino[ch]ecedellqqquq` |
| `32v_L11` | `cat2557_bare_oos` | `36/36` | `c^e q x^o ff m^1 z & 3^a 10~ o c^w 8 q ff o 6 b 1^a ff o a [fideli_et] 4c p o yb n b Qo m^1 ob q uu ob 8 c^e n` | `maqviunacompassenediquestipoueri[fideli_et]afeprionatiqntidimar` |
| `32v_L12` | `cat2557_bare_oos` | `20/22` | `Odot Qo 7 Qo [ch] r^a ff o uu g- 8^o b uu m^1 uu Odot b 9^n 4c tri c^w uu do [Scusandosi_ch_no_possono]` | `zo<7>o[ch]<r^a>uengonoinnanzipiagnendo[Scusandosi_ch_no_possono]` |
| `32v_L13` | `cat2557_bare_oos` | `42/44` | `z^v o p o Qo 8^v K q o- o 6~ 9 8^o uu 20~ f 3^m z uu ss 4c 8 8 o x c^o n yb h o g^s 4c do q do b Qo^v b o n c^e 6~ b m^1` | `<z^v>efeorelaqmeetfanonsoderocontradidieldurphesiadoqdoi<Qo^v>iermatina` |
| `32v_L14` | `cat2557_bare_oos` | `29/29` | `K * uu o b Qo q b 4~ K z & 3^a 1 tri uu 4c [et_a_conciossj_Col] + 9^n 8^w 8^o 4c [presenti] r 4c uu n^a K m^a Qo` | `laceneioqipulacompacigna[et_a_conciossj_Col]capitanoa[presenti]feantolanno` |
| `32v_L15` | `cat2557_bare_oos` | `32/34` | `o 6~ n g^s 8 uu n 10~ b o- 4c n^a z^m [?blotted_glyph] b g z^m 6~ Qo 8 x^o n m^1 n do 4c^m * HH 4c b [ch] o f 8 o 1 [Tempe]` | `etrsidinrssimeatope[?blotted_glyph]i<g>petodivirnardo<4c^m>cellai[ch]ededieci[Tempe]` |
| `32v_L16` | `cat2557_bare_oos` | `16/18` | `[rato] f b uu 9^n + ff 4c 1 [Et_se_bisognera_mandereno_a_quelle_uettouaglie] ff o b ++ 7 g^o tri 4 8 uu` | `[rato]deinpicauaci[Et_se_bisognera_mandereno_a_quelle_uettouaglie]ueic<7><g^o>gadin` |
| `32v_L17` | `cat2557_bare_oos` | `37/37` | `1 c^e uu a^n uu m^1 a capG 4c capG o 20~ 8^o u^a 4c n f 4c HH ss s n ff o f a^n [ch] o p o 6 b q Qo g^s x b 8^v` | `cimantennarilealeesonobuardealltrsruedete[ch]efestiqosilire` |
| `32v_L18` | `cat2557_bare_oos` | `39/39` | `8 q ff o 6 b 8 20~ n 8 7^m b uu o p o b Qo f 8^v uu Odot Qo m^o uu uu a^n ff b ff m^1 8 q ff o 6~ o ss o` | `diquestidisordiniinefeioderenzodannteuiunadiquetetre` |
| `32v_L19` | `cat2557_bare_oos` | `33/34` | `r g^s Qo 3~ * Qo M 4c & ff o uu g Sloop Qo ff Qo * f 8^v z x a^n uu 1^a o 6~ 8^o uu 8^v g^s o uu q` | `fesiocuceogramuen<g>aouocederecoltenpoetnonresienq` |
| `32v_L20` | `cat2557_bare_oos` | `28/29` | `ff o b [?struck_glyph] ff o b 3 b 4c [chome_uolessimo_dire] 4c b uu Sloop tri uu 4c n g^a 8 5^m x ff 4c n g^a 4c Qo r uu` | `uei[?struck_glyph]uei<3>ia[chome_uolessimo_dire]ainagnarquadisaluarquaaofen` |
| `32v_L21` | `cat2557_bare_oos` | `27/27` | `5^1 do g^s 3^a * 8^o uu g^s x o [Aghuzzo] a^n uu 4c b x r n 5^1 [uteranno_Coloro] K q o- 1 6~ n b r c^w` | `modosipacenonsile[Aghuzzo]tenailfermo[uteranno_Coloro]laqmecitrifene` |
| `32v_L22` | `cat2557_bare_oos` | `27/27` | `4c [intender_il_bisognio] 4c z o- 4c n [?blotted_K] 1 4c HH ff b [di_ualdelsa] 5~ HH 4c a^n uu a^n 8^v 8^o c^w ff b 1 4c z 6~ o` | `a[intender_il_bisognio]acomear[?blotted_K]ciallui[di_ualdelsa]nullatenterenoneuiciacote` |
| `32v_L23` | `cat2557_bare_oos` | `37/37` | `8^v 5^1 4c q ff 4c 6~ 3^m Qo 1 uu q ff o v~ x6 4c 4c m^e b pp o 4c n^a [Temperato] zi ff b a 1 o 9 4c 1 c^e uu 8 q` | `remoaquatroocinquemiglaafoipreato[Temperato]ziuiriciefaacimandiq` |
| `32v_L24` | `cat2557_bare_oos` | `30/30` | `a^n o- 4c M uu 6 q n f M Qo 10~ b o 6~ K 3~ 4c f q uu ob zi f g^s n ff b n ob [pch_a_ogni_modo]` | `temeagrnstqrdegrossietlacuadeqntizidesiruirti[pch_a_ogni_modo]` |
| `32v_L25` | `cat2557_bare_oos` | `23/24` | `z^m n K 3~ 4c o 8^o g M n 5^m ob 9^n ff ob o- v~ K [perhore] [ch] x6 zi 4c ff o 8^v [et_ogni_modo_me]` | `perlacuaeno<g>grrsatipiutimemila[perhore][ch]glziauere[et_ogni_modo_me]` |
| `32v_L26` | `cat2557_bare_oos` | `21/21` | `[glauete_a_rendere] 4c n o uu f 8^v [Sicch] z^m n q ff o 6 b 3^a 4c [tanto_sara] ff m^1 1 6~ 4c 8 [pros-]` | `[glauete_a_rendere]arendere[Sicch]perquestipaa[tanto_sara]unacitadi[pros-]` |
| `32v_L27` | `cat2557_bare_oos` | `28/29` | `[cuttj] ss o v~ K [oltre] q q f o HH b [ch] [ogni_modo] c^e ff o a^n 4c uu 8^v [ch] b uu g 6~ Qo 5^m 8^v b Qo 8^o 1 n` | `[cuttj]tremila[oltre]qqdeelli[ch][ogni_modo]maueteanre[ch]in<g>tosareionocir` |

### Folio `c. 33r` (pos 52 — 21 cipher lines, `570/575` tokens)
| Line | Split | Mapped/Total | Verbatim Canonical Token Stream | Raw Unedited Mechanical Decode |
|---|---|---:|---|---|
| `33r_L01` | `cat2557_bare_oos` | `26/26` | `yb h 4c q ff 4c 6~ 3^m v~ K 1 uu q ff o * uu n^a [Et_aogni_modo_amano_amano] c^w ff capB c^w K x ss 4c` | `phaquatromilacinquecento[Et_aogni_modo_amano_amano]neunanelaltra` |
| `33r_L02` | `cat2557_bare_oos` | `22/22` | `c^e f HH o M uu b q n f 20~ r 8^v 8^v a^n q o b + z 6 6 [et_diquelle_uacche_sene_piglera_partito]` | `madellegrniqrdesoferereteqeicacostst[et_diquelle_uacche_sene_piglera_partito]` |
| `33r_L03` | `cat2557_bare_oos` | `44/44` | `c^e q ff o HH Qo 8^o uu q 8^v a^n 5^m a Sloop + g- Qo c^w 8 uu 8^v f s 5^m 4c 4c x ss b 8 8^o uu q 8^v ob z^m n f n ff b q ff o` | `maquellononqretesariacagoonedinredessaaaltridinonqretiperderuique` |
| `33r_L04` | `cat2557_bare_oos` | `36/36` | `HH Qo 4c ff o a^n q 6~ Qo b uu g^a 8 4c Qo a Sloop Qo ff ff b ff Qo * f n^a uu 8^v 4c ff b 20~ 8 9 6~ Qo [accio]` | `lloaueteqtoinquadiaoriaouuiuocedetonreauisodifato[accio]` |
| `33r_L05` | `cat2557_bare_oos` | `35/35` | `[habbiate] u^a Qo m^1 b uu m^o n c^e ob Qo c^w 8 9 6 o capG z o- 8^o o n^a o b x [Buono] h 4c 4c z n uu n^a h 4c ff o` | `[habbiate]buonaindarmationedifastelecomenoetoeil[Buono]haacorntohaue` |
| `33r_L06` | `cat2557_bare_oos` | `27/27` | `8^v o ss o uu 8^w v~ K [Prosentij] 20~ 8^o b uu f HH 4c m^1 ff o [et_partimo_diquidj] o * uu 9 Qo 7^m q m^a Qo` | `reetrentamila[Prosentij]sonoindellanaue[et_partimo_diquidj]ecenfaoniqnno` |
| `33r_L07` | `cat2557_bare_oos` | `20/20` | `K pp Qo o- 10~ 4c [et_rifare_atutte_ledette] 4c [?cancelled_q] 8^o ff 4c ob 9^n x6 Qo uu Qo o z^m tri 7^m [Aroci?]` | `lapromessa[et_rifare_atutte_ledette]a[?cancelled_q]nouatipiglonoepegni[Aroci?]` |
| `33r_L08` | `cat2557_bare_oos` | `34/34` | `[glone] 8 do 8 1 v~ K capF g^s n ff Qo 8^o [Iuillanj_de] [?loop_j_or_sect] 4c q ff 4c K c^w q b n s 4c r v~ K o x q ff 4c capG b n` | `[glone]didodicimilalesiruono[Iuillanj_de][?loop_j_or_sect]aqualaneqirsafemilaelqualeir` |
| `33r_L09` | `cat2557_bare_oos` | `39/39` | `s 4c x6 b 4c q ff 4c g^a ff Qo a^n 6~ 4c n^a hb g^s q 3~ * z^m n f a Sloop q ff 4c g^a 9 6~ 4c s ob 8 o uu ob 4c` | `sagliaquaquauotetatotusiqcuceperderiaquaquafatastidientia` |
| `33r_L10` | `cat2557_bare_oos` | `26/27` | `[di_martino] z^m n h 4c ff o 8^v ff 7 o HH 4c n^a ob 20~ HH o ff 4c n^a [Il_Cancelliere] ff o uu ob v~ K c^w` | `[di_martino]perhauereu<7>ellatotisolleuato[Il_Cancelliere]uentimilane` |
| `33r_L11` | `cat2557_bare_oos` | `7/8` | `+ ff 4c f x6 ff 3 1 [Gloratorj_dello_delre_dispagnia_hanno_chome_Eurgonj_delui_Careio]` | `cauadeglu<3>ci[Gloratorj_dello_delre_dispagnia_hanno_chome_Eurgonj_delui_Careio]` |
| `33r_L12` | `cat2557_bare_oos` | `41/41` | `capF 20~ HH o 1 8^w 8^o f HH 4c b uu ff o 6~ 6 20~ a Sloop ob s b 20~ HH o 1 8^w capF 3^m f HH 4c 3~ 10~ 4c 8^w ob x ff m^1 z` | `lesollecitanodellainuetstsoriatisisollecitalerodellacussatatilunaco` |
| `33r_L13` | `cat2557_bare_oos` | `39/39` | `5^m ob x 4c x ss 4c h 4c tri ff 6~ b ob 4c b uu g^s ff o r ob b 8^o HH b ss 4c 6~ ++ 8^o b h 4c ob 4c s z^m n` | `satilaltrahagutitiainsiuefetiinollitratcnoihatiasper` |
| `33r_L14` | `cat2557_bare_oos` | `20/20` | `r ob h Qo 3~ ff a Sloop 6 1 uu Qo uu Qo uu g^a q 1^a uu 4c [Questa_lra_Scripta_isino_addi_xxiiii]` | `fetihocuuriastcinononquaqpona[Questa_lra_Scripta_isino_addi_xxiiii]` |
| `33r_L15` | `cat2557_bare_oos` | `23/24` | `[questa_mattina_siamo_axxvj_et_quello] z 7 Qo g^a o 1^a b f cr b ff Qo 4c 8 o 1 h Qo + 3^m o n m^1 a` | `[questa_mattina_siamo_axxvj_et_quello]co<7>oquaepoidecriuoadiecihocaroernari` |
| `33r_L16` | `cat2557_bare_oos` | `14/14` | `g^a b 4c 8^o 4c 9^n ob x6 4c 8^o [pquanto_Sitenda_pche_sidimostrera_Aghuto_et_acompagnato] 8^o a n g^a` | `quaianoapitiglano[pquanto_Sitenda_pche_sidimostrera_Aghuto_et_acompagnato]norirqua` |
| `33r_L17` | `cat2557_bare_oos` | `27/29` | `4c 8^o + ff 5^m f 8 20~ n 8 7^m [Eglie_stato_ame_uno] y h o ff b o c^w 4c ff Qo b ob n^a y h o a Sloop` | `anocausadedisordini[Eglie_stato_ame_uno]<y>heuieneauoitito<y>heria` |
| `33r_L18` | `cat2557_bare_oos` | `32/32` | `ff [chome_anoj_et_alloro] ff b b x o 8 n^a v~ tri 8^o capF ob 3~ n q a Sloop ff ff b r m^1 z 5^m b a uu 1^a n 8^w uu` | `u[chome_anoj_et_alloro]uiileditomignoleticurqriauuifenacosairinportan` |
| `33r_L19` | `cat2557_bare_oos` | `24/24` | `a^n K q ff 4c capG [laquale_conducendo_glio_promesso] q ff 4c uu n^a z^m n ff m^1 f ob 6~ 4c 5^m a Sloop b uu` | `telaquale[laquale_conducendo_glio_promesso]quantoperunadetitasariain` |
| `33r_L20` | `cat2557_bare_oos` | `26/26` | `q ff o 6~ 4c hb [mi_parerebbe_buona_spesa] ob 9 6~ Qo o z^m n b uu ss Qo do 6~ Qo 8 g^s a Sloop 6~ Qo` | `quetatu[mi_parerebbe_buona_spesa]tifatoeperintrodotodisiriato` |
| `33r_L21` | `cat2557_bare_oos` | `8/8` | `uu 1^a uu ss b o s K` | `npontriesla` |

</details>

---

## Standalone Verification

Run the included 100% standard-library read-only verifier (`verify_cat2557.py`) with `python -B verify_cat2557.py` either in-place (checks exact parity against `key.tsv` and `cat2557_verified.json`) or copied standalone to any temporary directory (exits `0`, zero disk writes, executes all 90 physical lines (91 split records, with `12r_L02` split into `_fit` and `_oos`) deterministic decode checks, key attestation audit, and `N = 1,000` shuffled-key Italian quadgram controls including strict zero-DOF on `#2557` and homograph-collapsed `q/9`, `6/6~`).
