# Notes: "Fortuna" Key (`CAW-WBH I.301.8.631/5 p. 30`) and April 1920 Soviet 17th Cavalry Division Intercepts (`I.301.8.648/1 pp. 82–84, 86–87`)

- **Purpose:** Dedicated follow-up record requested on `dbourdeau/cyphersolver` Issue `#3502` (*"The 'Fortuna' sheet (`I.301.8.631/5, p. 30`) as the key of `pp. 82–87` is a separate result, and we have not checked it. If you want it recorded, please send it as a new issue with the key table, the cipher text and the full reading of one message."*).
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity).
- **License:** MIT License

---

## 1. Archival Status & Prior-Work Statement

- **Uncatalogued in `catalogue.json`:** In `I.301.8.648/1`, only `p. 3` (`7077`), `pp. 24–25` (`7079`), and `p. 85` (`7081`) are catalogued. Pages `82–84` and `86–87` are uncatalogued; `research/hunt_2026-12-23/wbh_rest/README.md` noted only *"the April 1920 system, glossed; p. 85 = 7081"* without identifying `"Fortuna"`, linking `I.301.8.631/5 p. 30`, or recording the key or readings.
- **Contemporary Polish interlinear decipherments present:** Every `"Fortuna"` sheet in `pp. 82–84, 86–87` (as well as a third witness of the 8 April summary on `pp. 79–80`) carries contemporary Polish Cipher Bureau red-ink interlinear Russian letters and red cancellation crosses (`pp. 79, 82, 83, 86`). Neighboring pages `p. 78`, `p. 81`, and `pp. 88–92` are July 1920 `NATISK` intercepts. This record is therefore an archival key-and-reading verification rather than a claim of a new solve on an open catalogue entry.
- **Source PDFs verified on disk (SHA-256):**
  - `I_301_8_631_5.pdf` (`96554477` bytes): `62f091e58766f2c13db196ade811df0e3423409fdf12ce16d227f36a48ae9c6a`
  - `I_301_8_648_1.pdf` (`133014672` bytes): `be7eaa83dbbcb148cbe6689599556facd49825f7cdc06d3038de808e7a21c386`

---

## 2. Key Table (`CAW-WBH I.301.8.631/5`, PDF p. 30, fol. `430`, Key `№ 34`)

Heading: `„Fortuna” 17 Kawdywizji. № 34.` — `Rozw. przez por. Kowalewskiego d. 31/III 1920.` — `Rozwiązany w przeciągu 3 minut. Frekwencja, wtrącenia słowne zaszyfrowane na stacji R. T. 4-cyfrowym kodem, kropki etc...` — Traffic log: `31/III | 17 kaw. dyw. -> Szt. XII armii | № 165, 166, 192`.

Read **row (tens digit) then column (units digit)** across continuous 2-digit pairs inside 5-digit groups; clauses and sentences pad out the final 5-digit group with trailing `0` / `00` / `000` / `0000` (see `I.301.8.631/5 p. 29`). Clear Russian telegraph punctuation (`ogk` / `toczka` / `toek` / `tnek` = period; `zptu` = comma) resets pair boundaries.

| Row \ Col | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` |
|---|---|---|---|---|---|---|---|---|---|---|
| **`0`** | *(00 pad)* | `з.` `(ь/6)` | | `я` | | | | | | |
| **`1`** | `а` | `–` | `б.` | `в.` | `п.` | `г.` | `р.` | `с.` | | `т̄.` |
| **`2`** | | `и.` | | `д.` | `е.` | | | `у.` | `ф.` | |
| **`3`** | `х.` | `к.` | `м.` | | | | `ж.` | | | |
| **`4`** | | `ц.` | `н.` | | | | | | | |
| **`5`** | | `л.` | | | | | | | | |
| **`6`** | | `ч.` | | `о.` | | | `(г)` | | | |
| **`7`** | | `ш̲.` | `ы.` | | | | | | | |
| **`8`** | | | `(ы)` | | | | | | | |
| **`9`** | | `ь` | | | | | | | | |

- **Exact programmatic attestation across `pp. 82–84, 86–87` (`447` pairs in `fortuna1920_messages.tsv`):**
  - **30 archival sheet cells** = **`24` attested `>= 2×`** (`01, 03, 10, 11, 12, 13, 14, 15, 16, 17, 19, 21, 23, 24, 31, 32, 36, 41, 42, 51, 61, 63, 71, 91`) + **`3` singletons (`1×`)** (`30 = х` on `p. 87`, `72 = ы` on `p. 84`, `82 = (ы)` on `p. 82`) + **`3` unattested in `pp. 82–87` (`0×`)** (`27 = у`, `28 = ф`, `66 = (г)`), plus **`00` zero-fill pad (`14×`)**.
  - Full machine-checked table: [fortuna1920_key.tsv](fortuna1920_key.tsv).

---

## 3. Summary of Verified Readings (`pp. 82–84` and `pp. 86–87`)

1. **Primary Complete Message (`M1_p83_p84`, `I.301.8.648/1 pp. 83–84`, fols. `75–76`, `dov 2-ej armji 618-8/4-20-30`, `nr 180`, 87 cipher groups, `204/213 = 95.8%` direct archival hit rate):**
   - *Cleaned Russian:* `Оперсводка штаба Семнадцатой кавдивизии к девяти часам восьмого апреля один девять два ноль года. Карта десять верст в дюйме. Положение без перемен. Основной штабриг два кавалерийской семь апреля переведен из Житомира в м. Троянов. Погода сырая, до[роги...]`
   - *English:* "Operational summary of the Staff of the Seventeenth Cavalry Division as of 09:00 on 8 April 1920. Map: ten versts to the inch. Situation unchanged. The main staff of the 2nd Cavalry Brigade was transferred on 7 April from Zhitomir to the town of Troyanov. Weather damp, ro[ads...]"
2. **Parallel Independent Reception (`M2_p82`, `I.301.8.648/1 p. 82`, fol. `74`, `szepyetowka 287-8/4-19=`, `nr 199`, 64 cipher groups, `150/152 = 98.7%` hit rate):**
   - Independent reception of the exact same 8 April dispatch (`M1`), resolving all Hughes-tape slips on `p. 84` (`основнои штабриг` cleanly at `63174 26313 42632 17119 10121 62115`, `преля` at `14162 45103`, `лож` at `16336`) and supplying `21132` (`дивизии`) omitted on `p. 83`.
3. **Second Distinct Dispatch (`M3_p86_p87`, `I.301.8.648/1 pp. 86–87`, fols. `78–79`, intercepted `7/4-20` at `20:44`, `nr 187`, 35 legible cipher groups, `77/82 = 93.9%` hit rate):**
   - *Cleaned Russian (legible tail after interference):* `...[один] девять двадцать года. Карта десять [верст в] д[юйме]. Положение без перемен. Идет дох[...]` (likely truncated/garbled *идет дож[дь]*, "it is raining").

---

## 4. Verification & Reproducibility

All raw Hughes-tape ciphertexts (with zero silent repairs), per-group clerk slips, and explicit `phase_offset` resynchronizations after documented 4-digit drops are recorded in [fortuna1920_messages.tsv](fortuna1920_messages.tsv) and presented side by side with raw decodes, cleaned Russian, and English translations in [PR_fortuna1920_reading.md](PR_fortuna1920_reading.md). Run `python -B verify_fortuna1920.py` to check all files, exact key counts, JSON decode parity, and local archive SHA-256 digests.
