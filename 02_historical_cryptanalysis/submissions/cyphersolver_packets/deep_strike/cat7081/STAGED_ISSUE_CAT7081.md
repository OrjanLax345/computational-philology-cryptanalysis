# Catalogue ID 7081 (CAW–WBH `I.301.8.648/1`, PDF p. 85, Równe Relay 563, 8 April 1920): Partial Break — Layer-2 Middle-Dummy Arithmetic Superencipherment Cracked & Companion `"Fortuna"` Key Identified

- **Status:** `PARTIAL_BREAK` (**Layer-2 superencipherment cracked at `p < 5 × 10⁻⁵`**; **Layer-1 43-pair homophonic 10×10 base table remains open/unrecovered**)
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity)
- **License:** MIT License
- **Primary Archive Scans & Control Tables (raw scans not redistributed here; verified by SHA-256):**
  - `I_301_8_648_1.pdf` (`133,014,672` bytes, SHA-256 `be7eaa83dbbcb148cbe6689599556facd49825f7cdc06d3038de808e7a21c386`) — PDF p. 85 (folio `77`, Równe relay `563`) and companion worked pages `pp. 48–49, 57, 60, 62, 64, 66, 68, 72–77, 79–80, 82–84, 86–87, 95–96, 100–102`.
  - `I_301_8_631_1.pdf`–`I_301_8_631_5.pdf` (*Księgi rozwiązanych szyfrów Armii Czerwonej*, `485` pp. total):
    - Part 1 (`91,112,264` B): `e8038dac05d82dca3d69c68741cc98491376008fd7ab24e0b0230986138f9213`
    - Part 2 (`99,030,181` B): `fc66872c40a8b152b7e27c57f2506fe6909114f1c127a52f11692baaad538e33` (`p. 43`, fol. `143` `"Сюртук"`; `p. 93` `"Kinżał"`)
    - Part 3 (`125,412,373` B): `36c178a8b0289d47c4cb9f73f490a396ed74ac9700c60c8c9bff839049bd9e94`
    - Part 4 (`123,323,774` B): `51ec12d963e675043f6698e5422c4e987779d1ec4f08b8af6ef0b37f42e0c674`
    - Part 5 (`96,554,477` B): `62f091e58766f2c13db196ade811df0e3423409fdf12ce16d227f36a48ae9c6a` (`p. 30`, fol. `430`, Key Nr. `34` `"Fortuna"`)
  - `grajek_histocrypt.pdf` (`912,196` B): `ccdeba8950f11766465940d8cbc56b2edf1ad987b9f6eca22c424e2d790acac6`
  - Control tables screened: `natisk_key.json` (`1,505` B, SHA-256 `7a8c2e9510829a45d4b0539a6e4fcdeab742160428bf3810e494e895221cf4b2`), `kwadrat_key.tsv` (`2,069` B, SHA-256 `c796d9b9081ebd7dfbead56f69552a61903f40aa0aae8ec1a514f26289cd4a0c`).

---

## 1. Layer-2 Superencipherment Break (`sub_m100(pos2)`)

Catalogue ID `7081` preserves `45` numeric groups (`44` five-digit + `1` four-digit `0119` = `224` digits) across four glued ticker strips (`S1–S4`), opened by `= bez poczatku =` and closed by clear Russian radio service text (`zapeta 19209 no 1012 johel dadite weocrom kwit poka konsaem tchka`, where `johel` = 12th Army callsign `9 oel` and typed `3/4.` matches the worn Hughes `8` glyph on companion `8 April` tapes `pp. 62, 64, 68, 77`).

In every complete 5-digit group `g = g0 g1 d g3 g4`, the middle digit `d = g2` is a dummy digit added arithmetically (`mod 100` with carry) to both outer 2-digit cipher pairs:
```text
p1 = (int(g[0:2]) - int(g[2])) % 100
p2 = (int(g[3:5]) - int(g[2])) % 100
```
This combines two documented Red Army 1920 cipher rules from `CAW–WBH I.301.8.631`: fixed middle-digit dummy insertion (*"co trzecia cyfra ślepa"*, `631/1 pp. 17, 19`; `631/2 p. 93`) and arithmetic borrow-subtraction of the dummy digit from both 2-digit pairs (*"Następnie cyfrę wykreśloną odejmuje się od każdej dwucyfrowej grupki"*, `"Сюртук"`, `631/2 p. 43`, fol. `143`).

### Statistical Proof (Seeded `20,000`-Trial Permutation Test of `pos2`)
- **`ALL44` (`88` pairs):** Collapses to **`43` unique pairs** (**`0 / 20,000` shuffled-`pos2` trials, `p < 5 × 10⁻⁵`**), `pair_IC = 0.0214` (`6 / 20,000`, `p = 0.00030`).
- **`S3+S4` (`48` pairs):** Collapses to **`28` unique pairs** (`34 / 20,000`, `p = 0.0017`), `pair_IC = 0.0301` (`16 / 20,000`, `p = 0.00080`).
- **3-way 4-digit collapse (`19 / 20,000`, `p = 0.00095`):** Three distinct raw groups with three different middle digits — `S3-10` (`33942`, `d=9`), `S4-01` (`24033`, `d=0`), and `S4-08` (`27336`, `d=3`) — all strip to **`24.33`**.
- **Complete explanation of triple/quadruple-digit anomalies:** `37777` (`d=7`) → `30.70`, `33335` (`d=3`) → `30.32`, `55526` (`d=5`) → `50.21`, `97773` (`d=7`) → `90.66`, `91143` (`d=1`) → `90.42`, `06629` (`d=6`) → `00.23`, and repeated `23787` (`d=7`) → `16.80`.
- **Forward round-trip:** `44 / 44` five-digit groups re-encrypt identically (`100%`). Wins `#1` out of all `48` `(24 perms × ±1)` configurations and all `81` `(a, b)` multipliers on both `ALL44` and `S3+S4`.

## 2. Identification of the Companion `pp. 82–87` Key (`"Fortuna"`) & Explanation of `p. 85` Red Ink

The worked companion intercepts in `I.301.8.648/1` (`pp. 48–49, 57, 60, 62, 64, 66, 68, 72–77, 79–80, 82–84, 86–87, 95–96, 100–102`) are enciphered in **`"Fortuna"`** (`17th Cavalry Division ↔ 12th Army Staff`), whose original Polish Cipher Bureau key sheet survives at **`I.301.8.631/5` p. 30 (folio `430`, Key Nr. `34`, solved by Lt. Jan Kowalewski on 31 March 1920 in 3 minutes)**. Reconstructed `"Fortuna"` decodes `81 / 81` benchmark letters on `p. 83` and explains the Polish clerk's aborted red-ink notes on `p. 85` (`76317 24245` → `63=о, 17=с, 24=е, 24=е` followed immediately by invalid `54, 50, 84, 02`), after which the analyst abandoned `p. 85` without drawing the standard red cancellation `X`.

## 3. Open Layer-1 Base Table (What Remains Needed for Full Plaintext)

The stripped Layer-2 pairs of `p. 85` (`43` distinct pairs across `88` slots, `20` singletons; dense `rows 0..4 × cols 0..6` plus lower-row extensions in cols `_0, _3, _4`) do not match any solved key in `I.301.8.631/1–5` (`485` pages) or public Soviet 1920–21 `cyphersolver` tables across all `100` shifts, and lie below unicity distance for single-message homophonic recovery. Finding a second `sub_m100(pos2)` intercept in the same 12th Army April 1920 net (e.g., in adjacent CAW–WBH `I.301.8.648` parts 2–3 or `I.301.8.666–672`) should collapse the remaining `43`-pair Layer-1 table to full Russian plaintext.
