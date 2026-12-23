# Technical Report: CEHM-Carso `CDLIV.Copiadores.Ministro-I.2.Libro6.166` (Catalogue #11955)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), `CDLIV.Copiadores.Ministro-I.2.Libro6.166` (Archivo / Ficha No. `252,050`)
- **Date & Place:** `18 January 1894` (written `18 Enero - , 94.`, Mexico City)
- **Sender / Recipient:** José Yves Limantour → `Sr. D. Ventura Barrera`, `Chihuahua`
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (unbroken 62-character Spanish letter-cipher telegram exhibiting a highly anomalous **shift `+1`** frequency signature; no fabricated plaintext)
- **AI Assistance:** Google Gemini (via Google Antigravity)

## 1. Executive Summary

This packet presents the first complete high-resolution pixel transcription and reproducible statistical cryptanalysis of the 18 January 1894 letter-cipher telegram from Secretary of Finance José Yves Limantour to Ventura Barrera in Chihuahua (`CEHM-Carso, CDLIV.Copiadores.Ministro-I.2.Libro6.166`).

No coherent Spanish plaintext was recovered across classical monoalphabetic, polyalphabetic, autokey, transposition, and local-perturbation sweeps, so the honest verdict is **`TRAFFIC_CARD_ONLY`**. However, the ciphertext exhibits a **striking, reproducible forensic signature** (`replay_cat11955.py`):

1. **Monoalphabetic-level IC:** `IC(raw) = 0.078794`, `IC(norm26) = 0.079852` (`N=62`, `18` raw / `17` normalized unique symbols), matching Spanish monoalphabetic text (`mean = 0.07551`, `P(IC<=obs) = 0.6931`; `unique` mean `17.02`, `P(uniq==17) = 0.2507`; uniform random `0.03844`, `P(IC>=obs) = 0.0000`).
2. **Overwhelming Caesar shift `-1` (`PT = CT - 1`) frequency alignment:** `chi2 = 61.73` vs Spanish (next-best shift: `0` at `226.01`, `15` at `251.64`). Across `5,000` Monte Carlo trials (`seed=1984`), random monoalphabetic permutations of Spanish reach `min_shift_chi2 <= 61.7` only **`17/5000` (`P = 0.00340`)**, uniform random `0/5000`, and true Spanish shifted `+1` **`4895/5000` (`P = 0.97900`)**. All four independent slices (`even`, `odd`, `line1`, `line2`) peak at shift `-1`.
3. **Missing-letter alignment:** Absent raw letters `a, c, h, i, k, l, w, x, y, z` (normalized `chiklwxyz`, circular max gap `4`) shift `-1` to `{b, g, h, j, k, v, w, x, y}` — Spanish's rarest letters (`b` = 1.4%, and the other 8 sum to 4.2%).
4. **Pure Spanish Caesar `+1` is cleanly falsified:** Excluding the **seven** bins spanning both adjacent 3-letter blocks `{d, e, f}` (`e->d`, `f->e`, `g->f`), `{p, q, r}` (`q->p`, `r->q`, `s->r`), and `z` (`á->z`), the remaining **`10` present letters** contribute only **`6.56`** total `chi2`. The dominant outliers are `e->d` (`obs=11, exp=3.63, chi2=14.98`), `f->e` (`obs=1, exp=8.47, chi2=6.59`), `g->f` (`obs=2, exp=0.43, chi2=5.79`), `q->p` (`obs=6, exp=1.55, chi2=12.72`), and `á->z` (`obs=2, exp=0.32, chi2=8.75`), while total block mass stays close to Spanish (`d+e+f = 14` vs expected `12.53`; `p+q+r = 8` vs expected `6.35`). Moreover, word-final letters under shift `-1` (`m, d, o, c, o, u, p, t, n`; `avg_logp = -4.488` vs Spanish `-2.265`, **`0/20,000`** true Spanish draws) and vowel patterns (`W2` `dpld` = `0` vowels; `W5` literal `-1` `á->z` yields `paeozdio` with `3` consecutive vowels `aeo` + anomalous `z`, whereas preserving `á` unshifted yields `paeoádio` with `4` consecutive vowels `aeoá`) rule out direct unpermuted Spanish Caesar `+1`.

## 2. Source Scans & Archival Context

| File | Bytes | Dimensions | SHA-256 | Role |
|---|---:|---|---|---|
| `CDLIV.Copiadores.Ministro-I.2.Libro6.166.0001.jpg` | 779,660 | 1999×1288 | `f36f79b0d25be938ac0684b7c57664178dd81cd50c34f36734f304665f8cedc8` | Primary manuscript letterpress copybook scan (upper half-folio; `0002.jpg` returns HTTP 404) |
| `ficha_252050.html` | 3,892 | HTML | `5ff85ce74a674dd73ba2553e8699f4fa92741a2062088fd801f0ef48a21756e5` | CEHM-Carso catalogue record (`Ficha 252,050`) |

- **Orientation & foliation:** The scan is already upright in reading orientation; the penciled numeral `991` at top-left is the folio number `166` written upside down (matching the ficha note `[Documento 1 de 2, al revés]`).
- **Adjacent archival sweep (none contain a key or duplicate plaintext):**
  - `Ficha 252,051` (`Libro6.166.1`, verso Doc 2 of 2): unrelated thank-you note to Carlos Varona.
  - `Libro6.164` (`17 Enero 1894`, `sha256=7a63ba4ae4b333bd276d752996be0f8d9775ad8ac6ebc326a6c85eae9c4b526d`): plain Spanish letter to Manuel Sierra Méndez.
  - `Libro6.165` (`17 Enero 1894`, `sha256=832e8a0c75f2ad582c1198dea8e5dd8c0af0b44808061db028e6b78a1f6176f6`): plain Spanish letter to US Consul Thomas I. Crittenden (iron import duties).
  - `Libro6.167` (`18 Enero 1894`, `sha256=4c98ec332d4a73b948cce0a3286f4f2d1d07f1c508fa42a9ded72f4e927036ec`): plain Spanish letter to Pedro González Gutiérrez, Aduana de Camargo.
  - `Libro6.168` (`18 Enero 1894`, `sha256=99ad622b7567af66dc01f2eb4f7b4d3fc35e1a3901d17fd489cf2874deb465d9`): plain Spanish letter to Manuel M. Bauche, Ciudad Juárez (same date, state, and clerk hand — used as `c`-vs-`e` exemplar reference; praises border vigilance *"para evitar una sorpresa"*).

## 3. High-Resolution Transcription (5×–7× Crops)

Header & signature (plaintext):

```text
                        18 Enero - , 94.
Telegrama.
    Sr. D. Ventura Barrera.
                        Chihuahua.
[cipher lines below]
                    [Limantour rubric]
```

Ciphertext (`9` whitespace-separated tokens, `62` alphabetic characters, trailing period):

```text
Line 1: oñqsboeten eqme bjtbntp vpqtejed
Line 2: qbfpáejp rueoev bopgq ejpogbu ápjeqpo.
```

See `cat11955_groups.tsv` for token coordinates, letter patterns, shift `-1` renderings, and both literal and `á`-preserved vowel masks. Key 5×–7× glyph verifications (cross-checked against the same clerk's plain-Spanish `c` vs `e` in `Libro6.168`: `necesito, hacerle, recomendación, pecial, confío, celo`):
- **`c` vs `e` audit (`W1` & `W6`):** The clerk's `c` is consistently a wide-open hook without an eye loop, while `e` closes a diagonal top eye loop. At 7×, `W1` pos 7 (`oñqsboeten`) shows a crisp closed `e` loop identical to `W1` pos 9 (`e`). `W6` pos 5 (`rueoev`) likewise shows a pinched closed upper eye loop fed by `o`'s top exit stroke (minor alt `c` logged in TSV).
- **`g` vs `q`:** Looped descenders clearly mark `g` in `bopgq` (pos 4) and `ejpogbu` (pos 5); straight descenders clearly mark `q` in `oñqsboeten`, `eqme`, `vpqtejed`, `qbfpáejp`, `bopgq` (pos 5), and `ápjeqpo` (pos 5).
- **Diacritics:** Clear acute accents appear on `á` in `qbfpáejp` (pos 5) and `ápjeqpo` (pos 1); a flat tilde/macron bar sits over `n` in `oñqsboeten` (pos 2; possibly `ñ` or geminate `nn`).
- **Minor ambiguities:** `W6` (`rueoev`) pos 3 has a tiny speck above the baseline (loop matches `e`, faint alt `i`); `W8` (`ejpogbu`) pos 7 is slightly open at base (best reading `u`, alt `n`).

## 4. Reproducible Cryptanalysis (`replay_cat11955.py`, stdlib-only)

### 4.1 Shift `-1` Residual Table (`N = 62`, `norm26`, `chi2 = 61.73`)

| PT (`CT-1`) | CT | Obs | ES Exp | Diff | `chi2` |
|---|---|---:|---:|---:|---:|
| `a` | `b` | 6 | 7.76 | -1.76 | 0.40 |
| `c` | `d` | 1 | 2.90 | -1.90 | 1.24 |
| **`d`** *(excl. block)* | **`e`** | **11** | **3.63** | **+7.37** | **14.98** |
| **`e`** *(excl. block)* | **`f`** | **1** | **8.47** | **-7.47** | **6.59** |
| **`f`** *(excl. block)* | **`g`** | **2** | **0.43** | **+1.57** | **5.79** |
| `i` | `j` | 5 | 3.87 | +1.13 | 0.33 |
| `l` | `m` | 1 | 3.08 | -2.08 | 1.40 |
| `m` | `n` | 3 | 1.95 | +1.05 | 0.57 |
| `n` | `o` | 6 | 4.15 | +1.85 | 0.82 |
| `o` | `p` | 8 | 5.37 | +2.63 | 1.28 |
| **`p`** *(excl. block)* | **`q`** | **6** | **1.55** | **+4.45** | **12.72** |
| `q` *(excl. block)* | `r` | 1 | 0.54 | +0.46 | 0.38 |
| `r` *(excl. block)* | `s` | 1 | 4.25 | -3.25 | 2.49 |
| `s` | `t` | 4 | 4.94 | -0.94 | 0.18 |
| `t` | `u` | 2 | 2.87 | -0.87 | 0.26 |
| `u` | `v` | 2 | 2.43 | -0.43 | 0.08 |
| **`z`** *(excl. `á`)* | **`a` (`á`)** | **2** | **0.32** | **+1.68** | **8.75** |

- **Sum conservation:** Excluded set = `{d, e, f} U {p, q, r} U {z}` (`7` bins); `d+e+f = 14` (ES `12.53`), `p+q+r = 8` (ES `6.35`); remaining **`10` present letters** sum to `chi2 = 6.56`.
- **Slice peaks (all shift `-1`):** `even` (`chi2=41.86`), `odd` (`66.02`), `line1` (`32.54`), `line2` (`65.20`).
- **Word-final test:** Under shift `-1`, word-final letters are `m, d, o, c, o, u, p, t, n` (`avg_logp = -4.488` vs ES `-2.265`; `0/20,000` true Spanish draws).
- **Vowel-run dual check:** Literal `-1` (`á->z` as consonant) yields `W5 paeozdio` (`CVVVCCVV`, max run `3` vowels `aeo`) and `W9 zoidpon` (`CVVCCVC`); preserving `á` unshifted as an accented vowel yields `W5 paeoádio` (`CVVVVCVV`, max run `4` vowels `aeoá`) and `W9 áoidpon` (`VVVCCVC`). In both cases `W2 eqme -> dpld` (`CCCC`) has `0` vowels.
- **Kasiski repeats (continuous `norm26`):** one 3-gram repeat `ejp` (`pos 34, 48; diff = 14`), eight 2-gram repeats (`bo, ej, eq, je, jp, oe, po, te`).

### 4.2 Additional Exploratory Sweeps (outside stdlib replay, all negative)

Executed locally with Spanish/English/French/Italian/Latin quadgram tables (`es_quad.bin` baseline for Spanish ≈ `-4.49`):
- **Re-checked on revised `W1=oñqsboeten, W6=rueoev`:** Caesar `0..25` (best `s=-1`, `qw=-6.530, qc=-6.763`), shift `-1` + 1-swap (best `f<->q` `-5.685`), shift `-1` + `(e, q)` remap (best `e->a, q->e` `-5.674`), exhaustive `p=2` Vig/Var/Beau cont & word-reset (best `-6.491`), all 36 perms `efg->def × qrs->pqr` (best `-5.484`), 100-restart unconstrained mono SA (best `-4.218`, classic short-text overfitting on `N=62, K=17`), shift `-1` columnar `w=2..6` exhaustive (`0` hits `> -6.0`).
- **Prior full battery on pre-revision reading (`W1=oñqsbocten, W6=rueocv`):** Multilingual Caesar (`es, en, fr, it, la`), Affine (`312` pairs), Atbash, ROT13, QWERTY mappings/shifts, diff & sum streams, vowel- & word-end-constrained mono SA, top-8-seeded 2-swaps, split-shift, half-alphabet shift, vowel/consonant shift (`26×26`), 1-letter-skipped alphabets (`26×4`), bounded-shift hill-climb, filtered `p=3` & small-shift `p=4..5` Vig, space-counted Vig `p=2..4`, quadgram hill-climb `p=1..8`, 100+ historical keywords, 9 header running keys, 40+ Gronsfeld date keys, Porta `p=1..2`, autokey primer `1..2` & word-reset, progressive & word-index/len shifts, rail fence `2..15`, columnar `w=4..14` SA, grid/route/snake/diag `w=2..16`, chunk reversals `2..8`, even/odd interleavings — all negative.

## 5. Honest Assessment & Open Hypotheses

`cat11955` is **not solved** (`TRAFFIC_CARD_ONLY`). The combination of (a) `P = 0.00340` Caesar `-1` frequency alignment across every slice, (b) missing-letter alignment to Spanish's rarest letters, (c) mass conservation in `{d,e,f}` and `{p,q,r}`, and (d) falsified Spanish word endings and vowel clusters strongly indicates a **non-trivial shift-`+1`-related cipher** — plausibly either a superencrypted/transposed `+1`-shifted message with an unrecovered transposition or secondary substitution, a slightly permuted private table derived from Caesar `+1`, or a short commercial/diplomatic codeword list shifted `+1`. Additional same-key Limantour–Barrera telegrams from `CDLIV` would likely resolve the mechanism immediately.
