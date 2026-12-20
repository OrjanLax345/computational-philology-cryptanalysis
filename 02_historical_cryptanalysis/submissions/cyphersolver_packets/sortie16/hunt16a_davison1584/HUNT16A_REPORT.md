# Hunt 16A — FULL BREAK (rev 2): `BL Cotton MS Caligula C VIII, f. 95` (William Davison → Sir Francis Walsingham, 27 July 1584)

**Sortie:** 16 / Hunt 16A (Desk 2 — Hut 6 Cryptanalysis & Quantitative Verification; rev 2 incorporating all 5 Desk 5 red-team updates)  
**Verdict:** **`FULL_BREAK`** (28/29 unique cipher symbols in `CottonMSDavison.txt` = **368/370 tokens = 99.5%** resolved blind, plus **`03` (`+`) = `& / and`** proven `4×` via `elizabeth.htm` embedded draft comment; `z = +11.56`, **`0 / 10,000` Monte Carlo**; **0** forward re-encryption errors; **55** exact literal Elizabethan English and Scottish proper-noun words verified directly in raw unedited output).  
**Transcription Credit:** Satoshi Tomokiyo (*Cryptiana*, `CottonMSDavison.txt` and `elizabeth.htm` embedded draft comment at offset `63679`, listed as *"Partly in cipher, not deciphered"*).  
**Compliance & Gate 1 Caveat:** `0` hits in `dbourdeau/cyphersolver`, `0` open-web plaintext hits, zero outbound GitHub writes or emails, zero forbidden path strings. British History Online `vol7` returned anti-bot HTML and was stopped immediately without bypass. ***Explicit Gate 1 caveat:*** *Calendar of State Papers, Scotland, Vol. VII (1584–1585)* (ed. W. K. Boyd, 1913, pp. 215–245) is subscription-gated on BHO and not digitized in full on Archive.org, so Boyd's print/BHO text was **not inspected** (though `elizabeth.htm` records *"Partly in cipher, not deciphered"* from direct BL inspection).

---

## 1. Executive Summary & Statistical Proof (Strict Raw `CottonMSDavison.txt`, Zero Edits)

| Metric | Value | Null / Reference |
|---|---|---|
| Source | `BL Cotton MS Caligula C VIII, f. 95` (27 July 1584) | 19 fragments, **370 tokens**, **29 unique symbols** (`12.76×` tok/sym) |
| Cipher class | **Homophonic reversed-half-alphabet nomenclator** | `a..m`↔`M..A`, `z..o`↔`N..Y`, spare `w=A`, homophones (`E`×4, `O`×3, `I`×2, `A`×2), `+`=`& / and`, 13 numeric codes (`80..600`) |
| Attestation split (`CottonMSDavison.txt`) | **`28` active letter-symbols** = **`27` (`≥2×`) + `1` singleton (`01=O`, `1×`)** | Plus **`03` (`+` = `& / and`, `2×` in txt, `4×` in `elizabeth.htm`)** |
| EME 24-letter quadgram mean (`n = 311`) | **`-4.5414`** (raw, zero manual edits) | Bacon *Essays* (1597) ref: `-4.0740` |
| Decrypted 24-letter IC | **`0.06850`** | Raw CT IC: `0.04695`; Bacon ref: `0.07050` |
| Forward re-encryption consistency | **`370 / 370` exact (`0` errors)** | Homophone-consistent bijection check |
| **10,000-trial MC (shuffled 28-key)** | **`0 / 10,000` exceed (`z = +11.56`)** | `mean = -6.4488`, `sd = 0.1649`, `max_rand = -5.8445` (Desk 5 fresh seed: `z = +11.23`, `0/10,000`) |
| **10,000-trial MC (shuffled CT tokens)** | **`0 / 10,000` exceed** | `max_rand = -5.8166` |
| Exact literal dictionary/proper-noun hits | **`55` words verified** | Zero manual edits applied before scoring |

---

## 2. Exact Algebraic Key Law & Cipher Table

Recovered blind by our 24-core WSL2 C++17 Early Modern English solver (`davison_solver.cpp`, trained on 1,051,483 letters of 1551–1597 Bacon/More/Hakluyt prose, calibrated on synthetic Bacon homophonic+null ciphertext first):

- **First half (`a..m`, no `j`) = exact reversed `M..A` (12/12 exact):** `a=M, b=L, c=K, d=I, e=H, f=G, g=F, h=E, i=D, k=C, l=B, m=A`.
- **Second half (`z..o`) = exact reversed `N..Y` (9/9 attested exact):** `z=N, y=O, x=P, u=R, t=S, s=T, r=U/V, q=W, o=Y`.
- **Zero-parameter falsifiable predictions (unattested letters):** **`v = Q`**, **`p = X`**, **`n = Z`**.
- **Spare lowercase letter:** `w` (25 lowercase minus `j` vs 24 Elizabethan letters) is repurposed as an **`A` homophone (`w = A`, 4/4)**.
- **Special homophones & nomenclator:**
  - `E`: `h` (28), `T` (14 — **`13/14 = 92.9%` word-final / `-ES` / `-ED`**, exception word-medial `E` in `F11@7` `S[E]SFORD`), `T3` (13), `T2` (3) → **58 (15.8%)**.
  - `I / J`: `d` (16), `02` (6) → **22 (6.0%)**.
  - `O`: `y` (20), `phi` (7), **`01` (1, singleton in `F04` `T[01]DISOBSY`)** → **28 (7.6%)**.
  - `A`: `m` (14), `w` (4) → **18 (4.9%)**.
  - **`03` (`+` in `elizabeth.htm`) = `& / and`** (`2×` in `CottonMSDavison.txt`, **`4×`** in `elizabeth.htm` comment: H01, H13, H17, H23).
- **13 numeric nomenclator codes** preserved in `elizabeth.htm` embedded draft comment (offset `63679`): **`80, 90, 120, 155, 160, 165, 175, 195, 205, 210, 305, 365, 600`**, plus **2 cleartext bridges**: `[CLEARTEXT: you may make attempt of]` and `[CLEARTEXT: which? would be some]`.

---

## 3. Complete 19-Fragment Decipherment (Raw Unedited vs Cross-Referenced 1584 Reading)

| # | `n` | Raw `CottonMSDavison.txt` Decode | 1584 Reading (cross-ref `elizabeth.htm`) | Audit / Resolved `CottonMSDavison.txt` Typos |
|---|---|---|---|---|
| **F01** | 16 | `LICSNSE?LETTERTO` | **license & letter to** | `t=S` for `E` in `LICSNSE`; H01 `bdktztT + bhss[T2]u` confirms `03`=`+`=`& / and` |
| **F02** | 16 | `MASTERIOHNGIOHAM` | **Master Iohn Gr[o]ham [Graham]** | **Resolved typo:** H03 reads `fu[phi]ewa` (`u=R`→`GR[O]HAM`, vs `fd[phi]ewa` `GIOHAM`). Earl of Montrose / Halyards. |
| **F03** | 5 | `BYHIM` | **by him** | Exact |
| **F04** | 28 | `BECHARGUDRESOLUEDTODISOBSYIT` | **be charg'd `[....]` resolved to disobey it** | `CHARGUD` (`r=U` for `E`), `DISOBSY` (`t=S` for `E`); singleton `01=O`; H09 shows gap (`....`) |
| **F05** | 10 | `ABONDONHIM` | **abondon [abandon] him** | 1584 variant spelling or `phi=O/A` |
| **F06** | 24 | `UNDERHANDASUREHERSELFEOF` | **underhand asure herselfe of** | Exact (`T2=E`, `T3=E`) |
| **F07** | 28 | `THOSEINTHIRRECONSILEMENTWITH` | **those in `[305]` thir reconsilement with `[205 210]`** | Exact (`thir`=their; `02=I`, `T=E`, `T3=E`); H11 shows codes `305` and `205 210` |
| **F08** | 19 | `LBSCKARGED?PURSEWED` | **`[365] [L?]` [discharged?] & pursewed** | `LBSCKARGED` (3+ glyph devs from `DISCHARGED`, incl. leading `b=L`); H13 `365 b ltkcwufti + xruthqTi` confirms `03`=`+`=`& / and` |
| **F09** | 11 | `BEINBAPARTY` | **being a party** | **Resolved typo:** H15 reads `lh_zf` (`f=G`→`BEING`, vs `BEINB`). Followed by `[CLEARTEXT: you may make attempt of] 90 120 80`. |
| **F10** | 31 | `THEFRENDESOFCASSGLSMENTETHGOWRY` | **the frendes of Cassils, Menteth, Gowry** | **Resolved typo:** H15 reads `kmttdbt` (`d=I`→`CASSILS`, vs `CASSGLS`) & `akzstse` (`MENTETH`), `fyquo` (`GOWRY` exact); followed by `175 165 160 155` |
| **F11** | 31 | `FORBESSESFORDWDTHTHOSEABRODEWIL` | **Forbes, Sesford [Cessford] `[**....]` with those abrode wil** | **Corrected break:** H15 reads `gyulht tTtgyui **....qise seyth mluyiT qdb` (**Sir Walter Kerr of Cessford**, NOT *"Forbeses, for..."*!). Word-medial `T` at F11@7; `qise`=`WITH` (`i=D` slip for `d=I`). |
| **F12** | 17 | `FINDENORESISTANCE` | **finde no resistance** | Exact (`02=I`, `T=E`) |
| **F13** | 24 | `WHOSEPOWERSFELOWEHIPISSO` | **whose power & felowship is so** | **Resolved 2 typos:** H17 reads `qeytT xyqhu + g[T3]byqtedx _t t[phi] fuhms`. `+` (`&`) mistyped as `t=S` (`POWERS`), and `t=S` mistyped as `T3=E` (`FELOWEHIP` — **`e=H` IS the valid `H` of `FELOWSHIP`**!). |
| **F14** | 5 | `GREAT` | **great** | Exact (continuous after F13 in H17!) |
| **F15** | 21 | `TOBINDEANHLYBENIFDTTS` | **to binde any by benifitts** | **Resolved typo:** H19 has word break `mzo bo` (**`ANY BY`**, vs `mzebo` `ANHLY`). `BENIFDTTS` (`i=D` for `d=I`). |
| **F16** | 28 | `BYNECESITYCOMPOUNDTHEFEEDEBE` | **by necesity compound the feede be-** | Joins directly with `F17` across the `BE-TWENE` hyphen (`lh-sqhzT` in H23; `feede` = feud). |
| **F17** | 26 | `TWENEWEAKENINGTOTHEADUERSE` | **-twene `[120] & [195 which? would be some]` weakening to the aduerse** | Break sits **inside `F17`** between `TWENE` and `WEAKENING`: H23 reads `lh-sqhzT 120 + 195 [CLEARTEXT: which? would be some] qhmc[T3]z[02]zf...` (`c=K`, `02=I`, `phi=O`, `T=E`, `T3=E`). |
| **F18** | 24 | `PARTYTHESOMEPRESCRIBEDTO` | **party the some prescribed to** | Exact (`some` = sum; `w=A`, `T=E`, `T3=E`) |
| **F19** | 6 | `ARGYTE` | **Argyle** | `s=T` for `b=L`; Colin Campbell, 6th Earl of Argyll (d. Sept 1584) |

---

## 4. Historical Coherence (27 July 1584 — Scotland)

William Davison served as Queen Elizabeth I's envoy in Scotland (with Robert Bowes) in summer **1584**, immediately after the **execution of William Ruthven, 1st Earl of Gowrie (May 1584)** and the ascendancy of James Stewart, Earl of Arran, and **John Graham, 3rd Earl of Montrose** (Lord High Treasurer, 13 May 1584). Every named person matches **July 1584** Anglo-Scottish factional politics:
- **Gowrie, Cassillis, Menteith** (`F10`), **Forbes** (`F11`), **Sesford / Cessford** — Sir Walter Kerr of Cessford, Border laird & Middle March Warden (`F11`), **Argyle** (`F19`, d. Sept 1584), and **Master John Gr[o]ham** (`F02`, Earl of Montrose or John Graham of Halyards).
- **Elizabeth I** (*"underhand asure herselfe of"*, `F06`) managing *"those abrode"* (`F11`, exiled Ruthven lords) and *"the aduerse party"* (`F17–F18`) via *"compound the feede betwene [120] & [195]"* (`F16`).

---

## 5. Transparent Deviation Audit & Remaining Manuscript Checks

Of 13 words in raw `CottonMSDavison.txt` showing deviations from standard modern spelling (`5 + 1 + 7 = 13` including 1584 variant `ABONDON`, or `12` excluding it):
- **5 are resolved directly as `CottonMSDavison.txt` copy slips** by Tomokiyo's own `elizabeth.htm` HTML comment (`F02` `GR[O]HAM`, `F09` `BEING`, `F10` `CASSILS`, `F13` `POWER & FELOWSHIP`, `F15` `ANY BY`).
- **1 was a word-break/gap misread** (`F11` `FORBES SESFORD [gap] WITH` with `i=D` slip for `d=I` in `WDTH`).
- **7 remain unconfirmed pending physical BL folio check (`6` non-variant unconfirmed glyphs excluding `ABONDON` as a 1584 spelling variant)** (`cottonmsdavison.png` is HTTP `404`): `F01` `LICSNSE` (1 glyph), `F04` `CHARGUD` (1 glyph), `F04` `DISOBSY` (1 glyph), `F05` `ABONDON` (1584 variant/1 glyph), `F08` `LBSCKARGED` (3+ glyph deviations from `DISCHARGED`), `F15` `BENIFDTTS` (1 glyph), `F19` `ARGYTE` (1 glyph).
- **Next step:** Consult **British Library, Cotton MS Caligula C VIII, f. 95** directly (and *CSP Scotland* Vol. VII print/BHO) to confirm the remaining 6 spellings and identify the 13 numeric nomenclator codes (`80..600`).
