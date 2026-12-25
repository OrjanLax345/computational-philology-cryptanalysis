# Catalogue #11889 — Structural Cryptanalytic Report
## W. S. DeWitt's "Cipher Dispatch No. 1296" (February 1882, CHL `CR 1 180`)

- **Classification:** `UNSOLVED_STRUCTURAL_ANALYSIS` (**plaintext NOT recovered**; six previously unreported quantitative laws proven and an impossibility theorem established eliminating all fixed-permutation transpositions in `S_112`).
- **Shelfmark:** Church History Library (CHL), Salt Lake City, `CR 1 180`, Box 7, Folder 35 (`00021` to `00032`, 12 full-resolution scans archived and SHA-256 recorded in `cat11889_verified.json`).
- **Diplomatic Verification:** All 336 lowercase letters + terminal period independently cross-checked at high resolution across **two separate letterpress impressions** (`00023`, enclosed with DeWitt's 12 Feb 1882 letter, and `00029`, enclosed with his 22 Feb 1882 letter). The tiny dark speck above `e`/`c` on line 5 of `00023` is absent on `00029`, confirming it is a paper/ink fleck rather than punctuation. Both slips are identical impressions from standing type.
- **Prior-Work & External Sweep:** No prior solution, published key, 1882 patent, or contemporary newspaper explanation found for W. S. DeWitt (Colorado Springs, P.O. Box 464). The handwritten telegraphic specimen mentioned in DeWitt's 12 Feb 1882 letter is absent from `CR 1 180`.

---

## 1. Verified 24 x 14 Matrix Layout (`336 = 112 + 56 + 112 + 56`)

```
     0 1 2 3 4 5 6 7 8 9 0 1 2 3
r00: e o t h a h i t n f u t k o   \
r01: e o t e i n n m y n d o i f    |
r02: e n n r n y h r a d i t t n    |
r03: e a u n p h o e c a o n f w    | b1 (8x14 = 112, shift-0 English, chi2=31.83)
r04: y s n e i e o h e t d b y w    |
r05: n a a t i s o o e e n e w n    |
r06: o o s d a d h e e t d o t i    |
r07: n e c t i n t o w i l d w s   /
--------------------------------
r08: l g b a n p s m o g l d n o   \
r09: r g l a q r s n g l a s n o    | b2 (4x14 = 56, 16-letter grammar, 0 {efhijkwxyz})
r10: c g l n o g a v l d c n o l    |
r11: g r p s l n o p s t l g a v   /
--------------------------------
r12: o e c e h c e p v a s i f x   \
r13: t i e g i e e o r r b t t w    |
r14: t i e r m e d u r t n e n e    |
r15: s a e m v n i a e d s d i d    | b3 (8x14 = 112, shift-0 English, chi2=20.83)
r16: d r b e t i l m d b u n e g    |
r17: e o h a t n n l g c n g u i    |
r18: s o n o d a r h l t e l i t    |
r19: e h r o e u v f t t f s o a   /
--------------------------------
r20: a g l d c m o l g m o r l d   \
r21: a v l g a r s t l a n o r s    | b4 (4x14 = 56, 16-letter grammar, 0 {efhijkwxyz})
r22: r s t u g a m n l d c c l d    |
r23: r s t l g a r p q r s l n o   /
```

Combined `b1 + b3` (224 letters) matches raw unshifted English unigrams (`chi2 = 22.04`, `df = 25`, `p ~ 0.63`, `IoC = 0.07123`), whereas combined `b2 + b4` (112 letters) is non-English (`chi2 = 179.37`, restricted to `{a,b,c,d,g,l,m,n,o,p,q,r,s,t,u,v}`, zero `{e,f,h,i,j,k,w,x,y,z}`, `p = 1.50e-20`). Crucially, in the full 336-letter text, `g` (`17` vs `6.77`, `z = +3.93`), `l` (`23` vs `13.52`, `z = +2.58`), and `q` (`2` vs `0.32`, `z = +2.97`) are strongly over-represented while `h` (`10` vs `20.48`, `z = -2.32`) is depleted — proving `b2 + b4` is **not** sifted out of English plaintext, but is a distinct non-English encoded stream appended in exact `2 : 1` (`112 : 56`) cycles.

---

## 2. Quantitative Structural Laws

### Law 1 — Monotonic Column-vs-English-Frequency Gradient Unique to `W = 14`
In `b1 + b3` (`16` rows of `14`), English letter frequency decreases monotonically from column `0` (`0.0886`) to column `13` (`0.0543`):
- **Per-character correlation (`n = 224`):** `r(pos % 14, log(ENG_freq)) = -0.2502` (`t = -3.850`; one-sided permutation `p = 0.00006`, `3 / 50,000` shuffles).
- **Column-mean correlation (`n = 14`):** `r = -0.8481` (`r = -0.8335` on raw frequency), replicated independently in **`b1` (`r = -0.7146`)** and **`b3` (`r = -0.6667`)**, and in **all four** 56-character quarters (`b1[0:56] = -0.3803`, `b1[56:112] = -0.2267`, `b3[0:56] = -0.2286`, `b3[56:112] = -0.1937`).
- **Unique width peak across `W = 3..30`:** `W = 14` (`t = -3.850`) is #1 by nearly 2x over the next-highest width (`W = 7`, `t = -1.987`).
- **Column profile extremes:**
  - `col 0`: `e(6), o(2), n(2), t(2), s(2), d(1), y(1)` — only 7 distinct letters (`IoC = 0.1583`, `mean_freq = 0.0886`).
  - `col 1`: `o(5), a(3), e(2), i(2), n(1), s(1), r(1), h(1)` — **12/16 vowels**, 0 rare letters (`IoC = 0.1250`, `mean_freq = 0.0791`).
  - `col 12..13`: **6x higher rare-letter rate** (`12/32 = 37.5%` letters `< 2.5%` vs `4/64 = 6.2%` in `col 0..3`; `col 13` `IoC = 0.0417`, `mean_freq = 0.0543`).

### Law 2 — Letter-Specific Column Zones Replicated Across `b1` and `b3`
Individual letters occupy consistent column zones independently across `b1` and `b3`:
- **`r(mean_col_B1(ch), mean_col_B3(ch)) = +0.6663`** across all 18 shared letters (`t = +3.574`, permutation `p = 0.00285`, `57 / 20,000`).
- Hard/extreme column ranges across `b1 + b3`:
  - `h`: **10/10** in cols `1..7` (`mean = 4.60`; 0 in `8..13`)
  - `r`: **9/9** in cols `1..9` (`mean = 5.22`; 0 in `10..13`)
  - `l`: **5/5** in cols `6..11` (`mean = 8.40`; 0 in `0..5`)
  - `f`: **6/6** in cols `7..13` (`mean = 10.50`; 0 in `0..6`)
  - `w`: **6/6** in cols `8..13`, with **5/6** in cols `12..13` (`mean = 11.83`)
  - `k`: col `12` (`1/1`); `x`: col `13` (`1/1`)

### Law 3 — Extreme-Column Letters in `b1 + b3` Match the `b2 + b4` Forbidden Set
Ranking all 23 letters appearing in `b1 + b3` by `mean_col`:
- Every single one of the **15 allowed** `b2 + b4` letters present in `b1 + b3` lies strictly inside `[5.15, 8.75]`.
- All **6 most extreme** letters — the 2 furthest left (`h = 4.60`, `e = 4.94`) and the 4 furthest right (`f = 10.50`, `w = 11.83`, `k = 12.00`, `x = 13.00`) — belong to the 8 present letters of the `b2 + b4` forbidden set `{e,f,h,i,j,k,w,x,y,z}` (**exact hypergeometric `p = 2.77e-4`**, `28 / 100,947`).

### Law 4 — Lag-14 Autocorrelation Is Concentrated in Columns `0, 1, 2`
The lag-14 spike (`40/322`, `z = +4.42`) is **not** uniform across the 14 columns:
- **Columns `0, 1, 2`** carry **18 of 60 within-block adjacent-row matches (`30.0%`; `6` each in cols `0, 1, 2`; permutation `p < 2e-5`, `0 / 50,000` shuffles)** — present in both `b1 + b3` (`10/42 = 23.8%`) and `b2 + b4` (`8/18 = 44.4%`, with `b24` `IoC = 0.2500` in cols `1` and `2`).
- **Columns `3..13`** carry only `22 / 253` (`8.7%`, `z = +1.4`).
- All three exact lag-14 trigrams (`eot` at `0/14`, `tie` at `182/196`, `rst` at `308/322`) begin at **column `0`**.

### Law 5 — Finite-State Grammar & Bounded Ascending Steps in `b2 + b4`
Within `b2` and `b4` separately:
- **Excess `+1` steps:** `23 / 111` consecutive pairs step by `+1` in the alphabet (`expected 4.19`, `z = +9.37`).
- **Bounded ascending steps in `{m..u}`:** `33 / 39` adjacent `{m..u}` pairs are strictly ascending (`0` equal, sign-test `p = 7.15e-6`), and **all 33 of 33** ascending steps lie in `{+1, +2, +3}` (`+1`: `23x`, `+2`: `4x` [`mo` x3, `np` x1], `+3`: `6x` [`or` x3, `ps` x3]) with **zero** steps `>= +4` (`p = 2.43e-8` against iid ascending pairs drawn from observed `{m..u}` counts).
- **Deterministic local rules:** `d` always follows `l` (`6/6`), `v` always follows `a` (`3/3`), `t` always follows `s` (`4/4`), `u` follows `t` (`1/1`), `q` always precedes `r` (`2/2`), `o` always follows `m` or `n` (`10/10`), and every exit from `{m..u}` into `{a,b,c,d,g,l,v}` (`15/15`) enters **only** `l` (`9x`), `g` (`5x`), or `c` (`1x`).
- **Non-`{m..u}` DAG ordering:** Across all `7! = 5040` orderings of `{a,b,c,d,g,l,v}`, the unique maximum-forward ordering is `l > d > c > g > b > a > v` (`30/40` intra-non-mu transitions forward; back-edges: `gl` 5x, `vl` 2x, `ag/cc/cl` 1x each).
- **Continuous wrapping across row-14 breaks:** Shared motifs (`ldcnol|g` across `r10->r11` vs `ldcmolg` in `r20`; `morld|av` across `r20->r21`; `gldno|r` across `r08->r09`) show `b2` and `b4` wrap across row-14 boundaries despite their `col 0,1,2` lag-14 repeats.

### Law 6 — Cross-Block `{m..u}` Fluctuation Correlation
Across `{m, n, o, p, q, r, s, t, u}`, the frequency differences `b1 - b3` (`[-2, +8, +6, 0, 0, -5, -1, +1, -2]`) correlate with `b2 - b4` (`[-2, +4, +2, +2, 0, -4, 0, -2, -1]`) at **`Pearson r = +0.8527`** (**exact `9! = 362,880` permutation `p = 0.00218`**, `792 / 362,880`).

---

## 3. Impossibility Proof & Comprehensive Negative Controls

### Mathematical Theorem (Elimination of All Fixed Permutations in `S_112`)
For **any** fixed permutation `T` of `{0..111}` (single/double/triple columnar, turning grille, route, railfence, knight's tour, or arbitrary bijection in `S_112`) applied to stationary English prose `P`, the marginal unigram distribution of `T(P)[j]` is identical at every position `j`, so `E[corr(j % 14, log(ENG_freq(T(P)[j])))] = 0` and `E[corr(mean_col_B1(ch), mean_col_B3(ch))] = 0`. Laws 1 (`t = -3.850`, `p = 6e-5`) and 2 (`r = +0.6663`, `p = 0.00285`) therefore **mathematically eliminate all fixed permutations of stationary English prose** as the sole encipherment of `b1` and `b3`.

### Empirical Negative Controls (Quadgram Calibration: English = `-4.296`, raw `b1 = -6.552`, `b3 = -6.787`)
| Cipher Class Tested | Scope | Best Score / Result | Verdict |
|---|---|---|---|
| Period-14 Vigenere (column-wise MLE) | `b1 + b3` | Optimal key = **`aaaaaaaaaaaaaa`** (14/14 shift 0) | Eliminated |
| Monoalphabetic substitution (40-restart SA) | `b1 + b3` (224) | `q = -5.840` (noise) | Eliminated |
| Exact Held-Karp TSP (global opt over `14!`) | `b1, b3, JOINT, H1, H2, FULL` (`8x14, 14x8, 16x7, 12x14, 14x12, 24x14`) | `q = -5.692` to `-6.605` | Eliminated (exact) |
| Exact Viterbi DP (global opt vertical col-slides) | `b1, b3, b13, JOINT` (`8x14, 14x8, 7x16, 16x7, 4x28, 28x4`) | `q = -5.725` to `-6.645` | Eliminated (exact) |
| Keyed columnar (complete & incomplete, `w=4..24`) | `b1, b3, b1+b3, JOINT` (`cw_rr`, `rw_cr`, + col reversals) | `q = -5.063` (w=19 overfit) to `-6.381` | Eliminated |
| Double transposition (`row_perm + col_perm`) | `b1, b3, JOINT` (`8x14, 14x8, 7x16, 16x7`) | `q = -5.397` to `-5.870` | Eliminated |
| 4-turn rectangular grille (`8x14`, 28 orbits) | `JOINT [b1, b3]` (all 6 Klein-4 turn orders) | `q = -5.748` | Eliminated |
| Keyed railfence / Redefence (`rails=3..7`) | `JOINT [b1, b3]` (exhaustive `rails!`) | `q = -6.061` to `-6.446` | Eliminated (exact) |
| Unkeyed routes (spirals, 4 diags, boustrophedon, railfence `r=2..20`, strides, skips `m=2..16`, chunk-rev `k=2..28`, interleaves) | `b1, b3, b13, H1, H2, FULL` | `q = -5.347` to `-6.531` | Eliminated |
| Inverse BWT (whole block & per-14-row) | `b1, b3`, rows `0..3` | Degenerate cycles / non-English | Eliminated |
| Progressive shifts (`C[i] - k*i`, `-(i%14)`, `-(i//14)`) & 1:1 / 2:1 bitwise MI | `b2, b4` vs `b1, b3` | Non-English; `MI <= 0.028 bits` | Eliminated |

---

## 4. Narrowed Mechanism Space for Future Archival & Cryptanalytic Work

Any valid solution to DeWitt's *"Cipher Dispatch No. 1296"* must simultaneously explain:
1. Exact `112 : 56 : 112 : 56` (`8x14 : 4x14`) cycles (`168 x 2 = 336`),
2. Unshifted English unigrams (`chi2 = 22.04`) and zero adjacent bigram signal (`z = -0.31, -0.08`) in `b1` and `b3` coupled with a **data-dependent / letter-identity-dependent column gradient** (`t = -3.85`, `r(B1, B3) = +0.666`) and `col 0,1,2` vertical repeats (`p < 2e-5`),
3. The 16-letter finite-state grammar of `b2` and `b4` (`{a,b,c,d,g,l,v}` + bounded ascending `{m..u}`, steps `<= +3`, `p = 2.43e-8`) and its cross-block `{m..u}` coupling to `b1/b3` (`r = +0.8527`, `p = 0.00218`).

Only **content-dependent / letter-ranked / multi-stage index-coupled** mechanisms — or recovery of DeWitt's missing handwritten telegraphic specimen or key sheet from another archival collection — remain consistent with all six proven laws.
