# Cat #12076 — German Code Message Signed "Dr. Remy" / "Dr Renny?" (OG 257187, Sheets 4–11)

**Verdict:** `TRAFFIC_CARD_ONLY` (archive-mirror only; sheets 1–3 are lost and no `26040` codebook is held in the file, so the text remains unread)
**Archive Source:** U.S. National Archives, RG 65, Bureau of Investigation, Old German Files, OG 257187 (`M1085` roll 671, `M1085-671A.pdf`, 1,000 pages, NAID `370644705`), PDF pp. 908–915 (sheets 4–11)
**License:** MIT License (see `LICENSE`)

## Summary of Findings

Visual inspection of the inverted, deskewed negative photostats across **PDF pp. 800–987** of `M1085-671A.pdf` confirms the target document (**pp. 908–915**, sheets 4–11) is a long **German Foreign Office `26040`-family** five-figure diplomatic code message (a derivative of Code `13040` / `5950` documented in historical literature). Because **sheets 1–3 are missing** (confirmed by Division Superintendent Charles DeWoody's letter of 12 September 1918 to A. Bruce Bielaski, **pp. 902 and 916**) and no `26040` codebook appears in the file, no plaintext reading is claimed.

### Key Results & Structural Inventory

1. **Exact sheet & group counts (`cat12076_sheets.tsv`):**
   - **8 surviving sheets (numbered 4–11), 7 columns per row:** **1,003 printed groups** (`140 + 140 + 140 + 140 + 140 + 140 + 133 + 30`), with **10 groups struck through** at the end of sheet 8 (`p. 912`, row 19 cols 5–7 and row 20 cols 1–7) → **993 active groups**.
   - Native embedded PDF scans are low-to-medium resolution JPEG photostats (`800×1440` to `1080×1560`), white-on-black negative prints.
   - Observed values span **`294`** (sheet 11, row 1 col 1) to **`30938`** (sheet 5, row 6 col 5), with **`26043`** attested **twice** (sheet 4 row 1 col 5, and sheet 9 row 11 col 2) and **`26042`** once (sheet 4 row 8 col 2).

2. **Signature finding (`p. 915`, sheet 11):**
   - At zoomed native resolution, the cursive signature after `Dr.` shows **three identical pointed downstrokes** representing a cursive **`m`** rather than four strokes for `nn`, reading **`Dr. Remy`** (catalogue record previously read `"Dr Renny?"`). No matching German intelligence operative under `Dr. Remy` or `Dr. Renny` was located in web searches of standard WWI espionage summaries.

3. **Full verbatim sample transcription — Sheet 4 & Sheet 11 (`cat12076_transcript_s4_s11.tsv`):**
   - **170 transcribed groups** (`140` on sheet 4, `30` on sheet 11): **`158` clear**, **`12` marked doubtful (`?`)** due to filled-in or low-contrast photostat digits (e.g., `25229?`, `5220?`, `6682?`, `25332?`, `14584?`, `4579?`, `25650?`, `25098?`, `18898?`, `25550?`, `7484?` with superscript `5`, and `4698?` vs. prior catalogue `4808`).
   - **153 unique groups** (`294–30471`), with 14 repeated groups led by **`16080` (4×)** and **`13250` (3×)** (plus `10170`, `11210`, `11496`, `13791`, `17261`, `17368`, `23427`, `29091`, `5377`, `7121`, `7231`, `9474`, each 2×).

4. **Complete inventory of the four code families in `OG 257187` (`cat12076_mi8_corpus.tsv`):**
   - **Code `26040` family — 7 MI-8 decipherments (Jan & Apr 1917):** `p. 818` (`26040`, Bernstorff→Manila, 17 Jan 1917), `p. 819` (`416 26046`, Bernstorff→Manila, 17 Jan 1917 — ordering adoption of *"Neues Verfahren 5950"* from 1 Feb!), `p. 885` (`26041`, Eckardt→Guatemala, 9 Apr 1917; includes `42920`), `p. 886` (`26048`, Eckardt→Buenos Aires, 7 Apr 1917), `p. 887` (`26040`, Eckardt→Rio, 7 Apr 1917), `p. 888` (`26044`, Eckardt→Lima, 7 Apr 1917), and `p. 890` (`26041`, Pauli→Mexico, 5 Apr 1917). None have full cipher sheets filed beside them; only 4–8 opening groups are quoted (and **0 exact overlaps** occur with our 170-group Sheet 4 + Sheet 11 sample).
   - **Code `13040` family — 11 MI-8 decipherments (Jun–Oct 1916):** `p. 802, 804, 806, 808, 850, 855, 857, 859, 873, 891/893, 897` (von Erckert in Chile and Lehmann in Guatemala; indicators `13042/13045/13046/13048/13049`; groups up to `76047`/`74006`).
   - **Embassy `90xxx` code (Bernstorff / von Igel):** `p. 826, 827, 839, 843` (interlinear plaintext in the file).
   - **Five-letter code (bonus unindexed lead):** `p. 844`, von Igel, New York, 15 Apr 1916 (`rhufocepel hotsoopsid ...`).

## Literature & Access Notes

- Published secondary descriptions identify German diplomatic Code **`26040`** as a derivative built on the **`13040` / `5950`** codebook structure (page-conversion table plus optional additive/subtractive superencipherment; Mendelsohn 1937, *Studies in German Diplomatic Codes Employed During the World War*).
- Direct public HTTP access to the declassified Mendelsohn (1937) PDF returned **HTTP 403 Forbidden** and was **not bypassed**.
- Recommended next archival steps: consult RG 457 / RG 165 MID records or UK TNA `HW 3/176` for the `13040` / `5950` / `26040` conversion tables, and obtain fresh high-resolution positive scans of `OG 257187` sheets 4–11 before attempting full machine-assisted transcription of sheets 5–10.

## Reproducibility

- `python -B replay_cat12076.py` verifies all counts read-only (`--write` regenerates `cat12076_sheets.tsv`, `cat12076_transcript_s4_s11.tsv`, `cat12076_mi8_corpus.tsv`, and `cat12076_verified.json`).
- `python -B verify_cat12076.py` runs standalone integrity checks (with `STATIC_WHITELIST` fallback).
- Raw PDF (`M1085-671A.pdf`, `418,277,444` bytes, SHA-256 `405963c45df36b289e60531fd2e04aa6afe17fb0067dc00ade64a011c8960ab5`) is excluded from the archive mirror.
