# Catalogue #9170 (SWET Wire Nr. 544, 18 June 1921, Order `076`) — Second Witness (`I.301.8.660/1` p. 40 upper) Fuller Reading (`68/70 = 97.1%` Verbatim / `70/70 = 100.0%` 1-Digit-Slip) & Date Correction (`8 Jun -> 18 Jun 1921`)

- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`).
- **Scope & prior-art disclosure (`first_break: false`):**
  - **Catalogue #9170 — SWET Wire Nr. 544 (`18 June 1921`, `I.301.8.660/1` PDF p. 40 upper, docket `L. 313`, 278 dinomes / 556 digits, frozen 21-column Order `076`, `076/556 · 556/076`):** Open **PR `#4531`** (`@joaocpst-code`, `2026-12-27T22:12:08Z`, `targets/swet1921no544`) submitted a single-witness reading of `#9170` from **`p. 93` only** (`61/71 = 85.9%` words [`60/70 = 85.7%` on our 70-word segmentation], `10` holes, `273/278` pairs, dated `8 June 1921` from `p. 93`'s `08 juni 1921` typo). We credit `@joaocpst-code` for that initial single-witness reading and submit a **second-witness fuller reading & date correction (`first_break: false`)** from the newly located complete second copy on **`I.301.8.660/1` PDF p. 40 upper (`L. 313`)**. Collating `p. 40 upper` with `p. 93` settles the date to **`18 June 1921`**, restores dropped group **`04249`** and overstruck **`69106`**, and repairs all four single-digit reception errors on `p. 93`, raising `#9170` to **`68/70` (`97.1%`) strict verbatim words** (`69/70 = 98.6%` counting telegraphic genitive `лежавы`; **`70/70 = 100.0%`** under `CONTRIBUTING.md`'s single-digit-slip rule; `278/278` pairs observed, `277/278 = 99.6%` exact) — crossing the `95%` read bar.
  - **Corroborating historical context on `p. 40 lower` (Adjacent Wire Nr. 545 — NOT claimed here, `first_break: false`):** Immediately beneath Wire `544` on the same archival sheet (`I.301.8.660/1` p. 40 lower, same clerk `chor. Hessel`) sits continuation wire **Funkspruch Nr. 545** (`18 June 1921`, Order `005`, `Nr. 152-a`, signed `Стомоняков`). Wire `545` was **already read on `main`** by **`dbourdeau`** on 22 December 2026 in `research/hunt_2026-12-22/wbh_a/` (`held.json`, `README.md`, and `key_tests/swet/test_log.txt`) and is covered by live open **PR `#4560`** (`@bdudout`, `2026-12-27T23:07:15Z`, `research/swet1921_caw660-1_2712/`, including a second copy on `I.301.8.660/1` PDF pp. 137–139 in `frozen/545-second-copy-variants.txt`). We cite Wire `545` strictly as corroborating historical, date (`18 juni 1921`), continuation (`прод. нр. пять четыре четыре`), and author/serial (`Nr. 152-a`, Boris Stomonyakov) context for `#9170`.
- **Archival source:** Central Military Archive of the Military Historical Bureau (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660` part 1, PDF p. 40 ([Wayback scan p. 40](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=40)) and PDF p. 93 ([Wayback scan p. 93](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=93)); source PDF SHA-256 `87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20` (`138,434,621` bytes, `140` pages).
- **Upstream key credit:** Uses unchanged frozen `targets/swet1921/key.tsv` (SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) and `decimal.txt` (credited to **Craig Vander Galien** and contributors in `dbourdeau/cyphersolver`), plus frozen 21-column **Order `076`** (credited to `targets/kopp1921no313` & `targets/lutovinov1921no191`, `agp1p7`, PR `#3095`, and David Oranchak). Clear-text headers name `Tschitscherin`, `Moskau`, `Lutowinoff`, `funkspruch nr 544`, `18 juni 1921`, and `swet`, so this decode is a **zero-DOF application of frozen upstream keys** (not blind to historical context).

---

## Statistical Validation (`N = 5,000` Random Column & Pair Permutations, 0 Free Parameters)

All three `#9170` variants rank **`#1 / 78`** across the full Russian SWET order bank with **`0 / 210`** improving 2-opt swaps, pass exact forward re-encryption round-trips (`reenc == stream`), and show **`0 / 5,000`** null exceedances across all four independent tests:

| Target & Variant (`#9170`, Order `076`) | Pairs Obs. | Strict Verbatim Words (Dan Rule) | Frozen `swet1921` DVP+Contact (`Ctrl 1a`, `z`) | `Ctrl 1b` Pair Perm (`z`) | Disjoint DVP 4-gram LM (`z`) | Standalone Stdlib Pair+Contact (`z`) |
|---|---:|---:|---:|---:|---:|---:|
| **#9170** (`p. 93` only, benchmark vs PR `#4531`) | `273/278` | `60/70` (`85.7%`, 10 holes) | `+1.0230` (**`z = +23.44`**, `0/5000`) | **`z = +16.97`** (`0/5000`) | `-2.2947` (**`z = +15.00`**, `0/5000`) | `+0.4791` (**`z = +17.83`**, `0/5000`) |
| **#9170** (`p. 40` upper single-witness, bare `33194`) | `278/278` | `67/70` (`95.7%`, 3 holes) | `+1.0601` (**`z = +24.02`**, `0/5000`) | **`z = +17.04`** (`0/5000`) | `-2.2796` (**`z = +15.50`**, `0/5000`) | `+0.4969` (**`z = +18.37`**, `0/5000`) |
| **#9170** (collated `p. 40 + p. 93`, `33184`) | `278/278` | `68/70` (`97.1%`; `69/70` gen.; `70/70` 1-dig.) | `+1.0860` (**`z = +24.03`**, `0/5000`) | **`z = +17.15`** (`0/5000`) | `-2.2548` (**`z = +15.59`**, `0/5000`) | `+0.5105` (**`z = +18.48`**, `0/5000`) |

- **Exact key attestation (`key.tsv`, 0 unused entries):** Cat `#9170` (`p. 40` single-witness and `p. 40 + p. 93` collated share the exact same 81 active dinomes, summing to `278` pairs) attests **`81` active frozen dinomes** = **`55` attested `>= 2x`** + **`26` singletons (`1x`)**. The `19` unused dinomes of frozen `targets/swet1921/key.tsv` (`00, 13, 17, 30, 31, 32, 41, 42, 44, 60, 61, 62, 65, 67, 75, 83, 85, 95, 96`) are omitted from `key.tsv`. Transposition columns: `21/21` columns of Order `076` attested `26–27x`.

---

## Collated Reading, Translation & Corroborating Context

### Catalogue #9170 — Wire Nr. 544 (`18 June 1921`, Order `076`, Collated `p. 40 + p. 93`)
- **Normalized Russian (editorial restorations in `[brackets]`):**
  > Лежавы [Лежаве]. «Копия» «Якубовичу». Наше два четыре мая номер девять ноль девять и шифровка два шесть мая нр. сто семнадцать тире а. На основании переговоров с «Красиным» в «Берлине» и последующей переписки мы отказали меховщикам [в] поездке [в] «Москву», указав, что меха будут [п]родаваться за границей на аукционах и что предварительный осмотр в России излишен, ибо пробные партии наших мехов уже прибывают [в] Германию. После долгих переговоров вчера меховщики сами отказались [от] поездки. Прод[олжение] след[ует].
- **English translation:**
  > For Lezhava. Copy to Yakubovich. Re our [telegram of] 24 May No. 909 and ciphergram of 26 May Nr. 117-a. On the basis of negotiations with Krasin in Berlin and subsequent correspondence, we refused the furriers a trip to Moscow, pointing out that the furs will be sold abroad at auctions and that preliminary inspection in Russia is superfluous, as trial shipments of our furs are already arriving in Germany. After lengthy negotiations yesterday, the furriers themselves abandoned the trip. To be continued.

### Corroborating Context from Adjacent `p. 40 lower` (Wire Nr. 545 — Already Read in `wbh_a` & PR `#4560`)
Immediately below Wire `544` on `I.301.8.660/1` p. 40 sits `funkspruch nr.545 v 18 juni 1921 swet .-` (already read on `main` by `dbourdeau` in `research/hunt_2026-12-22/wbh_a/` and covered by live open PR `#4560` by `@bdudout`, which also collates the second copy on `I.301.8.660/1` pp. 137–139). Because Wire `545` shares the identical `18 juni 1921` date header on the same sheet, opens `прод. нр. пять четыре четыре` ("Continuation of Nr. 544"), and closes `номер сто пятьдесят два тире а. Стомоняков.`, it independently corroborates: (1) `#9170`'s corrected date of **`18 June 1921`** (refuting `p. 93`'s `08 juni 1921`), (2) `#9170`'s ending `продслед` ("to be continued", leading into the inaugural September 1921 Leipzig fur auction report), and (3) **Boris Stomonyakov** (head of the Soviet Trade Mission in Berlin, internal serial `152-a`, matching `157-a` [20 June, `#9171`] and `159-a` [21 June, `#9152`]) as author of the combined dispatch to Deputy Foreign Trade Commissar Andrei Lezhava.

---

## Witness Collation (`#9170`: `p. 40 upper` vs `p. 93`) & 600-DPI Paleographic Notes

### Exact Group-by-Group Diffs on `#9170` (`121` Aligned Groups)
Both witnesses contain an operator radio repeat after `00050` (`5` groups on `p. 93`, `6` verbatim groups on `p. 40 upper`). Once deduplicated and aligned to counters `00025 / 00050 / 00075 / 00100` (`raw indices 25, 51, 77, 103`), only `8` positions differ:

| Aligned Idx | Body Idx | `p. 40 upper` (`L. 313`) | `p. 93` (`L 328`) | Selected | Plaintext Effect |
|---:|---:|---|---|---|---|
| 23 | 22 | `19068` | `19058` | `19068` (`p. 40`) | `p255`: `68=щ` (`меховщики`) vs `58=ва` (`меховваики`) |
| 29 | 27 | `57476` | `57478` | `57476` (`p. 40`) | `p250`: `63=че` (`вчера`) vs `83=га` (`вгара`) |
| 33 | 31 | `69106` | `6106` (4-dig. overstrike) | `69106` (`p. 40`) | Restores digit 2 (`9`) for `p151` (`92=ч`) |
| 43 | 41 | `18529` | `28529` | `18529` (`p. 40`) | `p111`: `12=с` (`переписки`) vs `22=во` (`перепивоки`) |
| 85 | 81 | `33194` | `33184` | `33184` (`p. 93`) | `p022`: `58=ва` (`наше два`) vs `59=ть` (`наше дть`) |
| 91 | 87 | `62821` | `62921` | `62821` (`p. 40`) | `p046`: `38=ро` (`шифровка`) vs `39=до` (`шифдовка`) |
| 93 | 89 | `04249` | *(dropped)* | `04249` (`p. 40`) | Restores 5 pairs: `поездке`, `указав`, `чродаваться`, `границей`, `аукционах` |
| 120 | 115 | `0000` (4 zeros) | `00000` (5 zeros) | `00000` (`p. 93`) | Identical payload digit `#556` (`0` -> `91=д` in `продслед`) |

- **`#9170` sole remaining wire slip:** At 600 DPI on `p. 40 upper`, `04249` has a crisp, unambiguous `2` in digit 3 (`p151 = 92 = ч` for `93 = п` in `чродаваться`), proving a genuine single-digit wire slip (`2` for `3`). On `p. 40` L02, the 5 groups `24110 24609 21857 24994 94080` are handwritten in violet ink above the line with an insertion caret between `49914` and `81253`, and L03 `54594` has a violet-ink `9` over digit 4.

---

## Inline Machine-Readable Verification Data

<details>
<summary>1. Active Dinome Table — Byte-Identical key.tsv (81 Active Dinomes = 55 >=2x + 26 1x, 0 Unused; Frozen targets/swet1921/key.tsv SHA-256 7d0a1868...)</summary>

```tsv
pair	text	train_N	cat9170_p40	cat9170_collated	attestation_tier
01	и	198	19	19	>=2x
02	ны	22	3	3	>=2x
03	р	108	8	8	>=2x
04	ся	20	1	1	1x
05	вы	11	1	1	1x
06	те	33	1	1	1x
07	л	46	1	1	1x
08	ни	50	3	3	>=2x
09	х	43	4	4	>=2x
10	ме	25	5	5	>=2x
11	у	78	8	8	>=2x
12	с	148	10	10	>=2x
14	т	83	4	4	>=2x
15	з	47	2	2	>=2x
16	ра	63	3	3	>=2x
18	из	7	1	1	1x
19	са	9	1	1	1x
20	ми	42	1	1	1x
21	ц	40	3	3	>=2x
22	во	46	2	2	>=2x
23	н	89	2	2	>=2x
24	м	69	3	3	>=2x
25	но	77	3	3	>=2x
26	за	20	4	4	>=2x
27	ос	6	2	2	>=2x
28	бо	4	2	2	>=2x
29	ти	21	2	2	>=2x
33	по	71	4	4	>=2x
34	б	12	1	1	1x
35	не	37	1	1	1x
36	ко	49	1	1	1x
37	же	17	1	1	1x
38	ро	36	7	7	>=2x
39	до	18	1	1	1x
40	е	125	9	9	>=2x
43	бе	8	1	1	1x
45	г	39	3	3	>=2x
46	о	50	1	1	1x
47	в	85	13	13	>=2x
48	на	32	6	6	>=2x
49	ви	15	1	1	1x
50	ре	46	6	6	>=2x
51	а	58	6	6	>=2x
52	мы	8	1	1	1x
53	ма	15	3	3	>=2x
54	ф	20	1	1	1x
55	го	36	2	2	>=2x
56	си	21	2	2	>=2x
57	мо	20	2	2	>=2x
58	ва	24	5	6	>=2x
59	ть	27	6	5	>=2x
63	че	19	2	2	>=2x
64	ле	28	4	4	>=2x
66	от	17	2	2	>=2x
68	щ	5	2	2	>=2x
69	к	53	5	5	>=2x
70	пе	13	3	3	>=2x
71	бу	6	1	1	1x
72	ль	50	2	2	>=2x
73	ж	17	1	1	1x
74	ш	40	5	5	>=2x
76	ю	32	3	3	>=2x
77	де	41	2	2	>=2x
78	ь	30	1	1	1x
79	пи	4	1	1	1x
80	ки	30	3	3	>=2x
81	ще	10	1	1	1x
82	я	93	6	6	>=2x
84	"	51	9	9	>=2x
86	ы	32	1	1	1x
87	се	16	1	1	1x
88	бы	12	1	1	1x
89	хо	8	3	3	>=2x
90	.	60	3	3	>=2x
91	д	78	10	10	>=2x
92	ч	22	4	4	>=2x
93	п	94	6	6	>=2x
94	ли	21	4	4	>=2x
97	то	36	3	3	>=2x
98	ка	13	5	5	>=2x
99	да	13	1	1	1x
```

</details>

<details>
<summary>2. Frozen Transposition Order (Order 076 [w=21], Zero Free Parameters)</summary>

```tsv
code	source	width	order
076	targets/kopp1921no313 & targets/lutovinov1921no191 (PR #3095)	21	0 13 15 6 17 8 11 12 2 10 5 16 4 19 20 3 9 14 1 7 18
```

</details>

<details>
<summary>3. Cat #9170 (Wire 544) — Verbatim Bare-Ink Ciphertexts (p. 40 upper & p. 93) and Raw Unedited Decodes</summary>

#### Witness A: `I.301.8.660/1` PDF p. 40 upper (`L. 313`, 127 live groups including 5 violet-ink interlinear groups after `49914`, 6-group verbatim repeat after `00050`, bare `33194`, and 4-zero terminal `0000`)
```text
# Header (bare ink): Naeun do Moskwy dnia 21/6 godz. 0900     L. 313
# Header (bare ink): Tschitscherin Moskau .-
# Header (bare ink): Funkspruch nr 544 v 18 juni[xxx] 1921 swet .-
# Footer (bare ink): .- Lutowinoff .- / przyjal telegrafista chor. Hessel .-
80462 62193 00527 13178 41176 21603 27051 16033 83078 99954 12607
99420 84014 49914 24110 24609 21857 24994 94080 81253 28157 06818 41137 19068 62758 00025 89137 92290
91354 57476 69898 93251 54594 69106 58083 50396 10770 95239 64980
10109 72301 91529 32023 18529 19212 16681 57957 72458 38614 95084 10309
00050 84932 55435 00177 87300 20408 12801 23815 10931 00177 87300 20408
12801 23815 10931 11910 60898 06577 28827 52524 45860 51977 34507
60516 70998 64049 11643 38437 04214 40548 84416 37546 00075 01001
05189 80094 72741 93112 99423 33062 33194 45854 91951 11107 21087 91149
62821 76004 04249 76315 32141 04879 05582 81175 89190 84372 14617 11422
00100 06208 14153 09930 09854 45481 06808 92428 02348 05834 84127 74881
64490 15741 10439 25316 19176 0000
```

#### Witness B: `I.301.8.660/1` PDF p. 93 (`L 328`, 125 typed groups including 4-digit overstruck `6106`, 5-group repeat after `00050`, dropped `04249` between `76004` and `76315`, and 5-zero terminal `00000`)
```text
# Header (bare ink): Naeun do Moskwy dnia 21/6 godz 09.00     L 328
# Header (bare ink): nr. 223 Berlin w 137
# Header (bare ink): Tshtscherin Moskau funkspruch nr. 544 08 juni 1921 (swet) :-
# Footer (bare ink): luti inoff .-
80462 62193 00527 13178 41176 21603 27051 16033 83078 99954 12607 99420
84014 49914 24110 24609 21857 24994 94080 81253 28157 06818 41137 19058
62758 00025 89137 92290 91354 57478 69898 93251 54594 6106 58083 50396
10770 95239 64980 10109 72301 91529 32023 28529 19212 16681 57957 72458
38614 95084 10309 00050 84932 55435 00177 87300 20408 12801 23815 00177
83300 20408 12801 23815 10931 11910 60898 06577 28827 52524 45860 51977
34507 60516 70998 64049 11643 38437 04214 40548 84416 37546 00075 01001
05189 80094 72741 93112 99423 33062 33184 45854 91951 11107 21087 91149
62921 76004 76315 32141 04879 05582 81175 89190 84372 14617 11422 00100
06208 14153 09930 09854 45481 06808 92428 02348 05834 84127 74881 64490
15741 10439 25316 19176 00000
```

#### Raw unedited decodes (`#9170`, frozen Order `076`, 556 digits / 278 pairs)
```text
p93_single_aligned: лежавы"копия"якубовичу"нашедвачетыремаяномердевятьнольдевятьишифдовкадвашестьмаянр.стосемнадцатьтиреанаоснованиипереговоровс"красиным"в"берлине"ипоследующеиперепивокимыотказалимеховщикампоездк?"москву"указа?чтомехабудут?родаватьсязаграниц?инааукциона?ичтопредварительныиосмотрвроссииизлишенибопробныепартиинашихмеховужеприбываютгерманию.последолгихпереговороввгарамеховваикисамиотказалисьпоездки.продслед
p40_single_dedup:   лежавы"копия"якубовичу"нашедтьчетыремаяномердевятьнольдевятьишифровкадвашестьмаянр.стосемнадцатьтиреанаоснованиипереговоровс"красиным"в"берлине"ипоследующеиперепискимыотказалимеховщикампоездке"москву"указавчтомехабудутчродаватьсязаграницеинааукционахичтопредварительныиосмотрвроссииизлишенибопробныепартиинашихмеховужеприбываютгерманию.последолгихпереговороввчерамеховщикисамиотказалисьпоездки.продслед
collated_p40_p93:   лежавы"копия"якубовичу"нашедвачетыремаяномердевятьнольдевятьишифровкадвашестьмаянр.стосемнадцатьтиреанаоснованиипереговоровс"красиным"в"берлине"ипоследующеиперепискимыотказалимеховщикампоездке"москву"указавчтомехабудутчродаватьсязаграницеинааукционахичтопредварительныиосмотрвроссииизлишенибопробныепартиинашихмеховужеприбываютгерманию.последолгихпереговороввчерамеховщикисамиотказалисьпоездки.продслед
```

</details>

---

## Reproducibility

Companion files: `verify_cat9170.py`, `key.tsv`, `cat9170_verified.json`, `REPORT_cat9170.md`, `LICENSE`.
Run `python -B verify_cat9170.py` (100% Python stdlib, strictly read-only, exits `0` both in-place and when copied standalone to any temporary directory).
