# Hunt 17B Report — Lord Manchester (1783) Diplomatic Cipher Dispatch

**Verdict:** **`TRAFFIC_CARD_ONLY`** — Unsolved single-letter two-part British Foreign Office nomenclator (`N = 173`, `S = 143`, `IC = 0.002487`, range `9–3937`). No key or parallel text is publicly available online (and GCHQ itself tested `N/N` 1795 and `Q/Q` 1806 in January 1988 and failed to break it). However, primary-source archival retrieval and pixel-level paleography yielded **five major corrections and discoveries** that overturn widely copied web/secondary-source metadata.

---

## 1. Provenance & Prior Credit

- **Primary Published Source (retrieved & verified):** NSA *Cryptolog*, Vol. XIV, No. 4 (**Issue #109**, 4th Issue 1987), pp. 22–25 (`DOCID: 4010011`, MDR Case `#54779`, declassified 17 October 2012): *"BUSMAN'S HOLIDAY: A British Diplomatic Cipher of 1783"*. States the letter came from a private collector via a wartime GCHQ veteran and an NSA intermediary. Notably, **Issue #109 printed only the two-page high-contrast scan (pp. 24–25) and a Thomas Jefferson comparison page (p. 23) — NO transcription.**
- **Follow-Up Declassified GCHQ Cables (newly surfaced for this dossier):** NSA *Cryptolog*, Vol. XV, No. 1 (**Issue #110**, 1st Issue 1988), pp. 26–27 (`DOCID: 4019714`), publishing:
  - A reader letter (`R223`, p. 26) comparing the cipher to a Beale/book cipher; and
  - **Two declassified GCHQ cables** (p. 27) — **Cable `#3043` (`210838Z JAN 88`)** and **Cable `#3212` (`251628Z JAN 88`)** — identifying the exact **4,200-group, two-part Foreign Office cipher family** (`1795 N/N`, `1806 Q/Q`, `1809 R/R`, `1820 T/T`) and reporting that neither `N/N` nor `Q/Q` worked on Lord Manchester's dispatch.
- **Prior Secondary Coverage (credited):**
  - Klaus Schmeh, *Cipherbrain* (*ScienceBlogs.de*, 2 March 2014), *"The Manchester Cryptogram"* (introduced the popular online transcription carrying `"Sep 20, 1783"`).
  - Eugen Antal, *HCPortal* (*Portal of Historical Ciphers*, STU Bratislava), entry *"A British diplomatic cipher of 1783"* (cataloged as unsolved).
- **Gate-1 Check:** `0` hits on `dbourdeau/cyphersolver`; `0` published decrypts across *Cryptolog* #109–#113, Archive.org, *Cipherbrain*, and *HCPortal*.
- **Repository Provenance Note:** The recon bundle indexed this item alongside `umich-wcl-M-1536man`. Our *Cryptolog* #109 retrieval shows the 1987 scan originated from a private collector's purchase rather than a cited Clements Library call number; no public Clements Library record linking `M-1536man` to Manchester–Stepney (Oct 1783) was confirmed in open web search.

---

## 2. Primary-Scan Paleographic Corrections

Every header line, clear-text word, catchword, punctuation mark, and all `174` raw-transcript numerical slots were visually audited on `manchester_1783_p1_hires.png` (`1194×1379`) and `manchester_1783_p2_hires.png` (`1114×1002`), cross-checked against *Cryptolog* #109 pp. 24–25 (`DOCID: 4010011`, identical high-contrast microfilm/photocopy master — no cleaner grayscale layer exists in the PDF).

| Item | Online / Raw Transcript | Verified Primary Scan | Evidence & Impact |
| :--- | :--- | :--- | :--- |
| **Header date** | `Fontainbleau Sep 20, 1783` | **`Fontainbleau Octr. 20. 1783`** | Underscored superscript `r` unmistakable on p. 1 top-right. Reconciles internal body (`Sept. 2d` — 7 weeks Berlin → Fontainebleau) and Court stay (Oct–Nov 1783; Marie Antoinette miscarried 1 Nov 1783). |
| **Internal date** | `dated Sep 2nd` | **`dated Sept. 2d`** | Superscript `d`; matches 7-week transit from Berlin. |
| **p. 1 L10 #8 (`idx 95`)** | `2784` | **`2734`** | Open-left curved `3` (matching `3438`, `3137`, `3693`), not closed `8`. |
| **p. 1 L11 #9 (`idx 106`)** | `3287` | **`3278`** | Unmistakable sharp `7` followed by double-loop `8` (digit transposition in transcript). |
| **Catchword (`p. 1→2`)** | `2622` counted twice (`N=174`) | **1 catchword + `2622` at p. 2 L1 #1 (`N=173`)** | Footer right of `Sr. John Stepney, &c. &c. &c.` is a standard 18th-c. page-turn catchword anticipating p. 2 line 1. Removes 1 spurious repeat (`N/S` `1.2168→1.2098`, `IC` `0.002525→0.002487`). |
| **p. 1 footer** | `S John Stepney` | **`Sr. John Stepney, &c. &c. &c.`** | Standard diplomatic style for Sir John Stepney, 8th Bt. (British Envoy Extraordinary at Berlin, 1782–1784). |
| **p. 2 clear text** | `till` | **`'till`** | Leading apostrophe on p. 2 line 2 of clear text. |
| **p. 2 L4 (`idx 166–167`)** | `77.956.` | **`77. . 956.`** | Two distinct baseline periods with a visible blank gap (likely stray mark or minor clerk slip; preserved in verified file). |

### Confirmed Non-Corrections (Checked at 4× Nearest-Neighbor Typology Zoom)

- **`p. 1 L13 #2` = `1998`** (NOT `1498`): Side-by-side 4× typology (`typology_4_vs_9.png`) proves both middle digits match the clerk's oval-top `9` (`1986`, `1936`, `2961`, `2894`, `3498`), lacking the right-extending horizontal bar of every `4` (`1444`, `1245`, `1145`, `1242`, `2894`, `2694`, `493`, `497`, `498`).
- **`p. 2 L3 #4` = `2985`** (NOT `2485`): Confirmed oval-top `9`.
- **`p. 1 L11 #4` = `3000`** (NOT `6000`): Matches `3000` at p. 1 L2 #3 and p. 2 L4 #4; lacks the tall ascending right-leaning stem of `6`.
- **`p. 1 L1 #1` = `3693:`** (with upper dot): Final digit matches `3` (`3423`, `3137`); carries an extra upper dot aligned above the period (ink speck or colon mark).
- **Trailing-`5` colon artifact explained:** All `16` tokens ending in `5` (`65`, `1765`, `1795`, `1555`, `1205`, `685`, `2615`, `1175`, `665`, `3905`, `1245`, `1145`, `2985`) show the top-right downward serif hook of the clerk's `5` detached by high-contrast binarization, visually mimicking a colon (`:`) right above the baseline period (`.`).

Verified transcription saved to `manchester_1783_verified.txt`.

---

## 3. Declassified GCHQ Technical Context (*Cryptolog* #110, p. 27)

Two GCHQ cables declassified in *Cryptolog* #110 (`DOCID: 4019714`, 1st Issue 1988, p. 27) — visually verified directly from `cryptolog_110.pdf` p. 29 (correcting multiple OCR errors in Archive.org's `djvu.txt`, such as `4800→4200`, `1880→1820`, `3800→5200`, `0810838→210838Z`) — establish the exact British Foreign Office cipher family:

- **Cable `#3043` (`210838Z JAN 88`, FM GCHQ):**
  - Compares the 1783 dispatch to two Cipher Museum books dated `1809 (R/R)` and `1820 (T/T)`: *"BOTH ARE TWO-PART WITH 4200 GROUPS, OF WHICH 102 ARE INSTRUCTION GROUPS (EG TAKE ONLY THE FIRST SYLLABLE OF THE PRECEDING NUMBER)."*
  - Notes homophonic alternatives for common values (`19/19` end syllabic spell, `4/4` full-stop, `5/5` for `a`) and complex syllabic/word entries (e.g. `HUR,RICANE`, `T,FUL`, `RY,RIED`).
  - Notes FCO held earlier versions `Q/Q (1806)` and `N/N (1795)`, and cites Kahn (*The Codebreakers*, pp. 173–174) that Paris in `1778/83` held `K/K` through `P/P`.
- **Cable `#3212` (`251628Z JAN 88`, FM GCHQ):**
  - *"NEITHER N/N NOR Q/Q WORKED THE ORACLE."*
  - Exact group ranges (all two-part, instruction values all identical): **`N (1795): 1–4200`**, **`Q (1806): 1001–5200`**, **`R (1809): 1–4200`**, **`T (1820): 301–4500`**.
  - Notes *"POSSIBLE THAT PUBLIC RECORDS OFFICE MAY HAVE SOMETHING."*

---

## 4. Quantitative Structural Analysis (`N = 173`, `S = 143`)

| Metric | Verified (`N=173`) | Raw Transcript (`N=174`) |
| :--- | ---: | ---: |
| Tokens (`N`) | **173** (`136` p.1 + `37` p.2) | 174 (incl. catchword `2622`) |
| Unique codes (`S`) | **143** | 143 |
| `N / S` ratio | **1.2098** | 1.2168 |
| Index of Coincidence (`IC`) | **0.002487** | 0.002525 |
| Shannon entropy (`H`) | **7.0588 bits** | — |
| Code range | **`9 – 3937`** (mean `1714.7`, median `1504.0`, SD `1197.6`) | `9 – 3937` |
| Multiplicity histogram | `{1: 119, 2: 19, 3: 4, 4: 1}` | — |
| Repeated bigrams | **`1`**: `(566, 77)` ×2 (`p1 L4 #5–6`, `p2 L4 #1–2`) | — |
| Lag-1 / Lag-2 / Lag-3 repeats | `0 / 0 / 0` (`min_gap = 8`, `mean_gap = 61.37`) | — |
| Last-digit uniformity `χ²` (df=9) | `11.57` (all tokens); `6.72` (unique codes) | — |

### Code-Band Distribution vs Uniform `[1, 4200]`

| Band | Observed | % | Unique | Expected (`[1, 4200]`) | Ratio |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **`1–102` (GCHQ instruction zone)** | **16** | **9.2%** | 12 | 4.20 | **`3.81×`** |
| `103–999` | 44 | 25.4% | 36 | 36.95 | `1.19×` |
| `1000–1999` | 46 | 26.6% | 39 | 41.19 | `1.12×` |
| `2000–2999` | 29 | 16.8% | 26 | 41.19 | `0.70×` |
| `3000–3999` | 38 | 22.0% | 30 | 41.19 | `0.92×` |
| `4000–4200` | 0 | 0.0% | 0 | 8.28 | `0.00×` |

### Key Statistical Findings (Honest Separation of Signal vs Noise)

1. **Strong `1–102` enrichment corroborates GCHQ's 102-instruction-group structure:** `16/173` observed vs `4.20` expected under uniform `[1, 4200]` (**exact binomial `P = 6.00 × 10⁻⁶`**). All 16 actually sit in **`9–97`** (`[9, 9, 9, 10, 19, 39, 46, 56, 57, 61, 65, 65, 66, 77, 77, 97]`), followed by a clean gap to `111`.
2. **Excluding `1–102`, the body (`103–3937`) flattens to uniform two-part random coding:** Full `[1, 4000]` quartiles `[60, 47, 31, 35]` strongly reject uniformity (`χ² = 11.86`, `df = 3`, `p = 0.0079`), whereas `[103, 4000]` (`n = 157`) quartiles `[44, 47, 31, 35]` drop to **`χ² = 5.65` (`df = 3`, `p = 0.1302`)** — consistent with a randomized two-part nomenclator body.
3. **Round-thousand enrichment (`P = 3.15 × 10⁻⁵`):** **`3000`** occurs **`3×`** (`p1 L2 #3 [idx 9]`, `p1 L11 #4 [idx 101]`, `p2 L4 #4 [idx 168]`) and **`2000`** occurs **`1×`** (`p1 L11 #6 [idx 103]`) — `4` multiples of `1000` vs `0.173` expected (`23.1×`; `5` multiples of `100` incl. `1100` at `idx 6`, `P = 0.0308`). Because `3000` recurs across gaps of `92` and `67`, it is unlikely to be a single numeric date/amount and likely represents either a high-frequency word/function marker or an anchor slot.
4. **Empty middle desert for `≤ 102` codes (`p = 0.0039`, 20k MC):** All `16` tokens `≤ 102` lie in `idx 1–67` (`11`, `16.4%`) or `idx 135–173` (`5`, `12.8%`). **Zero** occur across the `67` consecutive middle tokens `idx 68–134` (`mean = 1944.8` vs opening `1317.6`).
5. **Mild positional drift (flagged honestly, not claimed as 1-part):** `value-vs-position r = +0.1894` (`2-tail MC p = 0.0123`), remaining `r = +0.1788` (`p = 0.0251`) even excluding `1–102`. However, `lag-1 autocorr r = +0.1141` (`p = 0.1351`) is null, so there is no evidence of direct sequential/alphabetical 1-part ordering.
6. **Weak gap dispersion (not strict anti-repeat):** `lag-1 = lag-2 = lag-3 = 0`, `min_gap = 8` (`MC P ≥ 8 = 0.0438`), `mean_gap = 61.37` (`MC P ≥ 61.37 = 0.0639`). Marginal only — consistent with standard diplomatic homophony plus ordinary word spacing on `N = 173`.
7. **Repeated codes (`24` distinct, `54` slots):** Highest frequency is **`566` (`×4`)**, followed by **`9` (`×3`)**, **`1504` (`×3`)**, **`3000` (`×3`)**, **`3560` (`×3`)**, and `19` pairs (`65, 77, 576, 678, 809, 956, 970, 1291, 1350, 1359, 1437, 1618, 2450, 2615, 2694, 3056, 3364, 3423, 3905`). Notable final token: **`10`** (`idx 173`, immediately before clear text *"The Court is now at Fontainbleau..."*), plausible candidate for a full-stop or end-cipher instruction code in the `1–102` band (unproven without key).

---

## 5. Archival Leads Tested & Next Steps for Future Recovery

- **Tested (negative / no parallel text online):**
  - *Cryptolog* #109–#113 (`archive.org`): full text retrieved; #110 holds the two GCHQ cables, #111–#113 hold `0` follow-ups.
  - *HMC Eighth Report, Appendix, Part II: Manuscripts of the Duke of Manchester* (1881): not located by title search on Archive.org.
  - *Memorials and Correspondence of Charles James Fox* (Vol. II, 1853, `in.ernet.dli.2015.31012`) & *Correspondence of King George III* (1927): indexed; no parallel Stepney letter surfaced.
  - *Cipherbrain* (`scienceblogs.de`): URL returned HTTP 404 on direct fetch; web index confirms no published solution.
- **Best Physical Archival Targets (per GCHQ `#3212` & FO structure):**
  - **The National Archives (UK), `FO 64/4`** (Prussia — Sir John Stepney's 1783 Berlin dispatches & deciphered enclosures) and **`FO 95` / `FO 27`** (France 1783 — Duke of Manchester embassy cipher series `K/K` through `P/P`).
  - **GCHQ Cipher Museum / FCO historical cipher holdings** — specifically matching the **102-instruction-group** two-part `1–4200` family (`N/N 1795`, `R/R 1809`), since GCHQ `#3212` explicitly noted *"INSTRUCTION VALUES ALL THE SAME."*

---

## 6. Deliverables & Proof Plate

- Verified transcription: `manchester_1783_verified.txt`
- Analysis scripts & JSON: `analyze_manchester1783.py`, `deep_stats_manchester1783.py`, `analysis_output.json`, `build_results.py`, `hunt17b_results.json`
- Paleography & statistical proof plate: `plates/manchester1783_verification_plate.png` (`1960×1480`)
- Supporting scan plate: `plates/c110_p29.png` (*Cryptolog* #110 p. 27 / PDF p. 29) *(zoom strips `typology_4_vs_9.png`, `typology_358.png` retained in working dossier)*
- Deterministic verifier: `verify_hunt17b.py`
