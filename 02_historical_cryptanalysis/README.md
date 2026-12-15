# Track 2: Historical Cryptanalysis

Statistical cryptanalysis of 16th–20th century European and Persian diplomatic ciphers drawn from DECRYPT, the Swedish Riksarkivet, and the German Political Archive (PAAA).

## Reports & Standalone Verification Packs
- **WWI Undeciphered Ciphers 4-Agent Blitz (`ww1ciphers.com`, 1914–1918):** [`wwi_ciphers_blitz/`](wwi_ciphers_blitz/README.md) ([wwi_ciphers_campaign_report.md](wwi_ciphers_blitz/wwi_ciphers_campaign_report.md)) — **`9` genuinely undeciphered WWI messages cracked at `100.0%` raw-HTML forward re-encryption** (`8` March 1915 German Army Western Front wireless intercepts `IDs 3129, 3131, 3133–3138` recovering new keyword **`EISERNES KREUZ`** + `ID 3339` May 1917 `TNA ADM 223/781` Room-40-missed Western Union 1901 cable), `1` verified partial ADFGX alignment (`ID 3117`, `z_HMM = +4.70σ`), and `5` catalog-correcting statistical breakthroughs (Swedish & Dutch 1918 proven 4-figure codebooks at `+41.6σ`/`+41.2σ`; five Mar 29 ADFGX proven separate second key `p = 5.4×10⁻³⁰`).
- **WWI Persian Diplomatic Telegrams (`PAAA RZ 201`, 1916–1917):** [unlocked_plaintexts_report.md](unlocked_plaintexts_report.md) — 3 genuinely unread Persian telegrams cracked at `100%` token coverage (`z = 6.01–10.39σ`); solver & verification suite in [`paaa_rz201_persian/`](paaa_rz201_persian/).
- **Willem Lodewijk (1594) Standalone Audit Pack:** [`willem_lodewijk_1594/`](willem_lodewijk_1594/README.md) (includes `verify.py`, interactive `index.html`, and `data/`) + [r9586_r9588_decryption.md](r9586_r9588_decryption.md).
- **Thirty Years’ War & Early Modern Diplomatic Ciphers:**
  - [Phase 2 Deep-Dive Report](phase2_deep_dive_report.md) (`baner_1640` cracked `86.1%` + 4 mathematically diagnosed walls)
  - [Rålamb (1657) Riksarkivet Crack](ralamb1657_riksarkivet_cracked.md)
  - [Casimir (1618) Crack](casimir1618_cracked.md)
