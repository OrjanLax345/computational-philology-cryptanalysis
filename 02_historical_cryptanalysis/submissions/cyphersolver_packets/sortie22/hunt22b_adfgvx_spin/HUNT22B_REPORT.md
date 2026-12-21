# Sortie 22 / Hunt 22B — RX 5700 XT `ADFGVX` (`6×6`) & Open Phrase-Keyed *Übchi* Assault

- **Verdict (Live Targets):** `TRAFFIC_CARD_ONLY` (`manual_plaintext_inspection_passed_break_gate = false`; `0` Gmail drafts created)
- **Hardware:** AMD Radeon RX 5700 XT (`Vulkan`, `0x1002:0x731f`, driver `26.12.1 (AMD proprietary shader compiler)`) + 24-thread Ryzen 9 3900X
- **Peak Throughput (`8.75 KB` `adfgvx.wgsl` LDS & `12.5 KB` `ubchi_open.wgsl` LDS):**
  - **`ADFGVX` blind `36`-bucket `IC + 0.05·NegEnt`:** **`311.5M evals/s`** (`p194d`, `35 ms` chunk!)
  - **`ubchi_open`:** **`262.9M evals/s`** (`SGL` short msg)
- **Total GPU Work:** **`81,461,248,000` (`81.46B`) SA GPU evaluations** + **`64,169,272` (`64.17M`) unique book-stream phrase & keyword evaluations** across verified pre-1918 German literature (`30.79 MB`) + `444,758` WWI keywords
- **Exact GPU/CPU Parity:** `adfgvx_ic = 1.49e-8`, `adfgvx_fsq = 9.54e-7`, `ubchi_open = 4.77e-7`
- **TDR Safety:** Max single dispatch chunk **`410.2 ms`** (`~5×` below `2,000 ms` Windows TDR limit)
- **Outbound Ops:** `github_or_email_writes = false`

---

## 1. `ADFGVX` Calibration (Real Solved 1918 Positive Controls — Modes A & C)

| Control | `k` / Chars | `trueIC` | `trueQG` | `Mode A` `fixed_sq` | `Mode A` `fixed_tr` (24t CPU) | `Mode C` Blind `IC+NegEnt` |
|---|---:|---:|---:|---|---|---|
| `key-1918-10-04` | `22 / 124` | `0.0481` | `-4.5252` | `109.6M/s`, `QG=-3.5706`, `EX=False` | `0.09 s`, `QG=-4.2381` (short `62` dig.) | `167.7M/s`, **`topIC=0.0899`** (`+87%` overfit!), `EX=False` |
| **`key-1918-09-19`** | **`22 / 222`** | `0.0444` | `-4.6236` | `68.0M/s`, `QG=-4.9242`, `EX=False` | **`0.17 s`**, **`QG=-4.1168`** (**readable DE!**) | `114.6M/s`, **`topIC=0.0688`** (`+55%` overfit!), `EX=False` |

- **Calibration breakthrough (`Mode A fixed_tr`):** Given the transposition key alone (**zero knowledge of the `6×6` Polybius square**), `solve_polybius36_sa` recovered **`key-1918-09-19`** to unmistakable German military prose in **`0.17 s`**:
  - Recovered: `AZ5NACH22OLUD5RTR5E1XNR4S4KVERSANDLIEMANINACHDRAHTENDIG0Q3AUSGESUCHTETAUBENUEBERWEISENWIRDONACHROCHEFR1JD4JPK3O`
  - True:      `AKONACH22XZUDORTROEM3NR8S86VERSANDZIELANINACHDRAHTENDIG150AUSGESUCHTETAUBENUEBERWEISENWIRDXNACHRXCHEFRM4D84760X`
- **Hard short-message ceiling:** Even with zero `biIC` and digit-break warmup-`0.0` bug fixed (`eval_fixed_sq_36` + `score_dig36_qg`), single-message `124–222`-char `k = 22` `ADFGVX` suffers `+55%` to `+87%` fake-IC overfitting (`0.0899` vs `0.0481`), confirming blind recovery requires either reused half-keys (`Mode A`) or larger homogeneous multi-message depth (`N >= 600–1,000` chars).

*(Also fixed `parse_sq_36` to mask `'?'` cells in partially solved 1918 squares cleanly as sentinel `36`, allowing all `21` half-keys to run without dropping a single square.)*

---

## 2. Live Strike 1 — Open 1918 `ADFGVX` Targets (`8` targets × Modes A, B, C)

Tested all `6` verified `Not deciphered` Eastern Front `ADFGVX` intercepts (hyphens masked as `'?'`) plus `2` homogeneous pairs (`CLUSTER_NOV15_PAIR`, `CLUSTER_P145A_P194D`) against **all `21` solved 1918 `ADFGVX` `6×6` squares + all `21` keys** (`Mode A`), **`~512k–554k` unique German book+keyword phrases per width** (`Mode B`, `32–49M/s`), and **`393.2M` blind SA evals per width** (`Mode C`, `118–311.5M/s`).

| Target | Msgs / Raw Chars | `Mode A` Best `sq` `QG` | `Mode A` Best `tr` `QG` | `Mode B` Best Phrase (`k`, `QG`) | `Mode C` Best `IC` (`k`, `QG`) | Verdict |
|---|---:|---:|---:|---|---|---|
| `childs-ef-p70b-adfgvx` | `1 / 206` | `-3.5433` | `-3.9651` | `BEDUERFENESWOHLSOVIELIC` (`23`, `-4.1201`) | `0.0680` (`22`, `-4.0844`) | `TRAFFIC_CARD_ONLY` |
| `childs-ef-p73a-adfgvx` | `1 / 178` | `-3.6163` | `-4.3436` | `ANTEILANIHMBESONDER` (`19`, `-4.2285`) | `0.0912` (`17`, `-4.0787`) | `TRAFFIC_CARD_ONLY` |
| `childs-ef-p145a-adfgvx` | `1 / 192` | `-3.5650` | `-4.0430` | `BARONHATTEEINKLEI` (`17`, `-4.2282`) | `0.0813` (`17`, `-4.1074`) | `TRAFFIC_CARD_ONLY` |
| `childs-ef-p170a-adfgvx` | `1 / 106` | `-3.4226` | `-4.0590` | `BULBULSNACHTLIEDBULB` (`20`, `-3.9655`) | `0.1038` (`16`, `-3.6551`) | `TRAFFIC_CARD_ONLY` |
| `childs-ef-p194d-adfgvx` | `1 / 45` | `-3.2450` | `-3.2505` | `SEINBESCHIEDENTEILI` (`19`, `-3.3053`) | `0.1991` (`19`, `-3.2083`) | `TRAFFIC_CARD_ONLY` |
| `childs-ef-p198d-adfgvx` | `1 / 165` | `-3.6447` | `-4.2851` | `EUCHNICHTSELBSTINEU` (`19`, `-4.3361`) | `0.0891` (`23`, `-4.1677`) | `TRAFFIC_CARD_ONLY` |
| `CLUSTER_NOV15_PAIR` | `2 / 210` | `-3.7972` | `-4.3981` | `OKTOBERABENDSNACH` (`17`, `-4.5343`) | `0.0713` (`21`, `-4.4395`) | `TRAFFIC_CARD_ONLY` |
| `CLUSTER_P145A_P194D` | `2 / 237` | `-3.6918` | `-4.4083` | `BRAUNVERSETZTESTELLTNU` (`22`, `-4.3866`) | `0.0698` (`22`, `-4.3035`) | `TRAFFIC_CARD_ONLY` |

*(Every top candidate manually inspected via `inspect_22b.py` — all gibberish; no coherent 1918 German military prose. Higher `QG` on short `p194d` (`45` chars = `22` digraphs) reflects short-length overfitting.)*

---

## 3. Live Strike 2 — Top Untouched Open 1915 *Übchi* Targets (`6` configs, `100.0%` RT Parity)

Desk 1 screened out `4` low-`IC` non-transposition candidates (`IC = 0.044–0.052`), focusing RX 5700 XT cycles cleanly on the `3` genuine unshifted German *Übchi* targets (`DE_r = +0.742..+0.908`):

| Config | Mode / Nulls | Msgs / Chars | Blind Best (`k`, Rate, `QG`) | Book Best (`k`, Phrase, `QG`) | Crib Best (Crib, `QG`) | Verdict |
|---|---|---:|---|---|---|---|
| `UBCHI_1915_06_03_PRZEMYSL_DBL_n0` | `DBL / 0` | `1 / 106` | `21`, `104.0M/s`, `-5.1893` | `13`, `ANHOERUNGDIES`, `-5.6688` | `EROBERT`, `-5.3515` | `TRAFFIC_CARD_ONLY` |
| `UBCHI_1915_06_03_PRZEMYSL_DBL_n3` | `DBL / 3` | `1 / 106` | `20`, `106.9M/s`, `-5.1978` | `18`, `GOETZWOISTMEINPFER`, `-5.6511` | `EROBERT`, `-5.4246` | `TRAFFIC_CARD_ONLY` |
| `UBCHI_1915_06_03_PRZEMYSL_SGL` | `SGL / 0` | `1 / 106` | `19`, `166.5M/s`, `-5.1579` | `12`, `REIMSUNDMAAS`, `-5.6850` | `DIVISION`, `-5.4136` | `TRAFFIC_CARD_ONLY` |
| `UBCHI_1915_03_20_SA_SD_DBL_n0` | `DBL / 0` | `1 / 67` | `20`, `147.1M/s`, `-4.6094` | `15`, `WOHINSIESCHREIT`, `-5.0631` | `STELLUNG`, `-4.7323` | `TRAFFIC_CARD_ONLY` |
| `UBCHI_1915_03_20_SA_SD_SGL` | `SGL / 0` | `1 / 67` | `18`, `231.8M/s`, `-4.6498` | `10`, `LORDBYRONG`, `-5.1971` | `BELFORT`, `-4.7331` | `TRAFFIC_CARD_ONLY` |
| `UBCHI_1915_03_03_04_PAIR_DBL_n0` | `DBL / 0` | `2 / 163` | `21`, `68.3M/s`, `-5.5594` | `15`, `ARMEENDENSTOSSI`, `-5.8390` | `FEIND`, `-5.6732` | `TRAFFIC_CARD_ONLY` |

*(All `blind` and `crib` runs passed `100.0%` exact forward round-trip parity. All top plaintexts manually inspected — anagrammed / short-length overfit German-syllable gibberish.)*

---

## 4. Artifacts & Reproducibility

- Sources (zero hardcoded local paths, zero `target/` bloat): `Cargo.toml`, `src/adfgvx.wgsl`, `src/ubchi_open.wgsl`, `src/cpu_22b.rs`, `src/main.rs`
- Scripts & Inputs: `stage_hunt22b_input.py`, `hunt22b_input.json`, `inspect_22b.py`, `build_hunt22b_deliverables.py`, `verify_hunt22b.py`
- Logs & Outputs: `hunt22b_full.log`, `hunt22b_raw.json`, `hunt22b_results.json` (`12`-file SHA-256 manifest)
