> **STAGED ARCHIVE-ONLY** — Not submitted upstream. MIT License (standing DECODE consent #3041 does not cover archive-only staging without explicit approval).

# Partial break: catalogue 12028 — German General Staff Balkan attaché telegrams (Nov 1915 – Jan 1916)

## Summary

**Verdict: `PARTIAL_BREAK`** — German General Staff code telegrams to the military attachés at Athens, Constantinople, and Sofia, November 1915 to January 1916 (NARA RG 242, T1022, rolls 694, 695, 759, 854).

We fully broke the **embedded alphabetical substitution cipher** embedded inside these telegrams, recovered the **numbers page (`4xx92`)** and additional contextual cribs of the 5-figure General Staff codebook, and quantified the page/station digit structure linking Athens, Constantinople, Bucharest (roll 672), and Sofia. The remainder of the underlying 5-figure General Staff codebook remains open (it does not match the held 1918 *Satzbuch* / *SBi* line numbers).

## Prior Art & Provenance

- **Existing repository research:** `dbourdeau/cyphersolver` (`research/hunt_2026-12-22/nara_242/`) already transcribed 9 telegrams (`nara242-att-01..05`, `19..22`) and documented that Athens (`d2 d3`), Constantinople (`d1`-shifted), Bucharest (roll 672), and Sofia (`d4 d5`) share one codebook (`p = 0.0002`).
- **New results in this packet (ciphertext-only with respect to key material):**
  1. Complete recovery of the **12-pair self-reciprocal alphabetical involution** (`a<->u, b<->z, c<->g, d<->m, e<->o, f<->l, h<->k, i<->y, j<->v, n<->t, p<->w, r<->s`; unprefixed on 11 Nov 1915 `r.854 f.310-312`, `qe-` prefixed from Dec 1915; `v` and `x` unattested as ciphertext letters) — **11/12 pairs** verified in **both directions** on full-resolution NARA TIFF scans (and `j -> v` verified `4x` ink + `1x` OCR; `v -> j` unattested).
  2. Verification of **33/33** ink-verified tokens (30 distinct) across four full-res scans (`r.854 f.310, f.438, f.447, f.488`), plus **14/14** separate OCR-only corroborating tokens (13 distinct) from Roll 854.
  3. Structural break of the **`4xx92` numbers page**: **`18/18`** literal integer mappings (`d2 d3 = n` unshifted, including 6 ink-verified), plus `23540 = Nr.`, `25742 / 75742 = Punkt (.)`, `30157 = vom`, `46353 = und`, `64433 = comma/separator`, and `31040 = person/rank noun`.
  4. Quantitative proof that Athens `(d1, d4, d5)` encodes a structured page index: `d4 = 0` occurs **`0/329`** times; same `d1` given same `d4 d5` occurs **`154/419` (36.8%)** vs. `11.2%` chance; mean circular `|d123_i - d123_j|` given `d4 d5` is **`146.4`** vs. `250.0` uniform random.

## Primary NARA Scans Inspected (SHA-256)

| File | Frame | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `T1022-0854-00310.tif` | Roll 854 f. 310 (1915-11-11) | `35910478` | `2e996816688189affdbb6ef208c0dbbb382e47c2b9b23a5d8013448b62d986b1` |
| `T1022-0854-00438.tif` | Roll 854 f. 438 (1915-12-12) | `35910478` | `12b2f6f9dd9ea0ccad26a929e925179dd1b21310dafcf32061eb0db6805bc19e` |
| `T1022-0854-00447.tif` | Roll 854 f. 447 (1915-12-14) | `35423558` | `86cd1d63f44ed02dc96006972e605aff69f66dd99d7a68231ff64d67045430bf` |
| `T1022-0854-00475.tif` | Roll 854 f. 475 (1915-12-29) | `34084542` | `c6c98277fe80e1970832353d9ae14635a34d04aa8b301eea4e44815f4b93e5b4` |
| `T1022-0854-00488.tif` | Roll 854 f. 488 (1916-01-06) | `37371222` | `357190c48f01d53b7e97c7b6d05954cc1e9d1ca4b2665330754d0db33af0fe1e` |
| `T1022-0759-00895.tif` | Roll 759 f. 895 (1915-12-22) | `36371662` | `c45922c77c8c01544cbd72f39bbfc3c07bb1af59e9245e8edee6d302a251a599` |
| `T1022-0694-01025.tif` | Roll 694 f. 1025 (1915-12-08) | `32758524` | `e01db942e98c38daf5e3f8faa30bc66ab5d91b9a5a764743e7cc74af992f401d` |

## Embedded 12-Pair Self-Reciprocal Involution Key

| Pair | a->b (ink) | b->a (ink) | a->b (all) | b->a (all) | Both dirs ink-verified |
| --- | ---: | ---: | ---: | ---: | --- |
| `a <-> u` | 8 | 29 | 10 | 43 | yes |
| `b <-> z` | 2 | 3 | 2 | 4 | yes |
| `c <-> g` | 4 | 8 | 6 | 13 | yes |
| `d <-> m` | 10 | 8 | 14 | 9 | yes |
| `e <-> o` | 17 | 17 | 22 | 27 | yes |
| `f <-> l` | 12 | 8 | 16 | 9 | yes |
| `h <-> k` | 11 | 6 | 13 | 10 | yes |
| `i <-> y` | 1 | 20 | 4 | 31 | yes |
| `j <-> v` | 4 | 0 | 5 | 0 | no |
| `n <-> t` | 6 | 16 | 12 | 24 | yes |
| `p <-> w` | 2 | 2 | 2 | 4 | yes |
| `r <-> s` | 12 | 18 | 25 | 25 | yes |

## Decoded Embedded Cipher Tokens — Ink-Verified (33 tokens, 30 distinct)

| Frame | Raw token | Decoded | Gloss / Note |
| --- | --- | --- | --- |
| `r854_f310` | `wysuoar` | `piraeus` | Piraeus |
| `r854_f310` | `utnyjusy` | `antivari` | Antivari (Montenegro) |
| `r854_f310` | `hesla` | `korfu` | Corfu |
| `r854_f310` | `oter` | `enos` | Enos (Thrace/Aegean) |
| `r854_f438` | `qekelldutt` | `hoffmann` | surname Hoffmann |
| `r854_f438` | `qegemo` | `code` | Code |
| `r854_f438` | `qeheotodutt` | `koenemann` | surname Koenemann |
| `r854_f438` | `qehsytcz` | `kringb` | raw decoded name/code kringb (b<->z) |
| `r854_f438` | `qewysuor` | `piraes` | Piraeus (clerk omission of cipher 'a' -> plain 'u') |
| `r854_f438` | `qecofucosnot` | `gelagerten` | gelagerten |
| `r854_f438` | `qedamser` | `mudros` | Mudros (Lemnos) |
| `r854_f438` | `qehesla` | `korfu` | Corfu (occ 1/2) |
| `r854_f438` | `qelathnyetyosn` | `funktioniert` | funktioniert |
| `r854_f438` | `qehesla` | `korfu` | Corfu (occ 2/2) |
| `r854_f438` | `qehupufu` | `kawala` | Kavala (spelled Kawala) |
| `r854_f438` | `qedyfer` | `milos` | Milos |
| `r854_f438` | `qetez` | `nob` | raw decoded token nob (context: 13046 [nob] Nr. roemisch 6) |
| `r854_f438` | `qeseodyrgk` | `roemisch` | roemisch (before 40692 = 6) |
| `r854_f447` | `qetygutmser` | `nicandros` | name Nicandros |
| `r854_f447` | `qedosbutyr` | `merzanis` | name Merzanis |
| `r854_f447` | `qehujufu` | `kavala` | Kavala (spelled Kavala; occ 1/3) |
| `r854_f447` | `qeutcofer` | `angelos` | name Angelos |
| `r854_f447` | `qepulyur` | `wafias` | name Wafias (raw decoded) |
| `r854_f447` | `qemsudu` | `drama` | Drama (Macedonia) |
| `r854_f447` | `qelsymosygy` | `friderici` | surname Friderici |
| `r854_f447` | `qehujufu` | `kavala` | Kavala (occ 2/3) |
| `r854_f447` | `qedunkyfmo` | `mathilde` | name Mathilde |
| `r854_f447` | `gehekf` | `kohl` | surname/word Kohl (clerk prefix typo: tape prints ge- for qe-; OCR on f.448 misreads k->l as gehelf) |
| `r854_f447` | `qehujufu` | `kavala` | Kavala (occ 3/3) |
| `r854_f488` | `qegkufgkymygo` | `chalchidice` | Chalchidice (Chalkidiki) |
| `r854_f488` | `qeridy` | `symi` | Symi (Dodecanese) |
| `r854_f488` | `qezamsad` | `budrum` | Bodrum (Budrum) |
| `r854_f488` | `qegurnoffesybe` | `castellorizo` | Castellorizo |

## Decoded Embedded Cipher Tokens — OCR-Only Corroboration (14 tokens, 13 distinct)

| Frame | Raw token | Decoded | Gloss / Note |
| --- | --- | --- | --- |
| `r854_f310` | `uryunyrgkot` | `asiatischen` | asiatischen (below crop) |
| `r854_f310` | `had` | `kum` | Kum (with hufory = Kum Kalesi) |
| `r854_f310` | `hufory` | `kalesi` | Kalesi (with had = Kum Kalesi) |
| `r854_f311` | `umutu` | `adana` | Adana |
| `r854_f311` | `risyrgkot` | `syrischen` | syrischen |
| `r854_f311` | `uociwnyrgkot` | `aegyptischen` | aegyptischen |
| `r854_f311` | `uzrefan` | `absolut` | absolut |
| `r854_f457` | `qeseodyrgk` | `roemisch` | roemisch (before 40692 7346) |
| `r854_f539` | `qedeturnys` | `monastir` | Monastir |
| `r854_f542` | `qeuociwnot` | `aegypten` | Aegypten |
| `r854_f551` | `qedeturnys` | `monastir` | Monastir |
| `r854_f551` | `qelfesytu` | `florina` | Florina |
| `r854_f551` | `qerosjygo` | `service` | Service |
| `r854_f551` | `qefusyrru` | `larissa` | Larissa |

## Paleographic & Transcription Audit Notes

- **`r.854 f.438` (`att-02`):** `qewysuor` decodes to `piraes` (missing plain `u` / cipher `a` compared to `wysuoar` -> `piraeus` on `f.310`). `qehsytcz` is clearly typed and decodes raw to `kringb`; `qetez` decodes raw to `nob` before `23540 qeseodyrgk 40692` (`Nr. roemisch 6`).
- **`r.854 f.447`:** `qehujufu` (3x) decodes to `kavala` while `f.438` writes `qehupufu` (`kawala`), confirming both `j -> v` and `p <-> w`. On `f.447`, 3x-zoom ink between `qedunkyfmo` and `qehujufu` prints a double-story `g` (`gehekf` -> prefix typo `ge-` for `qe-`, `hekf -> kohl`; OCR on `f.448` misreads `k -> l` as `gehelf`, not the initial `g`). Codegroups read `86450` (OCR `36450`) and `10844` (OCR `10344`).
- **`r.694 f.1025` (`att-21` / `att-05`):** Typewriter `8` prints with a faint/open left side; both text and `vergleichungen` collation repeat confirm `40892` and `78538` on `att-21` and overtyped `24516` / `25950` on `att-05`.
- **`r.759 f.895` (`att-22`):** Clearly typed `linrorch` and `75742` (Constantinople `d1`-variant of `25742`).

## Five-Figure Codebook Structure: `4xx92` Numbers Page & Contextual Cribs

| Group | Kind | Value | Evidence | Context |
| --- | --- | --- | --- | --- |
| `40292` | `numbers_page_d145_492` | `2` | `ocr_only` | r854 f.443-445: 20711 23540 40292 |
| `40492` | `numbers_page_d145_492` | `4` | `ocr_only` | r854 f.520: 23540 40492 30157 40592 25742 (Nr. 4 vom 5.) |
| `40592` | `numbers_page_d145_492` | `5` | `ocr_only` | r854 f.520: 23540 40492 30157 40592 25742 (Nr. 4 vom 5.) |
| `40692` | `numbers_page_d145_492` | `6` | `ink_verified` | r854 f.438: qeseodyrgk 40692 = roemisch 6 (VI); closing marker across Dec 1915-Jan 1916 |
| `40992` | `numbers_page_d145_492` | `9` | `ocr_only` | r854 f.410: 05451 23540 40992 |
| `41092` | `numbers_page_d145_492` | `10` | `ink_verified` | r854 f.475 (att-01): 23540 41092 30157 42892 41292 (Nr. 10 vom 28.12.) |
| `41192` | `numbers_page_d145_492` | `11` | `ocr_only` | r854 f.549: 23540 41192 70316 41592 |
| `41292` | `numbers_page_d145_492` | `12` | `ink_verified` | r854 f.475 (att-01): 42892 41292 (28.12.); also r854 f.477, f.482 |
| `41492` | `numbers_page_d145_492` | `14` | `ink_verified` | r854 f.447: 23540 41492 46353 41692; r854 f.477: 14, 16, 18, 20, 22 |
| `41592` | `numbers_page_d145_492` | `15` | `ocr_only` | r854 f.520, f.549 |
| `41692` | `numbers_page_d145_492` | `16` | `ink_verified` | r854 f.447: 23540 41492 46353 41692; r854 f.477: 14, 16, 18, 20, 22 |
| `41792` | `numbers_page_d145_492` | `17` | `ocr_only` | r854 f.539 (18 Jan 1916): 23540 41792 |
| `41892` | `numbers_page_d145_492` | `18` | `ocr_only` | r854 f.477: 41492 64433 41692 64433 41892 64433 42092 64433 42292 |
| `42092` | `numbers_page_d145_492` | `20` | `ocr_only` | r854 f.477, f.542 (19 Jan 1916): 23540 42092 |
| `42292` | `numbers_page_d145_492` | `22` | `ocr_only` | r854 f.477, f.551 (21 Jan 1916): 42292 |
| `42892` | `numbers_page_d145_492` | `28` | `ink_verified` | r854 f.475 (att-01, 29 Dec 1915): 30157 42892 41292 (vom 28.12.) |
| `42992` | `numbers_page_d145_492` | `29` | `ocr_only` | r854 f.477 (30 Dec 1915): 30157 42992 25742 41292 25742 (vom 29.12.) |
| `43192` | `numbers_page_d145_492` | `31` | `ocr_only` | r854 f.482: 23540 47792 30157 43192 25742 41292 25742 (Nr. 77 vom 31.12.) |
| `47692` | `numbers_page_d145_492` | `76_pattern` | `ink_verified` | r854 f.438 & f.447 closing before 49192/49092 |
| `49092` | `numbers_page_d145_492` | `90_pattern` | `ink_verified` | r854 f.447 closing: 40692 86450 47692 49092 |
| `49192` | `numbers_page_d145_492` | `91_pattern` | `ink_verified` | r854 f.438 closing: 40692 25742 47692 49192 25742 |
| `23540` | `contextual_crib` | `Nr.` | `ink_verified` | Before 39 (f.438), 41092 (f.475), 41492 46353 41692 (f.447), 578/582/9699/83. |
| `25742` | `contextual_crib` | `Punkt (.)` | `ink_verified` | Athens sentence separator; 75742 in Constantinople att-22 (f.895) |
| `75742` | `contextual_crib` | `Punkt (.)` | `ink_verified` | Constantinople variant of 25742 on r759 f.895 (att-22) |
| `30157` | `contextual_crib` | `vom` | `ink_verified` | r854 f.475: 41092 30157 42892 41292 (10 vom 28.12.); also f.477, f.482, f.520 |
| `46353` | `contextual_crib` | `und` | `ink_verified` | r854 f.447: 23540 41492 46353 41692 (Nr. 14 und 16) |
| `64433` | `contextual_crib` | `comma_or_sep` | `ocr_only` | r854 f.477: separates 14, 16, 18, 20, 22; r854 f.438 before wird |
| `31040` | `contextual_crib` | `person_or_rank_noun` | `ink_verified` | r759 f.895 (att-22): 'der 31040 kann in jeder hinsicht warm empfohlen werden' |

## Station `d1` Shift Comparison (Athens vs. Constantinople/Bucharest vs. Sofia)

| `d2345` | Athens | Constantinople / Bucharest | Sofia | Line | Note |
| --- | --- | --- | --- | --- | --- |
| `3046` | `13046` | `53046` | `58230` | `30` | closing group 1 |
| `6169` | `36169` | `56169` | `87261` | `61` | closing group (also r672 Bucharest 56169, r759 att-03 56169) |
| `8719` | `18719` | `18719` | `25987` | `87` | closing group (d1 unchanged) |
| `6113` | `36113` | `96113` | `22461` | `61` | closing group (also r672 Bucharest 96113) |
| `8538` | `78538` | `98538` | `51685` | `85` | closing group (also r672 Bucharest 98538) |
| `5742` | `25742` | `75742` | `-` | `57` | Punkt (.) |
| `1716` | `71716` | `51716` | `-` | `17` | att-19 vs att-03/att-22 |
| `1040` | `31040` | `31040` | `-` | `10` | person/rank noun (d1 unchanged) |
| `5019` | `15019` | `15019` | `-` | `50` | att-02/19/21 vs att-03 (d1 unchanged) |
| `3540` | `23540` | `23540` | `-` | `35` | Nr. (d1 unchanged) |

## Remaining Gaps

- The underlying 5-figure General Staff Balkan attaché codebook (outside the `4xx92` numbers page and contextual cribs above) is **not recovered** and remains open; held 1918 *Satzbuch* / *SBi* line numbers do not align with `d2 d3` (Athens/Const) or `d4 d5` (Sofia).

## License

MIT License — Copyright (c) 2026. Free to use, modify, and distribute with attribution.
