# Cryptanalytic & Paleographic Report: Catalogue #9045 (Chicherin to Kopp in Berlin, SWET Wire 338 / `4298 s`, 17 July 1921, Order `089`)

- **Verdict:** **DECODED (Frozen Upstream SWET 1921 Key & Order `089` Verified, Zero Degrees of Freedom)**
- **Classification:** **Decoded (`first_break: false`, `method: "read with known key"`)** — `125/129` dinome pairs (`96.9%`) read directly from bare/4x-verified ink under unchanged `targets/swet1921/key.tsv` and frozen 22-column **Order `089`** (`targets/swet1921/pool.tsv`, `P6485~1`). The 1 dropped group at body index 2 is kept strictly masked as `?????` in all raw decodes and null controls; editorial reconstruction (`04336`) and two single-digit wire reception slips are documented separately.
- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`)
- **Archive Source:** Central Military Archive of the Military Historical Bureau (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660` part 3, PDF p. 55 upper (pencil folio `334`, Funkspruch `338`).
  - Wayback PDF: `https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=55`
  - Source PDF SHA-256: `95591b1be6758f736ebe1835c55e6c913affd4855083a6fc350f77f9152ed579` (151,765,294 bytes, 140 pages).

---

## 1. Prior-Work, Openness & Witness Sweep

- Checked `dbourdeau/cyphersolver` (`catalogue.json`, open/closed GitHub issues and PRs, and `targets/swet1921/`): `#9045` is **open** (`counted: true`, `verdict: "open"`), with zero issues, zero PRs, and no entry in `targets/swet1921/texts/`.
- **Prior-art credit:** The SWET 1921 Russian dinome key (`key.tsv`), decimal indicator table (`decimal.txt`), pair-contact/DVP scorer, and Order `089` (`P6485~1`, previously verified on Berlin→Moscow dispatches `#199` [8 Apr], `#354` [7 May], and `#352` [9 May]) are credited to **Craig Vander Galien** and contributors in `dbourdeau/cyphersolver`. PR `#3143` read 14 sibling `I.301.8.660/3` SWET wires (`#9043–#9067`, `#11259–#11260`) but omitted `#9045` because of its dropped group and truncated late indicator. Because clear-text headers name Kopp, Berlin, Chicherin, and `swet`, this work is explicitly **not** blind to historical context.
- **Exhaustive witness search in `I.301.8.660/3`:** Contact sheets of all 140 pages of `I.301.8.660/3` (plus typed headers on adjacent pages `pp. 56–58` and `95–98`) were inspected. The handwritten sections of `660/3` cover March–May (`pp. 1–35`), late June (`pp. 61–94`), and April 1921 `Radiotelegram` forms (`pp. 100–140`). No duplicate or handwritten witness of 17 July 1921 wire 338 (`4298 s`) exists in `I.301.8.660/3`; PDF p. 55 upper is the sole archival witness.

---

## 2. 4x Native-Resolution Paleographic Audit (`I.301.8.660/3` p. 55 upper)

All `58` printed groups were verified at 400–500 DPI with 4x side-by-side raw and local-contrast crops compared against unambiguous reference digits on the same typewriter (`68224 28104 50561 31381`):

- **Headers (bare ink):** `msp de poz dnia 17/7 godz ?` / `radio polpred kopp berlin nr 338 swet` (top right pencil `334`, red crayon checkmarks).
- **Footers (bare ink):** `nr. 4298 s july` / `1921 tchitscherin`.
- **Contested / overstruck / faint / truncated groups (all 5 audited at 4x zoom):**
  1. `raw26` (R3g04): **`7[4/6]436`** — `4` and `6` directly overstruck in digit 2; darker top stroke is `6` (`76436`), producing pair `36 = ко` in `воикова` (vs. `34 = б` → `воибва`).
  2. `raw32` (R3g10): **`062[2?]1`** — very faint, ribbon-starved `2` in digit 4 whose curved top and flat base match the adjacent `2` in 4x autocontrast zoom (`06221` → pair `20 = ми` in `миллион`).
  3. `raw37` (R4g02): **`[3/8]0121`** — `3` and `8` directly overstruck in digit 1 (`30121` → pair `23 = н` in `инструменты`, vs. `28 = бо` → `инструмеботы`).
  4. `raw45` (R4g10): **`93733`** — lightly inked but structurally clear `3` in digit 4 matching the final `3` (`93733` → pair `33 = по` in `положение`).
  5. `raw55` (R5g07): **`1945`** — literally **4 printed digits** followed cleanly by a single space before `07008` (no 5th digit was typed).
- **Confirmation of wire reception slips:** `raw15` (`81019`) and `raw39` (`11129`) were inspected at 4x zoom and are completely crisp, unambiguous impressions, proving that the two non-word pairs (`хиру[об]гические` and `зака[ве]`) are genuine single-digit transmission errors rather than scan misreadings.

### Verbatim Bare-Ink vs. Scan-Verified Ciphertext (58 Printed Groups; NO Editorial `b2` Insertion)
**Bare ink:**
```text
R1: 68224 28104 50561 31381 91922 81131 68836 34200 37519 22918 01947
R2: 46619 63137 64033 93984 81019 21184 00112 64254 11684 62048 06135 69618
R3: 00463 00025 11396 7[4/6]436 51526 58688 31843 25996 89681 062[2?]1 11306 85231 08043
R4: 84295 [3/8]0121 54629 11129 04290 99036 30014 57545 44323 937[3?]3 81114 07109 25410
R5: 99946 00050 51238 41201 60500 90389 1945 07008 40900
```
**Scan-verified (4x ink resolution of the 2 overstrikes and 2 faint digits):**
```text
R1: 68224 28104 50561 31381 91922 81131 68836 34200 37519 22918 01947
R2: 46619 63137 64033 93984 81019 21184 00112 64254 11684 62048 06135 69618
R3: 00463 00025 11396 76436 51526 58688 31843 25996 89681 06221 11306 85231 08043
R4: 84295 30121 54629 11129 04290 99036 30014 57545 44323 93733 81114 07109 25410
R5: 99946 00050 51238 41201 60500 90389 1945 07008 40900
```

---

## 3. Framing Analysis, Dropped-Group Proof & Editorial `04336` Derivation

### Mechanical Proof of 1 Dropped Group at Body Index 2
1. **Counter positions:** Opener `68224` (`raw0`) is followed by counter `00025` at `raw24` (1 group early) and counter `00050` at `raw50` (exactly 25 groups after `00025`), isolating exactly `1` dropped group before `00025`.
2. **Body length vs. late indicator:** Excluding opener `68224`, counters `00025`/`00050`, and late indicators `1945` / `07008` leaves `53` data groups (`53 × 5 - 10` early indicator digits `- 2` terminal zeros in `40900` = **`253` digits**). Late indicator `07008` decodes via `targets/swet1921/decimal.txt` (`07→2`, `00→5`, `8→8`) to **`258` digits** (`129` dinomes), confirming `258 - 253 = 5` missing digits (`1` five-digit group).
3. **Indicator alignment:** Late indicator `1945` (`19→0`, `45→8`, missing 5th digit) gives Order `08?`. Without insertion, the raw early 3rd-digit string is `1539182599`, shifting the length indicator `18259` (`18→2, 25→5, 9→9` = `259`, a 1-digit slip for `258` in `raw9 = 22918`) one group to the left. Inserting `?????` at body index 2 (`b2`, between `50561` and `31381`) yields `early = 15?39 | 18259`, which restores Order **`089`** uniquely with `? = 3` (`15→0`, `33→8`, `9→9`; no other `?3` pair maps to `8` in `decimal.txt`).
4. **Exhaustive 24-position test (`b00..b23`):** Under frozen Order `089`, `b02` ranks **`#1 / 24`** on the SWET pair+contact scorer (`+0.3524` vs. runner-up `b04` `+0.3449`, which corrupts `тимрдва`, `положеные`, `наркомзчрава`, `мижелион`, `слуте`, `усырьте`, `раправку`).

### Strictly Separate Editorial Reconstruction of Dropped Group `b2` = `04336`
With `b2 = ?????`, the four body digits (`d1, d2, d4, d5`) of `b2` land in plain column `4` (sending step 0 of Order `089`), rows `8–11`, while `d3` supplies early indicator position 2:
- `d1` → pair `R08C04–05` (`?7`) in `ми[?7]лион` → `07 = л` ⇒ **`d1 = 0`**
- `d2` → pair `R09C04–05` (`?4`) in `слу[?4]е` → `44 = ча` ⇒ **`d2 = 4`**
- `d3` → early indicator `15[d3]39` (`089`) → `33 = 8` ⇒ **`d3 = 3`**
- `d4` → pair `R10C04–05` (`?6`) in `ус[?6]рьте` → `36 = ко` ⇒ **`d4 = 3`**
- `d5` → pair `R11C04–05` (`?6`) in `[?6]правку` → `66 = от` ⇒ **`d5 = 6`**

Thus the dropped group is uniquely reconstructed as **`04336`**, restoring `миллион`, `случае`, `ускорьте`, and `отправку`. This editorial reconstruction is **never** included in any primary null-control score.

---

## 4. Raw Unedited Decodes, Reception Slips & Historical Context

- **Pre-scan-fix (`74436`, `80121`, `062?1`, `937?3`, `b2=?????`):**
  `от"воибва"нмрдвапятьшестдва.сообщите?ложениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструмеботысуммуодин??лионмарок.слу?евыдачизакавеус?рьтеприемку?правку`
- **All 4 contested digits masked (`7?436`, `?0121`, `062?1`, `937?3`, `b2=?????`):**
  `от"вои?ва"нмрдвапятьшестдва.сообщите?ложениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструме?тысуммуодин??лионмарок.слу?евыдачизакавеус?рьтеприемку?правку`
- **Scan-verified (`76436`, `30121`, `06221`, `93733`, `b2=?????`):**
  `от"воикова"нмрдвапятьшестдва.сообщитеположениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструментысуммуодинми?лионмарок.слу?евыдачизакавеус?рьтеприемку?правку`
- **Separate editorial `b2 = 04336` check:**
  `от"воикова"нмрдвапятьшестдва.сообщитеположениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструментысуммуодинмиллионмарок.случаевыдачизакавеускорьтеприемкуотправку`

### Wire Reception Slips (`2` Single-Digit Slips in `125` Observed Pairs)
1. **Pair 60 (`R05C10–11`):** raw `13 = об` (`raw39.d1 = 1` of crisp `11129`, `raw23.d5 = 3` of `00463`) for `03 = р` in `хиру[р]гические` (`1` for `0`).
2. **Pair 109 (`R09C20–21`):** raw `96 = ве` (`raw15.d5 = 9` of crisp `81019`, `raw18.d1 = 6` of `64254`) for `26 = за` in `зака[за]` (`9` for `2`).

### Normalized Russian Reading & English Translation
- **Russian:** `От "Войкова" нмр два пять шест[ь] два. Сообщите положение заказа "Наркомздрава" посредстве "Дауге" хиру[р]гические также зуб[ные] инструменты сумму один ми[л]лион марок. Слу[ча]е выдачи зака[за] ус[ко]рьте приемку [от]правку`
- **English:** `From "Voikov" Nr 2562. Report status of the "Narkomzdrav" [People's Commissariat of Health] order through "Dauge" [Pavel Dauge, Head of Narkomzdrav Dental Section] for surgical and also dental instruments for the sum of one million marks. In case of placement of the order, expedite acceptance [and] dispatch.`

**Historical fit:** In July 1921, **Pyotr Lazarevich Voikov** sat on the Collegium of NKVT (*Narkomvneshtorg*) overseeing foreign procurement and hard-currency allocations, while **Pavel Georgievich Dauge** (1869–1946) headed the Dental Section of **Narkomzdrav** (RSFSR People's Commissariat of Health, 1918–1928) and arranged German surgical and dental supply purchases via the Berlin mission under Viktor Kopp. Furthermore, `#9045` provides the first Moscow→Berlin confirmation of SWET Order `089` (`w=22`), previously attested only on three April–May 1921 Berlin→Moscow wires (`#199`, `#352`, `#354`).

---

## 5. Key Attestation & Zero-DOF Null Controls

- **Transposition key (`key.tsv`):** All `22/22` columns of frozen Order `089` are attested `8–12×` in `#9045` (`8` observed digits in col 4 due to the 4 masked body digits of dropped `b2`; `11–12` in all other 21 columns; `0` zero-occurrence entries).
- **Dinome attestation (`b2` masked):** Across `125` observed dinome pairs (`4` masked at `b2`), **`57`** distinct SWET Russian dinomes occur `>= 1×` = **`27` attested `>= 2×`** + **`30` singletons (`1×`)**.
- **5,000-trial random `w=22` column permutation controls (`seed = 9045`, dropped `b2` strictly masked as `?????`):**

| Variant (`b2 = ?????`) | Exact `targets/swet1921` DVP+Contact Scorer | Standalone Stdlib `swet1921` Pair+Contact Scorer |
|---|---|---|
| **Pre-scan-fix raw** (`74436`, `80121`, `062?1`, `937?3`) | `Real = +0.4342`, `Null = -1.6367 ± 0.1679`, **`z = +12.34`**, **`0/5000`** (`p = 0.000200`) | `Real = +0.2967`, `Null = -0.6052 ± 0.0938`, **`z = +9.61`**, **`0/5000`** (`p = 0.000200`) |
| **All 4 contested masked** (`7?436`, `?0121`, `062?1`, `937?3`) | `Real = +0.5084`, `Null = -1.5799 ± 0.1652`, **`z = +12.64`**, **`0/5000`** (`p = 0.000200`) | `Real = +0.3361`, `Null = -0.5906 ± 0.0930`, **`z = +9.97`**, **`0/5000`** (`p = 0.000200`) |
| **Post-scan-fix** (`76436`, `30121`, `06221`, `93733`) | `Real = +0.5596`, `Null = -1.6959 ± 0.1713`, **`z = +13.17`**, **`0/5000`** (`p = 0.000200`) | `Real = +0.3524`, `Null = -0.6168 ± 0.0949`, **`z = +10.21`**, **`0/5000`** (`p = 0.000200`) |

All framing proofs, decodes, active-key counts, and standalone null controls are reproduced deterministically offline by `python -B verify_cat9045.py` (100% Python stdlib, strictly read-only).
