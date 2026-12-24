# Catalogue #11217 — Moscow to Kopp (Berlin), SWET Wire 327, 11 July 1921

## Verdict
**`TRAFFIC_CARD_ONLY`** — Confirmed SWET five-digit radiogram, **truncated at counter `00050`** with no closing indicators or signature. Exhaustive sweep against the published `swet1921` substitution table, `decimal.txt` indicator scheme, and all 53 unique published column orders did not produce coherent Russian plaintext. **Escalation recommended (`HIGH`)** because the exact same archival page hosts a readable SWET wire (`nr 324`, order `032`) and `#11217` shows a distinct `0`-deficit (`6.1%` overall, `0/48` in position 0) and non-`0xx` opener (`17935 → 745`).

## Primary Witness & Archival Context
- **Repository:** Central Military Archive (CAW-WBH), Warsaw — Division II NDWP
- **Shelfmark:** `I.301.8.660` part 1, PDF p. 107 lower (marginal ink `83`; top of sheet marked `L.283 / 106`)
- **PDF artifact:** `I_301_8_660_1.pdf` (`138,434,621` bytes, SHA-256 `87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20`, 140 pages)
- **Header (verbatim):**
  ```
  Poz de Msp dnia 11/7 godzina 2340
  de moskau nr 160 w 72 11/7 1152 folpred Kopp Berlin nr 327 swet
  ```
- **Counters:** `00025` (after group 25) and `00050` (after group 50). The sheet terminates cleanly right after `00050` with no closing `= 11 juli ... nr ...` line.

## Verbatim Transcription (50 Five-Digit Groups)
Full per-group annotations are in [`cat11217_groups.tsv`](cat11217_groups.tsv).

- **Line 1 (13):** `17935 42188 35546 13019 97002 4???? 26283 32783 96243 20561 69450 24431 19035`
- **Line 2 (12 + `00025`):** `?7197 20668 98112 97842 29246 77835 78116 81155 52250 26478 91542 43461 [00025]`
- **Line 3 (13):** `51431 92411 79531 10666 20684 29883 43758 76521 24501 15302 53331 28319 10434`
- **Line 4 (12 + `00050`):** `65305 65964 67838 83333 58711 18195 95946 50974 62614 52223 41906 43556 [00050]`

### Transcription Uncertainties & Overstrikes
- Group 6 (`4????`): typed as `4...` followed by a blank space matching one five-digit group.
- Group 14 (`?7197`): left-margin paper tear removes the first digit.
- Group 26 (`51431`): faint left edge; first digit reads `5` (less likely `9`).
- Group 33 (`76521`): first digit overstruck (`7` over `6`).
- Group 38 (`10434`): third digit overstruck (`4` over `6`).
- Group 39 (`65305`): left edge faded; fifth digit shows a `5`/`6` overstrike.
- Group 47 (`62614`): final two digits heavily overstruck (`14`/`11`/`41`).

## Cryptanalytic Summary & Escalation Checks (1–5)
1. **Check 1 — Companion Folder Sweep (`HIT`):**
   - **PDF p. 107 upper (`#11216`, nr 323 to Brodowski, `4191/spe`):** four-digit groups ending `3399 33` (SOLNZE family, incompatible with five-digit SWET).
   - **PDF p. 107 middle (`nr 324`, `de moskau nr 151 w 112`, 10 July 1921, `4192/s`, `tschitscherin`; matching catalogue `#9160`):** complete five-digit SWET wire ending `37102` (`→ 032`). **Decoded cleanly** with the published `swet1921/key.tsv` and `pool.tsv` order `032` (`L=460`, DVP 4-gram LM `=-2.932`, continuous Russian: `попостановлетею.цека...длялочениявгерманию...горбунова...`). Note: this message is absent from `swet1921/wires.json` and served purely as an independent live decoder verification on the exact same sheet.
   - **PDF p. 106:** German numeric ciphers (`L.283 / 105`).
   - **PDF p. 108:** four-digit Litvinov dispatch (`11/7 0815`) and Berlin `nr 511` (`7 juli 1921 s wt`); no continuation of `nr 327` / relay `160`.
2. **Check 2 — Intra-Group Digit Permutation (`RUN`):**
   - `escalation_checks.py digit-perm` on 47 intact 5-digit body groups (`120` permutations): position unique counts `[9,10,10,10,9]`, identity `6.05`, best cyclic rotation `EABCD` `9.05` (`z=1.76`).
   - Across 48 legible body groups, position 0 contains **zero `'0'` digits** (`p = 0.9^48 = 0.0063`). Overall `'0'` share in the stripped body is `14/231` (`6.1%`), whereas published `swet1921` pair weights predict `~13.0%` in `d1` and adjacent `nr 324` shows `63/467` (`13.5%`).
   - Four triple/quadruple runs occur: `10666`, `53331`, `83333`, `52223`.
   - Digit IC is `0.1019` (vs `0.1038` on `nr 324` and `0.1000` uniform).
3. **Check 3 — Columnar Route Transposition (`RUN`):**
   - Verified our SWET strip-digit-3 + column-fill decoder on published reference wire `327` (2 May 1921, order `082`, `L=110`) and on adjacent `nr 324` (order `032`, `L=460`).
   - Swept all **53 unique SWET column orders** (`pool.tsv`, `later031.txt`, `wires.json`) across grid lengths `L ∈ [len(s), len(s)+150]`, start offsets `cut ∈ [0..8]`, damaged group-6 widths `{0, 4, 5}`, complete vs truncated strip rules, and both direct and inverse permutation conventions using the DVP SSSR 4-gram Russian LM (`dvp.u32.gz`, 30-letter folded alphabet).
   - Zero coherent Russian plaintext emerged (best truncated fragment `LM=-2.803`, `n=55` windows on `081_322`; best complete `LM=-3.528`).
4. **Check 4 — Sibling Keys & Shifts (`HIT`):**
   - Fetched published `swet1921` artifacts (`key.tsv` SHA-256 `7d0a1868...`, `decimal.txt`, `pool.tsv`, `wires.json`, `later031.txt`).
   - Tested direct substitution plus all 100 mod-100 shifts and all 100 digit-wise `(d1+a, d2+b) mod 10` shifts on the stripped body; none produced Russian (best mod-100 `LM=-3.208`, best digit-wise `LM=-3.429`).
   - Opener `17935` maps under `decimal.txt` to `745` (not a `0xx` order label).
5. **Check 5 — Free-Homophone / Multi-Page Check (`NOT_APPLICABLE`):**
   - Single truncated telegram sheet (`pages_available=1`, `pages_transcribed=1`); not a multi-header table. All 50 visible groups and both counters transcribed verbatim.

## Recommended Follow-Up
- Locate a complete copy of Moscow relay `160` / `nr 327` (`11 July 1921, 11:52`, `w 72`) in `CAW I.301.8.660/2–6`, `I.301.8.663`, or `NARA M316-043/044`.
- Run simulated annealing over widths `14–32` against the fixed `swet1921` substitution table, and test shifted/superenciphered variants (accounting for the `pos 0` `'0'` deficit) as well as the separate SWET Latin/German table.

## Reproduction
```bash
python -B verify_cat11217.py
python -B replay_cat11217.py
```
Both scripts are standalone and pass cleanly from an isolated temporary directory without external dependencies or archival PDFs.
