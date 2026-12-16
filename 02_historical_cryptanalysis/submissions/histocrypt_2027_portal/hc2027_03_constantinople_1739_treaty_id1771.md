# HistoCrypt 2027 Portal Packet — Blind Crack of the Secret 1739 Swedish-Ottoman Defensive Alliance Cipher and Two Nomenclators in Riksarkivet R0003582 (ID 1771)

> **Portal:** `https://ciphersolutions.histocrypt.org/` · **Deadline:** **January 22, 2027 (23:59 CET)**  
> **Human Solver / Submitter:** Vincent Johansson *(AI systems are NOT listed as authors/solvers per HistoCrypt 2027 CFP)*  
> **Method & AI Disclosure Length:** `1650 / 6,000` characters (`PASS`)

## 1. Title & Precise Source References
- **Submission Title:** Blind Crack of the Secret 1739 Swedish-Ottoman Defensive Alliance Cipher and Two Nomenclators in Riksarkivet R0003582 (ID 1771)
- **Archive / Primary Source Reference:** Riksarkivet (Swedish National Archives), Diplomatica Turcica, SE/RA/2119/2119.1/I/9/21 (IIIF R0003582), Envoys C. F. von Höpken & E. Carlson (Constantinople) to King Frederick I of Sweden, 1739-1740.
- **Permanent Public Repository:** `https://github.com/OrjanLax345/computational-philology-cryptanalysis/tree/main/02_historical_cryptanalysis/early_modern_wave2` *(add Zenodo DOI before April 30, 2027 camera-ready deadline)*

## 2. Reconstructed Key
- **System 1 (Blind Break, `00287–00293`):** Previously unidentified 2-digit reversed-block Latin cipher (`15..10 = A..F`, `16..20 = G..L`, `21 = X`, `30..22 = M..U/V`, `40 = Z`), unlocking Article 1 (`00288_L`, `318` letters, `z = +14.82σ`) and Ratification Clause (`00293_LR`, `678` letters, `z = +19.94σ`) of the secret 1739 Swedish–Ottoman Defensive Alliance.
- **System 2 (`Code 1`, `1000–1750`, 225 entries):** Unlocks bare open Postscript `00263–264L` (`z = +8.18σ/+14.92σ`) and bare folio `00115R` (`z = +13.70σ`, plague in Ibrahim Müteferrika's house).
- **System 3 (`Code 2`, `1000–1900`):** Unlocks bare 1740 dispatch `00470R–471L` (`z = +10.01σ/+6.12σ`).

## 3. Representative Ciphertext–Key–Plaintext Alignment
*(Full verbatim transcription, complete plaintext, and automated 100.0% forward re-encryption script are linked in the permanent public repository above.)*
```text
R0003582_00288_L opening: 15 25 23 18 13 22 20 28 24 24 11 26 22 11 29 23 11 24 ...
Decoded Latin:            A  R  T  I  C  U  L  O  S  S  E  Q  U  E  N  T  E  S  ...
-> 'Articulos sequentes concludere statuimus. ART: PRIMUS. Inter Ser: et Potent: Regem Fridericum...'
```

## 4. Method & Use of Artificial Intelligence (`1650 / 6,000` chars — ready to paste into portal field)
Human Direction & AI Systems Used: Directed and audited by Vincent Johansson using an AI assistant (Antigravity / Gemini) for Riksarkivet IIIF harvesting, manuscript cropping, Python cryptanalysis, and independent Latin/Swedish 4-gram permutation verification. Direct visual inspection of cropped manuscript plates (`id1771_constantinople_1739_288_L_art1.jpg` and `id1771_constantinople_1739_115_R_bare.jpg`) confirmed every numeral sequence.

Cryptanalytic Pipeline: Volume R0003582 mixes three distinct cipher systems. System 1 (14 unglossed pages, Enclosures 2-4 to Dispatch No. 30, Dec 1739) carried zero interlinear glosses anywhere in the volume. Frequency and bigram analysis of the 2-digit token space (10-30, 40) combined with simulated annealing against a 1.47M-character classical Latin 4-gram LM immediately revealed a structured reversed-block 22-letter Latin key (A-F reversed 15..10, G-L forward 16..20 + X=21, M-U/V reversed 30..22, Z=40), unlocking the secret Latin draft of the 1739 Swedish-Ottoman Defensive Alliance. Systems 2 (Code 1, 1000-1750, 225 entries) and 3 (Code 2, 1000-1900) were systematically reconstructed from glossed spreads, validated on held-out glossed folios, and applied to five completely bare unglossed Swedish dispatches (including the catalogued open Postscript of 23 Nov / 4 Dec 1739 and bare folio 00115R reporting plague cases in the household of Ibrahim Müteferrika).

Independent Verification: `verify_em_wave2.py` independently confirms 100.0% exact forward re-encryption across all 7 bare folios (2,042 letters) and N = 1,000 letter-preserving permutation z-scores from +6.12 sigma to +19.94 sigma.

## 5. Analysis of Unresolved or Ambiguous Parts
All 7 unlocked bare folios (2,042 letters total) pass 100.0% exact forward re-encryption. In System 3 (`00470R–471L`), 4 rare proper-noun/court nomenclator codes (`1251, 1221, 1405, 1067, 1023, 1396`) absent from the glossed calibration spreads remain transparently marked in numeric brackets.
