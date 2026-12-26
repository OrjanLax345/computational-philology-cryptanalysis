# Catalogue #2384 Analysis, Decipherment, and Key Recovery — ASF MAP Filza LXXV, doc. 106 (old c. 166)

- **Attribution:** Google Gemini (via Google Antigravity)
- **Catalogue Reference:** `CATALOGUE.md` line 1975 (ID `2384`, score `4.0`, class `B`, currently listed as *"bare"*).
- **Archival Source:** Archivio di Stato di Firenze (ASF), *Mediceo avanti il Principato* (MAP), filza LXXV, doc. 106 (old c. 166), recto ([image id 82151](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=82151), `A0000327.ptif`, native `1364x872` px; verso [image id 82152](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=82152), blank with stamp `106` and ink bleed-through).
- **Verdict:** **DECODED + MAJOR CATALOGUE CORRECTION (NOT BARE — CONTEMPORARY DECIPHERMENT ON THE SAME LEAF).**
  1. **Catalogue closure / reclassification:** The 4 clear lines on the lower half of `doc. 106r` (`galasso uiene da .v.m. ... se fara et bisognara`) are **not** a separate note — they are the **contemporary chancery decipherment** of the 4 cipher lines on the upper half of the very same slip. Because the plaintext is already written on the leaf, Cat #2384 is **not bare** and should be closed/reclassified accordingly rather than claimed as a bare-target solve.
  2. **Key extraction:** A complete, 100% deterministic **1493 permuted Medici-family homophonic cipher key** (`31` active entries = `28` letter signs covering `19` Italian letters [`23` attested `>= 2x` + `5` singletons `1x`, `0` zero-occurrence entries] + `3` nomenclator/word signs [`.83.` = Fracasso `2x`, `77` = Duca di Ferrara `1x`, `Lp` = gente `1x`]) has been recovered and verified with zero conflicts. Only a 3-glyph terminal flourish/group (`2 ?m ?f` -> `s??`) after `bisognara` has no counterpart in the clear decipherment and is left honestly unresolved.

---

## 1. Prior-Work, Openness, and Archival Sweep

- `upstream/main:CATALOGUE.md:1975` lists Cat #2384 as open and *"bare"*, describing it as a *"code-heavy system (three- and four-figure groups)"* (`"13 ÷ 327, 83, 77, 6300 ... '5ch6p800'"`) and tentatively comparing `doc. 110` (old c. 171) as a possible decipherment. No `targets/` directory and no GitHub issue exist for Cat #2384 (GitHub issue `#2384` concerns `huyson1547`, unrelated).
- **Archival key & neighbor sweep (ASF MAP IIPImage):**
  - **Adjacent `MAP LXXV` docs inspected (all clear text, no sister cipher slip):** `101r–105r`, `107r–109r`, `110r/v` (Gentile Becchi's 15-line clear slip on the French *impresa del Reame*, ~125 words — completely unrelated to `doc. 106r`), `111r–118r`, and `53–54` (Francesco della Casa's July 1493 dispatch adding nomenclator entries `90–94`).
  - **Medici key sheets inspected in `MAP LXXII` (`177r–195r`, including `183r/v` Paolantonio Soderini, `184r` Biliotti/Lionetto, `185r` Andrea Cambino, `186 c. 218r`, `187r`) and `MAP CXIX` (`118r–127r`):** None holds the exact 1493 permutation of `doc. 106r`, though `MAP LXXII 183` and `MAP CXIX 118` confirm that Medici chancery keys routinely recycled the same visual glyph inventory under distinct alphabetic permutations.
  - **Programmatic comparison with `upstream/main:targets/milan1494/aaymeloglu/key.json` (`MAP LXXII 183`):** `27/28` (`96.4%`) of `doc. 106r`'s letter glyph shapes match `aaymeloglu/key.json` (`28/28` = `100.0%` match `MAP LXXII 183r` when counting cursive `e` in column `b` of the key sheet), yet only `4/27` (`14.8%`) keep the same plaintext letter (`sig -> e`, `INF -> m`, `ou -> o`, `a -> q`), and literal `MAP LXXII 183` yields only `2/34` generic Italian word hits (`len >= 2`), refuting direct reuse of `LXXII 183`.

---

## 2. 5x Bare-Ink Paleographic Resolution of the `o`-Family and Contested Glyphs

At 1x (`1364x872` px), four distinct rounded/oval glyph classes had been conflated into a single `o`-class (`29/155` tokens, `18.7%`, `IOC = 0.0721`, `oo/o = 0.241`). Inspecting 5x–8x nearest-neighbor bare-ink crops of all 35+ word groups resolves four separate, non-overlapping signs (plus a fifth `6` vs `sig` distinction):

1. **`sig` (`e`, 14x):** Small circle with a **dead-flat horizontal bar** extending straight right from the top (e.g., `per`, `che`, `presto`, `concludere`, `et`, `se`, `quelo`, `intendera`/`intendere` pos. 4, and `intendere` pos. 9).
2. **`e` (`r`, 7x):** Small oval with an **internal diagonal/horizontal cursive loop** (`per` x2, `torni`, `presto`, `concludere`, `intendera`, `intendere`).
3. **`ou` (`o`, 2x):** Small circle resting on a **long horizontal underline** (`L1w10` `bisogno`, `L2w10` `conle` — previously misread as `a` in `L2w10`).
4. **`o` (`a`, 6x):** **Plain small closed circle** with no right bar, no underline, and no internal stroke (`abocha`, `manda`, `lasalo`, `fara`, `bisognara`, and `L1w8` `intendera` pos. 9 — distinguishing future tense `intendera` in L1 from infinitive `intendere` ending in flat-tailed `sig` in L3!).
5. **`6` (`n`, 12x) vs `b` (`e`, 9x) vs `sig` (`e`, 14x):** In `L1w2` (`uene`), `L1w8` (`intendera`), and `L3w9` (`intendere`), the `n` sign (`6`) is an oval bowl with an **upward-sloping right hook** (identical to `6` in `L3w1` `con` and `L1w10` `bisogno`), distinct from flat-topped `sig` (`e`) and tall straight-stemmed `b` (`e`, including looped `b` in `L1w5` `et`, previously misread as `8`).

Once these signs are properly separated in bare ink, the cipher's Index of Coincidence drops from the merged artifact `0.0721` to **`0.0491`** (`N = 153` decoded letter tokens, `28` letter signs), squarely inside the Medici 2-homophone range (`~0.048–0.060`), with **zero** in-word doubles across all four `o`-subtypes (`sig`, `e`, `ou`, `o`).

Other key bare-ink resolutions:
- **`L1w1` (`9 3 DIV 3 2 7`):** Reads `galaso` (`9=g, 3=a, DIV=l, 3=a, 2=s, 7=o`), correcting `CATALOGUE.md`'s `"13 ÷ 327"`.
- **`L1w7` (`a IT sig DIV DIV 3`):** Second glyph is an inverted-T `IT` (`u`, homophone of `XDD`), followed by `sig` (`e`), two `DIV` signs (`l l`, the second with left-placed dots `:-`), and `3` (`a`) -> `quella` (a tiny mark sits below the first `DIV`; clear line CL1 reads `quello`).
- **`L2w13` (`. 5 7`):** **Not** a nomenclator number (`57 = Datario` in `LXXII 183` is refuted). A small separator dot precedes letter signs `5` (`i`, independently attested in `L3w10` `aduisarimo`) and `7` (`o`) -> `io` (*"I"*), immediately followed by `L2w14` `XDD 7` -> `uo` (*vo'* = *"I go"*), matching clear line CL3 `io uo.`.
- **`L3w4–5` (`3 DIV` + `[77]`):** A small gap separates `3 DIV` (`al`) from the two-digit nomenclator `77` (`Duca di Ferrara`), matching clear line CL3 `al duca de ferrara`.
- **`L4w5` (`2 ?m ?f`):** Three trailing glyphs after `bisognara` (`2 = s`, followed by two unique marks ending in a tall looped crossed `f`, twice the height of normal signs) have no counterpart in the clear decipherment below (where a long closing dash follows `bisognara`). They are left honestly unresolved as `s??` (possibly a closing flourish, null padding, or sign-off).

---

## 3. Raw Unedited Decode vs. Contemporary Clear Decipherment

### 3.1 Line-by-Line Comparison (`doc. 106r`)

| Line | Raw Unedited Cipher Decode | Contemporary Clear Decipherment (Lower Half of `doc. 106r`) |
| :--- | :--- | :--- |
| **L1** | `galaso uene da:u. m. et per quella intendera el bisogno abocha` | `galasso uiene da .v.m. et per quello intendera el bisogno abocha —` |
| **L2** | `[Fracasso] lu manda che torni presto et lasalo qui conle [gente] et .io uo` | `fra: lu manda ch[e] torni presto et lassalo qui con le gente et` *(CL3 begins: `io uo.`)* |
| **L3** | `con dicto [Fracasso] al [Duca di Ferrara] per concludere et intendere aduisarimo quelo` | `cō dicto fracosso al duca de ferrara per cōcluder [.L.:]` *(CL4 begins: `et intender che aduisarimo qlla`)* |
| **L4** | `se fara et bisognara s??` | `se fara et bisognara —` |

*Logged minor orthographic/grammatical variants between cipher and clear copy:* `galaso`/`galasso`, `uene`/`uiene`, `quella`/`quello`, `lasalo`/`lassalo`, `conle`/`con le`, `concludere`/`cōcluder`, `intendere`/`intender`, `quelo`/`qlla`, clear CL3 right-margin `.L.:` (absent in cipher), clear CL4 `che` before `aduisarimo` (absent in cipher), and trailing unresolved cipher group `2 ?m ?f` (`s??`, corresponding to a closing dash in CL4).

### 3.2 English Translation

> *"Galeazzo [Sanseverino] is coming to Your Magnificence [Piero de' Medici], and through that [or: from him] he/you will learn in person [a bocca] what is needed. Fracasso [Gaspare Sanseverino, `.83.`] is sending him so that he may return promptly, and leaves him here with the troops [`Lp`]; and I am going with the aforesaid Fracasso [`.83.`] to the Duke of Ferrara [Ercole I d'Este, `77`] to conclude [marginal `.L.:`] and reach an understanding; we shall advise what will be done and needed."*

---

## 4. Extracted 1493 Key Summary (`key.tsv`)

- **Attestation split:** `31` active entries = `24` attested `>= 2x` + `7` singletons (`1x`) + `0` zero-occurrence entries (`100%` deterministic, `0` conflicts):
  - **28 active letter signs** (`23` attested `>= 2x` + `5` singletons `1x`) covering `19` Italian letters (`a, b, c, d, e, f, g, h, i, l, m, n, o, p, q, r, s, t, u`; `z` does not occur in the slip):
    - `a`: `3` (12x), `o` (6x)
    - `b`: `pi` (3x)
    - `c`: `m` (6x)
    - `d`: `pb` (6x)
    - `e`: `sig` (14x), `b` (9x)
    - `f`: `qb` (1x)
    - `g`: `4` (2x), `9` (1x)
    - `h`: `db` (2x)
    - `i`: `s` (7x), `5` (2x)
    - `l`: `DIV` (10x), `n` (1x)
    - `m`: `INF` (2x), `g0` (1x)
    - `n`: `6` (12x)
    - `o`: `7` (13x), `ou` (2x)
    - `p`: `PHI` (3x)
    - `q`: `a` (3x)
    - `r`: `e` (7x), `8` (3x)
    - `s`: `2` (8x, incl. 1x in terminal `2 ?m ?f`)
    - `t`: `hb` (9x)
    - `u`: `XDD` (8x), `IT` (1x)
  - **3 active nomenclator/word signs** (`1` attested `>= 2x` + `2` singletons `1x`):
    - `.83.` -> `[Fracasso]` (2x: `L2w1`, `L3w3`)
    - `[77]` -> `[Duca di Ferrara]` (1x: `L3w5`)
    - `Lp` -> `[gente]` (1x: `L2w11`)

---

## 5. Statistical Validation & Verification

Running `python verify_cat2384.py` (standalone, exits `0` from any working directory; optional `--repo <git_dir>` adds programmatic `MAP LXXII 183` cross-check) verifies:

1. **100% deterministic forward decode** of all `36` alphabetic word-tokens (`153` decoded letter tokens) + `4` nomenclator/word-sign occurrences (`3` distinct signs: `.83.` x2, `[77]` x1, `Lp` x1) + `1` inline clear word (`dicto`), with `0` key conflicts and `0` zero-occurrence entries.
2. **10,000-trial shuffled-key control** (random permutations of the exact same multiset of `28` plaintext values, seed `2384`):
   - **Strictly generic 15th-c. Italian lexicon (`len >= 2`, zero doc-106r dialectal/proper forms):** `23/34` exact hits vs. null mean `1.51` (std `1.56`, max `9`), **`z = +13.75`, `p = 0.00010`**.
   - **Generic Italian character bigrams:** `165` hits vs. null mean `79.58` (std `11.46`, max `125`), **`z = +7.46`, `p = 0.00010`**.
3. **Independent split-half leave-out cross-validation (`L1–2` <-> `L3–4`):**
   - Key fitted on `L1–2` applied blind to `L3–4`: **`55/61` (`90.2%`)** token coverage (`con al per concludere et intendere aduisa?i?o que?o se ?a?a et bisogna?a`).
   - Key fitted on `L3–4` applied blind to `L1–2`: **`84/92` (`91.3%`)** token coverage (`?alaso uene da u ? et per q?ella intendera el bis?gno aboc?a lu ?anda c?e torni presto et lasalo qui c?nle et io uo`).
4. **Local packet parity:** `key.tsv` (`31` entries) and `cat2384_verified.json` match `verify_cat2384.py` with `100%` count and line parity.

*Separate external-corpus check (not printed by standalone `verify_cat2384.py`, recorded in `cat2384_verified.json`):* Evaluated against an independent 51,934-word 15th-century Italian diplomatic corpus assembled from `upstream/main` Italian targets (zero doc-106r words added), the recovered 28-sign key yields a word-boundary-aware 4-gram log-likelihood of `-1578.79` vs. 10,000-trial shuffled-key null mean `-2388.42` (std `88.47`, max `-2037.17`; **`z = +9.15`, `p = 0.00010`**) and `24/34` exact corpus word hits vs. null mean `6.82` (`z = +6.55`, `p = 0.00010`).
