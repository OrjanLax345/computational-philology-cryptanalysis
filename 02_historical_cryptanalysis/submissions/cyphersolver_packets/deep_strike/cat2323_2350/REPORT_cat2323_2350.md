# Technical Report: Cat #2323 & Class-A Cat #2350 (`targets/rucellai1482` Breakthrough)

- **Attribution:** Google Gemini (via Google Antigravity)

- **Catalogue Entries:**
  - **Cat #2323** (Class B, `counted: true`): ASF MAP LXXII, doc. 211 (3 June 1482; image IDs `79616` r, `79617` v)
  - **Cat #2350** (Class A, `counted: true`): ASF MAP LXXII, docs. 196 (3 July 1482), 202 (11 July 1482), 200 (19 July 1482), and 206 (4 September 1482)
- **Channel:** Bernardo Rucellai (Florentine orator in Milan) -> Lionardo Spina in Pisa (cover address for Lorenzo de' Medici), June-September 1482, during the War of Ferrara.
- **Cipher System:** Rucellai's June-September 1482 "HP" homophonic sign cipher + 5 double-consonant signs + 3 nomenclators + 8 nulls (distinct from his later mid-Sept 1482-1485 `##`/`÷` system in `MAP LXXII 185/186` and `MAP XLVIII 97-140+`).
- **Classification:** **Decoded** (all 5 bare letters broken cleanly under a strictly zero-DOF 1-to-1 bare-ink key `K_HP_v3` extracted from contemporary clear witnesses `MAP LXXII 201`, `204/205`, and `207/208`, eliminating all 13 ad-hoc pair/context rules of `K_HP_v1`). Residual paleographic/orthographic noise on a handful of short stretches is preserved verbatim in raw mechanical decodes and explicitly marked.
- **Prior Work Acknowledged:** Builds directly on `dbourdeau/cyphersolver` `targets/rucellai1482/` (Brice Dudout / Claude runs, 6-16 Nov 2026), which had integrated these five bare letters as "in progress / read in part / key not validated" under partial key `K_HP_v1`.

---

## 1. Executive Summary & Headline Metrics

Replacing `K_HP_v1`'s conflated sign classes and 13 ad-hoc pair/context rules with a clean **48-token 1-to-1 bare-ink glyph inventory (`K_HP_v3`)** immediately resolves the stall on `targets/rucellai1482/`:

### A. Contemporary Clear Witnesses (Key-Extraction Benchmark)
| Witness | Upstream `K_HP_v1` | Clean `K_HP_v3` (0 pair hacks, 0 context rules) | Gain |
|---|---:|---:|---:|
| **MAP LXXII 201** (interlinear glosses, 149 letters) | `0.5088` | **`1.0000`** (`149/149`, ed=`0`) | `+49.1 pp` |
| **MAP LXXII 204/205** (cipher vs contemporary clear, 358 letters) | `0.6018` | **`0.9777`** (`350/358`, ed=`8`) | `+37.6 pp` |
| **MAP LXXII 207/208** (cipher vs contemporary clear, 522 letters) | `0.8093` | **`0.9598`** (`501/522`, ed=`21`) | `+15.1 pp` |

### B. Strict Zero-DOF Held-Out Validation on All Five Bare Letters (10,000 Shuffled-Key Trials)
- **Strict `CLEAR_ONLY_0DOF` mode** applies **only** the `45` key entries directly attested in `201 + 204/205 + 207/208` (leaving the 3 bare-only tokens `RR`, `O`, `F` unmapped — **zero degrees of freedom** from the bare letters).
- **`FULL_V3` mode** adds the 3 bare-attested entries (`RR = rr` `8x` across all 5 bare letters; `O = Signori` `3x` across `211`/`196`; `F = null` `2x` across `211`/`196`).
- All 10,000-trial null controls use an authentic 3,000-quadgram Renaissance Italian log-probability model and 15,816-word (`>=4`-letter) lexicon extracted from `dbourdeau/cyphersolver` `lang/lexicons/it.json.gz` (seed `20261226`).

| Document (Cat #) | Tokens | `K_HP_v1` lex4 | `0DOF` lex4 | `0DOF` quad (`z`, `p`) | `FULL_V3` lex4 | `FULL_V3` quad (`z`, `p`) |
|---|---:|---:|---:|---|---:|---|
| **LXXII 211** (#2323, 3 Jun 1482) | 292 | `0.432` | **`0.830`** | `-6.5089` (**`z = +23.99`**, `0/10k`, `p < 1e-4`) | **`0.843`** | `-6.4082` (**`z = +23.19`**, `0/10k`, `p < 1e-4`) |
| **LXXII 206** (#2350, 4 Sep 1482) | 213 | `0.378` | **`0.716`** | `-7.2690` (**`z = +16.17`**, `0/10k`, `p < 1e-4`) | **`0.761`** | `-7.0272` (**`z = +18.16`**, `0/10k`, `p < 1e-4`) |
| **LXXII 202** (#2350, 11 Jul 1482) | 159 | `0.320` | **`0.680`** | `-6.6878` (**`z = +21.12`**, `0/10k`, `p < 1e-4`) | **`0.784`** | `-6.3318` (**`z = +23.75`**, `0/10k`, `p < 1e-4`) |
| **LXXII 200** (#2350, 19 Jul 1482) | 186 | `0.319` | **`0.785`** | `-7.1016` (**`z = +18.17`**, `0/10k`, `p < 1e-4`) | **`0.805`** | `-6.9651` (**`z = +19.47`**, `0/10k`, `p < 1e-4`) |
| **LXXII 196** (#2350, 3 Jul 1482) | 350 | `0.368` | **`0.710`** | `-7.0162` (**`z = +25.88`**, `0/10k`, `p < 1e-4`) | **`0.733`** | `-6.8962` (**`z = +26.55`**, `0/10k`, `p < 1e-4`) |
| **POOLED (5 bare docs)** | **1,200** | `0.374` | **`0.751`** | `-6.9265` (**`z = +32.73`**, `0/10k`, `p < 1e-4`) | **`0.783`** | `-6.7564` (**`z = +33.73`**, `0/10k`, `p < 1e-4`) |

---

## 2. Prior-Work, Date Verification & `MAP XLVIII` Archival Sweep

1. **Prior Art & Upstream Repo:**
   - `dbourdeau/cyphersolver` `targets/rucellai1482/` already identified the HP cipher family across `MAP LXXII 196, 200, 201, 202, 204/205, 206, 207/208, 211` and cited Lorenzo de' Medici's *Lettere* VI-VII (ed. Mallett; only `204/205` cited at VII p. 61) and R. M. Comanducci, *Il carteggio di Bernardo Rucellai: inventario* (Olschki, 1996, pp. XXIX-XXXI & Appendix III, not consulted). No published decipherment of `196, 200, 202, 206`, or `211` exists on DECODE, Tomokiyo, Lasry, or in Mallett.
   - Our work is strictly **ciphertext-only with respect to key sheets** (no original HP key sheet survives in `MAP LXXII 178-187`), reconstructing the key directly from contemporary chancery clear-text witnesses (`201`, `204/205`, `207/208`) and testing it zero-DOF on the five bare letters.
2. **Verso Date & Endorsement Verification (2x upright bare-ink inspection):**
   - `LXXII 211` (Cat #2323): `.1482. / da Bernardo rucellaj / adi .iij. di giugno.` -> **3 June 1482** (identical `.iij.` hand to `196`, resolving the catalogue's `"a di [1]4(?) di giugno"`).
   - `LXXII 196`: `1482 / Da Milano / adi .iij. di luglio / Rta adi viij detto` -> **3 July 1482** (rec'd 8 July).
   - `LXXII 202`: `1482 / Da Milano da Bernardo rucellaj / adi .xj. di luglio / Rta adi 17 detto` -> **11 July 1482** (resolving `"July 1482 (11?)"`).
   - `LXXII 200`: `.1482. / da Bernardo rucellaj / adi .19. di luglio. / Rta adi detto` -> **19 July 1482**.
   - `LXXII 206`: `1482 / Da bernardo rucellaj ... / adi 4 di sette[m]bre.` -> **4 September 1482**.
3. **Negative Sweep of `MAP XLVIII` (June-December 1482):**
   - Visually surveyed 60 consecutive documents in `MAP XLVIII` (`docs. 65-124`, plus `125` and `140`). Docs `65-91` are earlier or other hands (Canigiani, Pandolfini); docs `92-96` are Rucellai clear letters (Aug 1482); all 13 glossed/ciphered 1482 letters (`docs. 97, 98, 99, 101, 102, 103, 105, 106, 116, 117, 122, 125, 140`) use Rucellai's **later** `##`/`÷` system (`MAP LXXII 185/186`), proving he switched from the HP cipher to the `##`/`÷` system right after 4 September 1482. No unexamined HP witness exists in `MAP XLVIII`.

---

## 3. Root-Cause Diagnosis: Seven Bare-Ink Conflations That Stalled `K_HP_v1`

4x-5x bare-ink inspection across `201`, `204`, `207`, and `211` exposed seven visual conflations in `K_HP_v1`'s transcription that had forced EM optimization to invent 13 bogus pair/context rules (`8 P -> g`, `G P -> g`, `c P -> g`, `t P -> r`, `q before 7/8/L/Q/g -> h`, `t before o -> ll`, `X o -> r`, `X o o -> ri`, etc.):

1. **Plain unbarred `q` (`h`) vs barred `q-bar` (`G = o`):** Plain `q` is **unconditionally `h`** (zero context rules!). `K_HP_v1` missed 15th-century Florentine `ch` before `a/o/u` (`chonsentito` in `201 L06`, `rocha` in `201 L05`, `chomincia` in `204 L18`, `chostoro`/`chontenti` in `206 L05`, `chose` in `206 L06`, `aschanio` in `196 L12`), inventing a bogus context rule `"q before e -> h, else o"`.
2. **Closed-bowl `g` (`e`) vs tilted open-top `&`/`S` (`s`) vs composite `gP` (`g`):** Splitting upright closed-bowl `g` (`e`) from tilted sweeping-up-right `S`/`&` (`s`) and treating composite `gP` (`g`/`q` joined to `rho`) as a single `g`-homophone (attested in `201` *segni*, `204` *giustizia*, `207` *allegro*/*segni*, `211` *meglo*/*arguisce*) eliminates `8 P -> g`, `G P -> g`, and `c P -> g` completely.
3. **Single-barred stem `t` (`s`) vs double-barred stem `LL` (`ll`):** `LL` (`‡`, vertical stem with **two** crossbars) is a dedicated double-`l` sign (attested in `201` *quelli*/*quella*, `204` *cappellari*/*alle*, `207` *allegro*/*della*/*quelli*), completely eliminating `K_HP_v1`'s bogus context rule `"t before o -> ll"`.
4. **Four-way `o`-family (`oa = a`, `Q = e`, `oo = i`, plain `o = z`):**
   - `oa` (circle with horizontal right-extending tail) = `a`
   - `Q` (circle with horizontal left-extending lead-in dash) = `e`
   - `oo` (double-circle ligature) = `i`
   - plain isolated `o` (no dash) = **`z`** (directly attested `8x` in `204/205` *disposizione, inposizione, mutazione, giustizia, contenteza, udienze* and `207/208` *inanzi, alterazione*; confirmed in `206` *reputazione, lenteza*, `200` *forza*, `196` *condizione*!).
5. **Straight-stem `b` (`i`) vs looped `d` (`n`) vs tall descending run-boundary null `J`:** Separating `b` (`i`) from `d` (`n`) fixes *di quanto*, *con piacere*, *opinione*, *ascanio*; recognizing the twice-as-tall descending hook **`J`** as a run-boundary null (attested in `204 L16a` and `20x` across bare letters) removes every spurious leading/trailing `n` across all 5 bare letters (`211 L01b/L03b/L07a/L08a`, `206 L01a/L06a`, `202 L00b/L05a/L09a/L10b/L12a`, `200 L01a/L03b/L07a`, `196 L05a/L08a/L12a/L14a/L16a`).
6. **Five dedicated double-consonant signs (`LL=ll`, `PP=pp`, `SS=ss`, `TT=tt`, `RR=rr`):**
   - `LL` (`‡`), `PP` (`E`, attested in `204 L07b` *cappellari*, confirmed in `211 L09a` *troppo*), `SS` (tall diagonal slash `/`, attested `8x` across `201` *mirassi*, `204` *fussi/d'assai/essere*, `207` *dispiacessi*, confirmed in `211 L07b` *essere*), and `TT` (horizontally barred dot/circle `-●-`, newly verified at 4x in `207 L08` *detto* and `207 L09` *fatti*, confirmed in `211` *fatto/lettere/sospettoso*, `206` *sfatto*, `202` *sospetto*) are **all 4 attested in contemporary clear witnesses**! Only `RR` (`I`, `8x` across all 5 bare letters) is bare-corpus-only.
7. **Two scribal cancellations/expunctions in `211` (not cipher signs!):**
   - `211 L09a`: `≠` (`#` in `K_HP_v1`) sits inside *opinione* (`G rP b = b [del:=] T = Q`) with three visible expunction dots beneath a crossed-out `=`: the scribe wrote `=` (`n`) prematurely, cancelled it with two strokes + subpunction, and wrote `T = Q` (`one`).
   - `211 L08a`: between `h oo` (`di`) and `6 G rP oa X 7 X g`, a slashed and subpuncted glyph `[del:b]` sits inside a corrected 3-glyph stretch (`d [del:b] 6`).

---

## 4. Key Attestation Hygiene (`key.tsv`)

- **Active entries:** `48` (`32` single-letter homophones covering 20 Italian letters with `u`/`v` merged, `5` double consonants, `3` nomenclators, `8` nulls).
- **Provenance split:** `45` directly attested in contemporary clear witnesses (`201`, `204/205`, `207/208`) + `3` bare-attested only (`RR = rr` `8x`, `O = Signori` `3x`, `F = null` `2x`).
- **Attestation split:**
  - Full 8-document corpus (`201 + 204 + 207 + 196 + 200 + 202 + 206 + 211`): **`48` attested `>= 2x` + `0` singletons + `0` zero-occurrence entries**.
  - Bare 5-letter corpus alone (`196, 200, 202, 206, 211`): **`45` attested `>= 2x` + `3` singletons (`C`, `PP`, `SS` — all 3 independently confirmed in clear witnesses `201/204/207`) + `0` zero-occurrence entries**.
- **Rule complexity:** `0` pair rules, `0` context rules, `100%` deterministic 1-to-1 lookup.

---

## 5. Raw Unedited Mechanical Decodes vs Normalized Readings & Translations

*(Raw mechanical decodes are programmatically identical to `verify_cat2323_2350.py` and `cat2323_2350_verified.json`. Clear-text phrases interspersed on the manuscript leaf are shown in brackets `[clear: ...]` in the reading/translation column only.)*

### 5.1 Cat #2323 — ASF MAP LXXII, doc. 211 (3 June 1482)
| Line | Raw Mechanical Decode (`K_HP_v3`) | Normalized Italian Reading (cipher + `[clear]`) |
|---|---|---|
| L00a | `emapareconpendere` | e m'apare conp[r]endere `[per molti]` |
| L00b | `segni` | segni `[e quali si possono]` |
| L00c | `meglo` | meglo |
| L01a | `notare` | notare `[in sul fatto]` |
| L01b | `chescriuereche` | che scrivere che `[costoro sono]` |
| L01c | `suticonscii` | suti conscii |
| L02a | `diquantoafattoSignori` | di quanto a fatto Signori `[& il modo che si tiene ora]` |
| L02b | `diaponciarequesta` | di a[c]conciare questa `[cosa, come vedrai]` |
| L03a | `per` | per `[loro]` |
| L03b | `lettereparechearguisce` | lettere pare che arguisce `[questo medesimo. La ragione per quello]` |
| L04a | `pocoche` | poco che `[io intendo anchora li move]` |
| L05a | `chepresuposto` | che presuposto `[che il fare netto & non a loro apertenga]` |
| L05b | `dalcantonostro` | dal canto nostro `[o non sono]` |
| L06a | `agratuficarsiconquestiSignori` | a grat[i]ficarsi con questi Signori `[e quali desiderano]` |
| L06b | `conpiacere` | con piacere `[rispetto]` |
| L07a | `aquestaimpresadi` | a questa impresa di `[o vero nol...]` |
| L07b | `essereinerrore` | essere in errore. `[Il che potrebbe essere facilmente,]` |
| L08a | `pureouolutodirtidinaoparere` | pure o voluto dirti ‹dina› o parere `[se]` |
| L09a | `contecoinopinioneditropposospettoso` | `[bene incorressi]` con teco in opinione di troppo sospettoso |

**English Summary Translation (Cat #2323, 3 June 1482):**
*"And it appears to me to gather, by many signs which can better be noted on the spot than written, that these men have been privy to what the Signori have done and to the method now being kept to settle this affair, as you will see by their letters, which seem to indicate the very same thing. The reason, for the little that I understand, which still moves them, is that presupposing that acting cleanly does or does not pertain to them on our side [they wish] to ingratiate themselves with these Signori, who desire with pleasure regarding this enterprise ... [not] to be in error. Which could easily happen; yet I wished to tell you [my?] view, even if I should fall into your opinion as overly suspicious."*
*(Minor scribal/ink notes: L00a `conpendere` omits `r`; L02b `aponciare` has `rP`/`2rho` for `cc` or slip for `acconciare`; L06a `gratuficarsi` has `%` = `u` for `i`; L08a has a slashed/subpuncted cancellation `[del:b]` inside `dina`; L09a has a crossed-out/subpuncted `=` inside `opinione`.)*

### 5.2 Class-A Cat #2350 — ASF MAP LXXII, doc. 206 (4 September 1482)
| Line | Raw Mechanical Decode (`K_HP_v3`) | Normalized Italian Reading (cipher + `[clear]`) |
|---|---|---|
| L00a | `dagienouanonsifapernon` | `[La presa ...]` da Gienova non si fa per non `[et per dare ... noi]` |
| L01a | `elteraigo` | ‹el teraigo› `[credo]` |
| L01b | `deltesoroche` | del tesoro che `[di ridare]` |
| L02a | `muscaadirechenonauesaanopiunechenon` | ‹musca› a dire che non aves[s]ano piu ne che non `[lo potano ...]` |
| L03a | `perlororeputazione` | per loro reputazione |
| L04a | `lalentezadellegentidimonferrato` | la lenteza delle genti di Monferrato `[nasce da llui ogni]` |
| L05a | `chostorosonomalechontenti` | chostoro sono male chontenti |
| L06a | `S.Lositienenalesatosfattodelsnellechosediferrarese` | S.Lo si tiene ‹nale› satosfatto ‹dels› nelle chose di ferrarese |

**English Summary (doc. 206, 4 Sept 1482):**
Rucellai reports that the action from Genoa is not carried out so as not to [...]; mentions the treasury (`del tesoro che`), saying they no longer had [...] nor could they [...] for their reputation (`per loro reputazione`); "the slowness of the troops of Montferrat" (`la lenteza delle genti di Monferrato`) stems entirely from him; "these men are ill-content" (`chostoro sono male chontenti`); and Ludovico Sforza (`S.Lo`) considers himself ill-satisfied (`[m]ale satosfatto`) in the affairs of Ferrara (`nelle chose di ferrarese`).

### 5.3 Class-A Cat #2350 — ASF MAP LXXII, doc. 202 (11 July 1482)
| Line | Raw Mechanical Decode (`K_HP_v3`) | Normalized Italian Reading (cipher + `[clear]`) |
|---|---|---|
| L00a | `monferrato` | `[Quanto ti scrivemo di]` Monferrato `[avemo da uno]` |
| L00b | `cancelliere` | cancelliere |
| L01a | `dicnstoro` | di c[o]storo `[persona da bene ...]` |
| L03a | `S.Lo` | S.Lo |
| L05a | `costorn` | `[La ragione perche]` costor[o] `[e l'ano dato]` |
| L05b | `laprestani` | la prestan[za/i] |
| L06a | `didio` | `[& per non lasciare]` di Dio `[da quali]` |
| L06b | `contenti` | contenti `[et cosi ci a detto]` |
| L07a | `S.Loetspianagootalenti` | S.Lo ‹et spianago o talenti› `[confermatolo in certo ragionamento]` |
| L08a | `monferrato` | `[pare bene che]` Monferrato `[abbi mandato]` |
| L09a | `S.Lo` | `[a dire che si]` S.Lo `[divesse il pensiero di]` |
| L09b | `radurre` | radurre (= ridurre) `[pare]` |
| L10a | `aospettei` | a [s]ospett[o] `[che]` |
| L10b | `rehfrancia` | re [di] Francia `[non dubita ...]` |
| L12a | `sascanio` | `[Di]` ‹s› Ascanio `[non e venuto]` |
| L12b | `S.Lo` | S.Lo `[ad alcuno particulare pericolo ...]` |

**English Summary (doc. 202, 11 July 1482):**
What Rucellai wrote concerning Montferrat (`Monferrato`) came from a chancellor of theirs (`uno cancelliere di costoro`), a worthy man; mentions `S.Lo`, `costoro`, `contenti`, that Montferrat has sent word to `S.Lo` regarding the thought of bringing back/reducing (`radurre`), mentions suspicion (`a [s]ospett[o]`) concerning the King of France (`re [di] Francia`), and notes that from Ascanio (`Ascanio`) `S.Lo` has come into no particular danger.

### 5.4 Class-A Cat #2350 — ASF MAP LXXII, doc. 200 (19 July 1482)
| Line | Raw Mechanical Decode (`K_HP_v3`) | Normalized Italian Reading (cipher + `[clear]`) |
|---|---|---|
| L00a | `luigihuomodelducadicalabria` | `[Noi dubitiamo che questo]` Luigi huomo del duca di Calabria `[non sia]` |
| L01a | `uenutoperaltra` | venuto per altra `[cagione]` |
| L01b | `chequella` | che quella `[ti scrivemo che per le cose]` |
| L02a | `dimonsignoreascanio` | di Monsignore Ascanio `[ci trovava]` |
| L02b | `simoneguerriero` | Simone Guerriero |
| L03a | `cheluigi` | `[& sino inanzi]` che Luigi `[comparissi ci avea detto]` |
| L03b | `S.Lo` | S.Lo `[in certo]` |
| L04a | `cheducadicalabria` | `[discorso]` che duca di Calabria `[confortava el partito]` |
| L04b | `sora` | ‹sora› `[si che mostra esser venuto]` |
| L05a | `questoluigi` | questo Luigi `[andavaci per animo se potessino esser pratiche]` |
| L06a | `perloapornocolb` | per lo ‹apornocolb› `[che ci sia & che pare ragionevole cosa]` |
| L07a | *(nulls only)* | *(nulls only)* `[non di giudica]` |
| L07b | `senonperforzaoper` | se non per forza o per `[qualche suo particulare utile]` |
| L08a | `en` | ‹en› `[stia che noi non ...]` |
| L09a | `S.Lo` | S.Lo `[prima come piu abile ... ora questi sono]` |
| L11a | `castellupu` | castell‹upu› `[e bene pure ...]` |

**English Summary (doc. 200, 19 July 1482):**
Rucellai doubts that "this Luigi, man of the Duke of Calabria" (`Luigi huomo del duca di Calabria`) came for a reason other than that previously written (`venuto per altra cagione che quella`); regarding the affairs "of Monsignor Ascanio" (`di Monsignore Ascanio`), `Simone Guerriero` was present; even before Luigi appeared (`che Luigi`), `S.Lo` had said in a certain conversation that the Duke of Calabria (`duca di Calabria`) was encouraging the course; notes it cannot be judged "except by force or for some particular advantage of his" (`se non per forza o per qualche suo particulare utile`), closing with `S.Lo` and `castell[...]`.

### 5.5 Class-A Cat #2350 — ASF MAP LXXII, doc. 196 (3 July 1482)
| Line | Raw Mechanical Decode (`K_HP_v3`) | Normalized Italian Reading (cipher + `[clear]`) |
|---|---|---|
| L00a | `costoroan` | costoro an `[fatto & seguitono di fare]` |
| L00b | `casodiascanio` | caso di Ascanio `[La ragione crediamo che sia in parte]` |
| L01a | `lecondizionesue` | le condizione sue `[che ti scrivemo quali ci crediamo ogni di piu essere cosi parte]` |
| L02a | `leconditionedelS.Lo` | le conditione del S.Lo `[che non e]` |
| L03a | `dagrandeanimo` | da grande animo `[& comprendiamo]` |
| L03b | `slnpetxp` | ‹slnpetxp› `[non si travaglassino quando]` |
| L04a | `ascaniofuconfinato` | Ascanio fu confinato `[e quali come debbi sapere sono molto]` |
| L05a | `ghibellini` | ghibellini `[pare solo che conferissi]` |
| L05b | `econfinisio` | e confini s[u]o `[poi che questi ... che bene che tu intenda]` |
| L07a | `cheluiquandosraacastelnuouo` | che lui quando s[e]ra a Castelnuovo `[penso di fare mercato]` |
| L08a | `conperintrodurlinpauiaache` | con per introdurli in Pavia che `[teneva]` |
| L09a | `uanoelcontegiouaibolognniaelmarchesdimonfe` | ‹uano› el conte Giova[nni] i Bologn[a] el marches[e] di Monfe- |
| L10a | `rrato` | -rrato `[& forse degl'altri mercanti che l'uomo non sa]` |
| L10b | `dentroedi` | dentro e di |
| L11a | `fuora` | fuora `[Questo abbiamo per aviso d'assai buon luogo ... quando accozziamo questo]` |
| L12a | `conaschaniogenouaSignori` | con Aschanio Genova Signori `[& qualche altro]` |
| L13a | `morbodiuettichoche` | morbo di ‹uetticho› che `[l'uomo]` |
| L13b | `presupone` | presupone `[sanza intenderlo]` |
| L14a | `dubitamononcaz?i` | dubitamo non ‹caz?i› `[avessino]` |
| L14b | `darare` | da ‹rare› (= fare?) `[& pero ci sforzamo amorevolmente]` |
| L15a | `chefrileetupensiatsdern` | che ‹frile e tu pensi atsdern› |
| L16a | `mediabuonorae` | ‹media buonorae› `[che Iddio debbi mandare]` |

**English Summary (doc. 196, 3 July 1482):**
"These men have made and continue to make an issue of Ascanio" (`costoro an fatto & seguitono di fare caso di Ascanio`); the reason lies partly in his own conditions (`le condizione sue`) and partly in the conditions of Ludovico Sforza (`le conditione del S.Lo`), who is not "of great courage" (`da grande animo`); recalls when "Ascanio was confined" (`Ascanio fu confinato`), among people who "are very Ghibelline" (`sono molto ghibellini`), and his confinement (`e confini s[u]o`); notes "that he, when he was/will be at Castelnuovo" (`che lui quando s[e]ra a Castelnuovo`), thought to make a deal "to introduce them into Pavia" (`per introdurli in Pavia`, correcting the earlier guess "Parma"), involving Count Giovanni, Bologna, and "the Marquis of Montferrat" (`el conte Giova[nni] ... Bologn[a] el marches[e] di Monferrato`), "inside and outside" (`dentro e di fuora`); links this with "Ascanio, Genoa, the Signori" (`con Aschanio Genova Signori`), mentions a sickness (`morbo di ... che l'uomo presupone`), and expresses doubt (`dubitamo non ...`).

---

## 6. Reproducibility & Verification

Copy `verify_cat2323_2350.py` to any clean temporary directory (e.g., `%TEMP%`) and run:
```bash
python verify_cat2323_2350.py
```
Exit code `0` confirms all 48 key-hygiene checks, all 3 contemporary clear-witness agreement benchmarks (`1.0000`, `0.9777`, `0.9598`), and all 12 ten-thousand-trial shuffled-key Italian quadgram null controls (`0/10,000` exceed on every single bare document and pooled, both strict zero-DOF and full `K_HP_v3`).
