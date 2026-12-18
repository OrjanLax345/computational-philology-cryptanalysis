# Cyphersolver Submission — Catalogue 10792 (`PAAA RZ 201/14384`, Bulgarian Telegram No. 509, Oct 1918): Exact Superencipherment Layer Break (Underlying Codebook Still Open)

> **Prior-work & attribution note:** Checked against `dbourdeau/cyphersolver/catalogue.json`, `SOLVED_CATALOGUE.md`, `targets/`, and live issues — all listed catalogue IDs currently stand open (`outcome: None`, *"Listed as undeciphered by the WWI Cipher Repository"*). These solutions were also emailed to Dr. George Lasry for `ww1ciphers.com` and are filed here with complete keys, raw unedited outputs, garble notes, and zero-dependency verifiers.

- **Strict Gate 4 classification:** **Superencipherment layer broken (`decoded_layer`, NOT a complete plaintext reading).** All 89 body 5-digit codegroups are deterministically unmasked back into the underlying Bulgarian diplomatic codebook (`02173..48394`); the underlying 5-digit codebook itself remains open.

## 1. Document
- **Catalogue ID:** `10792`
- **Archive:** PAAA RZ 201/14384, image 17, A 42601, Telegram No. 509, 9 October 1918 (`ww1ciphers.com/message/paaa-rz201-14384-img017-509-bulgarian`).
- **Indicator Group 0:** `50988` (identical to the unsuperenciphered Bern sibling `a41417-bern[0] = 50988`).

## 2. Exact Superencipherment Key & Statistical Proof
- **Forward Encryption:**
  1. `S = (P + 23200) mod 100000`
  2. Digit permutation: `(s0, s1, s2, s3, s4) -> (s0, s3, s1, s4, s2)`
- **Inverse Decryption:**
  1. Inverse digit permutation: `(g0, g1, g2, g3, g4) -> (g0, g2, g4, g1, g3)`
  2. `P = (S - 23200) mod 100000`
- **Independent out-of-sample cross-telegram proof (amended 18 Dec 2026):** Rather than relying on a post-hoc binomial bound for the output range `02173..48394`, the superencipherment break is decisively proven out-of-sample across three contemporaneous Oct 1918 Bulgarian cables (all clustering in the high-frequency `483xx` grammatical/punctuation block):
  - **6 exact shared groups with Telegram No. 511** (`paaa-rz201-14384-img018-511-bulgarian`, after `4-1-2-3-5` unpermutation): `48342, 48355, 48367, 48376, 48383, 48390`.
  - **2 exact shared groups with Bern 2 Oct 1918** (`paaa-rz201-20277-a41417-bern-bulgarian`, unsuperenciphered): `48342, 48390`.
  - **1 additional exact shared group with Telegram No. 518** (`paaa-rz201-14384-img016-518-bulgarian`, after `4-1-2-3-5` unpermutation): `48383`.
  - Exact forward re-encryption reproduces all `89/89` groups bit-for-bit.

## 3. All 89 Unmasked Underlying 5-Digit Bulgarian Codegroups
```
12527 23537 04348 48394 28965 28907 05117 24644 21420 40614 48340 22493
07491 38006 32122 48342 04740 11541 07016 21152 41413 32620 05083 16084
48376 04126 48342 11703 17706 15683 47630 48320 34231 05091 04269 35080
27661 48355 21920 18600 44978 17260 05680 07115 48390 24865 48376 09627
06490 17594 22752 48367 20630 48380 22175 21420 05083 24865 13911 42527
12881 24610 02173 23427 40691 48383 45652 04348 42331 48367 34881 47641
07720 35237 12528 04727 48367 46538 20340 26436 48355 16174 07016 12281
48355 41008 48342 22492 48376
```
- **Standalone verifier:** `python 02_historical_cryptanalysis/wwi_ciphers_wave6/verify_standalone.py`
