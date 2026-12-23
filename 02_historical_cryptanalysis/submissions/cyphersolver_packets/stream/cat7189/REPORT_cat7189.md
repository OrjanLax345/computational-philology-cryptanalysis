# Cat #7189 — Cipher Postcard to Miss Deane (1902-10-15)

**License:** MIT License (see `LICENSE`)  
**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken 32-character ciphertext; zero fabricated plaintext claims)  
**Analysis:** Google Gemini (via Google Antigravity)

## Provenance & Source Scans

- **Catalogue / Portal:** Historical Cryptology Portal `1434`, code `pc_hcp_115`
- **Card Stock:** Raphael Tuck & Sons' *"FAIR WOMEN"* Postcard Series 627, phototyped in Berlin; portrait credit `SCHLOSS N.Y.`
- **Postmark:** `LEYTONSTONE / 9.AM / OC 15 / 02 / E` (15 October 1902, King Edward VII halfpenny green stamp)
- **Address Side:** `Miss Deane, 17 Grove Road, Wanstead.` / `Local.`
- **Picture Side SHA-256 (`pc_hcp_115_pic-large.jpg`, 110,295 bytes, 1024×674):**  
  `25bc87ab0dfb9ae7d1b420dfb514eb820ee998d36b1c690732efab8756e00dcc`
- **Address Side SHA-256 (`pc_hcp_115_adr-large.jpg`, 113,879 bytes, 1024×674):**  
  `40100fca4626f8e24279117afff08a851629e86c0ebda6a94be6bf156c71587b`

## High-Resolution Visual Transcription

The picture side's left margin (rotated 90° counterclockwise and inspected at 3×–4× zoom) contains two clear lines of uppercase Roman ink letters, followed by a thoroughly obliterated horizontal line in dark brown ink and a stylized monogram (`B`, possibly `FB`, `HB`, or `TB`).

| Line | Raw Ink Groups | Concatenated | Letters |
|---|---|---|---|
| 1 | `PHS T NAA HSEHH GGTOG` | `PHSTNAAHSEHHGGTOG` | 17 |
| 2 | `AAA AFNYUA SFCEAN` | `AAAAFNYUASFCEAN` | 15 |
| **Total** | **8 visual groups** | **`PHSTNAAHSEHHGGTOGAAAAFNYUASFCEAN`** | **32** |

### Ink & Layout Notes (No Editorial Alteration)
- `G1–G3` (`PHS`, `T`, `NAA`): `T` has a crisp flat top crossbar (distinct from `I`), with slightly narrower gaps than before `HSEHH` and `GGTOG`.
- `G5` (`GGTOG`): terminal `G` reaches the right card edge, with its inward crossbar still clearly legible.
- `G7` (`AFNYUA`): fifth character is a rounded `U` (distinct from sharp `V` or hooked `J`); fourth character is a clear stemmed `Y`.
- Below line 2, an entire line of writing is scratched out in heavy ink and is completely illegible.

## Statistical & Structural Findings

Full calculations are reproduced by `replay_cat7189.py`.

- **Length / Alphabet:** 32 characters, **13 distinct letters**: `A:8, H:4, G:3, N:3, S:3, E:2, F:2, T:2, C:1, O:1, P:1, U:1, Y:1`.
- **Index of Coincidence (IC):**
  - Full 32 chars: **`0.0927`** (English ≈ `0.0667`, random uniform ≈ `0.0385`).
  - Excluding `AAAA` (indices 17–20, 28 chars): **`0.0635`**.
  - Excluding all 8 `A`s (24 chars): **`0.0652`**.
- **Mod-13 Clustering Anomaly (Highly Significant):**  
  **31 of 32 tokens** (**17/17** on Line 1 and **14/15** on Line 2) fall inside **`{A..H} ∪ {N..U}`**, i.e., `ord(c) - ord('A') ≡ 0..7 (mod 13)`. Only `Y` (`L2/G7`, position 4; `24 ≡ 11 mod 13`) falls outside.
  - Raw binomial probability for ≥31/32 tokens in 16/26 letters: **`p = 3.8 × 10⁻⁶`**.
  - Bonferroni-corrected across all 13 length-8 circular arcs mod 13: **`p = 4.9 × 10⁻⁵`**.
  - Mod-13 distribution: `0 (A/N): 11`, `1 (B/O): 1`, `2 (C/P): 2`, `3 (D/Q): 0`, `4 (E/R): 2`, `5 (F/S): 5`, `6 (G/T): 5`, `7 (H/U): 5`, `11 (L/Y): 1`, all others `0`.
  - Under identity shift (`+0 mod 26` and `+0 mod 13`), raw letter frequencies peak closer to English unigrams than any non-zero Caesar shift (yet are still not English prose).
- **Structural Exclusions:**
  - **Word-preserving monoalphabetic English:** contradicted by `AAA` (`G6`), `HSEHH` (`ABCAA`), and `GGTOG` (`AABCA`).
  - **Standard Playfair:** structurally impossible because identical-letter digraphs occur at even-odd positions (`10–11: HH`, `12–13: GG`, `18–19: AA`).
  - **Pure English transposition:** rejected by complete absence of `I, L, R, D, M` (`p = 0.000178` in 32 characters of English).

## Negative-Result Cryptanalysis Battery

### Reproduced Deterministically by `replay_cat7189.py`

Run `python -B replay_cat7189.py` to reproduce every statistic above and the deterministic sweep below (calibrated against two real 32-character English postcard phrases: `MEETMEATTHEGROVEROADATNINECLOCKX` = **`66.93`**, `DEARESTMISSDEANEHOPEYOUAREWELLXX` = **`83.01`**, range **`66.93–83.01`** log-bigram points vs. **`-8.05`** for raw CT):

1. **Monoalphabetic / Shift / Affine:** Caesar (26 shifts), Atbash+Caesar (26 shifts), Affine (312 coprime pairs × fwd/rev), progressive/Trithemius (`start=0..25, step=1..25`), differential/running-sum (`diff_fwd`, `diff_rev`, `pair_sum` + Caesar), QWERTY keyboard shift (+ Caesar), and **`59` contextual keyword-mixed alphabets** (`kw->std` × 26 shifts). **No coherent text.**
2. **Half-Alphabet Transforms:** All `1,352` half-alphabet reversal/swap/shift combinations (`A..M`, `N..Z`). **No coherent text.**
3. **Polyalphabetic:** Exhaustive `p=2` Vigenère (676 keys), deterministic `p=4` Vigenère hill-climb (15 restarts, seed `123`), `59` contextual Vigenère keywords, `17` Gronsfeld date/address keys (`+`/`-`), exhaustive `p=2` Porta (169 keys), and 1-char primer autokey (`vig_pt`, `vig_ct`, `beau_pt`, `var_pt`). **No coherent text.**
4. **Transposition:** Rail fence (`2..10`) + Caesar, and columnar transposition (`w=2..5`, all permutations). **No coherent text.**

### Additional Exploratory Sweeps (Outside `replay_cat7189.py`)

Exploratory checks run during analysis (not embedded in `replay_cat7189.py`) also returned zero coherent plaintext: boustrophedon/line-swap/interleaved/word-reversed/no-`A` Caesar & Atbash variants; word-by-word Caesar; lag-2 differential; interleaved `A/N` alphabet; alternating even/odd Caesar+Atbash (`1,352` combos); reverse keyword-mixed alphabets (`std->kw`); exhaustive `p=3` Vigenère/Beaufort, hill-climb `p=1..8` Vigenère/Beaufort & `p=1..6` Variant Beaufort, word-reset Vigenère `p=2..6`; Porta `p=1,3` exhaustive & `p=4..6` hill-climb; 2-char autokey primers, ct-autokey `L=1..15`, pt-autokey `L=1..12`, running-key metadata phrases; columnar `w=6` (720 perms), `4×8`/`8×4` routes (+ Caesar), decimation/skip; FR/DE/LA/ES Caesar & Atbash; and simulated-annealing monoalphabetic substitution (full and no-`A`; overfit at 13 symbols / 32 chars).

## Conclusion & Verdict

**`TRAFFIC_CARD_ONLY`.** No standard classical cipher recovers valid plaintext from the 32 transcribed letters, and the ciphertext is too short (with an obliterated third line) to uniquely break an arbitrary long-key or private cipher without risking false-positive overfitting. The packet preserves a verified high-resolution transcription, full provenance hashes, a reproducible negative-result battery, and the striking `mod-13` clustering observation (`31/32` tokens in `{A..H} ∪ {N..U}`, `p = 3.8 × 10⁻⁶`).
