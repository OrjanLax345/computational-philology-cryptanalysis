# Catalogue #13062: Full Decipherment of George Q. Cannon to John Taylor (8 Jan 1885, CHL `CR 1 180`, Box 23, fd 33) — Continuous `THIRTEEN` Vigenere Key (`0` Phase Breaks), `LAYTON AND MACDONALD` / `CHIHUAHUA` Recovery & Journal Corroboration

- **Catalogue entry:** `#13062` — George Q. Cannon, Salt Lake City, to John Taylor, cipher telegram on fifteen thousand dollars, 8 January 1885 (`cls: A`)
- **Archival source:** Church History Library, Salt Lake City, **`CR 1 180`, Box 23, fd 33** (`CR 1 180_b0023_f0033_00007.jpg` p. 1; `00008.jpg` p. 2), [digital catalogue asset](https://catalog.churchofjesuschrist.org/assets/38d5d14f-38ba-488b-943b-db944535c481/0/0?lang=eng)
- **Correspondents & date:** **George Q. Cannon** (Salt Lake City) to **President John Taylor** (on tour at Holbrook, Arizona Territory), dated **8 January 1885**, received **9 January 1885** at `9 10 a` (`82 paid`; docketed on p. 2 right margin: `Presd. Geo Q. Cannon / City / 9 Jany. 1885`)
- **Prior work credited:** **dbourdeau** (21 December 2026 screening draft recorded in `catalogue.json` `key_held`), who recovered the repeating keyword **`thirteen`** and read the opening (*"Have mailed by [?] fifteen thousand …"*), noting that the end was unsure.
- **Prior-art check (Church Historian's Press):** Checked the online edition of *The Journal of George Q. Cannon* for January 1885 (`churchhistorianspress.org/george-q-cannon/1880s/1885/01-1885`, entries 7–10 January 1885). **Neither the telegram text nor the key is printed** in the journal. Cannon's entry for **Thursday, 8 January 1885** summarizes only the financial half (*"Arranged for $15,000 to be sent as directed to Elder Brigham Young, & wrote a letter to accompany it. I also telegraphed to Prest. Taylor at Holbrook informing him of this amount being sent, and that I was raising the $5000 of which he had spoken"*), while **omitting the entire second half** concerning **Christopher Layton**, **Alexander F. Macdonald**, and **Chihuahua** (none of whom appear in Cannon's January 1885 journal).
- **Result:** **Decoded** continuously across all **60 isolated cipher letters** spanning both pages under repeating keyword **`THIRTEEN`** (length 8, standard `A=0`, `P = (C - K) mod 26`, **0 phase breaks**): **58/60 (`96.7%`) exact bare-ink cipher letters**, **7/9 (`77.8%`) exact unmodified received whole cipher tokens** (including initialism `BY` for Brigham Young Jr.; `6/8 = 75.0%` excluding initialisms), and **2 logged single-letter American Morse dash-length slips** kept verbatim in raw ink (`T → E` at idx 23 yielding `RAISINR` for `RAISING`, and `T → L` at idx 48 yielding `MACDONSLD` for `MACDONALD`), plus 1 clear-text clerk garble (`gena` for probable `gone`). The `22` clear body words plus `60` isolated cipher letters sum to **82**, matching the Western Union header check `82 paid` exactly.
- **Attribution:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — MIT License (scoped to original transcriptions, tables, verification script, and commentary; CHL scans excluded).

---

## Complete Decipherment (58/60 Exact Bare-Ink Cipher Letters; 0 Phase Breaks)

**Verbatim bare ink (`00007.jpg` p. 1 & `00008.jpg` p. 2):**
> *Page 1:* `Have mailed u. F. n Z.` / `y X I R G` / `a P F n W.` / `E a W am y` / `I z L m R` / `E. y P D V.`
> *Page 2:* `m L S H L` / `H v u from friends` / `shall I remit it to` / `him E . E. C G` / `H. u and u R` / `V. H S a L.` / `S L Carrying out instruction` / `gena T. a m L` / `H. T o C R` / `expect return twenty fifth all well.` / `Geo Q Cannon`

**Raw unedited interleaved decode:**
> `Have mailed` `BYFIFTEENTHOUSAND` `am` `RAISINRFIVETHOUSAND` `from friends shall I remit it to him` `LAYTON` `and` `MACDONSLD` `Carrying out instruction gena` `CHIHUAHUA` `expect return twenty fifth all well.`

**Cleaned reading (with the 2 logged Morse slips and clear garble resolved):**
> **"Have mailed B. Y. [Brigham Young Jr.] fifteen thousand; am raising five thousand from friends — shall I remit it to him? Layton and Macdonald carrying out instruction, gone [bare ink: gena] Chihuahua; expect return twenty-fifth. All well."** — *Geo. Q. Cannon*

---

## Key Visual & Cryptanalytic Resolutions (4x Native-Resolution Audit)

1. **Zero phase breaks — `am` is a clear English word, not two cipher letters:**
   - On Page 1 Line 4 (`E  a  W  am  y`), **`am`** is written as one joined lowercase English word, unlike the spaced isolated cipher letters around it. Treating `am` as clear text and reading the final character of Line 5 accurately as capital **`R`** (identical to `R` on p. 1 l. 2 and p. 2 l. 5, l. 9) eliminates any phase break:
     - `u F n z y X I R G a P F n W E a W` (`off=0 → 1`, 17 letters) → **`BY FIFTEEN THOUSAND`** (17/17 exact; **`BY`** = **Elder Brigham Young [Jr.]**, confirmed by Cannon's 7–8 January 1885 journal, not the English preposition "by").
     - Clear: **`am`**.
     - `y I z L m R E y P D V m L S H L H v u` (`off=1 → 4`, 19 letters) → **`RAISINR FIVE THOUSAND`** (`18/19` exact; single Morse slip at idx 23 below, confirmed word-for-word by Cannon's 8 Jan journal: *"that I was raising the $5000 of which he had spoken"*).
   - **Western Union billing arithmetic (`82 paid`) confirms this independently:** `22` clear words (counting `am` as 1 word) + `60` isolated cipher letters = **`82`** exact. (Counting `a` and `m` as two isolated cipher letters would yield 83.)
2. **`E E C G H u` = `LAYTON` (6/6 exact — not a slip for `LAST`):**
   - Continuing at `off=4`, `E E C G` (Page 2 Line 4) plus `H u` (Page 2 Line 5, before clear `and`) decrypts **6/6 exact** to **`LAYTON`** (**Christopher Layton**), immediately followed by `and` and `u R V H S a L S L` = **`MACDONSLD`** (**Alexander F. Macdonald**), the two senior Mormon colonization leaders dispatched in January 1885 to scout refuge settlements in **Chihuahua**, Mexico.
3. **`T a m L H T o C R` = `CHIHUAHUA` (9/9 exact):**
   - Continuing unbroken at `off=3`, the final nine cipher letters decrypt **9/9 exact** to **`CHIHUAHUA`**, resolving the uncertain ending flagged in `catalogue.json`.
4. **Two symmetric American Morse dash-length slips (kept verbatim in raw ink):**
   - **Idx 23 (Page 1, Line 6, 1st letter):** Bare ink clearly reads Spencerian capital **`E`** (`E - N = R`), where intended `G` in `RAISING` requires **`T`** (`T - N = G`). In American Morse code, `T` (short dash `—`) shortened becomes `E` (single dot `.`).
   - **Idx 48 (Page 2, Line 6, 5th letter):** Bare ink clearly reads cursive capital **`L`** (`L - T = S`, matching `L` on p. 2 l. 1, l. 7, l. 8 and distinct from `T` on l. 8, l. 9), where intended `A` in `MACDONALD` requires **`T`** (`T - T = A`). In American Morse code, `T` (short dash `—`) lengthened becomes `L` (long dash `——`).
5. **Clear-text garble `gena` (Page 2, Line 8):**
   - At 4x zoom, the clear word between `instruction` and `T. a m L` unambiguously reads **`gena`** (initial `g` matches `g` in `Carrying` directly above; final `a` matches `a` in `Carrying` and `and`). It is preserved verbatim in raw transcription and glossed editorially as a probable telegraph/clerk garble for **`gone`** (*"carrying out instruction, gone [to] Chihuahua"*).

---

<details>
<summary>Inline <code>key.tsv</code>, <code>tokens.tsv</code>, and archival scan hashes</summary>

### `key.tsv` (8 active key positions of `THIRTEEN`, 0 unused; 60 cipher letters total)

```tsv
key_index	key_letter	shift	occurrences	cipher_positions	status
0	T	19	8	0,8,16,24,32,40,48,56	attested_ge_2
1	H	7	8	1,9,17,25,33,41,49,57	attested_ge_2
2	I	8	8	2,10,18,26,34,42,50,58	attested_ge_2
3	R	17	8	3,11,19,27,35,43,51,59	attested_ge_2
4	T	19	7	4,12,20,28,36,44,52	attested_ge_2
5	E	4	7	5,13,21,29,37,45,53	attested_ge_2
6	E	4	7	6,14,22,30,38,46,54	attested_ge_2
7	N	13	7	7,15,23,31,39,47,55	attested_ge_2
```

### `tokens.tsv` (82 body rows: 22 clear words + 60 isolated cipher letters = 82 exact Western Union check)

```tsv
seq	page	line	token_type	raw_ink	cipher_start_idx	key_offset	key_slice	raw_decoded	intended_reading	status	notes
1	1	1	clear	Have				Have	Have	clear	Page 1 line 1 clear
2	1	1	clear	mailed				mailed	mailed	clear	Page 1 line 1 clear
3	1	1	cipher	u	0	0	T	B	B	cipher_exact	Isolated letter (followed by dot in ink); BY = Elder Brigham Young Jr.
4	1	1	cipher	F	1	1	H	Y	Y	cipher_exact	Isolated letter (followed by dot in ink); BY = Elder Brigham Young Jr.
5	1	1	cipher	n	2	2	I	F	F	cipher_exact	Isolated letter
6	1	1	cipher	Z	3	3	R	I	I	cipher_exact	Isolated letter (followed by dot in ink)
7	1	2	cipher	y	4	4	T	F	F	cipher_exact	Isolated letter
8	1	2	cipher	X	5	5	E	T	T	cipher_exact	Isolated letter
9	1	2	cipher	I	6	6	E	E	E	cipher_exact	Isolated letter (Spencerian capital I)
10	1	2	cipher	R	7	7	N	E	E	cipher_exact	Isolated letter
11	1	2	cipher	G	8	0	T	N	N	cipher_exact	Isolated letter
12	1	3	cipher	a	9	1	H	T	T	cipher_exact	Isolated letter
13	1	3	cipher	P	10	2	I	H	H	cipher_exact	Isolated letter
14	1	3	cipher	F	11	3	R	O	O	cipher_exact	Isolated letter
15	1	3	cipher	n	12	4	T	U	U	cipher_exact	Isolated letter
16	1	3	cipher	W	13	5	E	S	S	cipher_exact	Isolated letter (followed by dot in ink)
17	1	4	cipher	E	14	6	E	A	A	cipher_exact	Isolated letter
18	1	4	cipher	a	15	7	N	N	N	cipher_exact	Isolated letter
19	1	4	cipher	W	16	0	T	D	D	cipher_exact	Isolated letter
20	1	4	clear	am				am	am	clear	Clear English word 'am' (joined cursive, billed as 1 word in '82 paid'; key pauses cleanly)
21	1	4	cipher	y	17	1	H	R	R	cipher_exact	Isolated letter; resumes continuous key at off=1
22	1	5	cipher	I	18	2	I	A	A	cipher_exact	Isolated letter (Spencerian capital I)
23	1	5	cipher	z	19	3	R	I	I	cipher_exact	Isolated letter
24	1	5	cipher	L	20	4	T	S	S	cipher_exact	Isolated letter
25	1	5	cipher	m	21	5	E	I	I	cipher_exact	Isolated letter
26	1	5	cipher	R	22	6	E	N	N	cipher_exact	4x zoom confirms capital R (matching R on p.1 l.2 and p.2 l.5, l.9)
27	1	6	cipher	E	23	7	N	R	G	cipher_slip	Bare ink clearly Spencerian E (raw R); American Morse dash-shortening slip T(-)->E(.) for G in RAISING
28	1	6	cipher	y	24	0	T	F	F	cipher_exact	Isolated letter
29	1	6	cipher	P	25	1	H	I	I	cipher_exact	Isolated letter
30	1	6	cipher	D	26	2	I	V	V	cipher_exact	Isolated letter
31	1	6	cipher	V	27	3	R	E	E	cipher_exact	Isolated letter (followed by dot in ink)
32	2	1	cipher	m	28	4	T	T	T	cipher_exact	Isolated letter
33	2	1	cipher	L	29	5	E	H	H	cipher_exact	Isolated letter
34	2	1	cipher	S	30	6	E	O	O	cipher_exact	Isolated letter
35	2	1	cipher	H	31	7	N	U	U	cipher_exact	Isolated letter
36	2	1	cipher	L	32	0	T	S	S	cipher_exact	Isolated letter
37	2	2	cipher	H	33	1	H	A	A	cipher_exact	Isolated letter
38	2	2	cipher	v	34	2	I	N	N	cipher_exact	Isolated letter
39	2	2	cipher	u	35	3	R	D	D	cipher_exact	Isolated letter
40	2	2	clear	from				from	from	clear	Page 2 line 2 clear
41	2	2	clear	friends				friends	friends	clear	Page 2 line 2 clear
42	2	3	clear	shall				shall	shall	clear	Page 2 line 3 clear
43	2	3	clear	I				I	I	clear	Page 2 line 3 clear
44	2	3	clear	remit				remit	remit	clear	Page 2 line 3 clear
45	2	3	clear	it				it	it	clear	Page 2 line 3 clear
46	2	3	clear	to				to	to	clear	Page 2 line 3 clear
47	2	4	clear	him				him	him	clear	Page 2 line 4 clear
48	2	4	cipher	E	36	4	T	L	L	cipher_exact	Isolated letter; begins LAYTON (Christopher Layton)
49	2	4	cipher	E	37	5	E	A	A	cipher_exact	Isolated letter (followed by dot in ink)
50	2	4	cipher	C	38	6	E	Y	Y	cipher_exact	Isolated letter; exact C->Y in LAYTON (not a slip for LAST)
51	2	4	cipher	G	39	7	N	T	T	cipher_exact	Isolated letter
52	2	5	cipher	H	40	0	T	O	O	cipher_exact	Isolated letter (followed by dot in ink)
53	2	5	cipher	u	41	1	H	N	N	cipher_exact	Isolated letter; completes LAYTON 6/6 exact
54	2	5	clear	and				and	and	clear	Page 2 line 5 clear
55	2	5	cipher	u	42	2	I	M	M	cipher_exact	Isolated letter; begins MACDONALD (Alexander F. Macdonald)
56	2	5	cipher	R	43	3	R	A	A	cipher_exact	Isolated letter
57	2	6	cipher	V	44	4	T	C	C	cipher_exact	Isolated letter (followed by dot in ink)
58	2	6	cipher	H	45	5	E	D	D	cipher_exact	Isolated letter
59	2	6	cipher	S	46	6	E	O	O	cipher_exact	Isolated letter
60	2	6	cipher	a	47	7	N	N	N	cipher_exact	Isolated letter
61	2	6	cipher	L	48	0	T	S	A	cipher_slip	Bare ink clearly cursive L (raw S); American Morse dash-lengthening slip T(-)->L(--) for A in MACDONALD
62	2	7	cipher	S	49	1	H	L	L	cipher_exact	Isolated letter
63	2	7	cipher	L	50	2	I	D	D	cipher_exact	Isolated letter; completes MACDONALD
64	2	7	clear	Carrying				Carrying	Carrying	clear	Page 2 line 7 clear
65	2	7	clear	out				out	out	clear	Page 2 line 7 clear
66	2	7	clear	instruction				instruction	instruction	clear	Page 2 line 7 clear
67	2	8	clear	gena				gena	gone	clear_slip	4x zoom confirms bare ink 'gena' (clear-text telegraph/clerk garble, contextually probable for 'gone')
68	2	8	cipher	T	51	3	R	C	C	cipher_exact	Isolated letter (followed by dot in ink); begins CHIHUAHUA
69	2	8	cipher	a	52	4	T	H	H	cipher_exact	Isolated letter
70	2	8	cipher	m	53	5	E	I	I	cipher_exact	Isolated letter
71	2	8	cipher	L	54	6	E	H	H	cipher_exact	Isolated letter
72	2	9	cipher	H	55	7	N	U	U	cipher_exact	Isolated letter (followed by dot in ink)
73	2	9	cipher	T	56	0	T	A	A	cipher_exact	Isolated letter
74	2	9	cipher	o	57	1	H	H	H	cipher_exact	Isolated letter
75	2	9	cipher	C	58	2	I	U	U	cipher_exact	Isolated letter
76	2	9	cipher	R	59	3	R	A	A	cipher_exact	Isolated letter; completes CHIHUAHUA 9/9 exact
77	2	10	clear	expect				expect	expect	clear	Page 2 line 10 clear
78	2	10	clear	return				return	return	clear	Page 2 line 10 clear
79	2	10	clear	twenty				twenty	twenty	clear	Page 2 line 10 clear
80	2	10	clear	fifth				fifth	fifth	clear	Page 2 line 10 clear
81	2	10	clear	all				all	all	clear	Page 2 line 10 clear
82	2	10	clear	well				well	well	clear	Page 2 line 10 clear (followed by period before Geo Q Cannon)
```

### Primary Scan Inventory (Church History Library, `CR 1 180`, Box 23, fd 33)

| File | Side | Dimensions | Bytes | SHA-256 |
|---|---|---|---:|---|
| `CR 1 180_b0023_f0033_00007.jpg` | Page 1 | `2525×1762` | 651,449 | `4990e04b0117f922fa4724f3b6c8be8f4ee0e50dd9b9ca8e9dcae0914364dcad` |
| `CR 1 180_b0023_f0033_00008.jpg` | Page 2 | `2532×1710` | 587,590 | `68c753403f07bf393f3a2d69a8e5cc1b82b717adddf55a37b86962d98db4781d` |

</details>
