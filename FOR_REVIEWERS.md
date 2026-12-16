# Quickstart Guide for Reviewers & Cryptologists (HistoCrypt 2027 / Cyphersolver)

**Zero-Setup 1-Command Audit (Python 3 standard library only — no `pip install` needed):**

```bash
python verify_bundle.py
```

Running `python verify_bundle.py` independently verifies **four full gates** in under 2 seconds on Linux, macOS, or Windows:
1. **Hygiene & Link Audit:** Zero hardcoded local paths in any `.md` or `.py` file; zero broken relative links or embedded manuscript plates.
2. **61 JSON Audit Ledgers:** Validates every published token count, key size, permutation `z`-score, and pass flag across all 6 tracks.
3. **Cryptographic File Integrity (`CHECKSUMS.sha256`):** Verifies the SHA-256 digest of every file in this archive (also checkable on Unix/macOS via `sha256sum -c CHECKSUMS.sha256`).
4. **Six Standalone Zero-Dependency Forward Re-Encryption Verifiers:** Re-runs independent ciphertext-to-plaintext and plaintext-to-ciphertext checks from scratch without trusting precomputed JSON summaries.

---

## Direct Navigation Map for Submitted Cipher Solutions

| Submission / Case | Primary Archive & Date | 1-Command Standalone Verifier | Audited Manuscript Plate | Full JSON Ledger & Submission Packet |
| :--- | :--- | :--- | :--- | :--- |
| **Willem Lodewijk of Nassau** (`casimir1618` / rel. `No. 566`) | `KHA A23-311` scan 027 (`5 Apr 1594`) | `python 02_historical_cryptanalysis/willem_lodewijk_1594/verify.py` | [Interactive viewer](02_historical_cryptanalysis/willem_lodewijk_1594/index.html) | [Packet](02_historical_cryptanalysis/submissions/histocrypt_2027_portal/hc2027_01_willem_lodewijk_1594.md) · [Data](02_historical_cryptanalysis/willem_lodewijk_1594/README.md) |
| **Constantinople Secret Treaty & Nomenclators** (`ID 1771`) | `Riksarkivet R0003582` (`1739–1740`) | `python 02_historical_cryptanalysis/early_modern_wave2/verify_standalone.py` | [288_L Art. 1](02_historical_cryptanalysis/early_modern_wave2/plates/id1771_constantinople_1739_288_L_art1.jpg) · [115_R Plague](02_historical_cryptanalysis/early_modern_wave2/plates/id1771_constantinople_1739_115_R_bare.jpg) | [JSON](02_historical_cryptanalysis/early_modern_wave2/data/results_constantinople_1740.json) · [Packet](02_historical_cryptanalysis/submissions/histocrypt_2027_portal/hc2027_03_constantinople_1739_treaty_id1771.md) |
| **Gallipoli U-Boat Telegram** (`ID 3328`, *SM UB 14*) | `NARA RG 242 T1022 r1268 f0581` (`16 Jul 1915`) | `python 02_historical_cryptanalysis/wwi_ciphers_wave4/verify_standalone.py` | *(Verified directly against `ww1ciphers.com` raw HTML)* | [JSON](02_historical_cryptanalysis/wwi_ciphers_wave4/data/independent_wave4_verification.json) · [Packet](02_historical_cryptanalysis/submissions/histocrypt_2027_portal/hc2027_04_gallipoli_uboat_1915_id3328.md) |
| **Spain → Genoa Blind Break** (`ID 355` / `DECODE R10181`) | `DECODE R10181` (`1 Nov 1718`, *Non-decrypted*) | `python 02_historical_cryptanalysis/early_modern_wave1/verify_standalone.py` | [P2_top](02_historical_cryptanalysis/early_modern_wave1/plates/id355_r10181_1718_P2_top.jpg) | [JSON](02_historical_cryptanalysis/early_modern_wave1/data/results_france_spain.json) · [Packet](02_historical_cryptanalysis/submissions/histocrypt_2027_portal/hc2027_02_spain_genoa_1718_r10181.md) |
| **Polish Bar Confederation Pigpen** (`ID 4981`, Teodor Wessel) | `Łódź Teki Wessla 6537289` (`24 Mar 1771`) | `python 02_historical_cryptanalysis/early_modern_wave2/verify_standalone.py` | [L26 Art. 1](02_historical_cryptanalysis/early_modern_wave2/plates/id4981_wessel_1771_L26_art1.jpg) | [JSON](02_historical_cryptanalysis/early_modern_wave2/data/results_poland_mexico.json) · [Packet](02_historical_cryptanalysis/submissions/cyphersolver_packets/07_poland_wessel_1771_id4981.md) |
| **Confederate Gen. Richard Taylor** (`ID 681`, 9 Telegrams) | `NARA RG 109` Vols. 10, 11, 196 (`1865`) | `python 02_historical_cryptanalysis/early_modern_wave2/verify_standalone.py` | [v11 fr.46 bot](02_historical_cryptanalysis/early_modern_wave2/plates/id681_taylor_1865_v11_fr46_bot.jpg) | [JSON](02_historical_cryptanalysis/early_modern_wave2/data/results_civilwar_sforza.json) · [Packet](02_historical_cryptanalysis/submissions/cyphersolver_packets/06_confederate_taylor_1865_id681.md) |
| **Mary QoS (`4317`), Philip II (`4734`), Dörffler (`1773`), Rusdorff (`207`), Machiavelli (`2910`)** | `TNA`, `Riksarkivet`, `DECODE`, `BNCF` (`1510–1689`) | `python 02_historical_cryptanalysis/early_modern_wave1/verify_standalone.py` | [4317](02_historical_cryptanalysis/early_modern_wave1/plates/id4317_morgan_1577_p1_strip1.jpg) · [4734](02_historical_cryptanalysis/early_modern_wave1/plates/id4734_philip2_1559_doc24_b1_h1.png) · [1773](02_historical_cryptanalysis/early_modern_wave1/plates/id1773_dorffler_1689_469_L_unglossed.jpg) | [Wave 1 Report](02_historical_cryptanalysis/early_modern_wave1/early_modern_campaign_report.md) |
| **K.u.K. `24/26` Derangements & Georgia `1918` (`36/36`)** | `ww1ciphers.com` / `NARA` / `PAAA` (`1915–1918`) | Verified via `verify_bundle.py` JSON ledgers | — | [K.u.K. Packet](02_historical_cryptanalysis/submissions/histocrypt_2027_portal/hc2027_05_kuk_superencipherment_1915_1918.md) · [Georgia Packet](02_historical_cryptanalysis/submissions/histocrypt_2027_portal/hc2027_06_georgia_1918_diplomatic_telegrams.md) |
| **WWI Wave 5 (`9` brand-new + `1` upgraded `7437`): Enver Pasha (`7452`), Chkhenkeli (`7434`), 6 Ottoman Morocco (`7330–7347`), Odd Fellows (`3643`)** | `PAAA RZ 201` / `NARA RG 65` / `ww1ciphers.com` (`1914–1922`) | `python 02_historical_cryptanalysis/wwi_ciphers_wave5/verify_standalone.py` | *(Verified directly against `ww1ciphers.com` raw HTML)* | [JSON](02_historical_cryptanalysis/wwi_ciphers_wave5/data/independent_wave5_verification.json) · [Wave 5 Report](02_historical_cryptanalysis/wwi_ciphers_wave5/wwi_wave5_campaign_report.md) |
| **WWI Wave 6 (`100.0%` Live `ww1ciphers.com` Completion): Cameroon (`21306`), Ukrainian (`14384`), *Little Leather Library* CPA Book Code (`6x RG 65`), Bulgarian `509`** | `PAAA RZ 201` / `NARA RG 65` / `TNA ADM 223` (`1908–1921`) | `python 02_historical_cryptanalysis/wwi_ciphers_wave6/verify_standalone.py` | *(Verified directly against `ww1ciphers.com` raw HTML)* | [JSON](02_historical_cryptanalysis/wwi_ciphers_wave6/data/independent_wave6_verification.json) · [Wave 6 Report](02_historical_cryptanalysis/wwi_ciphers_wave6/wwi_wave6_campaign_report.md) |

---

## Methodology & Honesty Policy
- **No silent edits:** Raw unedited decryptions are always kept separate from normalized diplomatic readings; every unresolved hapax code (`[607]`) and clerical error (`33 -> 34`, `UBGOT -> UBOOT`) is preserved transparently.
- **Null-control rigor:** Every claimed plaintext is gated on deterministic forward re-encryption AND `N = 500..2,000` letter-/key-preserving permutation tests against period-appropriate language models.
- **Use of AI:** All investigations were designed, directed, and audited by **Vincent Johansson** with AI coding/research assistance (Antigravity / Google Gemini) used to author Python solvers, statistical tests, and verification scripts. AI systems are never listed as authors or solvers.
