# Catalogue #12234 — Structural Cryptanalysis & Unicity Audit

- **Target:** Soviet six-figure radiogram `RAK` to `5SN` no. `8302` (`sledite`), Lwow reception `1511` of 27 November 1921 (`15:45`; closing note `rdt lwcw da 267 godz 8:08 stop plut heidrich`).
- **Archive & Shelfmark:** Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (CAW-WBH), Warsaw, NDWP Division II, `I.301.8.664`, part 3, PDF pp. `112–113` (sheet II marked `II, do N 1511`, top-right pencil `380`, bottom-right `347`; p. 112 red-pencil header `Kwadrat`).
- **Verdict:** **`UNSOLVED_STRUCTURAL_ANALYSIS`** — Complete 4x-verified verbatim transcription, decisive mathematical separation from `Kwadrat`, `#12235`, `#12236`, and all single-table / additive / monoalphabetic period-3 models, identification of a **period-3 homophonic (or syllabic-homophonic) 3-slot mechanism with adjacent-code homophone grouping**, and quantitative unicity proof showing why the single `186`-group witness (`192` active slot-specific symbols over `558` pairs) cannot be solved ciphertext-only without a post-July-1921 key register or a longer sister intercept.
- **Attribution:** Analysis and verification scripts assisted by Google Gemini (via Google Antigravity).
- **License:** MIT (scoped to this packet; see `LICENSE`).

*(Note on prior context: Clear-text Polish and Soviet routing headers name `RAK`, `5SN`, Lwow, and 27 November 1921; cryptanalysis below is ciphertext-only with respect to key material.)*

---

## 1. Archival & Prior-Work Verification

1. **Openness:** Open in the `cyphersolver` catalogue (`#12234`, zero dedicated `targets/` folder, zero matching GitHub issues). Prior survey work (`research/hunt_2026-12-23/wbh_x2/`) separated `#12234` from Second Army relay `987` (`p. 106`, `#12235`) and Brest relay `98` (`pp. 114–115`, `#12236`) and noted the Polish Cipher Bureau's abandoned pencil Kwadrat pairs under the first seven groups of `p. 112`.
2. **Polish Cipher Bureau key books (`CAW-WBH I.301.8.631`, parts 1–5, `485` pages inspected):**
   - All five archived volumes (*Ksiegi rozwiazanych szyfrow Armii Czerwonej*, Books Nr. `24–44`) terminate in **July 1921** (latest dated 6-figure entry: `I.301.8.631/4 p. 84`, Petrograd–Murmansk 6-figure key solved `30.VII.21`; note `I.301.8.631/3 p. 100` `"Kommuna"` is dated `22.II.21`, February, not November). Consequently, late-November 1921 `RAK` keys are absent from the digitized `I.301.8.631/1–5` register.
   - Nevertheless, `I.301.8.631/3–4` documents direct Red Army structural precedents for every individual feature observed in `#12234`: multi-column 6-figure slot tables (`"Revoliutsionnyi"`, `631/4 pp. 1–2`), sparse/empty-row 10×10 tables (`"Kommuna"`, `631/3 p. 100`; `"Kater"`, `631/4 p. 94`), parity-restricted tables (`"128453"`, `631/4 pp. 51, 79`, odd columns only), contiguous-range homophone blocks (`631/4 p. 95`), and 10×10 syllabic-plus-letter tables (`"Lag"`, `631/4 p. 68`).
3. **Adjacent `I.301.8.664/3` messages checked directly on scans:**
   - **`p. 106` (`#12235`, 13 Nov 1921, Second Army relay `987`):** Distinct system — `1x` pairs are abundant (`16, 17, 18, 12, 11`), digits `0` and `9` are rare, and groups `615817` / `527427` repeat.
   - **`p. 110` (20 Nov 1921, `6 ng de rak sledite 2 oasta`, relay `1496`):** Standard **Kwadrat** (confirmed directly by the Bureau's pencil arithmetic on row 3, e.g., `349832 -> 17 57 = м о`, `353496 -> 24 13`, `437756 -> 91 99`, `235361 -> 14 15`).
   - **`pp. 114–115` (`#12236`, 14 Dec 1921, `RAK -> 6HG` Brest relay `98`):** Distinct single-table `47`-pair homophonic system (`IC = 3.141`, identical slot ICs `3.14 / 3.35 / 3.16`, strong lag-1 self-repeat repulsion `4` vs `14.89`, and strong `H1 -> H2` homophone drift `85 -> 99`).
4. **Known-key sweeps (all negative):** All `59` unique 2-digit Cyrillic tables from `targets/` (tested across raw `(12,34,56)`, `(23,45)`, Kwadrat sub/add, all `100` mod-100 shifts, digit swaps, and per-slot shifts) and all `1,440` Kwadrat-with-carry `(pair ± key_pair) mod 100` rules (`0` hits with `IC > 1.30`) yield no Russian plaintext.

---

## 2. 4x Visual Paleographic Audit & Verbatim Corpus

Native-resolution scans of `p. 112` (`2648×3976`) and `p. 113` (`2567×4186`) were re-inspected at 4x magnification on all irregular tokens and all apparent `1x` pairs:

- **Critical 4x visual correction (`p. 113 r02` token 1):** Previously read as `411066` (the sole apparent `1x` pair in slot 2). At 4x native zoom, the second symbol is an unambiguous **Hughes blank/colon smudge `:`** (two vertically aligned dots matching `9:87703` on `p. 113 r09`), lacking the distinct serif foot of every printed `1` on the tape (`717314`, `4051266`, `8051573`, `"88551`). The true raw-ink reading is **`4:1066?`** (5 digits with internal colon).
- **Verified `1x` occurrences (`2 / 558 = 0.36%`):** Only two genuine `1x` pairs survive in the entire clean corpus, both in slot 3 (`p. 112 r03` `665819` -> `19` and `p. 113 r01` `717314` -> `14`). Slots 1 and 2 contain **zero** `1x` pairs (`0/186` and `0/186`).
- **Corpus totals (strictly raw-ink, unbroken runs never bridging gaps or damaged tokens):**
  - `204` total tokens (`124` on `p. 112`, `80` on `p. 113`) = **`186` strictly clean 6-digit groups** (`118` on `p. 112`, `68` on `p. 113`) + **`18` irregular/flagged tokens**.
  - `186` clean groups = **`558` two-digit pairs** partitioned into **`21` unbroken clean runs** (`537` adjacent pair-bigrams).
  - **Hughes-punctuation sensitivity check (`192` groups):** Six irregular tokens carry only a Hughes figure-shift quote (`"` = shifted `2` in `"88551?` = `288551` and `"15146?` = `215146`; leading `"` before `"046368?` = `046368`) or internal punctuation (`59;8761?`, `548;204?`, `9:87703?`). Restoring them (`192` groups) preserves `1x = (0, 0, 2)` and even-tens `= (116, 125, 146)` (`60.4%, 65.1%, 76.0%`) identically. All primary statistics below use strictly the `186` unedited raw-ink groups.
- **Polish Bureau Kwadrat pencil verification (`p. 112` rows 1–2):** All 7 pencilled group conversions (`079495->7444`, `226324->0218`, `328547->9127`, `004720->0472`, `954755->6980`, `662420->0282`, `644504->8096`) match `(b-a)(c-f), (d-a)(e-f) mod 10` exactly; Kwadrat-rule pair `IC = 1.085` (near-random), confirming why the Bureau abandoned Kwadrat immediately.

---

## 3. Verified Structural Signatures (`N = 5,000` Exact Permutations)

All permutation p-values are computed deterministically (`seed = 20261226`, `N = 5,000`) in `verify_cat12234.py` using exact `(ge + 1) / (N + 1)` bounds (never reporting `p = 0.0000`).

### 3.1 Period-3 Tens Asymmetry, Monotonic Slot-IC Gradient & Static Sheet Stability

| Position / Metric | Slot 1 (`pos 1–2`) | Slot 2 (`pos 3–4`) | Slot 3 (`pos 5–6`) | Global (`558` pairs) |
|---|---:|---:|---:|---:|
| Distinct 2-digit pairs | `65` | `64` | `63` | `87` (`192` slot-symbols) |
| Pair IC (`×100`) | **`1.552`** | **`1.813`** | **`2.244`** | `1.557` (`(23,45)`: `1.513`) |
| Tens = `1` (`1x`) count | **`0 / 186`** (`0.0%`) | **`0 / 186`** (`0.0%`) | **`2 / 186`** (`1.1%`) | **`2 / 558`** (`0.36%`) |
| Even tens (`0,2,4,6,8`) | `113 / 186` (`60.8%`) | `121 / 186` (`65.1%`) | `141 / 186` (`75.8%`) | **`375 / 558`** (`67.2%`) |
| Top 3 pairs | `98(7), 03(6), 07(6)` | `47(12), 48(8), 46(7)` | `61(15), 20(13), 66(7)` | `47(23), 61(22), 20(18)` |

- **Tens distribution counts (`0..9`):**
  - `p1` (`s1` tens): `0:22  1:0  2:17  3:19  4:10  5:14  6:41  7:20  8:23  9:20`
  - `p3` (`s2` tens): `0: 6  1:0  2: 5  3: 4  4:49  5:27  6:30  7:17  8:31  9:17` (`91.9%` in `40..99`)
  - `p5` (`s3` tens): `0:10  1:2  2:30  3:11  4:39  5:18  6:49  7: 8  8:13  9: 6` (`79.0%` in `20..69`)
- **Cross-slot homogeneity (df = 9):**
  - **Tens:** `chi2(p1, p3) = 58.75`, `chi2(p1, p5) = 46.06`, `chi2(p3, p5) = 47.49` (all `p < 10^-6`).
  - **Ones:** `chi2(p2, p4) = 6.94`, `chi2(p2, p6) = 15.65`, `chi2(p4, p6) = 13.29` (homogeneous).
- **Sheet stability (`p. 112` `n=118` vs `p. 113` `n=68`, df = 9):** `chi2 = [2.87, 8.45, 7.21, 12.13, 9.41, 5.89]` (all `< 16.92`, `p > 0.20`), proving a single static system across both sheets with zero key drift.
- **Unshifted even-tens optimality:** Across all `100` mod-100 shifts `(x + k) mod 100`, `k = 00` already attains the global maximum even-tens count (`375 / 558`), proving the even-tens bias and `1x` absence are native properties of the transmitted pairs (not shifted by a constant additive).
- **Significant monotonic slot-IC gradient:** `IC(s3) - IC(s1) = 2.244 - 1.552 = 0.692` (`ge = 16 / 5,000`, **`p = 0.00340`**). Because any bijective transformation of `00..99` (additive, affine, or arbitrary permutation) strictly preserves slot IC, this single test **mathematically rules out** any mechanism in which slots 1, 2, and 3 are bijective transforms of one underlying alphabet.

### 3.2 Strictly Sequential Period-3 Phase-Locked Stream & Adjacent-Code Clustering

| Test (`21` unbroken runs, `537` adj. bigrams, `N = 5,000`) | Observed | Null Mean | `ge / N` | Exact `p` |
|---|---:|---:|---:|---:|
| Unbroken Bigram IC (`×10,000`) — ALL | **`4.17`** | `2.45` | `2 / 5,000` | **`0.00060`** |
| Transition `s1 -> s2` (`186` bigrams) | **`6.97`** | `2.81` | `24 / 5,000` | **`0.00500`** |
| Transition `s2 -> s3` (`186` bigrams) | **`10.46`** | `4.06` | `5 / 5,000` | **`0.00120`** |
| Transition `s3 -> next s1` (`165` bigrams) | **`8.87`** | `3.48` | `29 / 5,000` | **`0.00600`** |
| Same-phase bigram repeats (full runs) | **`42`** | `16.53` | `0 / 5,000` | **`0.00020`** |
| Diff-phase bigram repeats (full runs) | `18` | `18.75` | `2,957 / 5,000` | `0.59148` |
| **Same-phase repeats (excl. 3× repeat span)** | **`25`** | `14.82` | `48 / 5,000` | **`0.00980`** |
| **Diff-phase repeats (excl. 3× repeat span)** | `15` | `16.75` | `3,479 / 5,000` | `0.69586` |
| **Adjacent `(x, x+1)` context sim (full runs, `n=57`)** | **`0.1232`** | `0.0894` | `5 / 5,000` (`z=+3.09`) | **`0.00120`** |
| **Adjacent `(x, x+1)` context sim (excl. 3× span, `n=55`)** | **`0.1285`** | `0.0892` | `3 / 5,000` (`z=+3.53`) | **`0.00080`** |

- **Lag-1 self-repeats (precision audit):** Observed `8` in `537` unbroken adjacent pairs, matching **both** the exact slot-preserving analytical expectation (`7.52`; 5,000-shuffle MC mean `7.55`) and the global-pooled analytical expectation (`8.36`). Unlike `#12236` (`4` vs `14.89`), `#12234` exhibits **zero lag-1 self-repeat repulsion**, exactly as predicted when the same 2-digit code denotes different plaintext units in adjacent slots.
- **In-phase phrase repeats:**
  - `p. 112 r04`: `604720` **`834642 996966 658261 62`**`8684`
  - `p. 113 r02`: `644860` **`834642 996966 658261 62`**`9567`
  - `p. 112 r07–08`: `6549642?` **`986966 958261 62`**`9873`
  - Note: `65` (even tens) alternating with `95` (odd tens) at the exact same `s1` position proves odd-tens pairs are **not** nulls, while `99` alternating with `98` directly exemplifies the `z = +3.53` adjacent-code `(x, x+1)` homophone signal.
  - Closing 2-group repeat: `p. 113 r05` `288551 356461` and `p. 113 r10` `"88551? 356461` (message end).
- **Partial cross-slot pair correlation (controlling for tens marginals, `N = 2,000` row-shuffled-ones null):** `s1 vs s2`: `cos = 0.5644` vs `0.4954` (`p = 0.02649`); `s1 vs s3`: `0.5936` vs `0.5022` (`p = 0.01449`); `s2 vs s3`: `0.6017` vs `0.5427` (`p = 0.04798`), indicating that the three slot alphabets are drawn from related or partially overlapping 10×10 table layouts rather than three wholly unrelated random grids.

---

## 4. Mechanism Discrimination & Calibrated C++20/OpenMP Unicity Proof

### 4.1 Six-Model Generative Discriminator (Matched `558`-Token Russian Simulations)

| Generative Model (10-trial mean on held-out Russian) | Dist | `IC_all` | `IC(s1/s2/s3)` | `BIC` | `dBIC` | `dMI` | `L1` | `same/diff` | Fit? |
|---|---:|---:|---|---:|---:|---:|---:|---:|---|
| **Observed Cat #12234 (`186` groups)** | **`87`** | **`1.557`** | **`1.55 / 1.81 / 2.24`** | **`4.17`** | **`+1.78`** | **`+0.0829`** | **`8.0`** | **`42 / 18`** | **TARGET** |
| M1: Shared 87-cell homophonic (uniform) | `83` | `1.422` | `1.42 / 1.41 / 1.43` | `4.03` | `+2.05` | `+0.1010` | `2.8` | `17 / 41` | Ruled out (`L1`, `sp/dp`) |
| M2: Shared 87-cell homophonic (slot-biased) | `84` | `1.419` | `2.42 / 2.55 / 2.63` | `5.22` | `+2.60` | `+0.1269` | `2.2` | `60 / 16` | Ruled out (`L1`) |
| **M3: 3-slot 64-cell homophonic tables** | **`82`** | **`1.409`** | **`1.95 / 1.92 / 1.89`** | **`3.70`** | **`+1.59`** | **`+0.0809`** | **`6.2`** | **`40 / 14`** | **MATCH** |
| M4: 3-slot 30-cell monoalphabetic tables | `56` | `2.717` | `6.13 / 6.13 / 5.92` | `21.39` | `+8.41` | `+0.2921` | `4.9` | `301 / 7` | Ruled out (`IC`, `BIC`) |
| M5: Single-table 88-code syllabic (`"Lag"`) | `84` | `1.939` | `1.96 / 1.81 / 2.05` | `11.15` | `+7.41` | `+0.2745` | `5.2` | `56 / 104` | Ruled out (`BIC`, `sp/dp`) |
| **M6: 3-slot 88-code syllabic tables** | **`86`** | **`1.413`** | **`1.92 / 1.90 / 1.98`** | **`4.16`** | **`+1.98`** | **`+0.0941`** | **`5.6`** | **`48 / 11`** | **MATCH** |

Also ruled out algebraically:
- **Any 2-additive `01..30` cipher** (e.g., Kursk / Krasnyj / Konsul family): the union of the best two disjoint width-30 intervals covers only `75.3%` of slot 1 (`140 / 186`).
- **Any fixed borrow-carry 6-digit additive (`P ± K mod 10^6`)**: unwinding borrow across all `100` values of `K3` and `K2` fails to raise `IC(s1)` above `1.552` or `IC(s2)` above `1.935`.
- **Any group-level periodicity `P = 2..12`**: no period reaches significance across digit positions (`P = 2` max `z = +1.35`).

### 4.2 Calibrated 24-Core C++20/OpenMP 4-Gram Simulated Annealing

A multi-threaded C++20/OpenMP solver scoring a smoothed base-30 Soviet diplomatic/military Russian 4-gram LM (*Dokumenty vneshnei politiki SSSR*, 1919–1921) with unigram chi-square and homophone-split priors (`48–96` restarts × `1.5M–2.0M` steps per condition) was calibrated on three matched `558`-token held-out Russian controls before running on Cat #12234 (`fwd`, `rev`, `shuf`):

| Experiment | Mode / Coupling | Active Syms | `best_tot/tok` | `best_lm/tok` | Shuf / Rev `tot/tok` | Outcome |
|---|---|---:|---:|---:|---:|---|
| **Control 1:** `ctrl_shared87` | `shared100` | `82` | **`-2.6176`** | **`-2.2068`** | — | **`95.70%` acc (`534/558`) — SOLVED** |
| **Control 2:** `ctrl_3mono` | `slot300` | `83` | **`-2.4667`** | **`-2.1203`** | — | **`94.98%` acc (`530/558`) — SOLVED** |
| **Control 3:** `ctrl_3table64` | `slot300` | `149` | `-2.7677` | `-2.1771` | — | **`7.17%` acc (`40/558`) — UNICITY-BLOCKED** |
| Cat #12234 `shared100` | `w_adj = 0.0` | `87` | `-3.2528` | `-2.7750` | `-3.2939` / `-3.2862` | **RULED OUT** (`-0.57/tok` below Control 1) |
| Cat #12234 `shared100` | `w_adj = 1.5` | `87` | `-3.2534` | `-2.7114` | `-3.2798` | **RULED OUT** |
| Cat #12234 `half50` (`x // 2`) | even collapse | `47` | `-3.5347` | `-3.0663` | `-3.6033` | **RULED OUT** |
| Cat #12234 `half50` (`(x+1)//2`) | odd collapse | `47` | `-3.5471` | `-3.1105` | `-3.6090` | **RULED OUT** |
| Cat #12234 `slot300` | `w_couple = 0.0` | `192` | `-2.6862` | `-2.0383` | `-2.7135` | **UNICITY-BLOCKED** (`192 > 149` Control 3) |
| Cat #12234 `slot300` | `w_couple = 1.5` | `192` | `-2.6878` | `-2.0669` | `-2.7360` | **UNICITY-BLOCKED** |
| Cat #12234 `slot300` | `w_couple = 3.5` | `192` | `-2.5163` | `-2.2887` | `-2.5808` | **UNICITY-BLOCKED** |

**Key quantitative conclusion:** The solver recovers `95.7%` of a matched 82-symbol single-table homophonic cipher and `95.0%` of a matched 3-table monoalphabetic cipher, decisively refuting both architectures for `#12234`. Conversely, on a matched 3-slot homophonic cipher with `149` active symbols (`ctrl_3table64`), 4-gram SA achieves `-2.1771/tok` by overfitting yet scores only `7.17%` true accuracy. Because `#12234` has **`192` active slot-specific symbols** (`59` singletons, `101` occurring `<= 2×`) across `558` pairs (`2.91` tokens/symbol), ciphertext-only statistical decryption is strictly **unicity-blocked**.

---

## 5. Archival Leads for Future Decipherment

To break `#12234`, future work should locate either:
1. **Post-July 1921 Polish Cipher Bureau key registers** (beyond `CAW-WBH I.301.8.631/1–5`, which stops at `30.VII.21`) covering late November 1921 `RAK` / Kiev Military District 6-figure keys with three slot alphabets, empty `1x` row, and even-tens bias; or
2. **Additional November 1921 `RAK` / Red Army 6-figure sister intercepts** in the same period-3 `1x`-absent key (for example, checking NARA `M316` roll `047` Cat `#12069`, Tiflis–Frunze 6-figure radiogram of `26 Nov 1921`, or uncatalogued `I.301.8.664`/`665` late-November 1921 sheets) to push the corpus above the ~`1,500–2,000`-pair unicity threshold of a 192-symbol 3-slot homophonic system.

---

## 6. Standalone Reproducibility

```bash
python -B verify_cat12234.py
```

`verify_cat12234.py` uses Python's standard library only, performs zero writes and zero network calls, exits `0` both alongside `cat12234_verified.json` (verifying exact JSON parity) and when copied standalone into an empty temporary directory.
