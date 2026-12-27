# Solution: catalogue 9016 & 9019 — Novel SWET 1921 Order `028` (w=29), 29 June 1921 (Brodowski to Chicherin, Berlin → Moscow)

**Attribution:** Google Gemini (via Google Antigravity)
**Targets:**
- **Catalogue #9019** — CAW-WBH, NDWP Division II, `I.301.8.660/3`, PDF p. 45 (typed, wire 572, relay 338) & pp. 73–75 (handwritten, wire 582, relay 338), 29 June 1921, Brodowski → Chicherin (998 digits / 499 dinomes) — **fitted wire**
- **Catalogue #9016** — CAW-WBH, NDWP Division II, `I.301.8.660/3`, PDF p. 44 (typed, wire 586, relay 332) & p. 66 (handwritten, wire 586, relay 332), 29 June 1921, Brodowski → Chicherin (346 digits / 173 dinomes) — **blind out-of-sample holdout**

**Prior-art & novelty status:** Both dispatches (text and transposition Order `028`) are unpublished; neither is present in `targets/swet1921/`, *Documents of Soviet Foreign Policy* IV, or *Soviet–German Relations* II. Both use the frozen Russian dinome table `targets/swet1921/key.tsv` (SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) with **novel 29-column transposition Order `028`** (absent from `targets/swet1921/pool.tsv` and `wires.json`).

---

## Novel Order `028` (`pool.tsv` row)

Recovered ciphertext-only with respect to key material strictly on **Cat #9019** (998 digits), then applied blindly with zero permutation re-fitting to **Cat #9016** (346 digits):

```tsv
code	source	width	order
028	P9019	29	12 17 22 7 18 20 26 15 0 4 9 1 23 6 13 16 21 24 27 10 14 28 8 3 19 25 11 5 2
```

## Statistical Validation (`N = 5,000` Random Width-29 Column Permutations)

Evaluated on the frozen `targets/swet1921` scorer (`key.tsv` + `contacts.tsv` + `dvp.u32.gz`) AND the disjoint `dvp.u32.gz` 4-gram Russian LM (`heldout.py`), reporting both strictly uncollated single-witness handwritten ink and curated witness-collated HW+TY (never inventing digits absent from both witnesses; dropped groups left as `?????`):

| Target | Role | Witness Variant | SWET Table Score (`z`, `ge/5000`) | DVP 4-gram LM (`z`, `ge/5000`) | Literal Words |
|---|---|---|---:|---:|---:|
| **#9019** (998 digits) | Fitted | Uncollated HW (`pp. 73–75`, `gap=109`, `fill=2`) | `+0.989153` (`z = +31.99`, `0/5000`) | `-2.280363` (`z = +19.74`, `0/5000`) | 64/84 (76.2%) |
| **#9019** (998 digits) | Fitted | Collated HW+TY (`+11` TY digits) | `+1.112905` (`z = +33.42`, `0/5000`) | `-2.164442` (`z = +21.09`, `0/5000`) | 72/84 (85.7%) |
| **#9016** (346 digits) | **Blind Holdout** | Uncollated HW (`p. 66`, `gap=9`, `fill=4`) | `+0.840115` (`z = +17.22`, `0/5000`) | `-2.511167` (`z = +9.49`, `0/5000`) | 20/34 (58.8%) |
| **#9016** (346 digits) | **Blind Holdout** | Collated HW+TY (`+8` TY digits) | `+1.051265` (`z = +18.80`, `0/5000`) | `-2.277817` (`z = +10.91`, `0/5000`) | 26/34 (76.5%) |

- **Dinome attestation across `#9019` + `#9016`:** `91/100` frozen `key.tsv` dinomes active — collated HW+TY: `79` attested `>= 2x` + `12` singletons `1x` (`9` unused, `65` shared between fitted `#9019` and blind holdout `#9016`); uncollated HW: `80` attested `>= 2x` + `11` singletons `1x` (`9` unused, `67` shared).
- **Framing / dropped-group proofs:**
  - `#9019`: Counters `00025..00200` verify 25 body groups per interval except `00100..00125` (24 body groups); inserting `?????` at 0-based body index `109` (slot 110) gives `995 + 5 - 2 = 998`, matching `late = 67718 83348 -> 998, 028` and TY `early[5:10] = 47498 -> 998`. (Commentary-only reconstruction of the dropped group: `15068`.)
  - `#9016`: Counter `00025` appears after 23 body groups (expected 24); inserting `?????` at 0-based body index `9` (slot 10, the final early-indicator group) explains why observed `early[5:10] = 04021` read `341` instead of `346` (`21141` slid from slot 11 into slot 10) and gives `345 + 5 - 4 = 346`, matching `late = 10226 19188 -> 346, 028`. (Commentary-only reconstruction of the dropped group: `65638`.)

---

## Cleaned Readings & English Translations

### Cat #9019 (Wire 572/582, 29 June 1921 — continuation of No. 581, Polish Sejm crisis)
- **Russian (editorial restorations in `[brackets]`):**
  Про[д]. номера пять восемь один. Национал-демократы в торжестве[н]ной декларации в сейме заявили формально о переходе от полити[ки] свободных рук к открытой оппозиции и ведут по всей линии ярую аттаку против правительства. Для нового положения характерны два факта[:] во-первых, на этот раз раздел прошел резче прежнего между правыми и ц[е]нтром, что должно усилить связь центровых групп с левыми группами. Во-вторых, руководство событиями концентрировалось не в руках «Пилсу[д]ского», а «Ви[то]са», и [ре]зультат обозначает ук[ре]пление именно элементов [к]рестьянского центр[из]ма. Лево-крестьянская группа «Вызволене» останется на частичной оппозиции. Но главная борьба пройдет между теперешней лево-центровой комбинацией и правыми. На этот раз правительство надеется иметь большинство в [се]йме и вряд ли будет спеши[ть] с выборами. Прод. следует.
- **English:**
  Continuation of number 581. The National Democrats, in a solemn declaration in the Sejm, formally announced their transition from a policy of free hands to open opposition and are conducting a fierce attack against the government all along the line. Two facts characterize the new situation: first, this time the split between the right and the center ran sharper than before, which should strengthen the link between the center groups and the left groups. Second, leadership of events has been concentrated not in the hands of "Piłsudski" but of "Witos", and the result signifies the strengthening precisely of the elements of peasant centrism. The left-peasant group "Wyzwolenie" will remain in partial opposition. However, the main struggle will take place between the present left-center combination and the right. This time the government hopes to have a majority in the Sejm and is unlikely to rush into elections. To be continued.

### Cat #9016 (Wire 586, 29 June 1921 — Krasin / Lezhava / Stomonyakov on cargo insurance) [BLIND HOLDOUT]
- **Russian (editorial restorations in `[brackets]`; literal `азапол` kept verbatim):**
  Переда[ю] ши[ф]ровку Красина: «Лежа[ва] настаивает на отмене распо[р]яжения о прекращении стра[хо]вания грузов. Переговорите об этом в Москве. Я считаю страхов[к]у ввиду увеличения размеров наших операций ненужной.» Двадцать девятого июня нр сто семьдесят шесть `азапол` для Наркомвнештор[га] Стомонякову.
- **English:**
  I am transmitting Krasin's cipher telegram: "Lezhava insists on revoking the order discontinuing the insurance of cargoes. Discuss this in Moscow. I consider insurance unnecessary in view of the increased scale of our operations." 29 June, No. 176, `azapol` [unexpanded literal tag], for Narkomvneshtorg, to Stomonyakov.

---

<details>
<summary>Inline frozen key.tsv (targets/swet1921/key.tsv, SHA-256 7d0a1868...)</summary>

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
<summary>Cat #9019 — Verbatim Ciphertexts (Handwritten pp. 73–75 & Typed p. 45) and Raw Unedited Decodes</summary>

#### Handwritten witness (`I.301.8.660/3` pp. 73–75, verbatim including 2-group repetition `93073 02161` after `00075`)
```text
24680 11737 53821 10966 51859 55832 81494 15898 51497 12920
62876 11681 15391 08010 99526 57530 07180 09999 15107 75839
23578 74140 82119 90047 05039 00025 95835 03312 47944 48254
13628 91574 66901 72255 81128 12135 34505 04610 62922 36968
97714 43497 61480 05236 21080 77643 61599 08147 48605 11299
89751 00050 12783 45196 10905 13140 03891 57812 37428 01296
17020 31705 43912 92113 22618 57109 27922 81789 73594 55030
12985 45859 79392 22652 74605 07346 32503 00075 93073 02161
93073 02261 86254 81139 61321 41839 01740 01944 33985 40410
31077 19401 18139 39217 25824 82101 02252 19904 12131 22581
07416 14476 17527 14154 09647 00100 00118 63910 26412 81467
02830 03030 07890 79030 86634 53916 87183 43448 25543 66555
00017 97885 10563 11345 62592 77423 14960 39312 00446 08294
00125 01219 89386 94094 61097 19806 23941 35340 10469 19110
77908 93569 11591 07102 32442 72280 93968 18102 47657 39522
57094 39433 76400 54916 17390 61492 00150 25031 31010 54242
04571 28914 21445 50612 89209 04108 20808 02851 83423 26832
21709 25100 11550 01132 17512 92386 61720 27522 92223 56095
31913 61324 00175 57598 16065 31156 33715 02234 18903 74300
38001 03611 34103 81191 31336 20007 11019 60293 08214 02713
33844 02572 41138 27431 16524 79203 06304 34856 00200 26540
57006 67718 83348 84100
```

#### Typed witness (`I.301.8.660/3` p. 45, verbatim including 4-group repetition + `XXXXX` on row 2 and `0050.` on row 5)
```text
24680 11737 53011 10966 53859 55832 81494 15798 51497 12920
62876 11681 15391 12920 62876 11681 15391 XXXXX 08010 99526
57520 07180 09999 15107 75839 23578 74140 82119 90047 05039
00025 95835 03312 47944 48254 136.7 9157. 66901 72255 81128
12135 34505 04610 62922 36968 97714 42497 61480 05236 21080
77643 61599 08147 48605 11219 79751 0050. 12783 45196 10005
12140 03891 57182 07428 01296 17020 31795 43912 92113 22618
51109 27922 81789 594.. 55030 12985 45859 79392 22652 74605
97346 32503 00075 93073 02261 86254 .7139 61321 41839 01740
01994 33985 40410 31077 19401 17139 39217 25814 82101 42025
19904 12131 22471 07416 14486 17517 14154 09647 00100 00118
63910 28412 81467 02830 03030 08790 79030 86634 53916 77183
43448 25542 66555 00017 97785 10563 11345 65292 77423 14960
39312 00446 07294 00125 01219 89376 94094 61097 19806 23941
35340 10469 19110 77908 93569 11591 07102 32442 72280 93968
18102 48657 39522 51094 39433 76400 92.16 17390 61492 00150
25031 31010 54242 04571 28914 21445 .0612 89209 04208 20808
02851 83423 26832 21709 25100 11549 01132 17512 92386 61720
27522 92223 56095 31923 61324 00175 57598 17065 31156 33715
02234 17903 74200 38001 03611 34103 71191 33236 20007 11019
60293 08214 02713 33844 02512 41138 27431 16524 79203 06304
34856 00200 26540 57906 67718 83348 94100
```

#### Raw unedited decode — Uncollated HW (`gap=109`, `fill=2`)
```text
проц.номерапльтьвосемьодин.националтиредемократывторжествебеноидекларациивсеимезаявилиформальноопереходеотполитиетсвободныхруккоткрытоиоппозициииведутповсеилиниияруюаттакупротивправительства.дляновогоположенияхарактерныдвафакта?вопервыхзптнаетотразразделпрошелрезчепрежнегомеждуправымиицшантромзптчтодолжноусилитьсвязьцентровыхгруппслевымигруппами.вовторыхруководствособытиямиконцентрировалосьневруках"пилсла?ского"зпта"вилса"и?зультатобозвчаетук?плениеименноелементов?рестьянскогоцентр?ма.левотирекрестьянсдягруппа"выбаволене"останетсяначастичноиоппозиции.ноглавнаяборьбапроисетпеждутеперешнеилевотирецентровоикомбинациеииправыми.наетотразправительствонадеетсяиметибольшинствонабыимеиврстдлибудетспешисасвыборами.прод.следует
```

#### Raw unedited decode — Collated HW+TY (`gap=109`, `fill=2`, 11 TY digits)
```text
проц.номерапятьвосемьодин.националтиредемократывторжествебеноидекларациивсеимезаявилиформальноопереходеотполитиетсвободныхруккоткрытоиоппозициииведутповсеилиниияруюаттакупротивправительства.дляновогоположенияхарактерныдвафакта?вопервыхзптнаетотразразделпрошелрезчепрежнегомеждуправымиицшантромзптчтодолжноусилитьсвязьцентровыхгруппслевымигруппами.вовторыхруководствособытиямиконцентрировалосьневруках"пилсу?ского"зпта"вилса"и?зультатобозначаетук?плениеименноелементов?рестьянскогоцентр?ма.левотирекрестьянскаягруппа"вызволене"останетсяначастичноиоппозиции.ноглавнаяборьбапроидетмеждутеперешнеилевотирецентровоикомбинациеииправыми.наетотразправительствонадеетсяиметьбольшинствовбыимеиврядлибудетспешисасвыборами.прод.следует
```

#### Collation choices (HW → TY)
| Body group | Digit | Handwritten | Typed (selected) | Plaintext effect |
|---:|---:|---|---|---|
| 29 | 5 | `8` | `7` | в (в сейме, p467) |
| 55 | 3 | `8` | `1` | из (центризма, p341; with GAP.5=8) |
| 55 | 4 | `1` | `8` | ка (крестьянская, p355) |
| 63 | 2 | `7` | `1` | ме (между, p406) |
| 96 | 4 | `7` | `8` | на (обозначает, p307) |
| 106 | 2 | `7` | `8` | я (пять, p008) |
| 118 | 2 | `2` | `5` | ть (иметь, p460) |
| 118 | 3 | `5` | `2` | я (вряд ли, p474) |
| 143 | 2 | `7` | `1` | у (Пилсудского, p282) |
| 179 | 2 | `8` | `7` | де (пройдет, p404) |
| 192 | 4 | `7` | `1` | з (Вызволене, p365) |

</details>

<details>
<summary>Cat #9016 (Blind Holdout) — Verbatim Ciphertexts (Handwritten p. 66 & Typed p. 44) and Raw Unedited Decodes</summary>

#### Handwritten witness (`I.301.8.660/3` p. 66, complete 76 groups)
```text
00046 35108 01596 25006 95760 08880 92072 18465 49013 87206
21141 21018 93958 17483 60512 61548 42408 71033 54217 02437
30181 57418 79490 14793 00025 35509 58374 54253 91780 67066
00974 17036 69474 51206 47106 22199 25785 88664 21484 61454
60157 07940 14862 77835 61657 11643 78319 21825 74483 80290
00050 93934 18215 61569 68500 61450 44988 90216 53230 72809
99025 71331 81238 72861 64860 75161 48701 06118 38953 15810
48895 41156 48968 10226 19188 50000
```

#### Typed witness (`I.301.8.660/3` p. 44, verbatim 70 printed groups)
```text
00046 35108 01596 25005 95760 08880 92072 18465 49013 87206
21141 21018 93958 17483 60512 61548 42408 71033 54217 02437
30181 57418 79470 14793 00025 35509 58374 542.. 66... 00974
27036 69474 51203 47106 22199 25785 88664 21475 61454 60157
07940 14862 77835 61657 00050 80344 18215 01569 68500 61450
44987 90216 53230 72809 99025 71331 71237 72861 64760 75161
48... 06118 38953 15819 48895 41156 48968 10226 19188 50000
```

#### Raw unedited decode — Uncollated HW (`gap=9`, `fill=4`)
```text
переда?шичаровкукрасина"лежа?настаиваетнаотменераспо?яженияопрекращениистра?ваниягрузов.переговоритеобекамвваскве.ясчитаюстраховлоуввидуувеличенияразмеровинашихоперацииненужнои."двадцатььвятагоиюнянрстосемьдесятшестьазапнидлянатекомвнешторжыомонякову
```

#### Raw unedited decode — Collated HW+TY (`gap=9`, `fill=4`, 8 TY digits)
```text
переда?шичаровкукрасина"лежа?настаиваетнаотменераспо?яженияопрекращениистра?ваниягрузов.переговоритеобетомвмоскве.ясчитаюстраховлоуввидуувеличенияразмеровнашихоперацииненужнои."двадцатьдевятагоиюнянрстосемьдесятшестьазаполдлянаркомвнешторжстомонякову
```

#### Collation choices (HW → TY)
| Body group | Digit | Handwritten | Typed (selected) | Plaintext effect |
|---:|---:|---|---|---|
| 3 | 5 | `6` | `5` | ст (Стомонякову, p165) |
| 22 | 4 | `9` | `7` | в (размеров, p101) |
| 32 | 5 | `6` | `3` | р (Наркомвнешторга, p156) |
| 37 | 4 | `8` | `7` | л (азапол, p151) |
| 49 | 3 | `9` | `3` | по (азапол, p150) |
| 60 | 1 | `8` | `7` | то (об этом, p067) |
| 60 | 5 | `8` | `7` | де (девятого, p125) |
| 62 | 3 | `8` | `7` | мо (в Москве, p070) |

</details>
