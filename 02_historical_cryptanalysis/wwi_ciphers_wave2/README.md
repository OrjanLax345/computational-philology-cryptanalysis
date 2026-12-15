# WWI Undeciphered Ciphers — Wave 2 Blitz (`www.ww1ciphers.com`, `213` Untouched Intercepts)

A 4-agent parallel Wave 2 cryptanalysis campaign attacking **`213` untouched WWI military and diplomatic intercepts** from George Lasry's WWI Cipher Repository (`www.ww1ciphers.com`), verified via an independent raw-HTML `100.0%` forward re-encryption gate (`verify_wave2.py`).

## Main Report
- **[wwi_wave2_campaign_report.md](wwi_wave2_campaign_report.md)** — Full reverse-engineered specification and unlocked plaintexts for **`36 / 36` (`100%`) of the unread 1918 Democratic Republic of Georgia diplomatic telegrams**, **`2` Dec 18–19, 1914 German Army `3×15` matrix cracks**, **`7` major structural/catalog-correcting breakthroughs**, and honest wall diagnoses.

## Headline Verified Results
- **`36 / 36` Georgian Republic 1918 Diplomatic Telegrams Cracked from Zero (`5,726` Mkhedruli letters, `16/36` zero garbles, `z = +7.91σ`, `100.0%` raw-HTML verified):** Exact recovered formula $C(k) = B + ((2 \cdot k) \bmod 33)$ on the 33-letter Georgian Mkhedruli alphabet with 2-digit even key offset $B \in \{10, 12, 14, 16, 18, 20, 24\}$ inserted at digit positions `5..6` (including `4` telegrams cataloged as *"Code not identified"*).
- **`2` Dec 18–19, 1914 German Army `SHD 1K686` Station `FH` Cracks (`IDs 3273 & 3282`, unkeyed `3×15` matrix, `z = +5.79σ/+5.37σ`):** Dec 1914 precursor to Wave 1's March 1915 `4×15`/`5×15` Belfort matrix family.
- **`7` Major Structural Breakthroughs:** Vatican 1918 dual-null `{3, 5}` 4-figure codebook grammar (`z = +79.79σ`, `7942` = `.`, `677` = `Dolci`), Spanish `111 → 113` affine map + `5` recoveries, Chapultepec 1918 exact 1-month verbatim repetition cycle (`z = +9.85σ`), *SMS Von der Tann* Scarborough Raid dual Royal Navy codebooks (`p = 1.24×10⁻⁹`), East Africa 1913 `HVB` impossibility proof (`16 > 14`) + `3` cover words (`ASTRAEABET`, `ZENZABARES`, `HAFENBOTAS`), Genoa `3144` & `VB` `3150/3151` recoveries, and Dec 17, 1914 `ABC` keyword `CONSTANTINOPEL WIEN BERLIN`.

## Contents
- `scripts/` — [wave2_fetch_and_triage.py](scripts/wave2_fetch_and_triage.py), [verify_wave2.py](scripts/verify_wave2.py)
- `data/` — [independent_wave2_verification.json](data/independent_wave2_verification.json), [results_diplomatic_wave2.json](data/results_diplomatic_wave2.json), [results_ura_1914.json](data/results_ura_1914.json), [results_east_africa_vb.json](data/results_east_africa_vb.json), [results_chapultepec_vdt.json](data/results_chapultepec_vdt.json), [wave2_corpus.json](data/wave2_corpus.json)
