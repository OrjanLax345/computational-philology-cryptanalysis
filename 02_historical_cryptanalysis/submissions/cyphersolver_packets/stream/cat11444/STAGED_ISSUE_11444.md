# STAGED ARCHIVE-ONLY — Solution: catalogue 11444 (CEHM-Carso CDLIV.2a.1910.23.218)

> **STAGED ARCHIVE-ONLY.** Prepared for local archive mirroring only (`archive_mirror_only`). Do NOT post upstream without explicit authorization.

**License: MIT** (see `LICENSE`).
**Target:** catalogue 11444 — `CEHM-Carso, CDLIV.2a.1910.23.218` (29 May 1911, Henry Clay Pierce / "Wingquill" to José Yves Limantour).
**Verdict:** `FULL_BREAK` (54/54 wire tokens accounted for via contemporary archival translation on leaf `CDLIV.2a.1910.23.223.0001.jpg`).

## Documents & SHA-256 Checksums

No raw archive scan images are embedded or committed.

| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `CDLIV.2a.1910.23.218.0001.jpg` | CEHM-Carso, CDLIV.2a.1910.23.218 (target telegram, 29 May 1911) | 1046978 | `8cb44270cdee53935fb5e226664d94bbbe3936ee3d1581b689c2a68851a47cb2` |
| `CDLIV.2a.1910.23.223.0001.jpg` | CEHM-Carso, CDLIV.2a.1910.23.223 (contemporary handwritten 'Translation Personal' by H. C. Pierce) | 649953 | `c447b0607cf5757e68bab1031a5726b0e1a2dafb0a2a9ae261cfa16e4a9364e5` |

## Prior-Work Disclosure

Upstream `docs/solve/11444.html` marks `2a.1910.23.218` as unread (*"No decipherment on the scan of 2a.1910.23.218"*; *"Not yet attempted by the project"*). Leaf `2a.1910.23.223` (five leaves later in the same folder) is not referenced in the upstream repository and preserves Henry Clay Pierce's own handwritten *"Translation Personal"* of the entire telegram.

## Key Summary (`20` Active Entries = `2` Repeated + `18` Singletons)

All `20` active code words occur `>= 1` time in `218` (`22` total code-word occurrences; `UNDERPROP` = 2x, `WINGQUILL` = 2x, `18` singletons `1x`). Screening `20` digitized 1888–1915 commercial codebooks shows that `14/20` exact words (`+ 2` OCR variants: `Helmsohuif`, `Oringud`) belong to the 1901 *Western Union Telegraphic Code* / 1894 Berne vocabulary, with `0/16` semantic matches (`10` blank reserve slots, `6` unrelated printed phrases); the `3` proper-name codewords (`WHIPTOP`, `WINGQUILL`, `WISTFUL`) are absent from all `20` books.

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

## Complete Reading (Raw Wire Text vs. Contemporary Translation)

- **Raw ink wire text (`54` tokens):** `PLAINTFUL FOR PIEMAN HELMSCHILD REQUESTED WISTFUL ORINGUE ENDLONG UNDERPROP SO CAN BLINDFOLB WHIPTOP AND HAVE FULL ORGANSIN IN DIRECTORAT STOP WITH WHOM SHOULD AVCID DISRUPT JARVEYS AND OTHERS RELATING TO UNDERPROP PLEASE KOORDISH WITH DEEPEST SYMPATHY AND ALWAYS BLAVELLE SERVE SAVABLE AND KINDEST REMENBRANCES FROM MRS WINGQUILL VIRGINIA AND MANGROVE PROFUSELY AND SCORCHING WINGQUILL`
- **Canonicalized slips noted (`BLINDFOLB`->`BLINDFOLD`, `DIRECTORAT` truncated, `AVCID` slip for `AVOID`, `REMENBRANCES` slip for `REMEMBRANCES`):** `PLAINTFUL FOR PIEMAN HELMSCHILD REQUESTED WISTFUL ORINGUE ENDLONG UNDERPROP SO CAN BLINDFOLD WHIPTOP AND HAVE FULL ORGANSIN IN DIRECTORAT STOP WITH WHOM SHOULD AVCID DISRUPT JARVEYS AND OTHERS RELATING TO UNDERPROP PLEASE KOORDISH WITH DEEPEST SYMPATHY AND ALWAYS BLAVELLE SERVE SAVABLE AND KINDEST REMENBRANCES FROM MRS WINGQUILL VIRGINIA AND MANGROVE PROFUSELY AND SCORCHING WINGQUILL`
- **Contemporary translation (`223`):** Thanks for telegram — I have requested M G Ribon's resignation as director National Rys of Mexico so I can appoint J N Galbraith and have full representation in directorate Stop. With whom should I communicate in the matter, and others relating to National Railways? Please keep me advised regarding your movements — with deepest sympathy and always anxious to serve you and kindest remembrances from Mrs Pierce Virginia and myself to you and yours. H C Pierce

## Method, Completeness & Reproducibility

- **Method:** Contemporary archival translation recovered via folder neighbor sweep (`CDLIV.2a.1910.23.223.0001.jpg`), **not** a ciphertext-only break.
- **Completeness:** `54/54` (`100.0%`) wire tokens matched 1-to-1 against `223` (matching header word count `54`); `4` ink/transmission slips documented without silent normalization.
- **Reproducible checks:** `replay_11444.py` (`EXIT 0`) and `verify_11444.py` (`EXIT 0`).
