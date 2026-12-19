# Sortie 14 / Hunt 14A — `Cat 7174` (1834 French *Charbonnerie démocratique*, Scaevole Saint-Just)

- **Desk:** `desk2-crypt` (Hut 6 Cryptanalysis & Quantitative Verification)
- **Date:** 2026-12-19
- **Source:** *Chercheurs et Curieux*, Mars 1954, N° 36, pp. 97–98 (Gabriel Liber), scan `cat7174_wohlgemuth_1834.jpg` (`1505 × 2497 px`)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (`0` forced plaintexts; **4 new statistically proven structural invariants** ruling out standard 26-letter Vigenère and bare monoalphabetic substitution)
- **Outbound Ops:** None (no GitHub pushes/issues/comments, no emails sent).

---

## 1. Gate 1 Verification & Primary-Print Transcription

Unclipped 2× verification crops saved locally:
- `crop_cat7174_saintjust.png` (`1536 × 1398 px`) — item #2 (`Cat 7174`)
- `crop_wohlgemuth_an11.png` (`1444 × 900 px`) — bonus item #1 (Capt. Wohlgemuth, 5 pluviose an XI)

### 1.1 Verbatim Transcription (`Cat 7174`)
Editor's note (*Gabriel Liber*): *"Lettre chiffrée, saisie en 1834 chez un militant de la Charbonnerie démocratique; le chiffre dont nous faisons suivre certaines lettres est en réalité placé au-dessus desdites lettres :"*

> « Monsieur Scaevole Saint-Just, `Vu(2)omr(1)n(2)p(2)g's(2)vmy(2)ix.`  
> « *Je* `moti` *par* `s'yx(2)rx(2)mr(2)u` *de* `fu(1)y(2)xnku(2)hr(2)` *mes* `pu(1)n(1)ix(2)x(2)px` `x(2)m` `xvm` *pour* `gsyio(2)y(2)pu` *mon* `saux` *du* `xx(2)i` *qui* `y(2)` `x(2)tu(2)y(2)tjes` *et de* `rvatalyyi(2)s` *sans* `y(2)poaolr` `or` `gspizxxt(2)vzix(2)v(2)` *des* `e` `ysxy(2)mo(2)vot` `usv(2)zottfaurrx(2)` *que je* `x(2)un(2)rirx(2)p` *exclusivement*. »

Italic words are clear French prose; roman words (incl. `moti`, `saux`, `or`, `e`, and address token) yield **`135` cipher letter tokens** (`21` unique bare letters, `35` unique `(letter, mark)` pairs).

---

## 2. Four New Quantitative Structural Invariants

1. **Five letters completely absent (`B, C, D, Q, W = 0` in `135` tokens):**
   - Analytical upper bound under uniform 26-letter polyalphabetic output: $\binom{26}{5}(21/26)^{135} = \mathbf{1.98 \times 10^{-8}}$ (`0/10,000` MC).
   - **Rules out** standard 26-letter random/long-key Vigenère (despite Gabriel Liber's general remark about *Code civil* Vigenère tables).

2. **Strong monotonic superscript-vs-letter-index skew (`p = 0.00010`):**
   - Mark totals: `bare (0): 98`, `(1): 4` (`{N:1, R:1, U:2}` — all in lines 1–3), `(2): 33` (`{I:1, N:2, O:2, P:1, R:2, S:1, T:1, U:3, V:2, X:11, Y:7}`).
   - Mean letter index (`A=0..Z=25`): **`m=0: 15.24`** → **`m=1: 17.50`** → **`m=2: 20.33`**.
   - Two-sided permutation MC (`10,000` trials, `seed=42`, `obs_diff = +4.782`): **`1/10,000` (`p = 0.00010`)**.
   - Marked rate by alphabet band: **`A..M` (excl. `I`): `0/24 (0.0%)`** → **`N, O, P`: `6/20 (30.0%)`** → **`R..V`: `12/47 (25.5%)`** → **`X, Y`: `18/32 (56.2%)`** (`Z`: `0/3`, `I`: `1/9`).

3. **Sharp IC split between bare letters, `(letter, mark)`, and `m=2`:**
   - `IC(bare, all 135) = 0.0660` (`W1..W17`, `n=117`: `0.0682`, French prose ≈ `0.078`)
   - `IC(letter, mark, 35 tokens) = 0.0377` (near random)
   - `IC(m=0, n=98) = 0.0541` vs **`IC(m=2, n=33) = 0.1572`** (`X:11 + Y:7 = 18/33 = 54.5%` of all `(2)` marks!)

4. **Word-position independence:**
   - Marked tokens occur throughout words (`START: 5/20 = 25.0%`, `MID: 29/97 = 29.9%`, `END: 3/18 = 16.7%`).

---

## 3. Attack Battery & Calibrated Negative Bounds

French LM built from Project Gutenberg public-domain texts (*Les Misérables* Vol. I `#17489` + *Candide* `#4650`: **`685,787` letters, `14,910` unique words**). All attacks returned **`0` coherent French plaintexts**:

| Attack Class | Search Scope | Result |
|---|---|---|
| Caesar (`bare`) | All `26` shifts | Best `sh=6` (`χ²=133.0`, artifact of `B,C,D=0` & `X,Y` peak); no French |
| Caesar / Atbash + `k·mark` | All `k ∈ [-13..13]`, `sh ∈ [0..25]` | Best Caesar `k=-6, sh=6` (`χ²=100.8`); no French |
| Affine `mod 26` | All `312` `(a,b)` pairs | No French |
| Independent `(s0, s2)` shifts | All `676` pairs (`χ²` & `QG_SP`) | Best `χ²=103.0` (`s0=6, s2=20`); no French |
| Monoalphabetic SA (`bare`, w/ spaces) | `300` restarts × `3,500` iters (FWD & REV) | FWD `sc_sp=-5.925` (`4/18` dict); REV `-5.831` (`3/18` dict) — reject |
| Monoalphabetic SA (`bare`, no spaces) | `150` restarts × `3,000` iters | `sc_q=-5.425` (real French ≈ `-4.15`) — reject |
| `35`-token homophonic SA | `80` restarts × `5,000` iters | Overfit gibberish (`ENERAINS SERETS...`) |
| Vigenère / Beaufort / Porta / Gronsfeld | `p=1..12` continuous, word-reset (`p=2` exh), full-sentence-aligned (`p=1..12`), top `1,728` `p=3` Vig/Beau, Porta `p=1..12`, Gronsfeld `p=2..8` | `0` hits (`best qg = -6.660..-7.461`) |
| Dict keys / *Code civil* running key / autokey | `200+` Carbonari/1834/*Code civil* keywords (`VIG/BEAU/VB`), *Code civil* Art. 1–8 (`703` chars), autokey `k=1` (PT/CT) | `0` hits |
| Rare word-pattern solver | `14,910` French words | `ADDR`, `W13`, `W16` = `0` hits; `W1` (`ECRIRAIT`), `W3` (`ENTASSES`), `W10` (`TRAVAILLES`), `W17` (`MARITIME`) mutually conflict |
| Simple rail/columnar | `step = 2..15` | Best `st=2`, `qg=-7.435` |

### Diagnosis & What Would Unlock `Cat 7174`
The cipher is neither standard 26-letter Vigenère nor a bare monoalphabetic substitution. The dramatic concentration of superscript `(2)` marks on `{X, Y}` (`56.2%`, `IC=0.1572`), complete absence of `{B, C, D, Q, W}` (`p = 1.98e-8`), and bare `IC = 0.0660` point to a bespoke 1834 numeric/tabular or double-reduced encoding where superscripts carry row/carry/homophone state — **and** warrant checking the original 1834 seized manuscript (French police *Procès d'avril* / AN files) in case 1954 letterpress omitted or altered any superscript numerals.

---

## 4. Bonus Item #1 on Same Scan (`Wohlgemuth`, 5 pluviose an XI = 25 Jan 1803)

- **Unit:** Capt. Wohlgemuth, `67e demi-brigade de ligne` (`crop_wohlgemuth_an11.png`).
- **Verbatim:** `32 725131 71932 62 3459 de 61 648429 ts 48 St. (signe illisible), 156.`
- **Profile:** `29` cipher digits (`32` incl. `156`), mixed with clear `de`, `ts`, `St.` — short numerical nomenclator/book-cipher fragment (`TRAFFIC_CARD_ONLY`).
