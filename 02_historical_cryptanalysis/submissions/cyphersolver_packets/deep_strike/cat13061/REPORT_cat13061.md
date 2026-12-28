# Analytical Report — Catalogue #13061 (George Q. Cannon to John Taylor, 10 November 1883)

## 1. Archival Identification & Physical Inspection
- **Repository:** Church History Library, Salt Lake City, Utah.
- **Shelfmark:** `CR 1 180`, Box 23, folder 18 (`First Presidency (John Taylor) correspondence, 1877-1887 > Telegrams (incoming), 1883 > George Q. Cannon telegrams, 1883`).
- **Digital catalogue:** `https://catalog.churchofjesuschrist.org/assets/477ec55f-7caf-43f2-a059-7b3c9edd0112/0/0?lang=eng` (access level: `unconditional`).
- **Original scans audited:** All four JPEGs (`00035.jpg`–`00038.jpg`): two Western Union `Form No. 1` recto leaves (`00035` and `00037`, the second marked `(No 2)`) and two blank versos (`00036`, `00038`).

## 2. Prior-Work & Print Sweep
- **Catalogue screening note:** In `catalogue.json` (`key_held`, 21 December 2026), **dbourdeau** recorded recovering keyword **`fifteen`** and reading the opening words (*"Been annoyingly delayed, perhaps an advantage in view election results"*), noting that the remainder needed a careful transcription.
- **Church Historian's Press (*The Journal of George Q. Cannon*):** We inspected November 1883 online (`https://www.churchhistorianspress.org/george-q-cannon/1880s/1883/11-1883?lang=eng`, checked 28 December 2026), reading entries for 8–12 November 1883 in full.
  - **Publication status:** Neither the telegram text nor the keyword `FIFTEEN` is printed or mentioned in Cannon's journal.
  - **Independent corroboration:** On **9 November 1883**, Cannon recorded in Philadelphia: *"Wrote notes of interview with Mr Thurman and the letter he requested."* On **Saturday, 10 November 1883**, back in New York, he wrote: *"Copied letter to Mr Thurman. The annexed is a copy. Called at his hotel. Saw Mrs Thurman. He had gone to funeral of Ex Sen. Randolph of New Jersey. He had left word that he would meet me in the evening, so I fixed upon 7 p.m."* (Former U.S. Senator Allen G. Thurman of Ohio ultimately declined on Monday, 12 November 1883, citing rheumatism and health.) Every detail matches our deciphered telegram sent on 10 November before the evening meeting.

## 3. Cipher Mechanics & Exactness Metrics
- **Algorithm:** Standard Vigenère cipher (`A = 0` .. `Z = 25`), `P = (C - K) mod 26`.
- **Keyword:** **`FIFTEEN`** (length 7; shifts `5, 8, 5, 19, 4, 4, 13`).
- **Key progression:** **100% continuous** across all **81 cipher letters** across Sheet 1 and Sheet 2, pausing over clear English words (**0 phase breaks**).
- **Exactness metrics:**
  - **79/81 (`97.5%`)** bare-ink cipher letters match the intended plaintext exactly.
  - **15/16 (`93.8%`)** exact unmodified received whole cipher words (`ELECTION`, `RESULTS`, `THURMAN`, `CONSIDERING`, `HIM`, `LETTER`, `AT`, `HIS`, `OF`, `DUTIES`, `HE`, `IS`, `MEET`, `HIM`, `RATHER`); only the 16th word (`FAVORABLE`) is affected by the 2 logged slips (`FAVORVYLE`).
  - **7/7** key slots attested `11×–12×` each (**0 unused slots**).
  - **Western Union check parity:** `19` clear body words + `28` cipher groups = **`47`**, matching the header check `47 DH duplicate 3 Capital letters 1 wd` exactly.

## 4. Paleographic Audit & Logged Slips (4x–5x Crops)
- **Lowercase `q` vs. capital `G` (`Vqn`, `qJz`):** Side-by-side 4x inspection on Sheet 1 distinguishes lowercase `q` (round oval bowl + straight descender) from looped capital `G` (`PGX`, `Gwm`, `NGK`, `GmQ`), and identifies capital `J` in `qJz`, recovering `THURMAN CONSIDERING` 33/33 exact.
- **Spencerian capital `Q` (`JQX`, `GmQ`, `GQX`):** The figure-`2`-shaped glyph matches the unambiguous `Q` in `George Q Cannon` on Sheet 2, distinguishing it cleanly from descender-looped `z` (`BSz`, `qJz`, `UJz`, `KTz`). This gives `OF DUTIES HE IS` (12/12 exact) and `MEET HIM` (7/7 exact, 0 slips).
- **Middle letter of `KTz`:** At 5x zoom, the middle letter lacks the descender loop of `J` in `UJz` immediately to its left, confirming cursive `T` (`KTz` → `FAV`).
- **Logged Slip 1 (cipher index 77, Sheet 2 Line 2, `Sea`):** Bare ink reads `Sea` (`ORV`), a single-letter slip (`a` for `F`) where the receiving operator/clerk turned the cipher trigram `SEF` (`ORA`) into the English word `Sea`.
- **Logged Slip 2 (cipher index 78, Sheet 2 Line 2, `GQX`):** Direct 5x comparison with `George` immediately below confirms the bare ink is unambiguously capital **`G`** (`GQX` → `YLE`), a single-letter manuscript/telegraph `J → G` slip for expected `JQX` (`BLE`). Because two raw-ink slips remain unnormalized, the telegram is honestly classified as **decoded** with raw unedited output (`RATHERFAVORVYLE`) kept strictly separate from the cleaned reading (`rather favorable`).

## 5. Reproduction
Run `python -W error -B verify_cat13061.py` in-place (checking sibling `key.tsv`, `tokens.tsv`, `cat13061_verified.json`, and byte-identical inline TSV blocks in `ISSUE_DRAFT_cat13061.md`) or standalone in an empty temporary directory.
