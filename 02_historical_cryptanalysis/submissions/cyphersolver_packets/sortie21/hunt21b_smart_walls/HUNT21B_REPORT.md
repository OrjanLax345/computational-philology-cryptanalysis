# Sortie 21 / Hunt 21B — RX 5700 XT Smart-Wall Assault (4 Strikes)

- **Verdict (Live Targets `T1`–`T6`):** `TRAFFIC_CARD_ONLY` (`manual_plaintext_inspection_passed_break_gate = false`)
- **Major Methodological Breakthroughs (Real Historical Positive Controls):**
  1. **Strike 3 (`ubchi_crib.wgsl`):** Cracked **real `k = 18` Battle of the Pilica *Übchi* (`POS_KEY_DEC21`, `5` parts, `3` nulls, `18! = 6.4 × 10¹⁵` keys)** **`EXACT = True` (`QG = -4.9144`, `5/5` exact round-trip)** from **one single 7- or 8-letter crib** — **`TOMASZOW` (`w = 6.0`, `hits = 8/8`) AND `SONDERN` (`w = 6.0`, `hits = 7/7`)**, both failing blindly in Hunt 19A and Hunt 20B!
  2. **Strike 1A (`adfgx_coupled.wgsl` `fixed_sq` + 24t Polybius SA):** Cracked **real `k = 19` `POS_MAR29_5m_k19` (`432` chars)** **`EXACT = True` in `4.19 s` (`31.3M/s`)** given the `5×5` square, and recovered the **entire `5×5` Polybius square to readable German in `0.43 s` (`QG = -4.9607`)** given the `k = 19` transposition key!
- **Hardware:** AMD Radeon RX 5700 XT (`Vulkan`, `max_compute_workgroup_storage_size = 32,768 B`)
- **Total Work:** **`16,667,088,000` (`16.67B`) SA GPU evaluations** + **`24,718,592` (`24.72M`) unique deduplicated book-stream phrase keys** (`26,682,652` raw windows) + **`27,600,000` CPU Polybius SA evaluations**
- **Parity:** `ubchi_crib` `DEC21 w/ TOMASZOW` **`4.77e-7`** (`64` keys); `adfgx_coupled` `fixed_sq MAR29_5m` **`4.77e-7`** (`64` keys)
- **TDR Safety:** Max single dispatch chunk **`1,743.6 ms`** (`< 2,000 ms` Windows TDR limit)
- **Outbound Ops:** `github_or_email_writes = false`

---

## Strategic Alignment with Hunt 21A Key-Signature Forensics

Hunt 21A (`key_forensics.json`, `30` solved WWI keys, `10,000` MC trials/key) revealed a sharp operational split:
- Phrase-key families: `abc_1915` (`Z_inv = +3.81 σ`, `p = 0.0001`), `ubchi_known_phrase` (`+2.38 σ`), `adfgvx_1918` (`+2.36 σ`).
- Non-phrase / random-like families: `adfgx_1918` (`-0.17 σ`), `ubchi_dt` (`KEY_DEC18`, `KEY_DEC21`: `-0.55 σ`), `alachi_1918` (`-1.81 σ`).

Accordingly, Strike 2 sweeps massive pre-1918 book streams for phrase keys, while Strikes 1A, 1B, and 3 attack `ADFGX`, *Übchi*, and `ALACHI` via half-reused keys, coupled German fitness, and historical cribs.

---

## Strike 1A — `ADFGX` Half-Reused Key Attack (`5.54B` GPU + `27.6M` CPU Evals)

### Calibration (`POS_MAR29_5m_k19`, `432` chars, `k = 19`)
| Test | Rate / Time | `bestQG` | Result |
|---|---|---:|---|
| `CAL_1A_FIXED_SQ_MAR29_k19` (known `5×5` square → blind `k=19` GPU SA) | `131.1M` (`31.3M/s`, `496 ms` chunk) | **`-4.9963`** | **`EXACT = True`** |
| `CAL_1A_FIXED_TR_MAR29_k19` (known `k=19` → blind `5×5` Polybius SA) | **`0.43 s`** (24t CPU) | **`-4.9607`** | `DRITTDVAKHNAUSEUEHDUNGBEFFHLDNERBEWERUNGKEINEBASONDERENHAEIGNIXVE` |

### Live Sweep (`5` unique 1918 `ADFGX` `5×5` squares + `23` unique 1918 `ADFGX`/`ADFGVX` keys = `56` rows)
- Tested every square (`w = 14..24` GPU single-columnar SA, `540.7M` evals/square) and every transposition key (24t Polybius SA) against **`T5_MAR29_KEY2`** and **`T6_MAR13_ADFGX`**.
- **Result:** **`TRAFFIC_CARD_ONLY`**. Best hit: `TR_key-1918-04-01_ON_T5_MAR29_KEY2` (`k = 20`, `QG = -5.4455`, `PORDNAMEGSVVNUFMALIEFROLICHARENDSVTADLAGGX` — gibberish). Neither target reuses a known 1918 square or transposition key verbatim.

---

## Strike 1B — Coupled-German-in-Loop `ADFGX` (`adfgx_coupled.wgsl`, `446.9M` GPU Evals)

Implemented an `14.0 KB` LDS Vulkan kernel scoring real `wwi_de_nosp_tg_i8` German trigrams **inside** the transposition SA loop (frequency-rank init + `28` greedy/random swaps across the top `16` symbols) at **`2.25–2.86M` coupled evals/s** (`182–206 ms` chunks).

| Run | `α_IC` | Rate | `topTG` | `IC` | `trueIC` | `bestQG` | `EXACT` |
|---|---:|---:|---:|---:|---:|---:|---|
| `CAL_1B_SYN19_PURE_TG` | `0.00` | `2.50M/s` | `-4.208` | `0.0507` | `0.0691` | `-5.5534` | `False` |
| `CAL_1B_POS_MAR29_a0.00` | `0.00` | `2.26M/s` | `-4.225` | `0.0558` | `0.0607` | `-5.4933` | `False` |
| `CAL_1B_POS_MAR29_a0.25` | `0.25` | `2.25M/s` | `-4.199` | `0.0613` | `0.0607` | `-5.5146` | `False` |
| `CAL_1B_POS_MAR29_a0.50` | `0.50` | `2.25M/s` | `-4.181` | `0.0578` | `0.0607` | `-5.5078` | `False` |
| Best live: `T5_MAR29_K2_COUPLED_w21` | `0.00` | `2.86M/s` | `-4.020` | `0.0582` | — | `-5.1197` | — |

**Engineering finding:** `28` random swaps per fresh transposition across `25` symbols introduces too much inner-loop Polybius variance (only `9%` of the `300` symbol pairs sampled), causing noisy transposition gradients compared to `31.3M/s` fixed-square SA. All `9` `T5_MAR29_KEY2` (`w = 14, 16..23`) and `9` `T6_MAR13` (`w = 15..23`) runs yielded **`TRAFFIC_CARD_ONLY`**.

---

## Strike 2 — Massive Pre-1918 Sliding-Window Book Sweep (`24.72M` Unique Keys)

Streamed Hunt 21A's verified **`30.79 MB` German** (`113` Gutenberg classics + OHL/Wolff *Kriegs-Depeschen*) and **`12.66 MB` French** (`18` Gutenberg classics) corpora, extracting word-aligned + sliding windows, deduplicating via 64-bit hashes per width, and sweeping directly on RX 5700 XT (`10.7–26.9M keys/s`):
- **`38` target×width sweeps** (`T1_DEC20_CLEAN3` `w=17..20`, `T2_ALACHI114` `w=17..23`, `T3_GHDH_FR` `w=15..23`, `T5_MAR29_KEY2` `w=15..23`, `T6_MAR13_ADFGX` `w=15..23`)
- **`24,718,592` unique column orders tested** (`26,682,652` raw windows)
- **Best overall:** `T5_MAR29_KEY2` `DE` `k = 20` (`top_phrase = EINEMUEHLEZUNACHTESS`, `QG = -5.4328`, `LSERNODASZUDENKSNPAPRGMITERAUSGLPERIEHNNAJ` — gibberish).
- **Result:** **`TRAFFIC_CARD_ONLY`**, matching Hunt 21A's finding that `adfgx_1918`, `ubchi_dt`, and `alachi_1918` show zero phrase-key ascent bias.

---

## Strike 3 — Battle of the Pilica Crib-Constrained *Übchi* (`10.68B` GPU Evals)

### Breakthrough Calibration on Real `POS_KEY_DEC21` (`ko-v-ura-2237`, `k = 18, n = 3`, `392` chars)

| Run | `w_crib` | Hits | `lm` | `bestQG` | `EXACT` | Round-Trip | Max Chunk |
|---|---:|---:|---:|---:|---|---|---:|
| `CAL_DEC21_TOMASZOW_w1.5` | `1.5` | `8/8` | `-4.392` | `-6.0308` | `False` | `5/5` | `1,599 ms` |
| `CAL_DEC21_TOMASZOW_w3.0` | `3.0` | `8/8` | `-4.407` | `-6.0477` | `False` | `5/5` | `1,502 ms` |
| **`CAL_DEC21_TOMASZOW_w6.0`** | **`6.0`** | **`8/8`** | **`-4.392`** | **`-4.9144`** | **`True`** | **`5/5`** | **`1,412 ms`** |
| **`CAL_DEC21_SONDERN_w6.0`** | **`6.0`** | **`7/7`** | **`-3.742`** | **`-4.9144`** | **`True`** | **`5/5`** | **`1,216 ms`** |
| `CAL_DEC21_VERBINDUNG_w6.0` | `6.0` | `10/10` | `-4.494` | `-6.1626` | `False` | `5/5` | `1,744 ms` |
| `CAL_DEC21_FROMMEL_w6.0` | `6.0` | `7/7` | `-4.380` | `-6.0283` | `False` | `5/5` | `1,224 ms` |
| `CAL_DEC21_PILICA_w6.0` | `6.0` | `6/6` | `-4.402` | `-6.0450` | `False` | `5/5` | `1,149 ms` |

Both `CAL_DEC21_TOMASZOW_w6.0` and `CAL_DEC21_SONDERN_w6.0` recovered the **entire `18`-column historical key exactly** (`2/5 = 40%` exact break rate across distinct cribs at `w = 6.0`!), outputting:
```
[0] KAVXKVRFSXFEHTXZMEIUNDZWANZCGSTENXNICHTXNACHXRZECZJCAXSONDERNXTOMASZOWX
[1] WBERSCHREITETXDORTXPIUIEAXWIRKTGEMCINSAMXMITXHXKXKXDREIX
[2] TUFXSUDUXUFERXZNRENTEASTUNGXUTNKXRSTURDXFUUGEUSXAXSPHUTZXUNSERERRECHTENXARMEERUAWKEX
[3] BALDXMITXHXKXKXDREIXVERBINDUNGAUFNEHMENXTAKTISCHESXHANDELXUXUNTERKUNPT
[4] FROMMERXHEUTEXSPARAXXTOMASZOWXWIRDVONXXORPSXPOSEUXZUROFFENHALTUUGXDESXDORTCGXUBERGAMGESXBESETZTX
```

### Live Crib Sweep (`90` runs, `100.0%` exact round-trip parity)
- `T1_DEC20_CLEAN3` (`w = 17..20, n = 3`, `15` Pilica cribs = `60` runs)
- `T1_DEC20_4RAW` (`w = 18..19, n = 3`, `6` Pilica cribs = `12` runs)
- `T2_ALACHI114` (`w = 18, 20, 22, n = 0`, `6` July 1918 Ukraine cribs = `18` runs)
- **Result:** **`TRAFFIC_CARD_ONLY`**. Because `T1_DEC20_CLEAN3` (`142` chars) and `T2_ALACHI114` (`114` chars) are much shorter than `POS_KEY_DEC21` (`392` chars), SA at `k = 18..22` easily embeds isolated crib strings inside gibberish (best `T1_DEC20_w19_BRUECKE`, `QG = -5.4004`, `PENANXGEXGAERSBORETEFXERETERSANSISOATIXBRUECHTERAE`).

---

## Artifacts & Reproducibility

- Sources (zero hardcoded local paths, zero `target/` bloat): `Cargo.toml`, `src/ubchi_crib.wgsl`, `src/adfgx_coupled.wgsl`, `src/cpu_21b.rs`, `src/main.rs`
- Scripts & Corpora: `hunt21b_corpora.json`, `parse_strike1b.py`, `inspect_21b.py`, `build_hunt21b_deliverables.py`, `verify_hunt21b.py`
- Logs & Outputs: `strike13.log`, `strike1b_coupled.json`, `strike1a_full.log`, `strike1a_full.json`, `strike2_book.log`, `strike2_book.json`, `strike3_full.log`, `strike3_full.json`, `hunt21b_results.json` (`18`-file SHA-256 manifest)
