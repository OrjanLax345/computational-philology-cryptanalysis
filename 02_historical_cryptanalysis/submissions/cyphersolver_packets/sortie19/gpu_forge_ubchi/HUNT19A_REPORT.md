# Sortie 19 / Hunt 19A — RX 5700 XT GPU Double-Transposition & *Übchi* Assault

**Verdict:** `TRAFFIC_CARD_ONLY`  
**Total GPU evaluations executed:** **`19,628,032,000`** (`19.63 billion` Lasry-style double/single columnar SA evaluations on native Windows Vulkan)  
**Hardware:** **AMD Radeon RX 5700 XT** (`Vulkan`, `DiscreteGpu`, `vendor=0x1002`, `device=0x731f`, driver `AMD proprietary driver 26.12.1`) paired with **AMD Ryzen 9 3900X** (`12` cores / `24` logical threads)  
**Outbound writes:** None (`github_or_email_writes: false`)

---

## 1. Executive Summary

1. **Native Windows Rust + `wgpu` Double-Transposition / *Übchi* Forge (`gpu_forge_ubchi`):**
   - Clean reproducible Rust `1.100.1` + `wgpu 31.0.1` Vulkan codebase (`Cargo.toml`, `src/ubchi.wgsl`, `src/cpu_stage2.rs`, `src/main.rs`) with **zero hardcoded local paths** and **zero `target/` bloat**.
   - **Native RDNA1 wave32 (`workgroup_size = 32`), `14,112 B` LDS (`<= 32,768 B` limit):** packed `wg_ct` (`400 B`), `wg_ord` (`k <= 24`), `u16` `wg_cs` (supports single messages `> 255` chars including `ALACHI 266`), packed `wg_mid` (`272 B`/msg), and `26×26` bigram log10 LUT (`2,704 B`), plus L2-resident `26×26×26` trigram log10 LUT (`70,304 B`) and **zero-modulo** rolling trigram indexing (`(p0*26 + p1)*26 + ch`).
   - Supports **single columnar** (`mode = 0`), **same-key double columnar / *Übchi*** (`mode = 1`, exact trailing `n_nulls` drop after pass 1), **multi-message in-depth joint scoring**, **all 5 Lasry-style SA neighborhood moves** (swap, insert/shift, reverse, block swap, cyclic rotation), on-GPU 2-opt polish, and 24-thread Rust `rayon` Stage-2 deep `26^4` quadgram polishing (`2-opt` + re-insert + segment reverse) + round-trip verification + `10,000`-trial MC.
   - **Exact GPU/CPU Parity:**
     - `KEY_DEC21_5part` (`w = 18, 3` nulls, `5` msgs = `392` chars): `192` keys checked, **`max_abs_diff = 2.05e-5`**.
     - `ALACHI266_u16cs` (`w = 22, 0` nulls, `1` msg = `266` chars): `64` keys checked, **`max_abs_diff = 4.77e-7`**.
   - **Windows TDR safety:** max single compute dispatch chunk **`400.8 ms`** (far below ~2,000 ms TDR ceiling).
2. **RX 5700 XT GPU vs. 24-Thread Ryzen 9 3900X Throughput:**
   - `DEC21_5part_k18_n3_TG`: **`23.37M/s`** vs `7.18M/s` (**`3.26×`**)
   - `DEC21_5part_k18_n3_BG`: **`26.39M/s`** vs `14.86M/s` (**`1.78×`**)
   - `DEC20_3part_k18_n3_TG`: **`62.89M/s`** vs `19.31M/s` (**`3.26×`**)
   - `ALACHI114_k18_n0_TG`: **`82.42M/s`** vs `23.16M/s` (**`3.56×`**) — peak **`86.8M/s`** during `ALACHI 114 w = 13` sweep!
   - Compared against Hunt 11A's compiled C++ `ubchi18_solver` (`5.9M/s` on 5–6-msg `w = 18`), our RX 5700 XT kernel delivers **`~4.0×` higher throughput on 5-msg `w = 18`** and **`~14×` on single-msg `w = 13–18`**.
3. **Landmark Calibration Breakthrough — Blind Exact Double-Transposition / *Übchi* Ceiling Pushed to `k = 16` (`6/6` Exact!):**
   - **4-part 3-null *Übchi* (`[74, 59, 73, 99]`, `305` chars, `16,384 × 12,000 = 196.6M` evals/run):** **`EXACT = True`** at **`k = 12`** (`6.44 s`), **`k = 14`** (`6.55 s`), AND **`k = 16`** (`6.71 s`) — shattering Hunt 10A's `k = 9` Python wall and Hunt 11B's `k = 12` C++ wall!
   - **Single-message `N = 114` double columnar (`0` nulls, `196.6M` evals/run):** **`EXACT = True`** at **`k = 12`** (`2.59 s`), **`k = 14`** (`2.63 s`), AND **`k = 16`** (`2.69 s`)!
   - **Honest Upper Wall (`k ≥ 18`):** `SYN_4part_k18_n3` (`196.6M` evals) stalled at `-6.1145` (vs `trueQG = -4.5101`). Both real positive controls — `POS_KEY_DEC21_k18_n3` (`w = 18, 3` nulls, **`trueQG = -5.3319`**) and `POS_ALACHI266_k22_n0` (`w = 22, 0` nulls, **`trueQG = -5.3160`**) — also stalled blindly (`-6.2258` and `-6.0577`). **Critical observation:** real WWI military telegrams carry Morse copy errors, abbreviations (`H.K.K.`), and Polish place names that depress `trueQG` by **`~0.75–0.82` log10/char** vs. clean literary German (*Werther*), widening the search gap above `k = 16`.
4. **Live Assault on All 3 Priority Targets (`TRAFFIC_CARD_ONLY`):**
   - **Target 1 — Dec 20, 1914 Eastern Front *Übchi* Cluster (`go-v-ur-1740`, `go-v-ur-2235`, `sd-v-ura-2246-p3`, `go-v-ura-0035`):** `20` GPU runs (`w = 14..20, n = 3` on `CLEAN3` at `589.8M` evals & `4RAW` at `262.1M`, plus `dropP`/`dropX` `79→78` at `w = 18`, plus `n = 0, 1, 2, 4` at `w = 18`). **Tight exclusion:** same-key 3-null *Übchi* at **`w = 14..16` is strongly excluded** (vs `3/3` exact synthetic recovery at `196.6M` evals). No German plaintext emerged at any width (`bestQG = -5.5131` at `CLEAN3 w = 20, n = 3`, gibberish).
   - **Target 2 — `SHD 1K686 GH-DH` (5 Feb 1915, `306` clean French letters, 3-msg depth):** `13` GPU runs (`fr` LM rebuilt cleanly from all 3 French books = **`1,457,993` chars** — fixing a `*** END OF` concatenation truncation that previously limited `fr` to `157k`!). Tested double same-key `w = 15..22` (`bestQG = -5.7824`) and single columnar `w = 18..22` (`bestQG = -5.6418`), **~`1.65–1.79` log10/char below true French `-3.9953`**. Zero French plaintext.
   - **Target 3 — `ALACHI 114` (3 Jul 1918, `114` clean German letters, `0` nulls):** `13` GPU runs (`de_xsp` `w = 13..22` at `524.3M` evals each + `de_nosp` `w = 18, 20, 22`). **Tight exclusion:** same-key 0-null double columnar at **`w = 13..16` is strongly excluded** (vs `3/3` exact synthetic recovery at `196.6M` evals). Best candidate (`de_nosp w = 22`, `bestQG = -5.4171`; `de_xsp w = 22`, `bestQG = -5.5684`) reads as overfit German-letter fragments (`ARTVALNUSIEFEDESCHHRER...`) with zero coherent sentence structure.

> **Methodological Warning on `mc_z`:** The reported `mc_z` (`+7.67` to `+10.87`, `0/10,000`) compares an **SA-optimized permutation** (selected from `196–590M` evaluations over `13!–22!` keys) against **10,000 unoptimized random permutations**. High `mc_z` is expected for *any* overfit SA output and is **never** evidence of a break; only exact plaintext coherence + matching `trueQG` (`~ -4.5 to -5.3` DE, `~ -4.0` FR) qualifies.

---

## 2. RX 5700 XT GPU vs. 24-Thread Ryzen 9 3900X Benchmark

| Workload | `k` / Mode / Nulls | Scorer | RX 5700 XT GPU (evals/s) | Max Chunk | Ryzen 9 3900X 24t (evals/s) | Speedup |
|---|---|---|---:|---:|---:|---:|
| `DEC21_5part` (`392` ch) | `k=18` dbl `n=3` | Trigram (L2 `70 KB`) | **`23.37M`** | `176 ms` | `7.18M` | **`3.26×`** |
| `DEC21_5part` (`392` ch) | `k=18` dbl `n=3` | Bigram (LDS `2.7 KB`) | **`26.39M`** | `163 ms` | `14.86M` | **`1.78×`** |
| `DEC20_3part` (`142` ch) | `k=18` dbl `n=3` | Trigram (L2 `70 KB`) | **`62.89M`** | `138 ms` | `19.31M` | **`3.26×`** |
| `ALACHI114` (`114` ch) | `k=18` dbl `n=0` | Trigram (L2 `70 KB`) | **`82.42M`** | `128 ms` | `23.16M` | **`3.56×`** |

---

## 3. Calibration Results (Synthetic & Real Positive Controls)

| Run | `k` | `n_nulls` | GPU Speed | `trueQG` | `bestQG` | `EXACT` Key | Round-Trip |
|---|---:|---:|---:|---:|---:|---|---|
| `SYN_4part_k12_n3` | 12 | 3 | `30.5M/s` | `-4.5545` | **`-4.5545`** | **`True`** | `305/305` |
| `SYN_4part_k14_n3` | 14 | 3 | `30.0M/s` | `-4.5346` | **`-4.5346`** | **`True`** | `305/305` |
| `SYN_4part_k16_n3` | 16 | 3 | `29.3M/s` | `-4.5471` | **`-4.5471`** | **`True`** | `305/305` |
| `SYN_4part_k18_n3` | 18 | 3 | `28.7M/s` | `-4.5101` | `-6.1145` | `False` | `305/305` |
| `SYN_114_k12_n0` | 12 | 0 | `76.0M/s` | `-4.7322` | **`-4.7322`** | **`True`** | `114/114` |
| `SYN_114_k14_n0` | 14 | 0 | `74.8M/s` | `-4.6813` | **`-4.6813`** | **`True`** | `114/114` |
| `SYN_114_k16_n0` | 16 | 0 | `73.2M/s` | `-4.6699` | **`-4.6699`** | **`True`** | `114/114` |
| `POS_KEY_DEC21_k18_n3` | 18 | 3 | `22.9M/s` | `-5.3319` | `-6.2258` | `False` | `392/392` |
| `POS_ALACHI266_k22_n0` | 22 | 0 | `34.3M/s` | `-5.3160` | `-6.0577` | `False` | `266/266` |

---

## 4. Target Assault Summaries (No Plaintext Breaks)

### Target 1 — Dec 20, 1914 Eastern Front *Übchi* Cluster
- `CLEAN3` (`[53, 45, 44] = 142` chars, `0` dots, `0` length discrepancies): `w = 14..20, n = 3` (`589.8M` evals each) + `w = 18, n ∈ {0, 1, 2, 4}` (`245.8M`). Best: `w = 20, n = 3`, `bestQG = -5.5131` (gibberish: `ABEXHASXNATEOERTXAUGER...`).
- `4RAW` (`[53, 79, 45, 44] = 221` chars, incl. `go-v-ur-2235` with 6-letter `DPIPXP`): `w = 14..20, n = 3` (`262.1M` evals each). Best: `w = 18`, `bestQG = -5.9595`.
- `4DROPP` / `4DROPX` (`go-v-ur-2235` `79 → 78` matching declared `CHI 78`) at `w = 18, n = 3` (`589.8M` evals each): no break.
- **Note:** Real `KEY_DEC21` (`w = 18, 3` nulls) sits just above our current blind `k = 16` ceiling; Dec 20 almost certainly uses a `w = 17..20` daily *Übchi* key analogous to `KEY_DEC18` / `KEY_DEC21`.

### Target 2 — `SHD 1K686 GH-DH` (5 Feb 1915, `306` French Letters)
- Double same-key `w = 15..22, n = 0` (`262.1M` evals each): `bestQG = -5.7824` (`w = 22`).
- Single columnar `w = 18..22` (`262.1M` evals each): `bestQG = -5.6418` (`w = 22`).
- True French baseline (`fr_quad.bin`): **`-3.9953`**. Gap **`1.65–1.79` log10/char**; zero French plaintext.

### Target 3 — `ALACHI 114` (3 Jul 1918, `114` German Letters, `0` Nulls)
- `de_xsp` double same-key `w = 13..22` (`524.3M` evals each): `bestQG = -5.5684` (`w = 22`).
- `de_nosp` double same-key `w = 18, 20, 22` (`262.1M` evals each): `bestQG = -5.4171` (`w = 22`, gibberish: `ARTVALNUSIEFEDESCHHRERAUTSEEPACKBAREURKT...`).
- **Exclusion:** Same-key 0-null double columnar at **`w = 13..16` is eliminated** (`2.7×` deeper than our `k = 16` exact synthetic recovery).

---

## 5. Recommended Next Steps for `k = 18..22`

Breaking real WWI `w = 18..22` double transposition blindly requires moving beyond pure unguided SA:
1. **Two-stage Lasry (2018) GPU solver:** exploit known-key/crib column adjacency on *`H.K.K.` / `OBERSTLEUTNANT` / `INFXDIV` / `ANGRIFFXGEGEN`* (or `ALACHI`'s `BERLIN` / `KONSTANTINOPEL` / `KREIS` / `VONXKRESS`) + **exact `X`-space word-boundary bonus** in the WGSL scorer.
2. **SHD 1K686 archival check:** inspect original scans for `go-v-ur-2235` (`DPIPXP`) and `sd-v-ura-2246` (missing front half of `p1`) so Dec 20 reaches 5-part depth comparable to `KEY_DEC21`.

---

## 6. Deliverables & Verification

- `Cargo.toml`, `src/ubchi.wgsl`, `src/cpu_stage2.rs`, `src/main.rs` *(zero hardcoded local paths; built via external `CARGO_TARGET_DIR`, zero `target/` bloat)*
- `build_lms_and_corpus.py`, `hunt19a_corpora.json`
- `gpu_ubchi_raw.json`, `gpu_ubchi_full.log`
- `build_hunt19a_deliverables.py`, `hunt19a_results.json` *(full SHA-256 manifest)*
- `inspect_19a.py`, `verify_hunt19a.py` *(deterministic verifier, exit `0`)*
