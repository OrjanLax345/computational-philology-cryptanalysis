---
license: MIT
catalogue_id: 12051
verdict: TRAFFIC_CARD_ONLY
---

# Catalogue 12051 — Traffic Card & Structural Audit (SMS Niobe British W/T Extract, 28 Apr 1918)

> **License:** MIT License (see `LICENSE`). All counts, tables, and statistics are emitted programmatically by `replay_cat12051.py`.

## 1. Verdict & Primary-Scan Transcription

- **Verdict:** `TRAFFIC_CARD_ONLY` (14 four-letter groups = 56 letters; no British 1918 codebook or Neumünster decrypt held online or in `ff. 0861–0870`).
- **Source:** `NARA, RG 242, T1022, roll 1298` (`PG 77542`, *Befehlshaber der Aufklärungsschiffe*, `NAID 337027894`), frames `0861–0870`.
- **Prior art check:** Zero hits on `dbourdeau/cyphersolver` and zero matching entries on `ww1ciphers.com` (`non-german-great-britain`, `german-codebreaking-britain`, `neumünster`).

Verbatim telegram on `f.0867` (received `28.IV.1918 12:45 Nm`, cross-referenced `B.d.A. 223/O` on `f.0864` regarding *5. Geleithalbflottille* / *Warburg* sighting on 26 Apr):

```text
ss sms niobe 28/4. 12.. n .= gghm != an k d h .=
im anschlusz an bda gg 223 / o vom 27.4. : .
englischer ft auszug : . k 087 , lolava , GZUD , PNOR , ESAQ , OXWR , RXAO , MQOY , WZUD , EZDW , EHMF , GCUL , FHAM , NROR , ORKY , TMIQ ,
lolava 1605 , ve .- schlusz . + : neumuenster hat kenntnis .= bda 492 f .#
```

Handwritten cross-reference on `f.0867`: **`Juni Vorg. K 1876.`** (recommended follow-up pointer for K.d.H. / Neumünster files).

## 2. Structural & Statistical Fingerprint

Although the plaintext cannot be recovered from 14 groups alone, **four independent statistical anomalies** strongly distinguish this extract from random or additive-masked `26^4` text (100,000-trial global-frequency-preserving permutation MC, seed `20261223`):

1. **Even-position vowel law (`{p0, p2}`):** **`15/16`** vowels (`A,E,I,O,U`) occupy even positions `p0` or `p2` (exact binomial **`P = 0.000259`**). Per-position vowel counts: **`[5, 0, 10, 1]`** — position `p1` has **`0/14`** vowels (`p = 0.00387`), and position `p2` has **`10/14`** letters from `{A,I,O,U}` (`p = 0.00001`).
2. **Period-4 IC spike:** Global `IC = 0.0409` (random `0.0385`), but period-4 column ICs are **`[0.0549, 0.0659, 0.0989, 0.0659]`** (mean **`0.0714`**, MC **`p = 0.00331`**; `p2` alone **`p = 0.01964`**).
3. **Excess near-anagram pairs:** **`5`** group pairs share `>= 3` letters as multisets (MC **`p = 0.00009`**: `GZUD/WZUD`, `PNOR/NROR`, `OXWR/RXAO`, `WZUD/EZDW`, `EHMF/FHAM`); **`3`** share `>= 2` exact positions (`p = 0.04848`); **`1`** share `3/4` exact positions (`GZUD/WZUD`, `p = 0.02200`).
4. **Exploratory `CCVC` / `VCCC` half-swap observation (post-hoc, no p-value claimed):** Raw `C/V` patterns are **`{'CCVC': 8, 'CCVV': 1, 'VCCC': 4, 'VCVC': 1}`** (`8× CCVC`, `4× VCCC`, `1× VCVC`, `1× CCVV`). Half-swapping `(p0,p1,p2,p3) -> (p2,p3,p0,p1)` on the four `VCCC` groups (`OXWR->WROX`, `EZDW->DWEZ`, `EHMF->MFEH`, `ORKY->KYOR`) places a vowel at **`p2` in `14/14` groups** (`p2` IC jumps to **`0.1868`**, `{A:3,E:2,I:1,O:5,U:3}`) and aligns **`3` groups ending in `-OR`** (`PNOR`, `NROR`, `KYOR`) plus `GZUD/WZUD`.

Together these point to a **vowel-constrained four-letter codebook (`CCVC`/`VCCC` template or `2+2` half-swap transposition)** framed by indicator/callsign `lolava` and time `1605`.

## 3. High-Overlap Group Pairs (Raw)

| Pair | Group A | Group B | Pos Match | Multiset Overlap |
|---|---|---|---:|---:|
| G01–G07 | `GZUD` | `WZUD` | 3 | 3 |
| G01–G10 | `GZUD` | `GCUL` | 2 | 2 |
| G02–G12 | `PNOR` | `NROR` | 2 | 3 |
| G04–G05 | `OXWR` | `RXAO` | 1 | 3 |
| G07–G08 | `WZUD` | `EZDW` | 1 | 3 |
| G09–G11 | `EHMF` | `FHAM` | 1 | 3 |

## 4. Primary-Scan SHA-256 Digests (`NARA T1022 r1298`, NAID `337027894`)

| Frame | Bytes | NARA Object ID | SHA-256 |
|---|---:|---|---|
| `f0861.tif` | 37001430 | `337028755` | `3f81a09ccaa18527fd912483a8700288ed4fbcd9a3594b628b3336a44fbffcd6` |
| `f0862.tif` | 37964510 | `337028756` | `ec7154116382d5be16453ed6db8b53d35ba334865f0de7011724b963b04d4e18` |
| `f0863.tif` | 38249694 | `337028757` | `2bef7905629a8beb21b058622f64ef88942b45253957935354ba10a64b50b7f5` |
| `f0864.tif` | 36804822 | `337028758` | `dd7ed573fe1c6d31d7ee42097828dce6ce162542444baf0af83739fb3a11f2ae` |
| `f0865.tif` | 32176046 | `337028759` | `caf63706e5a09940a61286eec1893cbd70f457c3c7af4efa3fed1a49e35e6b45` |
| `f0866.tif` | 36804822 | `337028760` | `956d5a0b54db2b9a463ebc186aeae7ecb2dd05986874aa7c625e7e489ded8d89` |
| `f0867.tif` | 37227734 | `337028761` | `ec307ac71635c7308cb5028474bd2fc4453cc7e8ad297f763ae874c70fb1889c` |
| `f0868.tif` | 37198550 | `337028762` | `3074d85983583ebc33f08235a96b25ffeece19df89befcd13586d48708001341` |
| `f0869.tif` | 37227734 | `337028763` | `6559c723045263997f86eabac8a7e95a27fed58ab7988e6dc5b9fa534c3a12ff` |
| `f0870.tif` | 37143510 | `337028764` | `7b59fd72f1ba9da88500b9a4fda9f7a3ea0a365fe713e6992bd9e9d865e3c03a` |

## 5. Recommended Archives

- The National Archives (Kew), ADM 137 / ADM 186 / HW 7: Royal Navy 4-letter codes, April 1918 (Auxiliary Patrol / Harwich Force / Naval Code).
- Bundesarchiv-Militärarchiv (Freiburg), RM 5 / K.d.H. / Neumünster files: follow cross-reference 'Juni Vorg. K 1876.' on f.0867.
