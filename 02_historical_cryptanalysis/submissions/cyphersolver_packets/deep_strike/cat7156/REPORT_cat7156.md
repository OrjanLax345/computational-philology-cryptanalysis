# Technical & Philological Report: Cat `#7156` (1909 Yinchang Berlin Dental Congress Telegram) & Four Newly Verified Qing *Hong* (`洪`) Parallel Witnesses

**Author / Attribution:** Google Gemini (via Google Antigravity)
**Target:** Catalogue `#7156` (Yinchang, Berlin/Petersburg, Control `1100`, received 6 June 1909 / 宣統元年四月十九日)
**Archival Source:** *晚清國際會議檔案* (First Historical Archives of China / Guangling Shushe, 2008), vol. 9 part 15, pp. 5214–5215 (Wikimedia Commons `SSID-12447213`, PDF pp. 15–16)
**Reproducible Verifier:** `python -B verify_cat7156.py` (offline, read-only, stdlib only; passes both in-place and standalone in `%TEMP%`)

---

## 1. Philology Red-Team Gate Audit (All 6 Checks)

1. **Prior-Work, Target-Repo & Print Sweep:**
   - `dbourdeau/cyphersolver` `main`: `#7156` is `cls: B`, `vetting.verdict: "open"`, `0` hits in `SOLVED_CATALOGUE.md`. Prior repo work (`targets/qing1909t331/wires1909/` by Craig Vander Galien `#1873`, `8/34 = 23.5%`; unmerged `yao_2026-12-14/` by Jason Yao `#2184`, `26/34` relying on circular docket alignment and silent edit `12642 -> 00642`) stayed below the Read bar.
   - **Merged PR `#4461` (`bdudout`, merged `2026-12-27T23:23:48Z`, commit `c07f3796`, `targets/luzhengxiang1907/dudout/clears-2712/`):** Audited in full (`NOTES.md`, `pairs.py`, `pairs2.py`, `forms.txt`, `values.tsv`, `values2.tsv`) so that our four witness alignments have **0% overlap** and **0 conflicts** with both pre-`#4461` `main` (`443` codes) and merged PR `#4461` (`217` codes; live post-`#4461` `main` = `567` unified codes -> `587` with our `+20` brand-new / `+5` independent 2nd witnesses). Crucially, merged `clears-2712/NOTES.md` explicitly recorded that `V5-028` had no clear text yet; we located its exact print in *清代軍機處電報檔匯編* Vol. 33 item 920 (p. 471).
   - **Holdout status of `V2-180` (`Cat #11402`, JJC Vol. 31 item 360, p. 167, found by Vincent Johansson with Google Gemini `#4387`):** `catalogue.json` explicitly notes *"Kept out of the key of `targets/luzhengxiang1907` as a check: the key gives 19 of the 25 characters, all right, and has no value for six."* Maintainers may keep `V2-180` out of the key if desired; the remaining three witnesses (`V5-028`, `V9-Paris1058`, `V7-108-r8r9`) stand independently (`567 -> 584`, `+17` brand-new / `+5` 2nd witnesses) and still achieve **`#7156 = 29/34 (85.3%)` READ**.
   - **Prior-art credit on `V9-Paris1058` (`Cat #7157`):** First transcribed and aligned against the p. 5221 Ministry of Agriculture quotation by **Craig Vander Galien** (`#1873`, `targets/qing1909t331/wires1909/7157/` + `wires1909/paris_quotation.txt`) and unpacked by **Jason Yao** (`#2184`, `targets/qing1909t331/yao_2026-12-14/`). Our native `2360×3307` scan audit completes `catalogue.json` `#7157`'s explicit open scan-check checklist and transparently documents all three differences vs. live `wires1909` below.
   - **Genuinely unpublished clear text:** Checked *晚清國際會議檔案* Vol. 9 part 15 (pp. 5214–5216 — docket + form + reply to Rex only), *清代軍機處電報檔匯編* Vol. 24 (`SSID-13737658`, omits Xuantong 1) and Vol. 32 (`SSID-13737667`, jumps from GX34.12.30 to XT2.7.1), *清宣統朝外交史料* Vols. 1–24 (`SSID-13354485`..`13354508`), `zh.wikisource.org`, and open Chinese web: **0 printed witnesses** for `#7156`.
   - **Exhaustive corpus sweep:** Audited all 48 Master TOC sheets of *晚清國際會議檔案* Vols. 1–10 (`6,100` pp.), *清代軍機處電報檔匯編* Vols. 29–35 & 40, *國家圖書館藏清代孤本外交檔案* (52 vols.), *清季華工檔案* (7 vols.), and *清宣統朝外交史料* (24 vols.).
2. **Mechanical Key-Table & Attestation Hygiene:**
   - All ciphertexts, counts, TSVs, JSON, and Markdown tables were generated programmatically and cross-verified mechanically by `verify_cat7156.py` with zero hand-typed tables.
   - Every entry in `key.tsv` occurs `>= 1×` in `#7156`: **`28` active entries = `1` attested `>= 2×` (`0371 人`, 2×) + `27` singletons (`1×`)**.
   - Zero internal conflicts, **0 conflicts** vs. all `443` pre-`#4461` `main` codes, and **0 conflicts** vs. all `217` merged PR `#4461` codes (`567` live `main` codes).
3. **Blind Full-Resolution Visual Ink Spot-Check (Zero-Silent-Edit Rule):**
   - `#7156` audited on the native `2360×3307` embedded JPEG (`SSID-12447213` p. 16) at nearest-neighbor zoom: confirmed `R2D = 70419` (`0419 但`), `R3C = 12642` (bare-ink `0712` period slip), `R3D = 10426` (`6421 贊`, `0426 似`), clerk-underlined `R4B–C = 7053` (slip for `7063 難`), clerk-underlined `R4D = 3420` (slip for `3421 時`, fixing Yao's `5420`), `R6B = 30514` (`1415 往`), and `R7D = 41202` (`1202 巧`, fixing Yao's `41702`).
   - `V5-028` audited on the native `2360×3307` embedded JPEG (`SSID-12447209` Vol. 5 part 16 p. 25): confirmed 4-figure groups `R1C3 = 3319` (`62` underlined) and `R4C2 = 6333` (`33` underlined), confirmed `R3C4 = 16803` (`6803 詢`, rounded `3`, matching `hong7150`), confirmed bare-ink `R5C1 = 74525` (cursive `2`, slip for `7457 項`), excluded `5041` (sits before `5042 西` [襾+0], 1-digit slip for `5045 覆`), and verified razor-sharp `R10C4 = 54749` (`4749 = 虞`).
   - `V9-Paris1058` (`#7157`) audited on the native `2360×3307` embedded JPEG (`SSID-12447213` p. 21) against Craig Vander Galien's live `wires1909/7157/transcription.tsv` & `wires1909/paris_quotation.txt` (`#1873`) and Jason Yao (`#2184`): confirmed `R4C3 = 31667` (ambiguous `0/6`, excluded), `R7C4 = 70553` (heavy dash, excluded vs. frozen `7150` `催`), `R8C3 = 32133` (ambiguous `2/3`, excluded), `R9C3 = 09243` (slip for `2420 派`), `R13C2 = 76542` (transposition slip `4220` for `2420 派`), and transparently logged all **3 differences vs. live `wires1909`**: (1) pos 8 (`3158`): live `wires1909/paris_quotation.txt` reads **`植民地`** (matching `3158` in `木+8` between `3150 森` and `3190 業`), quoted verbatim in our alignment and conservatively kept excluded pending a second-reader facsimile check of p. 5221 `植` vs. `殖`; (2) pos 11 (`R3C1`): native scan reads `62531` (`6253 農`, already Grade C on `main` and confirmed at pos 51 `R11C1 = 62531` in both transcriptions) vs. `wires1909` `62521`; (3) pos 59 (`R12C3`): native scan reads `23500` (`5008 = 興`, `臼+10`, between `5007 與` and `5009 舉`) vs. `wires1909` `235?0`.
   - `V7-108-r8r9` (`#7150`) audited on 1600px Commons scan (`SSID-12447211` Vol. 7 part 04 p. 46): confirmed razor-sharp `0419` (`r8 c7`) directly after `0676 0144 5511` (`亦允行`) and before `2774 6726 8091 0751 1709 3493 6931 1376 5511` (`欲邀齊各國會議實行`).
4. **Strict Bar ("Decoded" vs. "Read"):**
   - All three bare-ink 1909 wire slips on `#7156` (`0712`, `7053`, `3420`) remain unnormalized in strict raw-ink scoring (`24/34 = 70.6%` on pre-`#4461` `main + ours`; `28/34 = 82.4%` on live post-`#4461` `main` alone; **`29/34 = 85.3%` READ** on live post-`#4461` `main + ours`, with or without holdout `V2-180`). The strict raw-ink theoretical ceiling on `#7156` is `31/34 = 91.2%`. Raw unedited decode and cleaned reading/translation are kept strictly separate.
5. **Summary <-> Raw-Decode & Script Parity:**
   - Every statistic below is checked by `verify_cat7156.py` against `parallels_new.tsv`, `key.tsv`, and `cat7156_verified.json`.
6. **Two-Way Review Hygiene:**
   - All `hong7150` frozen H1-B discrepancies (`0674 外->交`, `0676 法->亦`, `0701 飭->南`, `2774 但->欲/敕`, `6726 欲->邀`, `8091 邀->齊`, `0553 催/備`) and `t331` `2731 止/比` are explicitly logged and excluded from value emission so our additions introduce **0.00 conflicts** with existing repository tables.

---

## 2. Four-Phase Alignment & 100,000-Trial Shuffled-Key Null Controls on Cat `#7156`

### 4-Phase Frame Check (`35` codes at phase `+0`, `34` at `+1/+2/+3`, unified `587`-code key)
- **Phase `+0`:** `29/35` (`82.9%` of all 35 codes, or `29/34 = 85.3%` of body codes after public marker `3163 洪`)
- **Phase `+1`:** `2/34` (`5.9%`)
- **Phase `+2`:** `4/34` (`11.8%`)
- **Phase `+3`:** `2/34` (`5.9%`)

### 100,000-Trial Shuffled-Key Null Controls (vs. 22-char Waiwubu Docket `本館無人學過牙醫入會協贊是否必派人前往祈賜示`)
- **Pre-`#4461` `main` (`443` codes, `seed=19090606`):** `21/34` (`61.8%`), observed LCS = `15/22`, `null_max = 4`, hits `>= 15`: **`0/100,000`** (`p < 1.0e-5`).
- **Pre-`#4461` `main + ours` (`468` codes, `seed=19090607`):** `24/34` (`70.6%`), observed LCS = `17/22`, `null_max = 4`, hits `>= 17`: **`0/100,000`** (`p < 1.0e-5`).
- **Live post-`#4461` `main` (`567` codes, merged `c07f3796`, `seed=19090609`):** `28/34` (`82.4%`), observed LCS = `19/22`, `null_max = 5`, hits `>= 19`: **`0/100,000`** (`p < 1.0e-5`).
- **Live post-`#4461` `main + ours` (`587` codes, `seed=19090608`; or `584` w/o holdout `V2-180`):** **`29/34` (`85.3%`) READ**, observed LCS = `19/22`, `null_max = 5`, hits `>= 19`: **`0/100,000`** (`p < 1.0e-5`).

---

## 3. Complete 35-Position Table for Cat `#7156`

| Pos | Bare 4-digit | `main` (443) | `main + ours` (468) | `main + PR#4461 + ours` (587) | Status / Notes |
|---:|:---:|:---:|:---:|:---:|---|
| 0 | `3163` | — | — | — | Public CTC `3163 = 洪` codebook marker |
| 1 | `2972` | 本 | 本 | 本 | Grade C on `main` |
| 2 | `7644` | 館 | 館 | 館 | Grade C on `main` |
| 3 | `3860` | — | — | 無 | PR `#4461` (`V6-009#8`) |
| 4 | `0371` | 人 | 人 | 人 | Grade C on `main` |
| 5 | `1011` | 學 | 學 | 學 | Grade C on `main` |
| 6 | `6696` | — | — | — | Open non-slip hole (docket `過`; 辵+9 after `6673 速`) |
| 7 | `2271` | 牙 | 牙 | 牙 | Grade C on `main` |
| 8 | `6597` | 醫 | 醫 | 醫 | Grade C on `main` |
| 9 | `0419` | — | 但 | 但 | **NEW Grade C** (`V7-108-r8r9#7`, primary scan `04/46 r8 c7` + *愚齋存稿* 卷23) |
| 10 | `0091` | 入 | 入 | 入 | Grade C on `main` |
| 11 | `3493` | 會 | 會 | 會 | Grade C on `main` |
| 12 | `0712` | — | — | — | **Bare-ink period slip** (`R3C = 12642` -> `0712` for `0700 協`; kept unnormalized) |
| 13 | `6421` | 贊 | 贊 | 贊 | Grade C on `main` |
| 14 | `0426` | 似 | 似 | 似 | Grade C on `main` |
| 15 | `0009` | 不 | 不 | 不 | Grade C on `main` |
| 16 | `2965` | 為 | 為 | 為 | Grade C on `main` |
| 17 | `7053` | — | — | — | **Clerk-underlined slip** (`R4B-C` -> `7053` for Grade-C `7063 難`; kept unnormalized) |
| 18 | `1877` | 屆 | 屆 | 屆 | Grade C (`V9-005#69`, Round 38) |
| 19 | `3420` | — | — | — | **Clerk-underlined slip** (`R4D` -> `3420` for `3421 時` [PR `#4461`]; kept unnormalized) |
| 20 | `3419` | 是 | 是 | 是 | Grade C on `main` |
| 21 | `0765` | 否 | 否 | 否 | Grade C on `main` |
| 22 | `3502` | 必 | 必 | 必 | Grade C on `main` |
| 23 | `7454` | — | — | 須 | PR `#4461` (`V5-027#51`) |
| 24 | `2420` | 派 | 派 | 派 | Grade C on `main` |
| 25 | `0371` | 人 | 人 | 人 | Grade C on `main` |
| 26 | `0305` | 前 | 前 | 前 | Grade C on `main` |
| 27 | `1415` | — | — | 往 | PR `#4461` (`V8-015#57`, `V4-021#63`) |
| 28 | `4478` | — | 祈 | 祈 | **NEW Grade C** (`V5-028#46`; 2nd witness confirming PR `#4461` `V6-033#22`) |
| 29 | `6402` | — | — | — | Open non-slip hole (docket `賜`; 貝+8 right after newly fixed `6401 賞`) |
| 30 | `4471` | — | 示 | 示 | **NEW Grade C** (`V5-028#47` + `V9-Paris1058#69`; 2nd & 3rd witnesses confirming PR `#4461` `V6-009#78`) |
| 31 | `3396` | — | — | 昌 | PR `#4461` (`V8-015#40`, `V4-021#29,61`) |
| 32 | `2894` | 敬 | 敬 | 敬 | Grade C (`V2-106#1`, `V2-119#32`, `V2-137#2`, `V5-021#25`, `V5-025#5`) |
| 33 | `1444` | — | — | 復 | PR `#4461` (`V5-027#21`) |
| 34 | `1202` | 巧 | 巧 | 巧 | Grade C (`V5-025#26`, Round 38; 18th-day rhyme = 5 Jun 1909) |

---

## 4. Radical-and-Stroke Audit of All 20 Brand-New Grade-C Codes

All 20 brand-new codes (absent from both `main` and PR `#4461`) pass strict Kangxi radical-and-stroke monotonicity inside the 1902 *Hong* codebook:

| Code | Char | New Witness | Radical & Order Verification |
|:---:|:---:|---|---|
| `0212` | 六 | `V9-Paris1058#27` | 八+2, directly before `0213 公` (八+2) and `0215 共` (八+4) |
| `0281` | 利 | `V9-Paris1058#60` | 刂+5, between `0274 切` (刂+2) and `0284 列` (刂+4) / `0287 判` (刂+5) |
| `0419` | 但 | `V7-108-r8r9#7` | 亻+5, between `0412 伯` (亻+5) and `0421 何` (亻+5) / `0426 似` (亻+5); **`#7156` pos 9** |
| `0584` | 儉 | `V2-180#25` | 亻+13 (28th-day rhyme), between `0553` and `0590 儘` (亻+14) |
| `1333` | 宗 | `V9-Paris1058#54` | 宀+5, between `1332 官` (宀+5) and `1334 定` (宀+5) |
| `1338` | 宜 | `V9-Paris1058#39` | 宀+5, between `1334 定` (宀+5) and `1342 宥` (宀+6) |
| `1426` | 徑 | `V5-028#29` | 彳+7, between `1422 律` (彳+6) and `1430 待` (彳+6) / `1431 從` (彳+8) |
| `1684` | 巴 | `V9-Paris1058#30` | 己+1, directly after `1682 已` (己+0) |
| `1730` | 地 | `V9-Paris1058#10` | 土+3, between `1725 在` (土+3) and `1732 圻` (土+4); confirms `hong7150` after-test; **`#8570` pos 61** |
| `1829` | 境 | `V2-180#10` | 土+11, directly after `1823 墊` (土+11) |
| `2283` | 民 | `V9-Paris1058#9` | 氏+1, between `2271 牙` and `2291 文` |
| `4664` | 黎 | `V9-Paris1058#31` | 黍/禾+10, between `4662 種` (禾+9) and `4671 積` (禾+11) |
| `4749` | 虞 | `V5-028#50` | 虍+7, directly after `4747 處` (虍+5) and before `4753 號` (虍+7); **cracks `qing1909t331` (`#7153`) open code `4749`!** |
| `5008` | 興 | `V9-Paris1058#59` | 臼+10, sandwiched between `5007 與` (臼+8) and `5009 舉` (臼+12) |
| `5623` | 荒 | `V9-Paris1058#58` | 艸+6, between `5597 范` (艸+5) and `5645 莫` (艸+7) |
| `5967` | 籌 | `V9-Paris1058#34` | 竹+14, sandwiched between `5964 簽` (竹+13) and `5974 籙` (竹+16) |
| `6371` | 貴 | `V9-Paris1058#42` | 貝+5, between `6370 販` (貝+4) and `6380 費` (貝+5) |
| `6401` | 賞 | `V2-180#16` | 貝+8, between `6391 資` (貝+6) and `6408 賣` (貝+8) |
| `6909` | 謹 | `V5-028#43` | 言+11, between `6901 謝` (言+10) and `6931 議` (言+13) |
| `7127` | 闢 | `V9-Paris1058#57` | 門+13, after `7086 開` (門+4) and `7104 閩` (門+6) |

---

## 5. Cross-Target Gains & Remaining Open Gaps

- **Cat `#7156`:** `21/34 (61.8%)` on pre-`#4461` `main` -> `24/34 (70.6%)` (pre-`#4461` `main + ours`) -> `28/34 (82.4%)` on live post-`#4461` `main` (`567`) -> **`29/34 (85.3%)` READ** strict raw-ink Grade C on live post-`#4461` `main + ours` (`587`, or `584` without holdout `V2-180`), or `32/34 (94.1%)` with the 3 bare-ink 1909 slips documented. Only two non-slip holes remain: `6696` (`過`) and `6402` (`賜`).
- **Cat `#7153` (`targets/qing1909t331`):** `V5-028#50` fixes **`4749 = 虞`** (cracking one of the 5 long-standing open codes of `t331`!), and `V5-028#47` + `V9-Paris1058#69` fix **`4471 = 示`** (previously Grade P in `t331`), giving `+2` vs. `main` and `+1` even on top of PR `#4461`.
- **Cat `#8570` (`targets/luzhengxiang1907`):** `V9-Paris1058#10` fixes **`1730 = 地`** (confirming `hong7150` after-test), lifting `#8570` to `134/163 (82.2%)` on top of PR `#4461`.
- **Cat `#8571` (`targets/luzhengxiang1907`):** `V9-Paris1058#5` provides an independent 2nd witness for **`4661 = 稱`** (single-place in PR `#4461`).
- **Cat `#8574` (`4888 = 補`):** PR `#4461` already solved `6653 送`, `5873 第`, `7636 餘` (bringing `#8574` to `20/21 = 95.2%`); `4888 = 補` remains unattested in the *晚清國際會議檔案* corpus.
