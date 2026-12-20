# Sortie 20 — Hunt 20A: Leak-Free WWI Telegraph Domain LM & Historical Keyword Dictionary

- **Desk:** `desk1-yservice` (Desk 1 — Y-Service & Bureau Control Plane)
- **Date:** 2026-12-21
- **Folder:** `sorties\sortie20\hunt20a_wwi_domain_lm\`
- **Manifest:** `HUNT20A_MANIFEST.json` (all SHA-256s, holdout exclusion proof, `int8` quantization scales/offsets, full ablation JSON)

## 1. Leak-Free Corpus Composition (`2,467,040` pure German compact chars)

| Source | Volume | Notes |
|---|---:|---|
| **`ww1ciphers.com` clean German military telegrams** (`wwi_de_telegrams_clean.txt`) | `181` unique msgs / **`25,847`** compact chars (`30,348` spaced) | Extracted from `120` freshly fetched pages + `261` local cached pages; stopped politely at `HTTP 429` (`0` Turnstile bypasses). |
| **Official 1914–1915 OHL / Wolff'sches Telegraphenbureau *Kriegs-Depeschen*** (`kriegsdepeschena01berl`) | `10,290` clean lines / **`658,114`** compact chars | Open public-domain Archive.org text; Fraktur `ſ→s` & ligatures normalized; strict OCR filter (`>=96%` valid chars, `>=2` German stopwords, zero symbol artifacts). Noisy 1916 volume purged. |
| **6 verified `Language: German` Gutenberg classics** | **`1,783,079`** compact chars | *Werther*, *Faust I*, *Die Räuber*, *Effi Briest*, *Die Wahlverwandtschaften*, *Also sprach Zarathustra*. **QA catch:** 5 mislabeled EN/PT Gutenberg IDs + English Clausewitz were caught by header check and purged before build. |

- **Blend weights:** `35%` real encrypted `ww1ciphers.com` telegrams + `40%` official OHL *Kriegs-Depeschen* (**`75%` WWI German military**) + `25%` verified German Gutenberg classics + **`1.5%` uniform Morse/copy-error noise smoothing** (`noise_eps = 0.015`, floor `1e-7`, `log10(P)` little-endian `f32`).
- **Zero-leakage holdout verification:** Excluded `11` fetch slugs + `84` extract-stage files covering ALL positive controls & live test targets (`KEY_DEC21` / `ko-v-ura-2237`, `go-v-ura-0522`, `go-v-cf-0521`, `go-v-ko-0305`, `st-v-gh-2237`, `ALACHI 266`, `ALACHI 114`, `nara-rg242-t136-r98-0398`, `13 March 1918 ADFGX`, `29 March 1918 ADFGX`, `SHD 1K686 Dec 19–21 1914`, `SHD 1K686 GH-DH`). Verified **`0` hits** across all decoded 30-char substring probes (`14/14` true `KEY_DEC21` + `alachi_266` probes passed!).

## 2. Binary LM Deliverables (RDNA 1 LDS-ready `int8` + CPU Stage-2 `f32`)

- **`wwi_de_xsp` (`X` word-divider convention):** `wwi_de_xsp_bg_f32.bin` (`2,704 B`), `wwi_de_xsp_tg_f32.bin` (`70,304 B`), `wwi_de_xsp_tg_i8.bin` (`17,576 B`, `rmse=0.00306`), `wwi_de_xsp_qg_f32.bin` (`1,827,904 B`).
- **`wwi_de_nosp` (no-space WWI military German for `ALACHI`/`ADFGX`/`ADFGVX`):** `wwi_de_nosp_bg_f32.bin` (`2,704 B`), `wwi_de_nosp_tg_f32.bin` (`70,304 B`), `wwi_de_nosp_tg_i8.bin` (`17,576 B`, `rmse=0.00321`), `wwi_de_nosp_qg_f32.bin` (`1,827,904 B`).
- **Dequantization formula (exact `scale` & `offset` in `HUNT20A_MANIFEST.json`):** `f32_hat = int8(q) * scale + offset` (signed `i8` `[-128, 127]`). Fits 100% inside RDNA 1's `64 KB`/CU LDS (`17,576 B = 4,394 u32`).

## 3. Held-Out Ablation vs. Hunt 19A Book-German LM (`2,000` random key perms, `seed=20261220`)

| Control (Held-out) | Family | `old_book_tg` `z` | `new_wwi_tg_f32` `z` | `new_wwi_tg_i8` `z` | TG `z` Gain | `old_book_qg` `z` | `new_wwi_qg_f32` `z` | QG `z` Gain | QG `Δ log10/ch` Gain |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `KEY_DEC21` (`k=18, n=3`) | `xsp` | `+14.13` | **`+16.23`** | **`+16.24`** | **`+2.10 σ`** | `+22.84` | **`+23.28`** | **`+0.44 σ`** | **`+0.1514`** |
| `KEY_DEC21` (`k=18, n=3`) | `nosp` | `+9.45` | **`+11.42`** | **`+11.43`** | **`+1.97 σ`** | `+14.87` | **`+16.15`** | **`+1.28 σ`** | **`+0.1254`** |
| `ALACHI 266` (`k=22, n=0`) | `nosp` | `+13.30` | **`+15.67`** | **`+15.67`** | **`+2.37 σ`** | `+19.49` | **`+21.11`** | **`+1.62 σ`** | **`+0.1349`** |

*(Note: `tg_i8` matches `tg_f32` within `<= 0.01 σ` across all three evaluations. Noise smoothing lowered absolute `tg` Δ log10/ch slightly while cutting random-key std sharply, lifting `z`-score by `+1.97` to `+2.37 σ`!)*

## 4. Historical Keyword / Passphrase Dictionaries (Normalized `A–Z`, Deduplicated)

- **`wwi_keywords_de.txt`:** **`444,758`** unique normalized pure German phrases (len `13..25`, `8,359,438 B`) — `151,888` WWI Prussian/Austrian military, geographic, battle & commander compounds + `292,870` verified German Gutenberg & *Kriegs-Depeschen* 1–3 word phrases. *(Organically contains `EISERNESKREUZ` — not hand-injected.)*
- **`wwi_keywords_fr.txt`:** **`234,821`** unique normalized pure French phrases (len `14..24`, `4,380,428 B`) — `33,699` WWI French military/geographic compounds + `201,122` Gutenberg French phrases (*Candide*, *Les Misérables*, *Germinal*, *Les Trois Mousquetaires*).
