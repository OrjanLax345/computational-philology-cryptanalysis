# Solution: Catalogue #9162 — SWET Radiogram 616 (7 July 1921, Viktor Kopp to Chicherin, Order `028`: SS *Transbalt*, Reichstag POW Ratification & Destroyer Escort)

- **Catalogue entry:** `#9162` — SWET radiogram `616`, Berlin mission (**signed Viktor Kopp**) to Georgy Chicherin (Moscow), **7 July 1921**, Berlin relay `74`, count `158`
- **Archival source:** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 2, PDF pp. `134–135` (archival folios `273–274`; [Wayback p. 134](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=134), [Wayback p. 135](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=135); source PDF SHA-256 `ea67be4ff0e7bc1ee313c30bc70e8ea5317f87b468cdd80f525c50d89c54d8c5`)
- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`, archival scans excluded)
- **Prior-work & credit:**
  - Confirmed **open** on `dbourdeau/cyphersolver` (`catalogue.json` `verdict: "open"`, 0 issues, 0 PRs, 0 `targets/`).
  - **Credit to Craig Vander Galien** for the frozen SWET dinome table (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, applied unchanged).
  - **Credit to David Oranchak** (21 December 2026, §12 open-SWET table) for the earlier partial machine gist under pre-`(5,2)`-fix `new 028 (9173)` (DVP 4-gram score `-2.5518`, missing *Transbalt*, *Germpra*, the destroyer escort, and sender *Kopp*).
  - **Blind full read (`first_break: false`, zero free parameters):** Applying the merged width-29 Order `028` from `targets/brodowski1921no582` (with the `(5,2)` column swap corrected) blindly to `#9162` improves the DVP 4-gram LM score by **`+0.5611`** (`-2.8281` → **`-2.2670`**), clearing both `N = 5,000` null controls at **`z > +16`** (`0 / 5,000` beats), recovering **`41/61` (`67.2%`)** exact bare-ink words, establishing **Viktor Kopp** as the signed sender, and yielding the complete coherent diplomatic/maritime dispatch.

---

## Quantitative Blind Improvement & Null Controls (`N = 5,000`)

| Test / Order `028` Variant | DVP 4-gram LM | Stdlib `train_N` Dinome LL | z-score | Beats / 5,000 |
|---|---:|---:|---:|---:|
| Pre-`(5,2)`-fix Order `028` (columns `5↔2` swapped) | `-2.8281` (`407` win) | `-4.34470` | — | — |
| **Merged `brodowski1921no582` Order `028`** | **`-2.2670`** (`406` win; **`+0.5611`**) | **`-4.26795`** (`+0.07676`) | — | — |
| Ctrl 1a — Random width-29 permutations (`DVP-4g`) | null `-4.2183 ± 0.1210` | — | **`+16.13`** | **`0 / 5,000`** |
| Ctrl 1b — Shuffled CT body groups (`DVP-4g`) | null `-4.2263 ± 0.1189` | — | **`+16.48`** | **`0 / 5,000`** |
| Ctrl 1a — Random width-29 perms (pure-stdlib `train_N`) | — | null `-4.95795 ± 0.05481` | **`+12.59`** | **`0 / 5,000`** |
| Ctrl 1b — Shuffled CT body groups (pure-stdlib `train_N`) | — | null `-4.94935 ± 0.05488` | **`+12.42`** | **`0 / 5,000`** |

- **Dinome attestation:** `345` total dinomes, **`78` active = `64` attested `>= 2×` + `14` singletons (`1×`)** (`22` unused; `0` invalid/open `00`/`61` pairs vs `1` under pre-fix Order `028`).
- **Key words restored by the `(5,2)` fix:** `доски → для`, `центрокифку → центроеваку`, `зкатбнаркомвнудел → зпт"наркомвнудел`, `гетсямпра → гермпра`, `тоцсбалта / леунсбалта → трамсбалта / трансбалта`, `тяжелщее?головные → тяжелыеуголовные`, `минонотцмим → миноносцем`.

---

## Cleaned Russian Reading & English Translation

**Russian (`41/61 = 67.2%` exact bare-ink words; editorial restorations of wireless reception slips in `[brackets]`):**
> Для «Литвинова», копия «Курскому», зпт Центроэваку, «[Уншлихту]», зпт «Наркомвнудел». Сегодня в «[Рейхстаге]» [ратифицируется] параграф [второй] [дополнительного] [договора] о [пленных]. [Выдачу] амнистированных [предположено] начать немедленно. Списки, заключающие около одной [тысячи] человек, у «Гермпра» готовы. [Необходимо] ускорить составление наших списков и выяснить [условия] пригодности «[Трансбалта]» для перевозки [амнистированных], [среди] которых имеются тяжелые уголовные [преступники]. Выясните [также] срочно [возможность] [сопровождения] «Трансбалта» [нашим] миноносцем. «Копп».

**English:**
> For Litvinov, copy to Kursky, Tsentroevak, Unshlikht, Narkomvnudel. Today the Reichstag is ratifying paragraph 2 of the supplementary agreement on prisoners of war [6 May 1921]. The handover of the amnestied is expected to begin immediately. Lists covering about one thousand people are ready at the German government ("Germpra"). It is necessary to speed up the compilation of our lists and clarify the suitability conditions of the "Transbalt" for transporting the amnestied, among whom there are hardened criminal offenders. Also urgently clarify the possibility of escorting the "Transbalt" with our destroyer. Kopp.

---

## 350 DPI Bare-Ink Archival Notes (`I.301.8.660/2` pp. 134–135)

1. **Crossed-out false start (`p. 134 R11C2`):** Cancelled `888=` / `818=` struck through immediately before clean `81804` (`R11C3`); omitted from the live stream.
2. **Truncated counter (`p. 134 R14C1`):** Crisp bare ink `0007` (omitting the final `5` of `00075`) at the exact 25-group boundary after `00050`.
3. **Counter clerk slip (`p. 135 R01C3`):** Crisp bare ink `00110` for `00100` at the exact 25-group boundary after `0007`; `00027` at `p. 134 R17C6` is a genuine cipher body group.
4. **350 DPI bare-ink confirmations:** `p. 134 R02C6 = 12699`, `p. 134 R06C6 = 18401` (hooked `1` matching `40301` and `20161`), and `p. 134 R12C5 = 61210` (wide overhanging arched `6` with heavy overwrite).
5. **Catalogue folio-note corrections:** `p. 134 R01C4 = 55144` (unbarred `1`, not `55744`), `p. 135 R09C1 = 40143` (not `40743`), `p. 135 R09C2 = 56552` (not `50552`).
6. **Indicators:** Early `028 / 638` (order `028` exact; length `638` garbled by radio-corrupted group `p. 134 R02C3 = 11317`); Late `690 / 076` (length `24880 → 690` exact, fill `0`; order `65686 → 076` has an overwritten 3rd digit).
7. **Reception slips (`22/23` at Hamming distance `1`):** All remaining bare-ink discrepancies were verified at 350 DPI as sharp ink on the sheet (zero silent edits).

---

## Inline Byte-Identical Verification Blocks

<details>
<summary>1. Verbatim Bare-Ink Ciphertext (I.301.8.660/2 pp. 134–135 — 148 groups: opener + 5 counters + 142 body groups)</summary>

```text
# CAW-WBH, NDWP Division II, I.301.8.660 part 2, PDF pp. 134-135 (archival ff. 273-274)
# Header (p. 134): Berlin nr 74 w 158 = Tschitscherin Moskau = Funkspruch nr 616 vom 7 Juli 1921 Swet
# Archival notes: crossed-out false start at p. 134 R11C2 (888=/818=) excluded from live stream;
#   truncated counter 0007 at p. 134 R14C1 stands for 00075; counter slip 00110 at p. 135 R01C3 stands for 00100;
#   00027 at p. 134 R17C6 is a genuine cipher group (not a counter).
40284 44116 81534 55144 83813 69807
09104 81442 11317 26286 73875 12699
34970 17037 55546 31857 91533 20439
43074 54914 19420 35223 28493 00090
40301 00025 05031 03843 31011 40093
40950 18200 12948 48446 52326 18401
20332 82595 40130 39605 56045 04595
99945 83195 01641 49150 78285 83549
94205 25099 22190 00050 05114 61022
89157 83328 52662 12611 69716 51329
50014 81804 41924 06529 09665
42802 41873 82642 40688 61210 01401
83209 11240 92814 94020 53106 37353
0007 77010 20161 99419 87063 83649
72960 32090 55220 48275 98317 41299
03917 15528 19724 04904 51370 89088
29705 85128 34103 39761 67202 00027
02524 53332 00110 07251 33881
26166 63108 53169 44985 41108
22296 18813 60403 92197 88515
14700 15242 42020 58165 64054
24241 90899 21658 19704 51588
21185 15711 61362 00125 00529
20048 43701 68360 60997 29485
58218 81579 84603 15342 71576
40143 56552 58141 41103 24880
65686 69512
# Footer (p. 135): stop / Przyjeto przez sierrranta Wierzcholskiego
```

</details>

<details>
<summary>2. Transposition Order 028 (order_028.tsv — unchanged from targets/brodowski1921no582)</summary>

```tsv
code	source	width	order
028	targets/brodowski1921no582	29	12 17 22 7 18 20 26 15 0 4 9 1 23 6 13 16 21 24 27 10 14 28 8 3 19 25 11 5 2
```

</details>

<details>
<summary>3. Frozen SWET Dinome Table (key.tsv — unchanged targets/swet1921/key.tsv, SHA-256 7d0a1868...)</summary>

```tsv
pair	text	train_N
00	?	1
01	и	198
02	ны	22
03	р	108
04	ся	20
05	вы	11
06	те	33
07	л	46
08	ни	50
09	х	43
10	ме	25
11	у	78
12	с	148
13	об	10
14	т	83
15	з	47
16	ра	63
17	ла	20
18	из	7
19	са	9
20	ми	42
21	ц	40
22	во	46
23	н	89
24	м	69
25	но	77
26	за	20
27	ос	6
28	бо	4
29	ти	21
30	ет	19
31	со	28
32	ин	16
33	по	71
34	б	12
35	не	37
36	ко	49
37	же	17
38	ро	36
39	до	18
40	е	125
41	ша	4
42	ия	3
43	бе	8
44	ча	10
45	г	39
46	о	50
47	в	85
48	на	32
49	ви	15
50	ре	46
51	а	58
52	мы	8
53	ма	15
54	ф	20
55	го	36
56	си	21
57	мо	20
58	ва	24
59	ть	27
60	ло	26
61	?	1
62	му	3
63	че	19
64	ле	28
65	та	23
66	от	17
67	ан	14
68	щ	5
69	к	53
70	пе	13
71	бу	6
72	ль	50
73	ж	17
74	ш	40
75	ба	2
76	ю	32
77	де	41
78	ь	30
79	пи	4
80	ки	30
81	ще	10
82	я	93
83	га	9
84	"	51
85	ст	50
86	ы	32
87	се	16
88	бы	12
89	хо	8
90	.	60
91	д	78
92	ч	22
93	п	94
94	ли	21
95	ши	9
96	ве	20
97	то	36
98	ка	13
99	да	13
```

</details>

<details>
<summary>4. Raw Unedited Decodes (Merged Order 028 vs Pre-(5,2)-Fix Order 028) & Bare-Ink Slip Audit TSV</summary>

```text
raw_decode_merged_028:     для"литвинова"копия"курскому"зптцентроеваку"уношлихту"зпт"наркомвнудел".сегодняв"реихстегегаратифицирумесяпараграфвлроидопоинительногодогововеопленныпи.выдальуамнистированныхпредполоненоначатьнемедленно.спискизаключающиеоколоодноиобысячичеловеку"гермпра"готовы.необходитьускоритьсоставлениенашихсписковивыяснитьусетвияпригодности"трамсбалта"дляперевозкиамнивотированныхворедикоторыхимеютсятяжелыеуголовные.реступники.выяснитетаксосрочновоггожностьсопромыждения"трансбалта"нашинминоносцемло"копп".
raw_decode_pre_5_2_fix:    доски"литвинова"копия"курскому"зптцентрокифку"уношлихту"зкатбнаркомвнудел".сезшиняв"реихстегегазтилеицирумесяпараграшглроидопоинительногодотьвосиопленныпи.выдальуа"ныстированныхпредполобновачатьнемедленно.спислобоключающиеоколоо.ноуобысячичеловеку"гетсямпра"готовы.необходитьускоритьсоставлениевалихсписковивыяснитьобсмевияпригодности"тоцсбалта"дляперевозяасянивотированныхворедиюпрыхимеютсятяжелщее?головные.реступникирехяснитетаксосрочнововгоманостьсопромыждения"леунсбалта"нашинминонотцмимло"копп".
```

```tsv
dinome_idx	raw_pair	raw_txt	expected_txt	expected_pair	hamming	d1_source	d2_source	word_context	category
36	25	но	н	23	1	p135R01C1(02524).4	p134R07C2(82595).5	у[но->н]шлихту	wireless_slip
69	06	те	та	65	2	p134R03C2(17037).3	p134R11C5(06529).2	реихс[те->та]ге	clerk_orthography_slip
72	83	га	"	84	1	p135R02C2(63108).5	p134R08C2(83195).2	реихстеге[га->"]	wireless_slip
81	10	ме	ет	30	1	p134R02C3(11317).2	p134R04C6(00090).2	ратифициру[ме->ет]ся	wireless_slip_group_11317
90	07	л	то	97	1	p134R12C4(40688).2	p134R04C1(43074).4	в[л->то]рои	wireless_slip
95	01	и	л	07	1	p134R14C2(77010).5	p134R02C3(11317).4	допо[и->л]нительного	wireless_slip_group_11317
104	96	ве	ра	16	1	p135R08C2(81579).5	p134R12C4(40688).3	догово[ве->ра]	wireless_slip
110	79	пи	х	09	1	p134R02C3(11317).5	p134R04C6(00090).4	пленны[пи->х]	wireless_slip_group_11317
114	72	ль	ч	92	1	p135R06C2(15711).3	p134R06C5(52326).2	выда[ль->ч]у	wireless_slip
131	35	не	же	37	1	p134R10C6(51329).3	p135R09C3(58141).1	предполо[не->же]но	wireless_slip
163	13	об	т	14	1	p134R04C2(54914).4	p135R03C3(60403).5	[об->т]ысячи	wireless_slip
190	59	ть	мо	57	1	p135R04C4(58165).1	p134R09C2(25099).4	необходи[ть->мо]	wireless_slip
220	30	ет	ло	60	1	p135R08C4(15342).3	p134R12C6(01401).1	ус[ет->ло]вия	wireless_slip_group_15342
234	24	м	н	23	1	p134R09C3(22190).2	p135R08C4(15342).4	тра[м->н]сбалта	wireless_slip_group_15342
251	22	во	с	12	1	p134R10C3(52662).2	p134R17C5(67202).5	амни[во->с]тированных	wireless_slip
258	22	во	с	12	1	p134R12C1(42802).5	p134R16C2(15528).4	[во->с]реди	wireless_slip
284	90	.	п	93	1	p134R02C6(12699).4	p134R05C4(03843).1	[.->п]реступники	wireless_slip
299	31	со	же	37	1	p134R05C4(03843).2	p135R05C5(51588).2	так[со->же]	wireless_slip_group_51588
305	45	г	з	15	1	p134R11C3(81804).5	p135R10C2(69512).3	во[г->з]можность	wireless_slip
306	55	го	мо	57	1	p135R04C5(64054).4	p134R09C5(05114).2	воз[го->мо]жность	wireless_slip
314	52	мы	во	22	1	p135R05C5(51588).3	p134R06C3(12948).2	сопро[мы->во]ждения	wireless_slip_group_51588
330	23	н	м	24	1	p134R03C6(20439).1	p134R12C2(41873).5	наши[н->м]	wireless_slip
338	60	ло	.	90	1	p134R10C4(12611).3	p135R01C1(02524).1	миноносцем[ло->.]	wireless_slip
```

</details>

---

## Reproducibility

Companion files: `verify_cat9162.py`, `key.tsv`, `order_028.tsv`, `cat9162_verified.json`, `REPORT_cat9162.md`, `LICENSE`.
Run `python -B verify_cat9162.py` (100% Python stdlib, strictly read-only, zero external dependencies, exits `0` both in-place and when copied standalone to any temporary directory).
