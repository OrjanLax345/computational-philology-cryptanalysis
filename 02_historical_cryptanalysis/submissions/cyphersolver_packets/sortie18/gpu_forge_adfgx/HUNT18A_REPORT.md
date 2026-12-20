# Sortie 18 / Hunt 18A — Rust + `wgpu` AMD RX 5700 XT GPU Cipher Forge & `ADFGX` 13 March 1918 Assault

**Verdict:** `TRAFFIC_CARD_ONLY`  
**Total GPU evaluations executed:** **`204,341,248,000`** (`204.34 billion` SA evaluations on native Windows Vulkan)  
**Hardware:** **AMD Radeon RX 5700 XT** (`Vulkan`, `DiscreteGpu`, `vendor=0x1002`, `device=0x731f`, driver `AMD proprietary driver 26.12.1`) paired with **AMD Ryzen 9 3900X** (`12` cores / `24` logical threads)  
**Outbound writes:** None (`github_or_email_writes: false`)

---

## 1. Executive Summary

1. **Native Windows Rust + `wgpu` GPU Cipher Forge Verified:** Built `gpu_forge_adfgx` (`Cargo.toml`, `src/probe.wgsl`, `src/adfgx.wgsl`, `src/cpu_stage2.rs`, `src/main.rs`) running natively on the **AMD Radeon RX 5700 XT** via `wgpu 31.0.1` Vulkan (`stable-x86_64-pc-windows-gnu` linked with WinLibs MinGW-w64 `16.2.0`).
   - VRAM readback probe: `16,384` elements, **`0` mismatches**, **`1.51 ms`**.
   - Exact GPU vs CPU `ADFGX` transposition IC parity: **`448` random keys** across `k ∈ {10, 14, 16, 17, 19, 21, 23}`, **`max_abs_diff = 3.73e-9`** (IEEE-754 float32 exact).
   - Windows TDR safety: chunked dispatches (`1,000` iters × `65,536` chains), **max single dispatch chunk = `550.2 ms`** (well below the ~2,000 ms TDR ceiling).
2. **RX 5700 XT Throughput (v1 → v2 Optimization):**
   - Initial v1 shader (`27.1 KB` LDS, per-symbol branch): `61.4M evals/s` (`2.50×` over 24-thread CPU).
   - Optimized **v2 shader** (`9.86 KB` LDS, packed `u8`-in-`u32` `wg_ct`/`wg_ord`/`wg_cs`, stride-25 conflict-free `wg_hist`, in-place mutate/undo, zero-branch unrolled pair loop, multiplicative cooling): **`223.8–244.7M evals/s` benchmarked** (`259.7M evals/s` peak at `k = 14`), achieving **`9.53×–10.47×` speedup over 24-thread Ryzen 9 3900X Rust `rayon` CPU** (`23.3–24.2M evals/s`) and `~14–16×` over Hunt 12B's C++ baseline.
3. **Synthetic Calibration Breakthrough (Hunt 12B `k = 14` Wall Broken to `k = 19`!):**
   - On identical `[184, 66, 50, 82]` German calibration plaintexts (`true_IC = 0.0650`, `true_biIC = 0.00707`, `true_QG = -4.8296`), **composite `metric = 1` (`IC + 0.05 × NegEntropy`)** eliminated pure-IC overfitting and achieved **exact plaintext AND exact key recovery** at:
     - **`k = 14`** (`QG = -4.8306`, `382/382`)
     - **`k = 16`** (`exact = True`, `QG = -4.8306`, `382/382` — pure IC failed at `0.0691 / -5.9429`)
     - **odd `k = 19`** (`exact = True`, `QG = -4.8306`, `382/382` — pure IC failed at `0.0660 / -5.7207`)
   - Overfit onset shifted from `k = 17` (pure IC) up to `k = 21` (with `k = 17` also stalling at `0.0764 / -5.7408` on this single planted key/seed).
4. **Real `13 March 1918` Assault (`4/4` `Not deciphered`, `[184, 66, 50, 82]` = `382` chars / `191` pairs):**
   - Swept `k = 14..23` (`metric = 0`, pure IC), `k = 17, 19, 21, 23` (`metric = 1`, `IC + 0.05 × NegEnt`), and `k = 17, 19, 21, 23, 24` (`metric = 2`, pure NegEnt), piping top `256` unique GPU permutations per run into the 24-thread Rust `rayon` Polybius 5×5 German quadgram SA solver (`de_quad.bin`).
   - **Result:** **Zero German plaintext breaks.** Best real quadgram score across all widths and metrics was **`-5.6103`** (`k = 23, m = 2`) and **`-5.6268`** (`k = 23, m = 1`, `biIC = 0.00569`), far below true German calibration **`-4.8306`** (`biIC = 0.00707`). All reported decryptions forward re-encrypt `382/382` trivially because they are invertible permutations of the ciphertext.
5. **Major Statistical Confounder Discovery — Lag-1 `adj_same` Control Dissolves Hunt 12B's `>+5σ` Odd-Width Signal:**
   - Against **10-seed i.i.d. shuffled nulls (`df = 9`, `1.97B` evals/width)**, Hunt 12B's odd-width `topIC` anomaly **replicated strongly**: `k = 19` (`t(9) = +4.61, p₁ = 6.36e-4, 0/10`), `k = 21` (`t(9) = +5.73, p₁ = 1.42e-4, 0/10`), `k = 23` (`t(9) = +3.93, p₁ = 1.72e-3, 0/10`), while `k = 17` remained null (`t(9) = +0.63, p₁ = 0.271, 3/10`).
   - **However**, real `13 March 1918` exhibits **depleted adjacent identical letters (`adj_same = [39, 8, 3, 9]`, `z = -2.28` overall, `-3.66` on the 3 short messages)**. When tested against a **10-seed lag-1 `adj_same`-matched null (`df = 9`, exact multiset AND exact `[39, 8, 3, 9]` adjacent repeats preserved, `1.97B` evals/width)**:
     - **`k = 17`:** `t(9) = +0.07, p₁ = 0.471, 4/10` null ≥ real (null).
     - **`k = 21`:** collapsed from `t(9) = +5.73` to **`t(9) = +1.01, p₁ = 0.170, 2/10`** null ≥ real (max null `0.0783 > 0.0775`).
     - **`k = 23`:** collapsed from `t(9) = +3.93` to **`t(9) = +1.76, p₁ = 0.056, 1/10`** null ≥ real (max null `0.0843 > 0.0831`).
     - **`k = 19`:** reduced from Hunt 12B's `+5.89σ` (`+4.61` i.i.d. `df = 9`) to a **marginal residual `t(9) = +2.63, p₁ = 0.0136, p₂ = 0.0272, 0/10`** null ≥ real — **does not clear Bonferroni `α = 0.05/4 = 0.0125` across the 4 tested widths.**
   - **Conclusion:** Most of the apparent odd-width `topIC` excess above i.i.d. shuffles was a **lag-1 anti-repeat confounder** (short columns with depleted adjacent repeats allow SA to segregate letter identities across alternating odd-width row boundaries). We keep **`13 March 1918` at `TRAFFIC_CARD_ONLY`**.

---

## 2. RX 5700 XT GPU vs. 24-Thread Ryzen 9 3900X CPU Benchmark

Identical `ADFGX` pure-IC simulated-annealing workload (`65,536` GPU chains × `2,000` iters = `131.07M` evals vs. `480` CPU chains × `20,000` iters = `9.60M` evals, `chunk = 500` iters):

| Width `k` | RX 5700 XT GPU (evals/s) | GPU Time / Max Chunk | Ryzen 9 3900X 24t CPU (evals/s) | CPU Time | Speedup (GPU / CPU) |
|---:|---:|---:|---:|---:|---:|
| 17 | `244.7M` | `0.54 s` / `134 ms` | `23.4M` | `0.41 s` | **`10.47×`** |
| 19 | `235.2M` | `0.56 s` / `143 ms` | `24.2M` | `0.40 s` | **`9.73×`** |
| 21 | `229.5M` | `0.57 s` / `146 ms` | `24.1M` | `0.40 s` | **`9.53×`** |
| 23 | `223.8M` | `0.59 s` / `150 ms` | `23.3M` | `0.41 s` | **`9.62×`** |

*(v1 baseline before LDS packing & branchless pair unrolling was `61.4M / 60.0M / 58.9M / 57.8M evals/s` = `2.49×–2.53×`; v2 delivered a `4.0×` shader speedup.)*

---

## 3. Gate 1 Raw HTML Verification (`13 March 1918`)

All 4 cached source pages independently re-checked:

| Intercept File | `Not deciphered` Badge | Clean `ADFGX` Length | `A / D / F / G / X` Counts | Adjacent Repeats (`adj_same`) |
|---|---|---:|---|---:|
| `childs-19180313-c7-ui-1220-adfgx.html` | `true` | `184` | `25 / 35 / 37 / 42 / 45` | `39` (exp `37.09`) |
| `childs-19180313-hm-pi-2005-adfgx.html` | `true` | `66` | `18 / 8 / 8 / 18 / 14` | `8` (exp `13.73`) |
| `childs-19180313-ir-do-1949-adfgx.html` | `true` | `50` | `15 / 7 / 7 / 16 / 5` | `3` (exp `11.08`) |
| `childs-19180313-kr-zs-0922-adfgx.html` | `true` | `82` | `20 / 14 / 17 / 19 / 12` | `9` (exp `15.95`) |
| **Total (4 messages)** | **`4/4`** | **`382` (`191` pairs)** | `78 / 64 / 69 / 95 / 76` | **`59`** (exp `76.86`) |

---

## 4. Synthetic Calibration (`[184, 66, 50, 82]`, `65,536 × 20,000 = 1.31B` Evals/Run)

Planted German plaintexts matching Hunt 12B (`true_IC = 0.0650`, `true_biIC = 0.00707`, `true_QG = -4.8296`):

| Metric | `k` | `topIC` | `selIC` | `bestQG` | Exact Key Match | Plaintext Recovered |
|---|---:|---:|---:|---:|---|---|
| `m=0` (pure IC) | 14 | `0.0650` | `0.0650` | **`-4.8306`** | `False` (IC-equiv) | **YES** |
| `m=1` (IC + 0.05·NegEnt) | 14 | `0.0650` | `0.0650` | **`-4.8306`** | `False` (IC-equiv) | **YES** |
| `m=0` (pure IC) | 16 | `0.0691` | `0.0691` | `-5.9429` | `False` | NO (overfit) |
| `m=1` (IC + 0.05·NegEnt) | **16** | `0.0650` | `0.0650` | **`-4.8306`** | **`True`** | **YES** |
| `m=0` (pure IC) | 17 | `0.0767` | `0.0751` | `-5.7726` | `False` | NO (overfit) |
| `m=1` (IC + 0.05·NegEnt) | 17 | `0.0764` | `0.0740` | `-5.7408` | `False` | NO (overfit) |
| `m=0` (pure IC) | 19 | `0.0660` | `0.0654` | `-5.7207` | `False` | NO (overfit) |
| `m=1` (IC + 0.05·NegEnt) | **19** | `0.0650` | `0.0650` | **`-4.8306`** | **`True`** | **YES** |
| `m=0` (pure IC) | 21 | `0.0869` | `0.0817` | `-5.7239` | `False` | NO (overfit) |
| `m=1` (IC + 0.05·NegEnt) | 21 | `0.0844` | `0.0762` | `-5.7045` | `False` | NO (overfit) |

---

## 5. Real `13 March 1918` Assault & Dual 10-Seed `df = 9` Null Comparison

### 5.1 Real `metric = 0` Width Profile (`k = 14..23`)
- Even widths: `k=14: 0.0587`, `k=16: 0.0589`, `k=18: 0.0620`, `k=20: 0.0654`, `k=22: 0.0695` (`bestQG: -6.0070 to -5.7890`).
- Odd widths: `k=15: 0.0599`, `k=17: 0.0649`, `k=19: 0.0739`, `k=21: 0.0775`, `k=23: 0.0831` (`bestQG: -5.9922 to -5.7445`).
- Alternative metrics on `k = 17, 19, 21, 23` (`+24`):
  - `metric = 1` (`IC + 0.05·NegEnt`): best `QG = -5.6268` (`k=23`, `topIC=0.0831`, `biIC=0.00569`).
  - `metric = 2` (pure `NegEnt`): best `QG = -5.6103` (`k=23`, `topIC=0.0647`, `biIC=0.00483`); `k=24` reached `QG = -5.7656`.
  - None show coherent March 1918 German military words across `m1..m4`.

### 5.2 Exact 10-Seed Null Controls (`df = 9`, `65,536 × 30,000 = 1.97B` Evals per Seed × Width)

| `k` | Real `topIC` | Hunt 12B `z` (`df=2`) | **i.i.d. Shuffle** Mean ± SD (`[min..max]`) | i.i.d. `t(9)` / `p₁` / `≥ real` | **`adj_same`-Matched** Mean ± SD (`[min..max]`) | `adj_same` `t(9)` / `p₁` / `≥ real` |
|---:|---:|---:|---|---|---|---|
| 17 | `0.0649` | `+0.31` | `0.0635 ± 0.0022` (`0.0611..0.0679`) | `+0.63` / `0.271` / `3/10` | `0.0647 ± 0.0026` (`0.0614..0.0683`) | **`+0.07`** / `0.471` / `4/10` |
| 19 | `0.0739` | `+5.89` | `0.0683 ± 0.0012` (`0.0664..0.0696`) | `+4.61` / `6.36e-4` / `0/10` | `0.0702 ± 0.0014` (`0.0683..0.0725`) | **`+2.63`** / `0.0136` / `0/10` |
| 21 | `0.0775` | `+5.40` | `0.0729 ± 0.0008` (`0.0716..0.0741`) | `+5.73` / `1.42e-4` / `0/10` | `0.0754 ± 0.0020` (`0.0718..0.0783`) | **`+1.01`** / `0.170` / `2/10` |
| 23 | `0.0831` | `+5.42` | `0.0764 ± 0.0017` (`0.0726..0.0788`) | `+3.93` / `1.72e-3` / `0/10` | `0.0790 ± 0.0023` (`0.0752..0.0843`) | **`+1.76`** / `0.0557` / `1/10` |

**Key takeaway:** Under **exact lag-1 `adj_same`-matched `df = 9` controls**, `k = 17, 21, 23` are statistically indistinguishable from random non-repeating sequences (`≥ real` occurs `4/10`, `2/10`, and `1/10` times, with seeds 204/207 exceeding real at `k=21` and seed 205 reaching `0.0843` at `k=23`). Only `k = 19` retains a marginal residual (`t(9) = +2.63, p₁ = 0.0136, p₂ = 0.0272, 0/10`), **below Bonferroni significance (`0.0125`)** and yielding no German plaintext (`bestQG = -5.7498`).

---

## 6. Next-Step Recommendations (For Future Sorties)

- **Why `13 March 1918` remains open:** With only `382` chars (`191` pairs) across 4 messages, single-key widths `k ≥ 20` enter the unicity/overfit ceiling unless a **language-coupled GPU kernel** (or **true crib / larger same-day intercept batch** from Childs' or NARA archives) is introduced.
- **Reusable RX 5700 XT Forge asset:** Our verified `wgpu` + Vulkan WGSL forge (`245M evals/s`, `10×` over 24-thread CPU) is now ready to accelerate **future transposition/homophonic/Playfair/Bifid/Double-Columnar** hunts across the BUREAU-8 queue.

---

## 7. Deliverables & Verification

- `Cargo.toml`, `src/probe.wgsl`, `src/adfgx.wgsl`, `src/cpu_stage2.rs`, `src/main.rs`
- `gpu_run_full.json`, `gpu_run_full.log` (`115.87B` evals: benchmark + calibration + real `m=0/m=1` + 10-seed i.i.d. null)
- `gpu_adjnull.json`, `gpu_adjnull.log` (`88.47B` evals: real `m=2` + 10-seed `adj_same`-matched null)
- `build_hunt18a_deliverables.py`, `hunt18a_results.json` (with full SHA-256 manifest)
- `inspect_and_diagnose.py`, `verify_hunt18a.py` (deterministic verifier, exit `0`)
