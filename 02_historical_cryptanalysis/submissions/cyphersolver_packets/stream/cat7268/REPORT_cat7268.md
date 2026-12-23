# Cat #7268 — Stenay Postcard Encoded Closing (December 1905)

**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken short ciphertext; **paleographic correction documented**)
**License:** MIT License

## Summary

Full pixel-level paleographic audit and transcription correction complete; published 'BEBEAC' (and '16 caracteres' miscount) corrected to 'BABEAC' (17 letters). Cryptogram remains unbroken and too short for an unconstrained statistical break.

## Paleographic Corrections (vs. Published Accounts)

- L2#2 reads A (pointed apex, splayed legs, middle crossbar, open bottom), identical to L1#7, L1#8, and L2#5, and distinct from flat-barred E at L1#3 and L2#4. Published sources misread 'BABEAC' as 'BEBEAC'.
- Total ciphertext length is 17 letters (11 on L1 + 6 on L2), excluding trailing initials 'A.D.'. Le Petit Vert No. 160 p. 41 erroneously states '16 caracteres' (preventing 4x4 scytale / square reasoning).
- L1#2 is V; the vertical stroke above-right is the cursive descender of 'q' in 'qu'il est' on the line above.
- L1#11 reads F (vertical stem, top bar, middle bar, open base); L1#10 L's bottom horizontal foot touches the base of F (low-resolution alt reading for L1#11: E).
- Line breaks on the card are 'JVETLTAATLF' / 'BABEAC' / 'A.D.', not the newspaper's word-split 'JVETLT AATLF BEBEAC AD'.

## Transcribed Lines

| Line | Count | Tokens | Notes |
|---|---:|---|---|
| L1 | 11 | `J V E T L T A A T L F` | Top cipher line right of 'loin.'. Cursive 'q' descender from 'qu'il est' above passes just right of V (not part of V). L1#11 reads F (vertical stem, top and middle bars, no bottom bar); L1#10 L foot abuts base of F. |
| L2 | 6 | `B A B E A C` | Second cipher line above 'A.D.'. L2#2 is unambiguously A (pointed apex, splayed legs, crossbar, open bottom), matching L1#7, L1#8, and L2#5, contradicting published reading 'BEBEAC'. |

Trailing initials below L2: `A.D. (clear periods after A and D; left-aligned below L2)`

## Glyph Inventory & Statistics

- **Total cipher letters:** `17` (11 + 6)
- **Distinct letters (strict):** `9` (`A, B, C, E, F, J, L, T, V`)
- **Index of Coincidence (strict `BABEAC`):** `0.0882` (published `BEBEAC`: `0.0809`)
- **Repeat pattern (strict):** `ABCDEDFFDEGHFHCFI` (published `BEBEAC`: `ABCDEDFFDEGHCHCFI`)
- **Low-alphabet concentration (`A–F`):** `10/17` overall; `6/6` on L2 (`BABEAC`)
- **Missing high-frequency French letters:** `I, N, O, R, S, U` (rules out pure transposition)

| Glyph | Value | Count | Pct | Category | Note |
|---|---|---:|---:|---|---|
| `A` | [undeciphered] | 4 | 23.53% | vowel_or_letter | Pointed apex, splayed legs, middle crossbar, open base (L1#7, L1#8, L2#2, L2#5). |
| `B` | [undeciphered] | 2 | 11.76% | letter | Closed two-loop uppercase B (L2#1, L2#3). |
| `C` | [undeciphered] | 1 | 5.88% | letter | Open right-facing curved C (L2#6). |
| `E` | [undeciphered] | 2 | 11.76% | vowel_or_letter | Flat top, middle, and bottom horizontal bars (L1#3, L2#4). |
| `F` | [undeciphered] | 1 | 5.88% | letter | Vertical left stem, top and middle bars, open lower-right (L1#11; alt low-res reading: E). |
| `J` | [undeciphered] | 1 | 5.88% | letter | Downward stem with bottom-left hook (L1#1). |
| `L` | [undeciphered] | 2 | 11.76% | letter | Vertical stem with bottom horizontal bar (L1#5 short foot, L1#10 wider foot abutting F). |
| `T` | [undeciphered] | 3 | 17.65% | letter | Flat top bar with central vertical stem (L1#4, L1#6, L1#9). |
| `V` | [undeciphered] | 1 | 5.88% | letter | Two converging diagonal strokes meeting at bottom point (L1#2; 'q' descender above-right is separate). |

## Negative-Result Cryptanalysis

- **Caesar (all 26 shifts, both readings):** `0` hits
- **Affine (`312` coprime pairs):** `0` multi-word hits
- **Atbash:** `QEVGOGZZGOUYZYVZX` (strict) / `QEVGOGZZGOUYVYVZX` (published)
- **Periodic keystreams (p=1..8) for 12 French holiday cribs:** `0` hits
- **Exact monoalphabetic crib pattern matches:** `0` hits

Additional negative sweeps executed during analysis:

- Reduced alphabets (22-25 letters, I=J / U=V / drop K,W,J) + AZERTY/QWERTY shifts
- Progressive linear shifts (c - a*i - b mod 26, all 676 pairs) and math sequences (Fibonacci, squares, triangular, primes)
- Autokey-1 (all 26 seeds, plain and cipher)
- Exhaustive period-2 Vigenere/Beaufort (676 keys each) and filtered exhaustive period-3 Vigenere/Beaufort/Variant Beaufort
- Exhaustive period-4 Gronsfeld (10,000 keys) plus all 366 DDMM/MMDD dates and years 1850-1910
- Beam-searched period-5 Vigenere/Beaufort and French dictionary key sweeps (Vigenere/Beaufort/Variant Beaufort/Autokey/Porta)
- Bifid (standard and keyed 5x5 squares, periods 0/3-10, I=J and J=I conventions, forward and reversed)
- Rail fence (2-6 rails) + Caesar, keyed alphabets (K1/K2), and running-key from the postcard's French plaintext

Note on period-5 IoC: average per-column IoC on L1+L2 is `0.2000` (columns `JTFA`, `VABC`, `EAA`, `TTB`, `LLE`), yielding 3 matching pairs out of 21 total intra-column pairs versus `1.85` expected from the overall IoC `0.0882` (statistically consistent with chance on `N=17`). Exhaustive beam-search on period-5 Vigenere/Beaufort produced no readable French plaintext.

## Archive Provenance (No Raw Scans Embedded)

| File | Side / Context | Size | Bytes | SHA-256 |
|---|---|---|---:|---|
| `photo_1703520688.jpg` | picture (L'Est Republicain FB1200 crop) | 1200x630 | 112728 | `4c353ea694ea580c1c36195b75bea0ed23c7279a524259334c65cb380efa5fa1` |
| `PV160.pdf` | Le Petit Vert No. 160 (Dec 2024), pp. 40-41 | 52 pages | 15828871 | `344b7bdd0a6d27e39123b939bd9409b78d8e4eacb81ca0dfcddf141efad0cc06` |
| `pv160_p40_img1_1000x500.png` | embedded uncropped postcard extracted from PV160.pdf p. 40 | 1000x500 | 843436 | `9a1a797d80a294200392d193a00c3c5d334003973a5775947eb9f8ec60fdba76` |

## Open Lead

L'Est Republicain (26 Dec 2023) mentions a **second** postcard to M. et Mme Lemaire carrying the same closing. High-resolution imaging of that second card (and any other Lemaire family correspondence) should verify whether L1#11 is unambiguously `F` or `E` and whether L2#2 is consistently `A` across both cards.
