# Technical Cryptanalytic & Paleographic Report — Cat #2557 ("La Ciffera di Cappone", ASF MAP XLIII doc. 14 & Sister doc. 4)

**Attribution:** Google Gemini (via Google Antigravity)
**License:** Scoped MIT License (see `LICENSE`)
**Catalogue Target:** Cat #2557 — Piero Capponi to Lorenzo de' Medici, 25 June 1486 (ASF MAP XLIII doc. 14, cc. 32r-33v; docket 28 June 1486)
**Glossed Sister Witness:** ASF MAP XLIII doc. 4, cc. 12r-12v, 5 July 1486 (docket 9 July 1486)
**External Sister Key Sheet:** Gabbrielli Vol. 1, Key 24 (*an. 1486, Capponius Petrus, Carteg. de' X di Balia Filze N. 37*), Ilardi reel 58, frame `58-28`, Yale Dataverse `doi:10.60600/YU/XKVOWE` (CC0 1.0)
**Status Classification:** **`decoded`** (`2445/2507 = 97.53%` mechanical coverage on bare Cat #2557; `621/625 = 99.36%` on bare Doc. 4)

---

## 1. Archival Provenance, Openness & Prior-Work Sweep

1. **Repository & Literature Openness Check:** Checked `catalogue.json` (entry `#2557`, `counted: true`, `verdict: "open"`), GitHub open and closed issues/PRs on `dbourdeau/cyphersolver`, `targets/` (all 18 1478-1495 Florentine/Medici targets), DECODE, Tomokiyo's Italian index, and printed editions. Ernesto Pontieri (1964) printed only the contemporaneously glossed MAP XLIII letters (docs. 6 and 13). Neither MAP XLIII doc. 14 (`#2557`) nor MAP XLIII doc. 4 has a published decipherment or surviving archival key sheet in Gabbrielli Vol. 1 (Ilardi reel 58 keys 13-31 checked, including Key 24 *Petrus Capponius*, Key 29 *Nerius Capponius*, Key 31 *Johannes Capponius*).
2. **Prior Repository Credit:**
   - Brice Dudout (`#610`): inventoried Gabbrielli Vol. 1 key headings.
   - Malcolm McBratney (PR `#1178`): tested Gabbrielli Keys 22 and 24 against MAP XLIII doc. 14 and recorded a negative result (correctly noting Key 24 alone does not decode doc. 14).
   - PR `#1364`/`#1378`: read the 25 June 1486 dateline on `c. 33r` (pos 52).
   - `fauxnatty` (`targets/lorenzo1485`): digitized Gabbrielli Key 24 (`sheet_58_28`).
3. **Methodology Note:** Because clear-text headers, colophons, dockets, and dates on both letters name Piero Capponi, Lorenzo de' Medici, June-July 1486, and *"la Ciffera di Cappone"*, this study is **ciphertext-only with respect to key material on Cat #2557** (with zero key sheet surviving for Cappone's cipher), using Doc. 4's contemporary 2-line gloss (`12r_L01`-`L02` left) solely as the labeled `doc4_gloss_fit` training anchor and holding out both Doc. 4's 13 unglossed lines (`doc4_bare_oos`) and all 76 bare cipher lines of Cat #2557 (`cat2557_bare_oos`) for independent out-of-sample testing.

### Source Scan Integrity (SHA-256)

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

## 2. Structural Relationship to Gabbrielli Key 24 (`sheet_58_28`)

The contemporary interlinear gloss on Doc. 4 (`12r_L01` and `12r_L02` left, ~140 characters) reads:
> *Io ui haueuo scripto molto alungho e[t] [unglossed gap: le lettere] mi sono state intercepte et benche fussino in cifera tucte sono state diciferate et ui [e] cosa d'importanza maxime che il [one d...]*

Token-by-token alignment of this gloss proves that **"La Ciffera di Cappone"** (used June-July 1486 before Capponi switched in August 1486 to *"la Ciffra de' Dieci"*, Gabbrielli Key 24, in Cat `#2555` and `#2556`) is a **direct sister variant of Gabbrielli Key 24**:

| Cipher Component | Gabbrielli Key 24 (`sheet_58_28`, Aug 1486) | "La Ciffera di Cappone" (Jun-Jul 1486) | Provenance |
|---|---|---|---|
| Vowels (`a, e, i, o, u`) | `7/50/30, z/59/60, 4/13/9, 16/51/28, 96/90` | `4/4c/Sloop, o, b, Qo, ff` | `doc4_gloss_fit` (+ `4c` cross-folio `#2557`) |
| Swapped Consonants (`c, h, l, q, z`) | `cq, So, uyu, [blank], =` | `++, h, x, q, Odot` | `doc4_gloss_fit` / `doc4_bare_oos` / `cat2557_cross_folio` |
| Inherited Consonants (`f, g, m, n, p, r, s, t`) | `p, tri, e-, uu, yb, n, s, 6~` | **IDENTICAL (`p, tri, &, uu, yb, n, s, 6~`)** | `key24_verbatim` |
| Doubles & Clusters | `m^a=nn, 10~=ss, tt=tt, cr=cr, x6=gl, M=gr, pp=pr, ss=tr, y~=ll, 6=dr` | **8 IDENTICAL**, plus **`HH=ll`**, **`6=st`** | `key24_verbatim` + `doc4_gloss_fit` / `doc4_bare_oos` |
| CV Syllables | 60+ CV signs | **44 IDENTICAL** (`u^o=be..zi=zi`), plus Cappone variants **`z=co, do=do, K=la, capF/capG/q-=le, 5=lu, capB=na, 5^m=sa, 20~=so, n^a=to, x^~=xi`** | `key24_verbatim` + `doc4_gloss_fit` / `doc4_bare_oos` / `cat2557_cross_folio` |

This structural link immediately explains PR `#1178`'s negative check: applying Key 24 verbatim maps the consonants and ~44 CV syllables correctly, but fails completely on all five high-frequency vowels, `c/h/l/q`, `ll/st`, and the ten Cappone syllable variants.

---

## 3. Paleographic & Bare-Ink Verification Audit (3x-5x Zoom)

Every folio of Doc. 4 (`c. 12r`, 14 lines) and Cat #2557 (`c. 32r` 28 lines, `c. 32v` 27 lines, `c. 33r` 21 lines + colophon) was transcribed from 3x-5x left/right split crops under strict bare-ink discipline (zero projection of expected letters onto ink). Key visual resolutions:

1. **Mid-letter cursive `4` shift (`4` -> `4c = a`):** On Doc. 4 and `c. 32r` L01-L10, `a` is written as angular `4`. From `c. 32r` L10 onward across `c. 32v` and `c. 33r`, the clerk writes the exact same 15th-century Florentine digit `4` as a single-stroke vertically bisected loop (`4c`), directly matching the looped digit `4` in `1486` on both verso dockets (`c. 12v` and `c. 33v`). Visually distinct from `q` (bowl strictly left of stem) in adjacent positions such as `quanto` (`33r_L19`: `q ff 4c uu n^a`), `quando` (`32r_L16`: `q ff 4c uu do`), and `questa` (`33r_L20`: `q ff o 6~ 4c`, raw `queta`).
2. **`K = la` (34+ occurrences across all 4 folios):** Uniquely proven by five independent numeric compounds (`v~ K` = `mila` in `quatro mila cinquecento` `33r_L01`, `trenta mila` `33r_L06`, `dodici mila` `33r_L08`, `uenti mila` `33r_L10`, `tre mila` `32v_L27`) plus definite articles (`dimenticato la guerra` `32v_L09`, `la promessa` `33r_L07`, `la pace` `32r_L05/L09, 32v_L05`, `la fame` `32v_L13/L21`, `la quale` `33r_L19`, `ne una ne l'altra` `33r_L01`, `l'altro` Doc. 4 `12r_L03`).
3. **`HH = ll` (25+ occurrences across both letters):** Tall capital `H` (distinct from lowercase arched `h = h`), confirmed in `a quello ui` (Doc. 4 `12r_L11`), `ma quello` (`33r_L03`), `quello` (`32r_L11`), `di quello` (`32r_L23/L24`), `della` (`33r_L06/L12`), `dello` (`32r_L21`), `nelle` (`32r_L21`), `allui` (`32v_L22`), `solleuato` (`33r_L10`), `sollecitano` (`33r_L12`). (Note: `32r_L23` `4c HH o n` decodes raw `aller`; `alloro` occurs inline in clear on `33r_L18`.)
4. **`do = do`, `capG = le`, `Odot = z`, `capB = na`:** Hooked C-loop `do` (lacking the raised `a` of `g^a = qua`) verified across `quando` (`12r_L06, 32r_L16/L22`), `modo` (`12r_L08/L09, 32r_L15, 32v_L06/L21`), `credo` (`12r_L10/L13`), `potendo` (`12r_L12`), `comodo` (`12r_L12`), `pensando` (`32r_L21`), `sicondo` (`32v_L01`). `capG = le` verified in `la quale` (`33r_L19`), `el quale` (`33r_L08`), `per le mani` (`32v_L08`), `in tale` (`32v_L05`). `Odot = z` verified in `uengono innanzi piagnendo` (`32v_L12`) and `derenzo` (`32v_L18`, `f 8^v uu Odot Qo`, scribal slip `f=de` for `Lorenzo`). `capB = na` verified across two folios in `si non una ne` (`32v_L02`) and `ne una ne l'altra` (`33r_L01`).
5. **`ss = tr` vs `ff = u`:** Cleanly split at 3x-4x by presence (`ff`) vs absence (`ss`) of horizontal crossbar (`il contrario`, `per altra uia`, `l'altro`, `l'altra`, `dentro`, `trenta`, `introdoto`).
6. **Near-homograph `q = q` / `9 = fa` & open unmapped signs:** Straight-stem `q` and curved-foot `9` occasionally overlap in rapid cursive (mirroring Key 24's own `9/q` homograph); raw bare ink is never silently normalized (`qme`, `qrete` remain verbatim in raw output) and our homograph-collapsed null control (`q/9 -> q`, `6/6~ -> 6~`) confirms `Z = +11.94` (`0/5,000`). Remaining open signs (`62/2507 = 2.47%` on `#2557`: `7` (18x), `g` (10x), `revC` (7x), `3` (7x), `6^a` (4x), `r^a` (2x), `y` (2x), `n^m` (1x), `1^o` (1x), `4c~` (1x), `z^a` (1x), `5^n` (1x), `5^v` (1x), `q^o` (1x), `d` (1x), `z^v` (1x), `Qo^v` (1x), `4c^m` (1x), `g^o` (1x); `4/625` on Doc. 4: `3` (2x), `Sloop^a` (1x), `g` (1x)) are left strictly unmapped rather than forced.

### Clerk Slips & Bare-Ink Anomalies Log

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

## 4. Key Attestation & Quantitative Null Controls

- **Combined active `key.tsv` (`SHA-256: c731f7fccfcf4c1bb9c0e36d53c1379813ad43ccea458d380deb2a856f360d52`):** **`86` active entries** = **`84` attested `>= 2x`** + **`2` singletons (`1x`: `co`, `m^e`)**, **`0` zero-occurrence entries** (`14` unused Key 24 entries omitted: `w=b`, `7^a=cc`, `p~=ga`, `y^e=le`, `y^s=li`, `y^o=lo`, `y^n=lu`, `g^e=que`, `g^v=qui`, `5^o=ra`, `12~=se`, `L^o=su`, `x^1=ve`, `x^v=vo`).
- **Cat #2557 alone:** **`85` active entries** = **`79` attested `>= 2x`** + **`6` singletons (`1x`)**; `1` Doc. 4-only entry (`u^o`, `3x`).
- **Provenance breakdown:** `key24_verbatim` = `60`, `doc4_gloss_fit` = `17`, `doc4_bare_oos` = `5`, `cat2557_cross_folio` = `4`.

### Out-of-Sample Italian Quadgram (`N = 5,000`) & External Lexicon `Dict5` (`N = 1,000`) Controls

Scored strictly against the external normalized Italian lexicon `it.json.gz` (89,239 words, `v->u`, `j->i`, top-4,000 quadgrams, floor `-7.4263`, Viterbi non-overlapping `len >= 5` dictionary word coverage):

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

## 5. Historical Content Summary (Reconciled Against Raw Decoded Lines)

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

## 6. Reproducibility & Verification

`verify_cat2557.py` is 100% Python standard library, strictly read-only, embeds the exact `86`-entry `key.tsv` data, all `90` physical lines (`91` split records, with `12r_L02` split into `_fit` and `_oos`) verbatim token streams and expected raw decodes, and the compressed top-4,000 out-of-sample Italian quadgram table. Running `python -B verify_cat2557.py` verifies exact count/key attestation, 100% deterministic line-by-line decoding, sibling `key.tsv` / `cat2557_verified.json` parity (when in-place), and `N = 1,000` shuffled-key null controls (including strict zero-DOF on `#2557` and homograph-collapsed `q/9`, `6/6~`), exiting `0` both in-place and standalone from `%TEMP%`.
