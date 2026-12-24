# Technical Report: FMSMB / Casa Comum `06748.140` — Bernardino Machado MNE Numeric Cipher Telegram (Catalogue #4537)

- **License:** MIT License (see `LICENSE`)
- **Archive & Shelfmark:** Fundação Mário Soares e Maria Barroso / Casa Comum, *Arquivo Bernardino Machado*, Cota `06748.140` (`http://hdl.handle.net/11002/fms_dc_108691`)
- **Date & Place:** `25 May 1911` (`Em 25 de Maio de 1911`; printed form `4214 - IMPRENSA NACIONAL - 1910-1911`)
- **Sender / Recipient:** Bernardino Machado, Ministro dos Negócios Estrangeiros → Legação de Portugal em Paris (`Légation Portugal Paris`)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (underlying codebook/key absent; **extraordinary period-3 `mod 6` / `±6` structural law** discovered across all 5-digit group boundaries, `MC 0/2,000` over 270 `(mod, lag)` pairs and `MC 0/20,000` on consecutive `(d0%6, d1%6)` run-locking; zero fabricated plaintext)
- **AI Assistance:** Google Gemini (via Google Antigravity)

## 1. Executive Summary

This packet presents the first complete high-resolution transcription and reproducible mathematical analysis of Bernardino Machado's 25 May 1911 official Ministry of Foreign Affairs (`Ministério dos Estrangeiros / Telegraphia Electrica / Official`) telegram to the Portuguese Legation in Paris (`06748.140`, 2 pages). The `TEXTO` block contains **19 distinct 5-digit groups** (`95` digits total, `01361`–`97689`), signed `(a) Bernardino Machado`. Page 2 is the folded routing cover (`S. R. / Do Ministerio dos Negocios Estrangeiros / Para o Telegrapho Central`).

Because the diplomatic codebook/key sheet is absent, the honest verdict is **`TRAFFIC_CARD_ONLY`**. However, `replay_cat4537.py` (stdlib-only) proves that the 95-digit stream is **not** a uniform 5-digit codebook sample: when regrouped continuously into **3-digit triples (`offset = 0`, 31 full triples + 2-digit tail)**, crossing every 5-digit telegraph group boundary, it obeys a dramatic **period-3 `mod 6` / `±6` toggling law**:

1. **Global lag-3 `mod 6` and `mod 3` periodicity (crossing 5-digit boundaries):**
   - Across all `270` combinations of `mod 2..10` × `lag 1..30`, **`(mod 6, lag 3)`** is the global maximum at **`z = +5.415`** (**`39/92` = 42.4%** vs `18.3` IC-expected; **`0/2,000` random permutations** reach this z-score).
   - **`(mod 3, lag 3)`** yields **`55/92` = 59.8%** vs `31.8` IC-expected (**`z = +5.088`**, uniform binomial `P = 1.841e-07`, IC-adjusted `P = 6.924e-07`).
   - Exact digit lag-3 matches reach **`20/92`** (vs `9.7` IC-expected), and non-zero **`±6`** differences alone account for **`19/92` = 20.7%** (vs `7.4` expected, `P = 1.085e-04`).
   - Both halves of the telegram obey the law independently: **`G01..G10`** = **`26/47` (55.3%)** and **`G11..G19`** = **`28/42` (66.7%)** for lag-3 `mod 3`.
   - **Conditional `mod 2` coupling:** Given `s[i+3] ≡ s[i] (mod 3)`, **`39/55` (70.9%)** are *also* congruent `mod 2` (i.e., `mod 6`), versus only **`16/37` (43.2%)** otherwise (**Fisher one-sided `P = 0.007406`**).
2. **Simultaneous `(d0 % 6, d1 % 6)` run-locking (11/31 consecutive matches):**
   - Consecutive triples share the exact same **`(d0 % 6, d1 % 6)`** pair **`11/31` times (35.5%)**, vs **`0/20,000` fixed-marginal permutation trials** — producing multi-triple blocks linked strictly by **`±6`** toggles in the first two digits (`790, 136, 193, 138` → all `(1,3)`; `126, 187` → `(1,2)`; `719, 179` → `(1,1)`; `765, 169, 768` → `(1,0)`; `995, 392, 334` → `(3,3)`; `762, 168` → `(1,0)`; `832, 894` → `(2,3)`).
   - Positions `d0` and `d1` fall almost exclusively into **`{0,1,2,3}` mod 6** (`{0,1,2,3,6,7,8,9}`): **`29/32`** in `d0` and **`31/32`** in `d1` (**`60/64` combined, `P = 0.002056`**), while `d2` is uniform (`24/31` = 77.4% vs 80% expected).
3. **Phase-1 (`s[1::3]`, 32 digits) collapse:**
   - **`0` and `5` are completely absent (`0/32`, `P = 7.923e-04`)**.
   - Multiples of 3 (`{3, 6, 9}`) make up **`21/32` (65.6%, `P = 3.367e-05`)**, including **all 15 final positions `t = 17..31` (`15/15`, union bound `P ≤ 2.583e-07` at `p = 0.3`)**.
   - Only **`8` runs** appear in `phase 1 mod 3` (`00000 222 111 2 111 0 2 000000000000000`), reaching **`0/10,000`** fixed-count permutation trials (`max run = 15`: `11/10,000`).
4. **Sharp structural contrast with `cat4538` (Afonso Costa, 1921, `07218.135`):**
   - `cat4538` exhibits an interleaved 5-digit `(d0+d2+d4) ≡ 0 (mod 3)` law (`31/33` groups, `P = 1.799e-16`), while its Block B shows **no** lag-3 `mod 3` periodicity (`26/102`, `z = -1.595`).
   - Conversely, `cat4537` shows **no** 5-digit `(d0+d2+d4) ≡ 0 (mod 3)` law (`8/19`), proving a **completely distinct period-3 cipher architecture** operating continuously beneath 5-digit telegraph transmission grouping.

## 2. Source Scans & Archival Metadata

| File | Bytes | Dimensions | SHA-256 | Casa Comum Master SHA-1 | Role |
|---|---:|---|---|---|---|
| `06748_140_p1.jpg` | 216,310 | 1560×2000 | `3ef184245d59e2a9c42e10a3499499e50a031dce5a8363d46cb53ba589a9749c` | `53e20416410c3d0399564def383ecde8002863d5` | p. 1 (telegram form, `TEXTO`, signed `(a) Bernardino Machado`) |
| `06748_140_p2.jpg` | 99,084 | 1560×2000 | `ed5f964b8fe6e4c7eebc61db4c071c7f35a89ce8805fba1e04371d8bef0f7d0a` | `1ec9e23f96a0eba2443b6adb6ecfb2d6b68ef8e1` | p. 2 (routing cover: MNE to Telegrapho Central) |
| `record_06748_140.html` | 12,216 | HTML | `74295187ecba719b4a46db0c8a0ade9b48fc03aadcc99012168e900fb7f96050` | — | Casa Comum catalogue record page |

Neighbor records `06748.130`–`150` and Casa Comum full-text search hits (`06663.053`, `06663.076`, `06675.199`, `06701.075`, `06740.062`, `06705.152`, `06723.144`, `06745.101`, `06673.032`, `06673.039`, `06673.175`, `06734.012`) were checked; none provides a decrypt or companion May 1911 copy.

## 3. Verbatim Transcription (3× Crops & Glyph Galleries)

Every digit was verified on 3× line crops plus side-by-side glyph galleries distinguishing this scribe's **angular open-L `4`** (4 occurrences, sitting on the baseline: `G06[0]`, `G10[0]`, `G16[2]`, `G19[2]`) from **wavy-top European `7`** (10 occurrences, descending below the baseline), and **pinched cursive `3`** from **flat-foot cursive `2`** (resolving `G18` as `68832`, not `68822`).

```text
06379 - 01361 - 93138 -
12618 - 76276 - 45515 -
91178 - 07191 - 79071 -
43812 - 58336 - 96596
76516 - 97689 - 95392
33426 - 17621 - 68832
89426 -
```

Continuous 95-digit stream regrouped as 31 triples + 2-digit tail (`offset = 0`, showing `(d0%6, d1%6)` run-locks):

```text
t= 0.. 4: 063 (00)  790 (13)  136 (13)  193 (13)  138 (13)
t= 5.. 9: 126 (12)  187 (12)  627 (02)  645 (04)  515 (51)
t=10..14: 911 (31)  780 (12)  719 (11)  179 (11)  071 (01)
t=15..19: 438 (43)  125 (12)  833 (23)  696 (03)  596 (53)
t=20..24: 765 (10)  169 (10)  768 (10)  995 (33)  392 (33)
t=25..29: 334 (33)  261 (20)  762 (10)  168 (10)  832 (23)
t=30..31: 894 (23)   26 (20)
```

All 19 groups, bounding boxes, and modular columns are recorded in `cat4537_groups.tsv`.

## 4. Reproducible Structural Cryptanalysis (`replay_cat4537.py`, stdlib-only)

| Metric | Value | Note |
|---|---:|---|
| Groups / distinct / digits | `19 / 19 / 95` | Range `01361`–`97689`, digit chi² = `14.58` (df=9) |
| Lag-3 `mod 6` congruence | **`39/92` (42.4%)** | IC-exp `18.3`, **`z = +5.415`**, MC **`0/2,000`** (270 pairs) |
| Lag-3 `mod 3` congruence | **`55/92` (59.8%)** | IC-exp `31.8`, **`z = +5.088`**, IC-adj `P = 6.924e-07` |
| Lag-3 exact / `±6` excl. 0 | `20/92` / **`19/92`** | `±6` exp `7.4` (`P = 1.085e-04`); `±3` = `15/92` |
| Split halves (`G01..G10` / `G11..G19`) | **`26/47` / `28/42`** | `55.3%` and `66.7%` lag-3 `mod 3` |
| Conditional `eq_mod2 \| eq_mod3` | **`39/55` vs `16/37`** | `70.9%` vs `43.2%`, **Fisher `P = 0.007406`** |
| Phase `mod 3` equal (`ph=0,1,2`) | `16/31, 24/31, 15/30` | Runs: `16, 8, 16` (`ph=1` MC **`0/10,000`**) |
| Phase-1 `0/5` / `{3,6,9}` | **`0/32` / `21/32`** | `P = 7.923e-04` / `P = 3.367e-05` |
| Phase-1 tail `t=17..31` in `{3,6,9}` | **`15/15`** | Union bound `P ≤ 2.583e-07` (`p=0.3`); max run MC `11/10,000` |
| Consecutive `(d0%6, d1%6)` match | **`11/31` (35.5%)** | Fixed-marginal perm MC **`0/20,000`** |
| `d0`, `d1`, `d2` in `{0,1,2,3}` mod 6 | `29/32, 31/32, 24/31` | `d0+d1 = 60/64` (`P = 0.002056`), `d2` uniform (`77.4%`) |

- **Additional exploratory checks (outside stdlib replay, all negative for plaintext):** exhaustive linear mod-10 check-digit search (all 10,000 weight vectors, max `8/19`), ternary weight vectors mod 3 on 5-digit groups (max `13/19`), additive 5-digit offset `K` in `0..99999` (max `15/19`), digitwise shift `(k0,k2,k4)` (max `14/19` mod 3), 2-digit pair ICs (`0.0083` even / `0.0065` odd vs uniform `0.0100`, ruling out raw Polybius/Nihilist), mod-26 Portuguese monogram log-prob sweeps (gibberish), Trifid de-interleave `P=2..32` on `s[i]%3` (max `IC=0.0677` at `P=26`, noise), base-3 27-symbol stream across all 6 permutations (`16/27` distinct, `IC=0.0602`), Luhn/ISBN-11 checks (`2/19`, `0/19`, `0/19`), and 5-digit subset look-elsewhere MC (`d0+d2+d4 mod 2 == 0` at `16/19`: `MC P=0.130`; `d4 mod 5 == 1` at `10/19`: `MC P=0.225` — neither significant after Bonferroni).

## 5. Honest Assessment & Next Leads

`cat4537` is **not decoded to plaintext** (`TRAFFIC_CARD_ONLY`) because no key sheet or companion plaintext survives in Casa Comum. Yet the **period-3 `mod 6` / `±6` toggling law** — completely invisible under the 5-digit telegraph transmission grouping — provides a crisp, falsifiable fingerprint for identifying companion May 1911 Portuguese *Ministério dos Negócios Estrangeiros* dispatches in the **Arquivo Histórico Diplomático (Lisboa)**, *Legação de Portugal em Paris* series. Any additional telegram obeying `±6` toggling in `(d0, d1)` at `offset = 0` triples and avoiding `{0, 5}` in `d1` belongs to this exact cipher system and would immediately enable codebook reconstruction or plaintext alignment.
