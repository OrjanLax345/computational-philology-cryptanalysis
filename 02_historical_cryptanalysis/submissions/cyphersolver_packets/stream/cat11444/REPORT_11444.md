# Catalogue 11444 — Henry Clay Pierce ("Wingquill") to José Yves Limantour (29 May 1911)

**License: MIT** (see `LICENSE`).
**Verdict:** `FULL_BREAK` (via contemporary archival translation filed five leaves later in the same folder).
**Target:** `CEHM-Carso, CDLIV.2a.1910.23.218` (CEHM Archivo No. 279,878; `CDLIV.2a.1910.23.218.0001.jpg`).
**Contemporary Translation:** `CEHM-Carso, CDLIV.2a.1910.23.223` (`CDLIV.2a.1910.23.223.0001.jpg`, headed *"Translation Personal"*, signed *"H C Pierce"*).

## 1. Summary & Prior-Work Check

The upstream record (`docs/solve/11444.html`) states: *"Unread as far as checked. No decipherment on the scan of 2a.1910.23.218"* and *"Not yet attempted by the project."* Searching the upstream repository for `2a.1910.23.223` returns `0` hits.

An archival neighbor sweep of `CDLIV.2a.1910.23.214` through `.226` located **Henry Clay Pierce's own handwritten English translation** (`"Translation Personal"`) on leaf `223` (`CDLIV.2a.1910.23.223.0001.jpg`), which maps 1-to-1 onto all **54/54** wire tokens of telegram `218` (matching the header word count `54` in `180 NEWYORK 54 BKX`).

> **Epistemic honesty note:** This is a **contemporary archival solution**, not a ciphertext-only break of the codebook. All `20` unique active code words (`22` occurrences = `2` attested `>= 2x` + `18` singletons `1x`) are established directly by pairing the wire text (`218`) with Pierce's own translation (`223`).

## 2. Source Scans & SHA-256

| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `CDLIV.2a.1910.23.218.0001.jpg` | CEHM-Carso, CDLIV.2a.1910.23.218 (target telegram, 29 May 1911) | 1046978 | `8cb44270cdee53935fb5e226664d94bbbe3936ee3d1581b689c2a68851a47cb2` |
| `CDLIV.2a.1910.23.223.0001.jpg` | CEHM-Carso, CDLIV.2a.1910.23.223 (contemporary handwritten 'Translation Personal' by H. C. Pierce) | 649953 | `c447b0607cf5757e68bab1031a5726b0e1a2dafb0a2a9ae261cfa16e4a9364e5` |

## 3. Verbatim Raw Transcription (`218`) vs. Contemporary Translation (`223`)

**Header:** `180 NEWYORK  54  BKX` / `HONORABLE  J Y LIMANTOUR  MEXICO` (stamp: `MAY 29 1911`, `3.5PMC...`, `NOT SIGNED`)

**Raw ink body (`54` tokens):**
`PLAINTFUL FOR PIEMAN HELMSCHILD REQUESTED WISTFUL ORINGUE ENDLONG UNDERPROP SO CAN BLINDFOLB WHIPTOP AND HAVE FULL ORGANSIN IN DIRECTORAT STOP WITH WHOM SHOULD AVCID DISRUPT JARVEYS AND OTHERS RELATING TO UNDERPROP PLEASE KOORDISH WITH DEEPEST SYMPATHY AND ALWAYS BLAVELLE SERVE SAVABLE AND KINDEST REMENBRANCES FROM MRS WINGQUILL VIRGINIA AND MANGROVE PROFUSELY AND SCORCHING WINGQUILL`

**Contemporary translation (`CDLIV.2a.1910.23.223.0001.jpg`):**
> Thanks for telegram — I have requested M G Ribon's resignation as director National Rys of Mexico so I can appoint J N Galbraith and have full representation in directorate Stop. With whom should I communicate in the matter, and others relating to National Railways? Please keep me advised regarding your movements — with deepest sympathy and always anxious to serve you and kindest remembrances from Mrs Pierce Virginia and myself to you and yours. H C Pierce

**Metrics (programmatically verified by `replay_11444.py` and `verify_11444.py`):**
- Total wire tokens: **54** (matches header check count `54`)
- Explained tokens: **54/54 (100.0%)**
- Code tokens: **22** occurrences = **20** unique active code words (**2** attested `>= 2x`: `UNDERPROP`, `WINGQUILL` + **18** singletons `1x`)
- Plain tokens: **32** occurrences (including `DIRECTORAT` truncated to 10 chars, `REMENBRANCES` clerk slip, `STOP` telegraph punctuation, and `CAN` with elided `I`)

## 4. Clerk Slips, Overstrikes & Telegraph Truncation

- **Token 12 (L2):** Raw ink reads `BLINDFOLB` (`B` overstruck) with a contemporary pencil lowercase `d` written above (`BLINDFOLD` = *appoint*).
- **Token 19 (L3):** `DIRECTORAT` — 10-character telegraph word-length truncation of *directorate*.
- **Token 24 (L3):** Raw ink reads `AVCID` (probable clerk/wire slip for `AVOID`, meaning *I communicate*).
- **Token 44 (L5):** Raw ink reads `REMENBRANCES` (N for M typo for *remembrances*).

## 5. Active Code Table (`20` Unique Entries = `2` Repeated + `18` Singletons)

All `20` entries occur `>= 1` time in `218` (`0` unused entries). Note the structural split: **16/16** non-`A`-initial phrase/word entries exist in the 1901 *Western Union Telegraphic Code* (`14` exact + `2` OCR variants: `Helmsohuif`, `Oringud`), yet **0/16** match semantically (`10` are blank reserve slots and `6` carry unrelated printed phrases). All **3** proper-name codewords start with `W` (`WHIPTOP`, `WINGQUILL`, `WISTFUL`) and are absent from all `20` screened books. `AVCID` falls in the `A`-initial range absent from the Internet Archive WU 1901 scan (which begins at `B` / `00001`).

| Code Word | Gloss (`223`) | Occ | Att | WU 1901 # | WU 1901 Note | Category |
|---|---|---:|---|---|---|---|
| `AVCID` | I communicate | 1 | 1x | absent (A-range missing in IA scan) | not in IA WU 1901 scan | phrase/word |
| `BLAVELLE` | anxious to | 1 | 1x | 03449 (OCR 08449) | Why did you not arrange ? [mismatch] | phrase/word |
| `BLINDFOLD` | appoint | 1 | 1x | 03599 | blank slot | phrase/word |
| `DISRUPT` | in the | 1 | 1x | 29989 (OCR 39989) | blank slot | phrase/word |
| `ENDLONG` | as director | 1 | 1x | 37022 (OCR 87033) | On account of ice [mismatch] | phrase/word |
| `HELMSCHILD` | I have | 1 | 1x | 61156 (OCR Helmsohuif) | Will try to reject [mismatch] | phrase/word |
| `JARVEYS` | matter | 1 | 1x | unnumbered | Be sure to record the time carefully [mismatch] | phrase/word |
| `KOORDISH` | keep me advised regarding your movements | 1 | 1x | 78176 | Present yield [mismatch] | phrase/word |
| `MANGROVE` | myself | 1 | 1x | 89732 (OCR 89783) | blank slot | phrase/word |
| `ORGANSIN` | representation | 1 | 1x | 107827 | blank slot | phrase/word |
| `ORINGUE` | resignation | 1 | 1x | 107932 (OCR Oringud) | 18.000 table [mismatch] | phrase/word |
| `PIEMAN` | telegram | 1 | 1x | unnumbered | blank slot | phrase/word |
| `PLAINTFUL` | Thanks | 1 | 1x | 117400 | blank slot | phrase/word |
| `PROFUSELY` | to you | 1 | 1x | 121730 | blank slot | phrase/word |
| `SAVABLE` | you | 1 | 1x | unnumbered | blank slot | phrase/word |
| `SCORCHING` | yours | 1 | 1x | unnumbered | blank slot | phrase/word |
| `UNDERPROP` | National Rys of Mexico / National Railways | 2 | 2+ | 149320 (OCR 149620) | blank slot | organization |
| `WHIPTOP` | J N Galbraith | 1 | 1x | absent | not in WU 1901 | proper_name |
| `WINGQUILL` | Pierce / H C Pierce | 2 | 2+ | absent | not in WU 1901 | proper_name |
| `WISTFUL` | M G Ribon's | 1 | 1x | absent | not in WU 1901 | proper_name |

## 6. Commercial Codebook Screening (`20` Archive.org Texts)

All `20` unique code words were screened verbatim against full-text OCR (`_djvu.txt`) of `20` digitized 1888–1915 telegraphic codebooks on Internet Archive. None passes semantic decoding.

| Archive.org ID | Title | Chars | Exact | OCR Var | Note |
|---|---|---:|---:|---:|---|
| `WesternUnionTelegraphicCode` | Western Union Telegraphic Code (Universal Ed., 1901) | 6,638,870 | 14/20 | 2 | 0/16 semantic match (10 blank, 6 mismatched); A-range absent in IA scan |
| `in.ernet.dli.2015.38270` | ABC Electric Telegraphic Code, 5th ed. (1901, DLI) | 4,193,037 | 6/20 | 0 | 0/6 semantic match (e.g. BLINDFOLD = Porto Rico) |
| `telegraphiccodet00slatuoft` | Slater, Telegraphic Code (1888) | 686,646 | 4/20 | 0 | below threshold |
| `adamscablecodex00compgoog` | Adams Cable Codex (1913) | 311,701 | 3/20 | 0 | below threshold |
| `ciphercodeofwor00shea` | Cipher Code of Words and Phrases (1892) | 253,178 | 3/20 | 0 | below threshold |
| `heathtelegraphic00heat` | Heath Telegraphic Cipher (1900) | 127,809 | 2/20 | 0 | below threshold |
| `liebersstandard02liebgoog` | Lieber's Standard Telegraphic Code (1898) | 3,365,669 | 2/20 | 0 | below threshold |
| `liebrsfivelett00lieb` | Lieber's Five Letter Telegraphic Code (1915) | 4,172,509 | 2/20 | 0 | below threshold |
| `mcneillscode00mcneuoft` | Bedford McNeill's Mining and General Code (1908) | 8,188,277 | 2/20 | 0 | below threshold |
| `privatetelegraph00willrich` | Private Telegraphic Code (1891) | 252,062 | 2/20 | 0 | below threshold |
| `standardtelegrap00liebuoft` | Lieber's Standard Telegraphic Code (1896) | 3,296,284 | 2/20 | 0 | below threshold |
| `mcneillscodearra00mcnerich` | Bedford McNeill's Code (1895) | 2,730,994 | 1/20 | 0 | below threshold |
| `UnicodeUniversalTelegraphicPhraseBook` | Unicode Universal Telegraphic Phrase Book (1896) | 289,944 | 1/20 | 0 | below threshold |
| `dli.ministry.06642` | Telegraphic Code (1896) | 360,983 | 0/20 | 0 | 0 hits |
| `everybodyspocke00saun` | Everybody's Pocket Code (1911) | 974,312 | 0/20 | 0 | 0 hits |
| `imperialcombinat00broo` | Broomhall's Imperial Combination Code (1913) | 1,406,367 | 0/20 | 0 | 0 hits |
| `internationalcab1912inte` | International Cable Directory / Register (1901/1912) | 6,999,080 | 0/20 | 0 | directory only, 0 code hits |
| `moderneconomyte00peycgoog` | Modern Economy Telegraphic Code (1908) | 650,163 | 0/20 | 0 | 0 hits |
| `privatetelegraph00newy` | Private Telegraphic Cipher Code (1897) | 70,216 | 0/20 | 0 | 0 hits |
| `telegraphiccode00amer` | Telegraphic Code (1911) | 55,754 | 0/20 | 0 | 0 hits |

## 7. Complete 1-to-1 Token Alignment (`54/54`)

| # | Line | Raw Ink (`218`) | Canonical | Kind | Reading (`223`) | Note |
|---:|---|---|---|---|---|---|
| 1 | L1 | `PLAINTFUL` | `PLAINTFUL` | code | Thanks | WU 1901 #117400 blank slot |
| 2 | L1 | `FOR` | `FOR` | plain | for |  |
| 3 | L1 | `PIEMAN` | `PIEMAN` | code | telegram | WU 1901 unnumbered blank slot |
| 4 | L1 | `HELMSCHILD` | `HELMSCHILD` | code | I have | WU 1901 #61156 OCR 'Helmsohuif' = 'Will try to reject' (semantic mismatch) |
| 5 | L1 | `REQUESTED` | `REQUESTED` | plain | requested |  |
| 6 | L1 | `WISTFUL` | `WISTFUL` | code | M G Ribon's | Private proper-name code (W-prefix); absent from WU 1901 |
| 7 | L1 | `ORINGUE` | `ORINGUE` | code | resignation | WU 1901 #107932 OCR 'Oringud' = '18.000' table (semantic mismatch) |
| 8 | L2 | `ENDLONG` | `ENDLONG` | code | as director | WU 1901 #37022 (OCR '87033') = 'On account of ice' (semantic mismatch) |
| 9 | L2 | `UNDERPROP` | `UNDERPROP` | code | National Rys of Mexico | WU 1901 #149320 (OCR '149620') blank slot; repeated token #31 |
| 10 | L2 | `SO` | `SO` | plain | so |  |
| 11 | L2 | `CAN` | `CAN` | plain | I can | Pronoun 'I' elided in wire text, supplied in doc 223 |
| 12 | L2 | `BLINDFOLB` | `BLINDFOLD` | code | appoint | Ink overstrike/typo 'B' with contemporary pencil 'd' written above; WU 1901 #03599 blank slot |
| 13 | L2 | `WHIPTOP` | `WHIPTOP` | code | J N Galbraith | Private proper-name code (W-prefix); absent from WU 1901 |
| 14 | L2 | `AND` | `AND` | plain | and |  |
| 15 | L2 | `HAVE` | `HAVE` | plain | have |  |
| 16 | L2 | `FULL` | `FULL` | plain | full |  |
| 17 | L2 | `ORGANSIN` | `ORGANSIN` | code | representation | WU 1901 #107827 blank slot |
| 18 | L3 | `IN` | `IN` | plain | in |  |
| 19 | L3 | `DIRECTORAT` | `DIRECTORAT` | plain | directorate | 10-character telegraph word-length truncation of 'directorate' |
| 20 | L3 | `STOP` | `STOP` | plain | Stop. | Telegraph punctuation |
| 21 | L3 | `WITH` | `WITH` | plain | With |  |
| 22 | L3 | `WHOM` | `WHOM` | plain | whom |  |
| 23 | L3 | `SHOULD` | `SHOULD` | plain | should |  |
| 24 | L3 | `AVCID` | `AVCID` | code | I communicate | Raw ink reads AVCID (likely wire/typing slip for AVOID); absent from WU 1901 (IA scan begins at B/00001) |
| 25 | L3 | `DISRUPT` | `DISRUPT` | code | in the | WU 1901 #29989 (OCR '39989') blank slot |
| 26 | L3 | `JARVEYS` | `JARVEYS` | code | matter | WU 1901 = 'Be sure to record the time carefully.' (semantic mismatch) |
| 27 | L3 | `AND` | `AND` | plain | and |  |
| 28 | L4 | `OTHERS` | `OTHERS` | plain | others |  |
| 29 | L4 | `RELATING` | `RELATING` | plain | relating |  |
| 30 | L4 | `TO` | `TO` | plain | to |  |
| 31 | L4 | `UNDERPROP` | `UNDERPROP` | code | National Railways | WU 1901 #149320 (OCR '149620') blank slot; repeated token #9 |
| 32 | L4 | `PLEASE` | `PLEASE` | plain | Please |  |
| 33 | L4 | `KOORDISH` | `KOORDISH` | code | keep me advised regarding your movements | WU 1901 #78176 = 'Present yield.' (semantic mismatch) |
| 34 | L4 | `WITH` | `WITH` | plain | with |  |
| 35 | L4 | `DEEPEST` | `DEEPEST` | plain | deepest |  |
| 36 | L4 | `SYMPATHY` | `SYMPATHY` | plain | sympathy |  |
| 37 | L5 | `AND` | `AND` | plain | and |  |
| 38 | L5 | `ALWAYS` | `ALWAYS` | plain | always |  |
| 39 | L5 | `BLAVELLE` | `BLAVELLE` | code | anxious to | WU 1901 #03449 (OCR '08449') = 'Why did you not arrange ?' (semantic mismatch) |
| 40 | L5 | `SERVE` | `SERVE` | plain | serve |  |
| 41 | L5 | `SAVABLE` | `SAVABLE` | code | you | WU 1901 unnumbered blank slot |
| 42 | L5 | `AND` | `AND` | plain | and |  |
| 43 | L5 | `KINDEST` | `KINDEST` | plain | kindest |  |
| 44 | L5 | `REMENBRANCES` | `REMENBRANCES` | plain | remembrances | Raw ink clerk typo (N for M) |
| 45 | L5 | `FROM` | `FROM` | plain | from |  |
| 46 | L6 | `MRS` | `MRS` | plain | Mrs |  |
| 47 | L6 | `WINGQUILL` | `WINGQUILL` | code | Pierce | Private proper-name code (W-prefix); repeated token #54; absent from WU 1901 |
| 48 | L6 | `VIRGINIA` | `VIRGINIA` | plain | Virginia | Daughter of Henry Clay Pierce |
| 49 | L6 | `AND` | `AND` | plain | and |  |
| 50 | L6 | `MANGROVE` | `MANGROVE` | code | myself | WU 1901 #89732 (OCR '89783') blank slot |
| 51 | L6 | `PROFUSELY` | `PROFUSELY` | code | to you | WU 1901 #121730 blank slot |
| 52 | L6 | `AND` | `AND` | plain | and |  |
| 53 | L6 | `SCORCHING` | `SCORCHING` | code | yours | WU 1901 unnumbered blank slot |
| 54 | L7 | `WINGQUILL` | `WINGQUILL` | code | H C Pierce | Private proper-name code (W-prefix); repeated token #47; absent from WU 1901 |

## 8. Archival Context (Neighbors `214`–`226`)

- `214` (20 Apr 1911): H. C. Pierce to C. A. Pierce, plain English confirmation instructing J. N. Galbraith (Waters-Pierce Oil Co.) not to arm employees or file claims prematurely.
- `215` (24 Apr 1911): H. C. Pierce to J. N. Galbraith, plain English letter praising Limantour and instructing Galbraith not to act on Ambassador Wilson's suggestions.
- `216` (26 May 1911): Ernst Thalmann to Limantour, separate interlined coded telegram in a different codebook (unrelated sender/code).
- `217` (27 May 1911): Limantour to H. C. Pierce, plain English reply (*"Your telegram received. I will meet your wishes with pleasure."*).
- `219` (8 Mar 1913) & `221` (23 Jul 1913): Plain English letters from H. C. Pierce to Limantour in Paris (the latter mentioning National Railways of Mexico).
- `220`: French telegraph envelope to Limantour at Deauville.
- `222` (14 Mar, year omitted): James H. Robertson night letter to H. Clay Pierce (Austin, TX).
- `223`: H. C. Pierce, *"Translation Personal"* — **contemporary translation of `218`**.
- `224`: Limantour draft reply to H. Clay Pierce (Ritz Hotel, Paris).
- `225` (14 Nov 1910) & `226` (3 Dec 1910): Unrelated French correspondence marking the folder boundary.

## 9. Historical Significance

Sent **four days after Porfirio Díaz's resignation** (25 May 1911), Pierce's telegram asks Limantour whom he should contact regarding **M. G. Ribon's resignation** as director of the **National Railways of Mexico** so he can appoint Waters-Pierce manager **J. N. Galbraith** to the board for full representation — confirming Pierce's rapid post-Díaz positioning over Mexican railway governance while maintaining warm personal diplomacy with the departing finance minister.
