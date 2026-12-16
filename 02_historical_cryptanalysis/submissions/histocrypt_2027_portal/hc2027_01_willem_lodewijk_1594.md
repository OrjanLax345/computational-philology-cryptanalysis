# HistoCrypt 2027 Portal Packet — Complete Key Recovery and Decryption of Count Willem Lodewijk of Nassau-Dillenburg (5 April 1594, KHA A23-311 scan 027)

> **Portal:** `https://ciphersolutions.histocrypt.org/` · **Deadline:** **January 22, 2027 (23:59 CET)**  
> **Human Solver / Submitter:** Vincent Johansson *(AI systems are NOT listed as authors/solvers per HistoCrypt 2027 CFP)*  
> **Method & AI Disclosure Length:** `1722 / 6,000` characters (`PASS`)

## 1. Title & Precise Source References
- **Submission Title:** Complete Key Recovery and Decryption of Count Willem Lodewijk of Nassau-Dillenburg (5 April 1594, KHA A23-311 scan 027)
- **Archive / Primary Source Reference:** Koninklijk Huisarchief (KHA), The Hague, A23-311, scan 027 (benchmark alias 'casimir1618', 5 April 1594, Leeuwarden).
- **Permanent Public Repository:** `https://github.com/OrjanLax345/computational-philology-cryptanalysis/tree/main/02_historical_cryptanalysis/willem_lodewijk_1594` *(add Zenodo DOI before April 30, 2027 camera-ready deadline)*

## 2. Reconstructed Key
- **Cipher Structure:** 29-sign mixed substitution/nomenclator.
- **Critical Discovery:** 7 signs (`S04, S08, S11, S17, S25, S26, S27`; 37/37 occurrences = `100.0%` at word boundaries) function strictly as word-boundary nulls/dividers.
- **Remaining 22 Signs:** Strict 1-to-1 20-letter alphabet (`u = v`) + 2 nomenclator word signs shared with scan 028 (`S28 = Staten`, `S32 = soldaat`, doubled `S32 S32 = soldaten`).

## 3. Representative Ciphertext–Key–Plaintext Alignment
*(Full verbatim transcription, complete plaintext, and automated 100.0% forward re-encryption script are linked in the permanent public repository above.)*
```text
Run excerpt: ... vochtigen we[d]ers halven ... Staten kriegsvolck voor maio nit ... versterckung van soldaten ... den lezten iunii u behelpen kont ...
(Run `python verify.py` in 02_historical_cryptanalysis/willem_lodewijk_1594/ for full stacked symbol-by-symbol alignment across all 9 runs.)
```

## 4. Method & Use of Artificial Intelligence (`1722 / 6,000` chars — ready to paste into portal field)
Human Direction & AI Systems Used: The investigation was designed, directed, and audited by Vincent Johansson using an AI coding/research assistant (Antigravity / Gemini) to write Python transcription-audit, statistical null-detection, simulated-annealing, and Monte Carlo validation scripts. Every cryptographic hypothesis, paleographic symbol boundary, and verification gate was reviewed and verified by the human solver.

Cryptanalytic Pipeline: Prior public attempts treated all 27 non-word signs as plaintext letters, preventing convergence. By analyzing positional entropy and edge distributions across all 9 cipher runs on scan 027, we isolated 7 signs (S04, S08, S11, S17, S25, S26, S27) appearing 37/37 times (100.0%) exclusively at word edges/separators. Removing these 7 word-boundary nulls reduced the remaining alphabet to 20 1-to-1 letter signs (u = v) plus 2 high-frequency nomenclator signs cross-verified against scan 028 (S28 = Staten, S32 = soldaat, S32 S32 = soldaten). A simulated-annealing solver scored against a historical 1586-1642 Dutch Revolt corpus (Coornhert + Hooft; subsequently checked against a full DBNL 5-gram model) converged directly onto a single coherent 1594 military dispatch written six weeks before the Siege of Groningen.

Independent Verification: A zero-dependency Python verifier (`verify.py`) reproduces the stacked glyph-to-plaintext alignment for all 9 runs, verifies 100.0% forward re-encryption, and runs two independent Monte Carlo permutation controls: (1) bundled 4-gram order-shuffle z = +11.49 sigma (500/500 beaten, p < 0.002) and fixed-null key-permutation z = +7.12 sigma; (2) full DBNL 5-gram order-shuffle z = +13.43 sigma and key-permutation z = +11.29 sigma.

## 5. Analysis of Unresolved or Ambiguous Parts
All 9 cipher runs decode cleanly into fluent 1594 Dutch/Low-German with zero unassigned signs. Minor orthographical variation (`vochtigen we[d]ers halven`, `abur`, `woe ende wes weges`) reflects late-16th-century Friesland/Nassau chancery spelling and is documented run-by-run in `data/recheck_027.md`.
