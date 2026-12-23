# Catalogue #11928 — 'Katya' (N. E. Bauman) to M. M. Meerson, February 1902 (Three Undeciphered Number Groups)

**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken, mathematically underdetermined without the external *Iskra* book/key; high-res transcription, OCR corrections, and negative-result sweep record)  
**License:** MIT License (see `LICENSE`)  
**Source:** *Nikolai Ernestovich Bauman* (collection, 1937), pp. 55–56, police survey quoting a chemical-ink letter received in Moscow on **5 February 1902 (new style)** from Munich (`https://archive.org/details/nikolajernestovichbauman86/page/56/mode/1up`).  
**Sender / Addressee:** Signed **«Катя»** (attributed by police handwriting comparison to N. E. Bauman, alias «Грач»); addressed to **Mikhail Markov Meerson**, bank clerk, Moscow.

## 1. Summary & Verified High-Res Transcription (p. 56, leaf 0063)

All three number groups quoted on printed **p. 56** carry the police annotation **`(шифр не разобран)`** ("cipher not deciphered"). Direct inspection of the high-resolution `1600×2521` page scan (`p56_leaf0063.jpg`) corrects OCR artifacts from the Internet Archive `djvu` layer and confirms exact punctuation.

| Group | Printed Literal (Verified on Scan) | Tokens | Len | Range | Pattern | Context / Expected Case |
|---|---|---|---:|---:|---|---|
| `G1` | `9.5.5.5.2.53.1.15.5.` | `9 5 5 5 2 53 1 15 5` | 9 | `1..53` | `ABBBCDEFB` | `...как вы это уже знаете, вероятно, от ...` (genitive) |
| `G2` | `4.17.45.41.48.1` | `4 17 45 41 48 1` | 6 | `1..48` | `ABCDEF` | `Познакомились ли с ...` (instrumental) |
| `G3` | `15.4.6.3.16.6.4.18.15.1.4.13.14.6` | `15 4 6 3 16 6 4 18 15 1 4 13 14 6` | 14 | `1..18` | `ABCDECBFAGBHIC` | `Обсудите его сейчас же с ...` (instrumental) |

### Key OCR Corrections Confirmed on Scans (`p55_leaf0062.jpg`, `p56_leaf0063.jpg`)

1. **`G1` colon fix:** The `djvu` OCR output printed `9.5.5.5:2.53.1.15.5.`; the `1600×2521` original scan clearly prints a period **`.`** (`9.5.5.5.2.53.1.15.5.`).
2. **Closing sentence on p. 56:** OCR dropped letters before `о ли книги`; the scan prints **`Получены ли книги. Привет от друзей».`**
3. **Inline German phrase on p. 56:** Printed in Latin type as **`ein Brief`** (`пишу ему ein Brief`).

## 2. Structural & Statistical Evidence

- **Totals:** `3` groups, `29` integer tokens, `17` unique values spanning **`1..53`**, `IC_all_29 = 0.0517`, `IC_g3_14 = 0.0769`.
- **Cross-group overlaps:** `G1 ∩ G2 = {1}`, `G1 ∩ G3 = {1, 15}`, `G2 ∩ G3 = {1, 4}`.
- **Why simple 1-to-1 Cyrillic substitution is ruled out:**
  1. **`4` tokens exceed every Russian alphabet size (`31–35`):** `41`, `45`, `48` (`G2`) and `53` (`G1`).
  2. **Triple run `5.5.5` in `G1`:** No Russian word or name contains three identical consecutive letters (this persists even under the missing-dot alternate split `[9,5,5,5,2,5,3,1,15,5]`).
  3. **Extreme group-range clustering:** `G1` spans `1..53` (`5` appears 4×), `G2` puts three consecutive tokens in the `40`s (`45, 41, 48`; alt missing-dot split `[4,17,4,5,4,1,4,8,1]` places `4` at positions `0,2,4,6`), while `G3` lies entirely within `1..18`. This is consistent with a missing shared *Iskra* book/poem/key-position cipher (or chemical-ink copy distortion) rather than a standalone monoalphabetic substitution.

## 3. Documented Negative-Result Sweeps

| Sweep | Tested | Hits | Outcome |
|---|---:|---:|---|
| Caesar forward shifts (`ru32`) on `G3` | 32 | 0 (`>=6.0`) | 0 plausible Russian instrumental strings |
| Caesar reversed/Atbash shifts (`ru32`) on `G3` | 32 | 0 (`>=6.0`) | 0 plausible Russian instrumental strings |
| Affine `(a*x+b) mod N` on `G3` (`ru31, ru32, ru33, ru35`) | 2,942 | 0 (`>=6.0`) | 0 plausible Russian strings across all 4 Cyrillic sizes |
| Progressive linear shift `(x + k*i + b) mod 32` (`k ∈ {-3,-2,-1,1,2,3}`) | 192 | 0 | 0 strings with vowel ratio `0.32–0.55` + instrumental ending |
| Cumulative sum & first difference (`mod 32`, `ru32`) on `G3` | 2 | 0 | `пущьмтцичшьйчэ` / `хвэнцюоэтгйбш` (non-Russian gibberish) |

No key or plaintext is disclosed elsewhere in *Nikolai Ernestovich Bauman* (1937); all 3 occurrences of `разобран` in the book correspond exclusively to these three groups on p. 56.

## 4. Reproduction & Source File Digests

Run `python -B replay_cat11928.py` (read-only by default; pass `--write` to regenerate JSON/TSVs) and `python -B verify_cat11928.py`. Raw page scans are not bundled.

| Local Source File | Bytes | SHA-256 |
|---|---:|---|
| `p55_leaf0062.jpg` | 999603 | `e1d6bd0b27f3ccbdf64a4a235e47a7f67e1db782ac4871d3b56cf55be9e5a2cf` |
| `p56_leaf0063.jpg` | 954204 | `21063ff48660623c42baa2848c2fbf8d0d21488563c74fa9606e486b7d326893` |
| `p57_leaf0064.jpg` | 991529 | `1b6f05c09ea86b2648fbd2ce01d278df43bc3ce5aff6d812ca77f7c3395d1454` |
