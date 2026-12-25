# Catalogue #12210 — Emperor Paul I to Count S. R. Vorontsov (26 November 1799)

**License:** MIT License — Copyright (c) 2026 Google Gemini (via Google Antigravity).
**Verdict:** `TRAFFIC_CARD_ONLY` (no key sheet, no contemporary decipherment found; nominated `MEDIUM` for `structural_law`).

## 1. Source & Gate 1 Prior-Work Check

- **Document:** *Arkhiv knyazya Vorontsova*, kn. 28 (Moscow, 1883), no. 29, pp. 207–208 (`https://archive.org/details/arhivknjazjavorontsovakn28pismarussk69/page/n228/mode/1up` and `n229`).
- **Framing (Russian clear text):** Opens `Графъ Семенъ Романовичъ`, closes `Пребываемъ вамъ благосклонны. Павелъ. Гатчино, 26 Ноября 1799.`
- **Gate 1 live check (`dbourdeau/cyphersolver`):** `0` hits for `12210`.
- **Volume & sibling check:** Neighboring letters visually inspected — no. 28 enclosure (`pp. 205–206`, French clear, 21 July 1799), no. 30 (`p. 209`, Russian clear, Viomenil; note typographical footer `кн. 30`), no. 31 (`p. 210`, Russian clear, 5 Feb 1800), no. 32 (`p. 211`, Russian clear, 19 Feb 1800). None contains a key or decipherment for no. 29. Full-volume OCR (`591,019` chars) yields only `1` unrelated `1774` mention of `шифры`. Archive.org search across 42 *Arkhiv knyazya Vorontsova* volumes for `7260+8627`, `QTV+FQE`, `DZL+RN`, and `1799+шифр+Воронцов` returned `0` hits.
- **Sibling catalogue comparison:** `targets/morkov1803` (Catalogue `#12211`, 1803, Morkov to Vorontsov, *Arkhiv Vorontsova* kn. 20, pp. 176–180) uses a different 4-digit French code over probable sympathetic ink and provides no usable key for this mixed letter/number code.

### Archived Primary Scans (Local Verification Digests)

| File | Bytes | SHA-256 | Description |
|---|---:|---|---|
| `arhivknjazjavorontsovakn28pismarussk69_leaf_0228.jpg` | 331235 | `5e11043332d2e77a6d08598bc1928d11412f73702b07ad8b0286b713526cf25c` | p. 207 (IA leaf n228): no. 29 opening and lines 1–25 |
| `arhivknjazjavorontsovakn28pismarussk69_leaf_0229.jpg` | 265088 | `6a287b269dac7ac3feb7eef26ae327a789c2daca1bb6de2a723cfdd1142954b9` | p. 208 (IA leaf n229): no. 29 lines 1–17, close, date Gatchina 26 Nov 1799 |
| `arhivknjazjavorontsovakn28pismarussk69_leaf_0226.jpg` | 294223 | `1295c844c101d178bf833e2ee81e3b06dcc5fcd979e26c5dbf78d8db59112ef2` | p. 205 (IA leaf n226): neighboring no. 28 enclosure start (French clear) |
| `arhivknjazjavorontsovakn28pismarussk69_leaf_0227.jpg` | 192975 | `cb4eae191f20f505d3b3ab7acff6832cba569e80a27d5d86dac9d693841f08dd` | p. 206 (IA leaf n227): neighboring no. 28 enclosure end (21 July 1799) |
| `arhivknjazjavorontsovakn28pismarussk69_leaf_0230.jpg` | 310895 | `62804784211218fa49c1ced0fff82d9e87fb49d938a8a9a8d1869af16cde7b47` | p. 209 (IA leaf n230): neighboring no. 30 (Russian clear, Viomenil) |
| `arhivknjazjavorontsovakn28pismarussk69_leaf_0231.jpg` | 240170 | `f7526651d2ac7934c722ea7ef6e36fa5dbda00af387ec7877c7c2466a1e39bfd` | p. 210 (IA leaf n231): neighboring no. 31 (Russian clear, 5 Feb 1800) |
| `arhivknjazjavorontsovakn28pismarussk69_leaf_0232.jpg` | 218469 | `7f174c2739bf1918094755937a700c4fe1040910645a2d68b494120e50dd3701` | p. 211 (IA leaf n232): neighboring no. 32 (Russian clear, 19 Feb 1800) |
| `arhivknjazjavorontsovakn28pismarussk69_djvu.txt` | 996714 | `2fc8dfc04a178f6d70d7848a5b9f8b9e36ecffd2c5227461914df5e3bd216912` | Full-volume OCR text (searched for cipher/key mentions) |

## 2. Verbatim Transcription & Compositor Notes

All **393 groups** (`236` on p. 207, `157` on p. 208) are transcribed verbatim in [cat12210_tokens.tsv](cat12210_tokens.tsv), recording page, line, token, font style (`I` italic = `298`, `R` roman = `94`, `M` mixed = `1`), kind (`num` = `212`, `alpha` = `181`), base, and superscript. This matches the catalogue count (`393` total, `212` numeric) exactly.

Native-resolution (`3x`–`4x`) visual checks confirmed the following typographical details (recorded verbatim without silent correction):
- **p. 207, line 5 (`UB`):** mixed-font compositor slip (`U` upright roman, `B` italic).
- **p. 207, line 16 (`4102`):** printed as `4I02` (italic capital `I` with serifs used instead of digit `1`; compare roman `4102` on p. 207, line 19).
- **p. 208, line 3 (`IU`) and line 8 (`VI`):** both confirmed visually as italic capital `I` — the only two occurrences of `I` in the entire letter.
- **p. 208, line 9 (`OO`):** italic `OO` vs `00` is visually ambiguous; the oval bowl matches italic letter `O` in `O2`/`O3` and is logged as `OO` with the ambiguity flagged.
- **p. 208, line 15 (`SZ7`):** worn superscript digit; transcribed as `7` with explicit ambiguity (`7` vs damaged `2`/`5`).

## 3. Structural & Statistical Findings

All numbers below reproduce deterministically via `replay_cat12210.py` from `cat12210_tokens.tsv`. Multiple-testing adjustments are reported alongside raw p-values.

| Test | Observed | Expected / Baseline | Statistical Result |
|---|---:|---:|---|
| Missing letter `W` (`n=349` letters) | `0` | `13.4` (`1/26`) | raw `p = 1.14e-06`, Bonferroni (`x26`) `p = 2.95e-05` |
| Scarce letter `I` (`n=349`, excl. `W`) | `2` (`IU`, `VI`) | `14.0` (`1/25`) | raw `p = 7.86e-05`, Bonferroni (`x25`) `p = 1.96e-03` |
| Remaining 24 letters flatness | `chi2 = 32.64` (`df=23`) | uniform 24-letter | Monte Carlo `p = 0.0808` (flat, non-natural) |
| Zero-padded thousands digit `pad[0]` (`n=212`) | `[22,33,27,6,12,28,23,22,16,23]` | `21.2` each | `chi2 = 26.87`, raw `p = 0.00170`, Bonferroni (`x4`) `p = 0.00680` (`3000–4999` hole) |
| Zero-padded tens digit `pad[2]` (`n=212`) | `[34,37,28,19,12,23,20,13,15,11]` | `21.2` each | `chi2 = 36.02`, raw `p = 0.00005`, Bonferroni (`x4`) `p = 0.00020` (`00–29` = `46.7%`) |
| Zero-padded ones digit `pad[3]` (`n=212`) | `[35,22,26,22,13,14,19,24,15,22]` | `21.2` each | `chi2 = 18.19`, raw `p = 0.03270`, Bonferroni (`x4`) `p = 0.13080` |
| 4-digit exact repeat pairs (`n=190`) | `14` pairs (`9607` x3, `1500` x3, 8 x2) | `2.00` (uniform `1000–9999`) | Poisson `p = 2.84e-08` |
| 2-letter `sup=2` vs `sup=''` repeat pairs | `24` pairs (`n=60`, `44` uniq) vs `10` (`n=77`, `67` uniq) | equal repeat rate | `0 / 50,000` permutations (`p < 2.0e-05`) |
| 2-letter pair order (`n=144`, excl. 4 ties) | `55` asc, `89` desc | `72` / `72` | two-sided binomial `p = 0.00577` |
| 4-digit `hi > lo` (`n=189`, excl. 1 tie) | `121` vs `68` | `94.5` / `94.5` | two-sided binomial `p = 0.00014` |
| Style runs (`I=298`, `R=94`, excl. `M=1`) | `42` runs | `143.9` expected | Wald–Wolfowitz `z = -14.15` |
| Repeated-token style consistency | `22 / 34` same style | `21.6 / 34` independent | style appears independent of code value |
| Exact bigram repeats | `1500. O2.` x2 (p. 208 L11 & L15) | — | both occurrences pair `1500` with `O2` |
| `sup=4` followed by alpha | `6 / 6` | `46.2%` baseline | raw `p = 0.0097`, Bonferroni (`x6`) `p = 0.0581` (suggestive only) |

### Key Structural Interpretation

- **Mixed Russian diplomatic nomenclator:** `212` numeric tokens (`190` 4-digit, `10` 3-digit, `10` 2-digit, `2` 1-digit; `20/22` short numbers lie in `3–261`) interleave with `181` Latin letter groups (`23` 1-letter, `148` 2-letter, `10` 3-letter) using a near-uniform 24-letter alphabet (no `W`, only two `I`s).
- **Functional split by superscript:** `2-letter` tokens with superscript `2` (`YN2` x4, `SG2` x3, `LQ2` x3, `DH2` x3, `XB2` x3, `QE2` x3) repeat at **4x** the coincidence rate of plain `2-letter` tokens (`IC = 0.0136` vs `0.0034`, `p < 2e-5`), pointing to a compact high-frequency sub-table (such as frequent words/syllables or function tokens), whereas plain `2-letter` groups behave like a broader table.
- **Italic vs roman:** Font style clusters strongly in runs (`z = -14.15`) yet has **no detectable correlation** with token kind (`55.3%` numeric in roman vs `53.7%` in italic), the `3000–4999` numeric hole, or repeated-token identity (`22/34` same style vs `21.6/34` expected). It likely reflects manuscript ink/underlining/highlighting or copyist formatting rather than a disjoint code alphabet.

## 4. Escalation Checks (All 5 Run)

1. **Check 1 — Companion folder/volume sweep:** `RUN` (pp. 205–211 inspected, full `kn. 28` OCR searched, 42 IA Vorontsov volumes queried; `0` hits).
2. **Check 2 — Intra-group digit permutations (`4! = 24`):** `RUN` (`escalation_checks.py digit-perm --width 4 --valid-ranges 1-9,0-9,0-2,0-9`; identity `ABCD` and `ADCB` tie at `86/190 = 45.3%`, `z = 1.78`).
3. **Check 3 — Block route transposition & affine sweep:** `RUN` (`escalation_checks.py route-transposition`: alpha `IC = 0.04235`, vowel ratio `0.1948`, `near_plaintext_ic = false`, `grids_tested = 0`; 312 affine ciphers vs French best score `0.0455` vs `~0.074` plaintext).
4. **Check 4 — Sibling target lookup:** `RUN` (`sibling_target_lookup.py` over `1,046` solved rows / `2,045` target dirs + direct check of `targets/morkov1803`; no matching Russian 1799 key found).
5. **Check 5 — Full-corpus transcription & free-homophone:** `RUN` (`2/2` pages transcribed, `393/393` groups; free-homophone Viterbi requires an existing table, not applicable without a key sheet).

## 5. Escalation Nomination & Recommended Next Steps

Nominated **`MEDIUM` (`hook_type: structural_law`)**: complete, clean 393-group corpus with multiple Bonferroni-significant internal laws (`W=0`, `I<=2`, `sup=2` 4x repeat asymmetry, `pad[2]` tens skew, `3000–4999` hole, `14` exact 4-digit repeat pairs, repeated bigram `1500. O2.`). Full plaintext recovery almost certainly requires an archival clear minute or 1799 Collegium of Foreign Affairs key sheet (AVPRI *Snosheniya Rossii s Angliei*, 1799, or RGADA Rostopchin/Vorontsov papers).
