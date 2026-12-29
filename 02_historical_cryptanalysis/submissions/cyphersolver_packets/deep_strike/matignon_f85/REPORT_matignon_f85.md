# Bare-Ink Edition, 1584 Interlinear Gloss Audit & Unified Key Verification: `BnF fr. 3255, f. 85r-v` (Matignon's Cipher-1)

## 1. Upfront Archival Disclosure & Scope

- **Manuscript:** Bibliotheque nationale de France (BnF), Departement des manuscrits, **Francais 3255, f. 85r-v** (`ark:/12148/btv1b9059888k`: Gallica IIIF view `f88` right leaf = `f. 85r`, `2863x1950` grayscale spread; view `f89` left leaf = `f. 85v`, `2880x1950` grayscale spread).
- **Contemporary 1584 interlinear decipherment present (disclosed up front):** As already recorded in `targets/matignon1584c1/NOTES.md` and `siblings/PREREG-E.md`, `f. 85r` carries a **contemporary 1584 interlinear decipherment** above almost every lexical word, never previously transcribed. Accordingly, this packet does **not** claim an unglossed first reading. Instead, it provides:
  1. The first complete bare-ink transcription of both the **16-line cipher stream (`457` tokens)** and the **1584 interlinear decipherment** from native-resolution BnF IIIF scans inspected at 4x-6x zoom.
  2. A strict evaluation of the unified `targets/matignon1584c1/johansson/key.tsv` (compatible with the 29 December 2026 review notation, including `4d=pour`, `par2=par`, `QUI2=qui`) directly on the bare-ink cipher signs.
  3. **Two newly resolved Matignon Cipher-1 homophones** independently confirmed by the 1584 glosses (`o_h=h` 6x — **retroactively resolving `o_slip` in `cheual` on `BnF fr. 15568, f. 151v L9 pos 32` and unifying with `BnF fr. 15567, f. 54r` L06 `branthome` for `8x` across three manuscripts** — and `pi_g=g` 1x in `personages`), plus the double-`f` refinement of Tomokiyo's `4o` (`f-r4`) = `ff` (`affin`, L03), **jointly attested alongside `BnF fr. 15567, f. 54r` L10 (`difficille`)**.
  4. A line-by-line audit of **seven specific discrepancies** between the bare-ink cipher and the 1584 interlinear hand — including three diagnostic `d->m` misreadings (`me` L03, `meu` L05, `conmuyre` L06) caused by this scribe's serif-footed capital `T`, plus `6` unglossed null clusters.
  5. An exact accounting of why Brice Dudout's pre-registered blind test E2 (17 Nov 2026) reached `45.0%` (`205/456`), whereas the unified key reaches **`99/102` (`97.1%`) exact unmodified received whole words** (`0` unresolved words).

## 2. Codicology & Facing-Leaf Audit (Native Scans Checked)

- **`f. 85r` (view `f88` right leaf):** Bears ink folio number `85` at top right and the oval `BIBLIOTHEQUE ROYALE` stamp at bottom right. Contains `16` lines of Matignon Cipher-1 with contemporary 1584 interlinear glosses above each line. No clear-text salutation, date, or signature appears on the leaf. One baseline sentence slash `/` separates `gaster` from `ie` on L04 (`bar_after=1` at L04 pos 14); baseline punctuation dots `.` appear after `lentrenprinse` (L01), `prie` (L02), `nomer` and `affin` (L03), `uous` (L04), `escrict` and `iecriuois` (L05), `t_null` (L08), `monmieur` (L09), framing `NAV` and after `et` (`roi . NAV . et .`, L10), `ueult` and `cest` (L11), `tout` and `peu` (L13), `iours`, `mu` in `daubet.erre` (stray dot), and `recherche` (L14), and `uolunte` (L16); line-end filler dashes appear after `nest` (L07) and `ceste` (L15).
- **`f. 85v` (view `f89` left leaf):** Inspected with contrast enhancement; **completely blank**, showing only faint bleed-through of the `f. 85r` text and stamp. Zero endorsement, pencil marginalia, or continuation.
- **Facing leaves verified to rule out misattribution:**
  - `f. 84v` (view `f88` left leaf) carries an upside-down address `"Au Roy de Nauarre."`. Inspection of `f. 83r` (view `f86` right leaf, opening `"Au Roy de Nauarre."`) and blank `f. 84r` (view `f87` right leaf) confirms `f. 84v` is the folded outer address leaf of the preceding bifolium (`ff. 83-84`), **not** the address leaf of `f. 85r`.
  - `f. 86r` (view `f89` right leaf) is a separate document (*"Rolle de la plus grand partie de la Noblesse du pays de Quercy..."*).
- **Origin of the BnF catalogue wording (`"la renprynse de Perigueux"`):** On L01, the bare-ink cipher encodes `de lentrenprinse` (`T E hh E 3d mu f E sl 6b f 7 sl oo E`, i.e., *de l'entre[n]prinse* with an intrusive nasal `sl=n`). Above it, the 1584 decipherer crossed out his initial letters and wrote `de la renprinse` — the exact source of the BnF catalogue's *"relative a la renprynse de Perigueux"*.

## 3. Prior Work Credited

- **Satoshi Tomokiyo**, *"French Ciphers during the Reigns of Charles IX and Henry III"* (Cryptiana, `https://cryptiana.web.fc2.com/code/henryiii.htm#Matignon1`, table `henryiii_Matignon1.png`), identified `BnF fr. 3255 f. 85` as Matignon's Cipher-1 alongside `BnF fr. 15568 ff. 151-152` and `BnF fr. 15567 ff. 24, 54`, and recorded `4o` at `f-r4` without publishing a transcription or reading of `f. 85r`.
- **Brice Dudout (with Claude Opus 5.5)** (`targets/matignon1584c1/`, PR `#709`, `siblings/PREREG-E.md`, `siblings/transcription/E2_portion_final.txt`, 17 Nov 2026) ran pre-registered blind test E2 on `f. 85r` ll. 1-16 (`456` labels; `205/456 = 45.0%` vs max shuffled `42.5%`) and logged the presence of the 1584 interlinear decipherment in `profile.json`.
- **Viktor Kvant** (`targets/matignon1584c1/contributor_tydverk/`, PR `#1720`, issue `#1721`, 10 Dec 2026) split crossed `4` (`a`) from plain `4` (`g`) and contributed full readings of `ff. 151r-152r` and `f. 24r`.
- **Vincent Johansson (assisted by Google Gemini) & `cyphersolver` review** (`targets/matignon1584c1/johansson/`, issues `#4911` and `#4912`, review of 29 Dec 2026) established the unified ASCII shape-based token set (`key.tsv`, `replay.py`, with `4d=pour`, `par2=par`, `QUI2=qui`).

## 4. Key-Table Metrics, New Signs & Cross-Document Confirmations

- **Stream metrics:** `457` bare-ink tokens across `16` lines = `445` non-null tokens + `12` null tokens (`9` distinct null types).
- **Active key table (`key.tsv`):** **`54` active entries = `35` attested `>= 2x` + `19` singletons (`1x`), `0` zero-occurrence entries.**
- **Word & character accuracy (strict unmodified received whole words):**
  - **`99/102` (`97.1%`) exact unmodified received whole words** (`102` raw space-split tokens; `0` unresolved words).
  - **`3` bare-ink clerk slips** (kept verbatim in `raw_decode` and repaired only in `editorial_decode`):
    1. **L01 pos 27 (`lentrenprinse`):** intrusive `sl=n` (`//`) after `entre` (`editorial_decode=[DEL]` -> `lentreprinse`).
    2. **L09 pos 4 (`monmieur`):** `8=m` substituted for `s` (`repaired_symbol=oo`, `editorial_decode=s` -> `monsieur`; faithfully echoed by the 1584 decipherer as `monmyeur`).
    3. **L12 pos 24 (`a touche`):** final infinitive `r` (`f`) omitted in bare ink (`repaired_symbol=E+f`, `editorial_decode=er` -> `a toucher`; also `atouche` in the 1584 gloss).
  - **Character denominator:** `463` raw decoded characters (excluding the single internal space in `NAV="de nauarre"`); `461/463` (`99.6%`) exact unmodified raw characters excluding the `2` wrong/intrusive raw characters (`n` at L01 pos 27, `m` at L09 pos 4), on an editorial target of `463` characters.

### Key Discoveries Independently Confirmed by the 1584 Glosses

1. **New `h` homophone `o_h = h` (`6/6` on `f. 85r`) — retroactively resolves `o_slip` on `BnF fr. 15568, f. 151v` (`#2840`) and unifies with `BnF fr. 15567, f. 54r`:**
   A small plain closed oval `o_h` occurs **6 times** across 5 words on `f. 85r` — `chose` (L08), `lasche` (L09), `chose` (L12), `atouche` (L12), and `recherche` (L14, twice) — with all `6/6` directly confirmed as `h` by the 1584 interlinear glosses. In `targets/matignon1584c1/johansson/key.tsv`, the exact same plain oval on `fr. 15568 f. 151v L9 pos 32` (`cheual`) had been flagged as unresolved `o_slip = [?]`, and it occurs once more on `BnF fr. 15567, f. 54r` L06 (`branthome`). Together, `o_h = h` is confirmed **`8x` across three independent manuscripts** (`f. 85r` 6x + `f. 151v` 1x + `f. 54r` 1x), resolving `o_slip` in `cheual` cleanly.
2. **New `g` homophone `pi_g = g` (`1/1`, L03 `personages`):**
   A Greek `pi`-shaped sign absent from both Tomokiyo's chart and `johansson/key.tsv` stands for `g` in L03 `personages` (`6b E f oo sp sl 4h pi_g 5 Om`), independently confirmed by the 1584 gloss `personages`.
3. **Joint attestation & double-`f` refinement of Tomokiyo's `4o` (`f-r4`) = `ff` (`1/1`, L03 `affin`; `2/2` with `f. 54r` L10 `difficille`):**
   Tomokiyo's chart places `4o` at `f-r4` (unattested on `f. 24r` and `ff. 151r-152r`). On `f. 85r` L03 (`dc 4o 7 sl`), `4o` encodes double-`f` (`ff`) in `affin` (glossed `affyn`), jointly attested alongside `BnF fr. 15567, f. 54r` L10 (`difficille`), completing the exact bottom-row doubled-consonant triad of Tomokiyo's chart: `4o=ff` (`f-r4`), `rho`/`lp=ll` (`l-r4`/`l-r5`), `sh=ss` (`s-r5`).
4. **Cross-document confirmation of extended `johansson/key.tsv` values:**
   - `NAV = de nauarre` (L10 `. NAV .` immediately after spelled-out `le roi`; first glossed confirmation: 1584 gloss `de na[uar]re`).
   - `A = e` (L08 `preste`, `ls f 5 oo N A`; `21/22` = `e` across three manuscripts alongside `8/8` on `ff. 151r-152r` and `12/13` on `fr. 15567 f. 54r-v`, confirming `A` is `e`, not Tomokiyo's `a-r4`).
   - `VOUS = uous` (L12 `7 E VOUS`; 3rd manuscript alongside `f. 151r` and `f. 24r`, confirmed by 1584 gloss `Je uous`).
   - `dc = a` (`17/17`), `ls = p` (`4/4`), `gam = q` (`5/5`), `lam = m` (`1/1` L03 `nomer`), `lp = ll` (`2/2` L10/L11 `parolle`), `xk = x` (`1/1` L02 `perigueux`), `Z = i` (`2/2` L13 `dici`, L14 `ledict`), `iT = i` (`2/2` L07 `iestime`, L13 `aduis`).
   - Note on `4d=pour`, `par2=par`, `QUI2=qui` from `johansson/key.tsv`: none of those three signs appears on `f. 85r`, because this scribe spells out `pour` (`ls sp 3 f`, L15) and `quil` (`gam 3 7 hh`, L06) alphabetically.
5. **Null repertoire cross-checked against `BnF fr. 15567, f. 54r` all-null closing line (`view f60`):**
   Every span left unglossed by the 1584 decipherer sits at a letter opening, line end, or clause/sentence boundary, and 5 of the 9 null types match the `f. 54r` L20 null line directly (`co_null` L01/L11 = `f. 54r` L20 #13; `hh_null` L02 = 1st sign on `f. 54r` L20 and `f. 151r` L1; `ox_null` L13 = `4x` on `f. 54r` L20 + `1x` L01; `ss_null` L01 pairing single `s_null` `2x` on `f. 54r` L20; and `f8_null` L05 containing the open-top ribbon-`8` `sec_null` `2x` on `f. 54r` L20), while `qls_null` (L01, L13) is a two-stroke `q` + hooked-integral (`ls`-like) null ligature/digraph (related to standalone looped `q_null` on `f. 54r` L20 #8, `f. 151r` L16, and `f. 24r` L01, which lacks the separate integral stroke). `67_null` repeats identically at two sentence boundaries (L02, L11); `U_null` + `t_null` close L08 between `que` and L09 `monmieur` with zero missing French words.
   - **Honest caveat on `f8_null` (L05):** The 1584 decipherer left `f8_null` completely blank between `meu` (`deu`) and `aultrement`, and its second glyph matches the open-top ribbon-`8` on the `f. 54r` null line; however, because the resulting clause *"et n'ai deu aultrement"* is slightly elliptical in Middle French (implied infinitive *faire/escrire*) and the first stroke resembles `f=r`, `f8_null` is marked `confidence=probable` rather than `confirmed`, noting that an obscure 2-sign clerk garble skipped by the 1584 decipherer cannot be completely ruled out.

## 5. Audit of the 1584 Interlinear Decipherer & Comparison with Blind Test E2

### Paleographic Explanation of Three 1584 `d->m` Misreadings (`T` vs `I`)

Side-by-side 5x inspection of all 13 tall `T`/`I` strokes on `f. 85r` shows that this cipher scribe routinely added a bottom horizontal foot/serif to capital `T` (`d`) across L01-L09 and L14 (`de` L01, `depuis` L02, `de` L03, `deu` L05, `conduire` L06, `dict` L08, `daubeterre` L09, `ledict` L14), dropping the foot on L12-L14 (`delicate`, `donne`, `dici`, `de`). Because serif-footed `T` (`d`) converged visually with serif capital `I` (`m`, attested at L09 `monmieur`), the contemporary 1584 decipherer — decoding sign by sign from the key sheet — correctly chose `d` where context forced it (`de`, `depuis`, `dict`, `daubeterre`), yet mechanically tripped into `m` **three times**:
- **L03 (`T E`):** cipher intends **`de`** (*prie de ne nomer les personages*) -> 1584 gloss wrote **`me`** (ungrammatical before `ne nommer`).
- **L05 (`T E 3`):** cipher intends **`deu`** (*et n'ai deu aultrement*) -> 1584 gloss wrote **`meu`**.
- **L06 (`c sp sl T 3 y f E`):** cipher intends **`conduire`** (*requis de conduire le faict*) -> 1584 gloss literally wrote **`conmuyre`**, an unmistakable mechanical `T->I` misreading.

Additional 1584 gloss discrepancies:
- **L01 (`lentrenprinse`):** gloss wrote `de la [crossed-out] renprinse` (source of BnF catalogue's *"renprynse"*).
- **L09 (`monmieur`):** gloss echoed the cipher clerk's `8=m` slip as `monmyeur`.
- **L09 (`quelque`):** gloss wrote `quil que` where the cipher clearly has `E=e`.
- **L14 (`ledict`):** gloss paraphrased `ledict` as `le sr.` (*le sieur*).
- **L11 (`67_null co_null`):** lone aborted pen stroke (`p`/`f`-like) above `6` of `67_null` before the decipherer skipped the 4-stroke null cluster.

### Why Blind Test E2 (`siblings/mesure/RESULTAT_E2.txt`) Scored 45.0%

Brice Dudout's pre-registered blind test E2 (17 Nov 2026) ran `targets/matignon1584c1/key.tsv` before the later key extensions, which lacked `dc=a` (`17x`, mapped to `s`), `sl=n` (`19x`, mapped to null), serif-footed `T=d` (`12x`, unvalued), `o_h=h` (`6x`, mapped to `o`), `inf=r` (`6x`, unvalued), `gam=q` (`5x`, unvalued), `lp=ll` (`2x`, unvalued), `4o=ff`, `pi_g=g`, `VOUS`, and `NAV`; additionally, `E2_portion_final.txt` split single hooked `6b` (`p`) into two labels (`6 3`/`6 s`) and transcribed two tall long-`s` descenders descending from the 1584 interlinear glosses on L11 (`sommer`, `sa`) as baseline cipher glyphs. Applying the unified key eliminates every one of those shortfalls.

## 6. Line-by-Line Raw Cipher Decode vs. 1584 Interlinear Gloss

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

## 7. Readings (Raw Unedited Output Strictly Separated from Cleaned French & Translation)

### Raw Unedited Mechanical Decode (Word-Segmented, Zero Repairs)

```text
ie uous ai escrict de lentrenprinse de perigueux iay depuis este prie de ne nomer les personages affin de ne rien gaster ie uous auois desia escrict et nai deu aultrement iecriuois quil estoit requis de conduire le faict secretement iestime que ce nest pas chose preste on ma dict que monmieur daubeterre a lasche quelque parolle de seruir le roi de nauarre et que on le ueult sommer de sa parolle cest chose bien delicate a touche mais ie uous donne aduis de tout car dici a peu de iours ledict daubeterre sera recherche pour scauoir sil continue en ceste uolunte
```

*(3 bare-ink clerk slips preserved verbatim above: L01 `lentrenprinse`, L09 `monmieur`, L12 `a touche`.)*

### Cleaned 16th-Century French Reading

> Je vous ai escrict de l'entreprinse de Perigueux. J'ay depuis este prie de ne nomer les personages affin de ne rien gaster. Je vous avois desia escrict et n'ai deu aultrement; j'ecrivois qu'il estoit requis de conduire le faict secretement. J'estime que ce n'est pas chose preste. On m'a dict que mon[s]ieur d'Aubeterre a lasche quelque parolle de servir le roi de Navarre et que on le veult sommer de sa parolle. C'est chose bien delicate a touche[r], mais je vous donne advis de tout, car d'ici a peu de iours ledict d'Aubeterre sera recherche pour scavoir s'il continue en ceste volunte.

### English Translation

> I have written to you concerning the enterprise on Perigueux. I have since been asked not to name the persons involved so as not to spoil anything. I had already written to you and ought not [to do/say] otherwise; I was writing that it was necessary to conduct the affair secretly. I judge that it is not a matter ready [for execution]. I have been told that Monsieur d'Aubeterre has let slip some word of serving the King of Navarre and that they wish to call him to account on his word. It is a very delicate matter to touch upon, but I am giving you notice of everything, for within a few days the said d'Aubeterre will be sounded out to find out whether he persists in this intention.

## 8. Reproducibility & Artifact Checksums

Run `python -W error -B verify_matignon_f85.py` either in-place (checking all packet files, byte-identical inline `<details>` TSVs, pure LF endings, `0` zero-occurrence entries, and exact SHA-256 hashes) or copied alone into an empty temporary directory (standalone self-check).

- `key.tsv`: `49ebe1fe3df2d97bdcf7cd0345895dc1747fa1f819fac5ceaf3f83a66108730e`
- `tokens.tsv`: `0fc749bef91ec8227bb251860bfc6b00ecf3881c8463dbefbaa5b788d1a845ca`
- `matignon_f85_verified.json`: `e96c3b91ced74a2ccfe83803f7e79746e0b6ed90b4bb4f0b8534f10d6d3da639`
- `LICENSE`: `930af794fd7bedb3b6946bfeae5082648fca896566b9738d11abd4ef803be255`
