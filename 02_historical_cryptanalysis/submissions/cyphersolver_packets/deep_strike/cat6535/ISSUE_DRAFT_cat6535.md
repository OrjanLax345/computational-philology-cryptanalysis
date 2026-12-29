# `Catalogue #6535` (Soviet SWET Radiogram Nr 406, 20 May 1921): Zero-Free-Parameter Replay on Frozen `targets/swet1921/key.tsv` & Order `073a`

Solution packet for **Catalogue `#6535`** (*Soviet cipher radiogram no. 406, Berlin to Moscow, 20 May 1921*, Yuri Lutovinov relaying for Boris Stomonyakov to Georgy Chicherin, `CAW-WBH, NDWP Division II, I.301.8.660 part 5, PDF pp. 4-5`, Torun file `3501`, relay `275`).

- **Status:** **Decoded (read in part — continuous Russian with local wireless reception noise).** Raw unedited mechanical output is kept strictly separate from the cleaned Russian reading and English translation below.
- **Method & Prior Work Credited:** Zero-free-parameter replay using the frozen 96-cell Russian substitution table `targets/swet1921/key.tsv` (SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) and `targets/swet1921/decimal.txt` (SHA-256 `b52254cb0447f19233f049bc83ffc84275ba79b9aaed012b03eee4dad61fd434`) recovered by **Craig Vander Galien** (PR `#2420`), together with the 20-column Order **`073a`** (`0 10 4 6 14 2 12 9 8 3 13 15 1 11 16 5 17 18 19 7`) inherited unchanged from `targets/kametsky1921no506/key.json` (SHA-256 `0f387841c8337061870c7ab1059dde1ed7ec596f420b56bf53ed7075a759385d`, PR `#3146`, contributor **`agp1p7`**, matching **David Oranchak**'s 21 Dec 2026 order in `#3005`; absent from `targets/swet1921/pool.tsv`, `pool_added.tsv`, and `targets/swet1921_latin/orders.tsv`, which has no `073` row). `#6535` is an independent second Russian witness confirming Order `073a`. Archival pointer credited to CAW-WBH Warsaw and Daniel Bourdeau.
- **Archival & 6x Bare-Ink Audit Highlights:**
  - Printed form: `Radjotelegram.`, red stamp `Stala Stacja Radiotelegraficzna Torun.`, `z poz do msp`, blue pencil `3501`, sheets `No IV b` (p. 4, folio `563`) and `No V b.` (p. 5, folio `564`), `Dopiski sluzbowe: Ciag dalszy.`.
  - Clear heading (p. 4): `nr. 275 berlin w 97 21- / tschitscherin moskau funkspruch numer 406 mo 20 mai 1921 swet-`. Closing (p. 5): `30000 - lutowinow ar.`.
  - Catalogue OCR corrections verified on native scans: opener `raw[0]` is **`80626`** (not `90626`), first body group `raw[1]` is **`94104`** (not `04104`).
  - `86` raw groups (`82` body groups; counters `00025`, `00050`, and `0075` [two leading zeros]), `5` physically short/dotted groups preserved verbatim (`275.0`, `2.280`, `475`, `7549` [with clerk superscript `?`], `1899` -> `6` masked `?` slots), `terminal_zero_fill = 4` (`30000`) -> **`386` payload digits (`193` pairs)**.
  - Indicators: early `1911210507` -> `a = 072` (1-dot Morse `2<->3` slip), `c = 387` (1-dot Morse `7<->6` slip); late `4090692963` -> **`e = 386` (exact)**, **`b = 073` (exact)**.
- **Verified Mechanical & Statistical Metrics:**
  - **Strict unmodified whole words:** **`32 / 47` (`68.1%`)** (counting all `5` missing-digit words, `9` bare-ink Morse-slip words, and `1` multi-pair garble word against exact; zero silent repairs).
  - **Exact intact pairs / chars:** **`174 / 187` (`93.0%`)** intact pairs (`174 / 193 = 90.2%` overall; `6` missing-digit pairs, `13` bare-ink Morse-slip pairs); **`246 / 266` (`92.5%`)** intact chars.
  - **5,000-trial disjoint Russian 3-gram controls (`124` upstream `swet1921` docs, `52334` chars):**
    - `order-perm`: `real = -9.0045` vs `null = -10.2430 +/- 0.1949`, **`z = +6.36`**, **`0 / 5,000` exceedances**.
    - `sub-perm`: `real = -9.0045` vs `null = -10.1176 +/- 0.3465`, **`z = +3.21`**, **`0 / 5,000` exceedances**.
    - `stream-perm`: `real = -9.0045` vs `null = -10.2431 +/- 0.1957`, **`z = +6.33`**, **`0 / 5,000` exceedances**.
- **Attribution & License:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — scoped MIT License (CAW-WBH archive scans and upstream `swet1921`/`kametsky1921no506` files excluded).

---

## Readings (Raw Unedited Output Strictly Separated from Cleaned Russian & Translation)

### 1. Raw Unedited Mechanical Output (Zero Repairs, 47 Words)

```text
просит пр[0?]нять на службу внешкарг берлин инженер гинис лев петрович оспвеявляя что сел заведующим тор[?5]тделом совнаипиза в баку и что его хорошв знает бывшии птьдседатель совнар[8?]за баку соловьев. в[4?]ду большви нуждсе в персонаш прошу проверить и срочно сообщи[?9] могу ли взять гиниса инженером во внешторг берлин ствмоня[3?]в
```

### 2. Cleaned Russian Reading (Restorations in Square Brackets)

> Просит пр[и]нять на службу Внеш[то]рг Берлин инженер Гинис Лев Петрович, [..за]являя, что [бы]л заведующим тор[го]тделом Совна[рхо]за в Баку и что его хорош[о] знает бывшии п[ре]дседатель Совнар[хо]за Баку Соловьев. В[ви]ду больш[о]и нужд[ы] в персона[ле] прошу проверить и срочно сообщи[ть], могу ли взять Гиниса инженером во Внешторг Берлин. Ст[о]моня[ко]в

### 3. English Translation

> Engineer Lev Petrovich Ginis requests to be hired into the service of Vneshtorg Berlin, [stating] that he was head of the trade department of the Sovnarkhoz [Council of National Economy] in Baku and that the former chairman of the Baku Sovnarkhoz, Solovyov, knows him well. In view of the acute shortage of personnel, I ask you to vet him and urgently advise whether I may hire Ginis as an engineer for Vneshtorg Berlin. Stomonyakov.

---

<details>
<summary>Inline <code>transcription.txt</code> (byte-identical, 86 raw groups, 6x bare-ink verified)</summary>

```text
# Catalogue #6535 - Soviet SWET radiogram Nr 406, 20 May 1921 (Berlin -> Moscow)
# Archive: CAW-WBH, NDWP Division II, I.301.8.660 part 5, PDF pp. 4-5 (folios 563-564), Torun file 3501, sheets IV b / V b
# Stamp (pp. 4-5): Stala Stacja Radiotelegraficzna Torun | z poz do msp | Dopiski sluzbowe: Ciag dalszy.
# Clear heading (p. 4): nr. 275 berlin w 97 21- / tschitscherin moskau funkspruch numer 406 mo 20 mai 1921 swet-
# Bare-ink notes: 80626 (not catalogue OCR 90626), 94104 (not catalogue OCR 04104); short/dotted groups kept verbatim (275.0, 2.280, 475, 7549 [superscript ?], 1899); counter 0075 inked with two leading zeros.
80626 94104 09904 93101 99173 13208 07124
89014 39504 43006 52725 04028 90443
62492 43441 10190 07594 47733 13023
31016 64929 275.0 34314 09924 98731
00025 81993 43043 74977 75840 40044
83344 66569 18843 63244 97969 2.280 47709
18298 25127 48782 11712 475 72071 7549
71811 57535 74710 97160 34991 57383 00050
51217 20611 14812 32313 72647 83307 13892
38733 87211 87419 05075 67387 77107 10873
57537 24582 64157 57131 78475 90486 30496
47314 19298 37281 1899 0075 38259 73413
23739 55772 08158 40906 92963 30000
# Clear closing (p. 5): - lutowinow ar.
```

</details>

<details>
<summary>Inline <code>orders_used.tsv</code> (byte-identical, Order 073a, w=20)</summary>

```tsv
order_code	width	wire_block_to_grid_col_zero_based	upstream_table	upstream_sha256	upstream_attribution
073a	20	0 10 4 6 14 2 12 9 8 3 13 15 1 11 16 5 17 18 19 7	targets/kametsky1921no506/key.json	0f387841c8337061870c7ab1059dde1ed7ec596f420b56bf53ed7075a759385d	agp1p7 (PR #3146; matching David Oranchak 21 Dec 2026 #3005); Russian sub table targets/swet1921/key.tsv by Craig Vander Galien (PR #2420)
```

</details>

<details>
<summary>Inline <code>decode_positions.tsv</code> (byte-identical, 193 pairs / 386 payload digits)</summary>

```tsv
pair_idx	grid_pos	digits	decoded	d1_src	d2_src	status
0	0	93	п	L01G2:r01[0]	L08G6:r50[2]	ok
1	2	38	ро	L04G4:r22[2]	L07G1:r38[4]	ok
2	4	56	си	L02G4:r10[4]	L10G5:r63[0]	ok
3	6	14	т	L03G2:r14[4]	L12G7:r79[2]	ok
4	8	93	п	L06G5:r35[0]	L06G1:r31[1]	ok
5	10	03	р	L01G7:r06[0]	L09G4:r55[2]	ok
6	12	0?	[0?]	L05G3:r27[2]	L07G5:r42[4]	missing_digit(r42[4])
7	14	23	н	L03G6:r18[3]	L08G2:r46[3]	ok
8	16	82	я	L10G1:r59[1]	L11G2:r67[0]	ok
9	18	59	ть	L11G5:r70[4]	L12G2:r74[3]	ok
10	20	48	на	L01G2:r01[1]	L08G6:r50[3]	ok
11	22	12	с	L04G4:r22[3]	L07G2:r39[0]	ok
12	24	07	л	L02G5:r11[0]	L10G5:r63[1]	ok
13	26	11	у	L03G3:r15[0]	L12G7:r79[3]	ok
14	28	73	ж	L06G5:r35[1]	L06G1:r31[2]	ok
15	30	71	бу	L01G7:r06[1]	L09G4:r55[3]	ok
16	32	47	в	L05G3:r27[3]	L07G6:r43[0]	ok
17	34	35	не	L03G6:r18[4]	L08G2:r46[4]	ok
18	36	74	ш	L10G1:r59[2]	L11G2:r67[1]	ok
19	38	98	ка	L11G6:r71[0]	L12G2:r74[4]	morse_slip(98->97:ка/то)
20	40	03	р	L01G2:r01[3]	L08G6:r50[4]	ok
21	42	45	г	L04G4:r22[4]	L07G2:r39[1]	ok
22	44	43	бе	L02G5:r11[1]	L10G5:r63[2]	ok
23	46	03	р	L03G3:r15[1]	L12G7:r79[4]	ok
24	48	94	ли	L06G5:r35[2]	L06G1:r31[3]	ok
25	50	23	н	L01G7:r06[3]	L09G4:r55[4]	ok
26	52	32	ин	L05G3:r27[4]	L07G6:r43[1]	ok
27	54	37	же	L04G1:r19[0]	L08G3:r47[0]	ok
28	56	35	не	L10G1:r59[3]	L11G2:r67[2]	ok
29	58	03	р	L11G6:r71[1]	L12G3:r75[0]	ok
30	60	45	г	L01G2:r01[4]	L09G1:r52[0]	ok
31	62	01	и	L04G5:r23[0]	L07G2:r39[2]	ok
32	64	08	ни	L02G5:r11[2]	L10G5:r63[3]	ok
33	66	12	с	L03G3:r15[2]	L13G1:r80[0]	ok
34	68	64	ле	L06G5:r35[3]	L06G1:r31[4]	ok
35	70	47	в	L01G7:r06[4]	L09G5:r56[0]	ok
36	72	70	пе	L05G4:r28[0]	L07G6:r43[2]	ok
37	74	14	т	L04G1:r19[1]	L08G3:r47[1]	ok
38	76	38	ро	L10G1:r59[4]	L11G2:r67[3]	ok
39	78	47	в	L11G6:r71[2]	L12G3:r75[1]	ok
40	80	01	и	L01G3:r02[0]	L09G1:r52[1]	ok
41	82	92	ч	L04G5:r23[1]	L07G2:r39[3]	ok
42	84	27	ос	L02G5:r11[3]	L10G5:r63[4]	morse_garble(оспве)
43	86	93	п	L03G3:r15[3]	L13G1:r80[1]	morse_garble(оспве)
44	88	96	ве	L06G5:r35[4]	L06G2:r32[0]	morse_garble(оспве)
45	90	82	я	L02G1:r07[0]	L09G5:r56[1]	ok
46	92	47	в	L05G4:r28[1]	L07G6:r43[3]	ok
47	94	07	л	L04G1:r19[2]	L08G3:r47[2]	ok
48	96	82	я	L10G2:r60[0]	L11G2:r67[4]	ok
49	98	82	я	L11G6:r71[3]	L12G3:r75[2]	ok
50	100	92	ч	L01G3:r02[1]	L09G1:r52[2]	ok
51	102	97	то	L04G5:r23[2]	L07G2:r39[4]	ok
52	104	87	се	L02G5:r11[4]	L10G6:r64[0]	morse_slip(87->88:се/бы)
53	106	07	л	L03G3:r15[4]	L13G1:r80[2]	ok
54	108	26	за	L06G6:r36[0]	L06G2:r32[1]	ok
55	110	96	ве	L02G1:r07[1]	L09G5:r56[2]	ok
56	112	91	д	L05G4:r28[2]	L07G6:r43[4]	ok
57	114	11	у	L04G1:r19[3]	L08G3:r47[3]	ok
58	116	76	ю	L10G2:r60[1]	L11G3:r68[0]	ok
59	118	68	щ	L11G6:r71[4]	L12G3:r75[3]	ok
60	120	01	и	L01G3:r02[3]	L09G1:r52[3]	ok
61	122	24	м	L04G5:r23[3]	L07G3:r40[0]	ok
62	124	97	то	L02G6:r12[0]	L10G6:r64[1]	ok
63	126	03	р	L03G4:r16[0]	L13G1:r80[3]	ok
64	128	?5	[?5]	L06G6:r36[1]	L06G2:r32[2]	missing_digit(r36[1])
65	130	14	т	L02G1:r07[3]	L09G5:r56[3]	ok
66	132	77	де	L05G4:r28[3]	L07G7:r44[0]	ok
67	134	60	ло	L04G1:r19[4]	L08G3:r47[4]	ok
68	136	24	м	L10G2:r60[2]	L11G3:r68[1]	ok
69	138	31	со	L11G7:r72[0]	L12G3:r75[4]	ok
70	140	47	в	L01G3:r02[4]	L09G1:r52[4]	ok
71	142	48	на	L04G5:r23[4]	L07G3:r40[1]	ok
72	144	01	и	L02G6:r12[1]	L10G6:r64[2]	morse_slip(01->03:и/р)
73	146	79	пи	L03G4:r16[1]	L13G1:r80[4]	morse_slip(79->89:пи/хо)
74	148	26	за	L06G6:r36[2]	L06G2:r32[3]	ok
75	150	47	в	L02G1:r07[4]	L09G5:r56[4]	ok
76	152	75	ба	L05G4:r28[4]	L07G7:r44[1]	ok
77	154	69	к	L04G2:r20[0]	L08G4:r48[0]	ok
78	156	11	у	L10G2:r60[3]	L11G3:r68[2]	ok
79	158	01	и	L11G7:r72[1]	L12G4:r76[0]	ok
80	160	92	ч	L01G4:r03[0]	L09G2:r53[0]	ok
81	162	97	то	L04G6:r24[0]	L07G3:r40[2]	ok
82	164	40	е	L02G6:r12[2]	L10G6:r64[3]	ok
83	166	55	го	L03G4:r16[2]	L13G2:r81[0]	ok
84	168	89	хо	L06G6:r36[3]	L06G2:r32[4]	ok
85	170	38	ро	L02G2:r08[0]	L09G6:r57[0]	ok
86	172	74	ш	L05G5:r29[0]	L07G7:r44[2]	ok
87	174	47	в	L04G2:r20[1]	L08G4:r48[1]	morse_slip(47->46:в/о)
88	176	15	з	L10G2:r60[4]	L11G3:r68[3]	ok
89	178	48	на	L11G7:r72[2]	L12G4:r76[1]	ok
90	180	30	ет	L01G4:r03[1]	L09G2:r53[1]	ok
91	182	88	бы	L04G6:r24[1]	L07G3:r40[3]	ok
92	184	47	в	L02G6:r12[3]	L10G6:r64[4]	ok
93	186	95	ши	L03G4:r16[3]	L13G2:r81[1]	ok
94	188	01	и	L06G6:r36[4]	L06G3:r33[0]	ok
95	190	93	п	L02G2:r08[1]	L09G6:r57[1]	ok
96	192	59	ть	L05G5:r29[1]	L07G7:r44[3]	morse_slip(59->50:ть/ре)
97	194	91	д	L04G2:r20[2]	L08G4:r48[2]	ok
98	196	87	се	L10G3:r61[0]	L11G3:r68[4]	ok
99	198	99	да	L11G7:r72[3]	L12G4:r76[2]	ok
100	200	06	те	L01G4:r03[3]	L09G2:r53[2]	ok
101	202	72	ль	L04G6:r24[2]	L07G3:r40[4]	ok
102	204	31	со	L02G6:r12[4]	L10G7:r65[0]	ok
103	206	47	в	L03G4:r16[4]	L13G2:r81[2]	ok
104	208	48	на	L06G7:r37[0]	L06G3:r33[1]	ok
105	210	03	р	L02G2:r08[3]	L09G6:r57[2]	ok
106	212	8?	[8?]	L05G5:r29[2]	L07G7:r44[4]	missing_digit(r44[4])
107	214	26	за	L04G2:r20[3]	L08G4:r48[3]	ok
108	216	75	ба	L10G3:r61[1]	L11G4:r69[0]	ok
109	218	69	к	L11G7:r72[4]	L12G4:r76[3]	ok
110	220	11	у	L01G4:r03[4]	L09G2:r53[3]	ok
111	222	31	со	L04G6:r24[3]	L07G4:r41[0]	ok
112	224	60	ло	L03G1:r13[0]	L10G7:r65[1]	ok
113	226	47	в	L03G5:r17[0]	L13G2:r81[3]	ok
114	228	78	ь	L06G7:r37[1]	L06G3:r33[2]	ok
115	230	40	е	L02G2:r08[4]	L09G6:r57[3]	ok
116	232	47	в	L05G5:r29[3]	L08G1:r45[0]	ok
117	234	90	.	L04G2:r20[4]	L08G4:r48[4]	ok
118	236	47	в	L10G3:r61[2]	L11G4:r69[1]	ok
119	238	4?	[4?]	L12G1:r73[0]	L12G4:r76[4]	missing_digit(r76[4])
120	240	91	д	L01G5:r04[0]	L09G2:r53[4]	ok
121	242	11	у	L04G6:r24[4]	L07G4:r41[1]	ok
122	244	28	бо	L03G1:r13[1]	L10G7:r65[2]	ok
123	246	72	ль	L03G5:r17[1]	L13G2:r81[4]	ok
124	248	74	ш	L06G7:r37[2]	L06G3:r33[3]	ok
125	250	47	в	L02G3:r09[0]	L09G6:r57[4]	morse_slip(47->46:в/о)
126	252	01	и	L05G5:r29[4]	L08G1:r45[1]	ok
127	254	23	н	L04G3:r21[0]	L08G5:r49[0]	ok
128	256	11	у	L10G3:r61[3]	L11G4:r69[2]	ok
129	258	73	ж	L12G1:r73[1]	L12G6:r78[0]	ok
130	260	91	д	L01G5:r04[1]	L09G3:r54[0]	ok
131	262	87	се	L05G2:r26[0]	L07G4:r41[2]	morse_slip(87->86:се/ы)
132	264	47	в	L03G1:r13[2]	L10G7:r65[3]	ok
133	266	70	пе	L03G5:r17[2]	L13G3:r82[0]	ok
134	268	03	р	L06G7:r37[3]	L06G3:r33[4]	ok
135	270	31	со	L02G3:r09[1]	L09G7:r58[0]	ok
136	272	48	на	L05G6:r30[0]	L08G1:r45[2]	ok
137	274	74	ш	L04G3:r21[1]	L08G5:r49[1]	morse_slip(74->64:ш/ле)
138	276	93	п	L10G3:r61[4]	L11G4:r69[3]	ok
139	278	38	ро	L12G1:r73[2]	L12G6:r78[1]	ok
140	280	74	ш	L01G5:r04[3]	L09G3:r54[1]	ok
141	282	11	у	L05G2:r26[1]	L07G4:r41[3]	ok
142	284	93	п	L03G1:r13[3]	L10G7:r65[4]	ok
143	286	38	ро	L03G5:r17[3]	L13G3:r82[1]	ok
144	288	96	ве	L06G7:r37[4]	L06G4:r34[0]	ok
145	290	03	р	L02G3:r09[3]	L09G7:r58[1]	ok
146	292	01	и	L05G6:r30[1]	L08G1:r45[3]	ok
147	294	59	ть	L04G3:r21[2]	L08G5:r49[2]	ok
148	296	01	и	L10G4:r62[0]	L11G4:r69[4]	ok
149	298	12	с	L12G1:r73[3]	L12G6:r78[2]	ok
150	300	38	ро	L01G5:r04[4]	L09G3:r54[2]	ok
151	302	92	ч	L05G2:r26[2]	L07G4:r41[4]	ok
152	304	25	но	L03G1:r13[4]	L11G1:r66[0]	ok
153	306	31	со	L03G5:r17[4]	L13G3:r82[2]	ok
154	308	13	об	L07G1:r38[0]	L06G4:r34[1]	ok
155	310	68	щ	L02G3:r09[4]	L09G7:r58[2]	ok
156	312	01	и	L05G6:r30[2]	L08G1:r45[4]	ok
157	314	?9	[?9]	L04G3:r21[3]	L08G5:r49[3]	missing_digit(r21[3])
158	316	57	мо	L10G4:r62[1]	L11G5:r70[0]	ok
159	318	45	г	L12G1:r73[4]	L12G6:r78[3]	ok
160	320	11	у	L01G6:r05[0]	L09G3:r54[3]	ok
161	322	94	ли	L05G2:r26[3]	L07G5:r42[0]	ok
162	324	47	в	L03G2:r14[0]	L11G1:r66[1]	ok
163	326	15	з	L03G6:r18[0]	L13G3:r82[3]	ok
164	328	82	я	L07G1:r38[1]	L06G4:r34[2]	ok
165	330	59	ть	L02G4:r10[0]	L09G7:r58[3]	ok
166	332	45	г	L05G6:r30[3]	L08G2:r46[0]	ok
167	334	01	и	L04G3:r21[4]	L08G5:r49[4]	ok
168	336	08	ни	L10G4:r62[2]	L11G5:r70[1]	ok
169	338	19	са	L12G2:r74[0]	L12G6:r78[4]	ok
170	340	32	ин	L01G6:r05[1]	L09G3:r54[4]	ok
171	342	37	же	L05G2:r26[4]	L07G5:r42[1]	ok
172	344	35	не	L03G2:r14[1]	L11G1:r66[2]	ok
173	346	38	ро	L03G6:r18[1]	L13G3:r82[4]	ok
174	348	24	м	L07G1:r38[2]	L06G4:r34[3]	ok
175	350	22	во	L02G4:r10[1]	L09G7:r58[4]	ok
176	352	47	в	L05G6:r30[4]	L08G2:r46[1]	ok
177	354	35	не	L04G4:r22[0]	L08G6:r50[0]	ok
178	356	74	ш	L10G4:r62[3]	L11G5:r70[2]	ok
179	358	97	то	L12G2:r74[1]	L12G7:r79[0]	ok
180	360	03	р	L01G6:r05[3]	L09G4:r55[0]	ok
181	362	45	г	L05G3:r27[0]	L07G5:r42[2]	ok
182	364	43	бе	L03G2:r14[2]	L11G1:r66[3]	ok
183	366	03	р	L03G6:r18[2]	L13G6:r85[0]	ok
184	368	94	ли	L07G1:r38[3]	L06G4:r34[4]	ok
185	370	23	н	L02G4:r10[3]	L10G1:r59[0]	ok
186	372	85	ст	L06G1:r31[0]	L08G2:r46[2]	ok
187	374	47	в	L04G4:r22[1]	L08G6:r50[1]	morse_slip(47->46:в/о)
188	376	57	мо	L10G4:r62[4]	L11G5:r70[3]	ok
189	378	23	н	L12G2:r74[2]	L12G7:r79[1]	ok
190	380	82	я	L01G6:r05[4]	L09G4:r55[1]	ok
191	382	3?	[3?]	L05G3:r27[1]	L07G5:r42[3]	missing_digit(r42[3])
192	384	47	в	L03G2:r14[3]	L11G1:r66[4]	ok
```

</details>
