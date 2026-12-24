# Catalogue #5608 — Traffic Card: `FLEUR-DE-THE.` Cipher Notice (*Le Figaro*, 17 June 1875)

**License:** MIT License (see `LICENSE`)
**Attribution:** Visual transcription, archival checks, and cryptanalytic sweeps prepared with Google Gemini (via Google Antigravity).
**Verdict:** `TRAFFIC_CARD_ONLY` (single-line 27-letter notice with 6 `(2)` modifiers; no sibling notices exist in the 1875–1900 archive; all standard monoalphabetic, polyalphabetic, transposition, and keyboard sweeps return negative).

---

## 1. Summary

Catalogue entry **#5608** is a one-line personal classified notice published in ***Le Figaro*** (Paris) on **17 June 1875** under the heading **`FLEUR-DE-THE.`** (alluding to Charles Lecocq's popular 1868 *opéra-bouffe*). Visual inspection at 4× magnification confirms **22 whitespace-delimited tokens** comprising **27 alphabetic characters** (`14` distinct symbols when preserving case and acute accents; `11` normalized base letters) and **6 parenthesized `(2)` tokens**.

No other `Fleur-de-thé` notice appears anywhere in Didier Müller's *Le Figaro* archive (`1875/` contains 95 crops; `18750617-fleur.jpg` is the sole witness), and `codes.php` contains zero published keys using the `(2)` notation. Because the single notice is far shorter than unicity distance for a general monoalphabetic cipher over 12–14 symbols — and fails all deterministic shift, affine, polyalphabetic, transposition, and keyboard checks — the honest verdict is **`TRAFFIC_CARD_ONLY`**.

Three strong statistical constraints on the ciphertext structure are documented below:

1. **`(2)` is strictly bound to `{i, o, r}` (6/6 occurrences):** Every parenthesized `(2)` immediately follows lowercase `i` (`×2`), `o` (`×3`: `Fro (2)`, `o (2)`, `so (2)`), or `r` (`×1`: `Sr (2)`). Since `{i, o, r}` accounts for only `9/27` (`33.3%`) of alphabetic positions, the exact probability of 6/6 occurrences falling inside `{i, o, r}` is **`C(9,6)/C(27,6) = 84/296,010 = 2.838e-04`** (without replacement; `1.372e-03` with replacement). `(2)` therefore behaves as a **modifier, doubling marker, or digraph suffix** rather than an independent cipher letter.
2. **Severe alphabet restriction (`A=1..19` only; `{n, t, u, d}` absent):** Only 11 base letters appear (`a, c, e, f, i, l, m, o, p, r, s`, with `é` in `ée` and `roé`). The four high-frequency French letters `{n, t, u, d}` (`24.1%` of French text) are completely absent (`P = 5.842e-04`), and all letters `{t..z}` are absent (`P = 8.741e-03`), while vowels `{a, e, é, i, o}` reach `14/27 = 51.9%`.
3. **Token-initial capitalization:** All `7` uppercase letters (`A, F, S, F, P, P, P`) occur exclusively at the start of a token (`Ae`, `Fro`, `Sr`, `F.`, `P`, `Pm`, `P.`), suggesting word/name boundaries, syllable initials, or a case-encoded layer.

---

## 2. Primary Source Provenance & Exact Visual Transcription

No raw newspaper image is committed to this packet. Local verification digest for the source crop:

| File | Source URL | Dimensions | Bytes | SHA-256 |
|---|---|---:|---:|---|
| `18750617-fleur.jpg` | `https://www.apprendre-en-ligne.net/crypto/Figaro/1875/18750617-fleur.jpg` | 1036 × 54 | 23,809 | `de8a3e50aa913cf6ef6cd5b443c8e17c5b57c67f84e771e00529b01fc125efb2` |

**Exact printed ink (4× inspection of left/right crops):**

> `FLEUR-DE-THE. — Ae i (2) Fro (2) ée ac le Sr (2) e F. i (2) o (2) P roé Pm so (2) P.`

*(Context lines above and below belong to unrelated classified notices: above ends `...ires. Nouvelle adresse bien détaillée...`; below contains `...l'allée... il...`.)*

Full token-by-token breakdown (22 rows) is recorded in `cat5608_groups.tsv`. Key paleographic confirmations:
- Both `ée` (T06) and `roé` (T18) bear crisp acute accents on `é`.
- `ée` and `ac` show slightly tight kerning but remain distinguishable tokens.
- Both `F.` (T12) and final `P.` (T22) carry clear periods.
- All six `(2)` tokens are printed parenthesized Arabic numerals `2`.

---

## 3. Structural Metrics (`reproduced_in_replay`)

- **Tokens:** `22` total (`16` alphabetic groups + `6` `(2)` modifiers).
- **Alphabetic stream:** `27` characters (`aeifroeeaclesrefioproepmsop` normalized).
- **Distinct symbols:** `11` normalized (`acefilmoprs`), `14` case+accent (`A, F, P, S, a, c, e, i, l, m, o, r, s, é`).
- **Index of coincidence:** `0.088319` (normalized, `N=27`), `0.059829` (case+accent, `N=27`), `0.102273` (if `(2)` repeats the preceding letter, `N=33`).
- **`(2)` preceding letters:** `['i', 'o', 'r', 'i', 'o', 'o']` (`P_wo = 2.838e-04`, `P_w = 1.372e-03`).
- **Absent French core `{n, t, u, d}`:** `P = 5.842e-04`.
- **Max A1Z26 letter value:** `19` (`S`); zero letters in `t..z` (`P = 8.741e-03`).
- **Top French footprint mass across all 52 Caesar/Atbash shifts:** `68.5%` at identity `F+0` (`acefilmoprs`).

---

## 4. Exploratory Cryptanalytic Sweeps (`additional_exploratory_sweeps`)

1. **Sibling & published-key check:** Checked Müller's `1875/` directory (95 crops), `index.php`, `codes.php` (`403,587` bytes), and `casseurs.php`: `18750617-fleur.jpg` is the sole `Fleur-de-thé` notice, and `codes.php` records zero occurrences of `(2)` (its only published doubling convention uses a hyphen, e.g. `p- = pp`).
2. **Monoalphabetic shifts:** Tested all 26 Caesar shifts (forward and reverse), Atbash, and all 312 Affine transformations across 26-letter, 25-letter (no `W`, no `K`), 24-letter (no `K/W`), and 27-letter (with `é`) alphabets against French, English, Spanish, and German — all yield non-word noise.
3. **Polyalphabetic:** Tested all `676` 2-letter keys under Vigenère, Beaufort, and Variant Beaufort (0 hits with ≥2 strict French words), 100+ thematic French wordlist keys under Vigenère/Beaufort/Autokey (incl. `fleur`, `the`, `fleurdethe`, `lecocq`, `figaro`, `paris`, `amour`), Porta (9 thematic keys), and Gronsfeld date keys (`1875`, `1706`, `0617`, etc.) — all negative.
4. **Transposition & keyboard:** Tested rail fence (2–6 rails), columnar (2–9 columns), `3×9`/`9×3` grids, full reversal, and French AZERTY keyboard shifts (`±1, ±2`) — all negative.
5. **Underdetermination warning:** Unconstrained simulated annealing over 11–12 symbols on 27–33 characters produces arbitrary anagram-like fragments below unicity distance and is intentionally **not** claimed as plaintext.

---

## 5. Reproducibility & Verification

- `replay_cat5608.py` (Python stdlib only) reproduces every count, IC, footprint, and exact combinatorial probability recorded under `reproduced_in_replay` in `cat5608_verified.json`.
- `verify_cat5608.py` validates file integrity (with `STATIC_WHITELIST` fallback), `cat5608_groups.tsv` parity, `replay_cat5608` parity, and local SHA-256 / byte-size parity for `18750617-fleur.jpg` when `_ia/` is present.

**Next archival step:** Inspect *Le Figaro* issues in Gallica (`cb34355551z`) for May–August 1875 to check whether any unindexed `Fleur-de-thé` follow-up notice (or matching `(2)`-notation ad) was missed by the published crop index.
