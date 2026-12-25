# Catalogue #12026 — Minensonderkommando Bulgarien (May 1917)

**Classification:** `TRAFFIC_CARD_ONLY` (honest negative — **UNSOLVED / OPEN**, no key or plaintext recovered beyond contemporary index cribs)
**Shelfmark:** NARA RG 242, microfilm T1022, roll 278 (NAID `336084781`), frames `272, 279, 286, 299, 304` (plus `f. 284` No. 569, same system)
**Correspondents:** M.S.B. to Admiralstab (Berlin), Sonderkommando Tuerkei / Mittelmeer-Division (Constantinople), and U-Flottille Pola
**Dates:** 11, 13, 16, 19 (No. 569), 20, and 25 May 1917
**Attribution:** Google Gemini via Google Antigravity | MIT License (sortie scripts/docs)

---

## 1. Gate-1 Prior Art Check & Compliance

- **Confirmed open:** No solve exists in `upstream/main:targets/`. Prior closed GH `#3386` (Dec 2026, Brice Dudout / Claude) recorded negative results for constant additives and `#12024` additive.
- **Sibling entries in same roll (`PG/63034`):**
  - `#12024` (`targets/sofia1917`, partial key): 5-digit alphabetical code `52000-59999` used with the naval attache at Sofia (`No. 595` is counterpart of `#12026` `No. 593`).
  - `#12025` (`targets/msb1917`, `read in part`, 93/124 published values): unsuperenciphered Foreign Office Code `2500` (Jan-Apr 1917). Comment on PR `#3568` excluded simple superencipherments of Code `2500` / `18470` for `#12026`.
- **`ww1ciphers.com` policy:** `https://ww1ciphers.com/robots.txt` declares `Content-Signal: search=yes, ai-input=no, ai-train=no` and restricts `/api/` (outside `/api/bootstrap`, `/api/page`). No codebook scraping was performed. Per maintainer comment on GH `#3386`, no message of this file appears on `ww1ciphers.com`.

## 2. Primary Archival Scans (10 Verified + 7 Probe TIFFs)

All scans downloaded directly from public-domain NARA `medialz` TIFF storage (`catalog.archives.gov/id/336084781`). Full URLs, byte sizes, and SHA-256 hashes are recorded in `scan_manifest.json` (10 primary TIFFs, verified by `verify_cat12026.py`) and `probe_manifest.json` (7 probe TIFFs: `f. 281-283, 285, 287-289`).

### Key frames inspected
- Target frames: `f. 272` (No. 593), `f. 279` (No. 570a), `f. 286` (No. 515), `f. 299` (No. 566), `f. 304` (No. 527).
- Corroborating frames: `f. 267` (index, 12712x6328), `f. 268` (index, 6744x6512), `f. 280` (Mittelmeer-Division cable `2739` noting No. 566 points disagree with prior squares), `f. 284` (No. 569: `12306: 03697, 49533, 82903.` = *"Sperrplan ist unterwegs"* per index row `149`), `f. 290` (request to repeat garbled No. 566).
- Repeat-515 probe (`f. 281-283, 285, 287-289`): `f. 281` (`B.No. 560` incoming, Arnim `1765`, 17/5) urgently requests a repeat of No. 515 (11/5). No outgoing repeat telegram appears in `f. 281-289`. (`f. 285` is outgoing Sofia-code No. 560: `54403, 57622, 56542, 54983, 58442`.)

### HD Palaeographic Transcription Updates (Lossless TIFF Crops)

| Frame | Msg | Prior Reading | HD TIFF Reading | Palaeographic Evidence |
|---|---|---|---|---|
| `f. 272` | No. 593 | `?5616` | **`75616`** | Clear German horizontal crossbar `7`, matching `17610, 81347, 90279, 90267, 08176`. Key group `11697.` underlined & bracketed; line 2 crossed-out duplicate `81458` omitted. |
| `f. 286` | No. 515 | `49922? ... 10067` | **`79922 ... 70067`** | Horizontal crossbar `7` favors `79922` (alt `49922`) and `70067` (distinct from `1` in `12150, 18923, 14239, 11313`). Right bracket `]` separates the first 4 groups (`79922 38073 72731 36858 ]`); crossed-out `79902` before `73202`. |
| `f. 304` | No. 527 | `35419? ... 57243?` | **`35419 ... 57243`** | Both digits legible on lossless TIFF crop; key group `86384.` followed by period. |
| `f. 284` | No. 569 | (held) | **`12306: 03697, 49533, 82903.`** | Same `#12026` cipher; 3 body groups corresponding to index row `149`: *"Sperrplan ist unterwegs"*. |

## 3. Cryptanalytic Findings (`replay_cat12026.py`)

Across all 6 verified telegrams (`155` body groups; `152` in the 5 catalogue `#12026` entries; `142` unique groups; **0** exact cross-message matches):

1. **Static within-message cipher mapping (GCD = 1 proof):**
   - Exact repeats occur inside four messages with pairwise position-difference **GCD = 1**:
     - No. 515 (`36` groups): diffs `[16, 15, 14, 14, 14]` -> **GCD 1**
     - No. 527 (`30` groups): diffs `[5, 18, 13, 18]` -> **GCD 1**
     - No. 566 (`27` groups): diffs `[16, 7]` -> **GCD 1**
     - No. 593 (`27` groups): diffs `[22, 10, 7]` -> **GCD 1**
   - This rules out any periodic or running additive/key of period `> 1` within a message.

2. **Strong `(d0, d1, d2)`-only clustering (10,000 Monte Carlo trials, excluding exact repeats):**
   - **No. 593 (`24` distinct groups):** **`12`** distinct-group pairs share `(d0,d1,d2)` (expected `0.28`, `p = 0.00000`):
     - `081xx`: `08102, 08140, 08157, 08176`
     - `902xx`: `90213, 90267, 90279`
     - `592xx`: `59208, 59265`
     - `383xx`: `38320, 38343`
     - `199xx`: `19934, 19991`
     - Every other 3-digit mask yields **`0`** distinct-group pairs — proving no intra-group digit transposition scrambles `(0,1,2)`.
   - **No. 566 (`25` distinct):** `3` pairs (`13320, 13323, 13325`; expected `0.30`, `p = 0.0046`), consistent with 3 closely spaced coordinate/point values (`f. 280` confirms No. 566 reports position points).
   - **No. 527 (`27` distinct):** `1` pair (`35419, 35489`; exp `0.35`, `p = 0.311`). **No. 515** (`31`): `0`. **No. 570a** (`32`): `0`.

3. **Structural tension in `No. 593` vs Sofia `No. 595` (`#12024`):**
   - Sofia `No. 595` has 7 number groups (`598xx`); `No. 593` has 7 groups in `081xx` (4x) + `902xx` (3x).
   - Under phrase alignment (`17610 08140` = `Quadrat 10`, `01200 08102` = `je 10`, `01200 08157` = `je 20`, `17610 90267 75616 08176` = `Quadrat 8 und 9`, `38343/38320` = `Minen`), `10` (`08140` vs `08102`) and `Minen` (`38343` vs `38320`) share `(d0,d1,d2)` while differing in `(d3,d4)`, whereas `17610`, `28351`, and `01200` repeat identically. This indicates either a homophonic/double-numbered 100-entry-page codebook or non-verbatim phrasing relative to No. 595.

4. **Reproducible negative eliminations:**
   - **Key-group arithmetic** (`C +/- K`, `K - C`, mod `100000` and digit-wise mod `10`, across all `120` digit permutations of `K`): max **`2`** accidental cross-message matches across `155` groups.
   - **120 digit-order permutations + pairwise constant additive mod `100000`**: **`0`** pairs with `>= 4` distinct matches across repeating messages.
   - **Affine mod `1000` on `(d0,d1,d2)`** (all `400` coprime multipliers): noise-level overlaps (`5-7` distinct matches).
   - **Pure `0..9` digit substitution on narrow-leading-digit books** (Code `2500` `[0-4]` or `#12024` `[5]`): excluded by `d0` cardinality (`No. 570a` uses `10/10`, `No. 515` uses `9/10`, `No. 593` uses `8/10`).
   - **Single-message digit skew:** `No. 566` `d0` (`chi2 = 33.8, p = 0.001`, missing `0,2,3,9`), `No. 593` `d1` (`chi2 = 25.2, p = 0.004`, missing `3,4,5,6`), `No. 527` `d1` (`chi2 = 23.0, p = 0.005`, missing `0,4`). Consistent with a page-based codebook hitting a subset of pages under a non-additive superencipherment or per-key table.
   - **`No. 569` crib vs Sofia `No. 560`:** `unterwegs - ist` differs (`33370` vs `03459` mod 100k; `43470` vs `04569` digit-wise mod 10).

5. **Exploratory observation (unconfirmed):**
   - Across `142` unique body groups, **`d2 == d3`** occurs only `4/142` times (expected `14.2`, one-sided exact binomial `p_le = 0.00104`; Sofia `#12024` has `6/64`). Reported strictly as a hypothesis for blind testing on the held telegrams (`509, 510, 511, 513, 525, 567`), not as a claim.

## 4. What Would Break #12026

1. **Same plaintext under two keys:** Search the incoming/outgoing files of **Mittelmeer-Division**, **Sonderkommando Tuerkei**, and **U-Flottille Pola** (plus the rest of Roll 278 outside `f. 272-304`) for the repeat of `No. 515` (requested by Arnim `1765`, `f. 281`) or `No. 566` (`f. 290`).
2. **Codebook / conversion-table identification:** Check whether the 4th edition of the German naval *Verkehrsbuch* (VB) or an Admiralstab *Satzbuch* / *Geheimklappe* conversion table matches a `100`-entry page structure (`(d0,d1,d2)` preserved within a message, per-key table switching across messages).
3. **Blind test on held messages:** Transcribe `Nos. 509, 510, 511, 513, 525, 567` on Roll 278 and test both the `(d0,d1,d2)` clustering and the `d2 == d3` deficit out of sample.

## 5. Verification

Run inside this sortie folder (pure Python 3 stdlib):
```
python replay_cat12026.py
python verify_cat12026.py
```
