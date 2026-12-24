# Catalogue #4563 — *Aviación Militar* Cipher Telegram 45 (6 February 1938)

**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken without the Republican codebook or sibling wires; **`MEDIUM` Tier-2 `structural_law` nomination**).
**Archive:** Archivo Histórico del Ejército del Aire (Villaviciosa de Odón), `A00122`, stamped leaf `00243` (pencil visually reads `287`; catalogue notes `284`), scan `AHEA009` p. 1, telegram `45`.
**Attribution:** Google Gemini (via Google Antigravity)
**License:** MIT License (see LICENSE)

## 1. Archival & Attribution Finding

Although the `historiatelefonia.com` webpage caption describes `ahea009-A00122.pdf` as *"Ejército Nacional"*, the document itself shows **Republican** origin captured by Nationalist intelligence:
- Printed form imprint: `IMP. VALLINAS — LUISA FERNANDA, 5 — TELF. 31.851` (Madrid).
- Origin: `Villa del Prado` (west of Madrid, Republican zone in February 1938).
- Cover letter (`ahea009` pp. 2–3, `Estado Mayor del Aire, 2ª Sección Información`, `Núm. 277`, Salamanca, `8 de Febrero de 1938, II Año Triunfal`) explicitly requests decipherment of enemy radios captured from the Republicans (*"radios cifrados captados al enemigo, como los que se acompañan y que ruego se nos descifren"*).

*(Minor metadata note: the handwritten pencil leaf number at top right reads **`287`**, crossed `7`, rather than `284`.)*

## 2. Verbatim Transcription (`AHEA009` p. 1)

- **Header:** `Villa del Prado` | `AVIACION MILITAR — SERVICIO Radio TELEGRAFICO MILITAR` | `CALIFICACION: AD` | `Telegrama para EJA de EJK` | `Núm. 45`
- **Line 1:** `El 218018 - 11292 - 3904 - 11475`
- **Line 2:** `al 218031 = (6789) .`
- **Line 3:** `11726 - 11520 - 12079 - 4520 - 3225 -`
- **Line 4:** `3044 - 2146 - 2609 - 11292 2819 - 2601 -` *(no dash printed between `11292` and `2819`)*
- **Line 5:** `2838 - 2631 - 4535 - 4542 - 3107 - 11292`
- **Line 6:** `EJH - 2139 - 11181 - 2526 - 2139 - 3339 -`
- **Line 7:** `3128 - 2404 - 4437 - 2428 - 4001 - 4539 -`
- **Line 8:** `2643 - 3107 - 3134 - 3845 - 3926 - 11787 -`
- **Line 9:** `4631 - 2434 - 2420 - 3109 - 11544 - 11352 -`
- **Line 10:** `4233 - 3437 - 11292 - 11326 - 3443 - 2123`
- **Line 11:** `3504 - 2139 - 11701 - 11292 : 3540 - 4543 -` *(colon `:` after `11292`)*
- **Line 12:** `3126 - 2133 - Stop 11292 - 11649 - 2543 -`
- **Line 13:** `3721 - 3231 - 11323 - 11840 - 11364 - 11993`
- **Line 14:** `11622 = Recibido a las 20'16 - 6 - 2 - 1938`

## 3. Two-Band Structural Law (`67` Groups)

| Band | Count | Unique | Structure & Range |
| :--- | :---: | :---: | :--- |
| **4-digit (`AABB`)** | `45` | `42` | `AA ∈ [21..46]` (`19` unique, `IC = 0.0586`); `BB ∈ {01..09}` (`9` hits) `∪ {19..46}` (`36` hits) |
| **5-digit** | `22` | `17` | Strictly `[11181..12079]` (`11292` repeats **`6×`**) |
| **All groups** | `67` | `59` | Repeats: `11292` (`6×`), `2139` (`3×`), `3107` (`2×`) |

- **Statistically striking `BB` gap:** Across `45` four-digit groups, **`0` hits fall in `10..18`** (`P = (37/46)^45 = 5.559 × 10⁻⁵`, ≈ 1 in `17,989` under uniform `01..46`).
- **Role of `11292` (`6×`):** Appears in the preamble (`El 218018 - 11292 - ...`), mid-body (`line 4`), before `EJH` (`line 5`), mid-body (`line 10`), before `:` (`line 11`), and immediately **after `Stop`** (`line 12`) — diagnostic of a very high-frequency Spanish function word/token or structural separator rather than a synonym for `Stop`.

## 4. Comparison Against `AHEA011` and `AHEA013–AHEA017`

All 61 published `AHEA` PDF captions (`ahea001..ahea061`) were scanned, and `ahea011-A00122.pdf` plus the Nationalist cipher-instruction batches `ahea013..ahea017-A02178.pdf` (`37` pages visually inspected) were downloaded and compared:

- `ahea014–ahea017` (Oct–Dec 1938) document the **Nationalist** *Código de Aviación* / *Clave Imperio* (`48` pages × `100` entries, `4`-digit `PPLL` plus `5`-digit `Destinatarios` `42411..42555` in `Clave D-AL`) and *Clave Laberinto*. None matches the Republican `11181..12079` + `21..46` layout of telegram 45.
- Upstream issue `#2743` (`catalogue 4559`, Santander May 1937) confirms `ahea004..ahea011` hold no other wire or key sheet in this codebook.

## 5. Primary Source Manifest (SHA-256)

Raw PDFs are not redistributed in this archive mirror packet:

- `ahea009-A00122.pdf` (`329649` B, `3` pp.): `e24ba3db4097ee8e221c69c8808c84b582e0909509f300383f7455ce7cd2d98a`
- `ahea011-A00122.pdf` (`261416` B, `2` pp.): `45c08b4f3a56133d2133af0f87e9ffbeaa0e0b74c83fd05fce627a037b0bb56c`
- `ahea013-A02178.pdf` (`867238` B, `9` pp.): `5968e2fbe23ed212be22b0b4f619291854e71e2200ecefd0c0c8c81e9eb703ac`
- `ahea014-A02178.pdf` (`1041806` B, `9` pp.): `01f44fdbeca3c85fa62e4fcc06e7f85a22c6eaaf6a56200756eb92cced55e0a3`
- `ahea015-A02178.pdf` (`962010` B, `10` pp.): `7673afaafdc7f6bebd1098ce52bbc70039c0fc22328e15db549148ceca4e82d7`
- `ahea016-A02178.pdf` (`853719` B, `7` pp.): `96718fe79516778dd1b419a12d5adaa12899c10467a9f715442105c2bac5f10d`
- `ahea017-A02178.pdf` (`1094809` B, `11` pp.): `2ed4f6e81c2bb0ffd062443222142fcbe52c297542032e4fd05adc1109202f75`

## 6. Escalation Checks & Nomination

1. **Companion/folder sweep (`RUN`):** Surveyed `ahea009`, `ahea011`, `ahea013–ahea017`, all 61 `AHEA` index captions, and upstream issue `#2743`.
2. **Digit permutation (`NOT_APPLICABLE`):** Mixed 4-digit/5-digit codebook groups.
3. **Block/route transposition (`NOT_APPLICABLE`):** Clear framing markers (`El 218018`, `EJH`, `Stop`, `:`) appear inline.
4. **Sibling solved-key lookup (`RUN`):** No match in the 1,006-entry solved catalogue or Nationalist `A02178` series.
5. **Free-homophony/full-corpus (`NOT_APPLICABLE`):** `1/3` PDF pages contain ciphertext (pp. 2–3 are a clear cover letter).

**Nomination:** `nominate: true`, `priority: MEDIUM`, `hook_type: structural_law`.

## 7. Verification

```bash
python replay_cat4563.py
python verify_cat4563.py
```
