# Catalogue #12205 — Sir Robert Walsh to Charles II (30 August 1656)

**License:** MIT License — Copyright (c) 2026 Google Gemini (via Google Antigravity).
**Verdict:** `TRAFFIC_CARD_ONLY` (clean negative on all Calendar III & upstream 1656–1659 keys; `nominate: false`).

## 1. Source & Gate 1 Prior-Work Check

- **Document:** W. D. Macray (ed.), *Calendar of the Clarendon State Papers*, vol. III (Oxford, 1876), p. 169, nos. 514 and 515 (`https://archive.org/details/calendarofclaren03bodluoft/page/n188/mode/1up`). Original Bodleian manuscripts not digitized / not seen.
- **Gate 1 live check (`dbourdeau/cyphersolver`):** `0` hits for `12205`.
- **Printed gloss:** Calendar III resolves only `213 = [Cromwell]`, leaving 45 spelling groups (`4..97`, 32 distinct values) across seven proper names and 8 additional three-digit code groups (`421`, `931`, `889`, `203`, `154. 305. 219. 590.`) unresolved. No. 515 (Aug. 31) repeats no. 514 (Aug. 30).

### Archived Primary Scans (Local Verification Digests)

| File | Bytes | SHA-256 | Description |
|---|---:|---|---|
| `calendarofclaren03bodluoft_leaf_0188.jpg` | 757567 | `12f7f1ce311a87b882da84db51f5e215088b25c2567032d5b1351b43263d9599` | p. 169 (IA leaf n188): nos. 514 and 515 |
| `calendarofclaren03bodluoft_leaf_0187.jpg` | 790905 | `b5908586dc493bdf81f79fa741d74fd31520e6418be14492d7acac24e5824d16` | p. 168 (IA leaf n187): neighboring nos. 509–512 |
| `calendarofclaren03bodluoft_leaf_0189.jpg` | 785593 | `79ab7884c0e00bf8fdf90f98b76dd843ec5b7f7556003c9bf17c65e75eb38123` | p. 170 (IA leaf n189): neighboring nos. 516–517 |
| `calendarofclaren03bodluoft_leaf_0141.jpg` | 838229 | `ccec2e60bb64bff8a1c0fdf599a1c946087e6d3669f1999ed5559d81656c7533` | p. 122 (IA leaf n141): Armorer no. 342 (Cooper, Gilby, Hopton) |
| `calendarofclaren03bodluoft_leaf_0149.jpg` | 818036 | `37ac5963ba15239e02fbd9679afb8e2fd668bb8367a5b2f5c66c62ce10969f2b` | p. 130 (IA leaf n149): Armorer no. 370 (Hopton, Sydneham, Musgrave, Pyle) |
| `calendarofclaren03bodluoft_leaf_0138.jpg` | 727482 | `79f7360601ed76daec8fba7b38fb561289b7edbff2c726ae9d5d62b19fdb3ead` | p. 119 (IA leaf n138): neighboring nos. 331–334 |
| `calendarofclaren03bodluoft_leaf_0190.jpg` | 673728 | `8a5e7f4a1c790f6374d074a9b80db9410e84fc53c9a84d984bd0ef1878190ee1` | p. 171 (IA leaf n190): neighboring entries |
| `calendarofclaren03bodluoft_djvu.txt` | 1686727 | `66b30e99d8c9a7396ca6164763d0cbadf1b6c36d418bc36b57febada686e50ef` | Full-volume OCR (`36` dotted-number runs scanned) |

## 2. Verbatim Transcription (`54` Groups)

Verified at `2x` crop resolution from `leaf_0188.jpg` and stored in [cat12205_tokens.tsv](cat12205_tokens.tsv):
- **Names (`45` groups, `32` unique values in `4..97`):**
  - `A_betrayer`: `11. 27. 49. 35. 55. 49. 21. 36. 44. 71.` (only internal repeat: `49` at positions 3 & 6)
  - `B_Mr`: `53. 43. 27. 48.`
  - `C_one`: `9. 24. 23. 8. 4. 6.`
  - `D_Major`: `7. 5. 93. 36. 11.`
  - `E_county`: `6. 27. 87. 88. 65. 31.`
  - `F_Col`: `6. 35. 9. 26. 97. 48. 14.`
  - `G_Mr`: `5. 57. 60. 74. 66. 71. 36.`
- **Code words (`9` groups):** `213` (`[Cromwell]`), `421`, `931`, `889`, `203`, `154. 305. 219. 590.`

## 3. Direct Test of Clarendon III Sibling Keys (All Negative)

Scanning the full `1.68 MB` Calendar III OCR uncovered `36` dotted-number runs and `105` bracketed glosses, including the exact sibling letters flagged in the catalogue record — **Armorer to Ormonde, nos. 342 (`p. 122`) and 370 (`p. 130`)**, verified directly on page images (`n141`, `n149`):
- `342`: `9. 39. 61. 43. 14. 49.` (`[Cooper]`), `9. 39. 31., 21. 25. 31. 6. 67.` (`[Col. Gilby]`), `23. 36. 43. 54. 39. 36.` (`[Hopton]`)
- `370`: `23. 39. 45. 54. 39. 36` (`[Hopton]`), `51. 67. 11. 36. 14. 23. 3. 34` (`[Sydneham]`), `34. 58. 52. 21. 50. 5. [3?] 57. 14` (`[Musgrave]`), `43. 67. 32. 15` (`[Pyle]`)
- Reconstructed alphabetical homophonic table (`A=3–5, B=6–7, C=9, D=11, E=14–16, G=21, H=23, I=25, K=30, L=31–32, M=34, N=36, O=39–40, P=43–45, R=49–50, S=51–52, T=54, U=57–59, Y=67`; note `36` in no. 342 `Hopton` vs `39` in no. 370, and `61` in `Cooper`).

Applying this table to **no. 514** maps `22/45` groups and **fails immediately**:
- `A_betrayer`: `D [27] R [35] [55] R G N [44] [71]`
- `B_Mr`: `[53] P [27] [48]`
- `C_one`: `C [24] H [8] A B` (unpronounceable)
- `D_Major`: `B A [93] N D`
- `E_county`: `B [27] [87] [88] [65] L`
- `F_Col`: `B [35] C [26] [97] [48] E`
- `G_Mr`: `A U [60] [74] [66] [71] N`

Other checked tables also fail: `Balcarres`, `Sexby` (`203 = Brussels` contradicts `"desire to be a 203"`), `Ihon Burk / Blubeard` (no. 336), `Pyle`, **Hyde–Barwick** (`targets/hyde/barwick_key.py`, `THE=370`, `213=gl`, `889/931` missing), `thurloe`, `lockhart1658`, `maynard1657`, `waddall1656`, `copinger1656`, `dugard1656`, and `hyde1657`.

## 4. Statistical Tests & Escalation Checklist (All 5 Run)

All statistics reproduce deterministically via `replay_cat12205.py`:
- **20-wide bins `[0–19, 20–39, 40–59, 60–79, 80–99]`:** `[13, 13, 9, 6, 4]` (`chi2 = 7.33`, MC `p = 0.1241`).
- **Single-digit concentration (`1..9`):** `10/45` (expected uniform `1..99`: `4.1`, `p = 0.0059`). In `C_one` (`9. 24. 23. 8. 4. 6.`), `4/6` values are `<= 9` (raw `p = 8.48e-04`, Bonferroni `x7 p = 5.93e-03`), which rules out a simple monotonic `1..99 -> A..Z` cipher (it would force `[A–C][G–H][G–H][A–C][A–C][A–C]`).
- **Repeat pairs:** `16` (expected uniform `1..99`: `10.00`, Poisson `p = 0.0487`).
- **Affine `mod 26 / 25 / 24` sweeps (`1,004` trials):** best score `5.55` (`NOJ25`) vs `~6.55` plain English (`~3.85` random).
- **Check 1 (companion sweep):** `RUN` (full Calendar III OCR + visual checks pp. 119, 122, 130, 168–171 + Walsh nos. 405, 412, 722).
- **Check 2 (digit permutations):** `RUN` (`escalation_checks.py digit-perm`: 3-digit codes `CAB 21.05` vs `ABC 19.05`, `z = 1.255`; 2-digit names `BA 2.05` vs `AB 1.05`, `z = 1.0`).
- **Check 3 (route transposition):** `NOT_APPLICABLE` (45 isolated spelling groups across 7 short names, no contiguous letter stream).
- **Check 4 (sibling target lookup):** `RUN` (`sibling_target_lookup.py` + direct checks of `hyde`, `hyde1657`, `thurloe`, `lockhart1658`, `maynard1657`, `waddall1656`, `copinger1656`, `dugard1656`).
- **Check 5 (full corpus & free-homophone):** `RUN` (`1/1` printed page, `54/54` groups; Viterbi requires an existing table).

## 5. Escalation Decision

**Not nominated (`nominate: false`, `priority: NONE`).** With all printed Calendar III sibling keys and upstream 1656–1659 keys excluded, `45` groups across `32` unique numbers in seven proper names is severely underdetermined from the calendar print alone. Progress requires inspecting the **original Bodleian manuscripts** of nos. 514–515 (which may carry interlinear decipherments or longer cipher passages omitted by Macray).
