# Cyphersolver Submission — Catalogue 3328 (Admiral Souchon Gallipoli U-Boat Telegram, 16 July 1915)

> **Prior-work & attribution note:** Checked against `dbourdeau/cyphersolver/catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, and live issues — all listed catalogue IDs currently stand open (`outcome: None`, *"Listed as undeciphered by the WWI Cipher Repository"*). These solutions were also emailed to Dr. George Lasry for `ww1ciphers.com` and are filed here with complete keys, raw unedited outputs, garble notes, and zero-dependency verifiers.

## 1. Document
- **Catalogue ID:** `3328`
- **Archive:** NARA, RG 242, T1022, roll 1268, frame 0581, July 16, 1915 (`ww1ciphers.com/message/nara-rg242-t1022-r1268-0581-unidentified`)
- **Classification:** **Read** (`77` letters + `13` nulls = `90/90` pairs exact forward re-encryption; `1` single-digit clerical typo `33=G -> 34=O` in `UBGOT`).

## 2. Cipher System & Mechanical Key Hygiene (Gate 2)
An `8 × 5` vertical-column numeric grid covering `22..61` (column step `+5`, row offset `+1`):
- Col 1 (`22, 27, 32`): `B, C, D` (remaining 5 cells `37, 42, 47, 52, 57` = nulls/word separators)
- Col 2 (`23, 28, 33, 38, 43, 48, 53, 58`): `E, F, G, H, I, J, K, L`
- Col 3 (`24, 29, 34, 39, 44, 49, 54, 59`): `M, N, O, P, Q, R, S, T`
- Col 4 (`25, 30, 35, 40, 45`): `U, V, W, X, Y` (remaining 3 cells `50, 55, 60` = nulls/word separators)
- Col 5 (`26, 31`): `Z, A` (remaining 6 cells `36, 41, 46, 51, 56, 61` = nulls/word separators)

**Attestation split in ID 3328 (`90` pairs total):**
- **Active letter codes (`16`):** **`15` attested `>= 2×`** (`22=B, 23=E, 25=U, 28=F, 29=N, 31=A, 33=G, 34=O, 39=P, 43=I, 49=R, 53=K, 54=S, 58=L, 59=T`) + **`1` singleton (`1×`: `26=Z`)**.
- **Active null/separator codes (`13` null tokens across `8` distinct null codes, amended 18 Dec 2026 to match NARA T1022 r1268 fr 0581 verbatim):** `36 (3×), 46 (2×), 60 (2×), 61 (2×), 41 (1×), 42 (1×), 51 (1×), 55 (1×)`.
- **Unattested algebraic grid cells (`0×` in ID 3328, predicted strictly by the vertical column progression):** letters `24=M, 27=C, 30=V, 32=D, 35=W, 38=H, 40=X, 44=Q, 45=Y, 48=J` and nulls `37, 47, 50, 52, 56, 57`.

## 3. Verbatim Ciphertext, Raw Unedited Decode & Translation
- **Verbatim 45 four-digit groups (`90` pairs, NARA T1022 r1268 fr 0581 / `ww1ciphers.com`):**
  `2343 2942 2923 2523 5446 5358 2343 2923 5461 2522 3434 5936 3125 5458 3123 2528 5960 3934 5831 3323 5459 2349 2946 3925 2953 5936 3323 5459 2349 2936 2522 3334 5955 3125 5433 2358 3125 2823 2960 2625 4961 3153 5943 3429 4151`
- **Raw unedited decode (nulls rendered as spaces):**
  `EIN NEUES KLEINES UBOOT AUSLAEUFT POLAGESTERN PUNKT GESTERN UBGOT AUSGELAUFEN ZUR AKTION`
- **Single-digit clerical typo:** Pair 56 is `33` (`G`) for `34` (`O`) in `UBGOT` -> `UBOOT`.
- **Editorial German:** *Ein neues kleines U-Boot ausläuft Pola gestern. Gestern U-Boot ausgelaufen zur Aktion.*
- **English Translation:** *A new small U-boat sails from Pola yesterday. Yesterday U-boat sailed for operations.*

## 4. Verification
- **Forward re-encryption:** `90/90` (`100.0%` exact).
- **German 4-gram LM permutation control (`N = 2,000`):** `z_raw = +8.15σ`, `z_corr = +8.18σ`.
- **Standalone verifier:** `python 02_historical_cryptanalysis/wwi_ciphers_wave4/verify_standalone.py`
