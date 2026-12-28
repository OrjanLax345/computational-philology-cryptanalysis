# Cat #13088 — King Jan III Sobieski to Queen Marie-Casimire (1683-1684): Independent Verification, Null-Band Resolution, Sibling Witness (15 Oct 1683), and Audit of the 19 Nov 1683 Draft Reading

## Summary

This contribution provides an independent visual transcription, key verification, and adversarial audit of **Catalogue #13088** (King Jan III Sobieski to Queen Marie-Casimire, 19 November 1683 and 4 September 1684), together with a newly linked sibling letter in the same cipher from **15 October 1683**.

We explicitly credit **dbourdeau with Claude (Opus 5.6)** (23 December 2026 screening note in `catalogue.json`), who first recovered the 1684 readings (`le mareschal`, `starostine`) and recorded a tentative 1683 draft guess (`... honnestement s'en eloin[gner] du monde`) with two unread numbers while flagging that the draft needed a second reader.

### Verdict by Document

| Document | Witness | Tokens | Decoded / Null | Unread | Unmodified Whole Words Read | Classification |
|---|---|---:|---:|---:|---|---|
| **4 Sep 1684** (near Zhvanyets) | Helcel (1860) III.172*, pp. 428-429 | 22 (12 + 10) | 22 (100.0%) | 0 | **3 / 3** (`le`, `marechal` [alt `mareschal`], `starostine`) | **Read** |
| **19 Nov 1683** (Rimavska Sobota) | Raczynski (1823) pp. 179-180; Helcel (1860) III.166, p. 422; Acta Historica VI (1883) no. 318, p. 551 | 22 | 9 (40.9%) | 13 (2 nomenclator + 11 positions across 7 alphabet codes) | **0** complete enciphered words | **Decoded in part, not read** |
| **15 Oct 1683** (near Esztergom; newly linked sibling) | Raczynski (1823) p. 128; Helcel (1860) III.159, pp. 408-409; Acta Historica VI (1883) no. 276, p. 479 | 3 | 0 (0.0%) | 3 (`134`, `138`, `139`) | **0 / 3** personal nomenclator codes | **Sibling witness (unsolved codes)** |

## Key Findings

1. **Triple-witness visual verification of the printed scans (zero reliance on OCR):**
   - Full-resolution page images were inspected from **Raczynski (1823)** (pp. 128, 179-180), **Helcel (1860)** (pp. 407-409, 422, 428-429), and **Kluczycki / Acta Historica VI (1883)** (pp. 479, 549-551).
   - All three printed editions agree digit-for-digit on the 15 Oct 1683 codes (`134`, `138`, `139`) and all 22 numbers of 19 Nov 1683. Visual inspection caught an Internet Archive OCR error in Acta Historica VI p. 551 (Polish text), where token 15 (`16`) was mis-OCR'd as `10` (the printed ink is unambiguously `16` in both Polish and French columns, matching Raczynski 1823 and Helcel 1860).
2. **Newly linked 15 October 1683 sibling letter explaining cipher origin and codes `134`, `138`, `139`:**
   - In Helcel III.159 (pp. 408-409; Raczynski p. 128; Acta Historica VI no. 276, p. 479), Sobieski writes: *"Cyfre poslalem przez D'Aleraka, ale teraz czasu nie masz pisac; to tylko, ze **134** wszystkie rzeczy robi, jak za panszczyzne. On ne peut pas s'imaginer une chose semblable; et toujours avec **138**, avec **139** et les autres de meme etoffe."* ("I sent the cipher via d'Alerac, but now there is no time to write; only that **134** does everything as if it were forced labor. One cannot imagine such a thing; and always with **138**, with **139**, and the others of the same cloth.")
   - This independently establishes (a) when and how this cipher table was transmitted (via Francois-Paulin d'Alerac in mid-October 1683, with the court figure *la Mouche* noted right below as adept at ciphers) and (b) that `134` and `139` — the first two tokens of the 19 Nov 1683 passage — are **nomenclator codes for persons**, not letter homophones. Without the surviving nomenclator sheet, `134`, `138`, and `139` remain honestly unread.
3. **Resolution of the 4 September 1684 12-token passage (`le marechal` + `91-100` null band):**
   - Passage `1684-09-04_B` (10 tokens: `16. 38. 44. 86. 12. 72. 69. 19. 21. 34.`) decodes cleanly with zero conflicts to **`starostine`** (`"Kochany Nemuteneczku": c'est la starostine, ktora tak zowie son bien aime`).
   - Passage `1684-09-04_A` (`Z tem juz byl wczora chez la grive, 85. 14. 82. 44. 86. 14. 29. 74. 97. 100. 44. 43. mowiac imieniem drugich...`) contains **12 tokens**, whereas `le marechal` has 10 letters and `le mareschal` has 11.
   - Across all three passages, all 23 distinct alphabet tokens lie strictly inside **`12..86`** (leaving a 10-number gap `87..96`, probability `0.0027` on the prior `11..90` block; `0.0005` on the observed `12..86` span — post-hoc min..max span, illustrative only, not an a priori significance test — under uniform draws from `1..100`). The only two numbers in `91..100` are **`97` and `100`**, sitting adjacent to one another in the exact two surplus positions of `85(l) 14(e) 82(m) 44(a) 86(r) 14(e) 29(c) 74(h) [97=NULL] [100=NULL] 44(a) 43(l)` -> **`le marechal`** (matching Helcel's spelling `Marechal` 41x in Sobieski's letters). Because `29, 74, 97, 100` are singletons, the 1-null 17th-century spelling variant `le mareschal` (`29=s, 74=c, 97=h, 100=NULL`) cannot be ruled out and is recorded explicitly as an alternative.
4. **Why the 19 November 1683 passage cannot yet be classified as read (audit of the screening draft):**
   - The 19 Nov 1683 passage shares **7 distinct alphabet tokens** (`14, 16, 21, 38, 43, 82, 85`) with the 4 Sep 1684 passages (hypergeometric `p = 0.0054` on `11..90`), including the exact adjacent digrams `16, 38` (`st`) and `14, 82` (`em`), establishing the same underlying cipher key and yielding the partial unedited skeleton:
     `[134] [139] [50] [39] l [30] [60] [32] s t e m [57] [37] s [39] n e l [30] [50] [37] du monde`
   - However, the tentative 23 Dec 2026 draft reading (`... honnestement s'en eloin[gner] du monde`) **does not survive deterministic verification**:
     1. Aligning `s'en eloin` to tokens 15-22 (`16, 39, 21, 14, 43, 30, 50, 37`) forces `39=e`, `30=o`, `50=i`, `37=n`.
     2. Substituting those exact values back into tokens 3-14 (`50, 39, 85, 30, 60, 32, 16, 38, 14, 82, 57, 37`) yields `i e l o [60] [32] s t e m [57] n` — which leaves an unexplained leading `i e l` (since `85=l` from `le marechal`), lacks the `h` and second `n` of `honnestement`, **drops the final `t`** (`onestemen` before `16=s`), and truncates `eloigner` to the non-word `eloin` (missing 4 letters `gner`).
     3. Even ignoring the 1684 key completely, aligning `honnestement s'en eloin` to the 20 tokens violates internal token repeats on `39` and `30`.
   - Exhaustive search over all `24^4 = 331,776` single-letter assignments to the four repeated unknowns `(50, 39, 30, 37)` under 17th-century French and Polish 4-gram/5-gram models, clean French/Polish/Latin word-segmentation solvers, all 1-, 2-, and 3-null subsets, all single-position copyist-error replacements, and 1-to-3-character syllable decompositions produced **no clean, conflict-free reading** of the 20-token 1683 sequence.
   - Because all three printed editions descend from 19th-century copies (Bandtkie / Raczynski) of Sobieski's cursive manuscript (and Sobieski himself repeatedly remarked on errors in his enciphered letters), the 7 alphabet tokens unique to 19 Nov 1683 (`30, 32, 37, 39, 50, 57, 60`) and the 3 nomenclator codes (`134, 138, 139`) are left **honestly unread** pending inspection of the original manuscript or additional 1683-1684 cipher letters.

## Prior-Art Check

- **Repository check:** Searched `catalogue.json` and `targets/` — no prior target folder or completed write-up exists for Sobieski 1683-1684; `catalogue.json` Cat #13088 records the 23 Dec 2026 screening note credited above.
- **Printed editions verified directly:** Raczynski (1823), Helcel (1860), and Kluczycki / Acta Historica VI (1883) all print these passages undeciphered (Helcel explicitly footnotes *"nieodcyfrowane na oryginale"*, *"Cyfry nie zdecyfrowane"*, and *"Również niezdecyfrowane są listu tego cyfry"*).
- **Secondary literature checked via open web search:** Open searches covering Leszek Kukulski's *Listy do Marysienki* (1962/1970/1973; standard editions cover 1665-1683 and omit the 4 Sep 1684 letter; online Kukulski-derived text of 19 Nov 1683 ends before the cipher or leaves it unglossed), Zbigniew Wojcik, Michal Komaszynski, and Polish Wikisource found no published decipherment of the 15 Oct 1683, 19 Nov 1683, or 4 Sep 1684 numerical passages. Physical print copies of Kukulski (1962/1970), Wojcik, and Komaszynski were not consulted directly.

## Key Hygiene & Attestation Summary

- **Active key entries:** `18` (`0` zero-occurrence entries dropped/excluded).
- **Attestation split:** `18` active entries = **`9` attested `>= 2x`** (`14, 16, 21, 38, 43, 44, 82, 85, 86`) + **`9` singletons (`1x`)** (`12, 19, 29, 34, 69, 72, 74, 97, 100`).
- **Determinism / conflict check:** `0` conflicting code-to-value assignments (homophonic many-to-one mapping: `e` = `14, 34`; `l` = `43, 85`; `s` = `16, 72`; `t` = `38, 69`; `NULL` = `97, 100`).
- **Ciphertext-only status with respect to key material:** No contemporary key sheet is known; recovery uses the ciphertext together with the clear Polish/French epistolary context.

## Plaintext Readings and English Translations

### 1. Letter of 4 September 1684 (Helcel III.172*, pp. 428-429) — **Read (100%)**

- **Passage A (p. 428):**
  - Raw unedited decode: `lemarechal` (with `97, 100` = `NULL`; alt `lemareschal` with `100` = `NULL`)
  - Coherent text in context: *"Z tém już był wczora chez la grive, **le maréchal**, mówiąc imieniem drugich, że to już późno iść do Dunaju;"*
  - English translation: *"With that [argument], **the Marshal** was already yesterday at la grive's, speaking in the name of the others, that it is already too late to march to the Danube;"*
- **Passage B (pp. 428-429):**
  - Raw unedited decode: `starostine`
  - Coherent text in context: *"„Kochany Nemuteneczku“: c'est la **starostine**, która tak zowie son bien aimé."*
  - English translation: *"'Beloved Nemuteneczek': it is the **Starostine** [wife of a starosta], who calls her beloved thus."*

### 2. Letter of 19 November 1683 (Helcel III.166, p. 422; Raczynski 1823, pp. 179-180; Acta Historica VI no. 318, p. 551) — **Decoded in part, not read**

- Raw unedited decode: `[134][139][50][39]l[30][60][32]stem[57][37]s[39]nel[30][50][37]`
- In context: *"Posyłam tedy do niego P. Giżę, aby go zatrzymać gdzie na jedném miéjscu, dla prędszego skończenia. — **[134] [139] [50] [39] l [30] [60] [32] s t e m [57] [37] s [39] n e l [30] [50] [37]** du monde, o czém, da P. Bóg, ustnie."*
- English translation: *"I am therefore sending M. Giża to him, to detain him in one place for a quicker conclusion. — **[134] [139] [... unread French/ciphered clause, 20 alphabet-range tokens, 9 letters decoded]** of the world [or: troops/men], of which, God willing, in person."*

### 3. Newly Linked Sibling: Letter of 15 October 1683 (Helcel III.159, pp. 408-409; Raczynski 1823, p. 128; Acta Historica VI no. 276, p. 479) — **Unsolved nomenclator codes**

- In context: *"Cyfrę posłałem przez D'Aleraka, ale teraz czasu nie masz pisać; to tylko, że **[134]** wszystkie rzeczy robi, jak za pańszczyznę. On ne peut pas s'imaginer une chose semblable; et toujours avec **[138]**, avec **[139]** et les autres de même étoffe."*
- English translation: *"I sent the cipher via d'Alerac, but now there is no time to write; only that **[134]** does everything as if it were forced labor. One cannot imagine such a thing; and always with **[138]**, with **[139]**, and the others of the same cloth."*

## Inline Key and Token Tables

<details>
<summary>key.tsv (18 active entries: 9 >=2x + 9 singletons)</summary>

```tsv
code	value	kind	count_all	count_cat13088	fitted_in	confirmed_in	status	note
12	o	letter	1	1	1684-09-04_B	-	singleton	starostine[5]
14	e	letter	4	4	1684-09-04_A	1683-11-19	attested	le marechal[2,6]; confirmed in 1683-11-19[11,18] (stem, s_nel)
16	s	letter	3	3	1684-09-04_B	1683-11-19	attested	starostine[1]; confirmed in 1683-11-19[9,15] (digram 16,38=st)
19	i	letter	1	1	1684-09-04_B	-	singleton	starostine[8]
21	n	letter	2	2	1684-09-04_B	1683-11-19	attested	starostine[9]; confirmed in 1683-11-19[17] (s_nel)
29	c	letter	1	1	1684-09-04_A	-	singleton	le marechal[7] (2-null reading with 97,100=NULL; alt 's' under 1-null le mareschal)
34	e	letter	1	1	1684-09-04_B	-	singleton	starostine[10]; homophone of 14
38	t	letter	2	2	1684-09-04_B	1683-11-19	attested	starostine[2]; confirmed in 1683-11-19[10] (digram 16,38=st)
43	l	letter	2	2	1684-09-04_A	1683-11-19	attested	le marechal[12]; confirmed in 1683-11-19[19] (s_nel); homophone of 85
44	a	letter	3	3	1684-09-04_B	1684-09-04_A	attested	starostine[3]; confirmed in le marechal[4,11] (digram 44,86=ar)
69	t	letter	1	1	1684-09-04_B	-	singleton	starostine[7]; homophone of 38
72	s	letter	1	1	1684-09-04_B	-	singleton	starostine[6]; homophone of 16
74	h	letter	1	1	1684-09-04_A	-	singleton	le marechal[8] (2-null reading with 97,100=NULL; alt 'c' under 1-null le mareschal)
82	m	letter	2	2	1684-09-04_A	1683-11-19	attested	le marechal[3]; confirmed in 1683-11-19[12] (digram 14,82=em)
85	l	letter	2	2	1684-09-04_A	1683-11-19	attested	le marechal[1]; recurs in 1683-11-19[5]; homophone of 43
86	r	letter	2	2	1684-09-04_B	1684-09-04_A	attested	starostine[4]; confirmed in le marechal[5] (digram 44,86=ar)
97	NULL	null	1	1	1684-09-04_A	-	singleton	null band 91-100 in le marech[97,100]al (alt 'h' under 1-null le mareschal)
100	NULL	null	1	1	1684-09-04_A	-	singleton	null band 91-100 in le marech[97,100]al
```

</details>

<details>
<summary>tokens.tsv (47 tokens across 3 letters: 44 in Cat #13088 + 3 in 15 Oct 1683 sibling)</summary>

```tsv
passage_id	pos	code	decoded	kind	status
1683-10-15	1	134	[134]	nomenclator	unread
1683-10-15	2	138	[138]	nomenclator	unread
1683-10-15	3	139	[139]	nomenclator	unread
1683-11-19	1	134	[134]	nomenclator	unread
1683-11-19	2	139	[139]	nomenclator	unread
1683-11-19	3	50	[50]	letter_unread	unread
1683-11-19	4	39	[39]	letter_unread	unread
1683-11-19	5	85	l	letter	decoded
1683-11-19	6	30	[30]	letter_unread	unread
1683-11-19	7	60	[60]	letter_unread	unread
1683-11-19	8	32	[32]	letter_unread	unread
1683-11-19	9	16	s	letter	decoded
1683-11-19	10	38	t	letter	decoded
1683-11-19	11	14	e	letter	decoded
1683-11-19	12	82	m	letter	decoded
1683-11-19	13	57	[57]	letter_unread	unread
1683-11-19	14	37	[37]	letter_unread	unread
1683-11-19	15	16	s	letter	decoded
1683-11-19	16	39	[39]	letter_unread	unread
1683-11-19	17	21	n	letter	decoded
1683-11-19	18	14	e	letter	decoded
1683-11-19	19	43	l	letter	decoded
1683-11-19	20	30	[30]	letter_unread	unread
1683-11-19	21	50	[50]	letter_unread	unread
1683-11-19	22	37	[37]	letter_unread	unread
1684-09-04_A	1	85	l	letter	decoded
1684-09-04_A	2	14	e	letter	decoded
1684-09-04_A	3	82	m	letter	decoded
1684-09-04_A	4	44	a	letter	decoded
1684-09-04_A	5	86	r	letter	decoded
1684-09-04_A	6	14	e	letter	decoded
1684-09-04_A	7	29	c	letter	decoded
1684-09-04_A	8	74	h	letter	decoded
1684-09-04_A	9	97	[NULL]	null	null
1684-09-04_A	10	100	[NULL]	null	null
1684-09-04_A	11	44	a	letter	decoded
1684-09-04_A	12	43	l	letter	decoded
1684-09-04_B	1	16	s	letter	decoded
1684-09-04_B	2	38	t	letter	decoded
1684-09-04_B	3	44	a	letter	decoded
1684-09-04_B	4	86	r	letter	decoded
1684-09-04_B	5	12	o	letter	decoded
1684-09-04_B	6	72	s	letter	decoded
1684-09-04_B	7	69	t	letter	decoded
1684-09-04_B	8	19	i	letter	decoded
1684-09-04_B	9	21	n	letter	decoded
1684-09-04_B	10	34	e	letter	decoded
```

</details>

## License

Scoped MIT License — Copyright (c) 2026 Vincent Johansson, assisted by Google Gemini (via Google Antigravity). Applies only to original transcriptions, key tables, analysis, metadata, and verification code; underlying digitized archival/printed edition scans (Raczynski 1823, Helcel 1860, Kluczycki / *Acta Historica VI* 1883) are expressly excluded and not redistributed.
