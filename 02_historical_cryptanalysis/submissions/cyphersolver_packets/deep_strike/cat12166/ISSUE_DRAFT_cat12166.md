## Summary — Decoded (Catalogue `#12166`, Spring 1920, `MSK -> TCHK`)

All six previously unread sheets (**PDF pp. 130–134 and p. 118**) plus the unglossed first line of **PDF p. 135** of **catalogue `#12166`** (Central Military Archive CAW-WBH, Division II NDWP, `I.301.8.657`, part 2; `750` five-figure groups in total) have been decoded using a **newly recovered, static 100-pair (`00`–`99`) Russian homophonic substitution table** (`98` active entries covering all `31` Cyrillic letters of the 1918 alphabet; `0` unused entries; pairs `65` and `83` unattested and omitted).

### Key Cryptanalytic & Archival Findings
1. **Root cause of the prior vetting ambiguity:** The catalogue note observed that on glossed p. 135 the same pair appeared to stand for different letters (e.g. `89` for both `л` and `к`) and suspected a changing key. That was a **1-digit parity misalignment** caused by `9` five-figure groups (`45` digits, odd) on unglossed p. 135 Line 1 and an inserted 5-digit garbled duplicate group (`89189` before `86189`) on p. 135 Line 2 Group 3. Aligning parity resolves the entire 7-sheet intercept into a single static table with zero running key or superencipherment.
2. **Detached sheet `p. 118` proved to be old sheet 2:** Full decoding establishes seamless continuity across all six inter-sheet boundaries, proving that `p. 118` (90 groups, top 3 rows cropped) immediately precedes `p. 130` (old sheet 3) — joining mid-word across **`нежела-`** (`p. 118 L9g9–10`: `17310 78603`) + **`-ние`** (`p. 130 L1g1`: `58401`). Three later boundaries (`p. 132→133`, `p. 133→134`, `p. 134→135`) split single 2-digit cipher pairs across pages (`8`+`9`=`89=э`, `4`+`7`=`47=л`, `0`+`7`=`07=е`).
3. **Correspondents & Historical Identification Proved:** Proves `TCHK` = **Tashkent** (*Туркомиссия*, Turkestan Commission) receiving a sharply worded **spring 1920 (most likely March 1920)** diplomatic reprimand from **Moscow (NKID / G. V. Chicherin)** over Turkestan's autonomous foreign policy ("like Australia"), **G. I. Broido's** "Turkmen Republic" and Khiva expedition, Persia, Afghanistan, **M. M. Litvinov's** negotiations with Britain, and the closing Viceroy of India analogy.
4. **Key-table hygiene & provenance (`key.tsv`, embedded below):**
   - **`98` active entries = `89` attested `>= 2×` + `9` singletons (`1×`)** across `1,835` deduplicated true-parity pairs (`+13` missing-digit dot-pairs); **`0` unused entries** (`65` and `83` omitted).
   - Provenance split: **`72`** pairs attested on glossed p. 135 (L2–L10) + **`26`** pairs inferred exclusively from the 6 unglossed sheets.
   - Includes dedicated homophones for **`э`** (`62`, `89`), **`щ`** (`49`, `53`, `60` — with `49 = щ` corroborated by the Polish Bureau's own initial pencil `щ` on p. 135 L4g8 before context-correcting a sender slip to `ве`), **`ф`** (`06`, `11`), and **`ж`** (`31`, `57`, `73`). Two `1×` singletons (`32 = д` in `поездке` on p. 133 L6g8; `41 = р` in `препятствуете` on p. 131 L9g7) are flagged transparently as tentative (possible single-digit slips for `52 = д` and `43 = р`).

### Out-of-Sample Anti-Overfitting Validation (`10,000`-Trial Shuffled-Key Null Tests)
- **Strict zero-DOF out-of-sample test** (applying only the `71`-pair modal key extracted mechanically from the 1920 Polish Bureau's pencil gloss on p. 135 L2–L9g10 to the `6` completely unglossed sheets, `1,634` deduplicated pairs): covers **`83.48%`** (`1,364 / 1,634`) and yields **`614 / 1,126` (`54.53%`)** Russian bigram hits vs. null `198.71 ± 40.71` (max `361`), **`Z = +10.20 SD`**, **`0 / 10,000`**, exact **`p = 9.999e-05`** (`40` Russian word-stem hits vs. null max `7`, `p = 9.999e-05`).
- **Full `98`-pair key on the `6` unglossed sheets:** **`792 / 1,615` (`49.04%`)** Russian bigram hits vs. null `201.03 ± 46.04` (max `406`), **`Z = +12.84 SD`**, **`0 / 10,000`**, exact **`p = 9.999e-05`** (`90` Russian word-stem hits vs. null max `9`, `p = 9.999e-05`).

### Editorial Russian Reading (Sheets 2–8: PDF pp. 118, 130–135)
*(Raw unedited decodes with all bare-ink Morse/clerk slips, missing-digit dots, and 5-digit radio drops/repeats are provided separately in the collapsible block below.)*

> `[...поли]тики, будете нашим исполнительным органом, технически облегчающим нам ведение внешней политики в прилегающих странах и осуществляющим наши директивы. К сожалению, вы повели свою собственную внешнюю политику, не считаясь с центром, и проявили(?) неумение и нежелание проводить внешнюю политику центра. Одно из двух: либо Туркестан есть автономная колония, как Австралия, и имеет свою внешнюю политику, но в таком случае Ташкент не говорит за Москву, а только за себя, либо Ташкент говорит за Москву, и в таком случае в Ташкенте исполнительный орган Наркоминодела. Но чтоб Ташкент вел политику за Москву, не считаясь с ней и иногда в противоположном смысле — это абсурд, срывающий всю нашу внешнюю политику. Не могут два центра вести [вести] всероссийскую внешнюю политику, противореча друг другу. Мы устанавливаем российскую политику в Персии, а вы ей препятствуете вашей Туркменской республикой. Вы [зат]рудняете нашу мусульманскую политику вашей хиви[н]ской экспедицией. Вы бросаете в корзину наши инструкции относительно Афганистана. Мы потому остановились на Бройдо, что Турк[мен]ская республика была его выдумкой. Мы ее категорически отвергли. Он же, пользуясь полнотой власти, этим пренебрег, а также потому, что именно он был вами послан в Хиву. Но если Туркомиссия в этом фактически ответственна, тем хуже для Туркомиссии. Нам вовсе не надо, чтоб вы по-своему учитывали поездку Литвинова, перипетии которой вам неизвестны. Эти перипетии мы здесь учитываем, и нам нужно, чтоб наша меняющаяся в зависимости от этих перипетий политика проводилась в Ташкенте. Если вы будете выдумывать свою политику относительно Англии, вы сорвете н[ашу?]. Дело идет не о замене Туркомиссии малоавторитетной коллегией, а о замене вашей параллельной внешней политики [единой?] [в]сероссийской. Если Бройдо был умнее, но вел политику противоположную нашей, его ум приносил лишь вред. Ваш авторитет не умаляется от того, что внешняя политика ведется нами, ибо никто не удивится, [если?] внешняя политика России ведется ее центром. Аппарат вы легко соорудите(?), если он вам нужен(?). Например, вице-король Индии пользуется величайшим престижем, [а] внешнюю [пол]итику фактически [не] ведет.`

### English Translation

> `[...foreign pol]icy, you will be our executive organ, technically facilitating for us the conduct of foreign policy in the adjacent countries and carrying out our directives. Unfortunately, you have pursued your own independent foreign policy without regard for the center, and have displayed(?) ineptitude and unwillingness to carry out the foreign policy of the center. One of two things: either Turkestan is an autonomous colony, like Australia, and has its own foreign policy — in which case Tashkent does not speak for Moscow, but only for itself — or else Tashkent speaks for Moscow, and in that case there is an executive organ of the People's Commissariat of Foreign Affairs (Narkominodel) in Tashkent. But for Tashkent to conduct policy on behalf of Moscow, without regard for it and sometimes in the opposite sense — that is an absurdity that wrecks our entire foreign policy. Two centers cannot conduct [dittography: conduct] all-Russian foreign policy while contradicting each other. We establish Russian policy in Persia, and you obstruct it with your Turkmen Republic. You [ham]per our Muslim policy with your Khiv[an] expedition. You throw our instructions regarding Afghanistan into the wastebasket. We focused on Broido because the Turk[men] Republic was his invention. We categorically rejected it. Yet he, taking advantage of his plenipotentiary authority, disregarded this — and also because it was specifically he who was sent by you to Khiva. But if the Turkcommission is factually responsible for this, so much the worse for the Turkcommission. We have no need whatsoever for you to interpret Litvinov's trip in your own way, whose twists and turns are unknown to you. We take account of these twists and turns here, and we need our policy, which changes depending on these developments, to be carried out in Tashkent. If you invent your own policy regarding England, you will wreck [ours?]. It is not a question of replacing the Turkcommission with a low-authority collegium, but of replacing your parallel foreign policy with [a single?] all-Russian one. If Broido was cleverer, yet pursued a policy opposite to ours, his cleverness brought only harm. Your authority is not diminished by the fact that foreign policy is conducted by us, for no one will be surprised [if?] Russia's foreign policy is conducted by its center. You can easily set up an apparatus if [it is / they are] needed by you. For example, the Viceroy of India enjoys the greatest prestige, [yet] does [not] in fact conduct foreign policy.`

### Machine-Readable Key Table, Verbatim Ciphertext & Raw Unedited Decodes

<details>
<summary>Complete <code>key.tsv</code> (98 active entries = 89 attested &gt;=2x + 9 singletons 1x; 0 unused; pairs 65 &amp; 83 omitted)</summary>

```tsv
pair	plaintext	total_count	glossed_p135_count	unglossed_count	attestation_tier	provenance	notes
00	ц	1	1	0	singleton_1x	glossed_p135_only	
01	к	30	3	27	attested_ge2	glossed_p135_and_unglossed	
02	м	38	3	35	attested_ge2	glossed_p135_and_unglossed	
03	а	53	0	53	attested_ge2	inferred_unglossed_only	
04	г	7	1	6	attested_ge2	glossed_p135_and_unglossed	
05	х	2	0	2	attested_ge2	inferred_unglossed_only	
06	ф	1	1	0	singleton_1x	glossed_p135_only	
07	е	74	6	68	attested_ge2	glossed_p135_and_unglossed	
08	з	4	1	3	attested_ge2	glossed_p135_and_unglossed	
09	о	51	6	45	attested_ge2	glossed_p135_and_unglossed	
10	к	39	3	36	attested_ge2	glossed_p135_and_unglossed	
11	ф	4	0	4	attested_ge2	inferred_unglossed_only	Attested in Афганистана (p132 L3g6) & фактически (p133 L1g2); slip for 01/10=к in политифу (p130 L2g2)
12	ы	26	1	25	attested_ge2	glossed_p135_and_unglossed	
13	г	13	0	13	attested_ge2	inferred_unglossed_only	
14	а	2	0	2	attested_ge2	inferred_unglossed_only	
15	а	42	4	38	attested_ge2	glossed_p135_and_unglossed	
16	п	32	5	27	attested_ge2	glossed_p135_and_unglossed	
17	е	67	6	61	attested_ge2	glossed_p135_and_unglossed	
18	и	94	10	84	attested_ge2	glossed_p135_and_unglossed	
19	у	30	3	27	attested_ge2	glossed_p135_and_unglossed	
20	х	7	0	7	attested_ge2	inferred_unglossed_only	
21	а	10	5	5	attested_ge2	glossed_p135_and_unglossed	
22	о	85	4	81	attested_ge2	glossed_p135_and_unglossed	
23	ч	4	2	2	attested_ge2	glossed_p135_and_unglossed	
24	ю	7	0	7	attested_ge2	inferred_unglossed_only	
25	в	30	3	27	attested_ge2	glossed_p135_and_unglossed	
26	ш	6	1	5	attested_ge2	glossed_p135_and_unglossed	
27	у	29	1	28	attested_ge2	glossed_p135_and_unglossed	
28	д	10	1	9	attested_ge2	glossed_p135_and_unglossed	
29	ю	14	1	13	attested_ge2	glossed_p135_and_unglossed	
30	н	35	7	28	attested_ge2	glossed_p135_and_unglossed	
31	ж	3	1	2	attested_ge2	glossed_p135_and_unglossed	Attested 3x across unglossed and glossed sheets (нежела- p118 L9, нужно p133 L9, glossed престижем p135 L9)
32	д	1	0	1	singleton_1x	inferred_unglossed_only	Singleton 1x in поездке (p133 L6g8, bare ink 32011); tentative (possible slip for 52=д)
33	б	5	0	5	attested_ge2	inferred_unglossed_only	
34	с	1	0	1	singleton_1x	inferred_unglossed_only	
35	ц	1	1	0	singleton_1x	glossed_p135_only	
36	н	2	0	2	attested_ge2	inferred_unglossed_only	
37	с	55	6	49	attested_ge2	glossed_p135_and_unglossed	
38	й	9	2	7	attested_ge2	glossed_p135_and_unglossed	
39	в	44	2	42	attested_ge2	glossed_p135_and_unglossed	
40	и	57	9	48	attested_ge2	glossed_p135_and_unglossed	
41	р	1	0	1	singleton_1x	inferred_unglossed_only	Singleton 1x in препятствуете (p131 L9g7, bare ink 86441); tentative (possible slip for 43=р in 4-slip cluster)
42	т	68	6	62	attested_ge2	glossed_p135_and_unglossed	
43	р	21	3	18	attested_ge2	glossed_p135_and_unglossed	
44	ы	2	1	1	attested_ge2	glossed_p135_and_unglossed	
45	е	4	2	2	attested_ge2	glossed_p135_and_unglossed	
46	с	33	4	29	attested_ge2	glossed_p135_and_unglossed	
47	л	15	2	13	attested_ge2	glossed_p135_and_unglossed	
48	я	6	2	4	attested_ge2	glossed_p135_and_unglossed	
49	щ	4	1	3	attested_ge2	glossed_p135_and_unglossed	Attested in облегчающим (p118 L3g2) & осуществляющим (p118 L5g3); Polish Bureau first glossed щ on p135 L4g8 before context-correcting slip to ве
50	я	15	2	13	attested_ge2	glossed_p135_and_unglossed	
51	и	13	4	9	attested_ge2	glossed_p135_and_unglossed	
52	д	19	1	18	attested_ge2	glossed_p135_and_unglossed	
53	щ	5	0	5	attested_ge2	inferred_unglossed_only	Attested in осуществляющим (p118 L5g6), срывающий (p131 L3g7-8), меняющаяся (p133 L10g4); slip for 43=р in пщоводить (p130 L1g2)
54	ь	12	2	10	attested_ge2	glossed_p135_and_unglossed	
55	е	12	2	10	attested_ge2	glossed_p135_and_unglossed	
56	ч	24	0	24	attested_ge2	inferred_unglossed_only	
57	ж	7	0	7	attested_ge2	inferred_unglossed_only	
58	н	74	6	68	attested_ge2	glossed_p135_and_unglossed	
59	т	50	0	50	attested_ge2	inferred_unglossed_only	
60	щ	1	0	1	singleton_1x	inferred_unglossed_only	
61	ю	11	1	10	attested_ge2	glossed_p135_and_unglossed	
62	э	4	0	4	attested_ge2	inferred_unglossed_only	Attested in это (p131 L3g1-2), эти (p133 L8g5), этих (p133 L11g2); slip for 02=м in ваэ (p133 L7g10)
63	п	17	2	15	attested_ge2	glossed_p135_and_unglossed	
64	о	22	1	21	attested_ge2	glossed_p135_and_unglossed	
66	р	34	2	32	attested_ge2	glossed_p135_and_unglossed	
67	ш	19	2	17	attested_ge2	glossed_p135_and_unglossed	
68	е	8	3	5	attested_ge2	glossed_p135_and_unglossed	
69	м	21	3	18	attested_ge2	glossed_p135_and_unglossed	
70	к	8	3	5	attested_ge2	glossed_p135_and_unglossed	
71	ш	2	0	2	attested_ge2	inferred_unglossed_only	
72	ц	4	0	4	attested_ge2	inferred_unglossed_only	
73	ж	1	0	1	singleton_1x	inferred_unglossed_only	
74	а	13	4	9	attested_ge2	glossed_p135_and_unglossed	
75	д	10	4	6	attested_ge2	glossed_p135_and_unglossed	
76	м	6	1	5	attested_ge2	glossed_p135_and_unglossed	
77	п	5	0	5	attested_ge2	inferred_unglossed_only	
78	з	12	0	12	attested_ge2	inferred_unglossed_only	
79	б	13	0	13	attested_ge2	inferred_unglossed_only	
80	л	2	1	1	attested_ge2	glossed_p135_and_unglossed	
81	з	5	1	4	attested_ge2	glossed_p135_and_unglossed	
82	в	4	1	3	attested_ge2	glossed_p135_and_unglossed	
84	ч	7	1	6	attested_ge2	glossed_p135_and_unglossed	
85	ь	7	1	6	attested_ge2	glossed_p135_and_unglossed	
86	л	55	5	50	attested_ge2	glossed_p135_and_unglossed	
87	т	5	2	3	attested_ge2	glossed_p135_and_unglossed	
88	о	11	4	7	attested_ge2	glossed_p135_and_unglossed	
89	э	4	1	3	attested_ge2	glossed_p135_and_unglossed	Attested in экспедицией (p132 L1g3), этим (p132 L10g1), в этом (p132 L12g10 + p133 L1g1); transposition of 98=р in напэимер (p135 L7g2-3)
90	л	6	1	5	attested_ge2	glossed_p135_and_unglossed	
91	х	1	0	1	singleton_1x	inferred_unglossed_only	Singleton 1x in двух (p130 L2g10 + L3g1)
92	в	20	1	19	attested_ge2	glossed_p135_and_unglossed	
93	у	5	1	4	attested_ge2	glossed_p135_and_unglossed	
94	я	6	3	3	attested_ge2	glossed_p135_and_unglossed	
95	н	16	1	15	attested_ge2	glossed_p135_and_unglossed	
96	й	25	0	25	attested_ge2	inferred_unglossed_only	
97	т	20	7	13	attested_ge2	glossed_p135_and_unglossed	
98	р	7	2	5	attested_ge2	glossed_p135_and_unglossed	
99	и	8	4	4	attested_ge2	glossed_p135_and_unglossed
```

</details>

<details>
<summary>Complete Verbatim 750-Group Bare-Ink Ciphertext (PDF pp. 118 and 130–135; dots <code>.</code> = interceptor missing-digit marks)</summary>

```text
# PDF p118 (old sheet 2 (detached, top cropped), pencil folios 256 / 214, 90 groups)
L01: 42180 14079 27280 74217 58036 71802 40461 62286 58184 21780
L02: 56951 20264 66130 39522 76421 70558 18561 74610 18227 98617
L03: 13561 52449 18693 01569 92177 50758 18553 95817 26580 79677
L04: 09471 84240 10183 91643 18860 71315 29605 12046 42660 35815
L05: 20308 20937 19490 73742 25475 82953 18695 80326 18755 06655
L06: 01421 83912 42095 60102 70462 25703 86075 81825 25121 60925
L07: 07471 84639 22614 50933 46423 90730 95272 92530 07675 82961
L08: 63098 61842 18011 93017 46564 04215 48375 44672 07584 26609
L09: 76401 64309 48254 .0818 58071 96917 58400 71858 17310 78603

# PDF p130 (old sheet 3, pencil folios 268 / 224, 119 groups)
L01: 58401 71653 22396 45218 42542 55807 67952 92463 09861
L02: 84240 1193. 50278 42660 35922 56101 50928 30221 87852 25279
L03: 15239 22074 22256 40078 61879 69422 76601 17564 20358 07464
L04: 25421 39592 25864 76580 25001 22866 45840 50100 30174 25404
L05: 26603 86185 04018 69071 74237 39222 93958 07265 82461 16228
L06: 61842 40702 75822 39590 30164 76468 61956 03175 90367 01175
L07: 84258 07132 23909 66185 97803 02644 61029 27744 20986 .4402
L08: 27803 46077 95878 03635 84215 94861 87922 59036 71007 58421
L09: 32239 64661 85981 36921 24610 24610 39271 83949 15010 96946
L10: 86195 60317 39421 56710 07585 91799 46632 28695 .8421 78654
L11: 58129 66498 13035 83015 66102 26918 58225 20786 15420 95610
L12: 15582 25642 22795 91567 01175 84239 07861 60986 40421 81027

# PDF p131 (old sheet 4, pencil folios 269 / 225, 119 groups)
L01: 78030 20937 01251 93007 37561 84203 50378 54059 17961
L02: 84058 22045 20324 16432 25918 25091 62247 09733 02269 37021
L03: 23786 07624 20903 79379 36652 46431 23915 29534 09639 37615
L04: 81567 24255 80767 95296 11622 86404 21810 27422 25601 03301
L05: 76909 13275 92892 74720 75842 66153 90737 59189 21737 43189
L06: 24607 98228 74618 96371 02729 92580 76795 29616 32286 18012
L07: 76398 22421 83909 43175 60328 66270 45243 27132 70212 27375
L08: 20330 03398 61839 15076 94322 97461 89637 01272 91622 86404
L09: 21801 27393 31766 37184 01525 12073 86441 07775 14237 59382
L10: 71742 07920 35717 96582 79810 69175 83701 22969 80737 63197
L11: 98640 10229 69212 94319 52585 01759 07581 56719 02273 71986
L12: 85691 53046 02296 11622 47405 91810 27391 56717 96201 83940

# PDF p132 (old sheet 5, pencil folios 270 / 226, 109 groups)
L01: .5861 02296 89013 71607 28407 21807 96231 23343 22370
L02: 30752 17921 02266 81405 81995 15671 84058 37426 62701 72401
L03: 80959 30223 74059 07868 55822 03111 31558 .4375 90395 15392
L04: 28410 15021 26322 59646 91988 37420 39522 25405 71837 54301
L05: [service note: as 5 min as - segodniä budem gepedau nuwno dalche bsrasp....]
L06: 71837 54301 58866 22965 26456 59094 21966 10046 01035 06607
L07: 46631 97986 18101 57912 86030 71322 39127 52702 10229 66912
L08: 07170 11559 17042 26618 84073 71040 09599 21766 13864 06430
L09: 51076 32290 54811 94837 55772 28658 09596 49692 47033 75918
L10: 89421 80216 66075 80787 43171 31542 03105 70716 22590 90219
L11: 84422 21802 07583 00964 58791 24739 15031 81622 37860 35839
L12: 20409 22758 22173 78640 59194 31022 31022 02183 74640 94398

# PDF p133 (old sheet 6, pencil folios 271 / 227, 102 groups)
L01: 95922 02111 41042 18560 78210 40645 92517 42375 99207
L02: 58951 59707 02201  |  [service note: as mom as 5j de msk - nr nr nil nil -]
L03: [service note: k k lch de msk - gm gm kk tchk de msk -]
L04: 59701 02201 95717 75905 04219 43102 12028 37451 84059 22560
L05: 11530 03029 26439 40179 50758 03522 25659 22782 51216 64373
L06: 92217 02271 95618 59129 20386 18632 21778 32011 78640 58391
L07: 85822 92036 30766 18160 75918 40102 24209 66229 63903 62301
L08: 71878 39173 75938 12625 91816 08661 86317 59184 00212 78521
L09: 73754 19561 85912 39031 70218 58030 23019 31582 25659 22795
L10: 81567 03021 75850 61531 55037 94258 10325 18375 00222 37594
L11: 02259 62421 82016 17661 87717 58189 61622 86185 94010 03776
L12: 62292 22521 88615 37543 95903 67011 75842 17422 25610 07374

# PDF p134 (old sheet [7], pencil folios 272 / 228, 119 groups)
L01: 71825 12331 95217 59553 94475 19021 29215 59543 42522
L02: 24636 48651 97990 12709 42308 84618 42078 68585 22033 60486
L03: 40513 91246 09432 51796 68302 .1256 52098 410.4 28178 68751
L04: 52179 73055 09787 40217 95074 29343 70640 24037 46519 96903
L05: 86881 52597 09434 05907 97952 23870 69478 66813 40079 60309
L06: 08740 20795 68252 16755 96167 46615 86906 94785 30229 62458
L07: 17263 00738 16094 71697 0519. 15575 79117 825.. 37176 62246
L08: 82183 83710 61963 83710 09964 20923 10741 73790 51336 60996
L09: 28649 71247 19023 01707 58092 50790 16095 71897 40012 71666
L10: 22971 80228 63098 68857 58536 13074 71179 66804 88937 61666
L11: 51300 94618 47869 96754 39435 55242 09847 07439 03261 09259
L12: 09431 89768 42300 71402 21865 05597 59259 09431 89768 42300

# PDF p135 (old sheet 8, pencil folios 273 / 229, 92 groups)
L01: 71902 21865 05597 46480 94259 88042 28459 64255 80771
L02: 30485 01609 89189 86189 74010 74925 57568 42379 45815 69991
L03: 88722 58187 09788 30071 97551 25999 73715 74691 .4039 58176
L04: 73094 50162 29051 97401 02143 09374 61840 49457 50742 46941
L05: 75500 .0304 26622 02978 88401 21151 66374 43215 88112 47170
L06: 47088 37096 44393 75514 25417 46801 80958 40382 17658 19479
L07: 54430 21168 95102 07668 24035 68010 99822 86854 03028 18996
L08: 30986 54081 94587 46482 51786 88231 53867 40021 69807 37421
L09: 83168 69255 .1726 30296 17189 74010 27067 40142 99230 73770
L10: 18390 75218 97860  |  [service note: -- brans sohel sohel -- tchk de msk]
L11: [service note: ar sk sk [signed]]
```

</details>

<details>
<summary>Raw Unedited Russian Decodes (all 13 deduplicated true-parity segments; zero normalization of clerk/Morse slips)</summary>

```text
# Raw unedited decodes (deduplicated true-parity segments; zero normalization of bare-ink slips; [..] = interceptor missing-digit dots)
# Parity-shift / radio-repeat notes:
#   p130 L09g5-g6: 24610 repeated (5d parity shift)
#   p131 L11g3-g4: 5d radio drop ('зат-' parity shift)
#   p132 L05-L06g2: operator pause + 2g repeat (71837 54301); L06g8: 5d radio drop ('-мен-' parity shift)
#   p132 L12g6-g7: 31022 repeated (5d parity shift; trailing '8' + p133 L01g1 '9' = '89=э')
#   p133 L02-L04g2: operator pause + 2g repeat ('59707 02201' -> '59701 02201'); p133 L12g10 '4' + p134 L01g1 '7' = '47=л'
#   p134 L12g4-g10: garble + 3g repeat (09431 89768 42300; trailing '0' + p135 L01g1 '7' = '07=е')
#   p135 L02g3: 89189 garbled duplicate of L02g4 86189 (5d parity shift); L09g5: 5d radio drop ('пол-' parity shift)

p118_L01_L09: тикибудетенашимисполнителчныморганомтехническиоблегчающимнамведениевнешнейполитикивприлегающихстранахнвосуществлнющимнашидярективыточкмксожалениввыповелисвоюеобственнуювнешнююполитикунесчитаясьсцентромипрояв[4.]зинеумениеинежела
p130_L01_L09g4: ниепщоводитьвнешнююполитифу[.5]мзтраточкаодноиздвухдвоеточиелибмтуркечтанестьавтономнмяколониякакавитралияиимеетсвоювнешнююполитикуновтакомслучаеташкентнеговоритзамоскюуатол[.4]иозасебнзапнтаялиботашкентговоритзнв
p130_L09g6_L12: мсквуивщакомслучаевташкентеисполн[.8]тельныйорганнаркоминоделаточканочтобташкентвелполитику
p131_L01_L11g3: замосквунесчитаясьитейииногдаюпротивоположномсмыслеэтоабсурдсрывающийвсюнашювнешнююполитикуточканемогутдвацентравестивесривсеротсийскуювнешнююполикупротиворечадругдругумыусданавливаемротсийскуюполитикувберсииавыейорепитстйуетеважейнуркменскойреспубликойвы
p131_L11g4_L12: рудняетенашумусульмансмююполитикувашейхиви
p132_L01_L04_L06g8: [.5]лкойэкспедициейчыбросаедевкорзинунашиинструкцииотносительноафган[.4]станавочкамыпотомуостановижисьнаоройдочтотурк
p132_L06g8_L12g6: скаяреспубликабылаеговыдумкоймыеекатегорическиотверглиониепользуясеполнотойвластиэтимпренетрегатакжепотомучтоименноонбылвааипосланвхивуноеслитурко
p132_L12g8_p133_L02: миссиявэтомфактичевкиответственна
p133_L04_p134_L12g7: ткмхужедлятуркахдсеииточканамвовиененадочтозвыпосвоемуучитывалипоездкелинвиноваперипетиикоторойваэнеизвестйыэтипзрипетиимыздесьучитываеминамнужночтобнашаменяющаясявзависямостиотэтихперипенийполитикапроводиласьвташкентеточкесливыбудетевыдумыватьсвоюполитикуотносителььоанглиивысорвейен[2.]ычдочк[.4]делтидетнеозаменетуркомиссиималоавторитетнойкмллегиейаозаменевашейпараллмльнойюнешнейполптху[.1]едбфзв[..]серосвийскюййскойточкаеслибройдотылумнееновелпожитикупротимдположнщюнашейегоумприносиллишьвредточкавашквторитетнеамаляеттв
p134_join_p135_L01: еумаляетсяоттогочтовнеш
p135_L02g1_g2: няяпо
p135_L02g4_L09g5: литикаведетсянамиитониктонеудивитсаам[1.]ивнешняяполитикароссиищедетсяеец[.0]нтромточкааппаранзылегкосоорудитьеслионийамнулнынапэимервицекорольиндиипользуетсявелочайшимпрестижемв[5.]ешнюю
p135_L09g5_L10: итикуфактическиведитл
```

</details>

### Archival Provenance & Reproducible Files (MIT License)
- **Source PDF:** CAW-WBH `I.301.8.657`, part 2 (`I_301_8_657_2.pdf`, `139,549,335` bytes, SHA-256 `0d23783a3fc85e7a3e902b7b82c40a8eea12529db688cfd1dbc29cb793e0e833`), PDF pp. 118 and 130–135 (`https://web.archive.org/web/20200705120104id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_2.pdf`). Zero raw scans redistributed.
- **Reproducible companion packet:** Includes standalone verifier `verify_cat12166.py` (read-only, stdlib-only, embeds the exact 750-group transcription above and runs the `10,000`-trial out-of-sample permutation tests), `key.tsv` (verbatim above), `cat12166_verified.json`, `REPORT_cat12166.md`, and scoped MIT `LICENSE`.

### Attribution & License
- AI assistance credit: **Google Gemini (via Google Antigravity)**.
- **License:** MIT License — Copyright (c) 2026. Free to use, modify, and distribute with attribution.
