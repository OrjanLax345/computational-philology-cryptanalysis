# Catalogue #12033 — General Staff Code Telegrams to Madrid (Nov–Dec 1917)

**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (`LICENSE`)  
**Archive:** NARA, RG 242, T1022, roll 797 (NAID 336550057)  
**Target Frames (11/11 transcribed directly from high-res scans):** `1121, 1127, 1129, 1131, 1135, 1139, 1152, 1157, 1159, 1165, 1169`  
**Verdict:** `ESCALATE_TO_DEEP_STRIKE` (Priority: **HIGH**, hook: `structural_law`)

---

## 1. Executive Summary

All 11 frames of Catalogue #12033 were downloaded directly from NARA (uncompressed TIFFs, SHA-256 recorded in `cat12033_verified.json`) and transcribed in full from high-resolution crops (`670` total tokens: `652` clean 5-digit groups = **`634` body tokens + `9` opening `58585` indicators + `9` closing `200xx/210xx` serials**, plus `18` gutter-clipped or 6-digit anomaly tokens explicitly logged in `cat12033_groups.tsv`).

Plaintext has not yet been recovered (no codebook is held locally for the Green main *Satzbuch* / SB2–SB9 Madrid variants), **but three concrete cryptanalytic breakthroughs emerged** that warrant a full Tier-2 Deep Strike:

1. **Superencipherment cracked on frame 1169 (4 Dec 1917, `B 41964` / `Nr. 690`):** Shifting digit 1 by **`-3 mod 10`** (i.e., `+3 mod 10` applied at encipherment) turns `1/38` raw exact hits into **`13/38` exact hits (`34.2%`)** and **`38/38` (`100%`) page hits** against frames 1121–1165 (`14216→84216`, `24878→94878`, `12816→82816`, `69124→39124` ×2, `62770→32770`, `44522→14522`, `41931→11931`, `93154→63154`, `39643→09643` ×2, `42168→12168`, `41059→11059`). Indicator `58585` and closing serial `21066` remain unshifted.
2. **Highly significant *Satzbuch* page-block law on `(d2, d4, d5)`:** Across all `634` normalized body tokens, digit 2 is **strictly forbidden to be `0` (`0/634`)**. Pairs `(d1, d3)` behave as 2-digit line numbers (`00–99`) while triples `(d2, d4, d5)` span only **`202` distinct 3-digit pages** in `[111..989]`. In a 2,000-trial Monte Carlo test against 202 uniform draws from `[100..999]`:
   - Adjacent page gaps (`p[i+1] - p[i] == 1`): **observed `87` vs. null mean `45.2`** (`p < 0.0005`).
   - 10-page `(d2, d4)` cells with `≥ 5` distinct pages: **observed `13` vs. null mean `4.6`** (`p < 0.0005`).
   - Fourteen tight contiguous runs (`128..136`, `415..423`, `637..645`, `350..356`, `700..705`, `922..927`, `984..989`, `174..178`, `268..272`, `543..547`, `943..947`, `159..162`, `210..213`, `476..479`) account for nearly half of all active pages — classic block pagination of the Green main *Satzbuch* (`SB2–SB9`).
   - Frame `1121` (`Pol. 20577`, 2 Nov 1917, `179` clean body groups) shares **`84/107` pages** with the remaining frames (expected random `21.3`), and shows an intriguing shift signal (`18` exact hits at `d1+1` vs. `12` at `d1+0`) that Tier-2 should test for partial or split-key superencipherment.
3. **Rich Check 1 companion harvest on roll 797 (all 1,176 OCR frames swept):**
   - **4 additional `58585` telegrams** in the same roll: `f1112` (27 Oct, `Nr. 669`, serial `20003`, `11/14` page hits), `f1117` (30 Oct, serial `20010`, shares `33454 79244 19687` with `f1112`), `f1119` (31 Oct, `Nr. 672`, exact OCR hits `42381`, `24819`), and `f1123` (3 Nov, `Nr. 674`, serial `20028`, `6/7` body page hits).
   - **Duplicate exposure:** `f1170` is a second photograph of `f1169`.
   - **Shared running dispatch counter with the `7777` code:** `58585` closing serials `20003, 20010, 20028, 20038, 20046, 20052, 20090, 21011, 21021, 21043, 21048, 21066` insert a fixed `0` in digit 3 to encode the exact same Madrid dispatch counter (`2003..2166`) carried unpadded by companion `7777` dispatches (`f1114=2002`, `f1133=2049`, `f1137=2076`, `f1147=2105`, `f1167=2149`).
   - **Neighboring `f1154` and `f1155` are distinct messages in opposite directions (not a crib pair):** `f1154` is an **incoming** German plaintext report *from* Madrid (`aus nr 285 Madrid w 142 21/11 22.30`, signed `Militärattache Madrid 4192`, stamped **`40686 B`**), whereas `f1155` (`Nr. Pol. 21047`, stamped **`40725`**) is a separate **outgoing** 102-group `4565` dispatch *from* Sektion Politik Berlin (`v. Hülsen`) *to* the military attaché in Madrid. The faint codegroups visible behind the text of `f1154` are ink bleed-through from `f1155` on the reverse/next sheet. Routing markers `/4565/` and `/3454/` handwritten on cover sheets of `f1127–f1169` are separate from the `58585` codebook (`0/166` exact overlap with `4565`, `21.7%` random page overlap).

---

## 2. Corpus & Structural Summary

| Frame | Date | Ref / Nr | Total | Clean 5d | Body | Opening | Closing |
|---:|---|---|---:|---:|---:|---|---|
| 1121 | 1917-11-02 | Pol. 20577 / B 37969 | 180 | 179 | 179 | `34320` | `230901` (`ANOMALY_6D`) |
| 1127 | 1917-11-04 | Pol. 20627 / B 38204 III (Nr. 675) | 21 | 21 | 21 | `04157` | `23924` |
| 1129 | 1917-11-08 | B 38571 III (87w) | 74 | 71 | 69 | `58585` (`..85`) | `20046` |
| 1131 | 1917-11-06 | B 38572 III / KZ 65724 (Nr. 677) | 21 | 20 | 18 | `58585` | `20038` |
| 1135 | 1917-11-10 | B 38748 III / KZ 66170 (Nr. 679) | 45 | 41 | 39 | `58585` (`..85`) | `20052` |
| 1139 | 1917-11-16 | B 39591 / KZ 67555 (Nr. 681) | 47 | 46 | 44 | `58585` | `20090` |
| 1152 | 1917-11-21 | B 40288 / KZ 68852 (Nr. 683) | 25 | 23 | 21 | `58585` | `21011` |
| 1157 | 1917-11-23 | B 40750 (int. 638) | 70 | 64 | 62 | `58585` | `21021` |
| 1159 | 1917-11-25 | B 41177 / KZ 70266 | 82 | 82 | 80 | `58585` | `21043` |
| 1165 | 1917-11-30 | B 41434 (int. 845) | 65 | 65 | 63 | `58585` | `21048` |
| 1169 | 1917-12-04 | B 41964 / KZ 72072 (Nr. 690) | 40 | 40 | 38 | `58585` | `21066` |

*(Teleprinter strips on frames 1129–1165 print a horizontal bar over `7` to distinguish it from `1`. In `f1121` row 14, `75793` is struck through and corrected to `81162`, matching row 16; in row 16, `4832784217` is typed unspaced and split cleanly into `48327 84217`. In `f1159` row 10, `33224` is handwritten below a garbled group.)*

### Top Repeated Groups (Normalized `f1169`)
- `88171` (page `871`, line `81`): 8× across 5 frames (`1129, 1139, 1157, 1159, 1165`)
- `02416` (page `216`, line `04`): 6× (`1129, 1131, 1135, 1159`) — 4-gram **`02416 14522 82816 81275`** repeats across **`1135` (1×) and `1159` (2×)** (`1152` contains only the 2-gram `82816 81275` preceded by `29380`; `1131` has `02416 14522 84216`).
- `11931` (page `131`, line `19`): 6× (`1129, 1135, 1157, 1169`)
- `14522` (page `422`, line `15`): 6× (`1131, 1135, 1159, 1165, 1169`)
- `12168` (page `268`, line `11`): 5× (`1129, 1131, 1135, 1157, 1169`)
- `14817` (page `417`, line `18`): 5× (`1129, 1135, 1139, 1159`)
- `82816` (page `216`, line `88`): 5× (`1135, 1152, 1159, 1169`)

---

## 3. Recommended Tier-2 Deep-Strike Plan

1. Transcribe `f1112, f1117, f1119, f1123` (and sweep October frames `f1055–f1111` + roll 796) to expand the `58585` corpus beyond `700+` body groups.
2. Map the 14 contiguous `(d2, d4, d5)` page runs against the Green main *Satzbuch* / `SB2–SB9` pagination tables and test the `f1121` `d1+1` anomaly (`18` vs `12` hits).
3. Check neighboring roll-797/roll-796 frames for any *true* incoming/outgoing repeat (`Wiederholung`) pairs of `58585` or `4565` telegrams (`f1154` `B 40686` and `f1155` `B 40725` are distinct messages going in opposite directions, though `f1155`, `f1163`, and `f1172` document the parallel `4565` Sektion Politik code).

---

## 4. Reproducibility & Checks 1–5

- Run `python -B verify_cat12033.py` to check file completeness, SHA-256 hashes, and replay assertions (`replay_cat12033.py`).
- All 5 escalation checks (`check1_companion_folder_sweep`, `check2_digit_perm_120`, `check3_block_route_transposition`, `check4_sibling_target_lookup`, `check5_free_homophone_and_full_corpus`) and the v3.3 `escalation_nomination` block are recorded in `cat12033_verified.json`.

---

## 5. Raw Scan Provenance (SHA-256)

| Frame | Filename | Object ID | Bytes | SHA-256 |
|---:|---|---:|---:|---|
| 1121 | `T1022-0797-01121.tif` | 336551178 | 36131476 | `be498b4900675b41b9f9c8f75a82ccf384904fa1e9f9caa2d9c6724113654e83` |
| 1127 | `T1022-0797-01127.tif` | 336551184 | 36368788 | `034c6446daec2dd9af38326d9734351a58188196b78dfd579894c700244e0b0f` |
| 1129 | `T1022-0797-01129.tif` | 336551186 | 36250132 | `d2d95682e3da86a93e549aec4f4dbd52572b662ab77f2df9e528edf7e9ce39d0` |
| 1131 | `T1022-0797-01131.tif` | 336551188 | 36250132 | `d06181da36fa87a2da911dd0242cd2c168f67c308328c2e4a522630b1498d75b` |
| 1135 | `T1022-0797-01135.tif` | 336551192 | 36250132 | `c696b7c9149c0908f2621302afa9f2804e5076dfeb0fbc0064998b8d1b37f4e7` |
| 1139 | `T1022-0797-01139.tif` | 336551196 | 36250132 | `beda3d7e910fd01e24c2205048815814c562f044bb23e2adf62af1889cda3d6a` |
| 1152 | `T1022-0797-01152.tif` | 336551209 | 35538196 | `6af9a35cfdb007709a697fe86a202cca6cc750d0d43ca0da381b81a2a0508911` |
| 1154 | `T1022-0797-01154.tif` | 336551211 | 34944908 | `8136cb67e3d89e693e56008c647b86cd01d1f65a40b82f939171d606aa586f8a` |
| 1155 | `T1022-0797-01155.tif` | 336551212 | 35656852 | `6ba3fae8ccc3183e11c13b8cfaa40595659d519e3cef8e71f5bfbe41746eb27d` |
| 1157 | `T1022-0797-01157.tif` | 336551214 | 35300876 | `2d22d76bfd66f9bf5f802d098a9b05ee8f12edc08ffc616e9e68670019e50d87` |
| 1159 | `T1022-0797-01159.tif` | 336551216 | 35063564 | `7a8cfd68474daaf85f412a98d071a286eea66e3365edcb384711df1d5974e851` |
| 1163 | `T1022-0797-01163.tif` | 336551220 | 34173636 | `c2caecd975312df30c1f8bc2ad5cf4152793b8eab3638f1433edda8ac0a0713c` |
| 1165 | `T1022-0797-01165.tif` | 336551222 | 35182220 | `0dc1ff5cf06e8e6738d295893801d93efb74dac1a3752d872c8ba3e3d3e45cdd` |
| 1169 | `T1022-0797-01169.tif` | 336551226 | 35063564 | `30ca27ad08b4fd304298418e9a1e9e618fb2d1e938495e2304ca8ae013daf283` |
| 1170 | `T1022-0797-01170.tif` | 336551227 | 35063564 | `4e1e1ea5a8baad747fe817d07277b2de2db19a41372e175eadd5d1c9b4e77da9` |
| 1172 | `T1022-0797-01172.tif` | 336551229 | 35538196 | `6f2b1b46875c66dfa6141f89d8b7ca23f4d54dbe90a9d9864a8f1ff8f7474cdf` |
