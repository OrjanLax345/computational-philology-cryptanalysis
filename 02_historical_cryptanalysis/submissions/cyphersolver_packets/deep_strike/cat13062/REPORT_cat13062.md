# Analytical Report — Catalogue #13062 (George Q. Cannon to John Taylor, 8 January 1885)

## 1. Archival Identification & Physical Inspection
- **Repository:** Church History Library, Salt Lake City, Utah.
- **Shelfmark:** `CR 1 180`, Box 23, folder 33 (`First Presidency (John Taylor) correspondence, 1877-1887 > Telegrams (incoming), 1885 > Telegrams (incoming), 1885 C-S`).
- **Digital catalogue:** `https://catalog.churchofjesuschrist.org/assets/38d5d14f-38ba-488b-943b-db944535c481/0/0?lang=eng` (access level: `unconditional`).
- **Original scans audited:**
  - `CR 1 180_b0023_f0033_00007.jpg` (`2525×1762`, 651,449 bytes, SHA-256 `4990e04b0117f922fa4724f3b6c8be8f4ee0e50dd9b9ca8e9dcae0914364dcad`): Western Union `Form No. 1` receiving blank (`82 paid`, `Received at 9 10 a Jany 9 1885`, `Dated, Salt Lake 8`, `To John Taylor`).
  - `CR 1 180_b0023_f0033_00008.jpg` (`2532×1710`, 587,590 bytes, SHA-256 `68c753403f07bf393f3a2d69a8e5cc1b82b717adddf55a37b86962d98db4781d`): continuation sheet signed `Geo Q Cannon`, with right-margin secretary's docket `Presd. Geo Q. Cannon / City / 9 Jany. 1885`.

## 2. Prior-Work & Print Sweep
- **Catalogue screening note:** In `catalogue.json` (`key_held`, 21 December 2026), **dbourdeau** recorded recovering keyword **`thirteen`** and reading the opening words (*"Have mailed by [?] fifteen thousand …"*), noting that the ending was unsure and needed a second reader.
- **Church Historian's Press (*The Journal of George Q. Cannon*):** We inspected January 1885 online (`https://www.churchhistorianspress.org/george-q-cannon/1880s/1885/01-1885?lang=eng`, checked 28 December 2026), reviewing entries 7–10 January 1885 and searching the entire month for `Layton`, `Macdonald`, `Chihuahua`, `Mexico`, and `Holbrook`.
  - **Publication status:** Neither the telegram text nor the keyword `THIRTEEN` is printed in Cannon's journal.
  - **Partial summary vs. unpublished content:** On **7 January 1885**, Cannon recorded receiving a cipher dispatch from President Taylor (dated Denver) asking him to forward `$15,000` immediately to Elder Brigham Young in New York and raise `$5,000` among friends. On **8 January 1885**, Cannon wrote: *"Arranged for $15,000 to be sent as directed to Elder Brigham Young, & wrote a letter to accompany it. I also telegraphed to Prest. Taylor at Holbrook informing him of this amount being sent, and that I was raising the $5000 of which he had spoken."* Cannon's journal makes **no mention** of Christopher Layton, Alexander F. Macdonald, or Chihuahua anywhere in January 1885 — so the entire second half of the telegram is newly recovered historical content.

## 3. Cipher Mechanics & Exactness Metrics
- **Algorithm:** Standard Vigenère cipher (`A = 0` .. `Z = 25`), `P = (C - K) mod 26`.
- **Keyword:** **`THIRTEEN`** (length 8; shifts `19, 7, 8, 17, 19, 4, 4, 13`).
- **Key progression:** **100% continuous** across all **60 isolated cipher letters** spanning both pages, pausing over clear English words (`am`, `from friends shall I remit it to him`, `and`, `Carrying out instruction gena`) with **0 phase breaks**.
- **Exactness metrics:**
  - **58/60 (`96.7%`)** bare-ink cipher letters match the intended plaintext exactly.
  - **7/9 (`77.8%`)** exact unmodified received whole cipher tokens (`BY` [Brigham Young Jr.], `FIFTEEN`, `THOUSAND`, `FIVE`, `THOUSAND`, `LAYTON`, `CHIHUAHUA`; `6/8 = 75.0%` if counting only multi-letter dictionary/proper words excluding initialism `BY`). The two affected cipher words are `RAISINR` (`RAISING`) and `MACDONSLD` (`MACDONALD`).
  - **8/8** key slots attested `7×–8×` each (**0 unused slots**).
  - **Western Union check parity:** `22` clear body words + `60` isolated cipher letters = **`82`**, matching `82 paid` exactly.

## 4. Paleographic Audit & Logged Slips (4x Crops)
- **Clear `am` + capital `R` (Page 1, Lines 4–5):** Treating joined lowercase `am` on Line 4 as a clear word (confirmed independently by `82 paid`) and reading the final character of Line 5 as capital **`R`** (identical to `R` on p. 1 l. 2 and p. 2 l. 5, l. 9) resolves `y I z L m R` at `off=1` cleanly to `R A I S I N`.
- **Both cipher slips are symmetric American Morse `T`-dash timing errors:**
  1. **Cipher index 23 (Page 1, Line 6, `E.`):** Bare ink is unambiguously Spencerian capital `E` (`E - N = R`) rather than expected `T` (`T - N = G` in `RAISING`) — American Morse `T` (`—`) shortened to `E` (`.`).
  2. **Cipher index 48 (Page 2, Line 6, `L.`):** Bare ink is unambiguously cursive capital `L` (`L - T = S`, matching `L` on p. 2 l. 1, l. 7, l. 8 and distinct from `T` on l. 8, l. 9) rather than expected `T` (`T - T = A` in `MACDONALD`) — American Morse `T` (`—`) lengthened to `L` (`——`).
- **`LAYTON` (`E E C G H u`) & `CHIHUAHUA` (`T a m L H T o C R`):** Both decrypt without a single error (`6/6` and `9/9` exact), naming Christopher Layton and Alexander F. Macdonald's January 1885 Chihuahua colonization mission.
- **Clear-text garble `gena` (Page 2, Line 8):** Bare ink at 4x zoom unambiguously reads `gena`, kept verbatim in raw transcription and noted editorially as a probable clerk/telegraph garble for `gone`. Because two cipher slips and one clear garble remain verbatim in the manuscript, this item is classified honestly as **decoded**, separating raw unedited output from the cleaned reading.

## 5. Reproduction
Run `python -W error -B verify_cat13062.py` in-place (checking sibling `key.tsv`, `tokens.tsv`, `cat13062_verified.json`, and byte-identical inline TSV blocks in `ISSUE_DRAFT_cat13062.md`) or standalone in an empty temporary directory.
