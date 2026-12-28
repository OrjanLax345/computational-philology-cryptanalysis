# Catalogue #13060: Complete 82/82 Reading of W. H. Hooper to William Jennings (22 Feb 1882, CHL `CR 1 180`, Box 23, fd 11) — Continuous `SEVENTEEN` Vigenere Key, Resolution of Closing `vs` Group & Contemporary Journal Corroboration

- **Catalogue entry:** `#13060` — W. H. Hooper to William Jennings, cipher telegram on the Edmunds bill, 22 February 1882 (`cls: A`)
- **Archival source:** Church History Library, Salt Lake City, **`CR 1 180`, Box 23, fd 11** (`CR 1 180_b0023_f0011_00051.jpg` recto; `00052.jpg` blank verso), [digital catalogue asset](https://catalog.churchofjesuschrist.org/assets/2b0f489a-c9f1-4ccc-9e73-7abda7290ff4/0/0?lang=eng)
- **Correspondents & date:** **William H. Hooper** (former Utah territorial delegate, writing from Washington, D.C.) to **William Jennings**, care of **L. John Nuttall** (Salt Lake City), dated **22 February 1882**, received **23 February 1882** at `10x4 a`
- **Prior work credited:** **dbourdeau** (21 December 2026 screening draft recorded in `catalogue.json` `key_held`), who recovered the repeating keyword **`seventeen`** and read the opening passage (*"Harsh legislation foregone conclusion. If possible have a few men li[ke] Rawlins, Jim Sharp …"*), leaving the closing group unsettled.
- **Prior-art check (Church Historian's Press):** Checked the online edition of *The Journal of George Q. Cannon* for February 1882 (`churchhistorianspress.org/george-q-cannon/1880s/1882/02-1882`). Cannon's entry for **Wednesday, 22 February 1882** explicitly mentions the dispatch (*"Bro. Hooper sent a dispatch in cipher to Bro. Jennings suggesting names of the kind of men who ought to come here to endeavor to soften legislation"*) **without printing its text or key**. Both the ciphertext reading and key remain unpublished there.
- **Result:** **Complete 82/82 (`100.0%`) continuous bare-ink Vigenere reading** under repeating keyword **`SEVENTEEN`** (length 9, standard `A=0`, `P = (C - K) mod 26`, 0 phase breaks, 0 slips; **16/16 = `100.0%` exact unmodified received whole cipher words**). Resolving the two letters `vs` after `Shearman` as cipher (`v-T=C`, `s-E=O`) settles the entire closing passage cleanly to **`COME DOWN SEE MUTUAL FRIEND`**.
- **Attribution:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — MIT License (scoped to original transcriptions, tables, verification script, and commentary; CHL scans excluded).

---

## Complete Decipherment (82/82 Cipher Letters Exact)

**Verbatim bare ink (`CR 1 180_b0023_f0011_00051.jpg`):**
> `ZemwuEiKvKpvxvhrjbjiBsaxg`
> `sauppwvhrmshsnwvupiu`
> `szzEsxaqrfpdor Rawlins`
> `Jim Sharp Groo Grande Young Riter`
> `James Little [Dusenberry (inked out)] Crismon`
> `Shearman vs QrvsrrFxIq`
> `HLYvpsKmIaV answer`
> `W H Hooper.`

**Raw unedited interleaved decode:**
> `HARSHLEGISLATIONFOREGONECONCLUSIONIFPOSSIBLEHAVEAFEWMENLIKE` `Rawlins Jim Sharp Groo Grande Young Riter James Little [Dusenberry (crossed out)] Crismon Shearman` `COMEDOWNSEEMUTUALFRIEND` `answer`

**Cleaned reading:**
> **"Harsh legislation foregone conclusion. If possible have a few men like Rawlins, Jim Sharp, Groo, Grande Young, Riter, James Little, [Dusenberry (crossed out)], Crismon, Shearman come down see mutual friend. Answer."** — *W. H. Hooper*

---

## Key Visual & Paleographic Findings (4x Native-Resolution Audit)

1. **Resolution of the unsettled closing group (`vs` = cipher `CO`, not plaintext "versus"):**
   - Part 1 contains **59 cipher letters** (`off=0 → 5`, ending on key index 4 = `N`, next key letter index 5 = `T`).
   - Immediately after clear `Shearman`, the two lowercase letters **`vs`** are separated by a slight space from `QrvsrrFxIq`, making them resemble the abbreviation "vs." ("versus"). Treating **`vs`** as cipher letters at key offset 5 (`T, E`) decrypts `v - T = C`, `s - E = O`, followed seamlessly by `QrvsrrFxIq` (`MEDOWNSEEM`) and `HLYvpsKmIaV` (`UTUALFRIEND`) — **23/23 exact** with zero phase breaks: **`COME DOWN SEE MUTUAL FRIEND`**.
2. **Header & address verification:**
   - The address line reads **`To Wm Jennings / Care L- John Nuttall`** (using a large cursive capital **`L`** with a dash for L. John Nuttall, President John Taylor's private secretary, rather than "Care of John Nuttall").
   - Header check line reads `15 Bo 32 paid 38 night cipher rate`; received line reads `S Lake 23 10x4 a`.
3. **Proper names & inked-over deletion:**
   - **`Grande Young`**: bare ink clearly spells `Grande` with a trailing `-e` before `Young`, referring to Salt Lake attorney **Le Grand Young** (whom Cannon wrote to earlier that month on 10 Feb 1882 alongside `W. H. Shearman`).
   - **`Dusenberry`**: heavily blotted/inked out horizontally on Line 5 between `James Little` and `Crismon`, but the underlying cursive letters **`Dusenberry`** remain legible at 4x magnification (Warren N. Dusenberry of Provo).
   - The named group comprises prominent Utah business, civic, and non-polygamist figures (Joseph L. Rawlins, James Sharp, Byron Groo, Le Grand Young, William W. Riter, James A. Little, Charles Crismon, William H. Shearman) — matching Cannon's 22 Feb 1882 journal observation that Hooper sought non-polygamist business leaders to travel to Washington and lobby to soften the pending Edmunds bill (enacted 22 March 1882).
4. **Blank verso confirmed:** `CR 1 180_b0023_f0011_00052.jpg` (`1736×2545`, 502,888 bytes) shows only paper reverse and faint recto ink show-through, with no endorsements or decipherment notes.

---

<details>
<summary>Inline <code>key.tsv</code>, <code>tokens.tsv</code>, and archival scan hashes</summary>

### `key.tsv` (9 active key positions of `SEVENTEEN`, 0 unused; 82 cipher letters total)

```tsv
key_index	key_letter	shift	occurrences	cipher_positions	status
0	S	18	10	0,9,18,27,36,45,54,63,72,81	attested_ge_2
1	E	4	9	1,10,19,28,37,46,55,64,73	attested_ge_2
2	V	21	9	2,11,20,29,38,47,56,65,74	attested_ge_2
3	E	4	9	3,12,21,30,39,48,57,66,75	attested_ge_2
4	N	13	9	4,13,22,31,40,49,58,67,76	attested_ge_2
5	T	19	9	5,14,23,32,41,50,59,68,77	attested_ge_2
6	E	4	9	6,15,24,33,42,51,60,69,78	attested_ge_2
7	E	4	9	7,16,25,34,43,52,61,70,79	attested_ge_2
8	N	13	9	8,17,26,35,44,53,62,71,80	attested_ge_2
```

### `tokens.tsv` (19 body rows: 6 cipher runs + 12 active clear words [11 middle names + closing `answer`] + 1 deleted clear word)

```tsv
seq	page	line	token_type	raw_ink	cipher_start_idx	key_offset	key_slice	raw_decoded	intended_reading	status	notes
1	1	1	cipher	ZemwuEiKvKpvxvhrjbjiBsaxg	0	0	SEVENTEENSEVENTEENSEVENTE	HARSHLEGISLATIONFOREGONEC	HARSHLEGISLATIONFOREGONEC	cipher_exact	Line 1 cipher run (25 letters, key off=0->7); bare ink verified at 4x
2	1	2	cipher	sauppwvhrmshsnwvupiu	25	7	ENSEVENTEENSEVENTEEN	ONCLUSIONIFPOSSIBLEH	ONCLUSIONIFPOSSIBLEH	cipher_exact	Line 2 cipher run (20 letters, key off=7->0); bare ink verified at 4x
3	1	3	cipher	szzEsxaqrfpdor	45	0	SEVENTEENSEVEN	AVEAFEWMENLIKE	AVEAFEWMENLIKE	cipher_exact	Line 3 cipher run (14 letters, key off=0->5); bare ink verified at 4x
4	1	3	clear	Rawlins				Rawlins	Rawlins	clear	Clear surname (Joseph L. Rawlins)
5	1	4	clear	Jim				Jim	Jim	clear	Clear given name (James Sharp)
6	1	4	clear	Sharp				Sharp	Sharp	clear	Clear surname (James Sharp)
7	1	4	clear	Groo				Groo	Groo	clear	Clear surname (Byron Groo)
8	1	4	clear	Grande				Grande	Grande	clear	Clear name in ink with final -e (Le Grand Young)
9	1	4	clear	Young				Young	Young	clear	Clear surname (Le Grand Young)
10	1	4	clear	Riter				Riter	Riter	clear	Clear surname (William W. Riter)
11	1	5	clear	James				James	James	clear	Clear given name (James A. Little)
12	1	5	clear	Little				Little	Little	clear	Clear surname (James A. Little)
13	1	5	clear_deleted	Dusenberry				Dusenberry	[deleted: Dusenberry]	clear_deleted	Inked/blotted out in manuscript; legible at 4x (Warren N. Dusenberry)
14	1	5	clear	Crismon				Crismon	Crismon	clear	Clear surname (Charles Crismon)
15	1	6	clear	Shearman				Shearman	Shearman	clear	Clear surname (William H. Shearman)
16	1	6	cipher	vs	59	5	TE	CO	CO	cipher_exact	2 cipher letters (not plaintext 'versus'); continues key at off=5 (TE->CO)
17	1	6	cipher	QrvsrrFxIq	61	7	ENSEVENTEE	MEDOWNSEEM	MEDOWNSEEM	cipher_exact	Line 6 cipher run (10 letters, key off=7->8); Spencerian capital I before q
18	1	7	cipher	HLYvpsKmIaV	71	8	NSEVENTEENS	UTUALFRIEND	UTUALFRIEND	cipher_exact	Line 7 cipher run (11 letters, key off=8->1); bare ink verified at 4x
19	1	7	clear	answer				answer	answer	clear	Clear closing word before signature W H Hooper
```

### Primary Scan Inventory (Church History Library, `CR 1 180`, Box 23, fd 11)

| File | Side | Dimensions | Bytes | SHA-256 |
|---|---|---|---:|---|
| `CR 1 180_b0023_f0011_00051.jpg` | Recto | `1723×2551` | 668,814 | `eff4d4311137f406dba1639185b667c832b59a0b7342493c0d0846fd6003648b` |
| `CR 1 180_b0023_f0011_00052.jpg` | Blank verso | `1736×2545` | 502,888 | `b12d5032026ff018566b2a251f61cbd6a04181758ff6db21744b8004a23c2a71` |

</details>
