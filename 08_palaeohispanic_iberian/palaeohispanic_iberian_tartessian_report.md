# Track 8 — Pre-Roman Spain: Computational Epigraphy of Iberian, Celtiberian, Tartessian & Lusitanian

> [!IMPORTANT]
> **Independent Zero-Dependency Verification:** `OVERALL_VERIFICATION_PASS: True (7/7)` via [verify_palaeohispanic.py](scripts/verify_palaeohispanic.py) ([independent_palaeohispanic_verification.json](data/independent_palaeohispanic_verification.json)). Every comparative claim was gated on blind held-out splits, 10,000-trial permutation nulls, Bonferroni correction, and **4 unrelated negative-control outgroups** (Finnish, Japanese, Swahili, Quechua).

---

## Executive Summary

We assembled, audited, and analyzed **1,815 authentic, deduplicated Pre-Roman Iberian Peninsula inscriptions** spanning all four major Palaeohispanic linguistic corpora:
- **1,580 Iberian** inscriptions (Hesperia Databank, incl. **141 lead commercial plaques** and **35 Ionian-Greek-script Greco-Iberian** texts),
- **155 Celtiberian** inscriptions (Hesperia — Indo-European Celtic positive control written in the exact same semi-syllabary),
- **55 pure Tartessian / Southwest** stelae (live King's College London / University of Wales **AEMAP** database), and
- **25 Lusitanian** inscriptions (live **Hesperia** query — non-Celtic Indo-European Western Hispanic control).

Four flagship scientific results emerged:
1. **Four Critical Corpus-Hygiene Catches:** Purged **14 modern forgeries (`*FALSA*`)** from Hesperia, excluded `dual_system_dataset.csv`'s **222× chunked duplication** (`Z.09.03` repeated 222 times), purged **13 leaked Celtiberian records** from AEMAP's `Palaeohispanic` facet, and sanitized **HTML/editorial contamination** (`<p>`, `<sup>`, `&nbsp;`, `&lt;`, Spanish *palimpsesto/aspa*) that had spuriously injected 8 `/p/` characters into Iberian and 53 `/p/` characters into Tartessian — restoring **true `0.00%` `/p/`** in both Iberian (`0/17,352`) and Tartessian (`0/1,191`).
2. **Iberian Sound System, Voicing Collapse & North→South Dialect Cline:** Levantine `DUAL` script recovers **70.8%** of Greco-Iberian's Ionian-Greek voicing (`37.5%` vs `52.9%`, `OR = 98.0, z = 25.13, p = 2.22×10⁻¹⁶³` over `NO DUAL` `0.61%`), matching Greco-Iberian 1-to-1 on front vowels (`ge/ke = 49.7%`, `gi/ki = 56.6%`) while under-dualizing back-vowel `ku/gu = 7.1%` ($\chi^2 = 60.72, p = 2.05\times 10^{-12}$). Diachronically, `DUAL` is **82.3 years earlier** (`-230.8 BCE` vs `-148.5 BCE`, Mann-Whitney $p = 3.66\times 10^{-56}$), collapsing century by century from **`63.6%` (4th c. BCE) → `1.4%` (1st c. BCE)** while Celtiberian shows zero decline ($p = 0.104$). Geographically, `r/(r+ŕ)` increases monotonically North→South (`40.0% → 43.5% → 46.9% → 55.9%`, Spearman $\rho = -0.1926, p = 2.34\times 10^{-5}$).
3. **Iberian Grammar, Zero-Leakage *Turma Salluitana* (89 BCE) Name Classifier & 141 Lead-Plaque (`PLOMO`) Commercial Algebra:** Unsupervised morphology induces 39 productive suffixes that generalize blind to unseen held-out words ($z = +11.73, p = 0.001$; full compression `13.82%`, $z = +36.78$). A **zero-leakage bipartite EM name model** trained purely on Iberian epigraphy (never seeing a single Roman cavalryman's name) blindly identifies the 47 indigenous names on the 89 BCE Bronze Tablet of Ascoli (*Turma Salluitana*) at **ROC-AUC `0.8454` ($z = +8.16$)** vs all 1,068 negatives and **`0.9536` ($z = +9.82$)** vs 4 outgroups. On the 141 lead commercial plaques, **`śalir`** ("silver/value-unit") is **100% PLOMO-exclusive** (`16/141` vs `0` stone / `0` pottery, $p = 1.02\times 10^{-17}$), locks with personal names + numerals (`OR = 11.60, p = 4.24×10⁻⁵`) with tallies immediately following (`+1/+2` tokens, $p = 0.0241$), and **`iunstir`** locks to the opening two tokens ($z = +3.80, p = 0.0013$).
4. **Two Century-Old Kinship Debates Quantitatively Adjudicated:**
   - **Basque–Iberian Paradox Solved:** The Orduña/Ferrer **Iberian–Basque numeral homology** (`1–8, 10, 20`) clears every permutation null, random-word null, sensitivity subset, and all 4 outgroups at **`z = +6.21` to `+11.63` (Bonferroni $p \le 0.0008$)**, backed by **18.37× enrichment on lead plaques** ($p < 10^{-8}$) and **5 attested vigesimal/decimal compound numeral chains** (`abaŕgeborste` 10+5, `oŕkeiabaŕa` 20+10 next to `śalir`, `oŕkeikelaur` 20+4, `oŕgeiŕur` 20+3). Iberian also shares Basque's exact 5-vowel profile (`#1` closest of 12 languages, `JSD = 0.0087 bits`), `0.00%` `/p/`, and `95.51%` Vasconic sonorant/sibilant word-final consonants (vs Celtiberian `45.05% -m`, $p = 8.49\times 10^{-123}$). **Yet outside numerals and 3 consensus stems (`śalir/zilar`, `ekiar/egin`, `iltir/iri`), the unaligned top-50 Iberian corpus vocabulary FAILS to beat the Finnish outgroup (`0.5785` vs `0.5979`)** — quantitatively capturing the exact boundary between deep areal *Sprachbund* / numeral borrowing vs. transparent lexical kinship.
   - **John T. Koch's "Tartessian = Celtic from the West" Falsified Under Blind Controls:** Once leaked Celtiberian records and HTML artifacts are removed, **93.8% (`45/48`)** of Koch's Celtic root hits in Tartessian come strictly from circular stems Koch extracted from Tartessian itself (`narke, bar, tero, bant, kalt, ali`). Non-circular Proto-Celtic collapses to **3 hits** (`z = +0.47` vs Iberian, beaten by Japanese, Swahili, and Quechua). On unsegmented *scriptio continua*, Tartessian is **2.2× closer to non-IE Iberian than to Celtiberian** on 3-grams (`0.441 [0.362–0.447]` vs `0.198 [0.140–0.260]`) and shares Iberian's `98.15%` Vasconic word-final consonants with `0.0% -m` ($p = 0.727$). Even using Koch's **own AEMAP word segmentation**, Tartessian has **`0/205` (`0.0%`) exact Celtiberian matches** (vs `19/205` Iberian) and a **32.7–38.1%** Celtic-ending rate that is **statistically indistinguishable from greedy-chopping non-IE Iberian (`30.2–35.1%`, $p > 0.16$)** — quantifying a **`2.80×` *petitio principii* inflation factor** from free segmentation of space-less text.

---

## 1. Phase 0 — Corpus Hygiene & Data-Leakage Audit

Script: [build_clean_corpus.py](scripts/build_clean_corpus.py) | Audit Ledger: [corpus_hygiene_audit.json](data/corpus_hygiene_audit.json)

| Corpus / Source | Raw Rows | Purged Contamination | Clean Unique Authentic Texts | Tokens / Chars |
| :--- | :---: | :--- | :---: | :---: |
| **Iberian** (Hesperia) | 1,600 | `14` `*FALSA*` forgeries (across Hesperia); `4` long-text duplicates; `121` editorial/HTML notes (`aspa, palimpsesto, &lt;`) | **1,580** (`141` PLOMO, `35` Greco-Iberian, `55` Meridional, `1,485` Levantino) | `4,672` all / `3,332` raw complete / `2,576` sanitized |
| **Celtiberian** (Hesperia) | 161 | `dual_system_dataset.csv` 222× chunking excluded (`Z.09.03` repeated 222×) | **155** (IE Celtic positive control) | `1,549` tokens |
| **Tartessian** (AEMAP) | 68 | **`13` leaked Celtiberian inscriptions purged**; `11/55` stelae HTML-sanitized (`53` spurious `p` + `2` `d` from `<p>/<sup>/&nbsp;`) | **55** pure SW stelae | `1,191` sanitized raw / `1,031` collapsed signs |
| **Lusitanian** (live Hesperia) | 25 | None (native-only subset also audited without Latin votive boilerplate) | **25** (Western IE non-Celtic control) | `309` tokens |
| **Synthetic Rows** | — | **`0` allowed** | **0** | — |

---

## 2. Specialist 1 — Phonotactics, Dual-Signary Voicing & Dialect Geography

Script: [specialist1_phonotactics_geography.py](scripts/specialist1_phonotactics_geography.py) | JSON: [specialist1_phonotactics_geography.json](data/specialist1_phonotactics_geography.json)

### 2.1 Greco-Iberian Ground Truth & Levantine Dual-Signary Voicing
- **Greco-Iberian (`n = 35`):** Ionian-Greek alphabet directly marks voicing: `d/(d+t) = 32/56 (57.1%)`, `g/(g+k) = 31/63 (49.2%)`, combined **`63/119 (52.9%)`**.
- **Levantine `DUAL` (`n = 399`) vs `NO DUAL` (`n = 1,078`):** `DUAL` reaches `37.5%` combined voicing (`d/t = 36.6%`, `g/k = 38.6%`) vs `NO DUAL` `0.61%` (**OR = `98.0`, $z = 25.13$, Fisher $p = 2.22\times 10^{-163}$**), recovering **`70.8%`** of Greco-Iberian voicing (and statistically indistinguishable from Greco-Iberian on velars, $p = 0.133$).
- **Why `DUAL` misses 29% of voicing:** Syllabogram-level breakdown exposes massive vowel-conditioned heterogeneity ($\chi^2 = 60.72, p = 2.05\times 10^{-12}$): front-vowel duals match Greco-Iberian cleanly (`ge/ke = 49.7%`, `gi/ki = 56.6%`, `de/te = 46.7%`, `go/ko = 45.5%`), whereas back-vowel **`ku/gu` (`7.1%`, 4/56)** and `ka/ga` (`24.4%`) were rarely dualized.
- **Century-by-Century Collapse of `DUAL`:** Levantine `DUAL` averages **`-230.8 BCE`** vs `NO DUAL` **`-148.5 BCE`** (82.3 years earlier; Mann-Whitney $p = 3.66\times 10^{-56}$, Spearman $\rho = -0.4374, p = 4.53\times 10^{-62}$): **55.0% (≤5th c.) → 63.6% (4th c.) → 44.4% (3rd c.) → 18.8% (2nd c.) → 1.4% (1st c. BCE)**. Control **Celtiberian** shows no early-DUAL decline ($p = 0.104$), confirming an Iberian-specific orthographic simplification.

### 2.2 Vasconic Typological Fingerprint Across Pre-Roman Iberia & Outgroups

| Corpus / Language | `/p/` Rate | Initial `r-/ŕ-` | Initial `CC-` | 5-Vowel JSD vs Iberian (bits) | Word-Final Vasconic `{n,r,ŕ,s,ś,l}` | Word-Final `-m` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Iberian** (sanitized) | **`0.00%`** (`0/17,352`) | `1.98%` | `5.01%` | `0.0000` | **`95.51%`** | `2.48%` |
| **Basque** (benchmark) | `0.30%` | `0.00%` | `0.00%` | **`0.0087` (#1 closest!)** | `85.29%` | `0.00%` |
| **Tartessian** (sanitized) | **`0.00%`** (`0/1,191`) | `7.52%` | — | `0.0159` (#2 closest) | **`98.15%`** ($p=0.727$ vs Ib.) | **`0.00%`** |
| **Celtiberian** (IE Celtic) | `0.00%` | `1.96%` | — | `0.0447` | **`46.94%`** ($p=8.49\times 10^{-123}$) | **`45.05%`** |
| **Lusitanian** (IE native) | **`1.59%`** ($p=2.85\times 10^{-18}$) | `4.87%` | `9.86%` | `0.0305` | **`38.10%`** ($p=1.79\times 10^{-22}$) | **`50.00%`** |
| **Latin** (control) | `2.67%` ($p=1.55\times 10^{-17}$) | — | — | `0.0576` | `79.63%` | `12.96%` |

### 2.3 Spatio-Temporal Dialect Geography
- Across 4 GPS zones (`Z1` Languedoc-Girona $\ge 41.8^\circ$ to `Z4` Murcia-Andalusia $< 38.5^\circ$), overall Iberian orthography is highly uniform (global 4-zone JSD = `0.0073 bits`, n.s. due to `Z4` small $n$), yet **every pairwise contrast among the 3 densely attested zones (`Z1, Z2, Z3`) is significant** even after voicing-neutralization (`perm p = 0.0001` to `0.0074`).
- **`r/(r+ŕ)` North→South Cline:** `40.0% → 43.5% → 46.9% → 55.9%` (continuous latitude Spearman $\rho = -0.1926, p = 2.34\times 10^{-5}$; Levantine-only $p = 3.30\times 10^{-5}$).
- **Regional Morpheme Shifts (10,000 inscription-level permutations):** `-ban` substrate depletes in the North (`Z1 17.6/1k` vs `Z2–Z4 53.5–74.1/1k`, `perm p = 0.00010`), `-ar` peaks in Ebro/Levant (`perm p = 0.0145`), and `-mi` peaks on Northern Catalan/Languedoc pottery (`asymp p = 0.0147`, `perm p = 0.0566`).

---

## 3. Specialist 2 — Unsupervised Morphology, *Turma Salluitana* & 141 Lead Plaques

Script: [specialist2_morphology_plomo.py](scripts/specialist2_morphology_plomo.py) | JSON: [specialist2_morphology_plomo.json](data/specialist2_morphology_plomo.json)

### 3.1 Held-Out Unsupervised Suffix Induction
- Trained strictly on 80% of Iberian documents (`1,267` docs), stem-sharing induced **39 productive suffixes** (`432` bare+suffix pairs vs char-shuffled null `96.75 ± 9.12`, **$z = +36.77, p = 0.001$**).
- **Blind 20% Held-Out Generalization (`285` unseen types):** `32/285 (11.23%)` stripped via train-induced suffixes directly onto attested train stems vs null `5.80 ± 2.23` (**$z = +11.73, p = 0.001$**); full-corpus vocabulary compression `1,874 → 1,615` stems (`13.82%` vs null `2.42%`, **$z = +36.78$**).
- **Validated Iberian Suffixes ($p = 0.001$):** `-ban` ($z = +34.71$), `-mi` ($+28.22$), `-baś` ($+22.16$), `-ike` ($+19.04$), `-r/-ŕ` ($+18.36$), `-te` ($+17.87$), `-ke` ($+16.85$), `-ar` ($+16.82$), `-ten` ($+16.58$), `-ai` ($+11.59$), `-n` ($+10.88$), `-ka` ($+10.57$), `-ko` ($+7.90$), `-ir` ($+6.67$), `-en` ($+5.55$ multi). *(Honest absences: `-sken` is strictly numismatic; `-yi` is transcribed `-i/-ai` in Hesperia; `-k` does not beat 1-char collision null.)*

### 3.2 Zero-Leakage Blind *Turma Salluitana* (89 BCE) Bipartite Name Classifier
A 10-round unsupervised EM bipartite-compound model trained **exclusively on Hesperia Iberian epigraphy** (0 Latin *Turma* names and 0 Untermann lists used in training) recovered **54/154 (`35.1%`)** of Untermann's canonical name elements automatically and blindly separated the **47 indigenous cavalrymen's names on the 89 BCE Bronze of Ascoli (`CIL I² 709`)**:

| Negative Control Set | Raw Folded ROC-AUC | Permutation $z$ | Length-Matched ($\ge 6$) ROC-AUC |
| :--- | :---: | :---: | :---: |
| **Pooled All Negatives (`n = 1,068`)** | **`0.8454`** | **`+8.16`** ($p = 0.001$) | **`0.7682`** ($z = +5.97$) |
| **Pooled 4 Outgroups (`n = 292`)** | **`0.9536`** | **`+9.82`** ($p = 0.001$) | **`0.8632`** ($z = +6.52$) |
| Quechua / Swahili / Japanese / Finnish | `0.976 / 0.963 / 0.957 / 0.919` | `+9.12` to `+7.52` | `0.965 / 0.908 / 0.782 / 0.756` |
| **Latin Lexicon (`n = 75`)** | **`0.8892`** | **`+7.15`** ($p = 0.001$) | `0.7842` |
| **Celtiberian Corpus (`n = 679`)** | **`0.7970`** | **`+6.89`** ($p = 0.001$) | `0.7616` |
| **Iberian Non-Name Formula Words (`n = 22`)** | **`0.7524`** | **`+3.44`** ($p = 0.001$) | — |

Blind zero-shot decompositions included `Arbiscar → arbis+kar` (0 edits), `Belesiar → beles+iar` (0 edits), `Illurtibas → iltur+tibas`, `Balciadin → balke+atin`, `Adingibas → atin+tibas`, and `Sanibelser → sani+beles`.

### 3.3 3-Genre Grammar & 141 Lead-Plaque (`PLOMO`) Commercial Algebra
- **Strict Length-Controlled Token-Level Genre Signatures (BH-FDR `< 0.001`):**
  - **`PLOMO` (Commercial Lead Plaques, `n = 141`):** **`śalir`** (`16/141` vs `0` stone / `0` pottery, doc $p = 1.02\times 10^{-17}$, token $q = 3.25\times 10^{-8}$), **`iunstir`** (token $q = 9.72\times 10^{-6}$), **`baites`** ($q = 2.37\times 10^{-4}$), **tally strokes** ($q = 1.25\times 10^{-8}$), numerals `abaŕ` / `borste-sisbi-sorse-sei` ($q \le 1.64\times 10^{-3}$), and commercial case/verbal suffixes **`-ir` ($p = 2.12\times 10^{-17}$), `-ka` ($p = 1.17\times 10^{-9}$), `-ai` ($p = 1.92\times 10^{-9}$), `-ke` ($p = 1.02\times 10^{-4}$)**.
  - **`PIEDRA` (Stone Tombstones, `n = 208`):** **`eban`** ($q = 6.73\times 10^{-6}$), **`seltar/siltar`** ($q = 5.49\times 10^{-4}$), `neitin`, `-ko`, `-ban`.
  - **`CERAMICA` (Pottery Ownership/Maker Marks, `n = 1,197`):** **`-mi`** possessive (`33.4/1k` vs `3.8/1k` PLOMO, $q = 1.26\times 10^{-6}$), **`ekiar`** "made" ($q = 2.98\times 10^{-4}$), `ban`, `-baś`.
- **Lead-Plaque Commercial Template (`[iunstir ...] + [NAME ...] + śalir + [TALLY/NUMERAL]`):**
  - **`iunstir` Opening Lock:** `8/13` strict occurrences sit in the first two tokens (`pos <= 1`, **$z = +3.80, p = 0.0013$**; `pos == 0`: $p = 0.0331$).
  - **`śalir` Ledger Lock:** Across 141 plaques, `śalir` co-occurs with BOTH a bipartite personal name and a numeral/tally (`13/16` vs `34/125`, **OR = `11.60`, $p = 4.24\times 10^{-5}$**), and within-plaque 10,000-trial permutations prove tally strokes/numerals follow immediately within `+2` tokens after `śalir` ($p = 0.0241 / 0.0313$).
  - **5-Fold CV Genre Classifier (lexical/suffix features only, length-controlled `>= 3` tokens, `n = 241`):** L2-Softmax **Macro-F1 = `0.587` (`PLOMO F1 = 0.734`)**, Balanced MNB **$z = +5.74, p = 0.001$**.

---

## 4. Specialist 3 — 3-Channel Negative-Control Comparative Sieve

Script: [specialist3_comparative_sieve.py](scripts/specialist3_comparative_sieve.py) | JSON: [specialist3_comparative_sieve.json](data/specialist3_comparative_sieve.json)

### 4.1 Channel A — The Basque–Iberian Numeral Homology (PASSES All Controls)
*(Positive control calibration on Proto-Celtic vs Latin: numerals ASJP $z = +7.07$, core lexicon $z = +13.45$, $p = 0.0001$.)*

| Target Language (10 Slots: `1–8, 10, 20`) | ASJP-Lev Score | Slot-Perm $z$ (Bonf ×8) | Rand-Iberian-Word $z$ | Dolgopolsky-CV Score | Dolgo Perm $z$ (Bonf ×8) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Modern Basque** | **`0.7942`** | **`+6.58`** (`0.0008`) | **`+11.63`** (`0.0008`) | **`0.8125`** | **`+6.44`** (`0.0008`) | **STRONG PASS** |
| **Proto-Basque (Trask/Michelena)** | **`0.7531`** | **`+6.58`** (`0.0008`) | **`+11.04`** (`0.0008`) | **`0.7942`** | **`+6.21`** (`0.0008`) | **STRONG PASS** |
| Proto-Celtic (IE control) | `0.3806` | `+3.07` (`0.0120`) | `+1.68` (FAIL) | `0.2083` | `+0.86` (FAIL) | FAIL |
| Latin (IE control) | `0.3896` | `+3.11` (`0.0192`) | `+2.27` (FAIL) | `0.2642` | `+1.71` (FAIL) | FAIL |
| Finnish (outgroup) | `0.2946` | `+0.54` (FAIL) | — | `0.2390` | `+0.69` (FAIL) | FAIL |
| Japanese (outgroup) | `0.2692` | `-0.70` (FAIL) | — | `0.0825` | `-0.79` (FAIL) | FAIL |
| Swahili (outgroup) | `0.3978` | `+2.45` (`0.055` FAIL) | `+0.74` (FAIL) | `0.2417` | `+1.14` (FAIL) | FAIL |
| Quechua (outgroup) | `0.3123` | `+0.54` (FAIL) | — | `0.1600` | `-0.72` (FAIL) | FAIL |

- **Direct Hesperia Epigraphic Verification:** Non-`ban/bin` numeral variants are **`18.37×` enriched on `PLOMO` lead plaques ($p < 10^{-8}$)**, with **5 attested vigesimal/decimal compound chains**: `abaŕgeborste` (10+5, `GI.15.04`), `oŕkeiabaŕa` (20+10 next to `śalir`, `CS.21.06`), `oŕkeikelaur` (20+4, `HU.01.01`), `oŕgeiŕur` (20+3, `B.22.02`), and `oŕgeiabaŕ...` (20+10, `V.06.009`). Sensitivity subsets (excluding `1/6`, standalone-only 7 slots, compound-core 7 slots) ALL clear Bonferroni $p \le 0.0032$. *(Honest caveat: 3 of 10 stems occur only inside compounds/variants in Hesperia, and numeral homology alone cannot separate genetic inheritance from deep prehistoric trade/substrate borrowing.)*

### 4.2 Channel B — Core Lexicon Ceiling (The Basque–Iberian Paradox Quantified)
- **Strict 4 Consensus Non-Anthroponym Stems** (`iltir`=city, `śalir`=silver, `ekiar`=make, `seltar`=tomb): Basque **passes ASJP** (`0.5704` vs best outgroup Finnish `0.3220`; `z = +3.48, Bonf7 = 0.0021`), but **fails Bonferroni on Dolgopolsky** (`z = +2.40, Bonf7 = 0.0847`, driven by `seltar/hilobi` mismatch and small $N = 4$). Adding `eban` fails both metrics.
- **Unaligned Top-50 Frequent Non-Name Iberian Corpus Stems:** Basque (`0.5785`) **FAILS to beat the Finnish outgroup (`0.5979`)** on ASJP and scores $z = +0.82$ (`Bonf7 = 1.000`) on Dolgopolsky.
- **Verdict:** Quantifies the classic **Basque–Iberian paradox** — massive vigesimal numeral + phonological convergence (`śalir/zilar`, `ekiar/egin`, `iltir/iri`), but **zero broad unaligned lexical transparency**.

### 4.3 Channel C — Blind Audit of John T. Koch's "Tartessian = Celtic from the West" (`55` Pure AEMAP Stelae)

| Independent Test (on 55 Pure, HTML-Sanitized Tartessian Stelae) | Observed Result | Negative Control / Null Comparison | Verdict |
| :--- | :---: | :---: | :---: |
| **Unsegmented 3-gram Cosine** (collapsed *scriptio continua*) | **Iberian `0.441 [0.362–0.447]`** vs **Celtiberian `0.198 [0.140–0.260]`** | Non-overlapping 95% bootstrap CIs (`2.2×` closer to non-IE Iberian than Celtic!) | **NEGATIVE for Celtic** |
| **Unsegmented Sliding-Window Roots** (Koch 49 roots → 39 non-circular) | **`45/48` (`93.8%`) circular** (`narke, bar, tero, bant, kalt, ali`); **non-circular = `3` hits** | Iberian mean `2.3` ($z = +0.47$, `Bonf12 = 0.36`); beaten by Japanese (`6`), Swahili (`5`), Quechua (`4`) | **CIRCULAR / NOISE** |
| **Koch's Own Segmented Tokens (`205` tokens)** — Exact Corpus Overlap | **Celtiberian = `0/205` (`0.0%`)** | **Iberian = `19/205` (`9.3%`)** | **NEGATIVE for Celtic** |
| **Koch's Segmented Non-Circular Celtic Roots** | **`1/205` (`0.5%`)** | Worse than random-chopping Tartessian (`0.6%`, $p = 0.385$) & greedy-chopping Iberian (`0.7%`, $p = 0.641$) | **NEGATIVE for Celtic** |
| **Koch's Segmented Celtic Endings vs Greedy-Chop Non-IE Iberian** | Full `38.1%` / Non-circ `32.7%` | Greedy-chopping non-IE Iberian gives **`35.1%` / `30.2%`** ($p = 0.164 / 0.186$, **`2.80×` *petitio principii* inflation!**) | **FALSIFIED (Artifact of Segmentation)** |
| **Genuine Tartessian Formulaic Core** (`narke-` 25/55, `bare-` 16/55, `-bo` 11/55) | Structured funerary verbal/dative paradigm (`-n, -ni, -nti, -nai, -ti, -li, -bo, -obo`) | Ending overlap with real Celtiberian (`Bonf10 = 0.198`, **`0.00%` `-bo`**) & Lusitanian (`Bonf10 = 0.525`) FAILS Bonferroni | **UNCLASSIFIED INDIGENOUS** |

> [!NOTE]
> **What IS genuinely real in Tartessian:** Tartessian is **not gibberish** — 45.5% of stelae share an inflecting funerary formula stem `naŕke-` (`-e, -en, -enii, -entii, -enai, -eti, -eli`), 29.1% share `baare/teerobaare`, and 20.0% carry `-bo/-obo/-ibo`. Our audit simply proves that **mapping those strings onto Proto-Celtic fails every non-circular negative control** once circular stems and segmentation degrees of freedom are controlled.

---

## 5. Artifacts & Reproducibility

All scripts and structured data live strictly inside `08_palaeohispanic_iberian/`:
- [build_clean_corpus.py](scripts/build_clean_corpus.py) & [palaeohispanic_corpus_clean.json](data/palaeohispanic_corpus_clean.json)
- [build_benchmarks.py](scripts/build_benchmarks.py) & [benchmarks_and_controls.json](data/benchmarks_and_controls.json)
- [specialist1_phonotactics_geography.py](scripts/specialist1_phonotactics_geography.py) & [specialist1_phonotactics_geography.json](data/specialist1_phonotactics_geography.json)
- [specialist2_morphology_plomo.py](scripts/specialist2_morphology_plomo.py) & [specialist2_morphology_plomo.json](data/specialist2_morphology_plomo.json)
- [specialist3_comparative_sieve.py](scripts/specialist3_comparative_sieve.py) & [specialist3_comparative_sieve.json](data/specialist3_comparative_sieve.json)
- [verify_palaeohispanic.py](scripts/verify_palaeohispanic.py) & [independent_palaeohispanic_verification.json](data/independent_palaeohispanic_verification.json)
