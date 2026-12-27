# Solution: Catalogue #11216 — Moscow to Brodowski (Berlin), Wire 323 / `4191/spe` (10 July 1921, SOLNZE C3, Signed Jan Berzin)

- **Catalogue entry:** `#11216` — Moscow office to Stefan Brodowski (Berlin), wire 323 [bare ink: `nr 328`], registry `4191/spe` (internal date **8 July 1921**, radio Moscow **10 July 1921**, received **11 July 1921**)
- **Archival source:** Central Military Archive of the Military Historical Bureau (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660` part 1, PDF p. 107 upper (pencil f. 106, purple stamp `L.283`, [Wayback scan p. 107](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=107); source PDF SHA-256 `87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20`, 138,434,621 bytes)
- **Cipher & prior art:** Unchanged frozen upstream **`targets/solnze1921c3/key.json`** (`keyword = зорингалец`, suffix `g[2:4]` lookup, `3399 33` SOLNZE trailer; `first_break: false`, `method: "read with known key"`, **zero free parameters**). Builds directly on Daniel Bourdeau's `kopp1921` study and the existing `targets/solnze1921c3` recovery (`S13`, `S15`, `W3`, `6920`). Because clear-text service headers name Moscow, Berlin, Polpred Brodowski, and the dates, this is a zero-DOF application of an existing key (not blind to historical context).
- **Prior-work & openness check:** Confirmed open in `catalogue.json` (`counted: true`, `verdict: "open"`) with zero open or closed GitHub issues/PRs and no entry under `targets/solnze1921c3/texts/` or published Soviet diplomatic editions (`DVP IV`).
- **Classification:** **Decoded (read with frozen upstream key)** — `129/129` four-digit body groups map deterministically under frozen `targets/solnze1921c3/key.json` (`5`-char cover head `зосри`, `119`-char Russian body, `5`-char cover tail `ьфшсч`, matching `W3` and `6920`). Active key attestation: **`63` active suffix cells = `36` attested `>= 2×` + `27` singletons (`1×`)**, `0` zero-occurrence entries in `key.tsv`. Twelve transmission character slips (`11/12` at exact suffix Hamming distance `1`) plus one dittography (`ппучен`) and two standard telegraphic abbreviations (`дпкурьерами`, `восем`) are kept strictly separate from the raw unedited decode.
- **Null control (0 DOF, 5,000 trials):** Random 10-row SOLNZE tables scored by character trigram log-likelihood on strictly disjoint Russian corpus (`solnze1921c1/c2/c4` + `swet1921`, 53,912 chars): **`Real LL = -3.2645`**, **`Null = -4.4600 ± 0.1185`**, **`z = +10.09`**, **`0 / 5,000` exceedances** (`empirical p = 0.000200`).
- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`).

---

## Historical Summary & Berzin Serial Lock

Signed by **Jan Berzin** (*Ян Карлович Берзин*, Razvedupr / Red Army Intelligence Directorate) on **8 July 1921**, internal serial **No. 515**, instructing **Stefan Brodowski** in Berlin to stop sending newspapers via diplomatic couriers and via Reval (Tallinn) because Moscow is receiving them much faster by another route.

This dispatch extends the exact monotonic **Berzin → Berlin SOLNZE C3 serial progression** already documented in `targets/solnze1921c3`:

| Dispatch | Internal Date | Route | Berzin Serial | SOLNZE C3 Status |
|---|---|---|---|---|
| `targets/solnze1921c3/texts/6920` | 11 February 1921 | Moscow → Brodowski (Berlin) | **No. 118** | Existing target |
| `targets/solnze1921c3/texts/W3` | 8 May 1921 | Moscow → Lutovinov (Berlin) | **No. 379** | Existing target |
| **Cat `#11216` (`4191/spe`)** | **8 July 1921** *(wire 10 July)* | **Moscow → Brodowski (Berlin)** | **No. 515** | **This submission** |

---

## Raw Unedited Decode vs. Normalized Reading

**Raw unedited SOLNZE C3 decode (129 chars; 5-char cover head `зосри`, 5-char cover tail `ьфшсч`):**
```text
зосрипреккатитдвысылкудпкурьерамиичерепревельгазетзцтяолрчаемыенамидрхгимппученгооаздоскореетчквосемиюлянрпятнодинпяяьберзиньфшсч
```

**Normalized Russian reading** *(brackets mark restorations of transmission slips or standard telegraphic abbreviations; raw `зцтяолрчаемые` = `з[п]т [п]ол[у]чаемые`, comma + "received")*:
> […] Прекратите высылку д[и]пкурьерами и через Ревель газет, [зпт] получаемые нами другим путем гораздо скорее. [тчк] Восем[ь] июля № пять один пять Берзин […]

**English translation:**
> [...] Cease sending newspapers by diplomatic couriers and via Reval, [as they are] received by us by another route much faster. 8 July, No. 515, Berzin [...]

---

## 4x Visual Paleographic Notes (`I.301.8.660/1` p. 107 upper)

1. **Header bare ink:** `Poz do Msp dnia 11/7 godzima 1010` (`11/7` overstruck `1`/`2`, typist typo `godzima` for `godzina`, time **`1010`** rather than `10:19`) and `radio moskau nr 149 w 137 moskau 10/7 = Berlin Polpred Brodowski= nr 328 =` (the final digit of the wire number prints closed loops like `328` in bare ink, whereas the catalogue entry titles it `wire 323`; `Polpred` has a handwritten ink `P` over the initial letter).
2. **Word-count reconciliation (`w 137`):** `129` four-digit body groups + `2` trailer groups (`3399`, `33`) + `6` clear routing/address tokens = `137`.
3. **Overstrikes & typist correction:** `7691` (R3C04, overstruck `7`), `2309` (R3C15, heavily overstruck `0`), `1021` (R4C07, darker `1` overstruck on `2`, confirming `21 = о` in `получаемые`), and between R8C11 (`9394`) and R8C12 (`9683`) a single erroneous digit (`6`/`8`) typed without a space and struck through with `/` (`9394[6/]9683`).
4. **Transmission slips (`12` total, `11/12` at suffix Hamming distance `1`):** Every one of the 12 raw-decode discrepancies (`прек[к->р]атит[д->е]`, `чере[п->з]`, `з[ц->п]т`, `[я->п]ол[р->у]чаемые`, `др[х->у]гим`, `ппу[ч->т]е[н->м]`, `го[о->р]аздо`, `пят[н->ь]`, `пя[я->т]ь`) was verified at 4x native zoom as clean printed ink on the scan—confirming genuine wire/telegraph slips rather than transcription errors.

---

## Inline Machine-Readable Verification Data

<details>
<summary>1. Verbatim Raw Ciphertext (CAW-WBH I.301.8.660/1 p. 107 upper — 129 four-digit body groups + 3399 33 trailer)</summary>

```text
# Header (bare ink): Poz do Msp dnia 11/7 godzima 1010
# Header (bare ink): radio moskau nr 149 w 137 moskau 10/7 = Berlin Polpred Brodowski= nr 328 =
# Note: struck-through extra digit between R8C11 (9394) and R8C12 (9683) omitted from transmitted stream.
3578 8952 7632 2886 8012 7822 6031 1976 7842 9013 1309 2188 2279 1340 3862 1973
3506 6049 8206 2081 4013 3789 2862 7947 7513 1857 7948 0405 6376 8631 1371 3244
3712 8679 1202 7691 1586 2163 1018 9419 1376 8873 0591 8668 7805 8874 2309 3178
6791 1825 9165 6837 0525 8008 1021 2181 2554 8420 1971 6063 1215 1406 1391 6716
5109 1097 6879 0562 1654 2528 4674 1966 0115 1990 8690 8689 5220 1876 1416 2561
6352 7921 6509 4878 2562 2217 2087 8970 9021 0954 7991 0563 4588 3238 0513 7073
1384 4149 8891 6782 4894 5207 1896 3408 4583 1923 5418 9708 0740 5616 1984 1975
3212 8160 3290 1208 3308 7805 2372 2563 4554 8378 9394 9683 8705 3480 1903 4587
4938 3399 33
# Footer (bare ink): nr 4191/spe
```

</details>

<details>
<summary>2. Frozen SOLNZE C3 Key Reference (targets/solnze1921c3/key.json, keyword зорингалец; 63 active cells in key.tsv)</summary>

- **Keyword:** `зорингалец`
- **29-letter alphabet:** `абвгдежзиклмнопрстуфхцчшщьыюя`
- **Lookup rule:** 4-digit group `abcd` → lookup suffix `cd` (row `c`, col `d`).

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

```tsv
suffix	row	col	plaintext_char	occurrences	attestation_tier	upstream_source
02	0	2	ч	1	1x	targets/solnze1921c3/key.json
03	0	3	ш	1	1x	targets/solnze1921c3/key.json
05	0	5	ь	4	ge2x	targets/solnze1921c3/key.json
06	0	6	ы	3	ge2x	targets/solnze1921c3/key.json
07	0	7	ю	1	1x	targets/solnze1921c3/key.json
08	0	8	я	5	ge2x	targets/solnze1921c3/key.json
09	0	9	а	4	ge2x	targets/solnze1921c3/key.json
12	1	2	и	3	ge2x	targets/solnze1921c3/key.json
13	1	3	к	4	ge2x	targets/solnze1921c3/key.json
15	1	5	м	2	ge2x	targets/solnze1921c3/key.json
16	1	6	н	3	ge2x	targets/solnze1921c3/key.json
17	1	7	о	1	1x	targets/solnze1921c3/key.json
18	1	8	п	2	ge2x	targets/solnze1921c3/key.json
19	1	9	р	1	1x	targets/solnze1921c3/key.json
20	2	0	ч	2	ge2x	targets/solnze1921c3/key.json
21	2	1	о	3	ge2x	targets/solnze1921c3/key.json
22	2	2	п	1	1x	targets/solnze1921c3/key.json
23	2	3	р	1	1x	targets/solnze1921c3/key.json
25	2	5	т	2	ge2x	targets/solnze1921c3/key.json
28	2	8	х	1	1x	targets/solnze1921c3/key.json
31	3	1	р	2	ge2x	targets/solnze1921c3/key.json
32	3	2	с	1	1x	targets/solnze1921c3/key.json
37	3	7	ц	1	1x	targets/solnze1921c3/key.json
38	3	8	ч	2	ge2x	targets/solnze1921c3/key.json
40	4	0	т	2	ge2x	targets/solnze1921c3/key.json
42	4	2	к	1	1x	targets/solnze1921c3/key.json
44	4	4	м	1	1x	targets/solnze1921c3/key.json
47	4	7	п	1	1x	targets/solnze1921c3/key.json
48	4	8	р	1	1x	targets/solnze1921c3/key.json
49	4	9	с	2	ge2x	targets/solnze1921c3/key.json
52	5	2	о	2	ge2x	targets/solnze1921c3/key.json
54	5	4	р	4	ge2x	targets/solnze1921c3/key.json
57	5	7	у	1	1x	targets/solnze1921c3/key.json
60	6	0	н	1	1x	targets/solnze1921c3/key.json
61	6	1	г	1	1x	targets/solnze1921c3/key.json
62	6	2	д	4	ge2x	targets/solnze1921c3/key.json
63	6	3	е	4	ge2x	targets/solnze1921c3/key.json
65	6	5	з	1	1x	targets/solnze1921c3/key.json
66	6	6	и	1	1x	targets/solnze1921c3/key.json
68	6	8	л	1	1x	targets/solnze1921c3/key.json
70	7	0	к	1	1x	targets/solnze1921c3/key.json
71	7	1	а	2	ge2x	targets/solnze1921c3/key.json
72	7	2	б	1	1x	targets/solnze1921c3/key.json
73	7	3	в	3	ge2x	targets/solnze1921c3/key.json
74	7	4	г	2	ge2x	targets/solnze1921c3/key.json
75	7	5	д	1	1x	targets/solnze1921c3/key.json
76	7	6	е	4	ge2x	targets/solnze1921c3/key.json
78	7	8	з	4	ge2x	targets/solnze1921c3/key.json
79	7	9	и	3	ge2x	targets/solnze1921c3/key.json
80	8	0	ф	1	1x	targets/solnze1921c3/key.json
81	8	1	л	2	ge2x	targets/solnze1921c3/key.json
82	8	2	м	1	1x	targets/solnze1921c3/key.json
83	8	3	н	2	ge2x	targets/solnze1921c3/key.json
84	8	4	о	2	ge2x	targets/solnze1921c3/key.json
86	8	6	р	2	ge2x	targets/solnze1921c3/key.json
87	8	7	с	2	ge2x	targets/solnze1921c3/key.json
88	8	8	т	2	ge2x	targets/solnze1921c3/key.json
89	8	9	у	2	ge2x	targets/solnze1921c3/key.json
90	9	0	п	3	ge2x	targets/solnze1921c3/key.json
91	9	1	е	6	ge2x	targets/solnze1921c3/key.json
94	9	4	и	2	ge2x	targets/solnze1921c3/key.json
96	9	6	л	1	1x	targets/solnze1921c3/key.json
97	9	7	м	1	1x	targets/solnze1921c3/key.json
```

</details>

<details>
<summary>3. Raw Unedited Decode & Slip Audit (129 chars verbatim; 12 transmission slips logged)</summary>

```text
raw_decode_129: зосрипреккатитдвысылкудпкурьерамиичерепревельгазетзцтяолрчаемыенамидрхгимппученгооаздоскореетчквосемиюлянрпятнодинпяяьберзиньфшсч
cover_head_5:   зосри
body_119:       преккатитдвысылкудпкурьерамиичерепревельгазетзцтяолрчаемыенамидрхгимппученгооаздоскореетчквосемиюлянрпятнодинпяяьберзин
cover_tail_5:   ьфшсч
```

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

</details>

---

## Reproducibility

Companion files: `verify_cat11216.py`, `key.tsv`, `cat11216_verified.json`, `REPORT_cat11216.md`, `LICENSE`.
Run `python -B verify_cat11216.py` (100% Python stdlib, strictly read-only, zero external dependencies, exits `0` both in-place and when copied standalone to any temporary directory).
