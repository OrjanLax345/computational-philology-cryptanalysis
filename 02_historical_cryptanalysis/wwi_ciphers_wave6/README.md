# WWI Undeciphered Ciphers — Wave 6 Final Sweep (`100.0%` Live `ww1ciphers.com` Completion)

A 3-agent parallel Wave 6 campaign auditing the **final `23` untouched live intercepts** on `ww1ciphers.com/messages/undeciphered` (`0 / 23` overlap with `1,083` prior slugs across Waves 0–5), completing **`835 / 835` (`100.0%`)** of the entire live `ww1ciphers.com` undeciphered directory.

## Quick Standalone Verification
```bash
python verify_standalone.py
```

## Main Report
- **[wwi_wave6_campaign_report.md](wwi_wave6_campaign_report.md)** — Full independently verified dossier unlocking **`3` brand-new full WWI plaintexts** (**Cameroon Sept 1914 Gov. Ebermaier**, **Ukrainian Oct 1918 Doroshenko → Shulhyn**, and **FBI `r940a-0706`** raised to `100.0%`), identifying the **exact physical printed key book** behind the 1920–1921 Communist Party of America book code (**1919–1920 *Little Leather Library* back-page title catalogue**, `90/90`, `p = 1.08 × 10⁻¹¹⁶`), **`4` new superencipherment/packing/layer cracks** (Bulgarian `14384-017-509`, Admiralstab AFB `ADM 223/762 No. 4`, Persian `1755-238`, Swedish `1731-084`), **2 new Code 11 recoveries**, and **Kaiser Wilhelm II → Tsar Nicholas II (12 Jun 1908)** alphabetical *Privatchiffre* architecture.

## Contents
- `verify_standalone.py` — Zero-dependency standalone cryptographic verifier
- `scripts/` — [wave6_fetch_and_triage.py](scripts/wave6_fetch_and_triage.py), [verify_wave6.py](scripts/verify_wave6.py)
- `data/` — [independent_wave6_verification.json](data/independent_wave6_verification.json), [results_w6_trackA_fbi_naval.json](data/results_w6_trackA_fbi_naval.json), [results_w6_trackB_paaa.json](data/results_w6_trackB_paaa.json), [results_w6_trackC_soviet.json](data/results_w6_trackC_soviet.json), [wave6_corpus.json](data/wave6_corpus.json)
