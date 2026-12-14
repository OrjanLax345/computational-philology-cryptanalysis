# Phase 2 Deep-Dive Cryptanalysis & Archival Attribution Report

**Investigation Date (UTC):** 2026-12-14  
**Scope:** Independent Phase 2 cryptanalytic deepening, statistical null-control auditing, and primary archival sibling cross-referencing across five historical cipher targets (1571–1809)  
**Deliverable Companion:** Synchronized Phase 1/2 Morning Briefing (`overnight_cryptanalysis_briefing.md`)  
**Completed Verification & Gate Audits:** `verify_all.py` (`verification_summary.json`, `overall_passed = true`), `phase2_gate1_audit.json` (`overall_verdict = "PASS"`), and `test_repo_clean = true` (`<external-workspace>` baseline SHA-256 unchanged). *(Phase 2 automated verification `verify_phase2.py` / `verification_phase2_summary.json` and Gate 2 rubric audit `phase2_rubric_audit.json` run immediately downstream of this deliverable.)*

---

## Executive Summary & Phase 1 → Phase 2 Portfolio Comparison

Phase 2 pushed each of the five Phase 1 targets beyond baseline diagnostics through global language-model crib audits, primary archival key comparisons, $d \ge 3$-preserving Markov-chain null models, regime changepoint localization with multiple-testing corrections, parity-lock decomposition, and matched-dimension synthetic calibrations. Across all five targets, **zero** speculative plaintext fills were forced into canonical key tables, and **zero** files inside `<external-workspace>` were created, modified, or deleted.

### Portfolio Comparison Table (Phase 1 → Phase 2 Deltas)

| Target ID | Archive / Shelfmark | Status (Phase 1 → Phase 2) | Key Phase 1 Metric | Key Phase 2 Upgrade / Discovery | Net Delta & Methodological Outcome |
|---|---|---|---|---|---|
| `baner_1640` | `APUG 568, f. 239r–v` (1640-12-29, ENHG) | `PARTIALLY CRACKED` → `PARTIALLY CRACKED` | `242/288` (`84.0%`: `182` CONF + `60` CTX); 55-type contiguous `-741.7188` | **`248/288` (`86.1%`: `182` CONF + `66` CTX, `40` UNRES)** via `{88->o, 68: u->l, 87->c, 48->u}`; 58-type contiguous `-657.5009` (`z = 19.8440, p = 6.206e-88`); full-74 `-523.2043` (`z = 23.4269`); 14 3-digit codes split into `361–568` vs `766–783` ($p = 0.02797$) | **`+2.1` pp verified coverage** (`+84.2179` contiguous ENHG score; `+4.8000` full-74 score); conflicting cribs (`OBER PFALTZ`, `SCHLESIEN`) audited and left unforced; all 14 3-digit codes & `"9?"` kept `UNRESOLVED` |
| `sp53_16_78_79` | UK TNA `SP 53/16` Nos. 78 & 79 (c. Dec 1585, French) | `DIAGNOSED WALL` → `DIAGNOSED WALL` | i.i.d. spectral $z = -3.52$; combined SA $z = +2.5862$ (`20.95%` consistency) | **`200` $d \ge 3$-preserving Markov shuffles**: lag 3–4 suppression ($z = -4.523$), lag-1 MI ($z = +5.4156$), $f \ge 5$ spectral V–C ($z = -4.0891$), Brown MI $K=24$ ($z = +3.3279$), `01..20` excess ($p = 0.000481$); upgraded `FR22` SA `22.52%` ($z = +1.8797, p = 0.025$) | **Strict $d \ge 3$ control & synthetic calibration** (`81.0%` binary V/C vs `15.3%` token acc at $N=1,151$) prove `DIAGNOSED WALL` is genuine information-theoretic underdetermination |
| `van_gelder_1809` | `NL-HaNA 1.02.20/invnr/804` *(DECRYPT `R1469/1470` cites `1.02.04`)* (1809-02-09, French) | `DIAGNOSED WALL` → `DIAGNOSED WALL` | Pooled 3-regime break (`P1–3` vs `P4–6` Jaccard $z = -16.84$); 3-way overlap `3` | **Archival correction** (`1.02.04` → `1.02.20`, 5 digitized keybooks, `2.01.08/348` Van Dedem → Testa); `L72_73` bridge (`N=25`, LLR min `-1,369.16` at L73); `185` excluded → pure 3-way overlap = `2` (`51, 385`); `33` × `1,000`-shuffle Bonferroni (`11`) + BH-FDR (`17`) | **Support-preserving additive-shift null** ($z = +0.03..+0.62$) eliminates density artifact; per-regime unicity wall verified for `P1_3` (`N=713`), `L74_P6` (`N=504`), and `PD` (`N=94`) |
| `birago_1571` | `BnF fr. 3251, f. 119 (no. 63)` (1571-11-13, Italian) | `DIAGNOSED WALL` → `DIAGNOSED WALL` | Combined `29/40` parity lock ($p = 0.006427$); `S1a` SA $z = +1.8039$ | **Parity-lock decomposition** (`19/25 = 76.0%` diacritics $p = 0.0146$ vs `10/15` inline letters); `9/10` `(odd -> odd)` snap-backs ($z = +2.7084, p = 0.008991$); `{6,7}` enrichment in short framed spans (`OR = 25.11, p = 2.72e-5`); inline-letter collocation (`left3 z = +8.9125`); `Run_L2R_2d` IoC $z = +9.6608$ & SA $z = +3.1015$ ($p = 0.004975$) | **Matched synthetic control `synth_hom63_231`** (`z = +2.9642`) achieves only **`26.0%`** char accuracy (`25.97%`), confirming `DIAGNOSED WALL` at $N=231, V=63$ |
| `manchester_1783` | Clements Library `M-1536` (1783-09-20, English) | `DIAGNOSED WALL` *(Conditional Gate)* | `N=174, V=143`, `3.55x` `[1..99]` excess ($p = 7.17 \times 10^{-6}$) | **M0 Conditional Trigger Evaluation (`manchester_1783_triggered = false`)**: TNA `FO 27/6–10` & `FO 64/4–6` volume-only (`0` item children), DECRYPT hits restricted to 1697–1737 Osborn `fc37` or unattributed `BL Add MS 32257`, Clements `M-1536` WAF 403 | **Trigger cleanly declined** under `SPEC.md` gate; no unverified sibling dispatch or keybook forced |

---

## Chapter 1: `baner_1640` — General Johan Banér to Maj.-Gen. Torsten Stålhandske (`APUG 568, f. 239r–v`)

**Status Badge:** `PARTIALLY CRACKED`  
**Audit Scripts & Canonical Artifacts:** `targets/baner_1640/phase2_baner_audit.py`, `targets/baner_1640/phase2_baner_audit.json`, `targets/baner_1640/key_table.json`, `targets/baner_1640/aligned_tokens.json`, `targets/baner_1640/recovered_plaintext.txt`, `targets/baner_1640/analysis_result.json`, `targets/baner_1640/phase2_report_section.md`

### 1.1 Archival Sibling Findings & Zero Third-Party Copying Attestation
To situate `baner_1640` (`APUG 568, f. 239r–v`, transcribed by Philip Neal on *Cipherbrain*, 2 June 2019, HTTP `200`) within Swedish Thirty Years' War diplomatic cryptography without copying any third-party solver outputs, M0 inspected primary archival records in **DECRYPT** and the Swedish **Riksarkivet** (`phase2_sibling_search.json` and `phase2_archive_cache/archive_details_snapshot.json`):
- **Inspected Primary Riksarkivet Key PDFs (`Chifferklaver låda II`, Axel Oxenstierna–Johan Banér correspondence, 1635–1641):**
  - **`DECRYPT R4103` (`Chifferklaver_låda_II_1`, 1635–1641, HTTP `200`, primary PDFs inspected):** Pairs a 2-digit homophonic substitution table with a dedicated double-letter table (`Aa..Zz`) and 4-digit alphabetical nomenclator blocks (`1133..1400`).
  - **`DECRYPT R4173` (`Chifferklaver_låda_II_56`, 1640, HTTP `200`, primary PDFs inspected):** Uses 2-digit homophones `24..125`, explicit null ranges (`1–23`, `25/30/35/40/45/50`, `125–149`, `>241`), and a 3-digit proper-noun nomenclator (`215 Stockholm .. 241`).
  - **`DECRYPT R4325` (`Chifferklaver_låda_II_152`, 1640 *"Kansler"*, HTTP `200`, primary PDFs inspected):** Combines a `1..102` homophonic grid, a `110..440` proper-noun/title nomenclator, and a **`673..862` alphabetical table of common German particles and syllables** (`auf`, `aus`, `sich`, `sein`, `und`, `werden`, etc.).
  - **Negative Exact-Match Finding & Typological Confirmation:** `R4266` and `R4268` returned gated `forbidden.png` on `filesrv`, while `R4332` (`Wandersleben 1637`, R1-excluded, primary PDFs inspected for archival contrast only) and `R4342`/`R7688` (Salvius/Marinus) represent distinct Oxenstierna series. None of `R4103`, `R4173`, or `R4325` uses the exact 2-digit table of `APUG 568, f. 239r–v`, but `R4325` independently documents the exact Swedish-German chancery layout—homophonic 1–2 digit alphabet + mid-range boundary nomenclators + high-range (`673–862`) sub-lexical/particle extensions—that explains `baner_1640`'s bimodal 3-digit distribution.
- **Zero Third-Party Solver Copying:** All Phase 2 key upgrades, crib audits, and structural tests were computed solely from `raw_letter.txt`, `ciphertext_tokens.txt`, `solve_baner.py`'s baseline Early New High German (ENHG) 5-gram + 4-gram + Viterbi word-segmentation model, and primary Riksarkivet typology.

### 1.2 Verified Key Upgrades & Permutation Controls (`84.0%` → `86.1%`)
Reproducing `solve_baner.py`'s unconstrained `best_map` (`-498.9417`, $z = 23.5801$) within $< 10^{-3}$ and auditing all candidate 1–2 digit assignments globally across Blocks 1–7 (`phase2_baner_audit.py`) yielded **four verified refinements** that improve global ENHG fit without breaking any `CONFIRMED` word:

| Token | Occ | Phase 1 → Phase 2 | Global / Local ENHG Evidence (with `p1_opt19` vs. `best_map` precision) |
|---|---:|---|---|
| **`88`** | 4 | `[?88]` (`UNRESOLVED`) → `o` (`CONTEXTUAL`) | Appears in B2 (`[?93]oHaNn`), B5 (`SolCHE`, `o[?2]EIN`), and B6 (`[?60]o[?783]EN`). Beats 2nd-best (`e`) by **`+38.92`** on the Phase 1 `p1_opt19` baseline (and **`+142.1`** margin in `best_map`, as noted in `key_table.json`). |
| **`68`** | 2 | `u` (`CONTEXTUAL`) → `l` (`CONTEXTUAL`) | Resolves B5 `SolCHE` (replacing implausible `seuche`) jointly with `88=o`, raising the full 74-token 1–2 digit map by **`+4.8000`** globally (`-528.0043 -> -523.2043`) despite B5@112's local preference for `u`. |
| **`87`** | 1 | `[?87]` (`UNRESOLVED`) → `c` (`CONTEXTUAL`) | Unambiguous in B5 `REcHtE` (**`+59.46`** margin over 2nd-best `d` on `p1_opt19`, matching `5/8` Phase 1 consensus). |
| **`48`** | 1 | `[?48]` (`UNRESOLVED`) → `u` (`CONTEXTUAL`) | Unambiguous in B5 `EINgutE` (**`+42.94`** margin over 2nd-best `s` on `p1_opt19`, matching `4/8` Phase 1 plurality). |

All four tokens remain appropriately tagged `CONTEXTUAL` (not `CONFIRMED`). Coverage and objective metrics upgrade as follows:
- **Verified Token Coverage:** **`242/288` (`84.0%`) → `248/288` (`86.1%`, `0.861111`)**, comprising **`182` `CONFIRMED`** (`63.2%`, `29` types), **`66` `CONTEXTUAL`** (`22.9%`, `29` types; `+6` occurrences from `88` [4×], `87` [1×], `48` [1×], plus `68: u->l` [2×]), and **`40` `UNRESOLVED`** (`13.9%`, `30` types).
- **ENHG 5-gram + 4-gram + Viterbi Objective Deltas:**
  - **Verified Contiguous-Run Score (`58` vs. `55` resolved 1–2 digit types):** **`-741.7188 -> -657.5009`** (**`+84.2179`** improvement).
  - **Full 74-Token 1–2 Digit Map (`58` resolved + `16` optimal fills vs. `55` + `19`):** **`-528.0043 -> -523.2043`** (**`+4.8000`** improvement).
- **200-Shuffle Permutation Controls (`0` promoted 3-digit tokens):**
  - **Strictly 58 Verified 1–2 Digit Types (`verification_summary.json` / `analysis_result.json`):** `obs = -657.5009`, `null = -3070.2212 ± 121.5843`, **`z = 19.8440`**, **`p = 6.206e-88`**.
  - **Full 74-Token 1–2 Digit Map (`phase2_baner_audit.json`):** `obs = -523.2043`, `null = -3529.7473 ± 128.3371`, **`z = 23.4269`**, **`p = 1.137e-121`**.

### 1.3 Global Crib Audit Across All Occurrences in Blocks 1–7
Every plausible historical crib proposed for `baner_1640` was tested globally across **all** occurrences in Blocks 1–7, both directly on `p1_opt19` (`-528.0043`) and after 6-restart free-token re-optimization (comparing against `best_map = -498.9417` and `p1_opt19 = -528.0043`):

| Crib ID | Block | Proposed Mapping | Direct Score ($\Delta$ vs `p1_opt19`) | Re-opt Score ($\Delta$ vs `p1_opt19` / vs `best_map`) | Global 1:1 Conflicts & Verdict |
|---|---|---|---|---|---|
| `B3_OBER_PFALTZ` | B3 | `24=o, 78=b, 66=p, 50=f, 21=l, 71=t, 37=z` | `-873.0949` (`-345.0907`) | `-684.9243` (**`-156.9200`** / **`-185.9826`**) | **CONFLICT / UNFORCED:** `24=o` breaks B5 `SELIG` (`-43.2`) & B6 `SIEN` (`24=e` wins `+160.18`/`+196.28` globally); `21=l` turns B4 `SCHUSS` into `SCHLSS`. |
| `B3_PFALTZ_ONLY` | B3 | `66=p, 50=f, 21=l, 71=t, 37=z` | `-670.4956` (`-142.4913`) | `-645.4704` (`-117.4662` / `-146.5288`) | **CONFLICT / UNFORCED:** `21=l` (`+86.4` penalty) destroys B4 `SCHUSS`. |
| `B3_24_O_ONLY` | B3 | `24=o` (`occ=8`) | `-724.2836` (`-196.2793`) | `-556.5613` (`-28.5571` / `-57.6197`) | **CONFLICT / UNFORCED:** `24` stays `CONFIRMED 'e'` (global `+160.18` over `a`, `+196.28` over `o`). |
| `B4_IN_SCHLESIEN` | B4 | `13..93` vs `SCHLESIEN` | Mathematical obstruction | Mathematical obstruction | **REJECTED under 1:1:** `CONFIRMED 36=s` and `83=s` force `SS` (`!= ES`); positions 18–20 are symmetric `93 41 93` (`93-E-93 != I-E-N`). `AGIRENDE [?361] DAZU ZIEHEN` verifies cleanly. |
| `B2_UBER_568` | B2 | `78=b, 7=u` (`24` free) | `-560.1993` (`-32.1950`) | `-504.2739` (`+23.7303` / `-5.3323`) | **CONFLICT / UNFORCED:** Forces `78=b` in B1 `gabs [508]` and B3 `EBER` (unless `24=o` or `69=n`). `78` stays `CONTEXTUAL 'u'`; `7` stays `UNRESOLVED`. |
| `B7_ZURICHTEN` | B7 | `37=z, 25=t` | `-601.7340` (`-73.7298`) | `-538.6626` (`-10.6583` / `-39.7209`) | **CONFLICT / UNFORCED:** `25=t` fits B7 `ZURICHtE[9?]EN` and B5@99 `FURSICHtIG`, but `25=s` fits B4 `[e]s ja auch` and B5@13 `EICHs GEHEN`. Both `25` and `37` stay `UNRESOLVED`. |

**Diagnostic Interpretation of Conflicts:** Although `NACH DER OBER PFALTZ UND GEGEN DIE [?442]` (B3) and `WOHIN ER SEINE MARCHE ZURICHTE...` (B7) are historically compelling—and `24=o` simultaneously aligns B3 `OBER`, B6 `WO[?770]EN` (`wollen`), and B7 `WOHIN`—their global failure under strict 1:1 substitution points to scribal digit confusion in the intercepted `APUG 568` copy (e.g., `24` vs. `27=e`) or polyphonic table reuse, rather than a defect in the verified 1:1 core.

### 1.4 Structural Audit of All 14 Three-Digit Tokens (`361–568` vs. `766–783`)
All 14 hapax 3-digit tokens split into **two statistically distinct classes** (`phase2_baner_audit.json["three_digit_analysis"]`):

| Structural Property | Cluster A (`361, 442, 464, 508, 513, 568`) | Cluster B (`766, 767, 770, 772, 773, 775, 778, 783`) | Statistical Evidence |
|---|---:|---:|---|
| Count / Numeric Span | `6` / `[361..568]` (span `207`, mean gap `41.40`) | `8` / `[766..783]` (span `17`, density `44.4%`, mean gap `2.43`) | **10,000-trial MC:** $p < 10^{-4}$ (`0/10,000` draws for 8-span $\le 17$ in `[361..783]` or `[100..999]`); inter-cluster gap `198` (`p = 0.0018`) |
| Block Distribution | Blocks `1–5` (`B1:1, B2:2, B3:1, B4:1, B5:1`) | Exclusively Blocks `5–6` (`B5:6, B6:2`) | Concentrated in B5–B6 |
| Syntactic Placement | **`6/6` (`100%`)** at word/phrase boundaries; **`3/6`** block-final (`508, 568, 442`); **`0/6`** stem-internal | **`5/8` (`62.5%`)** strictly stem-internal (`daRAU[778]`, `aU[772]`, `wE[770]EN`, `[60]o[783]EN`, `gEGEN[773]EHENDER`); **`0/8`** block-final | Fisher exact `p = 0.027972` (boundary vs. stem-internal); `p = 0.054945` (block-end) |
| Structural Analogy | **Mid-range nomenclator codewords** (places, units, entities; cf. `R4173` `215–241`, `R4325` `110–440`) | **High-range sub-lexical / particle-syllable extension** (analogous to `R4325` `673–862` double-letter/particle table) | Kept strictly `UNRESOLVED` in `key_table.json` & `recovered_plaintext.txt` |

Because every Cluster B token is a hapax with competing 1-character, geminate, and digraph/trigraph fits (e.g., `778`: `f` `+28.08` vs `ff` `+23.53`; `772`: `ch` `+26.27` vs `f` `+22.67` vs `gen` `+26.35`; `770`: `rd` `+52.02` vs `g` `+45.61`; `783`: `ll` `+28.73` vs `ein` `+27.78` vs `d` `+20.37`) and no surviving `APUG 568` key sheet, **all 14 three-digit tokens and `"9?"` remain strictly `UNRESOLVED` (`[?TOKEN]`)**.

### 1.5 Updated Block Alignment, Interleaved ENHG Letter & Open Hypotheses

#### Block-by-Block Alignment (`UPPERCASE` = `CONFIRMED`, `lowercase` = `CONTEXTUAL`, `[?TOKEN]` = `UNRESOLVED`)
```text
--- Block 1 (5 tokens) ---
CIPHER : 34 20 78 83 508
TIERED : [?34]auS[?508]
WORDS  : aus

--- Block 2 (26 tokens) ---
CIPHER : 77 92 513 11 93 88 43 18 64 26 24 29 23 13 12 85 28 70 16 27 25 7 78 62 23 568
TIERED : IN[?513]N[?93]oHaNnEHRS[?12]aChUE[?25][?7]uER[?568]
WORDS  : in | n | o h ann ehr s | ach u e | u er

--- Block 3 (29 tokens) ---
CIPHER : 92 39 73 43 30 27 69 24 78 27 69 66 50 39 21 71 37 16 64 40 33 62 51 75 98 63 77 27 442
TIERED : NACHDEREuER[?66][?50]Au[?71][?37]UNDgEGENdIE[?442]
WORDS  : nach der euer | a u | und gegen die

--- Block 4 (40 tokens) ---
CIPHER : 66 25 38 85 39 90 82 43 63 75 77 92 13 28 29 21 36 83 93 41 93 18 33 32 23 27 11 30 62 361 40 74 55 84 10 77 62 43 41 92
TIERED : [?66][?25]jaAUcHdEINSCHuSS[?93]E[?93]agIRENDE[?361]DazUzIEHEN
WORDS  : ja auch dein schuss | e | a g i r ende | dazu ziehen

--- Block 5 (116 tokens) ---
CIPHER : 63 18 23 39 16 778 79 84 71 27 46 28 29 25 51 27 70 75 64 84 92 30 13 24 42 46 53 63 71 86 32 73 43 83 62 77 98 33 27 51 62 64 773 41 29 62 11 30 86 69 464 18 16 772 36 88 68 28 81 86 766 27 32 13 41 26 24 16 77 23 62 87 29 97 86 55 90 775 63 62 67 767 88 2 86 32 92 79 48 57 86 49 80 90 23 13 44 28 29 25 77 79 31 62 77 57 92 85 28 81 90 20 68 33 62 98
TIERED : daRAU[?778]gU[?71]EiCH[?25]GEhENUNDSEligd[?71]EICHSEINgEGEN[?773]EHENDER[?464]aU[?772]SolCHE[?766]EISEnEUIREcHtEzU[?775]dE[?67][?767]o[?2]EINgutE[?49][?80]URSiCH[?25]IgwEItNaCHUalgEN
WORDS  : dar a u | g u | eich | gehen und selig d | eich sein gegen | ehender | a u | solche | eise neu i rechte zu | d e | o | ein gute | u r sich | i g weit nach u a l gen

--- Block 6 (31 tokens) ---
CIPHER : 40 16 23 28 29 27 13 32 24 64 19 92 36 77 62 31 24 770 27 64 15 18 36 83 77 75 60 88 783 86 64
TIERED : DURCHESIENuNSIEwE[?770]ENdaSSIE[?60]o[?783]EN
WORDS  : durch e sie nun sie w e | e n das sie | o | e n

--- Block 7 (41 tokens) ---
CIPHER : 38 24 29 77 92 27 23 13 41 44 98 86 26 18 23 28 81 86 37 90 23 77 73 29 25 27 9? 62 64 57 33 62 79 86 11 96 24 52 97 62 64
TIERED : jEHINERSEiNEnaRCHE[?37]URICH[?25]E[?9?]ENtgEgENlE[?52]tEN
WORDS  : je hin er seinen arche | u r ich | e | entgegen l e | t e n
```

#### Interleaved Early New High German Letter (Cleartext + Verified Recovered Blocks)
```text
Copia Intercipirtes Schreibens General Baners an General
Major Stallhausens
Woledler Bestrenger Vast: undt Mannhafter engsanders
freundlicher lieber her General Major
Es wirdt der herr General Major mein iungstes am 16 des zu Erfurth
ausgefertigtes schreiben, welches ich im Duplo, als im Exemplar
<<B1: [?34]auS[?508]>> das andere aber <<B2: IN[?513]N[?93]oHaNnEHRS[?12]aChUE[?25][?7]uER[?568]>> abgehen lassen, empfangen, undt daraus mein intent
undt vorhaben, undt wasgestelle ich ihm, seine last zuverleichtern in
begriff genossen, verstanden haben. Mit solcher meiner domals
angedeuteten March, nun bin ich heutiges tages bis hieher nach hoff
progredirt, undt gesonnen, woher es nimmer die Ratio Belli*, undt des
feinds Succendirente Continance erleiden will, <<B3: NACHDEREuER[?66][?50]Au[?71][?37]UNDgEGENdIE[?442]>> loszugehen, undt meinen
aeussersten fleis anzuwenden. Ob bey iczigem zustand do des feindes
Armee, noch sonderlich keine winterquartier genossen, Ein solcher
vorsprung zugewinnen, wodurch die allgemeinen gerechten sachen, wolfarth
procurirt undt zua dem lang desiderirten zweck, die tohr wider auffen
gesperrt werden kann, undt ich das dabey nicht unzuchtig mutmassen
es werde der feindt seine aeusserste macht van allen oefters her
colligiren, undt so starck als es ihm muglig mir entgegen leitten
<<B4: [?66][?25]jaAUcHdEINSCHuSS[?93]E[?93]agIRENDE[?361]DazUzIEHEN>> So wollt der herr General Major
<<B5: daRAU[?778]gU[?71]EiCH[?25]GEhENUNDSEligd[?71]EICHSEINgEGEN[?773]EHENDER[?464]aU[?772]SolCHE[?766]EISEnEUIREcHtEzU[?775]dE[?67][?767]o[?2]EINgutE[?49][?80]URSiCH[?25]IgwEItNaCHUalgEN>> mich
aber von zeitt zu zeit <<B6: DURCHESIENuNSIEwE[?770]ENdaSSIE[?60]o[?783]EN>> wie sein undt des
feindes gelegenheit sein eigentlich undt unschundiglich berichten damit
ich ihnen indas mals mit seiner andeutung <<B7: jEHINERSEiNEnaRCHE[?37]URICH[?25]E[?9?]ENtgEgENlE[?52]tEN>> kommt thut damit dem herrn
General Major in gottes schutz empfehlen. Datum Hoff den 29 Decem:
A 1640
des herrn General
Maior
Dinstwilliger
B
```

#### Open Hypotheses & Nomenclator Candidates *(Strictly Excluded from `key_table.json` & `recovered_plaintext.txt`)*
1. **Conflicting 1–2 Digit Cribs:** B3 `NACH DER OBER PFALTZ` (`24=o, 78=b, 66=p, 50=f, 21=l, 71=t, 37=z`; `-156.92` / `-185.98` conflict with `24=e` and `21=u`), B2 `UBER [568]` (`78=b, 7=u`; `-5.33` vs `best_map`), B7 `ZURICHTEN` / B5 `FURSICHTIG` (`37=z, 25=t` vs `25=s` in B4/B5), and B4 `93 41 93` (between `SCHUSS` and `AGIRENDE [?361] DAZU ZIEHEN`).
2. **Cluster A Boundary Nomenclators (`361, 442, 464, 508, 513, 568`):** Unresolved proper nouns/military entities (`[?508]` post-`aus`, `[?513]`/`[?568]` in duplicate-dispatch clause, `[?442]` after `gegen die`, `[?361]` after `agirende`, `[?464]` after `ehender`).
3. **Cluster B Stem-Internal Candidates (`766–783`):** Local ENHG fits (e.g., `778` → `f/ff`, `772` → `ch/f/gen`, `770` → `rd/g`, `783` → `ll/ein/d`, `773` → `st/s`, `775` → `vor/er/m`, `766` → `sp/rr/w`, `767` → `und/en/s`) remain unverified hypotheses pending physical key inspection.

---

## Chapter 2: `sp53_16_78_79` — UK TNA `SP 53/16` Nos. 78 & 79 (c. Dec 1585)

**Status Badge:** `DIAGNOSED WALL`  
**Scripts & Artifacts:** `targets/sp53_16_78_79/phase2_sp53_deep.py`, `targets/sp53_16_78_79/phase2_sp53_deep.json`, `targets/sp53_16_78_79/phase2_report_section.md`, `targets/sp53_16_78_79/analysis_result.json`

### 2.1 Archival Sibling Map & Canonical Inventory
Live queries against **DECRYPT**, **UK TNA Discovery API**, and **Cryptiana** (`phase2_sibling_search.json`) confirm the complete archival context:
- **DECRYPT Records:** `R3880` (`TNA_SP53-16_UND_0035-0036_78`, status=`4`, years=`1585`) and `R3881` (`TNA_SP53-16_UND_0037-0039_79`, status=`4`, years=`1585`), plus **`11` sibling `SP 53/16` records (`R3869–R3879`)** (including Paget's Cipher `R3871` and Mary–Fontenay `R3876`, `R3878`, `R3879`) and **`53` `SP 53/22` key/cipher records (`R3908–R3960`)**, alongside `23` Phelippes hits. None yields a surviving key for Nos. 78 & 79.
- **TNA & Cryptiana:** TNA Discovery API confirms volume-level entries **`SP 53/16` (`C3828776`, 1585 July–Dec)** and **`SP 53/22` (`C3828782`, Chartley Castle ciphers)** with `children_count = 0`; Cryptiana `mary3.htm` (HTTP `200`) confirms `no. 78` is addressed to Mr. Tempest (Paris, with French cleartext) and `no. 79` to Dr. Richard Barret (Rheims) in the same copyist hand, endorsed by Thomas Phelippes.
- **Canonical Counts & Low-Block Excess:** `no. 78` = `507` tokens (`0` `[GAP]`, `132` types); `no. 79` = `644` tokens (`674` slots incl. `30` `[GAP]`s, `102` types, `21` suffixed tokens `01a..101b`); combined = **`1,151` tokens** (`1,181` slots, `159` types, base range `1..141` missing only `85, 99, 106`). The **`01..20` block** (`30` symbols: all `20` bases + `10` suffixed variants, `0` hapax) averages **`10.87`** occurrences (`326` total: `101` in `no. 78`, `225` in `no. 79` = `34.9%`) versus **`6.40`** in `21..141` (Mann–Whitney $U = 2682.0$, **`p = 0.000481`**).

### 2.2 $d \ge 3$-Preserving Markov-Chain Null Controls (`200` Shuffles)
To eliminate false positives induced by the strict $d \ge 3$ anti-repetition law (`0` repeats at lags 1 and 2 in both documents), `phase2_sp53_deep.py` implemented `generate_d3_null_streams` (`200` within-document Markov-chain shuffles; `burn_in = 12,000`, `step_swaps = 1,800`), preserving exact per-document unigram counts, exact `[GAP]` slot positions in `no. 79`, and `verify_d3_invariant == (0, 0, 0, 0)` on both slot and non-gap streams.

> **Statistical Precision Note (Gate 1):** `phase2_sp53_deep.py` computes empirical tail $p$-values as $k / N_{\text{shuf}}$, reporting `0.0` when `0/200` null permutations exceed the observed statistic. Throughout this report, `p = 0.0000` under `200` shuffles denotes **$p < 0.005$ (`0/200` permutations)** alongside the exact JSON field value.

| Structural Test (`200` $d \ge 3$-Preserving Markov Shuffles) | Observed | Null Mean ± SD | $z$-score | Tail $p$ (`0/200` = `<0.005`) |
|---|---:|---:|---:|---:|
| **Lag 3–4 Repeat Count (`d=3 + d=4`)** | `9` | `30.74 ± 4.81` | **`-4.5230`** | `< 0.005` *(JSON `0.0`)* |
| **Lag-1 Bigram Mutual Information (bits)** | `3.6348` | `3.5574 ± 0.0143` | **`+5.4156`** | `< 0.005` *(JSON `0.0`)* |
| **Lag-2 Skip-gram Mutual Information (bits)** | `3.5809` | `3.5586 ± 0.0168` | `+1.3251` | `0.085` |
| **Spectral Bipartite Min Eigenvalue ($f \ge 5$, $V=83$)** | `-0.4838` | `-0.4340 ± 0.0122` | **`-4.0891`** | `< 0.005` *(JSON `0.0`)* |
| **Spectral Bipartite Min Eigenvalue ($f \ge 3$, $V=117$)** | `-0.4934` | `-0.4677 ± 0.0141` | `-1.8251` | `0.045` |
| **Lag-2 2nd Eigenvalue ($f \ge 5$)** | `0.4664` | `0.4318 ± 0.0172` | `+2.0087` | `0.030` |
| **Forbidden Pairs ($f \ge 10$, $V=47$)** | `732 / 1,081` | `708.71 ± 7.68` | **`+3.0328`** | `< 0.005` *(JSON `0.0`)* |
| **Within-`no.79` Mean Context Cosine ($f \ge 5$, $V=51$)** | `0.1065` | `0.1220 ± 0.0036` | **`-4.2809`** | `< 0.005` *(JSON `0.0`)* |
| **Brown MI Clustering $K=24$ ($f \ge 5$, bits)** | `1.0377` | `0.9656 ± 0.0217` | **`+3.3279`** | `< 0.005` *(JSON `0.0`)* |
| **Brown MI Clustering $K=22$ ($f \ge 5$, bits)** | `0.9394` | `0.8703 ± 0.0214` | **`+3.2283`** | `< 0.005` *(JSON `0.0`)* |
| **Brown MI Clustering $K=22$ (all $V=159$, bits)** | `0.8153` | `0.7796 ± 0.0182` | `+1.9597` | `0.045` |
| **Upgraded `FR22` SA Solver (`6r×8k` null budget)** | `-5.7328` | `-5.7894 ± 0.0301` | `+1.8797` | `0.025` |
| **Upgraded `FR22` SA Cross-Restart ARI (`6r×8k`)** | `0.0027` | `0.0039 ± 0.0028` | `-0.4489` | `0.620` |

### 2.3 Key Structural Findings & Synthetic Calibration (`DIAGNOSED WALL`)
1. **Active Homophone Cycling Beyond $d=2$:** Observed lag `1..12` repeats are `[0, 0, 6, 3, 12, 11, 6, 9, 6, 11, 12, 7]`; even after forcing $d=1, 2$ to zero, `d=3 + d=4` repeats (`9`) are **3.4× suppressed** ($z = -4.5230$), sitting between `avoid2` (`18.88`) and `LRU` (`0.00`). Within Brown $K=22$ clusters, same-cluster `d=1` (`3.12%`) and `d=2` (`4.46%`) rates track 16th-century French `FR22` double-letter (`3.67%`) and lag-2 (`5.81%`) rates, proving anti-repetition operates at the cipher-symbol level.
2. **`01b;01a;01d` Are Distinct Plaintext Letters:** The repeating `01*` chain (`01b;01a` ×3, `01a;01d` ×3) splits across three distinct Brown $K=22$ clusters (`C00 -> C01 -> C02`, with `01a` on the vowel-like spectral pole `f = +0.0896` and `01b, 01d` in `C00`/`C02`), proving suffixed tokens are independent cipher entries.
3. **Upgraded `FR22` SA & Synthetic Calibration (`N=1,151`, 30 `[GAP]`s, 8 trials each):** On the real stream (`16r×18k`), 22-letter 16th-c. French (`FR22`, `-5.6108`) beats `FR24` (`-5.7575`), Latin (`-5.8151`), and English (`-6.0352`), but modal consistency is only **`22.52%`** (`cross_restart_ari = 0.0057`, null-controlled $z = +1.8797, p = 0.025$). In synthetic `FR22` $d \ge 3$ trials matched to `N=1,151, V~156–158`:
   - **`avoid2`:** Spectral binary V/C accuracy (`f >= 5`) reaches **`81.02% ± 3.15%`**, `PPMI` ARI = `0.1782`, `Brown` ARI = `0.1073`, and upgraded `SA_FR22` token accuracy = **`15.32%`** (`cross_restart_ari = 0.0054`).
   - **`lru`:** Spectral binary V/C accuracy = **`78.96% ± 2.12%`**, `PPMI` ARI = `0.0815`, `Brown` ARI = `0.0505`, and `SA_FR22` token accuracy = **`13.51%`** (`cross_restart_ari = 0.0060`).  
   Thus, while binary vowel–consonant polarity and frequent-core clustering are genuinely present, exact 22-letter recovery remains information-theoretically underdetermined (`DIAGNOSED WALL`).

---

## Chapter 3: `van_gelder_1809` — Nationaal Archief `1.02.20` inv. 804 (1809-02-09)

**Status Badge:** `DIAGNOSED WALL`  
**Scripts & Artifacts:** `targets/van_gelder_1809/phase2_van_gelder_deep.py`, `targets/van_gelder_1809/phase2_van_gelder_deep.json`, `targets/van_gelder_1809/phase2_report_section.md`, `targets/van_gelder_1809/analysis_result.json`

### 3.1 Archival Shelfmark Correction & Diplomatic Sibling Context
Live Nationaal Archief & DECRYPT verification (`phase2_sibling_search.json`) resolves a longstanding archival misattribution and explains the historical context of the February 1809 regime break:
- **Correction (`NA 1.02.04` → `NL-HaNA 1.02.20/invnr/804`):** DECRYPT `R1469` and `R1470` cite `NA 1.02.04 legatie Turkije inv. 804`. Live HTTP `200` verification confirms `1.02.04` is actually the archive of *F. van Schonenberg (Gezant in Spanje en Portugal, 1678–1716)*. The true Constantinople legation archive is **`NL-HaNA 1.02.20`** (*Legatie in Turkije, 1668–1810 (1811)*), where **`1.02.20/invnr/804`** holds `174` digitized scans (*Uitgaande brieven aan de Staten-Generaal*), accompanied by **five digitized keybook items** in **`1.02.20/invnr/17`** (`134` scans), **`164`** (`78` scans), **`628`** (`13` scans), **`686`** (`15` scans), and **`785`** (`6` scans).
- **Van Dedem → Testa Transition (`NL-HaNA 2.01.08/invnr/348`):** Inventory `2.01.08/invnr/348` (`508` scans, HTTP `200`) records Ambassador F.G. van Dedem's final missives ending **7 February 1809** (`1 jan 1808 - 7 feb 1809`), followed by *chargé d'affaires* Gaspard Testa starting **24 February 1809** (`24 feb 1809 - 6 jul 1810`), explaining DECRYPT's note that Van Dedem was departing on **9 February 1809** and why `1809_02-09-1`/`2` and the *Pièce détachée* span distinct cipher regimes.
- **DECRYPT Typological Cross-Check:** `van_gelder_1809` aligns with the 1776–1793 States-General/Constantinople 3- and 4-digit tradition (`R2053`, `R1947`, `R1948`, `R2120`, `R2121`, `R2131`, `R2134`, `R2141`), and is structurally incompatible with S.E. Croiset's 1799 diacritic 3-digit codes (`R1895`) and 1803 $\le 3$-digit Russian double-page codebook (`R1035`, used by Six van Oterleek / Röell in `R1033`, 1808–1810): `van_gelder_1809` uses **`34.9%`** (`34.92%`, exact `regime_range_comparison`) 4-digit codes in `P1_3`, **`47.0%`** (`47.02%`) in `L74_P6`, and **`61.7%`** in `PD`, with zero diacritics. *(Note per Gate 1: an inline summary string in `phase2_van_gelder_deep.json` line 4236 writes `45.8%`/`34.8%`; the exact computed `regime_range_comparison` figures are `47.02%` for `L74-P6` and `34.92%` for `P1-3`.)*

### 3.2 Per-Regime Dissection, `L72_73` Bridge & `185` Overlap Correction
Preserving canonical preprocessing (`1,336` tokens, `712` unique, `IoC = 0.001512`, $H_1 = 9.1555$ bits), each segment was analyzed individually:

| Regime | Lines | $N$ | $V$ | $f_1$ (% $V$) | IoC / $1/V$ | $H_1$ (bits) | Chao1 (bc) | 4-Digit % | Unicity $S=2000$ (full / obs-submap) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **`P1_3`** | 2–70 | `713` | `388` | `224` (`57.7%`) | `0.002699` / `0.002577` | `8.2871` | `657.8` (`653.7`) | `34.9%` | `14.97%` of `4763.25` / `67.96%` of `1049.17` |
| **`L72_73`** *(bridge)* | 72–73 | `25` | `25` | `25` (`100%`) | `0.000000` / `0.040000` | `4.6439` | `null` (`325.0`) | `44.0%` | `0.52%` / `36.51%` of `68.48` |
| **`L74_P6`** *(pure)* | 74–119 | `504` | `308` | `199` (`64.6%`) | `0.003219` / `0.003247` | `7.9791` | `599.2` (`593.5`) | `47.0%` | `10.58%` / `60.33%` of `835.37` |
| **`PD`** (*Pièce détachée*) | 121–129 | `94` | `88` | `83` (`94.3%`) | `0.001601` / `0.011364` | `6.4189` | `949.1` (`768.6`) | `61.7%` | `1.97%` / `39.08%` of `240.55` |

- **Changepoint Localization at `L72_73` / Line 74:** Cumulative smoothed LLR ($\sum \log_2 [P_{\text{R2}}(t)/P_{\text{R1}}(t)]$) reaches its exact minimum of **`-1,369.16` bits at Line 73**. `L72_73` (`N=25`) is a true hybrid bridge (`6` `P1_3`-only incl. `185`, `4` `L74_P6`-only, `3` shared, `12` novel hapax). From Line 74 through Line 119 (`504` tokens), `P1_3`-only tokens drop permanently to **0 per line** and LLR flips to `+22.4..+32.3` bits/line.
- **Refinement of 3-Way Overlap (`185` Correction):** Token `185` occurs in `P1_3` (5×), `L72_73` (1×), and `PD` (2×), and **0× in `L74_P6`**. Isolating pure `L74_P6` reduces the 3-way intersection from `3` (`51, 185, 385`) to **`2` tokens (`51, 385`)**, matching the independent $S=2,000$ birthday-collision expectation (`2.62 ± 1.59`, $p = 1.000$), just as the `P1_3` $\cap$ `L74_P6` overlap (`60`) matches `59.73 ± 6.15` ($p = 0.989$).
- **Zero 1-Part Ordering & `1–99` Behavior:** Every regime independently rejects 1-part alphabetical ordering (`P1_3` Spearman $r = -0.0370, p = 0.324$; `L74_P6` $r = -0.0348, p = 0.436$; `PD` $r = -0.0128, p = 0.903$), has `0` immediate repeats, and `1–99` codes (`N=84`, `6.29%`) behave as ordinary entries rather than delimiters.

### 3.3 Multiple-Testing Controls (`33` × `1,000` Shuffles) & Support-Preserving Shift Null
All `33` null controls (`1,000` shuffles each, exact $(k+1)/(N+1)$ $p$-values) were jointly adjusted via **Bonferroni** ($\alpha = 0.05$; **`11` rejected**) and **Benjamini–Hochberg FDR** ($\alpha = 0.05$; **`17` rejected**):
- **Regime Break & Band Shifts (BONF+FDR):** `P1_3 vs L74_P6` JSD (`0.8564`, $z = +22.87$, Bonf `0.033`, FDR `0.003`), Jaccard (`0.0943`, $z = -17.09$, Bonf `0.033`, FDR `0.003`), `P1_3 vs PD` JSD ($z = +9.30$), `L74_P6 vs PD` JSD ($z = +7.27$), max-scan changepoint JSD (`0.8460`, $z = +5.70$), band-shift TVDs ($z = +10.76, +11.42$), and shared-book overlap rejections ($z = -17.07, -16.90, -6.14$).
- **Negative Homogeneity Controls (`ns`):** Within-regime `P1 vs P2_3` ($z = -0.90$, $p = 0.821$) and `P4(L74+) vs P5_6` ($z = -0.28$, $p = 0.603$) remain stationary.
- **Support-Preserving Additive-Shift Null (`ns`):** Whereas naive uniform `[1..2930]` relabeling yields spurious $z \approx +3.76..+5.01$ because `L74_P6` and `PD` concentrate `45.4%–61.7%` in `1000–1999`, permuting frequencies across **each target regime's observed active code IDs** eliminates the artifact cleanly: `P1_3 -> L74_P6` ($z = +0.6230, p = 0.238$), `P1_3 -> PD` ($z = +0.1824, p = 0.350$), and `L74_P6 -> PD` ($z = +0.0309, p = 0.465$).

---

## Chapter 4: `birago_1571` — `BnF fr. 3251, f. 119 (no. 63)` (1571-11-13)

**Status Badge:** `DIAGNOSED WALL`  
**Scripts & Artifacts:** `targets/birago_1571/phase2_birago_deep.py`, `targets/birago_1571/phase2_birago_deep.json`, `targets/birago_1571/phase2_report_section.md`, `targets/birago_1571/analysis_result.json`

### 4.1 Archival Context & Canonical Stream
Archival searches (`phase2_sibling_search.json`) place `birago_1571` (`529` raw chars → `522` normalized symbols, `21` unique, SHA-256 `4976cf302c4a71f7b74c4031fd48d750b955faf62927edfc97ea77accd966bff`: `482` digits across `37` runs + `40` non-digit symbols across `37` marker clusters) alongside:
- **Cryptiana (`nevers.htm`, `unsolved.htm`, HTTP `200`):** Earlier *Ceppo-Nevers* key (1570–1571, `BnF fr. 4702 ff. 36–37`) and later *Nevers-Birago* key (1572, `BnF fr. 3251 no. 87, f. 178`) do not read `f. 119 (no. 63)`.
- **BnF Digital Access & 1591–92 Series:** Direct Gallica folio viewer (`btv1b9060248g/f120.item`) returned HTTP `403` bot protection, while **`archivesetmanuscrits.bnf.fr/ark:/12148/cc504266`** and BnF Catalogue SRU returned HTTP `200`. DECRYPT records **`R9438`, `R9445`, `R9457`** (1591–1592 Birago–Nevers dispatches in `BnF fr. 3619, 3621, 3623`) belong to a later Nevers corpus (noting Tomokiyo's 1572 death date for Lodovico Birago).

### 4.2 Parity-Lock Decomposition, Odd Excursions & `{6, 7}` Framing
Decomposing the `40` non-digit markers into **`25` diacritics** (`÷` ×9, `¨` ×6, `+` ×5, `¯` ×3, `.` ×2) and **`15` inline lowercase letters** (`n` ×7, `a` ×2, `f` ×2, `m` ×2, `c` ×1, `l` ×1) across `37` cluster sites reveals:
- **Diacritics Drive the Parity Lock:** At the character level, **`19/25` (`76.0%`)** of diacritics fall at even `d_idx` (exact two-sided binomial **`p = 0.014633`**), versus **`10/15` (`66.7%`)** of inline letters ($p = 0.301758$), totaling `29/40` (`72.5%`, $p = 0.006427$; `1,000`-shuffle slot control $z = +2.8647, p = 0.005994$). At the cluster level, **`26/37` (`70.3%`)** fall at even `d_idx` ($p = 0.020074$; `1,000`-shuffle cluster control $z = +2.5833, p = 0.006993$). All 3 compound diacritic clusters (`÷¯` at `d=176`, `÷.` at `d=308, 480`) sit at even `d_idx`, and all `5` odd-parity inline letters occur strictly inside odd-parity excursions.
- **`9/10` Immediate `(odd -> odd)` Excursion Snap-Backs:** Across the `37` digit runs (`17` even-length, `16/17` starting at even `d_idx`; `20` odd-length), `10` excursions enter odd `d_idx` and **`9/10` snap immediately back** via a paired odd-length exit run (`1,000`-shuffle run-length permutation: `5.363 ± 1.343`, **`z = +2.7084`**, **`p = 0.008991`**; `26` even run starts vs `18.817 ± 2.653`, **`z = +2.7077`**, **`p = 0.003996`**).
- **Short Framed Spans & `{6, 7}` Enrichment (`OR = 25.11`):** Eight short framed runs (`len <= 3`: `÷762¯`, `¯20¨`, `n3¨`, `÷¯43÷`, `÷.400n`, `+740+`, `+81+`, `÷.76`; `18` digits) hold **`5/12`** occurrences of rare digits `{6, 7}` (`27.8%` vs `1.5%` in longer runs; **Fisher exact OR = `25.11`**, **`p = 2.72e-5`**). Every macron `¯` (`3/3`) and dot `.` (`2/2`) flanks a `len <= 3` span.
- **Inline-Letter Collocation Dichotomy (`1,000` Shuffles across `483` Slots):** Inline letters lack vowels `{e, i, o, u}` and show extreme fixed multi-digit collocation—**left 3-digit IoC = `0.066667`** (`z = +8.9125, p = 0.000999`, e.g., `512n` ×3, `010m/a` ×3, `400n` ×2) and **right 3-digit IoC = `0.038095`** (`z = +4.8241, p = 0.008991`, e.g., `n080` ×2)—whereas diacritics show `right3_IoC = 0.0000` (`left3 z = +2.2586, p = 0.028971`).

### 4.3 `Run_L2R_2d` Backbone & Synthetic Calibration (`DIAGNOSED WALL`)
Marker-reset left-to-right 2-digit pairing (`Run_L2R_2d`, $N=231, V=63$) maximizes 2-digit IoC (**`0.022021`**, `500`-shuffle **`z = +9.6608`**, $p = 0.001996$), aligns repeated spans (`5124015`, `1508`, `4190`, `740`) to `run_local_parity == 0`, and achieves `96.0%` type / `97.7%` token overlap between odd-starting runs and even-baseline pairs (vs. `88.0%` / `88.6%` for `Run_R2L_2d`). Under `200`-shuffle 16th-century Italian 2/3-gram + KL SA (`8` restarts × `25,000` steps), `Run_L2R_2d` reaches **`z = +3.1015`** (`p = 0.004975`; `obs = -2.432804` vs `-2.539087 ± 0.034268`), yet yields unintelligible phoneme salad—and the matched-dimension clean synthetic control **`synth_hom63_231`** ($N=231, V=63, z = +2.9642, p = 0.009950$) recovers only **`26.0%`** (`0.2597`) character accuracy, confirming `birago_1571` remains an unbreakable **`DIAGNOSED WALL`**.

---

## Chapter 5: `manchester_1783` Conditional Trigger Evaluation (`manchester_1783_triggered = false`)

**Status Badge:** `DIAGNOSED WALL`  
**Audit Source:** `phase2_sibling_search.json`, `targets/manchester_1783/analysis_result.json`

Under `SPEC.md`, deep Phase 2 work on `manchester_1783` (`M-1536`, `N=174, V=143, IoC=0.002525`) was strictly conditioned on M0 uncovering a verified 1783 sibling dispatch or Foreign Office keybook (`manchester_1783_triggered`). Based on `29` live archival queries logged in `phase2_sibling_search.json`, **`manchester_1783_triggered = false`**:
1. **DECRYPT (`Manchester` 15 hits; `Stepney` 1 hit `R2864`):** Return exclusively 1697–1737 Yale Beinecke `Osborn fc37` correspondence (1st Duke of Manchester and George Stepney, 1702)—**zero** hits in 1782–1784.
2. **DECRYPT British Library Keys (`BL Add MS 32257`, `32263`, `32270`):** `BL Add MS 32257` records `R9047` (1782), `R9048` (1783, *"With calculations"*), and `R9049` (1784) lack correspondent/dispatch attribution to Manchester or Stepney; `BL Add MS 32263` (`R7683–R7687`) holds intercepted French/Sardinian keys (Luzerne, Rochambeau, Cordon, Castries); and `Fitzherbert` (`R7969–R7970`) is 1785 `BL Add MS 32270`.
3. **UK TNA Discovery API (`FO 27/6–10`, `FO 64/4–6`):** Confirms volume-level correspondence series `FO 27/6–10` (`C245183–C245187`, 1783 Duke of Manchester) and `FO 64/4–6` (`C1999289–C1999291`, 1782–1784 Sir John Stepney) with **`0` item-level children** and no verified sibling cipher text or keybook (`"FO 27" Manchester 1783` and `"Sir John Stepney" 1783` returned `0` hits; `"Duke of Manchester" 1783` returned only `FO 93/99/2` `C3980176`).
4. **Clements Library & Cipherbrain:** `umich-wcl-M-1536man` returned HTTP `403` WAF; Cipherbrain (HTTP `200`) holds only the already-analyzed single 20 Sep 1783 letter.

---

## Chapter 6: Verified Archival Citation Registry & Reproducibility Manifest

### 6.1 Verified Archival URLs & Live HTTP Status Log (`phase2_sibling_search.json`, UTC `2026-12-14T14:58:55Z..14:59:49Z`)

| Target | Shelfmark / Source ID | Verified URL | HTTP Status | Verification Summary |
|---|---|---|---:|---|
| `baner_1640` | `DECRYPT R4103` (`Chifferklaver_låda_II_1`) | `https://de-crypt.org/decrypt-web/RecordsView/4103?showdetail=` | `200` | `1635–1641` Oxenstierna/Banér key (`PDF`s inspected) |
| `baner_1640` | `DECRYPT R4173` (`Chifferklaver_låda_II_56`) | `https://de-crypt.org/decrypt-web/RecordsView/4173?showdetail=` | `200` | `1640` Oxenstierna/Banér key (`PDF`s inspected) |
| `baner_1640` | `DECRYPT R4266` / `R4268` | `https://de-crypt.org/decrypt-web/RecordsView/4266?showdetail=` | `200` | `1640` Oxenstierna/Banér keys (`filesrv` PDFs gated `forbidden.png`) |
| `baner_1640` | `DECRYPT R4325` (`Chifferklaver_låda_II_152`) | `https://de-crypt.org/decrypt-web/RecordsView/4325?showdetail=` | `200` | `1640` *"Kansler"* key w/ `673–862` particle table (`PDF`s inspected) |
| `baner_1640` | `DECRYPT R4332` (`Wandersleben 1637`, R1-excl.) | `https://de-crypt.org/decrypt-web/RecordsView/4332?showdetail=` | `200` | `1637` Oxenstierna letter (`PDF`s inspected; excluded from targets) |
| `baner_1640` | `APUG 568 f. 239r-v` (Cipherbrain 2019) | `https://scienceblogs.de/klausis-krypto-kolumne/2019/06/02/an-unsolved-encrypted-letter-from-the-17th-century/` | `200` | Philip Neal transcription & `APUG 568, f. 239r-v` provenance |
| `baner_1640` | Riksarkivet NAD | `https://sok.riksarkivet.se/nad` | `200` | Portal verified (automated `Sokord` triggers anti-bot captcha) |
| `sp53_16_78_79` | `DECRYPT R3880` / `R3881` (`SP 53/16` 78 & 79) | `https://de-crypt.org/decrypt-web/RecordsView/3880?showdetail=` | `200` | Both `status=4`, `1585`, French cleartext; `R3871,3876,3878,3879` checked |
| `sp53_16_78_79` | `TNA SP 53/16` (`C3828776`) & `SP 53/22` (`C3828782`) | `https://discovery.nationalarchives.gov.uk/API/records/v1/details/C3828776` | `200` | Volume-level TNA entries (`children_count = 0`) |
| `sp53_16_78_79` | Cryptiana `mary3.htm`, `SP53_16_78/79.txt` | `https://cryptiana.web.fc2.com/code/mary3.htm` | `200` | Tempest/Barret provenance & raw transcriptions verified |
| `van_gelder_1809` | `DECRYPT R1469` / `R1470` | `https://de-crypt.org/decrypt-web/RecordsView/1469?showdetail=` | `200` | `1809` Röell → Van Dedem (`[transc]` gated; `has_dec=false, has_key=false`) |
| `van_gelder_1809` | `DECRYPT R2053, R1947, R1948, R2120, R2121, R2131, R2134, R2141` | `https://de-crypt.org/decrypt-web/RecordsView/2053?showdetail=` | `200` | 1776–1793 States-General/Constantinople 3-/4-digit tradition |
| `van_gelder_1809` | `DECRYPT R1033, R1035, R1895` | `https://de-crypt.org/decrypt-web/RecordsView/1035?showdetail=` | `200` | S.E. Croiset 1799/1803 $\le 3$-digit tradition (structurally excluded) |
| `van_gelder_1809` | `NL-HaNA 1.02.04` (misattribution check) | `https://www.nationaalarchief.nl/onderzoeken/archief/1.02.04` | `200` | Confirmed F. van Schonenberg (1678–1716), not Legatie Turkije |
| `van_gelder_1809` | `NL-HaNA 1.02.20/invnr/804` & keys `17, 164, 628, 686, 785` | `https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/804` | `200` | True Legatie Turkije fond (`174` scans) + 5 digitized keybook items |
| `van_gelder_1809` | `NL-HaNA 2.01.08/invnr/348` | `https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/348` | `200` | Van Dedem (to 7 Feb 1809) → Testa (from 24 Feb 1809), `508` scans |
| `van_gelder_1809` | Cipherbrain Van Gelder 2013 | `https://scienceblogs.de/klausis-krypto-kolumne/2013/08/08/top-25-der-ungelosten-verschlusselungen-platz-10-das-van-gelder-kryptogramm/?all=1` | `200` | Karl de Leeuw transcription of `inv. 804` |
| `birago_1571` | Cryptiana `nevers.htm` & `unsolved.htm` | `https://cryptiana.web.fc2.com/code/nevers.htm` | `200` | `BnF fr. 3251`, `fr. 4702` (1570–71), `fr. 3251 no. 87` (1572) context |
| `birago_1571` | `BnF Gallica btv1b9060248g` (`fr. 3251 f. 119/120`) | `https://gallica.bnf.fr/ark:/12148/btv1b9060248g/f120.item` | `403` | Automated request blocked by Gallica bot protection |
| `birago_1571` | `BnF Archives et Manuscrits cc504266` & SRU API | `https://archivesetmanuscrits.bnf.fr/ark:/12148/cc504266` | `200` | Nevers/French cipher collection & catalogue SRU records |
| `birago_1571` | `DECRYPT R9438, R9445, R9457` (`BnF fr. 3619, 3621, 3623`) | `https://de-crypt.org/decrypt-web/RecordsView/9438?showdetail=` | `200` | Later 1591–1592 Birago–Nevers records |
| `manchester_1783` | Clements `umich-wcl-M-1536man` | `https://quod.lib.umich.edu/c/clementsmss/umich-wcl-M-1536man` | `403` | Automated request blocked by Clements Library WAF |
| `manchester_1783` | `DECRYPT R2864, R9047–R9049, R7683` | `https://de-crypt.org/decrypt-web/RecordsView/9048?showdetail=` | `200` | 1702 Osborn `fc37` & unattributed `BL Add MS 32257` / `32263` |
| `manchester_1783` | `TNA FO 27/6–9` & `FO 64/4–6` (`C245183–86`, `C1999289–91`) | `https://discovery.nationalarchives.gov.uk/API/records/v1/details/C245183` | `200` | Volume-level diplomatic series (`children_count = 0`) |
| `manchester_1783` | Cipherbrain Manchester Cryptogram | `https://scienceblogs.de/klausis-krypto-kolumne/the-manchester-cryptogram/` | `200` | Single 20 Sep 1783 letter; no sibling dispatch |

### 6.2 Verified Reproducibility File Manifest (Existing Paths on Disk)
All source scripts, cached archival logs, verification outputs, and reports reside exclusively under `.\`:
- **Primary Deliverables:**
  - `.\phase2_deep_dive_report.md` *(this report)*
  - `.\overnight_cryptanalysis_briefing.md` *(Phase 2-synchronized briefing)*
- **Root Audit, Search & Verification Files (`scratch\overnight_ciphers\`):**
  - `.\scratch\overnight_ciphers\verify_all.py`
  - `.\scratch\overnight_ciphers\verification_summary.json`
  - `.\scratch\overnight_ciphers\briefing_verification.json`
  - `.\scratch\overnight_ciphers\phase2_gate1_audit.json`
  - `.\scratch\overnight_ciphers\phase2_sibling_search.py`
  - `.\scratch\overnight_ciphers\phase2_sibling_search.json`
  - `.\scratch\overnight_ciphers\phase2_archive_cache\archive_details_snapshot.json`
- **Per-Target Phase 1 & Phase 2 Artifacts (`scratch\overnight_ciphers\targets\`):**
  - `targets\baner_1640\`: `raw_letter.txt`, `ciphertext_tokens.txt`, `metadata.json`, `solve_baner.py`, `phase2_baner_audit.py`, `phase2_baner_audit.json`, `key_table.json`, `aligned_tokens.json`, `recovered_plaintext.txt`, `analysis_result.json`, `report_section.md`, `phase2_report_section.md`
  - `targets\sp53_16_78_79\`: `SP53_16_78.txt`, `SP53_16_79.txt`, `metadata.json`, `analyze_sp53.py`, `analysis_result.json`, `report_section.md`, `phase2_sp53_deep.py`, `phase2_sp53_deep.json`, `phase2_report_section.md`
  - `targets\van_gelder_1809\`: `raw_ciphertext.txt`, `metadata.json`, `analyze_van_gelder.py`, `analysis_result.json`, `report_section.md`, `phase2_van_gelder_deep.py`, `phase2_van_gelder_deep.json`, `phase2_report_section.md`
  - `targets\birago_1571\`: `raw_ciphertext.txt`, `metadata.json`, `analyze_birago.py`, `analysis_result.json`, `report_section.md`, `phase2_birago_deep.py`, `phase2_birago_deep.json`, `phase2_report_section.md`
  - `targets\manchester_1783\`: `raw_letter.txt`, `ciphertext_tokens.txt`, `metadata.json`, `analyze_manchester.py`, `analysis_result.json`, `report_section.md`
- **Downstream Phase 2 Verification & Gate 2 Deliverables (Scheduled Post-M5):** `verify_phase2.py`, `verification_phase2_summary.json`, `phase2_rubric_audit.json`.
- **Workspace Cleanliness Attestation:** Zero files were created, modified, or deleted inside `<external-workspace>` (`git status --porcelain` SHA-256 = `d475ec1b2585feb563c46747e82a21b17edcdd0b0af65178f58cfc7083dfc115`).
