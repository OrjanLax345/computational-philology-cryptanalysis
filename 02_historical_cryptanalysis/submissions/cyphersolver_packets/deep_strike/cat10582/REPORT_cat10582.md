# Cryptanalytic & Paleographic Audit: Catalogue #10582 & #10583 (*Le Supplément*, Ka / Loupchic, February 1906)

- **Verdict**: `UNSOLVED_STRUCTURAL_ANALYSIS` (both notices remain open; **no verified key break claimed**)
- **Sources**:
  - **Catalogue #10582**: *Le Supplément* (catalogued under *La Lanterne* on BnF Gallica), 1 February 1906, p. 6, col. 2, *Petite correspondance* (`ark:/12148/bpt6k7526033d`, native raster 1024×1335 px).
  - **Catalogue #10583**: *Le Supplément* (*La Lanterne* on Gallica), 10 February 1906, p. 6, col. 4, *Petite correspondance* (`ark:/12148/bpt6k75260372`, native raster 1024×1333 px).
- **Prior-art & Openness Sweep**: Both #10582 and #10583 are open in `catalogue.json` (`outcome: null`, vetted 2026-12-13), have no existing target directory, and have zero open or closed GitHub issues on `dbourdeau/cyphersolver`. Full page 5–6 scans of both issues confirm no other coded *Petite correspondance* notices or Ka/Loupchic references appear in either issue.

---

## 1. Bare-Ink Facsimile Transcription & Gallica OCR Errata

Every numeric run and surrounding clear French word in both notices was rendered at 800 DPI and inspected at 14× native-pixel magnification side by side against unambiguous reference digits and letters in the same column.

### Verified Primary Bare-Ink Transcriptions

**#10582 (1906-02-01, p. 6, col. 2 — 51 numeric tokens in 2 runs):**
> Ka. Ecris mon prénom, nom, nom de rue, et numérote les lettres. Tu pourras lire. Suis revenu voyage, **15, 9, 17, 2, 22, 15, 8, 21.** Espérais au retour, suivant lettre. Temps si, si long ! **10, 24, 10, 26, 14, 8, 18, 25, 11, 27, 12, 3, 21, 26, 24, 22, 21, 15, 20, 15, 9, 13, 26, 14, 3, 12, 9, 5, 8, 9, 6, 23, 14, 12, 4, 15, 30, 27, 13, 26, 25, 11, 3,** pense sortir bientôt. Loupchic.

**#10583 (1906-02-10, p. 6, col. 4 — 40 numeric tokens + 1 literal clear `m` in 6 runs):**
> Ka. Merci. **22, 21, 29, 12, 4, 5** plus. Vrai bonheur **11, 14, 17, 20, 12, 14.** Si cas nécessaire **23, 18, 20, 23, 21, 20, 12** mad. **21, 22, 12, 20, 23, 7, 3, 8, 3, 8,** un dimanche. Ton **15, 7, 29, 11, 9, 13, 8,** âne ! Trop joli rêve pour appar. **11, 27, 20 m, 21.**

### Confirmed Gallica OCR Errata

| Cat | Location (p. 6) | Pixel Box | Gallica OCR | Verified Bare Ink | Impact |
|---|---|---|---|---|---|
| #10582 | Line 7, token 5 (Run 2 idx 30) | `(250, 1055, 261, 1063)` | `1,` | **`6,`** | Curved top hook + closed lower loop; **eliminates index `1` completely** from both notices. |
| #10582 | Line 7, token 1 (Run 2 idx 26) | `(208, 1055, 219, 1063)` | `9.` | **`9,`** | Descending comma matching L7 pos 4 `9,`; Run 2 is one continuous 43-token run. |
| #10583 | Line 4 start & Line 5 start | `(519, 864, 540, 879)` | `...7,3,8, undimanche... &ne 3,8,1Tropjolirêve` | **`...7, 3, 8, / 3, 8, un dimanche. ... / âne ! Trop joli rêve`** | Restores the repeated-bigram ending **`3, 8, 3, 8,`** to Run 4 (10 tokens total) and confirms **`âne !`** (narrow 2-stem `n` matching `un` directly above, vs. wide 3-stem `m` in `dimanche`). |
| #10583 | Line 1 right edge | `(644, 846, 675, 855)` | `Vraibonheur.` | **`Vrai bonheur`** (no period) | Links `Vrai bonheur` directly into Run 2 (`11, 14, 17, 20, 12, 14.`). |

### Confirmed Landmarks & Residual Ink Ambiguities

- **Confirmed genuine bare-ink landmarks**:
  - `#10582` L7 pos 11 `(322, 1055)`: genuinely **`30,`** (rounded `3` matching `3,` at L5p12 and L8p4, distinct from flat-bottomed `20,` at L6p6), proving key length **`L >= 30`**.
  - `#10582` L8 `(320, 1060)`: genuinely **`Loupchic.`**.
  - `#10583` L3 `(573, 858)`: genuinely **`mad.`**.
  - `#10583` L5 `(620, 870)–(674, 879)`: genuinely **`11, 27, 20 m, 21.`** (unmistakable 3-stem lowercase **`m,`**, with no comma after `20` and a comma after `m`).
- **Residual ink ambiguities** (all variants tested in cryptanalysis):
  - `#10582` L5 pos 1 `(208, 1042)`: primary bare-ink **`10,`** (closed symmetric oval matching L5 pos 3 `10,`), OCR alt **`19,`**.
  - `#10582` L6 pos 12 `(340, 1049)`: primary **`3,`** (OCR), compatible with `{3, 2, 9}`.
  - `#10582` L6 pos 9 `(304, 1049)`: primary **`13,`**, minor alt `11,`.
  - `#10583` L1 pos 1 `(553, 846)`: primary **`22,`** (OCR), compatible with `{22, 23, 28}`.

---

## 2. Structural Analysis & Cipher Mechanism Proof

The opening instruction of #10582 (`"Ecris mon prénom, nom, nom de rue, et numérote les lettres. Tu pourras lire."`) specifies a **homophonic positional-indexing cipher** `i -> K[i]` (`1 <= i <= L`, `L >= 30`), where `K` is the sender's concatenated first name, surname, and street name. Five independent quantitative facts confirm this exact mechanism:

1. **Index span > 26**: Active indices span `2..30` (`L >= 30`), ruling out any 26-letter alphabet numbering.
2. **Literal `'m'` in clear**: The sequence `11, 27, 20 m, 21.` in #10583 embeds a literal lowercase `'m'` inside a numeric word. In a positional-indexing cipher, any letter absent from `K[1..L]` cannot be assigned a number and must be written in clear; this places a strong negative constraint (`'m' not in K`) while both `m`-excluded and `m`-allowed models were tested.
3. **Uniform coverage across key thirds**: Token counts across `1..10` (26), `11..20` (36), and `21..30` (29) are balanced across the entire 30-letter string, proving active homophonic use of repeated letters throughout `K`.
4. **Active symbol attestation**: Under the primary bare-ink reading, **26 of 30 indices** occur across the 91 numeric tokens (**23 attested >= 2×**, **3 singletons**: `{2, 6, 30}`), with **4 missing indices** `{1, 16, 19, 28}` (or `{1, 16, 28}` if L5p1 = `19`). Seventeen indices are shared between #10582 and #10583.
5. **Anti-repeat homophonic flatness**:
   - Combined **IoC = `0.0391`** (`#10582`: `0.0345`, `#10583`: `0.0462`), Shannon entropy **`H = 4.488 bits`**, closely matching uniform homophonic indexing (`IoC = 0.0455, H = 4.415`) and far below monoalphabetic French (`IoC = 0.0765`).
   - **Adjacent immediate repeats (`lag = 1`) = `0 / 82 (0.0%)`** (splitting `10583.R6` at literal `'m'` so `(20, 21)` across `'m'` is not treated as adjacent), whereas French double letters occur in ~4.5% of adjacent pairs (~3.7 expected), showing deliberate selection of distinct homophones for consecutive identical letters.

### Interlocking Structural Patterns

- `#10582.R1` (8): `15, 9, 17, 2, 22, 15, 8, 21` (`pos 0 == pos 5`)
- `#10583.R2` (6): `11, 14, 17, 20, 12, 14` (`pos 1 == pos 5`)
- `#10583.R3` (7): `23, 18, 20, 23, 21, 20, 12` (`A B C A D C E`) immediately before `mad.`
- `#10583.R4` (10): `21, 22, 12, 20, 23, 7, 3, 8, 3, 8` (`D F E C A G H I H I`) immediately after `mad.` and before `un dimanche.` — sharing 4 of its first 5 symbols `{21, 12, 20, 23}` with `R3` and ending in repeated bigram `3, 8, 3, 8`.
- `#10583.R6` (5): `11, 27, 20, m, 21` (`J K C m D`) sharing `11`, `20`, `21` with `R1`–`R5`.

---

## 3. Cryptanalytic Deep-Strike & Anti-Overfitting Validation

We constructed a 3,253,039-letter pure 19th/early-20th-century French corpus (Flaubert, Zola, Hugo, Dumas + the 1906 *Le Supplément* issues), a 307,712-word French trie lexicon, and an official Paris street database (12,289 street strings), and executed five attack families plus rigorous null and synthetic-calibration controls (keeping every SA objective scale explicitly separated below):

| Attack / Control | Objective Scale & Configuration | Key Quantitative Metric | Outcome |
|---|---|---|---|
| Non-homophonic shifts | 52 distinct mod-26 shifts (26 fwd + 26 rev) | Best 4-gram `-6.797` vs. French `-3.943` | Eliminated |
| Attack A (Short-run cribs) | Interlocking dictionary/phrase search (`R1`–`R6`) | No unique consistent assignment | No lock |
| Attack D (Paris streets on `K` tail) | 25,510 alignments of 12,289 Paris street strings on `K[10..35]` | Top partial avg `-7.59`; no coherent full decode | No lock |
| **Synthetic Calibration (Single Key, 91 tok)** | `w_vit=1.5` scale (`f4 + 1.5*vit - 2.0*chi2`); C++20/OpenMP SA on 6 clean & telegraphic+2-slip 30-char French keys (`IoC = 0.04–0.06`) | **91.2%–98.9% exact token recovery** (`SA = -929.60` to `-971.28`) | **Solver validated** |
| **Synthetic Control (Two Different Keys)** | `w_vit=1.5` scale; `#10582` (Key A) + `#10583` (Key B) solved jointly as 1 key | **`SA = -1063.64`** | **Matches real plateau** |
| Attack B/C (Real `#10582 + #10583`, production grid) | `w_vit=1.5` scale; 2,000–2,500 restarts × 50k–60k steps across `forbid_m ∈ {0,1}`, `lam_key ∈ [0, 2.0]`, all 4 bare-ink ambiguity variants, proper-name Viterbi exemption | Best `lam=0`: **`-1035.15`** (64–105 pts worse than single-key synthetic); joint-key `lam=0.5`: **`-1191.03`**; **0 coherent plaintexts, 0 coherent `K[1..30]`** | **No valid break** |
| Shuffled-null & reversed-plaintext control | `w_vit=0.5 + 0.15*f3` scale (`f4 + 0.15*f3 + 0.5*vit - 2.0*chi2`) | Forward = **`-856.18`** vs. 10 shuffled-ciphertext nulls `-889.68 ± 16.30` (**`z = +2.05`**); reversed plaintext = **`-856.51`** (`-0.33` pts worse than forward) | No coherent signal; rev eliminated |
| Inter-notice shift sweep | `w_vit=1.5` scale; `#10583` shifted by `delta ∈ [-6, +6]` relative to `#10582` | Best **`-998.21`** at `delta = -6` (adds +4 free parameters: `act = 30` vs. `26` at `delta = 0`'s `-1046.49`), still pseudo-French gibberish | Eliminated |
| Isolated single-notice SA | `w_vit=1.0 + 0.15*f3` scale; `#10582` alone (51 tok, 24 syms); `#10583` alone (41 tok, 19 syms) | `#10582`: `z = +1.31` vs. null; `#10583`: `z = -0.67` vs. null | Strictly below unicity |
| Cross-notice out-of-sample check | `w_vit=1.5` scale; Train `#10582 -> Test #10583` & vice versa (10,000-perm null) | `82->83`: `z = +1.93 (p = 0.03)`; `83->82`: `z = +1.17 (p = 0.12)` | Fails out-of-sample lock |
| Cross-notice frequency correlation | Pearson `r` (10k perm) & homogeneity χ² (20k perm) | `r = +0.2166 (p = 0.1214)`; `χ² = 25.73 (p = 0.4446)` | Weak / non-significant |

---

## 4. Conclusion

1. **Transcription contribution**: Four verified Gallica OCR errata — most critically `#10582` L7p5 `6,` (OCR `1,`) and `#10583` L4–L5 `3, 8, un dimanche. ... âne !` (OCR `&ne 3,8,1`) — are documented with exact pixel coordinates and reproduced by `verify_cat10582.py`.
2. **Why both notices remain unsolved**: Our synthetic ground-truth calibration proves that if `#10582` and `#10583` were standard 1906 French encrypted with a single shared 30-letter positional key (even with flat round-robin homophones, telegraphic abbreviations, a proper name, and two typesetter slips), our solver breaks them at **91%–99% accuracy** (`SA = -930` to `-971`). The real notices plateau at **`-1035`** (matching our **two-key control** at `-1064`), show weak non-significant cross-notice index correlation (`r = 0.217, p = 0.121`), fail cross-notice out-of-sample transfer (`83->82 p = 0.12`), and fall strictly below homophonic unicity when attacked individually (`z = +1.31` and `-0.67`).
3. **Path to a future break**: Breaking these notices without overfitting will require either (a) locating additional *Le Supplément* issues from Jan–Mar 1906 containing further `Ka` / `Loupchic` notices to push individual-key traffic past ~100–140 tokens, or (b) archival identification of `Loupchic`'s (and/or `Ka`'s) real name and street address.
