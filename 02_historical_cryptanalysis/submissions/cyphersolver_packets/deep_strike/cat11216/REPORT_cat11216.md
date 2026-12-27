# Cryptanalytic & Paleographic Report: Catalogue #11216 (Moscow to Brodowski in Berlin, 10 July 1921, SOLNZE C3, Signed Jan Berzin)

- **Verdict:** **DECODED (Frozen Upstream Key Verified, Zero Degrees of Freedom)**
- **Classification:** **Decoded (`first_break: false`, `method: "read with known key"`)** — `129/129` four-digit body groups decode deterministically via unchanged `targets/solnze1921c3/key.json` (`keyword = зорингалец`). Raw unedited decode and bare-ink transcription are maintained strictly separate from editorial normalization of transmission slips.
- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`)
- **Archive Source:** Central Military Archive of the Military Historical Bureau (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660` part 1, PDF p. 107 upper (pencil folio `106`, purple stamp `L.283`).
  - Wayback PDF: `https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=107`
  - Source PDF SHA-256: `87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20` (138,434,621 bytes, 140 pages).

---

## 1. Prior-Work & Openness Audit

- Checked `dbourdeau/cyphersolver` (`catalogue.json`, open/closed GitHub issues and PRs, and `targets/solnze1921c3/texts/`): `#11216` is **open** (`counted: true`, `verdict: "open"`), with zero issues, zero PRs, and no entry in `targets/solnze1921c3/texts/` (which currently holds `6920`, `S13`, `S15`, and `W3`).
- Checked printed Soviet documentary editions (`Dokumenty vneshnei politiki SSSR`, vol. IV, nos. 148–149): neither publishes `4191/spe`.
- **Prior-art credit:** The SOLNZE family was catalogued in Daniel Bourdeau's `kopp1921` study, and the 10-row SOLNZE C3 table (`keyword = зорингалец`, suffix `g[2:4]` lookup) was recovered in `targets/solnze1921c3/key.json`. This report applies that frozen table with **zero free parameters** to an unread open catalogue wire. Because clear-text service headers name Moscow, Berlin, Polpred Brodowski, and the dates, this work is explicitly **not** described as blind to historical context.

---

## 2. 4x Native-Resolution Paleographic Audit (`I.301.8.660/1` p. 107 upper)

Every header line and all `131` numeric groups (`129` four-digit body groups + `3399` + `33` SOLNZE trailer) were visually verified at 400–500 DPI with 4x local-contrast zoom on every overstruck or contested glyph:

- **Top-right archival markings:** Pencil `106`, purple rubber stamp `L.283`, purple/ink `I`.
- **Service header line 1 (bare ink):** `Poz do Msp dnia 11/7 godzima 1010` — note `11/7` has `1` overstruck on `2` (or vice versa), typist misspelling `godzima` (for Polish `godzina`), and time **`1010`** (the catalogue folio note reads `10:19`, but 4x zoom shows identical oval `0`s in `1010`).
- **Service header line 2 (bare ink):** `radio moskau nr 149 w 137 moskau 10/7 = Berlin Polpred Brodowski= nr 328 =` — the final digit of the wire number prints closed upper/lower loops resembling `328` (catalogue #11216 titles it `wire 323`); a dark-ink handwritten `P` is corrected over the initial letter of `Polpred`.
- **Word-count check (`w 137`):** `129` four-digit body groups + `2` trailer groups (`3399`, `33`) = `131` numeric groups, plus `6` clear routing/address tokens = **`137`**.
- **Overstrikes and typist strike-throughs in the numeric body:**
  - `R3C04` (`7691`): overstruck initial `7` (prefix digit; does not affect suffix `91 = е`).
  - `R3C15` (`2309`): heavily overstruck third digit `0` (confirmed `0`, giving suffix `09 = а` in `газет`).
  - `R4C07` (`1021`): overstruck final digit (`1` struck heavily over `2`; darker final stroke `1` yields suffix `21 = о` in `получаемые`).
  - `R6C08` (`8970`): light upper-left ink on initial `8`, matching unambiguous `8`s on the same typewriter (`8952`, `8012`); suffix `70 = к` in `скорее`.
  - `R8C11–C12` (`9394 9683`): an accidental extra digit (`6`/`8`) was typed directly after `9394` with no space, then struck through with a slash `/` (`9394[6/]9683`). Excluding the cancelled digit preserves the exact 4-digit group grid and decodes `берзин` cleanly (`9394 -> и`, `9683 -> н`).
- **Footer (bare ink):** `33 nr 4191/spe`.

### Verbatim Bare-Ink Ciphertext (129 Body Groups + `3399 33` Trailer)
```text
R1: 3578 8952 7632 2886 8012 7822 6031 1976 7842 9013 1309 2188 2279 1340 3862 1973
R2: 3506 6049 8206 2081 4013 3789 2862 7947 7513 1857 7948 0405 6376 8631 1371 3244
R3: 3712 8679 1202 7691 1586 2163 1018 9419 1376 8873 0591 8668 7805 8874 2309 3178
R4: 6791 1825 9165 6837 0525 8008 1021 2181 2554 8420 1971 6063 1215 1406 1391 6716
R5: 5109 1097 6879 0562 1654 2528 4674 1966 0115 1990 8690 8689 5220 1876 1416 2561
R6: 6352 7921 6509 4878 2562 2217 2087 8970 9021 0954 7991 0563 4588 3238 0513 7073
R7: 1384 4149 8891 6782 4894 5207 1896 3408 4583 1923 5418 9708 0740 5616 1984 1975
R8: 3212 8160 3290 1208 3308 7805 2372 2563 4554 8378 9394 9683 8705 3480 1903 4587
R9: 4938 3399 33
```

---

## 3. Frozen SOLNZE C3 Key Application & Attestation Hygiene

Applying unchanged `targets/solnze1921c3/key.json` (`keyword = зорингалец`, 29-letter Russian alphabet `абвгдежзиклмнопрстуфхцчшщьыюя`):

| Row | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---:|---|---|---|---|---|---|---|---|---|---|
| **0** | `б` | `ц` | `ч` | `ш` | `щ` | `ь` | `ы` | `ю` | `я` | `а` |
| **1** | `с` | `з` | `и` | `к` | `л` | `м` | `н` | `о` | `п` | `р` |
| **2** | `ч` | `о` | `п` | `р` | `с` | `т` | `у` | `ф` | `х` | `ц` |
| **3** | `щ` | `р` | `с` | `т` | `у` | `ф` | `х` | `ц` | `ч` | `ш` |
| **4** | `т` | `и` | `к` | `л` | `м` | `н` | `о` | `п` | `р` | `с` |
| **5** | `ц` | `н` | `о` | `п` | `р` | `с` | `т` | `у` | `ф` | `х` |
| **6** | `н` | `г` | `д` | `е` | `ж` | `з` | `и` | `к` | `л` | `м` |
| **7** | `к` | `а` | `б` | `в` | `г` | `д` | `е` | `ж` | `з` | `и` |
| **8** | `ф` | `л` | `м` | `н` | `о` | `п` | `р` | `с` | `т` | `у` |
| **9** | `п` | `е` | `ж` | `з` | `и` | `к` | `л` | `м` | `н` | `о` |

- **Active key attestation (`key.tsv`):** **`63`** distinct suffix cells occur `>= 1×` across the `129` body groups = **`36` attested `>= 2×`** + **`27` singletons (`1×`)**; **`0` zero-occurrence entries** are exported in `key.tsv`.
- **SOLNZE structural framing:** Identical to `targets/solnze1921c3/texts/6920`, `W3`, and `S13`:
  - Trailing marker `3399 33` (matching `6920`, `W3`, `S13`).
  - 5-character cover head (`зосри`, groups `1–5`) and 5-character cover tail (`ьфшсч`, groups `125–129`), bracketing the 119-character Russian dispatch.

---

## 4. Raw Unedited Decode, Transmission Slip Audit & Translation

### Raw Unedited Decode (129 Characters Verbatim)
```text
Head (5):   зосри
Body (119): преккатитдвысылкудпкурьерамиичерепревельгазетзцтяолрчаемыенамидрхгимппученгооаздоскореетчквосемиюлянрпятнодинпяяьберзин
Tail (5):   ьфшсч
```

### Complete Slip-by-Slip Audit (`12` Single-Group Transmission Slips)
Every single one of the 12 discrepancies below was visually confirmed at 4x zoom as crisp bare ink on `I.301.8.660/1` p. 107, proving telegraph/copying corruption rather than scan misreading. **`11 of 12` (`91.7%`) sit at exact suffix Hamming distance `1`** from a valid SOLNZE C3 cell for the expected Russian letter, and the sole distance-2 slip (`#110`, `5616 -> н` for `05 -> ь`) is a `(+1 row, +1 col)` diagonal neighbor on the 10×10 table:

| # | Group Idx | Grid Coord | Bare Ink Group | Suffix | Raw Char | Expected | Min Suffix Dist | Nearest Valid Suffix(es) |
|---:|---:|---|---|---|---|---|---:|---|
| 1 | 10 | `R1C10` | `9013` | `13` | `к` | `р` | 1 | `19`, `23` |
| 2 | 15 | `R1C15` | `3862` | `62` | `д` | `е` | 1 | `63` |
| 3 | 39 | `R3C07` | `1018` | `18` | `п` | `з` | 1 | `11`, `78` |
| 4 | 52 | `R4C04` | `6837` | `37` | `ц` | `п` | 1 | `47` |
| 5 | 54 | `R4C06` | `8008` | `08` | `я` | `п` | 1 | `18` |
| 6 | 57 | `R4C09` | `2554` | `54` | `р` | `у` | 1 | `34`, `57` |
| 7 | 70 | `R5C06` | `2528` | `28` | `х` | `у` | 1 | `26` |
| 8 | 77 | `R5C13` | `5220` | `20` | `ч` | `т` | 1 | `25`, `40` |
| 9 | 79 | `R5C15` | `1416` | `16` | `н` | `м` | 1 | `15` |
| 10 | 82 | `R6C02` | `7921` | `21` | `о` | `р` | 1 | `23`, `31` |
| 11 | 110 | `R7C14` | `5616` | `16` | `н` | `ь` | 2 | `05` |
| 12 | 117 | `R8C05` | `3308` | `08` | `я` | `т` | 1 | `88` |

Additionally, the raw decode preserves two standard Soviet telegraphic abbreviations (`дпкурьерами` for `дипкурьерами`; `восем` for `восемь`, dropping soft sign) and one single-group dittography (`1990 8690` = `пп` in `ппучен` for `путем`). Notably, groups `51–57` (`9165 6837 0525 8008 1021 2181 2554` → raw `зцтяолр`) resolve cleanly via three single-digit suffix slips (`37→47`, `08→18`, `54→57`) to **`зпт пол[у]чаемые`** (*"comma, received"*).

### Normalized Russian Reading & English Translation
- **Russian:** `[…] Прекратите высылку д[и]пкурьерами и через Ревель газет, [зпт] получаемые нами другим путем гораздо скорее. [тчк] Восем[ь] июля № пять один пять Берзин […]`
- **English:** `[...] Cease sending newspapers by diplomatic couriers and via Reval, [as they are] received by us by another route much faster. 8 July, No. 515, Berzin [...]`

---

## 5. Historical Context & Cross-Wire Serial Progression

**Jan Karlovich Berzin** (head/deputy head of the Red Army Intelligence Directorate, *Razvedupr*) ran the Berlin–Moscow SOLNZE C3 channel to Soviet representatives in Berlin (`Stefan Brodowski` and `Yuri Lutovinov`). Comparing internal dates and serials across the three Moscow→Berlin Berzin dispatches in SOLNZE C3 reveals a strict chronological serial progression:

1. **`6920`** (11 February 1921, Moscow → Brodowski Berlin): internal serial **No. 118**.
2. **`W3`** (8 May 1921, Moscow → Lutovinov Berlin; intercept sheet 12 May): internal serial **No. 379**.
3. **`#11216`** (**8 July 1921**, Moscow → Brodowski Berlin; transmitted Moscow 10 July, received 11 July): internal serial **No. 515**.

The two-day lag between Berzin's internal signing date (`8 July`) and radio transmission (`10 July`) mirrors the lag in `W3` (`8 May` → `12 May`), and the routing instruction reflects the mid-1921 shift away from the slower Reval (Tallinn) diplomatic courier corridor as direct Berlin–Moscow press channels stabilized following the May 1921 Soviet–German Provisional Agreement.

---

## 6. Zero-DOF Statistical Null Control

Using a strictly disjoint Russian corpus compiled from `targets/solnze1921c1`, `solnze1921c2`, `solnze1921c4`, and `targets/swet1921` (`53,912` Cyrillic characters; zero overlap with `#11216`), we scored `#11216`'s raw 129-character unedited decode by smoothed character trigram log-likelihood (`alpha = 0.1`, `V = 32`) against **5,000 random 10-row SOLNZE tables** (`random.Random(42)`):

- **Real frozen SOLNZE C3 score:** `-3.2645` nats/trigram
- **Null distribution (`5,000` random tables):** `-4.4600 ± 0.1185`
- **z-score:** **`+10.09`**
- **Exceedances:** **`0 / 5,000`** (`empirical p = 0.000200`)

All checks are reproduced deterministically offline by `python -B verify_cat11216.py` (100% Python stdlib, strictly read-only).
