# Analytical Report — Catalogue #13060 (W. H. Hooper to William Jennings, 22 February 1882)

## 1. Archival Identification & Physical Inspection
- **Repository:** Church History Library, Salt Lake City, Utah.
- **Shelfmark:** `CR 1 180`, Box 23, folder 11 (`First Presidency (John Taylor) correspondence, 1877-1887 > Telegrams (incoming), 1882 > Telegrams (incoming), 1882 E-K`).
- **Digital catalogue:** `https://catalog.churchofjesuschrist.org/assets/2b0f489a-c9f1-4ccc-9e73-7abda7290ff4/0/0?lang=eng` (access level: `unconditional`).
- **Original scans audited:**
  - `CR 1 180_b0023_f0011_00051.jpg` (`1723×2551`, 668,814 bytes, SHA-256 `eff4d4311137f406dba1639185b667c832b59a0b7342493c0d0846fd6003648b`): Western Union `No. 44. HALF RATE MESSAGES` receiving blank, dark cursive ink on tan paper.
  - `CR 1 180_b0023_f0011_00052.jpg` (`1736×2545`, 502,888 bytes, SHA-256 `b12d5032026ff018566b2a251f61cbd6a04181758ff6db21744b8004a23c2a71`): blank verso with faint recto show-through only.

## 2. Prior-Work & Print Sweep
- **Catalogue screening note:** In `catalogue.json` (`key_held`, 21 December 2026), **dbourdeau** recorded recovering keyword **`seventeen`** and a draft reading of the opening lines (*"Harsh legislation foregone conclusion. If possible have a few men li[ke] Rawlins, Jim Sharp …"*), noting that the closing group remained unsettled and flagging the need for a second reader.
- **Church Historian's Press (*The Journal of George Q. Cannon*):** We inspected the February 1882 journal edition online (`https://www.churchhistorianspress.org/george-q-cannon/1880s/1882/02-1882?lang=eng`, checked 28 December 2026). On **Wednesday, 22 February 1882**, Cannon — then in Washington, D.C., fighting to retain his congressional seat — wrote:
  > *"Bro. Hooper sent a dispatch in cipher to Bro. Jennings suggesting names of the kind of men who ought to come here to endeavor to soften legislation. Now is a good time for Bro. Hooper and men of his class to protest against enactment of any legislation which would be likely to deprive them of their political rights."*
- **Publication status:** Neither the ciphertext nor the plaintext nor the keyword `SEVENTEEN` is printed in Cannon's journal. The journal entry provides independent contemporary corroboration of date, correspondents, and purpose.

## 3. Cipher Mechanics & Exact Verification
- **Algorithm:** Standard Vigenère cipher (`A = 0` .. `Z = 25`), encryption `C = (P + K) mod 26`, decryption `P = (C - K) mod 26`.
- **Keyword:** **`SEVENTEEN`** (length 9; shifts `18, 4, 21, 4, 13, 19, 4, 4, 13`).
- **Key progression:** **100% continuous** across all **82 cipher letters** (the key index pauses over clear-text proper names and resumes at offset `5` on `vs`, with **0 phase breaks**).
- **Exactness metrics:**
  - **82/82 (`100.0%`)** bare-ink cipher letters decrypt exactly with **0 transmission or clerk slips**.
  - **16/16 (`100.0%`)** exact unmodified received whole cipher words (`HARSH`, `LEGISLATION`, `FOREGONE`, `CONCLUSION`, `IF`, `POSSIBLE`, `HAVE`, `A`, `FEW`, `MEN`, `LIKE`, `COME`, `DOWN`, `SEE`, `MUTUAL`, `FRIEND`).
  - **9/9** key slots attested `9×–10×` each (**0 unused slots**).
  - Forward re-encryption of the decoded stream reproduces the 82-letter bare-ink ciphertext **82/82 (`100.0%`)**.

## 4. Paleographic Audit Notes (4x Native Crops)
- **Lines 1–3 (`59` cipher letters):** Every cursive character (`ZemwuEiKvKpvxvhrjbjiBsaxg`, `sauppwvhrmshsnwvupiu`, `szzEsxaqrfpdor`) is legible without ambiguity. Uppercase/lowercase variation (`Z`, `E`, `K`, `B`, `Q`, `F`, `I`, `H`, `L`, `Y`, `V`) is purely scribal and carries no cipher distinction.
- **Header address (`Care L- John Nuttall`):** At 3x zoom the initial before `John Nuttall` is a tall cursive capital `L` followed by a dash, naming Church secretary **L. John Nuttall** (not "Care of John Nuttall").
- **Middle name list:** `Rawlins` (Joseph L. Rawlins), `Jim Sharp` (James Sharp), `Groo` (Byron Groo), `Grande Young` (written `Grande` with final `-e`, clearly referring to Le Grand Young), `Riter` (William W. Riter), `James Little` (James A. Little), `Dusenberry` (Warren N. Dusenberry — inked over with a heavy horizontal blot after writing), `Crismon` (Charles Crismon), `Shearman` (William H. Shearman).
- **Closing cipher run (`vs QrvsrrFxIq / HLYvpsKmIaV`):** Separating `vs` by a small gap after `Shearman` visually mimicked "vs." ("versus"), which left the tail misaligned in the earlier screening draft. Including `vs` as cipher letters 59–60 (`off=5`, key `TE` → `CO`) unlocks all 23 closing letters continuously to **`COME DOWN SEE MUTUAL FRIEND`**.
- **"Mutual friend":** In 1882 Salt Lake–Washington correspondence, "mutual friend" likely refers either to Delegate George Q. Cannon (facing expulsion proceedings that very day) or to a Washington political ally/counsel such as Thomas L. Kane or congressional contacts.

## 5. Reproduction
Run `python -W error -B verify_cat13060.py` either in this directory (verifying sibling `key.tsv`, `tokens.tsv`, `cat13060_verified.json`, and byte-identical inline TSV blocks in `ISSUE_DRAFT_cat13060.md`) or copied standalone into an empty temporary directory.
