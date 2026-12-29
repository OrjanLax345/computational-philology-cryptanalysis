# Technical & Paleographic Report — Marshal de Matignon to King Henry III (`BnF Français 15567, f. 54r–v`, 29 January 1584)

## 1. Executive Summary & Archival Classification

- **Manuscript:** `BnF, Département des Manuscrits, Français 15567, f. 54r–v` (old foliation `64` struck through; Gallica `ark:/12148/btv1b90639282`, native IIIF views `f60` [right leaf = `f. 54r`] and `f61` [left leaf = `f. 54v`]).
- **Sender & Recipient:** **Marshal Jacques II de Goyon, seigneur de Matignon** (autograph subscription and signature on `f. 54v`: *Vostre treshumble et tresobeissant / subiect et seruiteur / Matignon*) to **King Henry III** (*Sire, Vostre Majeste...*).
- **Exact Date (6× bare-ink verified):** **`A Bourdeaux ce xxixe Januier 1584`** (**29 January 1584**), corroborated stroke-for-stroke by Matignon's companion letter to Catherine de' Medici on the facing leaf (`f. 55r`, view `f61` right, old foliation `68`, closing `A Bourx ce xxixe Januier 1584` with a clear dot over `i` in `xxixe`), and by Matignon's internal acknowledgment on `f. 54v` clear L09 of royal letters dated `xxje du p[rese]nt` (21 January) and `xxe` (20 January).
- **Physical Extent & Structure:** `f. 54` is a single leaf (`f. 54r–v`, with no external chancery endorsement on this leaf; any original conjugate address leaf is not bound adjacent to it).
  - `f. 54r`: **7 clear opening lines** (`C01`–`C07`, ending inline with **3 opening nulls** tracked as `54r L00`), **19 body cipher lines** (`54r L01`–`L19`), **1 all-null page-bottom filler line** (`54r L20`, 26 nulls), and a lighter-ink marginal note `mar mar sa` below L20.
  - `f. 54v`: **5 body cipher lines** (`54v L01`–`L05`, continuing seamlessly from `f. 54r L19` across the all-null filler line `L20`), **3 inline closing nulls** at the start of `54v L06`, **5 clear continuation lines** (`C08`–`C12`), **3 clear valediction/date lines** (`C13`–`C15`), crowned circular `BIBLIOTHEQUE ROYALE` stamp, and **2 autograph subscription/signature lines** (`C16`–`C17`).
- **Status:** **Read** across all **24 body cipher lines** (`f. 54r` L01–L19 + `f. 54v` L01–L05) plus all **3 null-only boundary lines/segments** (`54r` L00, `54r` L20, `54v` L06) — **`1,064` bare-ink positions** total (`1,025` active cipher/code tokens + `1` clerk-cancelled sign `dc_del` + `38` null tokens; `0` blots). Raw unedited mechanical output is kept strictly separate from the cleaned 16th-century French reading and English translation.
- **Prior Cryptanalytic Work Credited:**
  - **Satoshi Tomokiyo**, *"French Ciphers during the Reigns of Charles IX and Henry III"* (Cryptiana, `https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1`, table `henryiii_Matignon1.png`), first reconstructed `Matignon's Cipher-1` from `BnF fr. 15567 ff. 24` and `54` and noted that the final line of `f. 54r` consists entirely of nulls, without printing a transcription or reading of `f. 54r–v`.
  - **Brice Dudout** (`targets/matignon1584c1/siblings/`), ran a pre-registered partial test (`E1`, 17 Nov 2026) on `f. 54r` ll. 3–12 (`432` signs) with frozen `key_D.tsv` (`0.743` sense-run score, strict reading `44/83 = 53.0%`, leaving `f. 54r` ll. 1–2, 13–20 and all of `f. 54v` untranscribed).
  - **Viktor Kvant** (`targets/matignon1584c1/contributor_tydverk/`) and the unified **`targets/matignon1584c1/johansson/key.tsv`** (29 Dec 2026, incorporating `#4911`/`#4912` maintainer review refinements `4d=pour`, `par2=par`, `QUI2=qui`).
  - **Maintainer review on `#5191`** (29 Dec 2026): identified the crossed double-foot `4` (`4z = z` on `54r` L12:30 & L13:10), the omega `w = l` in `mal` (`54v` L02:5), the missed `f = r` in `monferrant` (`54v` L03:23), and the clerk's diagonal cancellation slash through `dc` (`dc_del`, `54v` L03:35).
- **Headline Mechanical Counts (programmatically verified from `key.tsv` and `tokens.tsv`):**
  - **Active key table (`key.tsv`):** **`83` active entries = `68` attested `>= 2×` + `15` singletons (`1×`)**, **`0` zero-occurrence entries** (`53` letters/digraphs + `10` nomenclator codes + `18` verified nulls + `1` unresolved singleton nomenclator code `OV2` + `1` clerk-cancelled mark `dc_del`).
  - **Provenance split (`83` active):** `4` `cat2840_confirmed_f54r`, `1` `clerk_cancellation_f54v`, `1` `confirmed_3mss`, `3` `confirmed_johansson_key`, `18` `confirmed_null_f54r`, `3` `f24r_cat2840_confirmed_f54r`, `1` `f24r_confirmed_f54r`, `2` `newly_resolved_f54r`, `43` `tomokiyo_confirmed`, `2` `tomokiyo_reclassified`, `1` `tomokiyo_refined_ff`, `2` `tomokiyo_refined_ll`, `1` `tomokiyo_refined_ss`, `1` `unresolved_singleton_f54r`.
  - **Strict unmodified received whole words:** **`244 / 255` (`95.7%`)** exact unmodified received whole words (`1137` raw non-space decoded characters; **`1` unresolved nomenclator code** `OV2` after `Mr de` on `f. 54r` L18), conservatively excluding `8` bare-ink clerk-slip words (`tes`, `descuuers`, `sante`, `cestillon`, `uu`, `posse`, `soydat`, `etre`), `1` standard scribal abbreviation (`lre`), `1` nomenclator article overlap (`le` in `au le roy`), and `1` unresolved nomenclator code (`[?]`).

---

## 2. Key Refinements & Cross-Document Findings (Fully Aligned with `targets/matignon1584c1/johansson/key.tsv`)

Using the exact ASCII shape-based token set of `targets/matignon1584c1/johansson/key.tsv`, `f. 54r–v` independently confirms every `#4911`/`#4912` review refinement and yields four cross-document / paleographic resolutions:

1. **Independent Out-of-Sample Confirmation of All Three `#4911`/`#4912` Key Refinements:**
   - **`4d` (`double-barred Jupiter 4`) = `pour` (`2/2`):** `f. 54r` L03 `pour sasseurer` and L15 `pour faire`.
   - **`par2` (`tall integral + o loop`) = `par` (`1/1`):** `f. 54r` L02 `est enuoye par le roy de nauarre`.
   - **`QUI2` (`small loop with long diagonal upper-left stroke`) = `qui` (`5/5`):** `f. 54r` L12 `quilz ne bousgent`, L13 `et quilz lauertisent`, L18 `segur qui est`, L19 `en main qui ne se peult`, and `f. 54v` L04 `par qui il luy mandoit`.
2. **Newly Attested Second `z` Homophone `4z` (`2/2 = z` on `f. 54r`, Crossed Double-Foot `4`):**
   - High-magnification (10×) side-by-side inspection of `f. 54r` L12 pos 30 (`de peur quilz ne soient`) and `f. 54r` L13 pos 10 (`et quilz lauertisent`) confirms both positions show the **exact same sign** (`4z`): a `4`-shaped vertical stem with a distinct **horizontal base foot** and a **cupped/hooked horizontal crossbar with a slight downward right tick**.
   - Every one of the `15` remaining `4` (`g`) signs on `f. 54r–v` was re-inspected at 5×–10× and shows an unfooted, pointed bottom stem (`15/15 = g`, `0` exceptions).
   - Cross-check across `targets/matignon1584c1/` (`f. 24r`, `ff. 151r–152r`, and companion `BnF fr. 3255, f. 85r`) confirms `4z` does not appear in those three leaves (where `g3` alone carries `z`), making `f. 54r` the first attestation of this second `z` homophone alongside `g3` (`5/5` on `f. 54r–v`).
3. **Cross-Document Confirmation of `o_h` = `h` (`8/8` across 3 manuscripts, retroactively resolving `#2840`'s `o_slip`):**
   - In `#2840` (`BnF fr. 15568 f. 151v` L09 pos 32), a crisp small unstroked closed oval (recorded as unresolved `o_slip` in `targets/matignon1584c1/johansson/key.tsv`) appeared once where `h` was expected (`c[o_h]eual` = *cheval*).
   - On `f. 54r` L06 pos 3, the **identical** small unstroked oval appears in `brant[o_h]ome` (spelled `branthome` with `pl`=`h` two lines earlier on L04), and on `BnF fr. 3255, f. 85r` the exact same sign appears **6/6 times** (`chose` ×2, `lasche`, `atouche`, `recherche` ×2), all six independently confirmed as `h` by the 1584 interlinear glosses (**8/8 = `h` across 3 independent manuscripts**, `0` counterexamples; unified under canonical label `o_h`, `confirmed`).
4. **Additional Letter, Digraph & Revision Confirmations (`QUE`, `ft`, `4o`, `xk`, `xl`, `6`/`6b`, `A`, `w3`, `NAV`, `gu`/`ff`, `dc_del`):**
   - **`QUE` (`11/11 = que`) vs. `QUI` (`3/3 = qui`):** 10× inspection of `f. 54r` L01 pos 27 beside all `QUE` and `QUI` controls confirms twin-looped curly `QUE` (`hh 5 QUE w` = `lequel`, directly corroborated by the 1584 gloss `leql`), rather than vertical curled-`3` `QUI`.
   - **`w = l` (`27/27`) vs. `a = y` (`8/9` + `1` slip):** 8× inspection of `f. 54v` L02 pos 5 beside `w` in `peult`, `quele`, `ledit`, and `gentilhome` confirms twin-arched omega `w` (`8 dc w` = `mal`), whereas `f. 54v` L03 pos 12 (`soydat`) remains a single-loop cursive `a` (`y`) slip matching `a` in `enuoyoit` (`L03:31`) and `luy` (`L04:7`).
   - **`f = r` (`58/58`) in `monferrant` (`54v` L03:23):** 6× inspection confirms a crisp crossed cursive `f` between `inf` (`L03:22`) and `dc` (`L03:24`), giving `monferrant` (contrasting with single-`r` `monferant` on `54r` L14:1–9).
   - **Clerk cancellation `dc_del` (`54v` L03:35):** 8×–10× inspection beside uncancelled `dc` controls on `f. 54v` confirms a bold top-right to bottom-left diagonal slash striking out `dc` (`a`) immediately before `4h X ROY NAV` (`au le roy de nauarre`); recorded explicitly as `dc_del` (`category = cancelled`, `value = [CANCELLED]`, emitting zero characters).
   - **`ft` = `f` (`3/3`):** `f. 54r` L15 `pour faire`, L17 `infailiblement` (glossed `infail`), and L19 `fort empesche`.
   - **`4o` (Tomokiyo col `f`, row 4) = `ff` (`1×` on `f. 54r`; `2/2` across 2 manuscripts):** `f. 54r` L10 `difficille`, jointly attested with `BnF fr. 3255, f. 85r` L03 `affin` (glossed `affyn`).
   - **`xk` = `x` (`4/4`) & `xl` (`B`-loop) = `x` (`2/2`):** `xk` encodes `x` in `preaulx` (L05, L08), `perigueulx` (L05), and the Roman numeral **`X`** in `w E xk X ^E 8 4h f oo` = `le xue [XVe] mars` (15 March, with superscript `E`); `xl` encodes `x` in `executer` on both `f. 54r` L06 and `f. 54v` L05.
   - **`6` (`m`, `6/6`) vs. `6b` (`p`, `14/14`)**, **`A` = `e` (`12/13` on `f. 54r–v`; `21/22` across 3 manuscripts)**, **`w3` = `par` (`5/5`)**, **`NAV` = `de nauarre` (`3/3`)**, **`e2` = `e` (`1×`)**, **`gu` = `u` (`3×`)**, **`ff` = `u` (`2×`)**, and **18 verified null symbols (`38` null tokens)** anchored on the 26-token all-null line `54r` L20.
5. **One Honest Unresolved Singleton (`OV2`):**
   - **`OV2` (`f. 54r` L18 pos 12):** An oval with two crisp parallel horizontal bars immediately after `MR dia E` (`Mr de [CODE]`) and before `Buzanual est retourne uers Segur`. Kept strictly unresolved `[?]` in `key.tsv` and raw decode (a senior nobleman whom Navarre intended to visit before or upon leaving Montauban — left unguessed without external key attestation).

---

## 3. Complete Line-by-Line Cipher Transcription & Raw Unedited Decode (`f. 54r–v`)

| Folio | Line | Toks | Verbatim Bare-Ink Tokens | Raw Unedited Mechanical Decode |
|---|---:|---:|---|---|
| `54r` | `L00` | 3 | `hh_null xx_null v_null` | `[ALL NULLS]` |
| `54r` | `L01` | 41 | `v_curl C s_null ox_null car 6b f 7 3d Om w3 X sl 4 4 E 3d W y w pl sat lam E hh 5 QUE w dc dia E hh 4h f 4 E 3d N QU2 7 5` | `aprinsparunggentilhomelequeladelargentqueie` |
| `54r` | `L02` | 46 | `hh 3 a 9 4h 7 lp 5 8 4h X E inf W 7 N 7 w E Om N 5 3d X sat a E par2 ROY NAV dc 3 E c gam hh 5 W f E oo T E g f E` | `luybaillemauertitilestenuoyeparle royde nauarreauecqletresdecre` |
| `54r` | `L03` | 44 | `4h 3d c A QUE 7 dc y X 5 w2 A oo 4h w2 c sat sl W 5 dia E hh 4h f sp g pl E Y sat X c 4h w2 hh W 4d oo 4h sh E X f` | `ancequeiaiueuesaucontedelarochefoucaultpoursasseur` |
| `54r` | `L04` | 48 | `5 inf dia E hh X a E W 3 5 f oo hh 5 oo oo 7 E X f Om dia E tri f 4h 3d W pl sat lam E hh 4h 8 sat f a E E N 6b f E 4h X hh` | `erdeluyetuerslessieursdebranthomelamoryeetpreaul` |
| `54r` | `L05` | 45 | `xk E W dia X 9 sat w2 f dia E W w car E 3d N inf E 6b f 7 3d oo E T E ls E f 7 4 w2 E X hh xk hh 4h QUE hh E tri inf dc` | `xetdubourdetlaentreprinsedeperigueulxlaquelebra` |
| `54r` | `L06` | 45 | `3d N o_h sat lam E dc 8 7 oo E 5 3d 4h w2 dc sl N E N 6 4h 3d dia E 5 oo N f E Y 4h c 7 rho E dc E xl 5 c X W E inf` | `nthomeamiseenauantetmandeestrefacilleaexecuter` |
| `54r` | `L07` | 44 | `6 E oo 8 5 Om QUE oo 7 hh E Om N 9 E oo sat 7 3d 4 dia E W f E 3d N 5 c sat 8 6b 4h 4 3d 7 E oo dia E ls 7 E dia` | `mesmesquesilestbesoingdetrentecompagniesdepied` |
| `54r` | `L08` | 44 | `7 w hh 5 oo Y E f 4h 7 3d c sat sl N y 3d E sl W w E 3 E f w3 hh 4h 8 sat f y E E W 6b f E 4h X hh xk dc X` | `illesferaincontinentleuerparlamorieetpreaulxau` |
| `54r` | `L09` | 41 | `gam w2 E hh g3 E Om W 8 4h 3d T E dia 5 Om A N E 3d iT inf 6b f E Om W g3 gam X 4h 3d dia hh sat 3d N E oo 4h dia` | `quelzestmandedesetenirprestzquandlontesad` |
| `54r` | `L10` | 43 | `w2 E f W 7 f 4h QUE Om 7 w 5 3d W f E ls inf 7 Om E oo A W f sat ff 5 dia 7 4o y c iT lp E QU2 w X 3d 4 T E` | `uertiraquesilentreprisesetrouedifficillequelungde` |
| `54r` | `L11` | 40 | `Om N inf sat a oo 4h 7 lp E W inf sat gu E inf ROY NAV 8 4h 7 oo dc X c sat 3d N f 4h 7 inf E QUE Om 7 E lp E 5` | `stroysailletrouerle royde nauarremaisaucontrairequesiellee` |
| `54r` | `L12` | 42 | `oo W Y dc c 7 lp E QUI2 hh g3 3d E 9 sat X oo 4 E 3d W dia E 6b E w2 f QUI w 4z sl E Om sat 7 E 3d W dia E oo c` | `stfacillequilznebousgentdepeurquilznesoientdesc` |
| `54r` | `L13` | 44 | `w2 X E f oo 5 N QUI2 w 4z hh 4h X E f N iT oo E 3d W oo 5 w2 hh E 8 E 3d W 7 hh 4h E oo c f 7 N 4h X sh 7 dc` | `uuersetquilzlauertisentseulementilaescritaussia` |
| `54r` | `L14` | 44 | `8 sat 3d Y E f 4h sl W w inf E 6b f 5 sl dia f E w E 4 sat gu E inf 3d E 8 A sl W dia E tri f 4h 4 A f 4h c oo 4h` | `monferantlreprendrelegouernementdebrageracsa` |
| `54r` | `L15` | 39 | `sl N E Y sat a A N c A oo W iT lp sat 3d dc w 4h c sat w2 oo N X inf E 4d ft 4h 7 f E N inf sp gu A f` | `ntefoyetcestillonalacousturepourfairetrouer` |
| `54r` | `L16` | 44 | `QUE hh e2 oo E 4 w 7 Om E oo w E xk X E 8 4h f oo car 6 sat 3d N 4h w2 9 4h 3d sat X 7 hh oo E dia sat iT tri W W f sat` | `quelesegliseslexuemarsamontaubanouilsedoibttro` |
| `54r` | `L17` | 44 | `ff E f E W QUE dc X 6b 4h f dc X car 3d N 3 X 4h X w3 N 7 f dia E hh 4h 7 3d ft 4h iT w 7 9 hh E 8 A 3d W 7 hh` | `ueretqueauparauantuuaupartirdelainfailiblementil` |
| `54r` | `L18` | 44 | `7 f 4h X E sat 7 f MR dia E OV2 tri X g3 dc 3d X 4h w E oo W f E W sat X f sl E 3 E inf oo oo E 4 X f QUI2 E oo W` | `iraueoirMrde[?]buzanualestretourneuerssegurquiest` |
| `54r` | `L19` | 43 | `ft sp f N E 8 6b E oo c pl E dia E c E QUI hh 4h E 3d 6 4h 7 3d QUI2 3d E oo A ls E X w W 8 sat 3d N E f E sl` | `fortempeschedecequilaenmainquinesepeultmonteren` |
| `54r` | `L20` | 26 | `hh_null arr s_null ox_null xx_null sec_null z_null q_null C Ao int_a_null ox_null co_null M o_bar_null v_curl C ox_null Ao pl_o_pl bar_ooo sec_null s_null ox_null M C` | `[ALL NULLS]` |
| `54v` | `L01` | 40 | `W sp X N QUE c E 3d W 6 7 w E oo c X oo w dc c sp 3d W E sh A T E 4 X 7 g pl E w E 6b sat sh 5` | `toutquecentmilescuslacontessedeguicheleposse` |
| `54v` | `L02` | 45 | `4h X 8 dc w N dc 3d W QUE w E 6b E w2 w N w E dia 7 W 4 E sl W 7 w pl sat lam E 8 dc dia 7 W 4h X sat 7 f f E 3d` | `aumaltantquelepeultleditgentilhomemaditauoirren` |
| `54v` | `L03` | 39 | `c sat 3d W f E X 3d 4 oo sat a dia 4h N QUE 6 sp 3d Y E inf f dc 3d W E sl X sat a sp iT W dc_del 4h X ROY NAV` | `contreungsoydatquemonferrantenuoyoitaule royde nauarre` |
| `54v` | `L04` | 46 | `w3 QUI2 7 hh w 3 a 8 4h 3d dia sat 7 N 4h X sat 7 f X 3d E E 3d W inf E 6b f 7 3d oo E E sl 8 4h 7 3d QUI hh E oo 6b E f` | `parquiilluymandoitauoiruneentreprinseenmainquilesper` |
| `54v` | `L05` | 37 | `sat 7 W E W inf E Y 4h c iT lp E dc 5 xl A c X W E f 7 4h w2 E f W iT g3 w3 N sp X W xx_null arr` | `oitetrefacilleaexecuteriauertizpartout` |
| `54v` | `L06` | 3 | `sec_null bar_ooo hh_null` | `[ALL NULLS]` |

### Raw Unedited Word-Segmented Stream (Zero Repairs — 255 Words)

```text
aprins par ung gentilhome lequel a de largent que ie luy baille mauertit il est enuoye par le roy de nauarre auecq letres de creance que iai ueues au conte de la rochefoucault pour sasseurer de luy et uers les sieurs de branthome la morye et preaulx et du bourdet la entreprinse de perigueulx laquele branthome a mise en auant et mande estre facille a executer mesmes que sil est besoing de trente compagnies de pied il les fera incontinent leuer par la morie et preaulx auquelz est mande de se tenir prestz quand lon tes aduertira que si lentreprise se troue difficille que lung des troys aille trouer le roy de nauarre mais au contraire que si elle est facille quilz ne bousgent de peur quilz ne soient descuuers et quilz lauertisent seulement il a escrit aussi a monferant lre prendre le gouernement de bragerac sante foy et cestillon a la cousture pour faire trouer que les eglises le xue mars a montauban ou il se doibt trouer et que auparauant uu au partir de la infailiblement il ira ueoir Mr de [?] buzanual est retourne uers segur qui est fort empesche de ce quil a en main qui ne se peult monter en tout que cent mil escus la contesse de guiche le posse au mal tant quele peult ledit gentilhome ma dit auoir rencontre ung soydat que monferrant enuoyoit au le roy de nauarre par qui il luy mandoit auoir une entreprinse en main quil esperoit etre facille a executer iauertiz partout
```

### Bare-Ink Clerk-Slip, Abbreviation, Overlap & Unresolved Audit (11 Excluded Words)

| Word # (0-based) | Raw Word | Location | Category | Bare-Ink Observation & Editorial Note |
|---:|---|---|---|---|
| 95 | `tes` | `54r L09 pos 37` | `clerk_slip` | Bare-ink `N` (`t`) for `hh` (`l`) in *quand lon [les] aduertira* |
| 129 | `descuuers` | `54r L12–13` | `clerk_slip` | Bare-ink `w2 X` (`uu`) for `sat X` (`ou`) at `54r:13:1` in *desc[o]uers* (*descouvers*; same `uu`-for-`ou` slip as L17 `uu`) |
| 140 | `lre` | `54r L14 pos 10–12` | `abbreviation` | Standard 16th-c. scribal abbreviation `lre` = *lettre* (same hand writes `lre` in clear `f. 54v` C08 and `lres` in `#2840` `f. 151v` L26) |
| 146 | `sante` | `54r L14–15` | `clerk_slip` | Omitted `i` in *Sa[i]nte[-Foy]* |
| 149 | `cestillon` | `54r L15 pos 10` | `clerk_slip` | Bare-ink `A` (`e`) for `a` in *C[a]stillon* |
| 172 | `uu` | `54r L17 pos 17` | `clerk_slip` | Bare-ink `3` (`u`) for `sat` (`o`) in *auparauant [ou] au partir*; 1584 gloss confirms bare ink literally as `u u` |
| 183 | `[?]` | `54r L18 pos 12` | `unresolved_code` | Singleton double-barred oval `OV2` after `Mr de` (`Mr de [CODE]`) |
| 215 | `posse` | `54v L01` | `clerk_slip` | Omitted `u` in *pousse* (*la contesse de guiche le po[u]sse au mal*) |
| 228 | `soydat` | `54v L03 pos 12` | `clerk_slip` | Bare-ink cursive `a` (`y`) for `w` (`l`) in *ung so[l]dat* (re-verified at 8× against `a` in `enuoyoit` and `luy`) |
| 233 | `le` | `54v L03 pos 38` | `article_overlap` | Nomenclator article overlap from `au` + `ROY` (`le roy`) |
| 249 | `etre` | `54v L05` | `clerk_slip` | Omitted `s` in *e[s]tre* (contrast `54r` L06 `estre` and `est` ×6 in the cipher stream) |

*(Note on `54r` L15 `a la cousture`: `cousture` is a valid attested 16th-century French word and a Périgord toponym [La Couture, Montferrand-du-Périgord]; it is counted as an exact unmodified received word while noting the alternative possibility of a clerk slip `inf`-for-`m` for `a la coustume`, "as usual".)*

---

## 4. Cleaned 16th-Century French Reading & English Translation

### Cleaned 16th-Century French Reading

[Ouverture en clair, f. 54r :] Sire, Vostre Majeste est si amplement informee des affaires de deca, tant par ce que Monsieur de Bellieure luy en a mande estant pres du Roy de Navarre que ce que luy ay escript maintenant de ce qu'il y a recongneu, que je n'y pourrois rien adjouster, fors la peyne et continuel travail en quoy les habitans de Bordeulx sont pour la grande garde qu'ilz sont contraintz de faire pour se garentir des surprinses que l'on brasse contre eulx. Ne voulant faillir a advertir Vostre Majeste de ce qui se faict presentement,

[Chiffre, f. 54r L01–L19 et f. 54v L01–L05 :] [j'ay] aprins par ung gentilhome — lequel a de l'argent que je luy baille — [qui] m'avertit [qu']il est envoye par le Roy de Navarre avecq letres de creance, que j'ai veues, au conte de La Rochefoucault pour s'asseurer de luy, et vers les sieurs de Branthome, La Morye et Preaulx et du Bourdet [pour] la entreprinse de Perigueulx, laquele Branthome a mise en avant et mande estre facille a executer, mesmes que s'il est besoing de trente compagnies de pied, il les fera incontinent lever par La Morie et Preaulx, auquelz est mande de se tenir prestz quand l'on [les] advertira : que si l'entreprise se trouve difficille, que l'ung des troys aille trouver le Roy de Navarre ; mais au contraire que si elle est facille, qu'ilz ne bousgent de peur qu'ilz ne soient desc[o]uvers, et qu'ilz l'avertisent seulement. Il a escrit aussi a Monferant l[ett]re [de] prendre le gouernement de Bragerac, Sa[i]nte-Foy et C[a]stillon a La Cousture [? ou : a la coustume], pour faire trouver que les eglises [se trouvent] le XVe mars a Montauban, ou il se doibt trouver, et que auparavant [ou] au partir de la infailiblement il ira veoir Mr de [CODE]. Buzanval est retourne vers Segur, qui est fort empesche de ce qu'il a en main qui ne se peult monter en tout que cent mil escus. La contesse de Guiche le po[u]sse au mal tant qu'elle peult. Ledit gentilhome m'a dit avoir rencontre ung so[l]dat que Monferrant envoyoit au Roy de Navarre, par qui il luy mandoit avoir une entreprinse en main qu'il esperoit e[s]tre facille a executer. J'avertiz partout.

[Suite et cloture en clair, f. 54v :] Je viens de recevoir la lettre qu'il a pleu a Vostre Majeste me faire du XXIe du present, que aussy celle du XXe concernant le mandement de quelques compagnies de Vostre gendarmerie ; et suivant ce qu'il plaist a Vostre Majeste me commander par icelles, je n'obmetray rien de ce qui sera pour Vostre service. Sire, je supplie le Createur vous donner en tres parfaicte sante, tres bonne, tres longue et tres heureuse vie. A Bourdeaux ce XXIXe janvier 1584. Vostre treshumble et tresobeissant subiect et serviteur, Matignon.

### English Translation

[Clear opening, f. 54r:] Sire, Your Majesty is so fully informed of affairs down here — both by what Monsieur de Bellièvre has written to you while staying with the King of Navarre and by what I have now written to you of what he observed there — that I could add nothing to it, save the hardship and ceaseless labor endured by the inhabitants of Bordeaux because of the heavy guard they are obliged to keep in order to protect themselves against the surprise attacks being plotted against them. Wishing not to fail to inform Your Majesty of what is presently taking place,

[Cipher, f. 54r L01–L19 and f. 54v L01–L05:] I have learned through a gentleman — who receives money that I give him — who warns me that he is being sent by the King of Navarre with letters of credence, which I have seen, to the Count of La Rochefoucauld to secure his allegiance, and to the Sieurs de Brantôme, La Morye, Préaulx, and du Bourdet concerning the enterprise against Périgueux, which Brantôme has proposed and reports to be easy to carry out; even declaring that if thirty foot companies are needed, he will raise them immediately through La Morye and Préaulx, who are instructed to hold themselves ready for when they are notified: that if the enterprise turns out to be difficult, one of the three should go find the King of Navarre; whereas on the contrary, if it is easy, they are not to stir for fear of being discovered, and should merely notify him. He has also written a letter to Montferrand [ordering him] to take over the government of Bergerac, Sainte-Foy, and Castillon at La Cousture [or: as usual, if a slip for coustume], in order to arrange for the [Reformed] churches [to assemble] on 15 March at Montauban, where he is to be present, and that beforehand or upon leaving there he will infallibly go to see Monsieur de [unresolved code]. Buzanval has returned to Ségur, who is greatly troubled because what he has in hand cannot amount in all to more than one hundred thousand écus. The Comtesse de Guiche [Diane d'Andoins, 'la belle Corisande'] pushes him toward mischief as much as she can. The said gentleman told me he met a soldier whom Montferrand was sending to the King of Navarre, by whom he was sending word that he had an enterprise in hand which he hoped would be easy to carry out. I am sending warnings everywhere.

[Clear continuation and closing, f. 54v:] I have just received the letter Your Majesty was pleased to send me dated the 21st of this month, as well as that of the 20th concerning the summons of several companies of your gendarmerie; and in accordance with what Your Majesty is pleased to command me therein, I shall omit nothing that may serve Your Majesty's service. Sire, I beseech the Creator to grant you, in most perfect health, a very good, very long, and very happy life. At Bordeaux, this 29th of January 1584. Your most humble and most obedient subject and servant, Matignon.

---

## 5. Clear-Text Diplomatic Transcription (`f. 54r` & `f. 54v`), 1584 Interlinear Glosses & 6× Date Verification

### Diplomatic 6× Bare-Ink Clear Text (`f. 54r` C01–C07 & `f. 54v` C08–C17)

- **Folio number (`f. 54r`, top right):** `54` beside struck-through `64`.

| Line | Face | Diplomatic 6× Bare-Ink Transcription |
|---|---|---|
| `C01` | `f. 54r` | `Sire / v[ost]re ma[jes]te est si amplement Informee des aff[air]es de deca, Tant par ce q[ue]` |
| `C02` | `f. 54r` | `monsieur de Bellieure luy en a mande estant pres du roy de na[uar]re / que ce` |
| `C03` | `f. 54r` | `que luy ay escript maintenant de ce quil y a recongneu, que Je ny` |
| `C04` | `f. 54r` | `pourrois rien adiouster fors la peyne & continuel trauail enquoy les` |
| `C05` | `f. 54r` | `habitans de Bordeulx sont po[ur] la grande garde quilz sont contraintz de` |
| `C06` | `f. 54r` | `faire pour se garentir des surprinses que lon brasse contre eulx` |
| `C07` | `f. 54r` | `Ne voulant faillir a aduertir v[ost]re ma[jes]te de ce [qui] sfaict p[rese]ntement [3 opening nulls]` |
| `C08` | `f. 54v` | `[3 closing nulls] Je viens de receuoir la l[ett]re q[u']il a pleu a v[ost]re ma[jes]te me faire du` |
| `C09` | `f. 54v` | `xxje du p[rese]nt / que aussy celle du xxe [con]cernant le mandem[en]t de quelques` |
| `C10` | `f. 54v` | `[con]pagnies de v[ost]re gendarmerie / Et suiuant ce q[u']il plaist a v[ost]re ma[jes]te` |
| `C11` | `f. 54v` | `me [con]mander par Icelles Je nobmetray rien de ce qui sera po[ur] v[ost]re` |
| `C12` | `f. 54v` | `seruice /` |
| `C13` | `f. 54v` | `Sire Je supplie le Createur vous donner en tres p[ar]faicte sante` |
| `C14` | `f. 54v` | `tres bonne tres longue & tres heureuse vie A Bourdeaux ce xxixe` |
| `C15` | `f. 54v` | `Januier 1584` |
| `C16` | `f. 54v` | `Vostre treshumble et tresobeissant [autograph]` |
| `C17` | `f. 54v` | `subiect et seruiteur / Matignon [autograph]` |

### Explicit Inventory of Contemporary 1584 Interlinear Glosses

- **`f. 54r` L01:** `a p r i n s` (over `car 6b f 7 3d Om`), `p[ar] u g e n t i l h o m m e` (over `w3 X sl 4 4 E 3d W y w pl sat lam E`), `l e q l` (over `hh 5 QUE w`), `a d e l a r g e n t` (over `dc dia E hh 4h f 4 E 3d N`), `q[ue] i e` (over `QU2 7 5`), with thin lighter-ink vertical word dividers `|` inserted between groups.
- **`f. 54r` L02:** `l u y` (over `hh 3 a`), `b a i l l` (over `9 4h 7 lp 5`), `m a u e r t i t i l` (over `8 4h X E inf W 7 N 7 w`), and faint `e s t e n u o y e` (over `E Om N 5 3d X sat a E`).
- **`f. 54r` L09:** `q u a n d` (tall looped `q` over `gam X 4h 3d dia`) and `l o n` (over `hh sat 3d`).
- **`f. 54r` L16:** `p u n t a u b a n` / `m o n t a u b a n` (over `6 sat 3d N 4h w2 9 4h 3d`) and `o u i l` (over `sat X 7 hh`).
- **`f. 54r` L17:** `q a u p a r a` (over `QUE dc X 6b 4h f dc X car`), `u u a u p a r t` (over `3 X 4h X w3 N 7`, confirming the clerk's bare-ink `3 X` = `uu` slip verbatim), `d e l a` (over `dia E hh 4h`), and `i n f a i l` (over `7 3d ft 4h iT w`, confirming `ft` = `f`).
- **`f. 54r` L18:** `a n` (over `dc 3d` in `buzanual`), plus thin vertical word dividers `|` framing `est | retourne | uers | segur`.
- **`f. 54r` bottom margin (below all-null line L20):** `mar mar sa` [or `mur mar sa`], written in the lighter gloss hand.
- **Extent of glossing:** 18 of the 24 body cipher lines (75.0%) (`f. 54r` L03–L08, L10–L15, L19, and all 5 body cipher lines of `f. 54v` L01–L05) carry **zero** interlinear glosses.

### 6× Bare-Ink Date & Companion-Leaf Verification

- `f. 54v` C14–C15 closing date: **`A Bourdeaux ce xxixe / Januier 1584`** (`x` `x` `i` `x` + superscript `e` = **29 January 1584**), compared side by side at 6× against the facing companion dispatch from Matignon to Catherine de' Medici on `f. 55r` (view `f61` right, old foliation `68`), written by the same secretary and dated **`A Bourx ce xxixe Januier 1584`** (with an explicit dot over the `i` in `xxixe`), and against `f. 54v` C09 internal royal-letter dates **`xxje du p[rese]nt`** (21 January) and **`xxe`** (20 January).

---

## 6. Verified Historical & Archival Notes

- **Archival source:** Bibliothèque nationale de France, Département des Manuscrits, **Français 15567** (*Recueil de lettres... XXVIII Règne de Henri III, janvier–mars 1584*, Gallica `ark:/12148/btv1b90639282`), `f. 54r–v` (views `f60`–`f61`). Note that the left leaf of view `f60` (`f. 53v`, a separate intelligence bulletin) independently mentions *"une assemblée des Eglises a Montauban sans la permission du Roy"*, directly matching `f. 54r` L16 (*"les eglises le XVe mars a Montauban"*).
- **Historical context corroborated by internal text (January 1584):**
  - **Planned Périgueux enterprise:** Pierre de Bourdeille, seigneur de **Brantôme**, alongside **La Morye**, **Préaulx**, and **du Bourdet**, linked to the Count of **La Rochefoucauld** and **Guy de Montferrand** (baron de Langoiran, active in the Dordogne valley around **Bergerac**, **Sainte-Foy-la-Grande**, and **Castillon**).
  - **Buzanval & Ségur mission:** **Paul Choart de Buzanval** and **Jacques de Ségur-Pardaillan** were Henry of Navarre's envoys in England and Protestant Germany in 1583–1584 negotiating subsidies (here capped at **100,000 écus**).
  - **Diane d'Andoins, comtesse de Guiche** (*"la belle Corisande"*): Henry of Navarre's confidante and mistress, explicitly noted on `f. 54v` L01–L02 (*"la contesse de Guiche le po[u]sse au mal tant qu'elle peult"*).
  - **No unverified identifications:** The singleton nomenclator code `OV2` in `Mr de [?]` (`f. 54r` L18) is intentionally left unresolved.
