# Hunt 15A Report — Cat 5300 (1824 Saxon Diplomatic, Amade–Üchtritz Box 136)

- **Sortie / Hunt:** Sortie 15 / Hunt 15A (`desk3-archival`)
- **Target:** `Cat 5300` (1824 Saxon diplomatic cipher letter, salutation `Monsieur`, *ciphertext-only*)
- **Archive:** Slovenský národný archív (Bratislava), fond Amade–Üchtritz, box n. 136 (1 of 5 encrypted letters, 1814–1834, by Detlev Graf von Einsiedel and Minckwitz)
- **Primary Media:**
  - *Cat 5300* (`histocrypt_689_595.pdf`, Fig. 7, native embedded JPEG `histo_07_1662x1484.jpg`, `1662×1484 px`, `594,146` B)
  - *Paired Box-136 Plaintext Sibling* (`tmmp_2022_0019.pdf`, Fig. 8, `renders/tmmp_fig8_color_full.png`, German plaintext written directly beneath ciphertext)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** — **unsolved**. Rigorous statistical and structural tests prove that box 136's published plaintext-bearing specimen (TMMP 2022 Fig. 8) **does NOT share an unshifted or linearly shifted cipher table** with `Cat 5300` (different depleted digits: `4` vs `9`; zero significant shared n-grams under `10,000`-trial MC; zero significant Caesar/Atbash/mod-100 transfer).
- **Verification Plate:** `plates/cat5300_paired_verification_plate.png` (`1830×1304 px`, panels A–F)

---

## 1. Gate 1 & Prior Credit

- **GitHub Gate 1 (`dbourdeau/cyphersolver`):** `0` hits for `Cat 5300` (`#1978` is unrelated `alifuad1921`). Sibling **`#5301`** (`uchtritz1805`, Emil Üchtritz diary, 28 May 1805, **box 150**, a completely different system) is solved in PR `#1701`/`#1702` by **Viktor Kvant (Tydverk)** and properly excluded/credited.
- **Primary Publications Credited:**
  - Eugen Antal, Pavol Marák, Pavol Zajac, Tünde Lengyelová, Diana Duchoňová, *"Encrypted Documents and Cipher Keys From the 18th and 19th Century in the Archives of Aristocratic Families in Slovakia,"* **HistoCrypt 2023**, `ecp.ep.liu.se/index.php/histocrypt/article/download/689/595` (Fig. 7, box 136).
  - Eugen Antal & Pavol Marák, *"Automated Transcription of Historical Encrypted Manuscripts,"* **Tatra Mountains Mathematical Publications 82** (2022), DOI `10.2478/tmmp-2022-0019` (Fig. 8, box 136 plaintext sibling).

---

## 2. Native-Resolution Transcriptions

### A. `Cat 5300` — HistoCrypt 2023 Fig. 7 (`269` digits, salutation `Monsieur`)

```text
L1 (52d): 4545925325164021662413312367623323542404573616811412
L2 (54d): 184163442047741743844646136640215336233560412377332466   [412377 underlined]
L3 (56d): 10374185833243446235359358537431147653434204022147562417
L4 (53d): 42861464366163872057347306283463784713560207015388159
L5 (54d): 351146735544178828386614323742768428166240268283502417
```

Digit counts (`χ²_unif = 54.68`, `df=9`): `0:15, 1:31, 2:32, 3:43, 4:45, 5:23, 6:34, 7:23, 8:20, 9:3`.

### B. Paired Box-136 German Specimen — TMMP 2022 Fig. 8 (`347` digits / `230` plaintext chars = `1.509 d/ch`)

| Line | Digits | Length | Plaintext below line |
|---|---|---:|---|
| L1 | `297640216252050270381633639771377688706631251965287725415` | 57 | `___ Bis abgang meiner letzten briefe aus Wien` |
| L2 | `1658225366088705582550517592179725622098972530623816382321` | 58 | `von siebenten dieser war die vereinigung uber` |
| L3 | `975582559193705755836016875602896510705522771386051062887043` | 60 | `die polnischen und saechsischen angelegenheiten` |
| L4 | `52158370629699377623951770102752918357046571307659251558325` | 59 | `noch nicht zu stande gekommen inzwischen` |
| L5 | `701725233397885825835582580932735622095306716386267359735` | 57 | `aeusserte sich die allgemeine stimmung immer` |
| L6 | `99977623163363675169737510629347168722705196536889897582` | 56 | `mehr zu unserem vortheil und man glaubte versi` |

Digit counts (`χ²_unif = 46.75`, `df=9`): `0:29, 1:29, 2:44, 3:38, 4:5, 5:54, 6:39, 7:47, 8:33, 9:29`.

---

## 3. Structural & Statistical Findings

1. **`Cat 5300` `59` anomaly (Panel E & F):**
   - `digit 9` occurs only **`3/269`** (`1.1%`, binomial **`P(≤3|0.1) = 2.40×10⁻⁹`**).
   - **All 3 occurrences (`3/3 = 100%`) are preceded by `5` (`59`)** at `L1@3` (`454[59]25`), `L3@21` (`353[59]35`), and `L4@51` (`3881[59]`) — all three at **odd local line index (`local_idx % 2 == 1`)** (`global_pos = [3, 127, 213]`), **`P = (23/269)³ = 0.000625`**.
   - Digits `1–6` dominate `Cat 5300`: **`208/269` (`77.3%`)**.
2. **Box-136 Fig. 8 `digit 4` anomaly (Panel F):**
   - `digit 4` occurs only **`5/347`** (`1.4%`, binomial **`P(≤5|0.1) = 1.05×10⁻¹⁰`**) — contexts `9764021`, `7254151`, `8704352`, `5704657`, `2934716`.
   - Depleted digit is **`4`** in Fig. 8 vs **`9`** in `Cat 5300` (proving **two distinct digit assignments/tables**).
3. **Tick-delimited mixed-width nomenclator structure (Panels C & D):**
   - Visually verified on `renders/c5300_4021_compare.png` (`L1`: `...16|402|166...`, `L2`: `...66|402|15|336|233|560|412377...`) and `renders/tmmp_f8_L2L3_superzoom.png` (`558|255` repeat).
   - Fixed-width parity alignment of Fig. 8's 10 repeated `4..6`-digit substrings fails (`mod 2: 5/10`, `mod 3: 6/10`, `mod 4: 3/10`).
   - **Honest negative controls:**
     - *Straddling checkerboard:* rejected (`f8` best `IC = 0.0837` at `esc=0169` vs empirical null mean `0.0840`, max `0.1083`).
     - *Single-digit null/escape (`delete '6'`):* aligns `9/10` repeats in parity only, but fails the `IC` control (`0.0171/0.0184`, indistinguishable from deleting any other digit as alphabet shrinks `100→81`). Not claimed as real.
     - *Fixed 2-digit IC:* `f8` `0.0143/0.0138` (null max `0.0175`); `Cat 5300` `0.0134/0.0135` (null max `0.0210`).
4. **Cross-document key-transfer null tests (`10,000`-trial MC, empirical marginals):**
   - Shared 6-grams: `obs = 1` (`640216`), **`p = 0.0589`**.
   - Shared 5-grams: `obs = 2`, **`p = 0.1763`**.
   - Shared 4-grams: `obs = 10`, **`p = 0.2394`**.
   - Caesar shifts `(d+k) mod 10` (`k=0..9`), Atbash `(9-d+k) mod 10`, reversed variants (`rev_add`, `rev_atb`): **zero significant matches** (`k=0: r = -0.218`; `k=5: r = +0.228`).
   - Mod-100 superencipherment shifts (`m=0..99`, even-phase pairs): best `m=35` gives `r = +0.321` (`p = 0.0860`, `43/500` uniform nulls — **not significant**).

---

## 4. Archival Path Forward

Because `Cat 5300` is a short `269`-digit ciphertext (`~134` pairs) using a distinct table from `TMMP 2022 Fig. 8`, ciphertext-only breaking is underdetermined. The highest-EV next step is an archival request to **Slovenský národný archív (Bratislava), fond Amade–Üchtritz, box 136** for the **other 3 unpublished plaintext-bearing diplomatic letters** (1814–1834, German & French) — and cross-checking Saxon Foreign Ministry key registers at **Hauptstaatsarchiv Dresden**.

---

## 5. Reproducibility

Run `python verify_hunt15a.py` inside this sortie folder. It validates all JSON schema fields, exact digit lengths (`269` / `347`), `59` anomaly (`3/3`), `chi2` statistics, `10`-file SHA-256 manifest integrity, report terms, and zero forbidden local-workspace path strings.
