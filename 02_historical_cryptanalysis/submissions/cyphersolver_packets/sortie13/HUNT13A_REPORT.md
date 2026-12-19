# Sortie 13 / Hunt 13A — `ADFGX` Spring Offensive Known-Key Surgery (`Mar 29 / Apr 1 / Apr 5, 1918`)

- **Desk:** `desk2-crypt` (Hut 6 Cryptanalysis & Quantitative Verification)
- **Date:** 2026-12-19
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (`0` forced plaintexts across `13` open `Not deciphered` intercepts; **`1` landmark archival/cryptanalytic discovery** proving `5` of the `7` open `key-1918-03-29` intercepts belong to a **homogeneous second, unrecovered `ADFGX` key**, `χ² = 88.11`, `df=4`, **`p = 3.323e-18`** vs `MAR29`!)
- **Outbound Ops:** None (no GitHub pushes/issues/comments, no emails sent).

---

## 1. Corpus, Gate 1 Badges & Key Verification

All `91` message pages across the three solved key days were fetched politely and audited directly from raw HTML:

| Key Day | Total | Solved | Open (`Not deciphered`) | Solved Symbol `n` | Empirical `A / D / F / G / X` |
|---|---:|---:|---:|---:|---|
| `key-1918-03-29` | `47` | `40` | `7` | `7,525` | `14.14% / 25.40% / 26.99% / 15.16% / 18.31%` |
| `key-1918-04-01` | `19` | `18` | `1` | `2,575` | `22.10% / 24.23% / 17.17% / 20.16% / 16.35%` |
| `key-1918-04-05` | `25` | `20` | `5` | `3,473` | `12.53% / 13.96% / 19.64% / 20.41% / 33.46%` |
| **Total** | **`91`** | **`78`** | **`13`** | **`13,573`** | **`3` distinct solved keys** |

- All `13/13` open intercepts carry literal `Not deciphered` HTML badges.
- All `78/78` solved pages map to **exactly `3` `(Polybius 5×5, transposition key)` pairs**:
  - `MAR29` (`w=19`, French Service du Chiffre / Painvin): `[18,13,1,9,12,16,7,2,10,17,6,15,5,19,11,14,3,8,4]`, grid `YUWZT/KHEVF/LIMSN/BRDGO/CXAQP`. Exact 100.0% round-trip verified on `No. 2` part 3 (`L=112`).
  - `APR01` (`w=20`, Painvin / U.S. G.2 A.6, Childs 1919): `[13,3,18,7,6,11,4,19,9,16,8,5,17,2,10,15,1,14,12,20]`, grid `GZKNB/SAREY/LCPHX/UOWDQ/ITFVM`. Exact 100.0% round-trip verified on `LU v AG 1053` (`L=128`).
  - `APR05` (`w=19`, Painvin): `[18,3,10,6,16,14,4,5,17,8,15,11,2,13,7,1,12,9,19]`, grid `DMQYH/PBZLT/WGNAR/KXFSI/UCVOE`. Verified on `No. 1` (`L=82`, `STATXGEHTSECHSVORMFGEF?EHTSSTANHXTRANSAOY`).
- Also loaded `MAY28` (`w=19`) and `MAY30` (`w=17`) for cross-key checks (`0` hits across all `5` published keys).

---

## 2. Landmark Finding — Five Open `key-1918-03-29` Intercepts Share a Distinct Unrecovered Key

Chi-square comparison against the exact empirical symbol distributions of all three solved key days cleanly partitions the `13` open intercepts into **two distinct classes**:

### 2.1 Homogeneous Second-Key Cluster (`n = 462` unique symbols, `5` intercepts)

Pooled frequency: **`A: 22.73% (105), D: 14.50% (67), F: 16.45% (76), G: 19.91% (92), X: 26.41% (122)`**.

| Slug | Header / Time | Unique `n` | `A / D / F / G / X` | `χ²` vs rest (`df=4`) | `p`-value |
|---|---|---:|---|---:|---:|
| `paaa-ticom1729-19180329-no1-adfgx` | `0 h 42`, `IR - VE`, `CHI 74` (`69` present) | `69` | `17 / 7 / 10 / 16 / 19` | `1.86` | `0.7620` |
| `paaa-ticom1729-19180329-no7-adfgx` | `3 h 35`, `WO - v - NM` (incl. `No. 6`/`8` overlaps) | `136` | `29 / 15 / 30 / 27 / 35` | `5.49` | `0.2407` |
| `paaa-ticom1729-19180329-no12-adfgx` | `08.22 / 0710`, `DR - v - XD`, `CHI 84` (`No. 25` dedup) | `84` | `17 / 16 / 13 / 15 / 23` | `2.06` | `0.7253` |
| `paaa-ticom1729-19180329-no14-adfgx` | `8 h 30`, `.. FS`, `CHI 73[?]` (`78` present) | `78` | `17 / 12 / 15 / 14 / 20` | `0.73` | `0.9476` |
| `paaa-ticom1729-19180329-no74-adfgx` | `18 h 58`, `FR - v - DK`, `CHI 100` (`5` `?`) | `95` | `25 / 17 / 8 / 20 / 25` | `6.39` | `0.1717` |

**External rejection of all three solved key days (`df=4`):**
- vs `key-1918-03-29`: **`χ² = 88.11` (`p = 3.323e-18`)**
- vs `key-1918-04-01`: **`χ² = 46.87` (`p = 1.623e-09`)**
- vs `key-1918-04-05`: **`χ² = 47.80` (`p = 1.039e-09`)**

**Key corroboration:** Station pair `WO - v - NM` transmitted open `No. 7` at `3 h 35` (`A:23.0%, D:10.9%, F:21.9%, G:18.8%, X:25.4%`), and less than 2.5 hours later transmitted solved `No. 10` at `5 h 58` on `MAR29` (`A:14.7%, D:24.7%, F:23.5%, G:15.3%, X:21.8%`). This explains why Painvin's group could not read even complete `No. 12/25` (`CHI 84`, deduplicated via `No. 25` to `84` clean symbols) under `MAR29` — no transposition repair can alter symbol frequencies produced by a different Polybius square.

*(Note: Blind `adfgx_solver` IC scan on `[no12(84), no14(78)]` = `81` pairs across `k=10..22` yielded `0.0608..0.1133`, flat against 3-seed shuffled nulls at `k=17..21`: `0.0849..0.1133`. At `81` clean pairs, blind key recovery is below Hunt 12B's overfitting wall.)*

---

## 3. Known-Key Surgery on the Remaining `8` Day-Compatible Intercepts

All `8` remaining open intercepts are statistically consistent with their filed day key (`χ² = 1.64..8.01`, `df=4`):
- `MAR29`: `no69` (`n=142`, `χ²=2.12`, `CHI 206` w/ 2 gaps), `no78` (`n=34`, `χ²=6.35`, `GR 7`)
- `APR01`: `no1` (`n=46`, `χ²=8.01`, `ZI 46`)
- `APR05`: `no15` (`n=74`, `χ²=1.64`, `ZIF 116` w/ 36-char `(couvert)` gap), `no16` (`n=33`, `χ²=4.98`, `ZIF 33`), `no27` (`n=22`, `χ²=6.72`, `ZIF 22`), `no28` (`n=70`, `χ²=5.68`, `75` odd w/ `5` `?`), `no33` (`n=56`, `χ²=5.16`, `CHI 56`)

### 3.1 Calibrated 24-Core C++17 Surgery Engine (`adfgx_surgery_24core.cpp`)
- **Calibration PASS:** Synthetic corruption of solved `APR05 No. 1` (`del17 + insX40`) recovered exact plaintext `STATXGEHTSECHSVORMFGEF?EHTSSTAN?XTRANSAOY` in `0.27s` (`metric = -4.734`, `cnt = 30`).
- **Sweeps executed (`0` breaks):**
  - Cross-key check across all `5` published keys (`MAR29`, `APR01`, `APR05`, `MAY28`, `MAY30`)
  - Exhaustive `ed2` (`ins2`, `del2`, `del1+ins1`, `1-col-swap + ins1/del1`) on `APR05 No. 33`, `No. 28`, `No. 16`, `APR01 No. 1`, `MAR29 No. 78`, and `MAR29 No. 12/25`
  - `gap2` (`L = 110..124`, incl. 1-char ins/del inside `p1`/`p2`) on `APR05 No. 15`
  - `gap3` (`L = 200..212`, all `(g0, g1, g2)` triples) on `MAR29 No. 69`
  - `5`-letter group swaps, moves, and deletions on all clean intercepts
  - Alternate grid fills (`short_r`, `bot_up`, `enc_dir`, `rev_ct`, `rect_pad`, `boust`), `ao/ro/rrk` orders, and `trim(0..10,0..10)` / `pad(0..20,0..20)`

### 3.2 Honest Bonferroni Rejections of Two Near-Misses
1. **`APR05 No. 15` (`ZIF 116`, `gap=36`, zero free parameters):** `D?QX???T?S?CHE?????X?KS??E??E?WEL?????T?UN??R??N??XS?????S` (`bg = -3.135`, `MC 1,541/10,000`, `p = 0.1541`) → **REJECT**.
2. **`APR05 No. 28` `trim(3,1)` (`L=71`, `W?LBVRILNHNESEIDWEHRIE?NVOMUPSRSP??`):** Single-test `10,000`-trial MC hit `4/10,000` (`Z = +5.06`), **but Bonferroni-corrected scan MC** (200 random 19-col keys each allowed best `trim(0..10,0..10)`) gave **`20/200` (`10.0%`)**, and exhaustive `5^5 = 3,125` `?`-completions peaked at `-5.689` (`WVLBVRILNHNESEIDWEHRIEUNVOMUPSRSPOH`, incoherent) → **REJECT_FALSE_POSITIVE**.

### 3.3 Operational Diagnosis
As shown by solved `PAAA S 8` siblings (`APR05 No. 2` had a lost leading 5-letter group *plus* 4+ corrupted letters; `APR05 No. 9` had 2 trailing extra letters *plus* 3+ corrupted letters including non-`ADFGX` `U`), the `8` day-compatible open intercepts exceed 1–2 edit surgery and require either original folio-scan verification or multi-error probabilistic beam decoding guided by known-key column constraints.

---

## 4. Next Recommended Steps
1. **Hunt the second `29 March 1918` key (`A:22.7, D:14.5, F:16.5, G:19.9, X:26.4`):** Check `PAAA S 8 / TICOM 1729` (28 March 1918 or parallel Army key) for additional intercepts matching this `5`-message cluster (`no1, no7, no12/25, no14, no74`) — combining even `3–4` more clean messages would unlock a second full Spring Offensive key day!
2. **Folio-scan check** on `APR05 No. 15`, `No. 28`, `No. 33`, and `MAR29 No. 69` to resolve multi-letter Morse copy slips (`U`/`D`, `A`/`D`, missing groups).
