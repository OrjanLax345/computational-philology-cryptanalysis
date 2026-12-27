# Solution: Catalogue #9045 — Chicherin to Kopp (Berlin), SWET Radiogram 338 / `4298 s` (17 July 1921, Frozen Order `089`, Voikov Order 2562)

- **Catalogue entry:** `#9045` — Georgy Chicherin (Moscow; relaying Pyotr Voikov, Nr 2562) to Viktor Kopp (Berlin), SWET radiogram `nr 338`, ref. `4298 s` (17 July 1921)
- **Archival source:** Central Military Archive of the Military Historical Bureau (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660` part 3, PDF p. 55 upper (pencil f. `334`, [Wayback scan p. 55](https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=55); source PDF SHA-256 `95591b1be6758f736ebe1835c55e6c913affd4855083a6fc350f77f9152ed579`, 151,765,294 bytes). Exhaustive inspection of all 140 pages of `I.301.8.660/3` confirms no duplicate or handwritten witness exists in part 3.
- **Cipher & prior art:** Unchanged frozen upstream **SWET 1921 Russian** table (`targets/swet1921/key.tsv`, `decimal.txt`) and frozen 22-column **Order `089`** (`targets/swet1921/pool.tsv`, entry `089 / P6485~1`, previously attested on Berlin→Moscow wires `#199`, `#352`, `#354`), credited to **Craig Vander Galien** and contributors in `dbourdeau/cyphersolver` (`first_break: false`, `method: "read with known key"`, **zero free parameters**). PR `#3143` decoded 14 sibling `I.301.8.660/3` SWET wires (`#9043–#9067`, `#11259–#11260`) but skipped `#9045` due to the 1 dropped group at body index 2 and truncated 4-digit late indicator `1945`. Clear-text service headers name Kopp, Berlin, Chicherin, and `swet`, so this is a zero-DOF application of frozen keys (not blind to historical context).
- **Prior-work & openness check:** Confirmed open in `catalogue.json` (`counted: true`, `verdict: "open"`) with zero open or closed GitHub issues/PRs and no entry under `targets/swet1921/texts/` or published documentary editions (`DVP IV`, *Soviet–German Relations II*).
- **Classification:** **Decoded (read with frozen upstream key)** — `125 / 129` dinome pairs (`96.9%`) observed directly from the scan (with the 1 dropped group at body index 2 strictly masked as `?????` in all primary decodes and null controls), plus 2 crisp single-digit wire reception slips (`хиру[об->р]гические`, `зака[ве->за]`). Active key attestation: `22/22` Order `089` columns attested `8–12×` (`8` observed digits in col 4 due to the 4 masked body digits of dropped `b2`; `11–12` in all other 21 columns; `0` zero-occurrence entries in `key.tsv`), and `57` active SWET Russian dinomes observed (`27` attested `>= 2×` + `30` singletons `1×`).
- **Null controls (0 DOF, 5,000 random `w=22` column permutations, dropped group `b2` strictly masked as `?????`):**

| Transcription Variant (`b2 = ?????`) | Frozen `swet1921` DVP+Contact Scorer (`z`, `ge/5000`) | Standalone Stdlib Pair+Contact Scorer (`z`, `ge/5000`) |
|---|---|---|
| **Pre-scan-fix raw** (`74436`, `80121`, `062?1`, `937?3`) | `Real = +0.4342`, `Null = -1.6367 ± 0.1679`, **`z = +12.34`**, **`0 / 5,000`** | `Real = +0.2967`, `Null = -0.6052 ± 0.0938`, **`z = +9.61`**, **`0 / 5,000`** |
| **All 4 contested digits masked** (`7?436`, `?0121`, `062?1`, `937?3`) | `Real = +0.5084`, `Null = -1.5799 ± 0.1652`, **`z = +12.64`**, **`0 / 5,000`** | `Real = +0.3361`, `Null = -0.5906 ± 0.0930`, **`z = +9.97`**, **`0 / 5,000`** |
| **Post-scan-fix (4x ink verified)** (`76436`, `30121`, `06221`, `93733`) | `Real = +0.5596`, `Null = -1.6959 ± 0.1713`, **`z = +13.17`**, **`0 / 5,000`** | `Real = +0.3524`, `Null = -0.6168 ± 0.0949`, **`z = +10.21`**, **`0 / 5,000`** |

- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`).

---

## Why PR `#3143` Skipped `#9045`: Framing Proof & Dropped Group at Body Index 2

Four independent mechanical signals uniquely locate **1 dropped 5-digit group at body index 2** (between `50561` and `31381`):

1. **Counter offset:** Counter `00025` occurs at raw index **`24`** (1 group early), while `00050` occurs at raw index **`50`** (exactly 25 groups later), proving 1 dropped group lies before `00025` and 0 between `00025` and `00050`.
2. **Length mismatch:** Raw body yields `253` digits (after 2-zero terminal fill in `40900`), whereas late indicator `07008` decodes to **`258` digits** (`07→2, 00→5, 8→8`) — a deficit of exactly `5` digits (`1` group).
3. **Indicator shift & truncation:** Late indicator `1945` is printed as **4 digits** (`19→0, 45→8`, missing literal 5th digit → `08?`). Without insertion, the early 3rd-digit string reads `1539182599`, shifting the length indicator `18259` (`259`, 1-digit slip for `258` in `raw9 = 22918`) left by 1 group. Inserting `?????` at body index 2 restores `early = 15?39 | 18259`, which uniquely requires `? = 3` (`33→8` in `decimal.txt`) to produce **Order `089`**.
4. **24-position scan uniqueness:** Testing all 24 candidate insertion slots `b00..b23` under frozen Order `089` ranks **`b02` `#1 / 24`** (`+0.3524` on the SWET pair+contact scorer), and `b02` is the sole position satisfying both `early → 089` and coherent Russian across column 4 rows 8–11.

*(Editorial note, strictly separate from bare ink and null controls: the 5 digits of the dropped group at `b02` are uniquely determined as **`04336`** — `d1=0` → `07=л` [`миллион`], `d2=4` → `44=ча` [`случае`], `d3=3` → `33=8` [Order `089`], `d4=3` → `36=ко` [`ускорьте`], `d5=6` → `66=от` [`отправку`].)*

---

## 4x Visual Paleographic Notes (`I.301.8.660/3` p. 55 upper)

- **`raw26` (`7[4/6]436`):** Overstruck `4` and `6` in digit 2; darker top stroke is `6` (`76436` → `36=ко` in `воикова`).
- **`raw32` (`062[2?]1`):** Ribbon-starved faint `2` in digit 4 visible in 4x autocontrast zoom (`06221` → `20=ми` in `миллион`).
- **`raw37` (`[3/8]0121`):** Overstruck `3` and `8` in digit 1 (`30121` → `23=н` in `инструменты`).
- **`raw45` (`93733`):** Lightly inked but structurally clear `3` in digit 4 (`93733` → `33=по` in `положение`).
- **`raw55` (`1945`):** Literally 4 printed digits on the page followed by a clean space before `07008`.
- **`raw15` (`81019`) & `raw39` (`11129`):** Crisp, unambiguous bare ink at 4x zoom, proving `хиру[об->р]гические` (`13→03`, `1` for `0` in `11129`) and `зака[ве->за]` (`96→26`, `9` for `2` in `81019`) are genuine single-digit wire reception slips.

---

## Raw Unedited Decode vs. Normalized Reading

**Raw unedited decode (scan-verified, `b2` strictly masked as `?????`):**
```text
от"воикова"нмрдвапятьшестдва.сообщитеположениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструментысуммуодинми?лионмарок.слу?евыдачизакавеус?рьтеприемку?правку
```

**Editorial `b2 = 04336` check (kept strictly separate from raw decode and null controls):**
```text
от"воикова"нмрдвапятьшестдва.сообщитеположениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструментысуммуодинмиллионмарок.случаевыдачизакавеускорьтеприемкуотправку
```

**Normalized Russian reading:**
> От "Войкова" нмр два пять шест[ь] два. Сообщите положение заказа "Наркомздрава" посредстве "Дауге" хиру[р]гические также зуб[ные] инструменты сумму один ми[л]лион марок. Слу[ча]е выдачи зака[за] ус[ко]рьте приемку [от]правку

**English translation:**
> From "Voikov" Nr 2562. Report status of the "Narkomzdrav" [People's Commissariat of Health] order through "Dauge" [Pavel Dauge, Head of Narkomzdrav Dental Section] for surgical and also dental instruments for the sum of one million marks. In case of placement of the order, expedite acceptance [and] dispatch.

*(Historical context: **Pyotr Lazarevich Voikov**, NKVT Collegium member overseeing Soviet hard-currency procurement in July 1921, queries Viktor Kopp in Berlin via Chicherin about a 1,000,000-mark medical/dental instrument order for **Narkomzdrav** placed through **Pavel Georgievich Dauge**, head of Narkomzdrav's Dental Section, 1918–1928.)*

---

## Inline Machine-Readable Verification Data

<details>
<summary>1. Verbatim Bare-Ink Ciphertext (CAW-WBH I.301.8.660/3 p. 55 upper — 58 printed groups; editorial b2 NOT inserted)</summary>

```text
# Header (bare ink): msp de poz dnia 17/7 godz ?
# Header (bare ink): radio polpred kopp berlin nr 338 swet
# Overstrikes/faint digits marked explicitly in bare ink; 1945 is printed as 4 digits.
68224 28104 50561 31381 91922 81131 68836 34200 37519 22918 01947
46619 63137 64033 93984 81019 21184 00112 64254 11684 62048 06135 69618
00463 00025 11396 7[4/6]436 51526 58688 31843 25996 89681 062[2?]1 11306 85231 08043
84295 [3/8]0121 54629 11129 04290 99036 30014 57545 44323 937[3?]3 81114 07109 25410
99946 00050 51238 41201 60500 90389 1945 07008 40900
# Footer (bare ink): nr. 4298 s july / 1921 tchitscherin

# Scan-verified transcription (4x ink resolution of the 2 overstrikes and 2 faint digits; still 58 raw groups, NO b2 insertion):
68224 28104 50561 31381 91922 81131 68836 34200 37519 22918 01947
46619 63137 64033 93984 81019 21184 00112 64254 11684 62048 06135 69618
00463 00025 11396 76436 51526 58688 31843 25996 89681 06221 11306 85231 08043
84295 30121 54629 11129 04290 99036 30014 57545 44323 93733 81114 07109 25410
99946 00050 51238 41201 60500 90389 1945 07008 40900
```

</details>

<details>
<summary>2. Frozen SWET 1921 Order 089 Key Reference (w=22, targets/swet1921/pool.tsv P6485~1 + key.tsv/decimal.txt)</summary>

- **Order `089` (`w=22`, zero-based plaintext columns in sending order):** `[4, 15, 1, 5, 7, 20, 21, 16, 17, 11, 9, 12, 2, 19, 3, 10, 14, 13, 8, 18, 0, 6]`
- **Dinome substitution table:** Unchanged `targets/swet1921/key.tsv` (`100` dinomes; `57` active dinomes observed in `#9045` = `27` `>= 2×` + `30` singletons `1×`).
- **Indicator table:** Unchanged `targets/swet1921/decimal.txt`.

```tsv
sending_step_0based	sending_step_1based	plain_col_0based	plain_col_1based	col_height_L258	observed_digits_b2_masked	upstream_source
0	1	4	5	12	8	targets/swet1921/pool.tsv (089, P6485~1)
1	2	15	16	12	12	targets/swet1921/pool.tsv (089, P6485~1)
2	3	1	2	12	12	targets/swet1921/pool.tsv (089, P6485~1)
3	4	5	6	12	12	targets/swet1921/pool.tsv (089, P6485~1)
4	5	7	8	12	12	targets/swet1921/pool.tsv (089, P6485~1)
5	6	20	21	11	11	targets/swet1921/pool.tsv (089, P6485~1)
6	7	21	22	11	11	targets/swet1921/pool.tsv (089, P6485~1)
7	8	16	17	11	11	targets/swet1921/pool.tsv (089, P6485~1)
8	9	17	18	11	11	targets/swet1921/pool.tsv (089, P6485~1)
9	10	11	12	12	12	targets/swet1921/pool.tsv (089, P6485~1)
10	11	9	10	12	12	targets/swet1921/pool.tsv (089, P6485~1)
11	12	12	13	12	12	targets/swet1921/pool.tsv (089, P6485~1)
12	13	2	3	12	12	targets/swet1921/pool.tsv (089, P6485~1)
13	14	19	20	11	11	targets/swet1921/pool.tsv (089, P6485~1)
14	15	3	4	12	12	targets/swet1921/pool.tsv (089, P6485~1)
15	16	10	11	12	12	targets/swet1921/pool.tsv (089, P6485~1)
16	17	14	15	12	12	targets/swet1921/pool.tsv (089, P6485~1)
17	18	13	14	12	12	targets/swet1921/pool.tsv (089, P6485~1)
18	19	8	9	12	12	targets/swet1921/pool.tsv (089, P6485~1)
19	20	18	19	11	11	targets/swet1921/pool.tsv (089, P6485~1)
20	21	0	1	12	12	targets/swet1921/pool.tsv (089, P6485~1)
21	22	6	7	12	12	targets/swet1921/pool.tsv (089, P6485~1)
```

</details>

<details>
<summary>3. Raw Unedited Decodes (Pre-Scan-Fix, All-4-Masked, Scan-Verified [all b2=?????], and Separate Editorial 04336 Check)</summary>

```text
pre_scan_fix_b2_masked:    от"воибва"нмрдвапятьшестдва.сообщите?ложениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструмеботысуммуодин??лионмарок.слу?евыдачизакавеус?рьтеприемку?правку
all_4_contested_b2_masked: от"вои?ва"нмрдвапятьшестдва.сообщите?ложениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструме?тысуммуодин??лионмарок.слу?евыдачизакавеус?рьтеприемку?правку
scan_verified_b2_masked:   от"воикова"нмрдвапятьшестдва.сообщитеположениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструментысуммуодинми?лионмарок.слу?евыдачизакавеус?рьтеприемку?правку
editorial_b2_04336:        от"воикова"нмрдвапятьшестдва.сообщитеположениезаказа"наркомздрава"посредстве"дауге"хируобгическиетакжезубинструментысуммуодинмиллионмарок.случаевыдачизакавеускорьтеприемкуотправку
```

</details>

---

## Reproducibility

Companion files: `verify_cat9045.py`, `key.tsv`, `cat9045_verified.json`, `REPORT_cat9045.md`, `LICENSE`.
Run `python -B verify_cat9045.py` (100% Python stdlib, strictly read-only, zero external dependencies, exits `0` both in-place and when copied standalone to any temporary directory).
