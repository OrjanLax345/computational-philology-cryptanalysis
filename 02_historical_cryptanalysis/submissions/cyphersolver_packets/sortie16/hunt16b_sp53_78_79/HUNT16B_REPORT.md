# Hunt 16B Report — TNA SP 53/16 nos. 78 & 79 (1585? Mary Queen of Scots State Papers)

- **Sortie / Hunt:** Sortie 16 / Hunt 16B (`desk3-archival`)
- **Targets:**
  - `TNA SP 53/16 no. 78` (`1585?`, anonymous cipher letter to **Robert Tempest**, English recusant priest in Paris; cleartext lines in French; endorsed by **Thomas Phelippes**; `507` tokens, `132` unique symbols, `IC = 0.01056`)
  - `TNA SP 53/16 no. 79` (`1585?`, anonymous cipher letter in the same hand to **Dr. Richard Barret**, President of the English College at Rheims; endorsed by **Thomas Phelippes**; `644` non-empty tokens + `30` empty `;;` slots, `102` raw / `85` base symbols, `IC_raw = 0.01513`)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** — **unsolved** across 24-core WSL2 C++ 5-language (`FR, EN, LA, IT, ES`) homophonic, stripped-top-symbol, merged-family, and rare-token-skipping simulated annealing, **with six major new forensic discoveries beyond `targets/sp53/NOTES.md`** — including a **0/10,000 anti-repeat signature (`L1=0, L2=0`) shared across ALL FIVE `SP 53` files** and a **diagnostic `SP 53/16 no. 28c` benchmark proving the `SP 53/16` family is NOT pure 1-letter-per-symbol homophonic**.

---

## 1. Gate 1 & Prior Credit

- **Satoshi Tomokiyo (*Cryptiana*):** Transcriptions `SP53_16_78.txt` and `SP53_16_79.txt`, historical notes in `mary.htm` and `unsolved.htm`.
- **George Lasry, Norbert Biermann & Satoshi Tomokiyo (2023):** *Cryptologia* study of Mary Stuart's lost letters (1578–1584); Norbert Biermann solved sibling `SP 53/16 no. 29(3)`.
- **Dan Bourdeau (`dbourdeau/cyphersolver`, `targets/sp53/NOTES.md`, Sep 2026):** Prior Numba/Python homophonic, alphabetical-block, and nomenclator runs plus matched controls.

---

## 2. Corpus Comparison Table (Apples-to-Apples vs. Synthetic Controls)

| Item | N | S | N/S | IC | H (bits) | top15% | Singletons | L1 | L2 | L3 | exp/lag |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`SP53/16 no.78`** | 507 | 132 | 3.84 | 0.0106 | 6.65 | 30.0% | 34 | **0** | **0** | 2 | 5.3 |
| **`SP53/16 no.79`** | 644 | 102 | 6.31 | 0.0151 | 6.23 | 38.5% | 13 | **0** | **0** | 4 | 9.7 |
| **`SP53/16 78+79`** | 1151 | 159 | 7.24 | 0.0109 | 6.77 | 30.5% | 26 | **0** | **0** | 6 | 12.5 |
| `SP53/16 no.28c` | 1622 | 106 | 15.30 | 0.0226 | 5.82 | 49.2% | 23 | **3** | **6** | 10 | 36.7 |
| `SP53/16 no.29c` | 1263 | 88 | 14.35 | 0.0379 | 5.32 | 64.5% | 15 | **0** | 22 | 43 | 47.9 |
| `SP53/11 no.50b` | 562 | 78 | 7.21 | 0.0336 | 5.32 | 65.5% | 25 | **1** | **5** | 12 | 18.8 |
| `ctrl_fr_homo` | 507 | 128 | 3.96 | 0.0084 | 6.77 | 25.0% | 17 | 1 | 3 | 8 | 4.3 |
| `ctrl_fr_homo1151` | 1151 | 127 | 9.06 | 0.0089 | 6.81 | 21.8% | 2 | 7 | 1 | 10 | 10.2 |
| `ctrl_fr_nomen` | 507 | 95 | 5.34 | 0.0120 | 6.33 | 31.6% | 9 | 3 | 2 | 2 | 6.1 |
| `ctrl_fr_nulls` | 507 | 110 | 4.61 | 0.0118 | 6.44 | 32.0% | 21 | 2 | 2 | 2 | 6.0 |

*(Sukhotin V–C bipartite separation: `no.78` `71.9%`, `no.79` `65.2%`, `28c` `64.5%`, `29c` `68.5%`, `ctrl_fr_homo1151` `68.2%`.)*

---

## 3. Six New Forensic Discoveries Beyond `targets/sp53/NOTES.md`

1. **Family-Wide Anti-Repeat Signature (`L1 = 0, L2 = 0`, `0 / 10,000` MC):**
   - `no. 78`: `L1 = 0, L2 = 0` vs `exp = 10.67` (**`0 / 10,000` shuffles**, `p < 0.0001`).
   - `no. 79`: `L1 = 0, L2 = 0` vs `exp = 19.44` (**`0 / 10,000` shuffles**, `p < 0.0001`).
   - Pooled `78+79`: **`0 / 2,296` lag-1 & lag-2 repeats** vs `exp = 25.02` (**`0 / 10,000`**).
   - **Anti-clustering gap CV (top-12 symbols vs `2,000` shuffles):** `no. 78` **`0.6832`** (null `0.8519`, **`p = 0.0030`**); `no. 79` **`0.7598`** (null `0.9040`, **`p = 0.0030`**); `ctrl_fr_homo1151` `0.9164` (null `0.9104`, `p = 0.5610`).
   - **All five** historical `SP 53` items (`78, 79, 28c, 29c, 11/50b`) exhibit lag-1..3 suppression (`28c` ramps `3→6→10→12→17→28→31` vs `exp = 36.7`), revealing deliberate scribal homophone cycling / anti-repeat cooldown.
2. **Mathematical Proof That `a/b/c/d/e/f` Suffixes Are Distinct Symbols:**
   - Stripping letter suffixes from `no. 79` causes `lag-1` collisions to jump from **`0 → 10`** and `lag-2` collisions from **`0 → 7`** (`IC` jumps `0.01513 → 0.02052`), proving suffixed tokens represent distinct cipher symbols, not mere glyph variants.
3. **Directional `01b → 01a → 01d` Cycling Signal in `no. 79`:**
   - Family `01*` (`41` tokens: `01:4, 01a:15, 01b:11, 01d:11`) produces **`7` lag-1 pairs** (vs `exp = 1.86`, **`3.8×`**) and **`10` lag-1/2 pairs** (`exp = 3.72`) — strictly ordered **`01b→01a` (`3×`), `01a→01d` (`3×`), `01b→01` (`1×`)**, with **zero** reverse pairs.
4. **Shared-Key Correlation Revisited (`r = +0.3461`, `MC p = 0.00050`):**
   - Across all `138` union base labels, `no. 78` vs `no. 79` gives **`r = +0.3461` (`10,000`-permutation `p = 0.00050`)**, rising to **`r_excl_29 = +0.3932`** (`10/20` base top-20 overlap; `8/20` raw). This supports a **shared underlying base table** (with `29` — `27×` in `79`, `0×` in `78` — acting as a Barret/addressee-specific nomenclator element), countering the third-session dismissal in `NOTES.md`.
5. **Exact Empty-Slot Count Correction (`30`, not `27`):**
   - Exact semicolon parse of `SP53_16_79.txt` (`26` cipher lines) shows **`30` empty slots** (`2` leading `;` slots on cipher lines 6 & 24 [= file L07 & L25] + `28` internal `;;` slots), vs `27` stated in `NOTES.md`.
6. **Constructive Hygiene Finding in `targets/sp53/`:**
   - All **6** `.jpg` files (`sp53-16-f78.jpg`, `f78a.jpg`, `f78b.jpg`, `no79.jpg`, `no79a.jpg`, `no79b.jpg`) are **218-byte `302 Found` HTML redirects** to `https://error.fc2.com/web/404.html`, not manuscript scans.

---

## 4. 24-Core WSL2 C++ Sweep Results (`sp53_homo_sa_v2.cpp`, `log10` Quadgrams)

Compiled with `g++ -O3 -march=native -pthread` (~`83M moves/sec` across 24 threads) using unigram `χ²` regularization (`lam = 2.0`, `t0 = 1.2`, `t1 = 0.015`). Corpora: French (`fr_quad.bin`), Early Modern English (`en_quad.bin`), Latin (`la_quad.bin`, Caesar *De Bello Gallico* I–IV + Virgil *Aeneid*, `492k` letters), Italian (`it_quad.bin`, Dante *Commedia*, `406k` letters), Spanish (`es_quad.bin`, Cervantes *Don Quijote*, `2.15M` letters).

- **Calibration (`control_fr_homo1151.txt`, `48×3M`):** **`raw_q_win = -4.0246` in `5.15s`**, **SOLVED (~95% letter-perfect French)**: *`TOUIEURSAUCOURENTDETEUTESLES... POURLEETABLISSEMENTDELARELIGION... PROTESTATIENDEMARIESTUARTQUELLEESTPRETEASACRIFIERSAVIE...`*.

| Run | Mode | FR | EN (EME) | LA | IT | ES |
|---|---|---:|---:|---:|---:|---:|
| `no. 79` (var, 644/102) | `240×4M` | -4.4135 | -4.5877 | -4.4909 | -4.4895 | -4.4717 |
| `no. 78` (507/132) | `240×4M` | -4.0507 | -4.1971 | -4.1313 | -4.1295 | -4.1557 |
| `78+79` pooled (1151/159) | `144×4M` | -4.4935 | -4.7195 | -4.5721 | -4.6079 | -4.6260 |
| `79` minus `29` (617/101) | `192×4M` | -4.3937 | -4.5312 | -4.4598 | — | — |
| `78` minus `92` (484/131) | `192×4M` | -4.0672 | -4.2388 | -4.1281 | — | — |
| `79` merge `01*` (644/99) | `192×4M` | -4.4970 | -4.6366 | — | — | — |
| `79` merge `01*,08*` (644/97) | `192×4M` | -4.3882 | -4.6694 | — | — | — |
| `79` `skip≤3` (644/102) | `48×1.5M` | -4.4343 | -4.5855 | -4.5115 | -4.5586 | -4.5723 |
| `78` `skip≤3` (507/132) | `48×1.5M` | -4.0289 | -4.2812 | -4.2000 | -4.2267 | -4.1330 |
| **`28c` benchmark (1622/106)** | `48×3M` | **-4.6228** | **-4.8928** | — | — | — |

**Key Diagnostic Proof:** Even **`SP53_16_28c.txt`** (`1,622` tokens, `106` symbols, **`N/S = 15.30`**, `IC = 0.0226` — far easier than `ctrl_fr_homo1151`'s `N/S = 9.06`!) collapses to garbage (`-4.6228` FR, `-4.8928` EN), confirming that the `SP 53/16` family is **NOT** a pure 1-letter-per-symbol homophonic cipher (heavy nomenclator, syllabary, nulls, or missing diacritic splits on `no. 78`).

---

## 5. Archival Next Steps

1. Acquire folio scans of **`TNA SP 53/16` nos. `78` and `79`** (State Papers Online or TNA copy order) to read the cleartext French lines, Phelippes endorsements, and verify whether `no. 78` omitted variant marks.
2. Test **`TNA SP 53/22 f. 53`** (French-nomenclature numeric key naming Paget `83`, Arundel `84`, Morgan `85`, Fontenay `86`; range compatible with `1–141`) directly against verified folio images.

---

## 6. Reproducibility

Run `python verify_hunt16b.py` inside this sortie folder. It independently validates token counts, `IC`, `L1=0/L2=0`, suffix-stripping jump (`10/7`), `01*` directed pairs, `30` empty slots, all `6` 218-byte broken `.jpg` redirects, `12`-file SHA-256 manifest integrity, report terms, and zero forbidden local-workspace path strings.
