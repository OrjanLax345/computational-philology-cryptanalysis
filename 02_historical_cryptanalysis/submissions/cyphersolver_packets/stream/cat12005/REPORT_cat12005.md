# Cat #12005 — German Wireless in Five- and Four-Letter Groups (S.M.S. Breslau Log, 12–14 March 1916)

**Verdict:** `TRAFFIC_CARD_ONLY` (escalated nomination: `HIGH` / `partial_key`)  
**Archive Citation:** NARA, RG 242, T1022, roll 380, frames 4 (dup. 5), 6, 10, 14, 15 (`NAID 336158224`)  
**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (see `LICENSE`)

## Summary & Key Hooks

These seven wireless blocks logged aboard *S.M.S. Breslau* (Black Sea / Mediterranean Division, 12–14 March 1916; `137` tokens total across `90` five-letter groups, `20` four-letter groups, markers, and two clear `punkt` words) carry **literal published key names and strong structural anchors**:

1. **Named Mediterranean keys (`ingo`, `pwzt` / `grün`):** On frames 6 and 10, `pwzt` (`6×`) is literally glossed **`grün`**; frames 10 and 15 literally begin **`ingo`** (`3×`). Both match the exact *February–March 1916* Mediterranean naval keys (`INGO` and `GRÜN`, some tables including `ä, ö, ü`) documented on `ww1ciphers.com`.
2. **Recurring 4-letter `oab_` delimiter family (`13×`):** `oabü` (`9×`), `oabm` (`2×`), `oabt` (`1×`), and `oabs` (`1×`), plus closing token `kzap` (`3×`, consistently right before `ar sk`).
3. **Minimal pair & exact repeats:** Frame 15 right (`12:10`, `dm → ms`, headed `ingo`) contains the adjacent minimal pair **`khjqn` / `ksjqn`** (differing only at position 1: `h` vs. `s`) and two clear **`punkt`** delimiters. Across the five-letter messages, **`gomjz`** (`2×`, `f.10l` & `f.10r`) and **`mnkyj`** (`2×`, `f.4r` & `f.10l`) repeat exactly.
4. **Codebook / polyalphabetic IC:** Overall five-letter `IC = 0.03973` (`N=450`, `29` distinct symbols including `ä, ö, ü`), matching random/codebook traffic over 29 symbols (`0.0345`) rather than German prose (`0.0762`). Crucially, opening position **`pos_0`** uses only **`18/29` distinct symbols (`IC = 0.07141`, top: `q:12, k:11, p:8, j:8, o:8`)** versus `25–26/29` (`IC = 0.03845–0.04395`) in positions 1–4 — a textbook positional codebook signature. Message `cat12005-06` (`f.14–15`, `11:10`) uses **4-letter** groups (`IC = 0.04146`, `N=80`, `24` distinct) framed by the same `pwzt` / `oabü` / `kzap` markers.

## Messages Transcribed

| ID | Frames | Date | Time | From → To | Header | Closing | Tokens |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| `cat12005-01` | `4` | 1916-03-12 | 11:36 | `do` → `co` | `—` | `—` | 15 |
| `cat12005-02` | `4-6` | 1916-03-12 | 11:48 | `co` → `do` | `2330` | `pwzt ar sk` | 24 |
| `cat12005-03` | `10` | 1916-03-13 | 14:53 | `dl` → `dm` | `0140` | `pwzt grün u.s.w.` | 26 |
| `cat12005-04` | `10` | 1916-03-13 | 15:03 | `dl` → `dm` | `0155` | `ar sk` | 21 |
| `cat12005-05` | `14` | 1916-03-14 | 09:25 | `do` → `dm` | `1755` | `ar nil?` | 11 |
| `cat12005-06` | `14-15` | 1916-03-14 | 11:10 | `do` → `dm` | `2310` | `ar sk` | 20 |
| `cat12005-07` | `15` | 1916-03-14 | 12:10 | `dm` → `ms` | `—` | `ar v. ms` | 20 |

Unrelated five-digit numeric intercepts (`os ↔ uf`) on frames 14–15 (`31011`, `17804`, `24416`, `19317`) are noted separately and excluded from the letter-group counts. Frame 5 is a duplicate exposure of frame 4.

## Primary Source Provenance (Local NARA Scans, Not Mirrored)

| Frame | Filename | NARA Object ID | Bytes | SHA-256 | Note |
| ---: | --- | --- | ---: | --- | --- |
| `4` | `T1022-0380-00004.tif` | `336158228` | `50,965,822` | `158f4948fd5050096d90d7ed64d5a2856cbb1ab19f01a629c6ac75c52aacf5ad` | primary log spread |
| `5` | `T1022-0380-00005.tif` | `336158229` | `50,862,654` | `f0c05f0ccc9c23102560b62b7d9c6bba8016785deb29213ce96b53cf38ef5925` | duplicate exposure of frame 4 |
| `6` | `T1022-0380-00006.tif` | `336158230` | `51,183,998` | `51f2d6d8d718b86e68b44d8bc598c7892ec2c2e11172a746321142c4fee44d06` | primary log spread |
| `10` | `T1022-0380-00010.tif` | `336158234` | `50,862,654` | `5005aeac1cae53321fa23ffa464899817516792dc60f748a55cd7a3c350649f8` | primary log spread |
| `14` | `T1022-0380-00014.tif` | `336158238` | `50,736,446` | `7468dfa49501efb68898e83225d085f168330ae0b140d24cd360ca034e21ffd7` | primary log spread |
| `15` | `T1022-0380-00015.tif` | `336158239` | `50,736,446` | `1df9e471abdf2bfda2cbc53d92f3ee798f60f5a7713a5f6047ecc39585c106d8` | primary log spread |

## Reproducibility

```text
python -B verify_cat12005.py
```
