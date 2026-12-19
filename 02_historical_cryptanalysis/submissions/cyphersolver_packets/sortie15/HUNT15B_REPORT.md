# Hunt 15B — Wide WWI Vault Cross-Key Sweep & Structural Classification (`ww1ciphers.com`)

**Sortie:** 15 / Hunt 15B (Desk 2 — Hut 6 Cryptanalysis & Quantitative Verification)  
**Verdict:** `TRAFFIC_CARD_ONLY` (0 full-plaintext breaks; **1 landmark structural discovery** on `nara-rg59-m316-r141-0108-1` & `-2`, plus quantitative proof of `ADFGVX` key heterogeneity across `key-not-established`).  
**Compliance:** `robots.txt`-compliant — **`/api/bootstrap` only** + **`89 / 120`** polite HTML page fetches (`0.45s` delay). Reused **192 cached list routes** from Desk 1's Hunt 11B census. **Zero** outbound GitHub writes or emails. **Zero** already-exhausted circuits re-run.

---

## 1. Executive Summary

1. **Wide Vault Coverage (`1,372` nav routes, `165` message families):**
   - Reusing Desk 1's cached census (`192` routes) verified **25 classical cipher families with zero open messages** (including `caesar` 0/3, `chi-transposition` 0/69, `fuer-god` 0/93, `single-transposition` 0/10, `mata-hari` 0/14, `greek-palace-cipher` 0/12, `georgian-checkerboard` 0/8, `bulgarian-sittler` 0/14, `persian-two-figure` 0/4, `vigenere-auckland` 0/2, and all `substitution-*` / `transposition-guaymas` / `waberski-cipher` / `woerndle-cipher` / `cipher-777` / `chak` / `pqr-cipher` / `fleet-letter-cipher-1915` / `fort-screven-substitution` / `general-staff-checkerboard-1914` / `victorica-abc-concealment` / `von-papen` collections).
   - Excluded all 8 already-exhausted circuits (`ura-go-ko-sd` Dec 1914, `dt_wf` 1914–1915, `abc` 1915, `alachi` Berlin–Tiflis Jul 1918, `gh-dh` Feb 1915, `adfgx` Mar 13/29/Apr 1/5, `soviet-transposition` 1921, `london-wireless` Jan 1916).
   - Sampled and excluded 4 non-classical codebook collections (`us-green-cipher` 10-letter codebook, `east-africa-1914-1915` 10-letter codebook, `spanish-coast-1917` 10-letter codebook, `cpusa-1920-1921` line/letter book code).
2. **Verified 34-Key Transposition Library (`100.0%` exact round-trips):**
   - **18/18 `ADFGVX` keys** (`17` Eastern Front + `1` Western Front *Radiogramme de la Victoire*, 1 June 1918, crediting Norbert Biermann and original contemporary solvers) — **18 PASS, 0 FAIL** (`rt_exact=True` on full squares; `transpo_rt=True` on partial squares with `?`s).
   - **3 `ADFGX` keys** reused from Sortie 13A (`MAR29`, `APR01`, `APR05`, crediting Painvin's *Service du Chiffre*).
   - **6 `Übchi` / `ABC` keys** reused from Sortie 12A (`ZUM STURM`, `EISERNES KREUZ`, `MAGDEBURG`, `19150121`, `19150304`, `19150306`).
   - **7 newly extracted Wave 3 keys** (`ALACHI`: `bükchi`, `monchi`; `CHI`: `r1241-0089` w=11, `r1249-0690` w=14; `Single Transposition`: `SCHLACHT BEI SEDAN` w=16, `FRISCH GEWAGT IST HALB GEWONNEN` w=27, Brussels `img080` w=12) — **7 PASS, 0 FAIL** bijection checks; `FRISCH GEWAGT` decrypts `nara-rg242-t149-r388-0782` cleanly to `INBUENOSAIRESLAGERNDESCHINININSTRUMENTEMEDIKAMENTEWERDENDURCHBRAUSSMAHNUNDCODE...`.
3. **24/24 Literal Raw-HTML `Not deciphered` Badges Verified:**
   - 6 open `ADFGVX` messages (`key-1918-10-04` `p70b` + all 5 `key-not-established`: `p73a`, `p145a`, `p170a`, `p194d`, `p198d`).
   - 16 unchecked 1915 5-letter-group messages (13 `SHD 1K686` + 3 `NARA RG 242 T1022 r1218` mixed-case/Greek/umlaut *Funkspruch* forms).
   - 2 open 1922 Persian diplomatic Moscow–London/Teheran messages (`nara-rg59-m316-r141-0108-1`, `-2`).

---

## 2. Landmark Structural Discovery — 1922 Persian Diplomatic Messages (`nara-rg59-m316-r141-0108-1` & `-2`)

Previously tagged **"Cipher not identified"** and transmitted in **5-letter cable groups** (signed `OCHAVEROL MEMALEK`, `Moscow -> London`, headed *"seems to be addressed Teheran"*, 13 March / 11 April 1922, NARA RG 59 M316 roll 141 frame 0108).

**Proof that BOTH telegrams use a PERIOD-3 (3-letter) codebook transmitted in 5-letter groups:**

| Metric | Value | Comparison / Null Control |
|---|---|---|
| **Zero-free-parameter check** (`0108-1` 249 chars + `0108-2` pre-ellipsis 249 chars, fixed `phase=0`) | **33 aligned trigram pairs** | Off-phase `+1`: **2**; off-phase `+2`: **4** (`8.25×`–`16.5×` phase lock) |
| **10,000-trial letter-shuffle MC** (zero-free-parameter) | **`0 / 10,000` exceed** (Rule-of-Three $p < 0.0003$; $\times 3$ phases $< 0.0009$) | `max_rand = 7` vs `obs = 33` |
| **5-segment slip-restored alignment** `(1, 2L, 2R, 2E, 2S) = (0, 0, 0, 2, 1)` | **48 aligned trigram pairs**, **210 trigrams**, **181 unique** | Off-phase `+1`: **4**; off-phase `+2`: **10** |
| **10,000-trial letter-shuffle MC** (5-segment) | **`0 / 10,000` exceed** (`max_rand = 9` vs `obs = 48`) | Note: $\times 243$ Bonferroni over all $3^5$ phase quintuples yields Rule-of-Three upper bound $0.0729$; the zero-free-parameter test carries the primary proof! |
| **Cross-message shared 3-letter codewords** (`0108-1` $\cap$ `0108-2`) | **8 shared codewords:** `CMY`, `HRO`, `MAY`, `NST`, `PCR`, `RZY`, `UCB`, `VFN` | Top repeated: `VFN`(5), `MAY`(5), `NST`(4), `RZY`(4), `QBO`(3) |
| **Positional IC across all 210 aligned codewords** | **pos 1/3: `0.0423`, pos 2/3: `0.0423`, pos 3/3: `0.0575`** | Independently peaks at **pos 3/3** in `0108-1` (`0.0608`), `0108-2 pre-ellipsis` (`0.0568`), and `0108-2 post-STOP` (`0.0506`) |

**Exact single-letter drop localized:** Inside `0108-2` pre-ellipsis (`249` chars), the sole **4-letter group `DYER`** sits at `pos 215` ($215 \equiv 2 \pmod 3$). Inserting 1 missing letter before/inside `DYER` (`UCB NV[?] DYE RZY`) restores **`RZY`, `UZS`, `NST`, and `QZY`** simultaneously back to `phase = 0`. In `0108-2` post-`STOP` (`91` chars), `phase = 1` aligns `MAY` (`pos 49`, $49 \equiv 1 \pmod 3$) and restores the pos-3 IC peak (`0.0506`).

---

## 3. `ADFGVX` Eastern Front Open Intercepts (`6` Messages, `324` Cross-Pairs Tested)

All `6` open `ADFGVX` intercepts were tested against:
1. All **21 same-day/cross keys** (`18` `ADFGVX` + `3` `ADFGX`) × `12–16` edge/reversal/hyphen-strip variants.
2. Full **`18 × 18 = 324` `(permutation_i × square_j)` cross-pairs** (raw, reversed, stripped) per message.
3. **`p70b` 4-gap jam surgery** (`1,080` trials across `g0..g3 ∈ 0..5`, plus `(padL, padR)` `0..21`, inverted perm, bigram-IC, and low-digit checks).
4. **`p198d` 5-char missing insertion** (`6` nearby keys × `166` positions = `996` trials).

**Result: Zero breaks.** Every apparent interim bigram-IC elevation failed Monte Carlo control (pure symbol-frequency skew):
- `childs-ef-p73a-adfgvx` ($n=176$): `obs_max_bic = 0.0483`, `MC_mean_max = 0.0466`, **`p = 0.204`**.
- `childs-ef-p170a-adfgvx` ($n=106$): `obs_max_bic = 0.0530`, `MC_mean_max = 0.0502`, **`p = 0.236`**.
- `childs-ef-p194d-adfgvx` ($n=45$): `obs_max_bic = 0.0519`, `MC_mean_max = 0.0529`, **`p = 0.596`**.

**Key Heterogeneity Finding (Contrast with Sortie 13A `MAR29`):**
Unlike Sortie 13A's homogeneous `MAR29` second-key cluster (`5/7` open intercepts sharing one unrecovered key), the `5` `ADFGVX` `key-not-established` intercepts are **mutually heterogeneous** in symbol frequencies:
- `p73a` vs `p170a`: **$\chi^2 = 47.69, p = 4.10 \times 10^{-9}$**
- `p73a` vs `p145a`: **$\chi^2 = 36.64, p = 7.07 \times 10^{-7}$**
- `p73a` vs `p198d`: **$\chi^2 = 29.72, p = 1.67 \times 10^{-5}$**
- `p170a` vs `p198d`: **$\chi^2 = 25.48, p = 1.13 \times 10^{-4}$**
- `p145a` vs `p170a`: **$\chi^2 = 23.75, p = 2.43 \times 10^{-4}$**

This quantitatively proves the `5` `key-not-established` intercepts span **at least 3–4 distinct unrecovered `ADFGVX` keys** (consistent with their dates: 26 Oct/8 Nov, 6 Nov, 9 Nov, 15 Nov 1918). `childs-ef-p70b-adfgvx` (`key-1918-10-04`, 18/19 solved) matches `key-1918-10-04`'s symbol distribution best (`chi2 = 3.2, p = 0.665`), yet resists all `1,080` 4-gap jam-surgery trials.

---

## 4. 16 Unchecked 1915 Five-Letter-Group Intercepts (`SHD 1K686` + `NARA RG 242`)

- **13 `SHD 1K686` alphabetic messages** swept against all **34 unique transposition keys** (single & double columnar, forward/reversed, `nulls = 0..6`) plus **ABC period-3 shift patterns** (`6` permutations of `(0,1,2)` × `w=0,8..25` × `row/diag/col` modes) and periodic Vigenère IC checks (`p=2..10`).
  - **Result: Zero breaks** (`Strong ABC candidates flagged: 0`; highest German quadgram score `-5.956` on 44-char `19150305-hr-v-tl-1018`, consistent with short-text noise).
  - Note: `shd-1k686-134-19150305-hr-v-tl-1018` (`n=44`, `DE r0=+0.681`, header `UB`) and `shd-1k686-134-19150315-fu-od-v-gd-2102` (`n=84`, clean, `DE r0=+0.594`, `IC-X=0.0571`) remain clean pure-transposition candidates for future targeted C++ key-search sorties.
  - Note: `shd-1k686-134-19150512-zy-v-zx-0839` (`n=105`, `IC=0.0542`) and `0911` (`n=93`, `IC=0.0453`) carry French worksheets recording failed standard `ABC` shift trials on 20-column grids; neither responded to any permutation of `(0,1,2)` across `w=8..25`.
- **3 `NARA RG 242 T1022 r1218` mixed-case/Greek/umlaut *Funkspruch* intercepts (`0758`, `0759`, `0760`, Dec 1915):** Confirmed as an **Imperial German Navy High Seas Fleet cipher** using distinct `F/f`, `E/e`, `ch`-as-one-sign, umlauts (`ä, ö, ü`), and Greek letters (`α, β, δ, ε, λ`) — explicitly preserved on frame `0760` as a blind trial decipherment (*Umsetztafel* + war signal book key; incompatible with standard 26-letter transposition).

---

## 5. Verification & Provenance

Run `verify_hunt15b.py` (independent deterministic check of SHA-256 manifest, raw-HTML `Not deciphered` badges, all `18` `ADFGVX` round-trips, all `7` Wave 3 key bijections, exact `0108-1`/`0108-2` trigram counts, and zero forbidden-path strings).
