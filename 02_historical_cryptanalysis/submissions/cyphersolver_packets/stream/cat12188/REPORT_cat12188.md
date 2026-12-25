# Catalogue #12188 — "Tiburcio" Letter to Gen. Mariano Escobedo (28 October 1879)

- **Catalogue ID:** 12188
- **Title:** "Tiburcio", Durango, to General Mariano Escobedo, four lines in figures and signs, October 1879
- **Repository / Shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/14609, vol. 19, PDF pp. 89–94 (cipher on p. 94)
- **Primary Source PDF:** `SEDENA_AH_XI_481_4_14609_19.pdf` (375 pages, 44,691,213 bytes, SHA-256 `3332d4fd66cee070008df29a02c75a78fa3045e6345eb00625e4c7310bee693c`)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (unicity-blocked standalone; nominated `MEDIUM / companion_archive` for live unsearched vols. 25–27)
- **Attribution:** Google Gemini (via Google Antigravity)
- **License:** MIT License

---

## 1. Verbatim Transcription (68 Units, 12 Comma-Delimited Words)

Introduced on p. 93 by *"Vaya de crónica p.a que V. se ría."* and followed on p. 94 by business postscripts signed *Tiburcio*:

```text
Line 1: * 99 ∧ 10 33 17 70 × , 55 69 , 53 35 72 11 42 92 34 ,
Line 2: 64 88 58 97 67 77 36 , 55 * , % 25 ✗ 48 73 × 88 89 34 ,
Line 3: 13 84 59 ♁ , 55 86 , 44 90 43 × 16 # 29 ,
Line 4: * = ✗ 17 40 53 , 86 28 76 67 , H ÷ φ 30 70 ⊙ ♁ ∧ 15 ∩
```

### Paleographic Verification (5× Native-Resolution Crops)
- **Exact unit count = `68` (reconciled):** The three diagonal `/` glyphs reported before words 4, 7, and 10 in preliminary transcripts are line-final commas wrapped from the ends of lines 1–3 (`34 ,`, `34 ,`, `29 ,`).
- **`5` vs. `3`:** Flat horizontal top bars verified at 5× across `55`, `53`, `35`, `58`, `59`, `15` vs. curved `3` in `33`, `34`, `35`, `36`, `43`, `73`, `30`.
- **Distinct special symbols (13):** `#`, `%`, `*`, `=`, `H`, `×`, `÷`, `φ`, `∧`, `∩`, `⊙`, `♁`, `✗` (note `✗` is a crossed circle/dot visually distinct from plain `×` and `*`).

---

## 2. Statistical Profile & Structural Anchor

| Metric | Observed |
|---|---|
| Total cipher units | **68** (12 words: `8, 2, 7, 7, 2, 9, 4, 2, 7, 6, 4, 10`) |
| Unique symbols | **52** (`39` two-digit numbers in `10–99` + `13` non-numeric symbols) |
| Index of coincidence | **0.008341** (consistent with uniform draws from `M ≈ 100–120`) |
| Repeated tokens (≥2×) | `*` (3), `×` (3), `55` (3), `∧` (2), `17` (2), `70` (2), `53` (2), `34` (2), `88` (2), `67` (2), `✗` (2), `♁` (2), `86` (2) |
| Digit uniformity | Tens (`1–9`) `χ² = 3.00` (df=8); Ones (`0–9`) `χ² = 4.92` (df=9); zero `01–09` |
| **`55` starting all 3 two-unit words** | `55 69`, `55 *`, `55 86` — **exact multiset permutation `p = 5.99 × 10⁻⁵`** |
| Double-digit occurrences | `10/48` (`11, 33, 44, 55×3, 77, 88×2, 99`), unadjusted binomial `p = 0.0187` (suggestive only) |
| Word 12 non-numeric symbols | `7/10` vs. `13/58` in words 1–11 (Fisher `p_raw = 0.0051`, **Bonferroni ×12 `p = 0.0615`** — suggestive only) |

The `55`-initial triple across all three 2-unit words (`55 69`, `55 *`, `55 86`) is highly non-random (`p = 5.99 × 10⁻⁵`, MC `13/200,000`), pointing to a single high-frequency Spanish 2-letter consonant initial (`d-`, `s-`, or `l-`). However, with 52 unique symbols in 68 units (~100–120-symbol homophonic nomenclator), standalone word-pattern fitting is severely underdetermined.

---

## 3. Escalation Checklist & Unsearched Live Volumes

- **Check 1 (Companion / archive sweep):** **HIT** — inspected pp. 89–96 and grid-scanned all 375 pages of `vol. 19` (visually checking top 4 hits pp. 78, 79, 81, 195: unrelated clear-text Mérida letters and a Hebrew calendar). Verified via HTTP `HEAD` that unsearched companion volumes **`14609_25.pdf`** (18.2 MB), **`14609_26.pdf`** (18.6 MB), and **`14609_27.pdf`** (21.1 MB) are **live HTTP 200**.
- **Check 2 (Digit permutation):** **RUN** — `digit-perm` (width 2) on 48 numeric tokens vs. `diezgutierrez1878b_key.tsv`: `AB = 45/48`, `BA = 38/48` (table density artifact; gibberish output).
- **Check 3 (Route transposition):** **NOT_APPLICABLE** — comma-delimited mixed 2-digit + 13-symbol homophonic nomenclator (`IC = 0.008341`).
- **Check 4 (Sibling lookup + key sweep):** **RUN** — ran `sibling_target_lookup.py` and swept all 14 cached Mexican 1871–1879 key TSVs; all negative.
- **Check 5 (Free homophone + full transcription):** **RUN** — 100% of p. 94 transcribed (68/68 units). `free-homophone` Viterbi against `diezgutierrez1878b` and `enriquez1879` each forced 12 slips and produced gibberish (`QUVTOPQMYNUENYYJ...`, `VRAPROQÑGKRASBTV...`; textbook slip-overfitting artifact despite high raw `z`).

---

## 4. Reproduction

```bash
python -B replay_cat12188.py
python -B verify_cat12188.py
```
