# Transcription & Structural Analysis of Catalogue No. 3995 (`BnF fr. 4687, fol. 89r`, 1593)

*(Contribution note — **NOT a decipherment claim**. No copyrighted BnF scan images are reproduced or embedded. All text, data, and analysis in this contribution are dedicated under the **MIT License**.)*

## Summary

Following the "Check first / Keep the transcription as a file" guidance on Catalogue No. 3995 (`BnF Français 4687, no. 41, fol. 89r`, Gallica `btv1b90075058` view `f97`), we report:

1. A full-resolution transcription of all four cipher blocks (`C1–C4`, **`N = 300`** atomic tokens, **`2`** marked `?`) and a cleartext correction after `C2`.
2. Verification that `fol. 87v` (`f96`) is Tommaso Bozio's covering letter dated *"Di Roma alli 20 di feb.o 1593"* (signed *"Tomaso Bozzi"*), mentioning Francesco Maria Tarugi (*Arcivescovo d'Avignone*) and P. Gionfrancesco Bordini (*Vescovo di Cavaiglione*), while `fol. 89v` (`f98`) is blank and `fol. 90r` advances to a separate May 1593 letter.
3. Three statistically strong structural properties of the cipher system, plus negative results ruling out `badalocchio-1593`, `nevers-1593` (`fr. 4700`), `nevers1593` key #46 (`fr. 3995 f. 87`), `gonzaga-1590` shifts, and simple 1-char-per-token homophonic substitution (`12.48B` GPU evals calibrated with class-preserving shuffle controls).

## Cleartext Frame (`fol. 89r`)

- `[C1: 7 cipher lines]`
- `di modo che se questo è vero siamo sicuri. Egli se ne stà qui poco contento, et dice non havere parlato se non` **`[C2]`**`, e presto se ne vuole andare à casa, soggiungendo che non hà potuto fare di manco` **`[C3]`** `perche hà ritrovato` **`[C4]`** `il che hà caro ch'ella sappia, et io non hò voluto mancare di scriverle.`
- Endorsement (`fol. 88v`): `Tomaso Bozio 1593 / De il p.o Maggio`.

## Transcription (`fol. 89r`, atomic tokens)

```text
C1_L1: 0 s 31 ▽ 24 30= 4 6 y G 52 4^ G 16 23 0^ 52 q ss 52 s 43 s 31 M g 1 g 2^ s 2 g A 3 s 13 B 15 □+ a 20
C1_L2: 47^2 m 12 40 4 g= ξ 6 50= 4 24 4 34 30 5* 2 4 3 2^ B 31 s ss 29 0+ 0^ L y_vec 42 14 0^ 4 g 2^ 00 s 7 B 25
C1_L3: A 65 g ρ 22^4 10 4+ 3 00^ 27 32^2 21 k? 23 30^7 s g 12 21 52 4# g G 31 R 26 s g 13 00 10 43 16 21 42
C1_L4: 2^ 15^3 30= 24 44^2 43 52# 36 19^4 2^ 27 44- s 31 R 26 s 100 17 6^ 4^ 5^5 34 g 0^ 30 24 ρ 37 4+ y s 30 6^
C1_L5: 23 36 00^ 45 q 14^2 23 39^4 15 4^ 45 ξ 20 2^ 37^3 50 6^ 15^s y 34 45 ▽ k? A 64 ss 200 ≠ 0^ 20 2^ 47= 42*
C1_L6: □ 15^4 14 16 B 32 21 41 12 2^ 20= 6^ 36 31 a^7 52 46 20 43 B 26 G 52 G 53 37^7 27* 22 2^ 20 A 3 45
C1_L7: 4^ 12 D 20 23 16 34 s 46 2^ 43 30 4# g ss 53 53 a= 12 s 43 s 31
C2:    14 24 43 B 26 30 36 00^ 28 D 17 D 34^ s g 49 24 42
C3:    s 17 B 32 32 16 23 6^7 27 s 52
C4:    L 2 1 0^ 4^s 30 4 6 4^3 32 4^ 00 15 20 B 29 12 s 50 B 30 s 6 14^2 50+ 17^2 44 2^ 23 45^7 0^ 12 23#
```

## Three Structural Findings

1. **Disjoint prefix-selected register (`G = 85.75`, `0/5,000` permutations, `p < 0.0002`):** `48/50` (`96.0%`) of capital/long-`s` tokens (`s:20, B:9, G:5, ss:4, A:4, D:3, R:2, L:2, M:1`) immediately precede a digit or `g` (only `1` adjacent pair: `s ss 29`). The `36` two-digit numbers following them (`mean = 34.8`; exclusive: `25, 26 [4×], 29 [2×], 64, 65`; heavy: `31 [6:1], 53 [2:1]`) are statistically disjoint from the `120` standalone two-digit numbers (`mean = 27.7`; `21` exclusive codes incl. `00, 12, 14, 21–24, 27, 36, 37, 42, 44, 45`). Numeric diacritics occur `67×` on standalone tokens vs only `1×` after a prefix (`D 34^`).
2. **Even-parity circumflex (`^`) and double-digit law:** All `31/31` (`100.0%`) `^`-marked numeric tokens end in an even digit (`0^:7, 2^:11, 4^:5, 6^:4, 00^:3, 34^:1`; zero on `1, 3, 5, 7, 8, 9`). Even conditioned on the plain digits' own even skew (`92E / 57O = 61.7%`), exact Fisher `p = 1.85 × 10^-6` (1-digit `^`: `27E/0O` vs `15E/7O`, `p = 1.99 × 10^-3`). All `11/11` double digits (`00:6, 22:2, 44:3`, `p = 4.88 × 10^-4`) and all `4/4` `+`-marked digits (`0+, 4+, 4+, 50+`) are also even.
3. **Single-key coherence & repeated motifs:** `60/62` (`96.8%`) of base tokens in `C2–C4` occur in `C1`. Under a 5,000-trial **class-preserving** permutation test (`CAP, ACAP, CAR, NUM, OTH` fixed in position), repeated bigrams (`32` vs `19.11 ± 3.55`, `z = +3.63`, `p = 0.0004`) and trigrams (`6` vs `0.72 ± 0.86`, `z = +6.14`, `p < 0.0002`) remain highly significant. Key motifs: `s 43 s 31` (`C1_L1` & end of `C1_L7`), `31 R 26 s` (`C1_L3` & `C1_L4`), `43 B 26` (`C1_L6` & `C2`).

## Negative Tests (Ruled Out)

- Sibling keys: `badalocchio-1593`, `nevers-1593` (`fr. 4700`), `nevers1593` key #46 (`fr. 3995 f. 87`), and shifted/reversed `gonzaga-1590` (`k=0..99`, `rev`, `99-x`).
- Simple 1-char-per-token homophonic substitution (`12.48B` GPU evals across `10` segmentations and `6` languages: `emi_24, it_26, la_24, emf_24, ems_26, eme_24`): the apparent `+0.0776` lift on `caret_distinct` against unconstrained shuffles collapses under class-preserving shuffle controls (`n = 11` real mean `-4.0462 ± 0.0252` vs `n = 5` class-preserving shuffle mean `-4.0648 ± 0.0120`, `Welch t = +2.00`, pairwise key agreement `20.1%`, no coherent Italian prose).

## Open Questions

The data point to a multi-tier prefixed nomenclator or syllabary rather than a pure 1-char homophonic cipher. Finding the second copy cited by Cassiani (2014) (`fol. 89r bis`) or additional dispatches using this prefix-register notation would likely resolve both the remaining `2` uncertain marks and the register meanings.
