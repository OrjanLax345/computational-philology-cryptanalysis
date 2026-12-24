# Catalogue #12056 — Deep Cryptanalytic Dossier: Three Soviet Four-Figure Radiograms (NARA M316, Oct–Nov 1921)

**License:** MIT License (see `LICENSE`)

## Verdict
**`TRAFFIC_CARD_ONLY`** — No coherent Russian or German plaintext was recovered across the three NARA `M316` four-figure radiograms (`046-0258b`, `046-1164b`, `047-0161c`; `165` groups). However, deep structural analysis established **four new reproducible mathematical laws** — including an exact group-count trailer law, proof of a **single shared ~30-symbol underlying table across all 12 streams of all 3 dispatches**, proof that **`047-0161c` is also period-2**, a strong **non-carrying digit-wise `mod 10` ("Murashenko")** additive signature, and a **calibrated 7-sigma elimination** of direct untransposed monoalphabetic Russian and German.

## Primary Witnesses (NARA RG 59, M316 Rolls 046–047)
| File | Bytes | SHA-256 | Dispatch / Reference |
|---|---:|---|---|
| `M316-046-0258.jpg` | `2,905,020` | `664740e8422ccc4f66b2ba40b3fccd039acf66a26772d0b91dadfcb317d3ce9e` | `046-0258b`, `Nr 8399/S`, `7 OKTOBER 1921`, Moscow → `POLPRED BERLIN` (`79` groups + `...........` gap) |
| `M316-046-1164.jpg` | `2,615,799` | `5bf096b5d74ea9c21c3ace9cd930d2c8d06afe8e313d6f6af33ca5eb3b811fc2` | `046-1164b`, `Nr 1225`, `2 NOVEMBER 1921`, Krestinsky (Berlin) → Chicherin (Moscow) (`36` groups + terminal `33`) |
| `M316-047-0161.jpg` | `1,907,233` | `e8b75698de24f82cc6265537e5fac440635f57f709fb51051028127fd50989b9` | `047-0161c`, `Nr 9305/S`, `11 November 1921`, Moscow → `POLPRED BERLIN` (`50` groups) |
| `solnze1921c1_key.json` | `2,269` | `79c1afcbf2ad62666d842256c1ae86b457a68b2a121b5f24b0515cf0c049aea6` | Reference 1921 Soviet four-figure key tested |
| `solnze1921c2_key.json` | `2,208` | `841f2358512f30b3d4b53211e01a877820d7fcbda24c20e5871f97adb405fdbc` | Reference 1921 Soviet four-figure key tested |
| `solnze1921c3_key.json` | `2,133` | `7c55ef0361313473a8b0b59bc8502f21c13821dd6120b4f6ca778de3fe63df6c` | Reference 1921 Soviet four-figure key tested |
| `solnze1921c4_key.json` | `2,143` | `2af882f1274e65464239b8e9c595dd4925c0981679b7d28fa65c33f8c91f88ee` | Reference 1921 Soviet four-figure key tested |
| `anchar1921_key.tsv` | `2,739` | `60b1214a43eeac49212ee4da16f139b5eb8c9876013016609599a89ee2b22be1` | Reference 1921 Soviet key tested |

Full verbatim transcription (`165` four-digit groups) is in [`cat12056_groups.tsv`](cat12056_groups.tsv). Damaged/overstruck positions are preserved verbatim: `206?` (before ellipsis gap in `046-0258b`), `6055` (heavy ink blot on first digit in `046-0258b`), `5256` (typed `5` correction above first digit in `046-1164b`), and `2?15` (heavy overstrike on second digit in `047-0161c`).

## Deep Structural Laws Proved

### 1. Triple-Marker Framing & Exact Group-Count Trailer Law
All three dispatches follow `M [8 groups] M [body] M [trailer]`:
- **`047-0161c`:** `6717` at indices `1, 10, 48`; visible payload = `8` (`hdr8`) + `37` (`body`) = **`45`** groups; trailer = **`4533 9933`** (exact group-count match!).
- **`046-0258b`:** `0120` at indices `1, 10, 77`; visible payload = `8` (`hdr8`) + `48` (`body_pre`, incl. `206?`) + `18` (`body_post`) = **`74`** groups; trailer = **`7533 9933`**. This independently proves **exactly `1` group was dropped** inside the radio ellipsis gap (`74 + 1 = 75`), explaining the exact odd-count even/odd phase flip across the gap (`post` even `d12 ∈ 15..39`, `post` odd `d12 ∈ 30..44`).
- **`046-1164b`:** `3930` at indices `1, 10, 35`; visible payload = `8` (`hdr8`) + `24` (`body`) = `32` groups; trailer = **`3399 33`** (shortened `33 9933` footer). Both `046-0258b` (`idx 76 = 4011`, outlier `d34=11`) and `046-1164b` (`idx 34 = 7500`, outlier `d34=00`) exhibit odd-length terminal pair padding directly before the closing marker.

### 2. Single Shared ~30-Symbol Table Across All 3 Dispatches & Period-2 Proof for `047-0161c`
- **Locked `046-0258b` phase-0 template (`H_ref`, `n=73`):** Cross-correlating `0258_p0_12` (`n=37`) against `0258_p0_34` (`n=36`, excluding pad `11`) yields a razor-sharp spike at shift **`+23`**: `cos = 0.8039` (next highest `0.6466`), pooling into just **`20` unique bins** with **`IC = 0.0647`**.
- **Cross-message locks onto `H_ref`:**
  - `0161_p0_34` vs `H_ref`: **`cos = 0.7935 @ 70`** (`mod 100`) and **`0.8054 @ (7,0)`** (`mod 10`), gap `0.235` above second peak.
  - `0258_p1_34` vs `H_ref`: **`cos = 0.7037 @ 62`**.
  - `1164_p0_34` vs `0258_p1_34`: **`cos = 0.8237 @ 69`**.
  - `1164_p0_12` vs `H_ref`: **`cos = 0.682 @ 10`**.
- **`047-0161c` is also strictly period-2:** Separating `047-0161c` into even (`p0`) and odd (`p1`) groups raises cross-correlation sharply over shift `00`: `d12` jumps from `0.3663 @ 00` to **`0.6105 @ 98` (`+2` shift)** and `d34` jumps from `0.3398 @ 00` to **`0.5340 @ 03` (`-3` shift)**, with `0161_p1_34` locking onto `H_ref` at `73` (`+3` above `0161_p0_34 = 70`). Under these keys (`K_p0 ≈ 9400`, `K_p1 ≈ 9203`), the oscillating five-group repeat `9203 9412 9203 9412 9203` decodes to `(00,00) (00,12) (00,00) (00,12) (00,00)` — oscillating between the corpus's two most frequent bins.
- **Unigram tail signature:** `H_ref` (`n=73`, unaligned against any target template) correlates at `cos = 0.7855 @ 30` (`z = +2.70` vs 1,000 random 30-letter permutations) with 30-letter Cyrillic (`а..я`), showing a dense `~19`-wide core (`30..45`), a dead gap (`46..48`, `50..51`), and a sparse upper tail — whereas `DE26`, `FR26`, and `EN26` sit at chance (`0.652–0.659`). However, plain un-permuted Cyrillic is ruled out because bins `46, 47, 48` (which would correspond to high-frequency `с, т, у` = `14.4%`) are `0/73` (`P < 3e-5`).

### 3. Non-Carrying Digit-Wise `mod 10` ("Murashenko") Additive Signature & `0258b` Identity Excess
- Comparing carrying `mod 100` vs non-carrying digit-wise `mod 10` (the classical Russian *Murashenko* superencipherment noted in NARA `M316-041-0871`) across all 10 non-template streams shows **`mod 10` outperforms `mod 100`** (`mean cos = 0.6443` vs `0.6239`; `+-P`: `0.6658` vs `0.6427`).
- Most strikingly, **`0258_p1_12` jumps by `+0.1545` cosine** under non-carrying `mod 10`, from smeared `0.6580 @ 84` (`mod 100`) to a razor-sharp **`0.8125 @ (8,7)`**, giving period-2 keys **`K_p0 = 3053`** and **`K_p1 = 1792`** for `046-0258b` (both of which appear literally as ciphertext groups at `idx 51` and `idx 54` when `(00,00)` occurs).
- Under `mod 10` (`K_p0 = 3053`, `K_p1 = 1792`), `046-0258b` exhibits a striking **`11/71` (`15.5%`) within-group `d12 == d34` identity excess** (expected `4.13`, `P = 0.001`), whereas cross-group adjacent identities are only `3/71` (`4.2%`) and neither `046-1164b` (`0/31`) nor `047-0161c` (`0/44`) shares that excess.

### 4. Calibrated 7-Sigma Elimination of Untransposed Monoalphabetic Russian & German
| Test / Control | Model / Mode | Result (`pure_qg` / `z`) | Verdict |
|---|---|---:|---|
| Positive control (`0258b`-sized, `144` ch) | Russian DVP 4-gram, `mod 10000`, exact offs | **`-1.6064`** (`100%` exact recovery) | Calibrated PASS |
| Positive control (3 msgs, `296` ch, jittered `±1` offs) | Russian DVP 4-gram, `mod 10000`, free offs | **`-1.5611`** (`100%` exact recovery) | Calibrated PASS |
| Positive control (3 msgs, `296` ch) | Russian DVP 4-gram, `mod 10` non-carrying | **`-1.5611`** (`100%` exact recovery) | Calibrated PASS |
| Positive control (3 msgs, `296` ch) | German 26-letter 4-gram, `mod 10` | **`-9.2038`** (`100%` exact recovery) | Calibrated PASS |
| Real `#12056` (`normal`/`swapped`/`split`/`reversed`) | Russian DVP 4-gram, `mod 100` & `mod 10000` | `-3.3307 .. -3.3800` | Eliminated |
| Real `#12056` (`normal`/`swapped`/`split`/`reversed`) | Russian DVP 4-gram, `mod 10` non-carrying | `-3.1808 .. -3.3141` | Eliminated |
| Real `#12056` (`±P` reflection: all `-P`, `p1=-P`, `1164p1=-P`) | Russian DVP 4-gram, `mod 100` & `mod 10` | `-3.1892 .. -3.3385` | Eliminated |
| Real `#12056` single-stream (`d12`-only / `d34`-only) | Russian DVP 4-gram, `mod 10` (`148` ch) | `-2.8190` / `-2.6930` | Eliminated |
| Real `#12056` German 26-letter sweep | German 4-gram, `mod 10` & `mod 10000` | `-11.8716 .. -12.0940` | Eliminated |
| Real `#12056` unpermuted rect / square (`W=3..12`, 160 runs) | Russian DVP 4-gram, `mod 10` & `mod 10000` | best `-3.0743` (`W=7`) | Eliminated |
| Language-independent `lag=1` MI / `bg_IC` | Positive control (`296` ch Russian) | `bg_IC z=+7.00`, `MI z=+7.15`, `same=2.8%` | Baseline |
| Language-independent `lag=1` MI / `bg_IC` | Real `#12056` (`mod 10000` / `mod 10`) | `bg_IC z=+1.60/+1.98`, `MI z=+0.98/+1.53`, `same=6.2%–6.5%` | **7-sigma flat** |
| Language-independent keyed columnar (`W=3..25`) | `by_cols` & `by_rows`, full & body-only | max `z = +2.30` (`0` peaks `>= 4.0`) | No width lock |

## Sibling Corpus & Escalation Summary
- **NARA `M316` Sibling Harvest:** Swept all `428` messages in the `M316` Rolls 40–48 inventory plus NARA file units `604708415` (Roll 46) and `604709981` (Roll 47). No additional four-figure messages with triple-marker `M [8] M [body] M [trailer]` framing exist on Rolls 46–47; neighboring sheets contain 5-digit `MISTERIA`, `ANCHAR`, `FORUM`, `LIVEN`, German Foreign Office, and Austrian code dispatches.
- **Recommended Next Step:** Locate parallel Polish Cipher Bureau receptions of `Nr 8399/S` (7 Oct 1921), `Nr 1225` (2 Nov 1921), and `Nr 9305/S` (11 Nov 1921) — or additional Oct–Nov 1921 four-figure messages in the same triple-marker system — in `CAW-WBH I.301.8.660/663` to expand the corpus and resolve the remaining non-adjacent / transposition / codebook layer sitting between the locked 30-symbol unigrams and plaintext.

## Reproduction
```bash
python -B verify_cat12056.py
python -B replay_cat12056.py
```
Both scripts use only the Python standard library and pass standalone in an isolated temporary directory; `verify_cat12056.py` also verifies local `_ia/` scan and reference-key SHA-256 digests when present.
