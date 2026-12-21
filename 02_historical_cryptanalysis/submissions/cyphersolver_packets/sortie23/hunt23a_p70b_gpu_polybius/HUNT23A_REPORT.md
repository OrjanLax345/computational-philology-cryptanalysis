# Sortie 23 / Track 23A — `p70b` Copy-Jam Repair & GPU-Flipped `20,000`-Candidate Deep Polybius Polish

- **Verdict (Live Targets):** `TRAFFIC_CARD_ONLY` (`manual_plaintext_inspection_passed_break_gate = false`)
- **Hardware:** AMD Radeon RX 5700 XT (`Vulkan`) + 24-thread Ryzen 9 3900X
- **Total Compute (Strike 2):**
  - Stage 1 GPU (`adfgx_s1.wgsl`, `5.13 KB` / `5,248 B` LDS): **`7,667,712,000` (`7.67B`) SA evals**
  - Stage 2 GPU (`adfgx_gpu_polybius.wgsl`, `14.0 KB` / `14,336 B` LDS): **`2,000,000,000` (`2.00B`) deep `5×5` Polybius SA evals** (`20,000` cands × `4×1,250 = 5,000` steps/cand at **`31.6–41.5M` poly evals/s**, `2.41–3.17 s` per width!)
  - Stage 3 CPU (24t `26^4` WWI German quadgram polish): **`718,848,000` (`718.8M`) QG evals**
- **TDR Safety:** Max single dispatch chunk **`428.4 ms`** (`~4.7×` below `2,000 ms` Windows TDR limit)
- **Outbound Ops:** `github_or_email_writes = false`

---

## 1. Strike 1 — Wildcard-Preserving Copy-Jam & Indel Repair (All `6` Open 1918 `ADFGVX` Msgs)

Checked raw cached HTML metadata and exact hyphen positions (`-` preserved as unknown wildcard rather than stripped!), testing:
- Positive-control benchmark (`wwi_de_nosp_qg_f32.bin`, strict warmup-free digit penalty): `key-1918-10-04` **`QG_strict = -4.1865`**, `key-1918-09-19` **`QG_strict = -4.1506`**.
- **`p70b` (`6 Oct 1918`, `199` clean + `7` hyphens = `206` even, runs at `[3..4], [50..51], [83], [130..131]`):**
  - **Square-independent `IC_36` alignment clue (computed deterministically inside `strike1_copyjam_repair.py`):** On raw `p70b` (`len = 206`), `key-1918-10-04` (`order_0based`) scores `ph0 = 0.0311` (**`#3 / 21`**, behind `key-1918-11-19` `0.0336` and `key-1918-11-10` `0.0318`) and `ph1 = 0.0269`. With **`lead_pad = 1` (`'-' + p70b`, `len = 207`, `ph0`)**, `key-1918-10-04` rises to **`0.0374` (`#1 / 21`)**, and under hyphen-jitter `deltas = [0, -1, -2, -2]` (`len = 202`, `ph0`, tied with `[0, -1, -1, -2]`), `IC_36` reaches **`0.0406`** — still below genuine German `ADFGVX` positive controls (`key-1918-10-04`: `0.0481`, `key-1918-09-19`: `0.0444`).
  - Tested (all logged verbatim in `strike1_copyjam_results.json`): all **`625` hyphen-run jitters** (`±2` per run, best `QG_strict = -6.5490` at `[1, 2, 1, 2]`), **cyclic rotations (`22`) + `1`-column swaps (`231`) + reversed key** (best `swap_6_21`, `QG_strict = -6.6543`), **`10` alternate read orders** (`dec`/`col_enc` × `sq`/`sqT` × `ph0`/`ph1` + `rev_ct` `ph0`/`ph1`, best `enc_sq_ph0`, `QG_strict = -6.9872`), all-21-key lead/trail pad/drop (`inv_lp3_tp1`, `QG_strict = -6.1173`), and full single-position `ins1`/`ins2`/`del1` (`ins2@148`, `QG_strict = -6.3522`) — zero readable German.
- **All `6` open messages (`p70b, p73a, p145a, p170a, p194d, p198d`):**
  - Lead/trail pad (`0..8`/`0..4`) & drop (`1..6`) × all `21` keys (`ord` + `inv`): best `p145a` (`-5.2520`, mostly `?`), `p194d` (`-5.0816`, `19` ch stub); all coherent-German checks negative.
  - Full single-position `ins1`, `ins2`, `del1` across every character position × top chi-squared keys (incl. `key-1918-10-04`, `11-04`, `11-07`, `11-13a`, `11-13b`): best `p194d` (`-5.2836`), `p198d` (`-6.1623`), `p73a` (`-6.1973`), `p70b` (`-6.3522`) — all non-German gibberish.
- **Strike 1 Verdict:** **`TRAFFIC_CARD_ONLY`**. Even with wildcard parity preservation and exhaustive `±2` jitter/indel/shift/swap checks, `p70b` remains unrecoverable without knowing the exact jammed segment loss or alternate daily setting.

---

## 2. Strike 2 — GPU-Flipped `20,000`-Candidate Deep `5×5` Polybius Polish

### Calibration on Real Solved `POS_MAR29_5m_k19` (`432` chars, `k = 19`)

| Calibration Test | GPU Stage-2 Rate / Time | `true_tg` | `true_rank` | `S3_QG` | `EXACT` |
|---|---|---:|---:|---:|---|
| **`CALIB (a)` Planted true key (`slot 13,337`) + `19,999` random decoys** | **`31.6M` poly/s (`3.17 s`, `326 ms` chunk)** | **`-4.0467`** | **`1 / 20,000`** | **`-4.9607`** | **`True`** |
| `CALIB (b)` Blind S1 (`589.8M` IC+NegEnt → `20k` uniq) → S2 → S3 | `32.0M` poly/s (`3.13 s`, `313 ms` chunk) | — | *(not in pool; `min_H = 11/19`)* | `-5.3290` | `False` |

**Key methodological insight:**
- **`CALIB (a)` proves GPU Stage 2 (`adfgx_gpu_polybius.wgsl`) is rock-solid and fast:** given the true key buried anywhere inside `20,000` decoys, RX 5700 XT evaluates **`100M` deep Polybius SA steps in `3.17 s`** and ranks the true key **`#1 / 20,000` (`EXACT = True`, `DRITTDVAKHNAUSEUEHDUNGBEFFHLDNERBEWERUNGKEINEBASONDERENHAEIGNIXVE`)**!
- **`CALIB (b)` pinpoints the exact remaining barrier:** Blind Stage-1 `IC + 0.05·NegEnt` ranks all `20,000` top unique permutations at **`min_hamming_to_true = 11 / 19`** — so **zero** blind IC-seeded Stage-1 candidates even enter the true key's neighborhood on a `432`-char `k = 19` cluster. (Notice also a spurious `20k` IC candidate beat the true key's trigram score `-3.9709 > -4.0467`, whereas `26^4` **quadgrams** cleanly separated `-4.9607` vs `-5.3290` by **`+0.37`**!)

### Live Assault (`18` runs: `T5_MAR29_KEY2` `w = 14, 16..23` & `T6_MAR13_ADFGX` `w = 15..23`)

| Target | Best Width | `top_tg` | `S3_QG` | Sample `pt0` (Manually Inspected) | Verdict |
|---|---:|---:|---:|---|---|
| `T5_MAR29_KEY2` | `k = 22` | `-3.7620` | `-4.9816` | `SGUMSTANVEREZNJENIHRAIGEKUZVNHETEINOFUIOBR` | `TRAFFIC_CARD_ONLY` |
| `T6_MAR13_ADFGX` | `k = 23` | `-3.9672` | `-5.3410` | `HGCKMMDEIHRNKOENENDEERAZDITFRIKBBMGTIIAZZOWDJWUD` | `TRAFFIC_CARD_ONLY` |

*(Every top candidate across all 4 messages of `T5` `k = 19, 21, 22, 23` manually inspected — pure high-width overfit gibberish.)*

---

## Artifacts & Reproducibility

- Sources (zero hardcoded local paths, zero `target/` bloat): `Cargo.toml`, `src/adfgx_s1.wgsl`, `src/adfgx_gpu_polybius.wgsl`, `src/cpu_23a.rs`, `src/main.rs`
- Scripts & Outputs: `strike1_copyjam_repair.py`, `strike1_copyjam_results.json`, `strike2_gpu_polybius.log`, `strike2_gpu_polybius.json`, `build_hunt23a_deliverables.py`, `verify_hunt23a.py`, `hunt23a_results.json` (`11`-file SHA-256 manifest)
