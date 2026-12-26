# Catalogue #11501 — Structural & Cryptanalytic Analysis

**Document:** Telegram from Julio M. Cervantes (Querétaro) to the Minister of War (General Mariano Escobedo), 27 October 1876 (9:20 pm)  
**Verdict:** `UNSOLVED_STRUCTURAL_ANALYSIS`  
**Attribution:** Google Gemini (via Google Antigravity)

---

## Executive Summary

Catalogue #11501 is a 53-token dot-separated letter cipher divided into two passages (`22` + `31` tokens) around the Spanish clear text *"Sírvase decirme lo conveniente. Puedo"*, transmitted from Querétaro on 27 October 1876 — one day after Supreme Court President José María Iglesias departed Mexico City toward Guanajuato.

This analysis completes:
1. **Archival witness sweep (167 pages visually inspected across two AHSEDENA dossiers):** Complete inspection of all 34 pages of `exp. XI/481.4/11632` and all 133 pages covering 29 August – 15 November 1876 (`pp. 245–377`) in the sibling Querétaro dossier `exp. XI/481.4/11355`, plus cover-page checks of `11356`, `11509`, and `11633`. **Zero second same-key dot-letter telegrams** survive in either dossier.
2. **Blind 600 DPI paleographic revision:** Side-by-side 4× crops against unambiguous glyphs by the same hand on the same page resolve two previously contested tokens: `P1[16]` (L2 tok 5) is **`a.`** crossed by the descender loop of L1 tok 5 `j.` (not `d.`), and `P1[1]` (L1 tok 2, overwritten) shares the cursive loop and right horizontal bar of **`v.`** at `P2[11]` (consistent with 19th-century Spanish cipher alphabets omitting `w`). Both the conservative transcription (`V0`) and the ink-revised transcription (`V1`) are preserved and tested across all solvers.
3. **Calibrated 19th-century Spanish cryptanalysis & Monte Carlo diagnostics:** Tested free monoalphabetic substitution with `ll` unconstrained (480 restarts × 45,000 steps across 10 glyph variants, `FWD` and `REV`), exhaustive global enumeration of all 7-symbol cores on the 19-char `P1[3..21]` run, exact `"Puedo <infinitive/word>"` prefix beam search, pure Spanish Word-DP SA (`FWD`, `REV`, and word-reversed), structured 27–30-letter Spanish alphabets (`ch, ll, ñ, rr`), exhaustive period `1–3` Vigenère/Beaufort, 28-slot reciprocal-pair involutions, `b = SPACE`, all 313 columnar transpositions (`k = 2..5`) and skips, single-symbol null drops, and digraph pairing.
4. **Statistical diagnosis:** Although `#11501` exhibits strong non-random sequential structure (`IC = 0.0965` V0 / `0.0951` V1, identical 5-gram `r.h.r.j.b` closing both passages, `lag2 = 0.1837`, `lag1 = 0.0000`, beating plain shuffles by `+42.59` log10 and structure-matched nulls by `+20.29` / `+3.23 sigma`), it simultaneously displays an extreme singleton tail (`11` singletons in V0 / `10` in V1 vs. 19th-century Spanish mean `5.00`, `p = 0.002`) and yields **zero coherent Spanish** under exhaustive 1-to-1 monoalphabetic and structured attacks. No speculative plaintext is claimed; a second same-key archival witness or key sheet is required to break `#11501`.

---

## 1. Primary Source, Archival Sweep & Prior-Work Audit

- **Primary witness:** AHSEDENA, Fondo Operaciones Militares, `exp. XI/481.4/11632`, PDF p. 27 (red ink folio `23`, pencil `42.`).
  - PDF: `https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11632.pdf#page=27`
  - Memórica record: `https://memoricamexico.gob.mx/swb/memorica/Cedula?oId=bpf2-X4B3NddnywVtcl4`
  - Verified size & SHA-256: `18,652,369` bytes (`34` pages), `76cce7c5e2aad424d148400a14821fbd60908ed4c2101ff46c2fa9354d016439`.
- **Prior work (`dbourdeau/cyphersolver`):**
  - Catalogue `#11501` is listed as open with no decipherment.
  - Open issue `#4029` (Cervantes, Querétaro, 1 Sep 1876, `exp. XI/481.4/11632` pp. 20–21; 5×5 coordinate square) explicitly notes its key does not read `#11501`.
  - Open issue `#4021` (A. Bandala, Querétaro, 3 Nov 1876, `exp. XI/481.4/11355` p. 293, catalogue `#12189`; reciprocal-pair alphabet) explicitly notes its key does not read `#11501` — independently verified negative here (V0 P1: `rwvaloaoarajlsloshrhla`, V1 P1: `rnvaloaoarajlslobhrhla`).
  - Closed issue `#3582` (`cat #11500`, Fuero, 1 Jan 1876, `exp. 11632` p. 24), `targets/cervantes1885` (1885, 2-digit homophonic), and `targets/carrillo1876` (`cat #12191`, vowel+digit) all use disjoint systems.
- **Archival witness sweep (visually inspected):**

| Expediente | Pages / Bytes | SHA-256 (prefix) | Scope Inspected | Same-Key Witnesses | Findings |
|---|---|---|---|---|---|
| `XI/481.4/11632` | `34` / `18,652,369` | `76cce7c5e2aa...` | `pp. 1–34` (all) | `0` | Contains `#11501` (p. 27). No slip or key sheet. Other ciphers on pp. 20–21, 24, 25–26, 28–30 (dashed letters w/ `ch, ll, ñ`), 31–32 (Ceballos reciprocal pairs) use different keys/systems. |
| `XI/481.4/11355` | `377` / `31,090,298` | `dd53ba2bff52...` | `pp. 245–377` (all 133 pp., 29 Aug – 15 Nov 1876) + index sample `pp. 1–244` | `0` | *Estado de Querétaro, 1876, Primer Tomo*. Contains 3 clear-text Cervantes dispatches (`p. 258` 18 Oct Querétaro; `p. 271` 31 Oct Querétaro + Escobedo draft reply; `p. 272` Escobedo to Cervantes at Celaya, 31 Oct) and Bandala `p. 293` (3 Nov, `#12189`). Zero Cervantes cipher telegrams. |
| `XI/481.4/11356` | `84` / `7,240,095` | `58359fd58afd...` | Cover (`p. 1`) | `0` | *Estado de Michoacán, 1876* (different theater). |
| `XI/481.4/11509` | `7` / `3,237,056` | `c5f13b06b03e...` | Cover (`p. 1`) | `0` | *Telésforo Ruiz* (4 fojas, unrelated). |
| `XI/481.4/11633` | `2` / `1,223,829` | `3af913c6a5d0...` | Cover (`p. 1`) | `0` | *Cuarta División* (1 foja, unrelated). |

---

## 2. Verbatim Transcription & 600 DPI Paleographic Audit

Header: `Depositado en Querétaro el 27 de Obre de 1876` / `Recibido en México el ,, de ,, de 187,,` / `á las 9 h 20 min.s de la noche` / `Ministro de Guerra`  
Signature: `Julio M. Cervantes`

Line-by-line body (clear text in italics; contested ink positions shown as `[V0/V1]`):
- **L1 (P1):** `H. [w/v]. n. b. j. p. b. p. b. h. b. l.` *(12 tokens)*
- **L2 (P1):** `j. d. j. p. [d/a]. r. h. r. j. b.` *(10 tokens)* — *Sírvase*
- **L3 (clear + P2 start):** *decirme lo conveniente. Puedo* `j.` *(1 token)*
- **L4 (P2):** `l. b. r. g. d. b. z. b. i. ñ. v. p. b.` *(13 tokens)*
- **L5 (P2):** `c. r. h. r. ll. b. d. b. l. j. e. u. r. h. r. j.` *(16 tokens)*
- **L6 (P2):** `b.` *(1 token, followed by horizontal pen flourish)*

Flat lowercased token sequences (verified programmatically in `verify_cat11501.py`):
- **Conservative (`V0`) P1 (`22`):** `h w n b j p b p b h b l j d j p d r h r j b`
- **Ink-revised (`V1`) P1 (`22`):** `h v n b j p b p b h b l j d j p a r h r j b`
- **Shared P2 (`31`):** `j l b r g d b z b i ñ v p b c r h r ll b d b l j e u r h r j b`

### 600 DPI Side-by-Side Contested Glyph Findings

| Position | `V0` | `V1` | Alternatives | 600 DPI Visual Evidence (Same Hand, Same Page) |
|---|---|---|---|---|
| `P1[1]` (L1 tok 2) | `w` | **`v`** | `v, w, u, a, d, x` | Heavily overwritten dark ink; displays the same curled initial loop and right horizontal bar as unambiguous `v.` at `P2[11]` (distinct from open two-stroke `u.` at `P2[25]`). Historical 1876 Spanish War Ministry cipher alphabets omit `w`. |
| `P1[16]` (L2 tok 5) | `d` | **`a`** | `a, d` | Direct comparison against unambiguous `d.` (`P1[13]`, `P2[5]`, `P2[20]` — each with a clean unlooped 45° ascender) and clear `a` in *Sírvase* shows the tall upward loop belongs entirely to the descender of L1 tok 5 `j.` crossing the baseline; underneath is a short round bowl+tail matching `a.`. |
| `P2[4]` (L4 tok 4) | `g` | `g` | `g, q` | Cursive descender loops left and crosses baseline (standard cursive `g.`). |
| `P2[11]` (L4 tok 11) | `v` | `v` | `v, u, x, w` | Curled cursive `v.` with right horizontal tick, distinct from `u.` at `P2[25]`. |
| `P1/P2` (`7×`) | `j` | `j` | `j, f` | Consistent unbarred descender across all 7 occurrences (relabeling leaves monoalphabetic structure invariant). |
| `P2[18]` (L5 tok 5) | `ll` | `ll` | *(none)* | Single dot-delimited digraph token (two tall thin loops, no internal dot), matching the 1876 Spanish War Ministry alphabet (cf. `exp. 11632` pp. 28, 30, 31). Left unconstrained in all substitution solvers. |

---

## 3. Structural Profile & 2,000-Sample Spanish Monte Carlo Comparison

- **Token counts:** `53` total (`P1 = 22`, `P2 = 31`), `18` unique symbols in both `V0` and `V1`.
- **Attestation split:**
  - **`V0`:** `7` multi-occurrence symbols (`42/53 = 79.2%`: `b:12, j:7, r:7, h:5, p:4, d:4, l:3`) + `11` singletons (`1×`: `c, e, g, i, ll, n, u, v, w, z, ñ`) — **zero** frequency-2 symbols.
  - **`V1`:** `8` multi-occurrence symbols (`43/53 = 81.1%`: `b:12, j:7, r:7, h:5, p:4, d:3, l:3, v:2`) + `10` singletons (`1×`: `a, c, e, g, i, ll, n, u, z, ñ`).
- **Passage sharing:** All 7 core symbols (`b, d, h, j, l, p, r` — plus `v` under `V1`) occur in both `P1` and `P2`, and **the exact 5-gram `r.h.r.j.b` closes both passages** (`P1[17..21]` and `P2[26..30]`), alongside `r.h.r.ll.b` at `P2[15..19]`, `r.h.r` (`3×`), `b.l.j` (`2×`), and `p.b` (`3×`) — confirming both passages use the same cipher and key.

Comparison against **2,000 random `22+31=53`-char slices** from Manuel Payno's 19th-century Mexican novel *Los bandidos de Río Frío*:

| Metric | `#11501 (V0)` | `#11501 (V1)` | 19th-c Spanish Mean | Spanish `p05..p95` | `% >= V0` |
|---|---|---|---|---|---|
| Index of Coincidence (`IC`) | `0.0965` | `0.0951` | `0.0732` | `[0.0595, 0.0914]` | `2.6%` |
| Unique symbols (`K`) | `18` | `18` | `16.87` | `[15, 19]` | `33.4%` |
| Singletons (`1×`) | **`11`** | **`10`** | `5.00` | `[2, 8]` | **`0.2%`** |
| Max symbol frequency (`b`) | `0.2264` | `0.2264` | `0.1677` | `[0.1321, 0.2264]` | `6.2%` |
| Adjacent repeats (`lag1`) | `0.0000` | `0.0000` | `0.0211` | `[0.0000, 0.0588]` | `100.0%` |
| Distance-2 repeats (`lag2`, `X Y X`) | **`0.1837`** | **`0.1837`** | `0.0748` | `[0.0204, 0.1429]` | **`0.8%`** |
| Repeated 5-grams | `1` | `1` | `0.13` | `[0, 1]` | `6.2%` |
| Identical 5-gram closing both passages | **`1`** | **`1`** | `0.00` | `[0, 0]` | **`0.0%`** |

(`IC` without `b`: `0.0817` in `V0`, `0.0793` in `V1`; `P1` IC: `0.1039` V0 / `0.0996` V1; `P2` IC: `0.0796`.)

---

## 4. Cryptanalysis & Calibrated Controls

All searches used a clean **4,315,113-character 19th-century Spanish/Mexican language model** (Payno + Pérez Galdós + *Don Quijote* + 1876 Mexican military dispatches; `46,087` unique 4-grams, `211,817` unique 5-grams, `46,293`-word lexicon; combined score `comb = 5-gram + 0.35 * 4-gram`), with `ll` treated as an **unconstrained** substitution symbol.

### 4.1 Calibrated Positive & Null Controls

| Control | Setup | Result | Interpretation |
|---|---|---|---|
| `CTRL-A` (Cervantes `#4029`, `22+31=53`, `K=14`) | Blind 5g+4g SA (`192 × 40,000`) | **Exact `53/53`** (`comb=-266.76`, `5g=-202.66`, `4g=-183.13`, margin `+38.60`) | Solver cleanly breaks low-singleton 53-char 1876 Spanish. |
| `CTRL-B` (Synthetic 1876 proper-noun twin, `K=19, S=6`) | `iglesiasfugoayeranoche \|\| salirporcalzadadequeretaroanoch` | Pure SA overfits (`comb=-293.84` vs true `-309.44`, `25/53`); `"Puedo"`-beam recovers **`34/53`** (`jt=-149.6`, `seg=-80.5`: *queretaro, calzada, salir por, anoche*) | Demonstrates proper-noun overfitting under pure n-gram SA and validates `"Puedo"`-beam recovery. |
| Unicity sweep (`24` real 19th-c Spanish `22+31` slices) | `S<=4` / `S=5..7` / `S=8..9` / `S>=10` (`n=6` each) | Mean char acc: `99.4%` / `92.1%` / `95.0%` / **`86.5%`**; `S>=10` mean `comb = -272.21` (margin `+6.23`) | Even at `S>=10`, genuine 1-to-1 Spanish averages `-272.21` (`~10` log10 better than `#11501`) and `86.5%` accuracy. |
| Plain Shuffle Null (`12` random shuffles of `#11501`) | `144 × 35,000` SA each | `comb = -324.04 ± 11.27` (max `-306.14`), `5g = -249.24 ± 8.55` | Naive baseline. |
| **Structure-Matched Null (`15` synthetic nulls)** | Exact `#11501` frequencies + `lag1 = 0` + shared `r.h.r.j.b` ending | **`comb = -301.74 ± 6.29`** (max `-290.61`) | `+22.30` of `#11501`'s gain over plain shuffles comes from `lag1=0` + repeated ending; `#11501` still beats this matched null by **`+18.95` to `+20.29` (`+3.01` to `+3.23 sigma`)**. |

### 4.2 Attacks Executed on Catalogue #11501

| Cipher Family / Attack | Configuration | Best Score | Verdict |
|---|---|---|---|
| **Free Monoalphabetic 5g+4g SA (`ll` free)** | `480 × 45,000` across `V0..V9`, `FWD` & `REV` | `V1 FWD: -282.79` (`5g=-217.32`, margin `0.81`); `V1 REV: -281.45` (`5g=-215.43`, margin `0.62`); `V0 FWD: -288.94`; `V0 REV: -282.99` | Non-unique tied overfits; `~10` log10 below real `S>=10` Spanish (`-272.21`). |
| **Exhaustive Global 7-Symbol Core (`r,h,j,b,p,d,l`)** | All `10,080` FWD / `9,501` REV attested `(r,h,j,b)` × `6,840` `(p,d,l)` on `P1[3..21]` (`0` singletons in V0, `1` in V1) | `V0 FWD -97.16`, `V0 REV -92.90`, `V1 FWD -70.30`, `V1 REV -68.98` | Global optima yield zero coherent Spanish. |
| **`"Puedo <infinitive/word>"` Constrained Beam** | `461` FWD / `129` REV distinct prefixes (`12 × 14,000` each + Word-DP rescore) | `V0 FWD -194.4`, `V1 FWD -178.8`, `V0 REV -160.0`, `V1 REV -161.9` | `10–45` pts below `CTRL-B` (`-149.6`); zero coherent Spanish. |
| **Pure Spanish Word-DP SA (`FWD`, `REV`, Word-Rev)** | `60 × 4,500` (`46,293`-word lexicon) | `V0 FWD -76.5`, `V1 FWD -77.9`, Word-Rev `-77.6` to `-81.3` (shuffle mean `-91.1`, max `-83.3`) | Fragmented word-salad overfits. |
| **Structured 27–30-Letter Spanish Alphabets** | Caesar, Atbash, Affine, `2,500+` keyword-mixed (`ES27_rae`..`ES30_kw_rr` incl. `ch, ll, ñ, rr`, `FWD` & `REV`) | `0` hits above `5g = -275.0` | Negative. |
| **Vigenère / Beaufort (`27/28/29`-letter alphabets)** | `550+` Mexican/Spanish keywords + **exhaustive `M^3` period `1–3`** (`ES27_rae`, `ES28_rr`, `ES28_k`, reset & continuous) | Best exhaustive `k=3`: `5g = -309.63` | Negative (flat periodicity across `k=1..10`). |
| **Reciprocal-Pair Involutions (`28`-slot, `ll` & `ñ` free)** | `384 × 50,000` (`V0..V3`, `FWD` & `REV`) | `-324.37` to `-336.41` (matches plain shuffle `-324.04`) | **Ruled out** (unlike Bandala `#4021` / Ceballos p. 31). |
| **`b = WORD SPACE` Exact Lexicon Check** | Exact dictionary pattern match on all space-delimited runs (`FWD` & `REV`) | `0` matches for P1 10-letter run `l.j.d.j.p.[d/a].r.h.r.j` in `46,293` words | **Ruled out**. |
| **Columnar Transposition (`k=2..5`) & Coprime Skips** | `313` configs (all `k!` perms `ENC`/`DEC` + skips) + mono SA | Best `-285.04` (`COL k=3 ENC`), worse than identity `-282.79` | Negative. |
| **Null Drops (`b, j, r, h, p`), Digraph Split, Cross-Lang** | Single-symbol drops; `ll` split -> `27` pairs (`22` unique, `IC=0.0171`); ES/EN/FR/IT/LA 4-grams | All negative (`comb/5g` `-6.22` to `-6.74`; non-Spanish `4g` garbled) | Negative. |

---

## 5. Structural Diagnosis & Future Archival Targets

Catalogue #11501 presents an intriguing statistical tension: it retains genuine non-random sequential structure (`+3.01` to `+3.23 sigma` above structure-matched nulls, exact shared `r.h.r.j.b` endings, `IC = 0.095–0.097`), yet fails exhaustive 1-to-1 monoalphabetic core search on the 19-token `P1[3..21]` run and exhibits an extreme bimodal frequency distribution (`10–11` singletons, `p = 0.002`; `lag2 = 0.1837`, `p = 0.008`). Three mechanisms remain open pending additional archival material:
1. **Non-bijective or error-perturbed letter substitution** (e.g., partial polyphony/homophony, telegraphic abbreviations such as `Qro.`, `Gral.`, `U.`, or 2–3 transmission slips inside `P1[3..21]`).
2. **Proper-noun-dense 1-to-1 monoalphabetic Spanish below unicity** (comparable to `CTRL-B`, compounded by `10–11` singletons).
3. **A bespoke 1876 War Ministry cipher convention** (variable-length/straddling or non-standard transposition beyond `k <= 5`) whose structure cannot be isolated from a single 53-token witness.

**Recommended next archival searches:** Inspect remaining unexamined October–November 1876 AHSEDENA files for the Querétaro–Guanajuato corridor (`XI/481.4/11510`, `XI/481.4/11631`, `XI/481.4/11634`, `XI/481.4/11635`) and Mariano Escobedo's *Secretaría Particular* reply registers (27–30 October 1876) for a second same-key witness or clear reply.

---

## 6. Verification

Run strictly read-only (works both with local archival PDFs and standalone in a 4-file mirror directory):

```text
python verify_cat11501.py
```
