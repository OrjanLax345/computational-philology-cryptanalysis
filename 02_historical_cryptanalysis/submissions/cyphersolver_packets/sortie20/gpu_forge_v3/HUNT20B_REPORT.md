# Sortie 20 / Hunt 20B — RX 5700 XT GPU Forge v3 Report

- **Verdict:** `TRAFFIC_CARD_ONLY` (all 6 live targets `T1`–`T6`, confirmed after manual plaintext inspection of every flagged candidate; `manual_plaintext_inspection_passed_break_gate = false`)
- **Hardware:** AMD Radeon RX 5700 XT (`Vulkan`, `DiscreteGpu`, `0x1002:0x731f`, driver `26.12.1 (AMD proprietary shader compiler)`, `max_compute_workgroup_storage_size = 32,768 B`)
- **Total GPU Work:** **`33,193,984,000` (`33.19B`) SA GPU evaluations** (`27,033,600,000` main full run + `6,160,384,000` `w_bi` ablation) + **`2,461,298` (`2.46M`) historical keyword/passphrase evaluations** across WWI German (`438,114` phrases len `13..24`) and French (`234,821` phrases len `14..24`) dictionaries
- **TDR Safety:** Max single dispatch chunk **`1,358.4 ms`** (`< 2,000 ms` Windows TDR limit)
- **Outbound Ops:** `github_or_email_writes = false`

---

## 1. Exact GPU/CPU Parity & Memory-Hierarchy Progression

| Engine Check | Keys Checked | `max_abs_diff` |
|---|---:|---:|
| `ubchi_v3` `i8` trigram LUT (`DEC21`, `k=18, n=3`) | 64 | **`4.77e-7`** |
| `adfgx_v3` `biIC`-LDS (`MAR29_KEY2`, `k=19`, 10 masked `'?'`) | 64 | **`3.73e-8`** |

### RDNA 1 Memory-Hierarchy Discovery (`ubchi_v3`)

Packing the `17.6 KB` `int8` trigram LUT **inside on-chip LDS** (`ubchi_v3a`, `29,752 B` total LDS) triggered an **LDS occupancy cliff** on RDNA 1 (cutting active wave32 workgroups per CU), slashing throughput nearly **`2×`** vs Hunt 19A `v2` (`f32` L2). Moving the exact same `17.6 KB` `int8` packed trigram LUT to **L0/L1/L2 cache** (`ubchi_v3b`, `12,176 B` total LDS) immediately beat both `v2` and 24-thread Ryzen 9 3900X CPU:

| Benchmark | 24t Ryzen 9 3900X CPU | `v2` (`f32` L2) | `v3a` (`i8` LDS, `29.8 KB`) | **`v3b` (`i8` L1/L2, `12.2 KB`)** | Speedup vs `v2` | Speedup vs 24t CPU |
|---|---:|---:|---:|---:|---:|---:|
| `ALACHI 114` (`k=18, n=0`) | `23.17M/s` | `82.42M/s` | `46.77M/s` | **`95.51M/s`** | **`1.16×`** | **`4.12×`** |
| `DEC21_5p` (`k=18, n=3`) | `7.18M/s` | `23.37M/s` | `14.67M/s` | **`31.81M/s`** | **`1.36×`** | **`4.43×`** |

`adfgx_v3` (`k=19`, 25-unigram + 625-bigram `u8`-packed LDS = `25,344 B`):
- With `biIC` enabled (`w_bi > 0`): **`22.72M/s`** (`MAR13_4m`, `382` chars), **`25.01M/s`** (`MAR29_KEY2`, `336` pos / `326` known / `10` `'?'`).
- With `biIC` disabled (`w_bi = 0.0`, skipping `wg_bi` updates): **`25.5M/s`** (`SYN_k19`), **`28.3M/s`** (`MAR29_KEY2` `k=19`), **`30.0M/s`** (`MAR29_KEY2` `k=14`).

*(All `ubchi_v3` runs achieved `100.0%` exact forward double-transposition round-trip parity across every evaluated plaintext.)*

---

## 2. Module 1 — `ubchi_v3` Calibration & WWI Domain LM Lift

Leak-free Hunt 20A WWI Domain LM (`35%` `ww1ciphers` clean telegrams + `40%` OHL/Wolff *Kriegs-Depeschen* 1914–1915 + `25%` verified German Gutenberg + `1.5%` Morse smoothing; `0` leakage probes passed):
- `wwi_de_xsp_tg_i8.bin`: `scale = 0.017325`, `offset = -3.851209`
- `wwi_de_nosp_tg_i8.bin`: `scale = 0.015877`, `offset = -4.036605`

| Run | `k` | Mode / Rep | LM | `trueQG` | `bestQG` | `EXACT` |
|---|---:|---|---|---:|---:|---|
| `SYN_4p_k16_STD_BOOK` | 16 | `STD / 1` | `book_de_xsp` | `-4.5929` | `-4.5929` | **`True`** |
| `SYN_4p_k16_HOM_PT_WWI` | 16 | `HOM / 8` | `wwi_xsp` | `-4.1195` | `-4.1195` | **`True`** |
| `SYN_4p_k18_STD_BOOK` | 18 | `STD / 1` | `book_de_xsp` | `-4.5921` | `-6.0596` | `False` |
| `SYN_4p_k18_HOM_PT_WWI` | 18 | `HOM / 8` | `wwi_xsp` | `-4.1005` | `-5.7455` | `False` |
| `SYN_4p_k20_STD_BOOK` | 20 | `STD / 1` | `book_de_xsp` | `-4.6043` | `-6.0598` | `False` |
| `SYN_4p_k20_HOM_PT_WWI` | 20 | `HOM / 8` | `wwi_xsp` | `-4.1102` | `-5.7757` | `False` |
| `POS_DEC21_STD_BOOK` | 18 | `STD / 1` | `book_de_xsp` | `-5.3319` | `-6.2254` | `False` |
| `POS_DEC21_STD_WWI` | 18 | `STD / 1` | `wwi_xsp` | **`-4.9144`** | `-5.9454` | `False` |
| `POS_DEC21_HOM_PT_WWI` | 18 | `HOM / 8` | `wwi_xsp` | **`-4.9144`** | `-5.9365` | `False` |
| `POS_AL266_HOM_PT_WWI` | 22 | `HOM / 8` | `wwi_xsp` | **`-4.7171`** | `-5.7828` | `False` |

**Key finding:** The WWI Domain LM produced a dramatic **`+0.42`** `trueQG` lift on real `POS_DEC21` (`-5.3319 → -4.9144`) and **`+0.60`** vs Hunt 19A's book LM baseline on real `POS_AL266` (`-5.3160 → -4.7171`), and cleanly solved `SYN_4p_k16` (`EXACT=True`), while `k=18..22` remained beyond blind SA search ceiling without crib/structural constraints.

---

## 3. Module 2 — `adfgx_v3` `biIC` Overfitting Discovery & `w_bi` Ablation

In the main `full` run (`w_bi = 4.0`), **all 6 `adfgx_v3` calibration runs returned `EXACT = False`**, with `topBI` spiking up to **`0.01668`** (`2.27×` the true key's `0.00736` on `SYN_ADFGX_382_k22`). A controlled `w_bi ∈ {0.0, 0.25, 1.0, 4.0}` ablation (`gpu_v3_wbi_ablation.json`) pinpointed the exact cause:

| Run | `w_bi` | Rate | `trueIC` | `topIC` | `trueBI` | `topBI` | `bestQG` | `EXACT` |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **`SYN_k19_wbi_0`** | **`0.00`** | **`25.5M/s`** | `0.0635` | `0.0697` | `0.00690` | `0.00000` | **`-4.1848`** | **`True`** |
| `SYN_k19_wbi_0.25` | `0.25` | `20.2M/s` | `0.0635` | `0.0719` | `0.00690` | `0.00518` | `-5.3108` | `False` |
| `SYN_k19_wbi_1` | `1.00` | `20.2M/s` | `0.0635` | `0.0688` | `0.00690` | `0.00633` | `-5.4402` | `False` |
| `SYN_k19_wbi_4` | `4.00` | `20.3M/s` | `0.0635` | `0.0643` | `0.00690` | `0.00857` | `-5.4380` | `False` |
| `POS_MAR29_k19_wbi_0` | `0.00` | `22.5M/s` | `0.0607` | `0.0760` | `0.00519` | `0.00000` | `-5.3892` | `False` |
| `POS_MAR29_k19_wbi_0.25` | `0.25` | `18.0M/s` | `0.0607` | `0.0760` | `0.00519` | `0.00645` | `-5.3938` | `False` |
| `POS_MAR29_k19_wbi_1` | `1.00` | `18.0M/s` | `0.0607` | `0.0760` | `0.00519` | `0.00645` | `-5.3946` | `False` |
| `POS_MAR29_k19_wbi_4` | `4.00` | `18.1M/s` | `0.0607` | `0.0713` | `0.00519` | `0.00745` | `-5.4262` | `False` |

**Takeaway:**
1. On short `382`-char clusters (`~186` digraph pairs across `625` buckets), **even `w_bi = 0.25` destroys `k=19` exact recovery AND cuts GPU throughput by `21%`**. `SYN_k19_wbi_0` decoded clean German (`ERRVDERGOLTZUNDMAIORGRAFIOLFSMEELTREFFENMITSTABAMACHTUNDZWANZIGSTENIULIINABNAHMEDESANGEKOMME...`).
2. Even more fundamentally, on the real solved **5-message `POS_MAR29_5m_k19` (`432` chars)**, **both** `topIC = 0.0760 > trueIC = 0.0607` (`+25%`) and `topBI = 0.00645 > trueBI = 0.00519` (`+24%`) peak higher on spurious transpositions than on the true historical key — demonstrating an information-theoretic ceiling for blind Polybius-invariant IC/biIC objectives on short military ADFGX clusters without more messages/cribs or coupled Polybius/LM scoring.

---

## 4. Live Assault Results (`T1`–`T6`, All Inspected Plaintexts `TRAFFIC_CARD_ONLY`)

| Target | Best Config | Width | `bestQG` | Top Key / Metric | Human Plaintext Inspection |
|---|---|---:|---:|---|---|
| **`T1` Dec 20 Ubchi** | `T1_DEC20_CLEAN3_w19_n3` | 19 | `-5.2739` | `rt = 142/142` | `EAESSABLAXEETPOX...` (SA `ER/X` stuffing gibberish) |
| **`T2` `ALACHI 114`** | `T2_AL114_DENOSP_w22_n0` | 22 | `-5.1088` | `rt = 114/114` | `TXWCIPDAOXHRKORT...` (114-ch `k=22` overfitting gibberish) |
| **`T3` `SHD 1K686 GH-DH`** | `T3_GHDH_DBL_w22` | 22 | `-5.8042` | `rt = 306/306` | `OAREZUPHMONENENE...` (French syllable gibberish) |
| **`T5` `MAR29` key-2 (`biIC`)** | `T5_MAR29_KEY2_w23` | 23 | `-5.0205` | `topIC=0.0759, biIC=0.01515` | `STENUFENBEIDERSH...` (`biIC` overfit gibberish) |
| **`T5` `MAR29` key-2 (`w_bi=0`)** | `T5_MAR29_KEY2_w0_k23` | 23 | `-5.0694` | `topIC=0.0877` | `RIGFUERETAETEUTE...` (high-width IC overfit gibberish) |
| **`T6` `MAR13` ADFGX** | `T6_MAR13_biIC_w23` | 23 | `-5.4293` | `topIC=0.0748, biIC=0.01110` | `AQQWXAXIREIEETSE...` (gibberish) |

### `T4` — GPU Historical Keyword / Passphrase Sweeps (`2,461,298` Total Evals in `0.41 s` GPU Time)

| Target | `w_bi` | `k` Range | Keys Tested | GPU Sec | Rate | Top Phrase (`k`) | `topQG` |
|---|---:|---|---:|---:|---:|---|---:|
| `T1_DEC20_CLEAN3` | — | `14..22` | `353,567` | `0.018 s` | `20.2M/s` | `DANZIGFUERLAGER` (15) | `-5.8200` |
| `T2_ALACHI114` | — | `14..24` | `374,582` | `0.018 s` | `21.1M/s` | `OFFENEFENSTERUND` (16) | `-5.9349` |
| `T3_GHDH_FR` | — | `14..24` | `234,821` | `0.020 s` | `11.7M/s` | `CASTELNAUORDRE` (14) | `-6.1170` |
| `T5_MAR29_KEY2` | `4.0` | `14..24` | `374,582` | `0.056 s` | `6.6M/s` | `UEBERHAUPTDIESE` (15) | `-5.5386` |
| `T6_MAR13_ADFGX` | `4.0` | `14..24` | `374,582` | `0.059 s` | `6.3M/s` | `FALKENHAYNUFER` (14) | `-5.6933` |
| `T5_MAR29_KEY2_w0` | `0.0` | `14..24` | `374,582` | `0.186 s` | `2.0M/s` | `DEUTSCHEDESSCHUETZE` (19) | `-5.5183` |
| `T6_MAR13_ADFGX_w0` | `0.0` | `14..24` | `374,582` | `0.051 s` | `7.4M/s` | `NURVERSUCHTDIE` (14) | `-5.8746` |

*(No keyword hit produced coherent German or French plaintext.)*

---

## 5. Artifacts & Reproducibility

- Sources (zero hardcoded local paths, zero `target/` bloat): `Cargo.toml`, `src/ubchi_v3.wgsl`, `src/adfgx_v3.wgsl`, `src/cpu_v3.rs`, `src/main.rs`
- Scripts & Corpora: `stage_20b_corpora.py`, `hunt20b_corpora.json`, `inspect_20b.py`, `build_hunt20b_deliverables.py`, `verify_hunt20b.py`
- Logs & Outputs: `gpu_v3_full.log`, `gpu_v3_raw.json`, `gpu_v3_wbi_ablation.log`, `gpu_v3_wbi_ablation.json`, `hunt20b_results.json` (14-file SHA-256 manifest)
