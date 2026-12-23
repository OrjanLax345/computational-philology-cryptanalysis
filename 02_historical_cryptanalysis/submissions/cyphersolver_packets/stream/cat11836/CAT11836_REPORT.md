# Catalogue #11836 — H.W. Rumpf to Abel Tassin d'Alonne (Stockholm, 1712–1718, *Briefwisseling Heinsius*)

**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken 235-token numeric homophonic cipher corpus; pixel-verified printed transcription, catalog cross-reference correction, and calibrated overfitting proof; archive-mirror-only, no staged upstream issue).
**Licence:** MIT License (see `LICENSE`). No raw archive scans are embedded or committed.

## 1. Source Metadata, Cross-Reference Correction & Checksums

- **Catalogue ID:** 11836
- **Archive shelfmark:** Nationaal Archief, The Hague, `3.01.19` Heinsius, inv. `1969`, `1725`, and `2030`.
- **Printed edition:** *De briefwisseling van Anthonie Heinsius, 1702–1720* (Huygens ING, GS 224 & GS 244):
  - **Vol. 18, no. 142** (`p. 95`, `H.A. 1969`, 14 Nov 1716, Rumpf to Abel Tassin d'Alonne): footnote `3` reads *"Het cijferschrift is door d'Alonne niet opgelost."* (6 enciphered French blocks = `208` numeric tokens, `1`–`77`).
  - **Vol. 13, no. 219** (`p. 156`, `H.A. 1725`, 16 Mar 1712, Rumpf): 2 enciphered Swedish count names (`le comte` = `15` tokens; `le c.te` = `12` tokens; total `27` tokens).
  - **Vol. 18, no. 309 correction:** In *Briefwisseling Heinsius* vol. 18 (`p. 194`), **no. 309** is a **Saunière de l'Hermitage** letter (16 Mar 1717), not Rumpf. Rumpf's `H.A. 2030` dispatch of **2 April 1718** (referencing his `19` and `23 March 1718` dispatches, acknowledged by d'Alonne in footnote `2`) is **vol. 18, no. 743** (`pp. 447–448`), printed already deciphered in italics.
- **Source scans (SHA-256 verified against local Huygens downloads):**
  - `v18_p103.jpg` (`heinsius_18_GS244_094.jpg`, 872×1379, 209505 bytes): `5b42c95fe803feb17ea2dc9e8ccab4815e990914ca1c50290ec1b0343181e2dd`
  - `v18_p104.jpg` (`heinsius_18_GS244_095.jpg`, 864×1376, 214363 bytes): `142f7eae4cc8b902f19bb20f09903bbccc00d495139512b5cc2f348415e5fc22`
  - `v13_p164.jpg` (`heinsius_13_GS224_156.jpg`, 868×1378, 227678 bytes): `d7766a8572bc2470b1ed2c899fba7020ed19359bc6bef9906aad95d30df16b97`
  - `v18_p456.jpg` (`heinsius_18_GS244_447.jpg`, 864×1376, 184031 bytes): `ac048b004c2af4ea83223f91da55f1e497a711f17bf5aa1fd7c12f17e1dde73a`
  - `v18_p457.jpg` (`heinsius_18_GS244_448.jpg`, 872×1379, 190448 bytes): `21e5f77f7a41b968ca13849903a2ce599d9bf99ce8a8f8edfe0dccb3a54838ff`

## 2. Structural & Statistical Analysis

- **Vol. 18, no. 142 (`H.A. 1969`):** `208` tokens across `6` blocks, `64` unique codes in `1`–`77`, `IC = 0.0186` (vs random `1/77 = 0.0130`, `1/52 = 0.0192`).
- **Vol. 13, no. 219 (`H.A. 1725`):** `27` tokens across `2` blocks (`15` + `12`), `17` unique codes, `IC = 0.037`.
- **Combined corpus (`142 + 219`):** `235` tokens, `66` unique codes, `IC = 0.0183`.
- **Cross-letter key link:** `15/17` codes in `219` appear in `142`; the remaining `2` (`14`, `40`) fall directly inside `142`'s `13` missing values in `1..77` (`7, 10, 12, 14, 21, 24, 30, 40, 41, 50, 56, 62, 71`).
- **Repeated motifs:**
  - `142` bigrams >=3×: `44 37` (`4×`), `47 53` (`4×`, three occurrences inside `L142_B6` alone).
  - `142` trigrams >=2×: `76 47 53` (`2×`, spanning `L142_B5` and `L142_B6`).
  - `142` `74` (`12×`): repeats with `29, 70, 65, 42` before and `46, 45, 29, 68` after — behaves as a high-frequency plaintext element rather than an inert null.
  - `219` shared count-name motifs: `25 47` (C1 pos 4–5 & 12–13; C2 pos 3–4), `28 59 19` (C1 pos 6–8; C2 pos 7–9), `15 52` (C1 pos 14–15; C2 pos 11–12); `47 15 42` overlaps `L142_B5` (`47 15 42 19`).

## 3. Calibrated Negative-Result Sweeps

| Method | Result |
|---|---|
| Clear-text French calibration (`p. 95`, `n=195`, `fr26_quad.bin`) | **`-3.87`/quadgram** |
| Unconstrained-soft homophonic SA (`k=64`, `lam=3.0`, 60×30k) | `-3.81`/quadgram (overfits past real French without valid text) |
| Drop-`74` homophonic SA (`k=63`, `lam=3.0`, 40×25k) | `-3.76`/quadgram (overfits past real French without valid text) |
| Capped homophonic SA (`E<=6, C<=3, lam=8.0`) | `-4.27`/quadgram (non-French output) |
| `L142_B2` French crib sweeps (`5` 11-letter phrases) | `-4.53` to `-4.77`/quadgram (non-French output) |
| Modular collapse / shifts (`mod 20..26`) | noise (`-5.51` to `-5.94`/quadgram); no periodic IC spike |

Because a 64-symbol homophonic SA with soft penalties overfits `fr26_quad.bin` past genuine same-page Rumpf French (`-3.81` vs `-3.87`/quadgram), `N=208` is below reliable blind quadgram convergence for this `1..77` table. Cracking it rigorously requires either pooling additional undeciphered Rumpf letters from `3.01.19` Heinsius (or the British/Dutch diplomatic correspondence) or locating a contemporary key/nomenclator sheet.

## 4. Reproducible Verification

- `replay_cat11836.py`: read-only by default; `--write` regenerates `verified_cat11836.json`, `cat11836_codes.tsv`, and `cat11836_blocks.tsv`.
- `verify_cat11836.py`: standalone verifier confirming whitelist presence, code-count parity, IC parity, report SHA-256 parity, and read-only replay invariance.
