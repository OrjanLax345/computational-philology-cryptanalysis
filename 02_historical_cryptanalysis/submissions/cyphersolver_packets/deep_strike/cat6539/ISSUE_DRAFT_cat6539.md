# `Catalogue #6539` (Soviet SWET Radiogram Nr 370, 13 May 1921): Cross-Alphabet Replay on Frozen `targets/swet1921/key.tsv` & `targets/swet1921_latin/orders.tsv` Order `015`

Solution packet for **Catalogue `#6539`** (*Soviet cipher radiogram no. 370, Berlin to Moscow, 13 May 1921*, Yuri Lutovinov to Georgy Chicherin, `CAW-WBH, NDWP Division II, I.301.8.660 part 5, PDF pp. 12-13`, Torun file `3444`, relay `195`) — the direct prequel to `targets/lutovinov1921no371/` (`#6541`).

- **Status:** **Decoded (read in part — continuous Russian with 3 omitted Block-3 groups, 1 missing digit, local Morse slips, copyist dittography on `raw[169]`, and a single-digit Berlin encipherer phase slip at grid index `802`).** Raw unedited mechanical output is kept strictly separate from the cleaned Russian reading and English translation below.
- **Method & Prior Work Credited:** Zero-free-parameter cross-alphabet replay using the frozen 96-cell Russian substitution table `targets/swet1921/key.tsv` (SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) and `targets/swet1921/decimal.txt` (SHA-256 `b52254cb0447f19233f049bc83ffc84275ba79b9aaed012b03eee4dad61fd434`) recovered by **Craig Vander Galien** (PR `#2420`), combined unchanged with the 23-column Order **`015`** (`4 20 22 13 16 18 10 8 15 12 14 17 11 21 9 2 7 19 5 1 6 0 3`) from **`targets/swet1921_latin/orders.tsv`** (SHA-256 `fe3e5bbd43626a9aedb0177c76e56c355ce4fe02315d41f464f6bcd57b5ccbc6`, committed 28 Dec 2026 by **Craig Vander Galien** in `6334f93f98` from German/Latin dispatch No. 742, `#11239`). `#6539` is the first Russian-table witness in the repository confirming Order `015`. Direct sequel `targets/lutovinov1921no371/` (`#6541`) credited to `agp1p7` (PR `#3095`); archival pointer credited to CAW-WBH Warsaw and Daniel Bourdeau.
- **Archival & 6x Bare-Ink Audit Highlights:**
  - Printed form: `Radjotelegram.`, red stamp `Dowodztwo stalej stacji radiotelegraficznej Torun.`, `z poz do msp`, blue pencil `3444` with circled sheet markers `(1)` (p. 12, folio `571`) and `(2)` (p. 13, folio `572`). Reception: `16. V. 1921 09 godz. 14 min. przez Wybiera st. szer.`, copied by `przep. Zymanski kapr.`.
  - Clear heading (p. 12): `nr 195 berlin w 214/213 - Tschitscherin moskau - / funkspruch nummer 1370 [clerk slip for 370] vom 13 mai 1921 swet,`. Closing (p. 13): `00000 - lutowinow ar.`.
  - Bare-ink audit corrections verified at 6x zoom: `raw[2]=12773` (not catalogue OCR `12273`), `raw[13]=87996`, `raw[40]=42090`, `raw[49]=29072`, `raw[172]=35146` (each restoring an exact Russian word). `raw[6]=40111` exhibits a `9`/`1` overstrike at indicator slot 2 (outside payload); `raw[114]=1992.` carries an explicit ink dot; `raw[168..169]=14322 14328` preserves copyist dittography of `1432` verbatim.
  - **Framing & Block-3 alignment:** `190` raw groups (`182` received body groups across 7 counters; Block 0 is complete with opener `24068` + 24 body groups = 25). Only Block 3 (`00075..00100`, 22 received groups) omits `3` groups: exhaustive `C(25,3)=2,300` search places `2` before `raw[90]=44930` (`body_base` 86) and `1` after `raw[90]` (before `raw[91]=27144`), aligning `44930` to `4/5` exact plaintext digits in column `17`.
  - **Dual indicators & odd payload length `901`:** Early `2748512371` (`a=015`, `c=901`) and late `4778178635` (`e=901`, `b=015`) doubly agree on `015` and `901` (`185*5 - 20 - 4 = 901`, retaining the first `0` of `00000` for final `90=.`). The odd length is mechanically explained by a single stray digit `'4'` inserted by the Berlin encipherer at grid index **`802`** (`raw[17][3]` in `71449`, inside `проти[в]`): indices `0..801` (`401` pairs) decode on even boundaries and indices `803..900` (`49` pairs) decode on odd boundaries to closing `прслед.`.
- **Verified Mechanical & Statistical Metrics:**
  - **Strict unmodified whole words:** **`65 / 103` (`63.1%`)** overall (`62 / 93 = 66.7%` in Part 1 before index `802`), counting all missing-group, missing-digit, Morse-slip, copyist-dittography, clipping, and phase-slip words against exact.
  - **Exact intact pairs / chars:** **`406 / 434` (`93.5%`)** intact pairs (`406 / 450 = 90.2%` overall; `16` missing-digit pairs + `1` stray digit at `802`); **`580 / 625` (`92.8%`)** intact Cyrillic chars.
  - **5,000-trial disjoint Russian 3-gram controls (`124` upstream `swet1921` docs, `52334` chars):**
    - Unadjusted (`0..900`): `order-perm` **`z = +12.49`** (`0 / 5,000`), `sub-perm` **`z = +6.23`** (`0 / 5,000`), `stream-perm` **`z = +12.54`** (`0 / 5,000`).
    - Phase-aware (skipping stray digit `802`): `order-perm` **`z = +13.67`** (`0 / 5,000`), `sub-perm` **`z = +6.27`** (`0 / 5,000`), `stream-perm` **`z = +13.73`** (`0 / 5,000`).
- **Attribution & License:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — scoped MIT License (CAW-WBH archive scans and upstream `swet1921`/`swet1921_latin` files excluded).

---

## Readings (Raw Unedited Output Strictly Separated from Cleaned Russian & Translation)

### 1. Raw Unedited Mechanical Output (Zero Repairs, 103 Words)

```text
прод нр три [7?]есть девять. отношение англии определенно отрицательноед варшавскии щгл нсол максмилеп заявил тов минодел пильцу[6?] "наше правми осуж[?9]ет азиат[1?]кие ф[4?]рмы польскои политики [?1] сожалеет что имен[2?] такои нации суждено было вновь воити в семью свободных и нерависимых народовми наше прав. полагает одвико что в польше наидутся болеша благоразумные факторы которые полмут вооремя всю отвратительность примегония такои аз?атскои дипломатил в центре европы". лондонское прав енергично воздеиствет на францию с целью слолонить ее к отказу от поддершки притязании польши. также и вся [?3]чти моглииская п[5?]сса осуждает вовоста[?8]е и считасо его на[9?]равленным не иятолько [?3]роти[STRAY:4]в герконии с[?6]лько псотив музнт[8?] и подрывающеи ма[?7]торитела верхльми[1?] прслед.
```

### 2. Cleaned Russian Reading (Restorations in Square Brackets)

> Прод нр три [ш]есть девять. Отношение Англии определенно отрицательное[.] Варшавскии [ан]гл[иискии] [по]сол Макс Миле[р] заявил тов[арищу] мин[истра] ино[странных] дел Пильцу[: ] "Наше прав[ительство] осуж[да]ет азиат[с]кие ф[о]рмы польскои политики [и] сожалеет, что имен[но] такои нации суждено было вновь воити в семью свободных и не[з]ависимых народов[.] Наше прав[ительство] полагает од[на]ко, что в Польше наидутся боле[е] благоразумные факторы, которые по[и]мут во[в]ремя всю отвратительность приме[не]ния такои аз[и]атскои дипломати[и] в центре Европы". Лондонское прав[ительство] енергично воздеиств[у]ет на Францию с целью с[к]лонить ее к отказу от поддер[ж]ки притязании Польши. Также и вся [по]чти [ан]глииская п[ре]сса осуждает во[с]ста[ни]е и счита[ет] его на[п]равленным не [с]только [п]ротив Гер[ма]нии, с[ко]лько п[р]отив [Ан]тант[ы] и подрывающеи [ее] а[в]торите[т] [Верх... ком.?]. Пр[од] след.

### 3. English Translation

> Continuation of No. 369. Britain's attitude is decidedly negative. The British Minister in Warsaw, [William] Max Muller, declared to Deputy Foreign Minister [Erazm] Piltz: "Our government condemns the Asiatic methods of Polish policy and regrets that it has fallen to such a nation to re-enter the family of free and independent peoples. Our government believes, however, that more prudent elements will be found in Poland who will realize in time the full repulsiveness of employing such Asiatic diplomacy in the center of Europe." The London government is vigorously pressuring France in order to persuade it to abandon its support for Poland's claims. Almost the entire British press likewise condemns the uprising and regards it as directed not so much against Germany as against the Entente, and undermining the authority of [the Supreme Council / Inter-Allied Commission, damaged in tail]. Continuation follows.

---

<details>
<summary>Inline <code>transcription.txt</code> (byte-identical, 190 raw groups, 6x bare-ink verified)</summary>

```text
# Catalogue #6539 - Soviet SWET radiogram Nr 370, 13 May 1921 (Berlin -> Moscow)
# Archive: CAW-WBH, NDWP Division II, I.301.8.660 part 5, PDF pp. 12-13 (folios 571-572), Torun file 3444, sheets (1)-(2)
# Stamp (pp. 12-13): Dowodztwo stalej stacji radiotelegraficznej Torun. | z poz do msp | odebrano dnia 16. V. 1921 09 godz. 14 min. przez Wybiera st. szer. | przep. Zymanski kapr.
# Clear heading (p. 12): nr 195 berlin w 214/213 - Tschitscherin moskau - / funkspruch nummer 1370 [clerk slip for 370] vom 13 mai 1921 swet,
# Bare-ink notes: 12773 (not catalogue OCR 12273); L01G7 40111 has 9/1 overstrike at digit 2 (early indicator only, outside payload); L17G3 1992. has explicit ink dot for missing 5th digit; L24G4-G5 14322 14328 preserved verbatim (copyist dittography of 1432); 3 groups omitted in Block 3 between 00075 and 00100.
24068 97291 12773 52431 42840 34557 40111
65232 11361 35730 77168 82807 40513 87996
14879 52317 10845 71449 10270 63577 13300
76120 24200 06412 99141 00025 93733 04320
25811 02079 00481 65231 42230 10455 96281
17460 29634 02785 71959 48167 42090 39246
37193 40213 78901 65264 91102 71589 57072
29072 33031 00050 09663 70830 20243 47020
29421 10364 21570 32209 41047 71191 21377
49428 03355 26208 20905 09177 47417 48377
38911 62503 46215 73318 13607 90652 46274
00075 41129 20458 67500 12209 80368 31450
05750 21159 23414 60630 26903 52871 44930
27144 11785 50301 14372 10482 37046 37822
20911 10730 00100 53466 15396 63079 24211
42545 07485 27668 53940 61309 86026 00712
24301 63960 1992. 37120 98417 29811 90466
21825 78217 37434 92002 68220 74853 61179
00125 04093 64912 49579 35150 67440 20898
12391 60623 48118 79242 61100 03519 43335 84403
12348 13937 64479 21696 93118 42227 11300 72833
41675 24000 75191 00150 03536 60377 01604 57147
12472 03601 44454 60093 02526 11220 18006 16917
83371 62153 02346 14322 14328 39866 43241 35146
56944 07357 87816 39572 04186 00175 98450 71591
14252 99764 06142 03778 05096 40489 47781 78635 00000
# Clear closing (p. 13): 00000 - lutowinow ar.
```

</details>

<details>
<summary>Inline <code>orders_used.tsv</code> (byte-identical, Order 015, w=23)</summary>

```tsv
order_code	width	wire_block_to_grid_col_zero_based	upstream_table	upstream_sha256	upstream_attribution
015	23	4 20 22 13 16 18 10 8 15 12 14 17 11 21 9 2 7 19 5 1 6 0 3	targets/swet1921_latin/orders.tsv	fe3e5bbd43626a9aedb0177c76e56c355ce4fe02315d41f464f6bcd57b5ccbc6	Craig Vander Galien (commit 6334f93f98, 28 Dec 2026, from Latin/German dispatch No. 742 / #11239); Russian sub table targets/swet1921/key.tsv by Craig Vander Galien (PR #2420)
```

</details>

<details>
<summary>Inline <code>decode_positions.tsv</code> (byte-identical, 450 pairs + 1 stray digit at idx 802 = 901 digits)</summary>

```tsv
idx	phase	digits	val	d1	d2	note
0	E	93	п	r170[1]	r154[2]	ok
2	E	38	ро	r121[0]	r179[1]	ok
4	E	91	д	r1[0]	r145[3]	ok
6	E	23	н	r162[2]	r130[0]	ok
8	E	03	р	r59[3]	r113[1]	ok
10	E	14	т	r50[4]	r96[3]	ok
12	E	03	р	r75[1]	r27[2]	ok
14	E	01	и	r84[0]	r67[2]	ok
16	E	7?	[7?]	r35[1]	GAP	gap
18	E	40	е	r43[0]	r137[4]	ok
20	E	85	ст	r10[4]	r105[2]	ok
22	E	78	ь	r18[3]	r170[2]	ok
24	E	77	де	r154[3]	r121[1]	ok
26	E	47	в	r179[2]	r1[1]	ok
28	E	82	я	r145[4]	r162[3]	ok
30	E	59	ть	r130[1]	r59[4]	ok
32	E	90	.	r113[2]	r52[0]	ok
34	E	66	от	r96[4]	r75[2]	ok
36	E	25	но	r27[3]	r84[1]	ok
38	E	74	ш	r67[3]	r35[2]	ok
40	E	40	е	r90[0]	r43[1]	ok
42	E	08	ни	r138[0]	r11[0]	ok
44	E	40	е	r105[3]	r18[4]	ok
46	E	67	ан	r170[3]	r154[4]	ok
48	E	45	г	r121[2]	r179[3]	ok
50	E	94	ли	r1[3]	r146[0]	ok
52	E	01	и	r162[4]	r130[2]	ok
54	E	46	о	r60[0]	r113[3]	ok
56	E	93	п	r52[1]	r97[0]	ok
58	E	50	ре	r75[3]	r27[4]	ok
60	E	77	де	r84[2]	r67[4]	ok
62	E	64	ле	r35[3]	r90[1]	ok
64	E	23	н	r43[2]	r138[1]	ok
66	E	25	но	r11[1]	r105[4]	ok
68	E	66	от	r19[0]	r170[4]	ok
70	E	03	р	r155[0]	r121[3]	ok
72	E	01	и	r179[4]	r1[4]	ok
74	E	21	ц	r146[1]	r163[0]	ok
76	E	51	а	r130[3]	r60[1]	ok
78	E	06	те	r113[4]	r52[2]	ok
80	E	72	ль	r97[1]	r75[4]	ok
82	E	25	но	r28[0]	r84[3]	ok
84	E	40	е	r68[0]	r35[4]	ok
86	E	91	д	r90[2]	r43[3]	ok
88	E	58	ва	r138[2]	r11[2]	ok
90	E	03	р	r106[0]	r19[1]	ok
92	E	41	ша	r171[0]	r155[1]	ok
94	E	47	в	r121[4]	r180[0]	ok
96	E	12	с	r2[0]	r146[2]	ok
98	E	80	ки	r163[1]	r130[4]	ok
100	E	01	и	r60[2]	r114[0]	ok
102	E	68	щ	r52[3]	r97[2]	ok
104	E	45	г	r76[0]	r28[1]	ok
106	E	07	л	r84[4]	r68[1]	ok
108	E	23	н	r36[0]	r90[3]	ok
110	E	31	со	r43[4]	r138[3]	ok
112	E	07	л	r11[3]	r106[1]	ok
114	E	53	ма	r19[2]	r171[1]	ok
116	E	69	к	r155[2]	r122[0]	ok
118	E	12	с	r180[1]	r2[1]	ok
120	E	20	ми	r146[3]	r163[2]	ok
122	E	64	ле	r131[0]	r60[3]	ok
124	E	93	п	r114[1]	r52[4]	ok
126	E	26	за	r97[3]	r76[1]	ok
128	E	82	я	r28[2]	r85[0]	ok
130	E	49	ви	r68[2]	r36[1]	ok
132	E	07	л	r90[4]	r44[0]	ok
134	E	97	то	r138[4]	r11[4]	ok
136	E	47	в	r106[2]	r19[3]	ok
138	E	20	ми	r171[2]	r155[3]	ok
140	E	25	но	r122[1]	r180[2]	ok
142	E	77	де	r2[3]	r146[4]	ok
144	E	07	л	r163[3]	r131[1]	ok
146	E	79	пи	r60[4]	r114[2]	ok
148	E	72	ль	r53[0]	r97[4]	ok
150	E	21	ц	r76[2]	r28[3]	ok
152	E	11	у	r85[1]	r68[3]	ok
154	E	6?	[6?]	r36[2]	GAP	gap
156	E	84	"	r44[1]	r139[0]	ok
158	E	48	на	r12[0]	r106[3]	ok
160	E	74	ш	r19[4]	r171[3]	ok
162	E	40	е	r155[4]	r122[2]	ok
164	E	93	п	r180[3]	r2[4]	ok
166	E	16	ра	r147[0]	r163[4]	ok
168	E	47	в	r131[2]	r61[0]	ok
170	E	20	ми	r114[3]	r53[1]	ok
172	E	27	ос	r98[0]	r76[3]	ok
174	E	11	у	r28[4]	r85[2]	ok
176	E	73	ж	r68[4]	r36[3]	ok
178	E	?9	[?9]	GAP	r44[2]	gap
180	E	30	ет	r139[1]	r12[1]	ok
182	E	51	а	r106[4]	r20[0]	ok
184	E	15	з	r171[4]	r156[0]	ok
186	E	01	и	r122[3]	r180[4]	ok
188	E	51	а	r3[0]	r147[1]	ok
190	E	14	т	r164[0]	r131[3]	ok
192	E	1?	[1?]	r61[1]	r114[4]	gap
194	E	80	ки	r53[2]	r98[1]	ok
196	E	40	е	r76[4]	r29[0]	ok
198	E	54	ф	r85[3]	r69[0]	ok
200	E	4?	[4?]	r36[4]	GAP	gap
202	E	03	р	r44[3]	r139[2]	ok
204	E	52	мы	r12[2]	r107[0]	ok
206	E	33	по	r20[1]	r172[0]	ok
208	E	72	ль	r156[1]	r122[4]	ok
210	E	12	с	r181[0]	r3[1]	ok
212	E	36	ко	r147[2]	r164[1]	ok
214	E	01	и	r131[4]	r61[2]	ok
216	E	33	по	r115[0]	r53[3]	ok
218	E	94	ли	r98[2]	r78[0]	ok
220	E	29	ти	r29[1]	r85[4]	ok
222	E	80	ки	r69[1]	r37[0]	ok
224	E	?1	[?1]	GAP	r44[4]	gap
226	E	31	со	r139[3]	r12[3]	ok
228	E	73	ж	r107[1]	r20[2]	ok
230	E	51	а	r172[1]	r156[2]	ok
232	E	64	ле	r123[0]	r181[1]	ok
234	E	30	ет	r3[3]	r147[3]	ok
236	E	92	ч	r164[2]	r132[0]	ok
238	E	97	то	r61[3]	r115[1]	ok
240	E	01	и	r53[4]	r98[3]	ok
242	E	10	ме	r78[1]	r29[2]	ok
244	E	23	н	r86[0]	r69[2]	ok
246	E	2?	[2?]	r37[1]	GAP	gap
248	E	65	та	r45[0]	r139[4]	ok
250	E	36	ко	r12[4]	r107[2]	ok
252	E	01	и	r20[3]	r172[2]	ok
254	E	48	на	r156[3]	r123[1]	ok
256	E	21	ц	r181[2]	r3[4]	ok
258	E	01	и	r147[4]	r164[3]	ok
260	E	01	и	r132[1]	r61[4]	ok
262	E	12	с	r115[2]	r54[0]	ok
264	E	11	у	r98[4]	r78[2]	ok
266	E	73	ж	r29[3]	r86[1]	ok
268	E	77	де	r69[3]	r37[2]	ok
270	E	25	но	r91[0]	r45[1]	ok
272	E	88	бы	r140[0]	r13[0]	ok
274	E	60	ло	r107[3]	r20[4]	ok
276	E	47	в	r172[3]	r156[4]	ok
278	E	25	но	r123[2]	r181[3]	ok
280	E	47	в	r4[0]	r148[0]	ok
282	E	78	ь	r164[4]	r132[2]	ok
284	E	22	во	r62[0]	r115[3]	ok
286	E	01	и	r54[1]	r99[0]	ok
288	E	29	ти	r78[3]	r29[4]	ok
290	E	47	в	r86[2]	r69[4]	ok
292	E	87	се	r37[3]	r91[1]	ok
294	E	24	м	r45[2]	r140[1]	ok
296	E	78	ь	r13[1]	r107[4]	ok
298	E	76	ю	r21[0]	r172[4]	ok
300	E	12	с	r157[0]	r123[3]	ok
302	E	22	во	r181[4]	r4[1]	ok
304	E	28	бо	r148[1]	r165[0]	ok
306	E	91	д	r132[3]	r62[1]	ok
308	E	02	ны	r115[4]	r54[2]	ok
310	E	09	х	r99[1]	r78[4]	ok
312	E	01	и	r30[0]	r86[3]	ok
314	E	35	не	r70[0]	r37[4]	ok
316	E	16	ра	r91[2]	r45[3]	ok
318	E	49	ви	r140[2]	r13[2]	ok
320	E	56	си	r108[0]	r21[1]	ok
322	E	52	мы	r173[0]	r157[1]	ok
324	E	09	х	r123[4]	r182[0]	ok
326	E	48	на	r4[3]	r148[2]	ok
328	E	38	ро	r165[1]	r132[4]	ok
330	E	39	до	r62[2]	r116[0]	ok
332	E	47	в	r54[3]	r99[2]	ok
334	E	20	ми	r79[0]	r30[1]	ok
336	E	48	на	r86[4]	r70[1]	ok
338	E	74	ш	r38[0]	r91[3]	ok
340	E	40	е	r45[4]	r140[3]	ok
342	E	93	п	r13[3]	r108[1]	ok
344	E	16	ра	r21[2]	r173[1]	ok
346	E	47	в	r157[2]	r124[0]	ok
348	E	90	.	r182[1]	r4[4]	ok
350	E	33	по	r148[3]	r165[2]	ok
352	E	17	ла	r133[0]	r62[3]	ok
354	E	83	га	r116[1]	r54[4]	ok
356	E	30	ет	r99[3]	r79[1]	ok
358	E	46	о	r30[2]	r87[0]	ok
360	E	91	д	r70[2]	r38[1]	ok
362	E	49	ви	r91[4]	r46[0]	ok
364	E	36	ко	r140[4]	r13[4]	ok
366	E	92	ч	r108[2]	r21[3]	ok
368	E	97	то	r173[2]	r157[3]	ok
370	E	47	в	r124[1]	r182[2]	ok
372	E	33	по	r5[0]	r148[4]	ok
374	E	72	ль	r165[3]	r133[1]	ok
376	E	74	ш	r62[4]	r116[2]	ok
378	E	40	е	r55[0]	r99[4]	ok
380	E	48	на	r79[2]	r30[3]	ok
382	E	01	и	r87[1]	r70[3]	ok
384	E	91	д	r38[2]	r92[0]	ok
386	E	11	у	r46[1]	r141[0]	ok
388	E	14	т	r14[0]	r108[3]	ok
390	E	04	ся	r21[4]	r173[3]	ok
392	E	28	бо	r157[4]	r124[2]	ok
394	E	64	ле	r182[3]	r5[1]	ok
396	E	41	ша	r149[0]	r165[4]	ok
398	E	34	б	r133[2]	r63[0]	ok
400	E	17	ла	r116[3]	r55[1]	ok
402	E	55	го	r101[0]	r79[3]	ok
404	E	16	ра	r30[4]	r87[2]	ok
406	E	15	з	r70[4]	r38[3]	ok
408	E	11	у	r92[1]	r46[2]	ok
410	E	24	м	r141[1]	r14[1]	ok
412	E	02	ны	r108[4]	r22[0]	ok
414	E	40	е	r173[4]	r158[0]	ok
416	E	54	ф	r124[3]	r182[4]	ok
418	E	51	а	r5[3]	r149[1]	ok
420	E	69	к	r166[0]	r133[3]	ok
422	E	97	то	r63[1]	r116[4]	ok
424	E	03	р	r55[2]	r101[1]	ok
426	E	86	ы	r79[4]	r31[0]	ok
428	E	36	ко	r87[3]	r71[0]	ok
430	E	97	то	r38[4]	r92[2]	ok
432	E	03	р	r46[3]	r141[2]	ok
434	E	86	ы	r14[2]	r109[0]	ok
436	E	40	е	r22[1]	r174[0]	ok
438	E	33	по	r158[1]	r124[4]	ok
440	E	07	л	r183[0]	r5[4]	ok
442	E	62	му	r149[2]	r166[1]	ok
444	E	14	т	r133[4]	r63[2]	ok
446	E	22	во	r117[0]	r55[3]	ok
448	E	46	о	r101[2]	r80[0]	ok
450	E	50	ре	r31[1]	r87[4]	ok
452	E	24	м	r71[1]	r39[0]	ok
454	E	82	я	r92[3]	r46[4]	ok
456	E	47	в	r141[3]	r14[3]	ok
458	E	12	с	r109[1]	r22[2]	ok
460	E	76	ю	r174[1]	r158[2]	ok
462	E	66	от	r125[0]	r183[1]	ok
464	E	47	в	r6[0]	r149[3]	ok
466	E	16	ра	r166[2]	r134[0]	ok
468	E	29	ти	r63[3]	r117[1]	ok
470	E	06	те	r55[4]	r101[3]	ok
472	E	72	ль	r80[1]	r31[2]	ok
474	E	25	но	r88[0]	r71[2]	ok
476	E	85	ст	r39[1]	r92[4]	ok
478	E	78	ь	r47[0]	r141[4]	ok
480	E	93	п	r14[4]	r109[2]	ok
482	E	03	р	r22[3]	r174[2]	ok
484	E	01	и	r158[3]	r125[1]	ok
486	E	10	ме	r183[2]	r6[1]	ok
488	E	55	го	r149[4]	r166[3]	ok
490	E	08	ни	r134[1]	r63[4]	ok
492	E	82	я	r117[2]	r56[0]	ok
494	E	65	та	r101[4]	r80[2]	ok
496	E	36	ко	r31[3]	r88[1]	ok
498	E	01	и	r71[3]	r39[2]	ok
500	E	51	а	r93[0]	r47[1]	ok
502	E	15	з	r142[0]	r15[0]	ok
504	E	00	?	r109[3]	r22[4]	unassigned
506	E	51	а	r174[3]	r158[4]	ok
508	E	14	т	r125[2]	r183[3]	ok
510	E	12	с	r6[3]	r150[0]	ok
512	E	36	ко	r166[4]	r134[2]	ok
514	E	01	и	r64[0]	r117[3]	ok
516	E	91	д	r56[1]	r102[0]	ok
518	E	01	и	r80[3]	r31[4]	ok
520	E	93	п	r88[2]	r71[4]	ok
522	E	60	ло	r39[3]	r93[1]	ok
524	E	53	ма	r47[2]	r142[1]	ok
526	E	29	ти	r15[1]	r109[4]	ok
528	E	07	л	r23[0]	r174[4]	ok
530	E	47	в	r159[0]	r125[3]	ok
532	E	21	ц	r183[4]	r6[4]	ok
534	E	40	е	r150[1]	r167[0]	ok
536	E	23	н	r134[3]	r64[1]	ok
538	E	14	т	r117[4]	r56[2]	ok
540	E	50	ре	r102[1]	r80[4]	ok
542	E	40	е	r32[0]	r88[3]	ok
544	E	47	в	r72[0]	r39[4]	ok
546	E	38	ро	r93[2]	r47[3]	ok
548	E	93	п	r142[2]	r15[2]	ok
550	E	86	ы	r110[0]	r23[1]	ok
552	E	84	"	r175[0]	r159[1]	ok
554	E	90	.	r125[4]	r184[0]	ok
556	E	60	ло	r7[0]	r150[2]	ok
558	E	23	н	r167[1]	r134[4]	ok
560	E	39	до	r64[2]	r118[0]	ok
562	E	23	н	r56[3]	r102[2]	ok
564	E	12	с	r81[0]	r32[1]	ok
566	E	36	ко	r88[4]	r72[1]	ok
568	E	40	е	r40[0]	r93[3]	ok
570	E	93	п	r47[4]	r142[3]	ok
572	E	16	ра	r15[3]	r110[1]	ok
574	E	47	в	r23[2]	r175[1]	ok
576	E	40	е	r159[2]	r127[0]	ok
578	E	35	не	r184[1]	r7[1]	ok
580	E	03	р	r150[3]	r167[2]	ok
582	E	45	г	r135[0]	r64[3]	ok
584	E	01	и	r118[1]	r56[4]	ok
586	E	92	ч	r102[3]	r81[1]	ok
588	E	25	но	r32[2]	r89[0]	ok
590	E	22	во	r72[2]	r40[1]	ok
592	E	15	з	r93[4]	r48[0]	ok
594	E	77	де	r142[4]	r15[4]	ok
596	E	01	и	r110[2]	r23[3]	ok
598	E	85	ст	r175[2]	r159[3]	ok
600	E	47	в	r127[1]	r184[2]	ok
602	E	30	ет	r7[3]	r150[4]	ok
604	E	48	на	r167[3]	r135[1]	ok
606	E	54	ф	r64[4]	r118[2]	ok
608	E	16	ра	r57[0]	r102[4]	ok
610	E	23	н	r81[2]	r32[3]	ok
612	E	21	ц	r89[1]	r72[3]	ok
614	E	01	и	r40[2]	r94[0]	ok
616	E	76	ю	r48[1]	r143[0]	ok
618	E	12	с	r16[0]	r110[3]	ok
620	E	21	ц	r23[4]	r175[3]	ok
622	E	40	е	r159[4]	r127[2]	ok
624	E	72	ль	r184[3]	r7[4]	ok
626	E	76	ю	r151[0]	r167[4]	ok
628	E	12	с	r135[2]	r65[0]	ok
630	E	60	ло	r118[3]	r57[1]	ok
632	E	60	ло	r103[0]	r81[3]	ok
634	E	08	ни	r32[4]	r89[2]	ok
636	E	59	ть	r72[4]	r40[3]	ok
638	E	40	е	r94[1]	r48[2]	ok
640	E	40	е	r143[1]	r16[1]	ok
642	E	69	к	r110[4]	r24[0]	ok
644	E	66	от	r175[4]	r160[0]	ok
646	E	98	ка	r127[3]	r184[4]	ok
648	E	15	з	r8[0]	r151[1]	ok
650	E	11	у	r168[0]	r135[3]	ok
652	E	66	от	r65[1]	r118[4]	ok
654	E	33	по	r57[2]	r103[1]	ok
656	E	91	д	r81[4]	r33[0]	ok
658	E	77	де	r89[3]	r73[0]	ok
660	E	03	р	r40[4]	r94[2]	ok
662	E	74	ш	r48[3]	r143[2]	ok
664	E	80	ки	r16[2]	r111[0]	ok
666	E	93	п	r24[1]	r176[0]	ok
668	E	03	р	r160[1]	r127[4]	ok
670	E	01	и	r185[0]	r8[1]	ok
672	E	14	т	r151[2]	r168[1]	ok
674	E	82	я	r135[4]	r65[2]	ok
676	E	26	за	r119[0]	r57[3]	ok
678	E	08	ни	r103[2]	r82[0]	ok
680	E	01	и	r33[1]	r89[4]	ok
682	E	33	по	r73[1]	r41[0]	ok
684	E	72	ль	r94[3]	r48[4]	ok
686	E	74	ш	r143[3]	r16[3]	ok
688	E	01	и	r111[1]	r24[2]	ok
690	E	90	.	r176[1]	r160[2]	ok
692	E	65	та	r128[0]	r185[1]	ok
694	E	69	к	r8[3]	r151[3]	ok
696	E	37	же	r168[2]	r136[0]	ok
698	E	01	и	r65[3]	r119[1]	ok
700	E	47	в	r57[4]	r103[3]	ok
702	E	04	ся	r82[1]	r33[2]	ok
704	E	?3	[?3]	GAP	r73[2]	gap
706	E	92	ч	r41[1]	r94[4]	ok
708	E	29	ти	r49[0]	r143[4]	ok
710	E	57	мо	r16[4]	r111[2]	ok
712	E	45	г	r24[3]	r176[2]	ok
714	E	94	ли	r160[3]	r128[1]	ok
716	E	01	и	r185[2]	r8[4]	ok
718	E	12	с	r151[4]	r168[3]	ok
720	E	98	ка	r136[1]	r65[4]	ok
722	E	82	я	r119[2]	r58[0]	ok
724	E	93	п	r103[4]	r82[2]	ok
726	E	5?	[5?]	r33[3]	GAP	gap
728	E	12	с	r73[3]	r41[2]	ok
730	E	19	са	r95[0]	r49[1]	ok
732	E	27	ос	r144[0]	r17[0]	ok
734	E	11	у	r111[3]	r24[4]	ok
736	E	73	ж	r176[3]	r160[4]	ok
738	E	99	да	r128[2]	r185[3]	ok
740	E	30	ет	r9[0]	r153[0]	ok
742	E	22	во	r168[4]	r136[2]	ok
744	E	22	во	r66[0]	r119[3]	ok
746	E	12	с	r58[1]	r104[0]	ok
748	E	65	та	r82[3]	r33[4]	ok
750	E	?8	[?8]	GAP	r73[4]	gap
752	E	40	е	r41[3]	r95[1]	ok
754	E	01	и	r49[2]	r144[1]	ok
756	E	12	с	r17[1]	r111[4]	ok
758	E	92	ч	r26[0]	r176[4]	ok
760	E	01	и	r161[0]	r128[3]	ok
762	E	65	та	r185[4]	r9[1]	ok
764	E	31	со	r153[1]	r169[0]	ok
766	E	40	е	r136[3]	r66[1]	ok
768	E	55	го	r119[4]	r58[2]	ok
770	E	48	на	r104[1]	r82[4]	ok
772	E	9?	[9?]	r34[0]	GAP	gap
774	E	16	ра	r74[0]	r41[4]	ok
776	E	47	в	r95[2]	r49[3]	ok
778	E	64	ле	r144[2]	r17[2]	ok
780	E	23	н	r112[0]	r26[1]	ok
782	E	02	ны	r177[0]	r161[1]	ok
784	E	24	м	r128[4]	r186[0]	ok
786	E	35	не	r9[3]	r153[2]	ok
788	E	42	ия	r169[1]	r136[4]	ok
790	E	97	то	r66[2]	r120[0]	ok
792	E	72	ль	r58[3]	r104[2]	ok
794	E	36	ко	r83[0]	r34[1]	ok
796	E	?3	[?3]	GAP	r74[1]	gap
798	E	38	ро	r42[0]	r95[3]	ok
800	E	29	ти	r49[4]	r144[3]	ok
802	X	4	[STRAY:4]	r17[3]	-	berlin_encipherer_stray_digit
803	O	47	в	r112[1]	r26[2]	ok
805	O	45	г	r177[1]	r161[2]	ok
807	O	40	е	r129[0]	r186[1]	ok
809	O	03	р	r9[4]	r153[3]	ok
811	O	36	ко	r169[2]	r137[0]	ok
813	O	08	ни	r66[3]	r120[1]	ok
815	O	01	и	r58[4]	r104[3]	ok
817	O	12	с	r83[1]	r34[2]	ok
819	O	?6	[?6]	GAP	r74[2]	gap
821	O	72	ль	r42[1]	r95[4]	ok
823	O	36	ко	r50[0]	r144[4]	ok
825	O	93	п	r17[4]	r112[2]	ok
827	O	31	со	r26[3]	r177[2]	ok
829	O	29	ти	r161[3]	r129[1]	ok
831	O	47	в	r186[2]	r10[0]	ok
833	O	62	му	r153[4]	r169[3]	ok
835	O	15	з	r137[1]	r66[4]	ok
837	O	23	н	r120[2]	r59[0]	ok
839	O	14	т	r104[4]	r83[2]	ok
841	O	8?	[8?]	r34[3]	GAP	gap
843	O	01	и	r74[3]	r42[2]	ok
845	O	33	по	r96[0]	r50[1]	ok
847	O	91	д	r145[0]	r18[0]	ok
849	O	03	р	r112[3]	r26[4]	ok
851	O	86	ы	r177[3]	r161[4]	ok
853	O	58	ва	r129[2]	r186[3]	ok
855	O	76	ю	r10[1]	r154[0]	ok
857	O	81	ще	r169[4]	r137[2]	ok
859	O	01	и	r67[0]	r120[3]	ok
861	O	24	м	r59[1]	r105[0]	ok
863	O	51	а	r83[3]	r34[4]	ok
865	O	?7	[?7]	GAP	r74[4]	gap
867	O	97	то	r42[3]	r96[1]	ok
869	O	03	р	r50[2]	r145[1]	ok
871	O	01	и	r18[1]	r112[4]	ok
873	O	06	те	r27[0]	r177[4]	ok
875	O	17	ла	r162[0]	r129[3]	ok
877	O	96	ве	r186[4]	r10[3]	ok
879	O	03	р	r154[1]	r170[0]	ok
881	O	09	х	r137[3]	r67[1]	ok
883	O	72	ль	r120[4]	r59[2]	ok
885	O	20	ми	r105[1]	r83[4]	ok
887	O	1?	[1?]	r35[0]	GAP	gap
889	O	93	п	r75[0]	r42[4]	ok
891	O	03	р	r96[2]	r50[3]	ok
893	O	12	с	r145[2]	r18[2]	ok
895	O	64	ле	r113[0]	r27[1]	ok
897	O	91	д	r179[0]	r162[1]	ok
899	O	90	.	r129[4]	r189[0]	ok
```

</details>
