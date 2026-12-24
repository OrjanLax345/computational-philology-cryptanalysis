# Report: Catalogue ID 7065 — British Baltic Mission Cipher Traffic via Riga (18 July 1919)

- **Verdict:** `TRAFFIC_CARD_ONLY` (unrecovered British Baltic mission 5-digit cipher/codebook; no plaintext or key identified)
- **Escalation Nomination:** **No (`nominate: false`, `NONE`)**
- **Archive:** Central Military Archive (CAW–WBH), Warsaw — Division II NDWP, `I.301.8.628` part 1, PDF p. 54 (ink folio `52`)
- **Intercepting Station:** *Polowa Stacya Radiotelegraficzna Nr. 6*, headed `dnia 18. lipca 1919.`
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity)
- **License:** MIT

## 1. Document Profile & Routing Identification

PDF p. 54 (`I_301_8_628_1.pdf`, SHA-256 `e7e51e06b71abd8f8f62438a171fb0936683aa1099823fa8d1a735735df42e07`) carries five sections logged on 18 July 1919:

1. **Block 1 (`SAF (?) de Riga:`):** 56 complete 5-digit groups + 1 partial (`064--`) = **57 tokens**, preceded by `----`, ending `repeated british helsingfors astoria troopers =`.
2. **Block 2 (`SAF (?) de Riga:`):** 37 complete 5-digit groups + 6 partials (`9912-`, `3039-`, `96---`, `47---`, `1624-`, `264--`) = **43 tokens**, preceded by `_____ .`, ending `repeated british helsingfors astoria =trooper = x x x`.
3. **Block 3 (`SAF :`):** **20** six-digit `ABABAB` triple-repeat 2-digit groups (`494949` through `070707`, with typed `7070707` canceled by an ink slash to `707070`).
4. **Plaintext service note (`Riga:`):** *"suggests possibly local conddeons [conditions] the faultein fotare ftelegrans arisent [in future telegrams are sent] by wireless to stockholm and cublid [cabled] helsingfors what will be the minemum delae [minimum delay] at stockholm reply british riga kk ="*
5. **Unrelated news intercept (`Carskie Sioło de Budapeszt:`):** German-language text on Austro-Hungarian food crisis (continues onto folio 53).

### Callsigns & Published Routing Instructions
- **`SAF`** = **Vaxholm Radio** (Swedish coastal wireless station serving Stockholm, est. December 1914), matching the `Riga:` plaintext note describing wireless relay to Stockholm and cable onward to Helsingfors.
- **`SAJ`** (on companion p. 56) = **Karlsborg Radio**.
- **`Troopers`** and **`Astoria`** match paragraph 13 of the British Baltic Mission instructions (`SERIALSET 07610`, p. 39, `e7c549f2...`): *"You will address all telegrams to the war office ('Troopers, London')... During the continuance of the Peace Conference important telegrams should be repeated to Astoria, Paris, for the chief of the military section of the British delegation."*

## 2. Full Transcription

All 120 numeric tokens (`cat7065_groups.tsv`) were transcribed from the 6372 × 10202 px render of PDF p. 54 using contrast-enhanced strips and 1:1 RGB crops. Two faint-ribbon `'8'` glyphs were confirmed and corrected via 1:1 zoom (`86360` at B1 seq 6, alt `36360`; `29668` at B2 seq 36, alt `29666`).

**Block 1 (`56` complete + `1` partial):**
```
---- 56313 33996 92909 00687 13405 86360 00589
     15551 90170 07623 31016 60710 94669 09159 34319
     97219 34800 72005 31940 26792 37302 21327 52908
     44073 43702 64151 39162 23654 51500 03927 03193
     23700 26659 064-- 26659 06236 72301 90141 79021
     25793 66754 06759 80660 23786 00244 25079 12967
     12967 32021 71496 72003 01572 57465 07657 50761
     54515 69963  repeated british helsingfors astoria troopers =
```

**Block 2 (`37` complete + `6` partials):**
```
_____ 12876 9912- 31136 71695 - 73730 98717 77053
      49723 73471 17766 31760 17724 15552 70440 3039-
      96--- 93730 01065 71110 79654 27462 92522 52156
      41544 74269 60947 75479 96475 47--- 96475 47076
      64467 12150 64779 55045 29668 1624- 03789 77079
      264-- 14406 69467 51634  repeated british helsingfors
      astoria =trooper = x x x
```

**Block 3 (`SAF :`, `20` triple-repeat 2-digit groups):**
```
494949 636363 939393 161616 070707 414141 626262
161616 161616 616161 272727 333333 707070/ 606060
343434 121212 484848 888888 797979 070707 = ______
```

All 3 exact 5-digit repeats are **adjacent garble/line-wrap retransmissions** (`26659 064-- 26659`, `12967 / 12967`, `96475 47--- 96475 47076`). After deduplication, **zero** repeats occur within B1 (54 unique), within B2 (36 unique), or across B1 and B2 (**90 unique** total).

## 3. Statistical Analysis & Station-No.-6 Control Check

Across the **90 unique complete 5-digit groups** (450 digits):

- **Full numeric spread:** All 5 digit positions contain all 10 digits (`[10, 10, 10, 10, 10]`).
- **No check-digit or modulus rule:** `val mod 3` (`χ² = 1.27`, df=2), `val mod 9` (`χ² = 4.00`, df=8), `val mod 11` (`χ² = 14.13`, df=10), `digit_sum mod 10` (`χ² = 4.44`, df=9).
- **Digit `'8'` deficit (negative-control tested!):**
  - Combined B1+B2 unique digits: `{'0': 61, '1': 48, '2': 41, '3': 42, '4': 40, '5': 44, '6': 54, '7': 64, '8': 11, '9': 45}` (`χ² = 42.53`, df=9; binomial `P(X ≤ 11 | n=450, p=0.1) = 3.55 × 10⁻¹⁰`).
  - **Control check on PDF p. 55 (`Moskwa:`):** The unrelated same-day Soviet 5-digit block typed by the same station/operator also shows only ~6 `'8'` digits in ~300 digits (~`2.0%`), whereas Block 3 (`SAF :`) types `484848` and `888888` clearly. Thus the `'8'` deficit is flagged as a likely **Station No. 6 reception/copying artifact** (not a British cipher property).
- **Block 3 (`SAF :`):** 20 two-digit values (`07`–`93`) transmitted with 3× repetition (`ABABAB`); `16` appears 3× and `07` appears 2×.

## 4. Mandatory 5-Check Escalation Summary

1. **Check 1 — Companion Folder Sweep (`RUN`):** Examined pp. 52–57 and p. 64 individually plus contact sheets covering 32 pages across the 100-page PDF `I_301_8_628_1.pdf`. Found zero additional `SAF (?) de Riga` / `astoria troopers` blocks. Nearby pages: p. 52 (`Kowno de Riga`, garbled English plaintext mentioning Gen. Gough and von der Goltz), p. 55 (`Moskwa:`, separate Soviet 5-digit cipher), p. 56 (`Carlsborg de Carskie Sioło`, `SAJ` meteorological SYNOP messages), p. 64 (`???`, unrelated 5-digit intercept).
2. **Check 2 — `digit-perm` 120 Sweep (`RUN`):** Swept all `5! = 120` digit permutations on the 93 complete 5-digit groups via `escalation_checks.py`. All 5 positions hit cardinality 10 (`[10, 10, 10, 10, 10]`); identity `ABCDE` scored `0.05` (cyclic tie-break only; zero restricted positions).
3. **Check 3 — Block/Route Transposition (`NOT_APPLICABLE`):** Numeric 5-digit cipher/codebook traffic (plus 2-digit `ABABAB` block), not a letter transposition cipher.
4. **Check 4 — Sibling Target Lookup (`RUN`):** Offline lookup across 984 indexed entries and 1,919 directories returned other CAW–WBH intercepts (`klub1920no158`, `chicherin1919caw6241`, `swet1921no187`, `chicherin1919no1499`, `djim1921`), none matching this British Baltic mission routing or codebook.
5. **Check 5 — Free-Homophony & Full Corpus (`NOT_APPLICABLE`):** Single intercept sheet (`pages_available = 1`, `pages_transcribed = 1`), not a dual-row or multi-header numeric table. All 120 tokens across all 3 blocks transcribed and pooled.

## 5. Escalation Decision & Reproducibility

**Not nominated (`nominate: false`, `NONE`):** with 90 unique complete 5-digit groups spanning `00000–99999`, zero cross-block overlaps, no modulus/permutation hook, and no companion British blocks found in `I_301_8_628_1.pdf`, a Tier-2 deep strike lacks a viable attack vector unless the British Baltic mission codebook or parallel Kew/FO 371 plaintext dispatch is recovered.

Run `python -B verify_cat7065.py` and `python -B replay_cat7065.py` to reproduce all counts, statistics, and SHA-256 checks.
