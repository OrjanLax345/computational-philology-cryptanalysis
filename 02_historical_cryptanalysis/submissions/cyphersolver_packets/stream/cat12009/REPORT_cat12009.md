# Catalogue 12009 — U 22 `chif` Four-Letter Wireless Traffic Card & Crib Corpus

**Verdict:** `TRAFFIC_CARD_ONLY` (no codebook recovered; exact target plaintexts remain unread)  
**Title:** German wireless marked 'chif', four-letter groups, log of U 22, 7 and 15 November 1916 (3 messages)  
**Shelfmark:** NARA, RG 242, T1022, roll 25, frames 37, 54, 54-55 (with r24 ff. 610-613 clear-text extract) (NAID `335905305`)  
**Dates:** 7 November 1916, 15 November 1916  
**License:** MIT License (Copyright (c) 2026; free to use, modify, and distribute with attribution)

---

## 1. Summary

Full-resolution inspection of 14 NARA RG 242 T1022 TIFF frames (roll 24 `ff. 610–613` and roll 25 `ff. 36–38, 49–55`) expands the 3 target `chif` messages (**67** body groups) into a verified **10-message corpus (137 total groups, 135 unique, 548 characters)** by harvesting 6 paired `r25`/`r24` cipher-plaintext cribs (`1400/05h04`, `1913`, `1922`, `2140`, `2202`, `0500`) plus the same-day `f. 36` `chif` sibling.

Because only **`aßqo`** is shared between any target (`nara242-036`) and any crib (`1922`, which itself is logged identically on 14 Nov and 15 Nov), and `1400/05h04` shares zero body groups with `1922` despite overlapping wording, the 3 target plaintexts cannot be decoded uniquely without the underlying 1916 naval 4-letter codebook.

---

## 2. Structural & Statistical Findings (Programmatic)

- **Word/phrase codebook confirmed (not letter cipher):** Across the 6 paired `r24` cribs, group-to-word ratios span `0.70–1.10` (`0.53–0.67` ciphertext chars per plaintext alphanumeric char):

| Message | Groups | Body Words | Groups / Word | CT Chars / PT Alnum |
|---|---:|---:|---:|---:|
| `crib-1400-0504` | 19 | 22 | `0.86` | `0.54` |
| `crib-1913` | 7 | 10 | `0.70` | `0.54` |
| `crib-1922` | 11 | 10 | `1.10` | `0.60` |
| `crib-2140` | 6 | 6 | `1.00` | `0.65` |
| `crib-2202` | 5 | 6 | `0.83` | `0.57` |
| `crib-0500` | 6 | 6 | `1.00` | `0.53` |

- **Strong non-uniform 30-letter alphabet (`a–z, ä, ö, ü, ß`):** **`χ² = 98.5`** (df=29, `p < 1e-7`), **`IC = 0.0376`** (uniform 30-letter = `0.0333`).
  - **Most frequent:** `ä`:40, `a`:27, `q`:27, `t`:27, `j`:26, `h`:25, `k`:25
  - **Rarest:** `u`:3, `ö`:3, `s`:4, `p`:11, `i`:12, `l`:12
- **Internal repeated-letter suppression:** Only **`10/137`** groups contain a repeated letter (vs. **`25.8`** expected uniformly in `30⁴`) — a textbook codebook/Morse error-avoidance property.

### Exact Repeated 4-Letter Groups

| Group | Count | Messages |
|---|---:|---|
| `aßqo` | 2 | `nara242-036`, `crib-1922` |
| `jäkl` | 2 | `crib-r25-f36`, `crib-r25-f36` |

### Hamming-Distance-1 Pairs (`4` observed vs. `1.30` expected)

| Diff Pos | Group A | Group B |
|---|---|---|
| `pos 3` | `aßqk` (nara242-036) | `aßqo` (nara242-036, crib-1922) |
| `pos 3` | `jäza` (crib-0500) | `jäzr` (crib-1922) |
| `pos 3` | `ncdl` (crib-r25-f36) | `ncdä` (crib-r25-f36) |
| `pos 3` | `ühjc` (nara242-036) | `ühjo` (nara242-036) |

---

## 3. Decoded Procedural Framing (`r25` × `r24`)

| Marker | Meaning | Verified Evidence |
|---|---|---|
| `chif` | Ciphered 4-letter message indicator | r25 ff.36,37,50,51,52,53,54,55 |
| `yß` | Universal end-of-body delimiter before signature callsign | r25 ff.36,37,49,50,51,52,53,54,55 |
| `βjä` | B.d.A.d.O. (Befehlshaber der Aufklärungsstreitkräfte der Ostsee) | 1913 (f.50), 1922 (ff.51,53,55), f.36, f.37 |
| `βmg` | S.M. U 22 | 2140 (f.52), 1913 addressee (f.50), nara242-035 sender |
| `βoq` | Kurland Drachenstation des M.L.V. | 2202 (f.53 vs r24 f.613) |
| `βvh` | Danzig F.S. | 0500 (f.55 vs r24 f.613) |
| `βds` | An alle F.T.R. Schiffe (broadcast) | 0500 (f.55), 2148 (f.52) |
| `dd` | End-of-transmission procedural signal | r25 ff.50,54,55 |

---

## 4. Ink Corrections & Newly Harvested Evidence

| Item | Prior Record | Verified Scan Fact |
|---|---|---|
| nara242-035 (f.37) trailer | Ended at öiüf | Scan shows closing delimiter 'yß' and station group 'ktk' below öiüf; marginal note records vr did not answer 10.22 call. |
| nara242-037 (ff.54-55) opening | Marked 'kkvä?' doubtful | Confirmed unambiguously as 'kkvä nxqp rtqa vxtm' by the 05h01 vr->ax repeat on f.55. Four faint continuation lines appear before kkvä on f.54; '(x)' marks correction at tpßä. |
| nara242-037 (f.55) trailer | Ended '... häjg ctda' | Omitted universal delimiter 'yß' visible between 'häjg' and 'ctda' before 'dd'. |
| 1922 (f.55) 2nd group | Read as 'adit' in quick pass | High-res zoom confirms dotted 'j' -> 'adjt', matching f.51 and f.53 verbatim. |
| Held r24 cribs harvested | Only noted as possible cribs; not collected | Harvested 6 paired r25/r24 messages (1400/05h04, 1913, 1922, 2140, 2202, 0500) + f.36 chif sibling (+70 groups beyond targets). |

---

## 5. Archival Scans Verified (SHA-256)

Raw TIFF scans are archived locally and excluded from this repository mirror.

| Local File | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `r24_0610.tif` | 34,407,166 | `fea8b1ac8fe521069b2a4c2db6300ea015a09d6d00f0d939b31f1629abce17be` | U 22 clear-text extract (roll 24, f. 610). |
| `r24_0611.tif` | 34,182,654 | `d9bea9b4af1c01b58822ec2fdd4ebc1a9f63107497360bd6c5a4ae4228235de2` | U 22 clear-text extract (roll 24, f. 611). |
| `r24_0612.tif` | 34,250,238 | `56b3da05e98474becfba9e3a3872d7153fb820adba846857909bf9b3bb4d447b` | U 22 clear-text extract (roll 24, f. 612): 1400, 1913 plaintext. |
| `r24_0613.tif` | 34,328,702 | `c7fd31ce11be5e618b89b9efaf8209492ca0b7abef87c9807cca511c934bfbf0` | U 22 clear-text extract (roll 24, f. 613): 2140, 2202, 1922, 0500 plaintext. |
| `r25_0036.tif` | 49,654,902 | `020e7a4186a0c2989ac547253de0c0459520466cdd7396d33e4b23c55a3cb0cd` | U 22 log (roll 25, f. 36): 7 Nov 1916 03h06/03h17 chif (16 groups, jäkl repeat). |
| `r25_0037.tif` | 49,759,990 | `d2a0aaba27a2f3bf43555b01464af23e068a296456f53026124751b7d7429ea7` | Primary target nara242-035 (roll 25, f. 37): 7 Nov 1916 10h14 mg->vr. |
| `r25_0038.tif` | 49,759,990 | `4f3b602b07dac31ead2d32be7572c6ff16726a091101c349db372134be8845c5` | Adjacent frame (roll 25, f. 38) checked for clear text. |
| `r25_0049.tif` | 49,654,902 | `e8843cf59af5e31b34e552b58e15ccf15c078474d13d5631eb271dd420adda35` | U 22 log (roll 25, f. 49): 14 Nov 1916 05h03 (1400) & 05h04 (19 groups, no chif tag). |
| `r25_0050.tif` | 48,919,278 | `78650c4ebd51935efa14e7938200cc709c2c6cb6ed5c4f36504bd7fd671885c4` | U 22 log (roll 25, f. 50): 14 Nov 1916 07h26 1913 chif (7 groups). |
| `r25_0051.tif` | 49,459,830 | `59e4719ba9c33db779b623e88e36d9926215b07260581e8de643947a695eb130` | U 22 log (roll 25, f. 51): 14 Nov 1916 08h12 1922 chif (11 groups, vr->kg). |
| `r25_0052.tif` | 49,143,798 | `1b433f234eb463df34c34c25197959bc5517ec848970091c3278b11f1255ecb5` | U 22 log (roll 25, f. 52): 14 Nov 1916 10h19 2140 chif (6 groups, mg->vr). |
| `r25_0053.tif` | 49,263,222 | `51c6af978e1855d55212d392bedaeda1732a96cb519b6bc24c71e0ff5e8a5cb1` | U 22 log (roll 25, f. 53): 2202 chif (5 groups) + 15 Nov 03h22 repeat of 1922. |
| `r25_0054.tif` | 49,502,070 | `1a5d71ee62e41f396b2f630519e51e0a0c098c7f9edd37dad3bddc40109e9f47` | Primary targets nara242-036 (0135) and nara242-037 pt. 1 (04h55) (roll 25, f. 54). |
| `r25_0055.tif` | 49,065,070 | `338e520035866a4f57d56621f15454ac2e3c42bd889538a8d441bb2627a4df53` | Primary target nara242-037 pt. 2 + 05h01 kkvä repeat + 1922 (05h07) + 0500 (05h45) (f. 55). |
