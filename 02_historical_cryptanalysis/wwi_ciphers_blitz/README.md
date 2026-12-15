# WWI Undeciphered Ciphers Blitz (`www.ww1ciphers.com`, 1914–1918)

A 4-agent parallel cryptanalysis campaign attacking **`60` genuinely undeciphered WWI military and diplomatic intercepts** from George Lasry's WWI Cipher Repository (`www.ww1ciphers.com`), calibrated on `13` solved WWI siblings and verified via an independent raw-HTML `100.0%` forward re-encryption gate.

## Main Report
- **[wwi_ciphers_campaign_report.md](wwi_ciphers_campaign_report.md)** — Full recovered plaintexts, newly recovered German Army keyword **`EISERNES KREUZ`** (*"Iron Cross"*), `100%` forward re-encryption proofs, `5` catalog-correcting statistical breakthroughs, and honest mathematical wall diagnoses.

## Headline Verified Results
- **`9` Full Plaintext Cracks (`100.0%` Verified Against Raw HTML):**
  - **`8` March 1915 German Army Western Front wireless intercepts (`SHD 1K686`: `IDs 3129, 3131, 3133, 3134, 3135, 3136, 3137, 3138`)** via newly recovered keyword **`EISERNES KREUZ`**, its Station PA clerical variant, and unkeyed `4×15`/`5×15` Belfort matrices.
  - **`1` May 1917 NY → Rio cable (`ID 3339`, `TNA ADM 223/781`)** missed by British Room 40 in 1917, decoded `13/13` via **Western Union Telegraphic Code (Universal Edition, 1901)**.
- **`1` Verified Partial Alignment:** **`ID 3117`** (April 5, 1918 ADFGX, `VI v DI`, `z_HMM = +4.70σ`, `388:1` LR, `74/74` observed chars).
- **`5` Catalog-Correcting Statistical Breakthroughs:** Swedish Moscow 1918 (`4116–4118`, `z = +41.63σ`) & Dutch Petrograd 1918 (`4141–4142`, `z = +41.22σ`) proven unenciphered 4-figure diplomatic codebooks; five March 29, 1918 ADFGX intercepts (`3109–3112, 3114`) proven a separate second key (`p = 5.4×10⁻³⁰`); Dec 4, 1914 `3254` proven plain Imperial Navy `SKM` weather (`p = 3.22×10⁻¹⁰`); March 4, 1915 `3097+3098` proven non-standard `ABC` (`p = 5.1×10⁻⁵`).

## Contents
- `scripts/` — [wwi_fetch_and_triage.py](scripts/wwi_fetch_and_triage.py), [verify_cracks.py](scripts/verify_cracks.py)
- `data/` — [independent_verification.json](data/independent_verification.json), [results_ubchi.json](data/results_ubchi.json), [results_abc.json](data/results_abc.json), [results_adfgx.json](data/results_adfgx.json), [results_diplomatic.json](data/results_diplomatic.json), [wwi_corpus.json](data/wwi_corpus.json)
