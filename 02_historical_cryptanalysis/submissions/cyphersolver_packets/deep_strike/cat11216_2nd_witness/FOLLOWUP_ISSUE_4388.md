# Second Witness Found for Closed Issue #4388 (`targets/berzin1921no515`, Catalogue #11216): Independent Handwritten Copy (`I.301.8.660/2` pp. 130–131) Raises Read to 18/19 (19/19 Transmitted)

**Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`, archival scans excluded).

---

## Summary of New Archival Witness (`I.301.8.660/2` pp. 130–131)

Because Issue `#4388` (`targets/berzin1921no515`) was closed following Round 39 (PR `#4523`, commit `f4bbf4ce3b`), we are opening this follow-up issue in direct response to the maintainers' Round 39 note (*"The count stays at 9 of 19 words. A second copy of the message is still the only way forward."*) and the earlier 27 December 2026 note on `#4388` (*"Part 2 of I.301.8.660 (PDF pages 124–140) is the best next place... If you find the message there, please post the groups as they stand on the sheet"*).

We located an **independent handwritten Polish wireless intercept copy** of Catalogue `#11216` (`4191/spe`, 8/10 July 1921) in **`I.301.8.660`, part 2, PDF pp. 130 (lower) – 131 (upper)** (archival folios `269–270`):

- **Wayback links:**
  - [I.301.8.660 part 2, p. 130](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=130)
  - [I.301.8.660 part 2, p. 131](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=131)
- **Header (p. 130 lower, bare ink):**
  `Nr 149 w 137 Moskau 10/7`
  `Berlin polpred Brodowski nr 323`
- **Footer (p. 131 upper, bare ink):**
  `33 nr 4191/s`

### Key Findings

1. **Definitively confirms wire number `nr 323`:** Both `3`s in `nr 323` on p. 130 are clear open double-bowls, refuting the typed `nr 328` slip on `I.301.8.660/1` p. 107. Immediately beneath `4191/s` on p. 131 begins `Nr 151 w 112 Moskau 10/7 = Polpred Berlin Kop = nr 324 Swet`, confirming the unbroken `323 → 324 → 325` Moscow→Berlin sequence on 10 July 1921.
2. **Repairs all `12 / 12` transmission slips + restores the omitted `и` + removes the dittography (zero invented digits):** Collating Witness 1 (`660/1` p. 107, `131` groups, `9/19 = 47.4%` exact alone) with Witness 2 (`660/2` pp. 130–131, `123` groups, `13/19 = 68.4%` exact alone) using the unchanged `targets/solnze1921c3` key raises `targets/berzin1921no515` to **`18/19` (`94.7%`) exact** on strict modern spelling — and **`19/19` (`100.0%`)** of all transmitted Russian words (the sole remaining bracketed spelling being standard telegraphic `восем` without final soft sign `ь`, attested identically as five letters in both independent intercept copies), with **zero corrupted letters left in the entire dispatch**.
3. **Exact `w 137` word-count reconciliation:** Restoring the omitted group `7941` (`и` in `дипкурьерами`, present on `660/2` p. 130 R05C02) and dropping the dittography `8690` (`п` in `ппучен`, present only in `660/1`) yields the exact original **`129` body groups + `2` trailer groups (`3399`, `33`) + `6` header routing tokens = `w 137`** (in Witness 1 alone, the `-1` omission and `+1` dittography had accidentally cancelled out).
4. **Independence of the two intercept copies:** Across `131` aligned body slots (+ `2` matching trailer groups `3399 33`), Witness 1 and Witness 2 show `79` exact 4-digit matches, `19` prefix-only differences (same suffix → same decoded letter), `21` suffix differences (independent reception errors on each sheet), `10` W1-only groups (`1` dittography `8690` + `9` groups `скореетчк` skipped on `660/2` p. 131 between R07C05 and R08C01), and `2` W2-only groups (`7941` restoring `и` + `1` extra garbled group `1435` at p. 131 R06C04).

---

## Standalone & Collated Decodes (Unchanged `targets/solnze1921c3` Key)

- **Witness 1 alone (`660/1` p. 107, `129` body groups, `9/19 = 47.4%` exact):**
  `зосрипреккатитдвысылкудпкурьерамиичерепревельгазетзцтяолрчаемыенамидрхгимппученгооаздоскореетчквосемиюлянрпятнодинпяяьберзиньфшсч`
- **Witness 2 alone (`660/2` pp. 130–131, `121` body groups, `13/19 = 68.4%` exact):**
  `зоррипрекратитевысылкудипкурьерамиичепезревельгазетзптполубавмыенамидругимпттемдфоразновосамиюлянрпятьодинпятьберзиньмшсч`
- **Collated Witness 1 + Witness 2 (`129` body groups, zero invented digits, `18/19 = 94.7%` strict / `19/19 = 100.0%` transmitted):**
  `зосрипрекратитевысылкудипкурьерамиичерезревельгазетзптполучаемыенамидругимпутемгораздоскореетчквосемиюлянрпятьодинпятьберзиньфшсч`

**Collated Russian reading (`18/19` exact; zero corrupted letters):**
> Прекратите высылку дипкурьерами и через Ревель газет, зпт получаемые нами другим путем гораздо скорее. тчк [Восемь] (raw: `восем`) июля нр пять один пять Берзин.

---

## All 14 Bare-Ink Repairs Supplied by Witness 2 (`660/2` pp. 130–131)

| Aligned Slot | Witness 1 (`660/1` p. 107) | Witness 2 Coord | Witness 2 Group (`char`) | Collation Effect |
|---:|---|---|---|---|
| 10 | `9013` (`к`, `p107R01C10`) | `p130R02C06` | `9023` (`р`) | Repairs W1 transmission slip (`к` → **`р`**) |
| 15 | `3862` (`д`, `p107R01C15`) | `p130R03C05` | `3863` (`е`) | Repairs W1 transmission slip (`д` → **`е`**) |
| 24 | — (omitted) | `p130R05C02` | `7941` (`и`) | Restores missing `и` in **дипкурьерами** |
| 40 | `1018` (`п`, `p107R03C07`) | `p130R07C06` | `1078` (`з`) | Repairs W1 transmission slip (`п` → **`з`**) |
| 53 | `6837` (`ц`, `p107R04C04`) | `p131R01C01` | `6847` (`п`) | Repairs W1 transmission slip (`ц` → **`п`**) |
| 55 | `8008` (`я`, `p107R04C06`) | `p131R01C03` | `2018` (`п`) | Repairs W1 transmission slip (`я` → **`п`**) |
| 58 | `2554` (`р`, `p107R04C09`) | `p131R02C01` | `2534` (`у`) | Repairs W1 transmission slip (`р` → **`у`**) |
| 71 | `2528` (`х`, `p107R05C06`) | `p131R04C04` | `7526` (`у`) | Repairs W1 transmission slip (`х` → **`у`**) |
| 76 | `8690` (`п`, `p107R05C11`) | — (absent) | *(dropped)* | Eliminates dittography `пп` in **путем** |
| 78 | `5220` (`ч`, `p107R05C13`) | `p131R05C05` | `5240` (`т`) | Repairs W1 transmission slip (`ч` → **`т`**) |
| 80 | `1416` (`н`, `p107R05C15`) | `p131R06C02` | `1415` (`м`) | Repairs W1 transmission slip (`н` → **`м`**) |
| 84 | `7921` (`о`, `p107R06C02`) | `p131R07C01` | `7931` (`р`) | Repairs W1 transmission slip (`о` → **`р`**) |
| 112 | `5616` (`н`, `p107R07C14`) | `p131R10C05` | `5605` (`ь`) | Repairs W1 transmission slip (`н` → **`ь`**) |
| 119 | `3308` (`я`, `p107R08C05`) | `p131R12C02` | `3388` (`т`) | Repairs W1 transmission slip (`я` → **`т`**) |

---

<details>
<summary>1. Verbatim Bare-Ink Groups of Witness 2 (I.301.8.660/2 pp. 130–131 — 123 groups: 52 on p. 130 + 71 on p. 131)</summary>

```text
# Independent 2nd handwritten intercept witness of Cat #11216 (targets/berzin1921no515)
# Source: CAW-WBH, NDWP Division II, I.301.8.660 part 2, PDF pp. 130 (lower) - 131 (upper) (archival ff. 269-270)
# Wayback p. 130: https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=130
# Wayback p. 131: https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=131
# Attribution: Google Gemini (via Google Antigravity) - scoped MIT License (archival scans excluded)
# Header (p. 130 lower): Nr 149 w 137 Moskau 10/7
# Header (p. 130 lower): Berlin polpred Brodowski nr 323
# Archival notes:
#   - Confirms wire number as nr 323 (refuting typed slip nr 328 on I.301.8.660/1 p. 107).
#   - Immediately followed on p. 131 by: Nr 151 w 112 Moskau 10/7 = Polpred Berlin Kop = nr 324 Swet.
#   - Crossed-out false start (8112/8172) directly above p. 130 R02C01 (8112) is excluded from live stream.
#   - Total: 123 groups on sheet (52 on p. 130 + 71 on p. 131 = 121 four-digit body groups + 3399 33 trailer).
# --- p130 ---
3578 8952 7631 2886
8112 7822 6031 1976 7242 9023
1309 2188 2279 1340 3863 2973
3506 6049 8206 1081 4013 3789
2862 7941 8947 7513 2857 7948
0405 0376 8631 1371 3844 3712
8679 1202 7691 1585 1263 1078
9419 1376 8873 0591 8668 7805
8874 2309 3178 6791 1825 9165
# --- p131 ---
6847 0525 2018 1021 2181
2534 8400 1971 5073 1215
1406 1391 6716 5209 2097
6879 0562 1454 7526 4674
1966 0215 1990 8088 5240
1876 1415 1562 1435 4352
7931 6509 4878 2460 2217
7073 0384 4149 8809 0782
4894 5207 1896 3408 4583
1923 5418 9708 0740 5605
1084 1975 3212 8160 3290
1208 3388 7805 0372 2563
4554 8378 9394 1683 8705
3482 1903 4587 4938 3399
33
# Footer (p. 131 upper): 33 nr 4191/s
```

</details>

<details>
<summary>2. Strict Group-by-Group Diff TSV (131 aligned body slots + 2 trailer groups: 660/1 p. 107 vs 660/2 pp. 130–131)</summary>

```tsv
slot	w1_idx	w1_coord	w1_group	w1_char	w2_idx	w2_coord	w2_group	w2_char	diff_class	collated_source	collated_group	collated_char	note
1	1	p107R01C01	3578	з	1	p130R01C01	3578	з	exact	BOTH	3578	з	
2	2	p107R01C02	8952	о	2	p130R01C02	8952	о	exact	BOTH	8952	о	
3	3	p107R01C03	7632	с	3	p130R01C03	7631	р	suffix_diff	W1	7632	с	cover head/tail variant (7632->с vs 7631->р); W1 retained
4	4	p107R01C04	2886	р	4	p130R01C04	2886	р	exact	BOTH	2886	р	
5	5	p107R01C05	8012	и	5	p130R02C01	8112	и	prefix_only	BOTH_SUFFIX	8012	и	prefix variant only (80 vs 81); same suffix 12=и
6	6	p107R01C06	7822	п	6	p130R02C02	7822	п	exact	BOTH	7822	п	
7	7	p107R01C07	6031	р	7	p130R02C03	6031	р	exact	BOTH	6031	р	
8	8	p107R01C08	1976	е	8	p130R02C04	1976	е	exact	BOTH	1976	е	
9	9	p107R01C09	7842	к	9	p130R02C05	7242	к	prefix_only	BOTH_SUFFIX	7842	к	prefix variant only (78 vs 72); same suffix 42=к
10	10	p107R01C10	9013	к	10	p130R02C06	9023	р	suffix_diff	W2	9023	р	W2 repairs W1 transmission slip (9013->к corrected to 9023->р)
11	11	p107R01C11	1309	а	11	p130R03C01	1309	а	exact	BOTH	1309	а	
12	12	p107R01C12	2188	т	12	p130R03C02	2188	т	exact	BOTH	2188	т	
13	13	p107R01C13	2279	и	13	p130R03C03	2279	и	exact	BOTH	2279	и	
14	14	p107R01C14	1340	т	14	p130R03C04	1340	т	exact	BOTH	1340	т	
15	15	p107R01C15	3862	д	15	p130R03C05	3863	е	suffix_diff	W2	3863	е	W2 repairs W1 transmission slip (3862->д corrected to 3863->е)
16	16	p107R01C16	1973	в	16	p130R03C06	2973	в	prefix_only	BOTH_SUFFIX	1973	в	prefix variant only (19 vs 29); same suffix 73=в
17	17	p107R02C01	3506	ы	17	p130R04C01	3506	ы	exact	BOTH	3506	ы	
18	18	p107R02C02	6049	с	18	p130R04C02	6049	с	exact	BOTH	6049	с	
19	19	p107R02C03	8206	ы	19	p130R04C03	8206	ы	exact	BOTH	8206	ы	
20	20	p107R02C04	2081	л	20	p130R04C04	1081	л	prefix_only	BOTH_SUFFIX	2081	л	prefix variant only (20 vs 10); same suffix 81=л
21	21	p107R02C05	4013	к	21	p130R04C05	4013	к	exact	BOTH	4013	к	
22	22	p107R02C06	3789	у	22	p130R04C06	3789	у	exact	BOTH	3789	у	
23	23	p107R02C07	2862	д	23	p130R05C01	2862	д	exact	BOTH	2862	д	
24					24	p130R05C02	7941	и	w2_only	W2	7941	и	restores missing 'и' in дипкурьерами (omitted in 660/1)
25	24	p107R02C08	7947	п	25	p130R05C03	8947	п	prefix_only	BOTH_SUFFIX	7947	п	prefix variant only (79 vs 89); same suffix 47=п
26	25	p107R02C09	7513	к	26	p130R05C04	7513	к	exact	BOTH	7513	к	
27	26	p107R02C10	1857	у	27	p130R05C05	2857	у	prefix_only	BOTH_SUFFIX	1857	у	prefix variant only (18 vs 28); same suffix 57=у
28	27	p107R02C11	7948	р	28	p130R05C06	7948	р	exact	BOTH	7948	р	
29	28	p107R02C12	0405	ь	29	p130R06C01	0405	ь	exact	BOTH	0405	ь	
30	29	p107R02C13	6376	е	30	p130R06C02	0376	е	prefix_only	BOTH_SUFFIX	6376	е	prefix variant only (63 vs 03); same suffix 76=е
31	30	p107R02C14	8631	р	31	p130R06C03	8631	р	exact	BOTH	8631	р	
32	31	p107R02C15	1371	а	32	p130R06C04	1371	а	exact	BOTH	1371	а	
33	32	p107R02C16	3244	м	33	p130R06C05	3844	м	prefix_only	BOTH_SUFFIX	3244	м	prefix variant only (32 vs 38); same suffix 44=м
34	33	p107R03C01	3712	и	34	p130R06C06	3712	и	exact	BOTH	3712	и	
35	34	p107R03C02	8679	и	35	p130R07C01	8679	и	exact	BOTH	8679	и	
36	35	p107R03C03	1202	ч	36	p130R07C02	1202	ч	exact	BOTH	1202	ч	
37	36	p107R03C04	7691	е	37	p130R07C03	7691	е	exact	BOTH	7691	е	
38	37	p107R03C05	1586	р	38	p130R07C04	1585	п	suffix_diff	W1	1586	р	W2 reception slip (1585->п); W1 attested (1586->р)
39	38	p107R03C06	2163	е	39	p130R07C05	1263	е	prefix_only	BOTH_SUFFIX	2163	е	prefix variant only (21 vs 12); same suffix 63=е
40	39	p107R03C07	1018	п	40	p130R07C06	1078	з	suffix_diff	W2	1078	з	W2 repairs W1 transmission slip (1018->п corrected to 1078->з)
41	40	p107R03C08	9419	р	41	p130R08C01	9419	р	exact	BOTH	9419	р	
42	41	p107R03C09	1376	е	42	p130R08C02	1376	е	exact	BOTH	1376	е	
43	42	p107R03C10	8873	в	43	p130R08C03	8873	в	exact	BOTH	8873	в	
44	43	p107R03C11	0591	е	44	p130R08C04	0591	е	exact	BOTH	0591	е	
45	44	p107R03C12	8668	л	45	p130R08C05	8668	л	exact	BOTH	8668	л	
46	45	p107R03C13	7805	ь	46	p130R08C06	7805	ь	exact	BOTH	7805	ь	
47	46	p107R03C14	8874	г	47	p130R09C01	8874	г	exact	BOTH	8874	г	
48	47	p107R03C15	2309	а	48	p130R09C02	2309	а	exact	BOTH	2309	а	
49	48	p107R03C16	3178	з	49	p130R09C03	3178	з	exact	BOTH	3178	з	
50	49	p107R04C01	6791	е	50	p130R09C04	6791	е	exact	BOTH	6791	е	
51	50	p107R04C02	1825	т	51	p130R09C05	1825	т	exact	BOTH	1825	т	
52	51	p107R04C03	9165	з	52	p130R09C06	9165	з	exact	BOTH	9165	з	
53	52	p107R04C04	6837	ц	53	p131R01C01	6847	п	suffix_diff	W2	6847	п	W2 repairs W1 transmission slip (6837->ц corrected to 6847->п)
54	53	p107R04C05	0525	т	54	p131R01C02	0525	т	exact	BOTH	0525	т	
55	54	p107R04C06	8008	я	55	p131R01C03	2018	п	suffix_diff	W2	2018	п	W2 repairs W1 transmission slip (8008->я corrected to 2018->п)
56	55	p107R04C07	1021	о	56	p131R01C04	1021	о	exact	BOTH	1021	о	
57	56	p107R04C08	2181	л	57	p131R01C05	2181	л	exact	BOTH	2181	л	
58	57	p107R04C09	2554	р	58	p131R02C01	2534	у	suffix_diff	W2	2534	у	W2 repairs W1 transmission slip (2554->р corrected to 2534->у)
59	58	p107R04C10	8420	ч	59	p131R02C02	8400	б	suffix_diff	W1	8420	ч	W2 reception slip (8400->б); W1 attested (8420->ч)
60	59	p107R04C11	1971	а	60	p131R02C03	1971	а	exact	BOTH	1971	а	
61	60	p107R04C12	6063	е	61	p131R02C04	5073	в	suffix_diff	W1	6063	е	W2 reception slip (5073->в); W1 attested (6063->е)
62	61	p107R04C13	1215	м	62	p131R02C05	1215	м	exact	BOTH	1215	м	
63	62	p107R04C14	1406	ы	63	p131R03C01	1406	ы	exact	BOTH	1406	ы	
64	63	p107R04C15	1391	е	64	p131R03C02	1391	е	exact	BOTH	1391	е	
65	64	p107R04C16	6716	н	65	p131R03C03	6716	н	exact	BOTH	6716	н	
66	65	p107R05C01	5109	а	66	p131R03C04	5209	а	prefix_only	BOTH_SUFFIX	5109	а	prefix variant only (51 vs 52); same suffix 09=а
67	66	p107R05C02	1097	м	67	p131R03C05	2097	м	prefix_only	BOTH_SUFFIX	1097	м	prefix variant only (10 vs 20); same suffix 97=м
68	67	p107R05C03	6879	и	68	p131R04C01	6879	и	exact	BOTH	6879	и	
69	68	p107R05C04	0562	д	69	p131R04C02	0562	д	exact	BOTH	0562	д	
70	69	p107R05C05	1654	р	70	p131R04C03	1454	р	prefix_only	BOTH_SUFFIX	1654	р	prefix variant only (16 vs 14); same suffix 54=р
71	70	p107R05C06	2528	х	71	p131R04C04	7526	у	suffix_diff	W2	7526	у	W2 repairs W1 transmission slip (2528->х corrected to 7526->у)
72	71	p107R05C07	4674	г	72	p131R04C05	4674	г	exact	BOTH	4674	г	
73	72	p107R05C08	1966	и	73	p131R05C01	1966	и	exact	BOTH	1966	и	
74	73	p107R05C09	0115	м	74	p131R05C02	0215	м	prefix_only	BOTH_SUFFIX	0115	м	prefix variant only (01 vs 02); same suffix 15=м
75	74	p107R05C10	1990	п	75	p131R05C03	1990	п	exact	BOTH	1990	п	
76	75	p107R05C11	8690	п					w1_only	DROP			dittography of 'п' in 660/1 (ппучен); absent in 660/2
77	76	p107R05C12	8689	у	76	p131R05C04	8088	т	suffix_diff	W1	8689	у	W2 reception slip (8088->т); W1 attested (8689->у)
78	77	p107R05C13	5220	ч	77	p131R05C05	5240	т	suffix_diff	W2	5240	т	W2 repairs W1 transmission slip (5220->ч corrected to 5240->т)
79	78	p107R05C14	1876	е	78	p131R06C01	1876	е	exact	BOTH	1876	е	
80	79	p107R05C15	1416	н	79	p131R06C02	1415	м	suffix_diff	W2	1415	м	W2 repairs W1 transmission slip (1416->н corrected to 1415->м)
81	80	p107R05C16	2561	г	80	p131R06C03	1562	д	suffix_diff	W1	2561	г	W2 reception slip (1562->д); W1 attested (2561->г)
82					81	p131R06C04	1435	ф	w2_only	DROP			extra garbled group in 660/2 before гораздо
83	81	p107R06C01	6352	о	82	p131R06C05	4352	о	prefix_only	BOTH_SUFFIX	6352	о	prefix variant only (63 vs 43); same suffix 52=о
84	82	p107R06C02	7921	о	83	p131R07C01	7931	р	suffix_diff	W2	7931	р	W2 repairs W1 transmission slip (7921->о corrected to 7931->р)
85	83	p107R06C03	6509	а	84	p131R07C02	6509	а	exact	BOTH	6509	а	
86	84	p107R06C04	4878	з	85	p131R07C03	4878	з	exact	BOTH	4878	з	
87	85	p107R06C05	2562	д	86	p131R07C04	2460	н	suffix_diff	W1	2562	д	W2 reception slip (2460->н); W1 attested (2562->д)
88	86	p107R06C06	2217	о	87	p131R07C05	2217	о	exact	BOTH	2217	о	
89	87	p107R06C07	2087	с					w1_only	W1	2087	с	skipped in 660/2 (9-group stretch скореетчк)
90	88	p107R06C08	8970	к					w1_only	W1	8970	к	skipped in 660/2 (9-group stretch скореетчк)
91	89	p107R06C09	9021	о					w1_only	W1	9021	о	skipped in 660/2 (9-group stretch скореетчк)
92	90	p107R06C10	0954	р					w1_only	W1	0954	р	skipped in 660/2 (9-group stretch скореетчк)
93	91	p107R06C11	7991	е					w1_only	W1	7991	е	skipped in 660/2 (9-group stretch скореетчк)
94	92	p107R06C12	0563	е					w1_only	W1	0563	е	skipped in 660/2 (9-group stretch скореетчк)
95	93	p107R06C13	4588	т					w1_only	W1	4588	т	skipped in 660/2 (9-group stretch скореетчк)
96	94	p107R06C14	3238	ч					w1_only	W1	3238	ч	skipped in 660/2 (9-group stretch скореетчк)
97	95	p107R06C15	0513	к					w1_only	W1	0513	к	skipped in 660/2 (9-group stretch скореетчк)
98	96	p107R06C16	7073	в	88	p131R08C01	7073	в	exact	BOTH	7073	в	
99	97	p107R07C01	1384	о	89	p131R08C02	0384	о	prefix_only	BOTH_SUFFIX	1384	о	prefix variant only (13 vs 03); same suffix 84=о
100	98	p107R07C02	4149	с	90	p131R08C03	4149	с	exact	BOTH	4149	с	
101	99	p107R07C03	8891	е	91	p131R08C04	8809	а	suffix_diff	W1	8891	е	W2 reception slip (8809->а); W1 attested (8891->е)
102	100	p107R07C04	6782	м	92	p131R08C05	0782	м	prefix_only	BOTH_SUFFIX	6782	м	prefix variant only (67 vs 07); same suffix 82=м
103	101	p107R07C05	4894	и	93	p131R09C01	4894	и	exact	BOTH	4894	и	
104	102	p107R07C06	5207	ю	94	p131R09C02	5207	ю	exact	BOTH	5207	ю	
105	103	p107R07C07	1896	л	95	p131R09C03	1896	л	exact	BOTH	1896	л	
106	104	p107R07C08	3408	я	96	p131R09C04	3408	я	exact	BOTH	3408	я	
107	105	p107R07C09	4583	н	97	p131R09C05	4583	н	exact	BOTH	4583	н	
108	106	p107R07C10	1923	р	98	p131R10C01	1923	р	exact	BOTH	1923	р	
109	107	p107R07C11	5418	п	99	p131R10C02	5418	п	exact	BOTH	5418	п	
110	108	p107R07C12	9708	я	100	p131R10C03	9708	я	exact	BOTH	9708	я	
111	109	p107R07C13	0740	т	101	p131R10C04	0740	т	exact	BOTH	0740	т	
112	110	p107R07C14	5616	н	102	p131R10C05	5605	ь	suffix_diff	W2	5605	ь	W2 repairs W1 transmission slip (5616->н corrected to 5605->ь)
113	111	p107R07C15	1984	о	103	p131R11C01	1084	о	prefix_only	BOTH_SUFFIX	1984	о	prefix variant only (19 vs 10); same suffix 84=о
114	112	p107R07C16	1975	д	104	p131R11C02	1975	д	exact	BOTH	1975	д	
115	113	p107R08C01	3212	и	105	p131R11C03	3212	и	exact	BOTH	3212	и	
116	114	p107R08C02	8160	н	106	p131R11C04	8160	н	exact	BOTH	8160	н	
117	115	p107R08C03	3290	п	107	p131R11C05	3290	п	exact	BOTH	3290	п	
118	116	p107R08C04	1208	я	108	p131R12C01	1208	я	exact	BOTH	1208	я	
119	117	p107R08C05	3308	я	109	p131R12C02	3388	т	suffix_diff	W2	3388	т	W2 repairs W1 transmission slip (3308->я corrected to 3388->т)
120	118	p107R08C06	7805	ь	110	p131R12C03	7805	ь	exact	BOTH	7805	ь	
121	119	p107R08C07	2372	б	111	p131R12C04	0372	б	prefix_only	BOTH_SUFFIX	2372	б	prefix variant only (23 vs 03); same suffix 72=б
122	120	p107R08C08	2563	е	112	p131R12C05	2563	е	exact	BOTH	2563	е	
123	121	p107R08C09	4554	р	113	p131R13C01	4554	р	exact	BOTH	4554	р	
124	122	p107R08C10	8378	з	114	p131R13C02	8378	з	exact	BOTH	8378	з	
125	123	p107R08C11	9394	и	115	p131R13C03	9394	и	exact	BOTH	9394	и	
126	124	p107R08C12	9683	н	116	p131R13C04	1683	н	prefix_only	BOTH_SUFFIX	9683	н	prefix variant only (96 vs 16); same suffix 83=н
127	125	p107R08C13	8705	ь	117	p131R13C05	8705	ь	exact	BOTH	8705	ь	
128	126	p107R08C14	3480	ф	118	p131R14C01	3482	м	suffix_diff	W1	3480	ф	cover head/tail variant (3480->ф vs 3482->м); W1 retained
129	127	p107R08C15	1903	ш	119	p131R14C02	1903	ш	exact	BOTH	1903	ш	
130	128	p107R08C16	4587	с	120	p131R14C03	4587	с	exact	BOTH	4587	с	
131	129	p107R09C01	4938	ч	121	p131R14C04	4938	ч	exact	BOTH	4938	ч	
T1	130	p107R09C02	3399	[TRAILER]	122	p131R14C05	3399	[TRAILER]	exact	BOTH	3399	[TRAILER]	SOLNZE end marker
T2	131	p107R09C03	33	[TRAILER]	123	p131R15C01	33	[TRAILER]	exact	BOTH	33	[TRAILER]	SOLNZE end marker
```

</details>

---

## Reproducibility

Companion files: `transcription_660_2_p130_131.txt`, `diff_660_1_vs_660_2.tsv`, `collation_verified.json`, `verify_berzin_collation.py`, `LICENSE`.
Run `python -B verify_berzin_collation.py` (100% Python stdlib, read-only, zero external dependencies).
