---
license: MIT
catalogue_id: 12020
verdict: TRAFFIC_CARD_ONLY
---

# Catalogue 12020 — Traffic Card & Structural Audit (SM U 63 Wireless Log, 28–29 Oct 1918)

> **License:** MIT License (see `LICENSE`). All counts, tables, and statistics are emitted programmatically by `replay_cat12020.py`.

## 1. Verdict & Scope

- **Verdict:** `TRAFFIC_CARD_ONLY` (no codebook held online or in `NARA T1022 roll 35`; plaintexts remain unread).
- **Source:** `NARA, RG 242, T1022, roll 35` (`NAID 335913278`), `PG/61629` (*Feindliche Signale, Fernunternehmung S.M. U. 63 vom 9. Oktober bis 30. Oktober 1918*), frames `0812`, `0835–0841`.
- **Corpus expanded:** From 4 catalogued messages (**107** 5-digit body groups) to **13** messages / **168** numeric groups (**131** main 5-digit, **34** `ps`/`ph.ph` tactical, **3** `fxx->ysz`).
- **Prior art check:** `ww1ciphers.com` (`non-german-italy`, `italian-navy-1900`, `german-codebreaking-italy`) holds no 1918 Regia Marina five-figure codebook matching these messages.

## 2. Key Structural & Statistical Findings

1. **Non-uniform leading digit (`d0`) in main 5-digit system:** Across the 4 catalogued messages (`n=107`), `d0` $\chi^2 = 28.79$ (`df=9`, strongly non-uniform; peaked at `0` and `7`), whereas `d3` ($\chi^2 = 5.24$) and `d4` ($\chi^2 = 5.06$) are flat — consistent with an un-superenciphered or statically transformed repertoire rather than additive masking. Across all 6 main messages (`n=131`): `d0..d4` $\chi^2 = {'d0': 17.63, 'd1': 16.86, 'd2': 9.53, 'd3': 4.8, 'd4': 7.09}`.
2. **Leading-zero cluster in `M18` (`nr 2`, `idb -> ibz`):** **`12/37 (32.4%)`** groups begin with `'0'` (exact binomial **`P = 1.679e-04`**).
3. **`M19` final-digit skew & `nr 108` retransmission:** `M19` has **`7/24 (29.2%)`** groups ending in `'4'` (exact binomial **`P = 7.456e-03`**); newly transcribed `M_NEW_108` (`nr 108`, `f.841L`, selective repeat of `gr 12,13,15,16,20,21,22`) has **`5/7`** groups ending in `{0,1}`.
4. **Repeated bigrams & Hamming-1 pairs (`main6`, `125` unique):** Exact repeats `{'12330': 2, '52179': 2, '61397': 2, '65366': 2, '74852': 3}` (`52179 74852` in `M17` & `M21`; `65366 12330` closes `M17` & `M18`; `61397 73783/73733` in `M19` & `M21`). Hamming-1 pairs: **`4`** (expected random **`3.49`**).
5. **Check-digit modular tests (`sum(d) mod m`):** `chi2 = {'mod_9': 4.69, 'mod_10': 11.98, 'mod_11': 12.67}` (no simple check digit detected).
6. **Separate `ps`/`ph.ph` tactical sub-system (`f.836L–f.841L`, 6 messages, 34 groups):** First group is a **monotonic serial/indicator per sender** (`fir`: `01074 [11:00] -> 01105 [16:20]`; `idb`: `01114 [16:00] -> 01124 [16:10] -> 01127 [16:30]`; `fpg`: `01156 [06:20, +1d]`). In global filing-time order the sequence is `01074 (11:00, fir) -> 01114 (16:00, idb) -> 01124 (16:10, idb) -> 01105 (16:20, fir) -> 01127 (16:30, idb) -> 01156 (06:20, fpg)` — strictly monotonic **per sender** and broadly tracking time (`+82` over ~19.3h), NOT globally monotonic by filing time. Body groups are tightly clustered short-code values (`00484–00669`, incl. `0487`, `10487`, `04567`).

## 3. Catalogue Corrections

| Field | Catalogue | Verified on Scan | Note |
|---|---|---|---|
| `callsign` | `idç` | `idg` | German Kurrentschrift cursive 'g' with descending loop across ff. 836-841. |
| `bigram M19 vs M21` | `61397 73733 in both` | `M19=73783 (closed '8'), M21=73733 (open '3')` | Verified on native-res scans of f.839R and f.840R. |
| `marginal note f.838L` | `unnoted` | `(wiederholt Signal) beside 01114` | Links repeat to f.837L 18:20 nr 180 (PS_837L). |
| `wavelength notes` | `unnoted` | `M18=2000 m, M19=2500 m` | From Bemerkungen column on f.838R and f.839R. |

## 4. Message Inventory (`cat12020_messages.tsv`)

| ID | Ref | Stream | Date / Time | Filing | From → To | Frames | Groups |
|---|---|---|---|---|---|---|---:|
| `M17_cat` | nara242-016 / msg 17 | `main_5digit` | 1918-10-28 18:30 (6:30 Nm) | `0620` | `idb->idg` | `837R-838L` | 22 |
| `M18_cat` | nara242-017 / msg 18 | `main_5digit` | 1918-10-28 19:18 (7:18 Nm) | `1530` | `idb->ibz` | `838R-839L` | 37 |
| `M19_cat` | nara242-018 / msg 19 | `main_5digit` | 1918-10-28 19:43 (7:43 Nm) | `1825` | `idz->idg` | `839L-839R` | 24 |
| `M21_cat` | nara242-020 / msg 21 | `main_5digit` | 1918-10-28 21:28 (9:28 Nm) | `2022` | `idg->idz` | `840L-840R` | 24 |
| `M_NEW_PHU` | new (uncatalogued) | `main_5digit` | 1918-10-28 21:12 (9:12 Nm) | `1930` | `phu->pji` | `839R-840L` | 17 |
| `M_NEW_108` | new (uncatalogued) | `main_5digit` | 1918-10-29 07:12 (7:12 Vm) | `` | `idg->idz` | `841L` | 7 |
| `PS_836L` | new (ps tactical) | `ps_short` | 1918-10-28 12:09 | `1100` | `fir->idg` | `836L` | 6 |
| `PS_836R_a` | new (ph.ph tactical) | `ps_short` | 1918-10-28 17:47 (5:47 Nm) | `1620` | `fir->fpg/idb/idg` | `836R` | 8 |
| `PS_836R_b` | new (ps tactical) | `ps_short` | 1918-10-28 17:59 (5:59 Nm) | `1630` | `idb->fpg/fir/idg` | `836R` | 6 |
| `PS_837L` | new (ps tactical) | `ps_short` | 1918-10-28 18:20 (6:20 Nm) | `1600` | `idb->idg` | `837L` | 6 |
| `PS_837R` | new (ps tactical) | `ps_short` | 1918-10-28 18:28 (6:28 Nm) | `1610` | `idb->icp` | `837R` | 4 |
| `PS_841L` | new (ps tactical) | `ps_short` | 1918-10-29 07:21 (7:21 Vm) | `0620` | `fpg->fir/idb/idg` | `841L` | 4 |
| `FXX_837L` | new (fxx->ysz) | `other_5digit` | 1918-10-28 18:06 (6:06 Nm) | `1600` | `fxx->ysz` | `837L` | 3 |

## 5. Primary-Scan SHA-256 Digests (`NARA T1022 r35`, NAID `335913278`)

| Frame | Bytes | NARA Object ID | SHA-256 |
|---|---:|---|---|
| `f0812.tif` | 27126726 | `335914090` | `df339bbe0f469e04a75786965a78bda0f339e5b3ec8d6629aef6bad80ef14431` |
| `f0835.tif` | 95526358 | `335914113` | `bfea01709b1178f78fffc8e8d94d8bf55413c206fcb58308630436bb15e754d0` |
| `f0836.tif` | 50099190 | `335914114` | `2b76210e496827b18b8c97f400c2702d1d23ebe052ebeb0424373e5a58d0ebeb` |
| `f0837.tif` | 50099190 | `335914115` | `dd105a252adcf19b42f3bbe348886e0ffab03bb3a151ae72ec7e9aebf9fd7768` |
| `f0838.tif` | 50206582 | `335914116` | `4364af02c8622ee7c9f2d301fd07175330d0b30b49396fa5de3b12d9739be1f6` |
| `f0839.tif` | 49979766 | `335914117` | `94e98a2862c29f8c26a564d45327557a085eedc65a1d77800a65de8e9031bd2a` |
| `f0840.tif` | 50099190 | `335914118` | `fde228f40baf4011ee16f81083e20f61128db25bdd833cb48460a1f3b6c071ed` |
| `f0841.tif` | 49979766 | `335914119` | `2b497f0669e122fa56f452a07a5c5d028c86bdc4c115220b32ce9dcd1818c85f` |

## 6. Recommended Archives for Codebook Recovery

- Ufficio Storico della Marina Militare (Rome): Regia Marina 1918 five-figure codebooks (Cifrario della R. Marina / Mengarini variants).
- The National Archives (Kew), ADM 137 / Room 40: Italian naval wireless & Otranto barrage code traffic, Oct 1918.
- Bundesarchiv-Militärarchiv (Freiburg), RM 5 / RM 97: SM U 63 KTB & Nachrichtendienst files.
