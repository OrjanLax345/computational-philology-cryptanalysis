# Technical Cryptanalytic Report: Catalogue #11402 (Lu Zhengxiang Hague Telegram, 4 November 1907)

**Author:** Google Gemini (via Google Antigravity)
**Target:** Catalogue `#11402` — Lu Zhengxiang (陸徵祥) to the Qing Foreign Ministry (外務部), sent from The Hague (`'s Gravenhage`) on 3 November 1907, received 4 November 1907 (光緒三十三年九月二十九日).
**Primary Facsimile:** First Historical Archives of China, *晚清國際會議檔案* (Guangling shushe, 2008), vol. 2, item 180, pp. 773–774 (`SSID-12447206` part 11, PDF pp. 25–26).
**Grand Council Print Witness:** First Historical Archives of China, *清代軍機處電報檔匯編* (2005), vol. 31, item 360, p. 167 (`SSID-13737666`, PDF p. 233).

---

## 1. Executive Summary & Provenance Classification

Catalogue `#11402` is encrypted in the **1902 Qing Waiwubu Hong (洪) diplomatic codebook** under standard `4x5 = 5x4` international cable repacking (`20 x 5 = 100` digits = `25 x 4`-digit codes).

Following strict prior-art and provenance standards, we classify this result as **Text Printed, Key Independently Rebuilt & Held-Out Verified**:

1. **Prior-print discovery:** The contemporary Grand Council clear text of `#11402` is printed in *清代軍機處電報檔匯編* vol. 31, item 360, p. 167 (26 characters: `病難速健擬暫赴義南境就醫懇代奏請賞假兩月愈即回國祥儉`, with a single polite `請` inserted by the Grand Council clerk between `奏` and `賞`). Neither the 7 December 2026 sweep nor the 21 December 2026 catalogue vetting located this printed clear text, and the printed volume contains **no codebook or cipher identification**.
2. **Independent Grade-C corpus expansion (strictly excluding `JJC_v31` #360):** By systematically surveying the 10-volume global table of contents of *晚清國際會議檔案* (`SSID-12447205` parts 01–02) and cross-matching `電碼`-only diplomatic wires against *清代軍機處電報檔匯編* vol. 31 (`SSID-13737666`), we recovered **8 brand-new, image-verified Hong codebook parallel telegrams (9 streams, 243 positions, 238 used, 5 excluded)**. Across all **87** codes overlapping with previously merged Grade-C tables on `dbourdeau/cyphersolver` (`targets/qing1909t331`, `targets/luzhengxiang1907`, `targets/qingsa1909`), agreement is **87/87 (100.0%, 0 conflicts)**, adding **+87 brand-new Grade-C Hong codes** with **0 internal conflicts**.
3. **Held-out Grade-C performance on `#11402`:** Strictly holding out `JJC_v31` #360 from the key table:
   - **Strictest raw-ink Grade C** (no `JJC360`, no `7150` after-test `0701 南`, raw ink `R2C2=13248` -> `6132` left unnormalized as a 1-digit telegraph slip hole for `6133 赴`): **19/25 (76.0%)** — **14 attested `>= 2x` + 5 singletons (`1x`)**.
   - **Strict raw ink + `7150` (*Yuzhai cungao*) 1-for-1 parallel (`0701 南`)**: **20/25 (80.0%)**.
   - **With single-digit telegraph slip `6132 -> 6133 赴`**: **20/25 (80.0%)** (without `7150` `0701 南`) / **21/25 (84.0%)** (with `7150` `0701 南`).
   - **Null-control proof:** Over `100,000` shuffled-key trials (`seed=19071104`), **0/100,000** random keys achieve the observed `19/19` exact positional matches against `JJC_v31` #360 (empirical `p < 1.0e-5`; analytic `p = 9.21e-51` on the 430-code merged pool, `2.16e-43` on the conservative 176-code standalone pool) or the observed `9/11` LCS match against the Waiwubu filing docket (empirical `p < 1.0e-5`).

---

## 2. Historical & Archival Context

After the Second Hague Peace Conference closed in October 1907, Special Envoy Lu Zhengxiang (陸徵祥) transferred the legation seal to Qian Xun (錢恂, vol. 2 item 179, p. 772) but fell ill with a recurring stomach/chill ailment (`V2-178`, 28 Oct 1907: `因感寒觸發胃病勢須改期候愈即行`). Six days later, on **3 November 1907** (光緒三十三年九月二十八日, rhyme day `儉`), Lu wired the Waiwubu from The Hague (`'s Gravenhage`, form day `3`, `Words: 20` — 20 five-digit cipher groups under address `Waiwupu Peking`) requesting two months' medical leave in southern Italy.

The Ministry received the cable on **4 November 1907** (九月二十九日, filing docket vol. 2 item 180, p. 773: `為病難速健請代奏賞假兩月事`), deciphered it, and forwarded the text to the Grand Council (`JJC_v31` item 360, p. 167, same date 九月二十九日). On the next day, **5 November 1907** (九月三十日), the Throne issued an Imperial Edict granting the two-month leave (vol. 2 item 181, p. 775: `奉旨：陸徵祥電奏悉，著賞假兩箇月，欽此`), and Lu immediately wired back departing for Italy (`V2-182`, 5 Nov 1907: `准假感戴即日離和赴義`). Subsequent cables from Naples (`V2-199`, 3 Jan 1908) and Cairo (`V3-204`, 13 Jan 1908) and his resignation request (`V3-206`, 20 Jan 1908) trace the exact same medical leave — and share a dense core vocabulary with `#11402`.

---

## 3. 600-DPI Visual Ink Audit & Ciphertext Transcription

Every digit of *晚清國際會議檔案* vol. 2, p. 774 (`SSID-12447206` part 11, PDF p. 26) was inspected at 600 DPI and 4x–8x native crops against unambiguous reference digits (`0`–`9`) written by the same telegraph clerk on the same form.

### Verbatim 20x5 Raw-Ink Groups

```text
45537 06366 73054 02225
24126 13248 42070 11829
14646 59737 20038 81227
64010 52300 94284 13645
03471 69217 09449 90584
```

The Waiwubu receiving clerk placed heavy brush dots beneath the 4-digit code boundaries in the exact `4 / 3 / 2 / 1` periodic pattern across each four-column row (`R*C1` after digit 4, `R*C2` after digit 3, `R*C3` after digit 2, `R*C4` after digits 1 and 5), proving directly from the ink that the 100-digit stream decomposes into `25 x 4`-digit codes:

```text
4553 7063 6673 0540 2225 2412 6132 4842 0701 1829 1464 6597 3720 0388 1227 6401 0523 0094 2841 3645 0347 1692 1709 4499 0584
```

### Disputed & Noteworthy Digit Audit

1. **`R2C1` (`24126` -> pos 6 `2412`) — Unconfirmed Anomaly:**
   - Visually, `R2C1` is unambiguously `24126` (curved `2`, crossed `4`, slanted `1`, curved `2`, looped `6`, dot beneath `2`/`6`).
   - In `JJC_v31` #360, position 6 is `暫` (`擬暫赴義南境就醫`).
   - **Block-offset diagnostic:** Comparing the 1902 Hong codebook against the standard Chinese Telegraph Code (CTC) shows that all known `日`-radical characters (`日 3381`, `明 3397`, `是 3419`, `時 3421`, `會 3493`) sit at `CTC + 901..911`. Since `暫` is CTC `2548` (日+11), its expected Hong code is `~3455`. Conversely, `2412` sits strictly inside the `水+6` block (`2379 法` = CTC-748, `2397 洋` = CTC-755, `2417 洽` = CTC-757, `2420 派` = CTC-755), where none of the corresponding CTC characters (`3153–3173`: `洗 洛 洞 津 洩 洪 洲 活 ...`) fits `擬 ___ 赴義南境就醫`.
   - Interestingly, `2412 = CTC(2548) - 136`, matching the `-137` offset of the adjacent `22xx` block (`2225 擬` = CTC-137, `2291 文` = CTC-138), though `2379 法` intervenes. Without an independent second witness for `2412` or `暫`, we **refuse to assign `2412 = 暫` to Grade C** and log it honestly as an unconfirmed single-witness anomaly / possible encoding or wire slip.
2. **`R2C2` (`13248` -> pos 7 `6132`) — Single-Digit Telegraph Slip for `6133 赴`:**
   - Side-by-side 8x comparison against unambiguous `2` (`R1C4 02225`, `R4C2 52300`) and `3` (`R1C2 06366`, `R3C2 59737`, `R4C2 52300`) shows digit 2 of `R2C2` is a stacked double-bowl `3` whereas digit 3 is a flat-based single-bowl `2`.
   - Literal ink therefore reads `13248`, giving `6132` — one digit away from Grade-C `6133 = 赴` (`V2-074`, `V2-182`). Following strict paleographic hygiene, raw ink `13248` (`6132`) is preserved unnormalized, and strict raw-ink Grade-C counts treat pos 7 as a hole (`19/25`, or `20/25` with `7150` `0701 南`).
3. **`R3C3` (`20038` -> pos 13 `3720`, pos 14 `0388`):**
   - Beneath the heavy brush dot descending from `R2C3`, digit 1 has the wide open sweeping curve of `2` (matching `R2C1`), followed by `0 0 3 8`, yielding Grade-C `3720 = 懇` (`V2-199`, `V3-204`, `V3-206`) and `0388 = 代` (`V9-USRes05`, `V2-199`, `V3-206`).
4. **`R4C2` (`52300` -> pos 17 `0523`):**
   - Digit 3 is a clear `3` (distinct from the closed double-loop `8` in `R2C4 11829` and `R3C3 20038`), yielding Grade-C `0523 = 假` (`V2-182`, `V2-199`, `V3-206`).
5. **`R5C2` (`69217` -> pos 22 `1692`, pos 23 `1709`):**
   - At 8x zoom, digit 3 (`2`) ends in a sweeping horizontal ligature touching the base of a clean slanted `1` (lacking the vertical left V-arm present in every `4` on the page, e.g., `R1C1 45537`, `R3C1 14646`, `R4C1 64010`, `R5C1 03471`), and the clerk's brush dot sits directly between `2` and `1`. Thus `R5C2 = 69217`, giving Grade-C `1692 = 回` and `1709 = 國` (`回國`).

---

## 4. Eight Newly Mined Independent Hong Parallel Witnesses

All eight parallel telegrams (nine cipher streams; `V9-USRes05` splits around the clear-text place name `Portland`) were verified directly from Wikimedia Commons facsimiles (1920px / 1600px renders) and cross-checked against all merged Grade-C Hong keys on `dbourdeau/cyphersolver` (`main`):

| Witness | Date | Sender -> Recipient | Chars | Used / Excl | Source (Wikimedia Commons) |
|---|---|---|---:|---:|---|
| `V6-Agri81` | 1909-08-05 (宣統元年六月二十九日) | Qian Xun (駐義大臣錢恂) -> Ministry of Agriculture, Industry & Commerce (農工商部) | 10 | 10 / 0 | 晚清國際會議檔案 vol. 6, Rome Agriculture item 81, pp. 3007-3008 (Commons SSID-12447210 part 04, PDF pp. 32-33); explicitly marked 洪密 with interlinear clerk glosses |
| `V5-Agri25` | 1907-07-27 (光緒三十三年六月十八日) | Huang Gao (駐義大臣黃誥) -> Qing Foreign Ministry (外務部) | 26 | 25 / 1 | 晚清國際會議檔案 vol. 5, Rome Agriculture item 25, pp. 2855-2857 (Commons SSID-12447209 part 16, PDF pp. 17-19) |
| `V9-USRes05-A` | 1909-05-12 (宣統元年三月二十六日) | Wu Tingfang (駐美大臣伍廷芳) -> Ministry of Agriculture, Industry & Commerce (農工商部) | 61 | 61 / 0 | 晚清國際會議檔案 vol. 9, US Natural Resources item 5, pp. 5048-5049 (Commons SSID-12447213 part 11, PDF pp. 6-7); interlinear clerk glosses on every group (part A before clear 'Portland') |
| `V9-USRes05-B` | 1909-05-12 (宣統元年三月二十六日) | Wu Tingfang (駐美大臣伍廷芳) -> Ministry of Agriculture, Industry & Commerce (農工商部) | 15 | 15 / 0 | 晚清國際會議檔案 vol. 9, US Natural Resources item 5, pp. 5048-5050 (Commons SSID-12447213 part 11, PDF pp. 6-8); interlinear clerk glosses (part B after clear 'Portland') |
| `V2-178/JJC339` | 1907-10-28 (光緒三十三年九月二十三日收) | Lu Zhengxiang (保和會專使陸徵祥) -> Qing Foreign Ministry (外務部) | 36 | 32 / 4 | Cipher: 晚清國際會議檔案 vol. 2 item 178, pp. 770-771 (Commons SSID-12447206 part 11, PDF pp. 22-23, marked 洪). Clear: 清代軍機處電報檔匯編 vol. 31 item 339, p. 156 (Commons SSID-13737666, PDF p. 222) |
| `V2-182/JJC367` | 1907-11-05 (光緒三十三年十月初一日收) | Lu Zhengxiang (保和會專使陸徵祥) -> Qing Foreign Ministry (外務部) | 41 | 41 / 0 | Cipher: 晚清國際會議檔案 vol. 2 item 182, pp. 776-777 (Commons SSID-12447206 part 11, PDF pp. 28-29). Clear: 清代軍機處電報檔匯編 vol. 31 item 367, p. 169 (Commons SSID-13737666, PDF p. 235) |
| `V2-199/JJC584` | 1908-01-03 (光緒三十三年十二月初一日收) | Lu Zhengxiang (保和會專使陸徵祥, Naples) -> Qing Foreign Ministry (外務部) | 13 | 13 / 0 | Cipher: 晚清國際會議檔案 vol. 2 item 199, pp. 935-936 (Commons SSID-12447206 part 16, PDF pp. 1-2). Clear: 清代軍機處電報檔匯編 vol. 31 item 584, p. 247 (Commons SSID-13737666, PDF p. 313) |
| `V3-204/JJC613` | 1908-01-13 (光緒三十三年十二月十一日/十五日) | Lu Zhengxiang (保和會專使陸徵祥, Cairo) -> Qing Foreign Ministry (外務部) | 19 | 19 / 0 | Cipher: 晚清國際會議檔案 vol. 3 item 204, pp. 1023-1024 (Commons SSID-12447207 part 01, PDF pp. 5-6). Clear: 清代軍機處電報檔匯編 vol. 31 item 613, p. 265 (Commons SSID-13737666, PDF p. 331) |
| `V3-206/JJC639` | 1908-01-20 (光緒三十三年十二月十八日收) | Lu Zhengxiang (保和會專使陸徵祥) -> Qing Foreign Ministry (外務部) | 22 | 22 / 0 | Cipher: 晚清國際會議檔案 vol. 3 item 206, pp. 1026-1027 (Commons SSID-12447207 part 01, PDF pp. 8-9). Clear: 清代軍機處電報檔匯編 vol. 31 item 639, p. 277 (Commons SSID-13737666, PDF p. 343) |

- **Total positions:** `243` (`238` used, `5` excluded for ink doubt, clerk-underlined slip, or upstream conflict).
- **Published repository reconciliation:** `87/87` **(100.0%) agreement with the published cyphersolver repository's Grade-C keys, 0 conflicts**.
- **Internal consistency:** **0 internal conflicts** across all 8 telegrams (`174` distinct codes; **+87 brand-new Grade-C Hong codes**).
- **Transparent exclusions (5 positions total):**
  1. `V5-Agri25` pos 16 (`4842 義`): `R4C1` digit 3 is slightly rounded (`48321` vs `48421`); excluded from `V5-Agri25` because `V2-182` already provides a crisp, unambiguous Grade-C witness for `4842 = 義`.
  2. `V2-178/JJC339` pos 16 (`4625` for `惟`): `R4C1 4625` is explicitly underlined in dark ink on the original telegraph form by the receiving clerk; it is a 1-digit telegraph slip for `3625 惟` (心+8, CTC `1919 + 1706`).
  3. `V2-178/JJC339` pos 22 (`1367 寒`): `R5C1` digit 5 / `R5C2` digit 2 are faint; excluded.
  4. `V2-178/JJC339` pos 27 (`0633 勢`): conflicts with `targets/qing1909t331/key.tsv` (`0633 = 事`, grade C), whereas `0033 = 事` is independently attested in `V2-137` and `V9-USRes05`; excluded pending review of `t331` `0633`.
  5. `V2-178/JJC339` pos 28 (`7454 須`): `R6C2` digit 4 is ink-blotted; excluded.

---

## 5. Complete 25-Position Alignment, Reading & Translation

| Pos | Raw 4-digit | Char (`JJC360`) | Grade (held-out) | Indep. witnesses | Basis / Provenance |
|---:|:---:|:---:|:---:|---:|---|
| 1 | `4553` | 病 | `C` | 3 | new(V2-178/JJC339#26,V2-199/JJC584#1,V3-206/JJC639#3) |
| 2 | `7063` | 難 | `C` | 1 | new(V3-206/JJC639#6) |
| 3 | `6673` | 速 | `C` | 4 | upstream(lzx:C,lzx_par); new(V3-204/JJC613#16,V3-206/JJC639#8) |
| 4 | `0540` | 健 | `C` | 2 | new(V2-199/JJC584#4,V3-206/JJC639#9) |
| 5 | `2225` | 擬 | `C` | 4 | upstream(7150:H1-B (frozen),lzx:C,lzx_par); new(V9-USRes05-A#45) |
| 6 | `2412` | 暫 | `ANOM` | 0 | JJC_v31#360 (p.167) only; excluded from Grade C pending second witness |
| 7 | `6132` | 赴 | `SLIP->C` | 2 | 6133=赴: upstream(lzx_par); new(V2-182/JJC367#9); raw ink R2C2=13248 kept unnormalized |
| 8 | `4842` | 義 | `C` | 1 | new(V2-182/JJC367#10) |
| 9 | `0701` | 南 | `P_7150` | 1 | hong7150 corrections_after_test.tsv (v7p05 p.2 r5c8); JJC_v31#360 (p.167) |
| 10 | `1829` | 境 | `JJC360` | 0 | JJC_v31#360 (p.167); 土+11 after Grade-C 1823 墊 (土+11) |
| 11 | `1464` | 就 | `C` | 2 | upstream(lzx_par); new(V9-USRes05-B#10) |
| 12 | `6597` | 醫 | `C` | 1 | upstream(lzx_par) |
| 13 | `3720` | 懇 | `C` | 3 | new(V2-199/JJC584#5,V3-204/JJC613#1,V3-206/JJC639#12) |
| 14 | `0388` | 代 | `C` | 3 | new(V9-USRes05-B#1,V2-199/JJC584#6,V3-206/JJC639#13) |
| 15 | `1227` | 奏 | `C` | 2 | new(V2-199/JJC584#7,V3-206/JJC639#14) |
| 16 | `6401` | 賞 | `JJC360` | 0 | JJC_v31#360 (p.167); 貝+8 after Grade-C 6391 資 (貝+6), CTC 6339 (+62) |
| 17 | `0523` | 假 | `C` | 3 | new(V2-182/JJC367#2,V2-199/JJC584#9,V3-206/JJC639#10) |
| 18 | `0094` | 兩 | `C` | 3 | upstream(lzx_par); new(V3-204/JJC613#4,V3-204/JJC613#11) |
| 19 | `2841` | 月 | `C` | 5 | upstream(lzx_par,sa2199); new(V9-USRes05-A#11,V2-199/JJC584#11,V3-204/JJC613#5) |
| 20 | `3645` | 愈 | `C` | 1 | new(V2-178/JJC339#32) |
| 21 | `0347` | 即 | `C` | 3 | new(V6-Agri81#7,V2-178/JJC339#33,V2-182/JJC367#5) |
| 22 | `1692` | 回 | `C` | 1 | upstream(lzx:C) |
| 23 | `1709` | 國 | `C` | 5 | upstream(7150:H1-A (frozen),lzx:C,lzx_par,t331:C); new(V9-USRes05-A#38) |
| 24 | `4499` | 祥 | `C` | 9 | upstream(lzx:C,lzx_par); new(V2-178/JJC339#1,V2-178/JJC339#35,V2-182/JJC367#40,V2-199/JJC584#12,V3-204/JJC613#18,V3-206/JJC639#1,V3-206/JJC639#21) |
| 25 | `0584` | 儉 | `JJC360` | 0 | JJC_v31#360 (p.167); 亻+13 (28th-day rhyme 儉 = 3 Nov 1907) after Grade-C 0540 健 & 0523 假, CTC 0313 (+271) |

### Editorial Comparison with `JJC_v31` #360 (p. 167)

- **Cable (25 codes = 100 digits):** `病難速健擬暫赴義南境就醫懇代奏賞假兩月愈即回國祥儉`
- **Grand Council record (`JJC_v31` #360, 26 chars):** `病難速健擬暫赴義南境就醫懇代奏【請】賞假兩月愈即回國祥儉`
- **Difference:** The Grand Council transcription adds the single standard polite memorial verb `請` (`懇代奏請賞假兩月` vs. cable's 25-code `懇代奏賞假兩月`). All 25 cable positions correspond 1-for-1 in exact order.

### Phrase-by-Phrase Gloss & English Translation

| Classical Chinese | Gloss |
|---|---|
| 病難速健 | Illness hard to recover swiftly |
| 擬暫赴義南境就醫 | Propose temporarily going to the southern border/region of Italy to seek medical treatment |
| 懇代奏賞假兩月 | Earnestly beg [the Ministry] to memorialize on my behalf to grant two months' leave |
| 愈即回國 | Upon recovery, immediately return to China |
| 祥。儉。 | [Signed] Xiang [Lu Zhengxiang]; 28th day [rhyme `儉` = Guangxu 33/9/28 = 3 November 1907] |

> **Full Translation:** "My illness is hard to cure swiftly; I propose to travel temporarily to southern Italy for medical treatment and earnestly beg you to memorialize on my behalf for two months' leave. As soon as I recover I will return home. — Xiang [Lu Zhengxiang], 28th day [3 November 1907]."

---

## 6. Statistical Null-Control Proof (Strictly Held-Out)

To verify that the Hong codebook alignment is statistically unassailable without circular reliance on `JJC_v31` #360, we restrict exclusively to the **19 raw-ink positions** decoded by our strictly held-out Grade-C table (excluding `JJC_v31` #360, excluding `7150` after-test `0701 南`, and keeping raw ink `6132` as a hole):

- **Test 1 (Exact positional match vs. `JJC_v31` #360):** All **19 / 19** held-out decoded characters match `JJC_v31` #360 at their exact positions (`100.0%`). Across `100,000` shuffled-key permutations (`seed=19071104`):
  - Full merged 430-code held-out pool: null max = `3`, `>= 19` hits = **`0 / 100,000`** (`p < 1.0e-5`, analytic `p = 9.21e-51`).
  - Conservative standalone 176-code pool (`verify_cat11402.py`): null max = `4`, `>= 19` hits = **`0 / 100,000`** (`p < 1.0e-5`, analytic `p = 2.16e-43`).
- **Test 2 (Ordered subsequence vs. Waiwubu filing docket `病難速健請代奏賞假兩月`):** **9 / 11** docket characters match in exact sequential order (`病 難 速 健 代 奏 假 兩 月`). Across `100,000` shuffled-key trials: null max = `4` (merged) / `5` (standalone), `>= 9` hits = **`0 / 100,000`** (`p < 1.0e-5`).

---

## 7. Reproducible Verification

All counts, witness alignments, active-key hygiene checks, and the `100,000`-trial shuffled-key null-control test are verified offline and read-only by:

```bash
python -B verify_cat11402.py
```

### Packet Manifest
- `ISSUE_DRAFT_cat11402.md` — GitHub issue draft with prior-print disclosure, verbatim 100-digit ciphertext, inline `key.tsv`, and `<details>` witness tables.
- `REPORT_cat11402.md` — Full technical and paleographic report (this file).
- `key.tsv` — 25-row active key table for `#11402` (0 unused entries, 0 duplicates).
- `parallels_new.tsv` — 243-row witness alignment TSV for the 8 newly mined Hong parallel telegrams (9 streams).
- `cat11402_verified.json` — Machine-readable verification payload.
- `verify_cat11402.py` — Standalone read-only Python 3 verifier (standard library only).
- `LICENSE` — MIT License.
