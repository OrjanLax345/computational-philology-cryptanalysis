# Solution: catalogue 13096 — Sevastopol to Moscow radiogram no. 118/12/ch on moving guncotton (3 January 1921, keyword `СНАРЯД`)

**Attribution:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity)
**Target:** **Catalogue #13096** — Central Military Archive of Poland (CAW-WBH), Warsaw, NDWP Division II, `I.301.8.665`, part 2, PDF pp. 65–66 (stamped ff. `204–205`, pencil `176–177`; archive scan `I_301_8_665_2.pdf`, SHA-256 `cf2d7ac543882ab85e16f0b039cf23ac707806258f6d71da48d5b456e72e0e1c`).

**Openness, prior work & credit:**
- **Open on `dbourdeau/cyphersolver`** (`catalogue.json`: `id: 13096`, `counted: true`, `verdict: "open"`). No prior printed edition or DECODE / Cryptiana record is known.
- **Explicit credit to `dbourdeau`'s screening note (23 Dec 2026, vetted 27 Dec 2026 in `catalogue.json`):** `dbourdeau` first identified the keyword **`СНАРЯД`** from the clear-text header during source screening, matched the alternating additives `128732` and `237821` from `targets/dubinushka1920` and `targets/moskva1920` (Polish cipher bureau table rule from CAW-WBH `I.301.8.631` pt. 1, PDF p. 80), and noted a preliminary unwritten draft reading of Insertions 3 and 4 (`"опасно[с]ти при [пер]евозке пироксилина"`, `"активных действий против ни[х]"`).
- **What this full write-up adds and verifies:**
  1. Complete bare-ink paleographic audit of all **28** received cipher groups (**27** six-figure groups + **1** five-figure group `23073`, correcting the earlier 27-group count that omitted `23073`) and the full surrounding Polish-transliterated clear Russian text (header, routing stamps, `B. Pilny. S. Tajne`, `st. szer. Tokarski`, Russian Morse `x = ь` and `ch = ш`, and the `- przeszkoda -` radio-interference gap).
  2. Identification of the **literal-`33` end-of-insertion two-digit filler rule** (generalizing `targets/dubinushka1920`'s `3333` one-letter filler): every one of the 4 cipher insertions has length congruent to `2 (mod 3)` letters and closes with a 2-letter group adding only the first 4 digits of the additive plus literal unadded `33`. This resolves Insertion 1 (`B1.1–B1.4`: `в Сев[а]ст[опо]ле`, removing the spurious trailing `к` from `460633`), Insertion 2 (`B2.1–B2.4`: `пе[р]ексилина`, removing the spurious trailing `к` from `339833`), the 5-digit group `B4.5` (`23073` = truncated `23073[3]` = `на` + `3[3]`), and Insertion 4's closing group `B6.6` (`350783` vs. expected `250733` = `ка` + `33`, finishing `противни[ка]` rather than `против ни[х]`).
  3. Direct confirmation of the **per-insertion reset to additive `A`** via the Insertion 3 → 4 transition (odd-length Insertion 3 has 11 groups ending on `A`; resetting to `A` on `B5.1` yields `8/9` valid groups in Insertion 4 vs. `2/9` gibberish without reset).
  4. Honest strict bare-ink classification (**decoded**, not a 100% noise-free reading) with exact unmodified received whole cipher word counts, separated raw vs. editorial readings, and a standalone zero-dependency stdlib verifier.

---

## Cipher System Worked Out

- **Keyword:** **`СНАРЯД`** (visible in clear text on p. 65 line 3 inside `snarkasnaräd`, boxed in blue pencil by the Polish cipher bureau).
- **Alphabet & table construction (29 letters):** Russian `а–я` excluding `ё, й, ъ, э` (`й` folded to `и`), in the authentic Polish cipher bureau traditional order (`ь` before `ы`: `абвгдежзиклмнопрстуфхцчшщьыюя`), matching `targets/dubinushka1920` (`29/29`) and `targets/moskva1920` (`29/29`). Write `СНАРЯД` across 6 columns followed by the remaining unused letters in alphabetical order; number columns alternately from the left downward and from the right upward (col 1 down `01–05`, col 6 up `06–09`, col 2 down `10–14`, col 5 up `15–19`, col 3 down `20–24`, col 4 up `25–29`):

```text
col1↓  col2↓  col3↓  col4↑  col5↑  col6↑
с:01   н:10   а:20   р:29   я:19   д:09
б:02   в:11   г:21   е:28   ж:18   з:08
и:03   к:12   л:22   м:27   о:17   п:07
т:04   у:13   ф:23   х:26   ц:16   ч:06
ш:05   щ:14   ь:24   ы:25   ю:15
```

- **Additives (mod 1,000,000):** `A = 128732`, `B = 237821`, alternating `A, B, A, B, …`, **resetting to `A` at the start of each of the 4 cipher insertions** and continuing across line/page wraps inside Insertions 3 and 4.
- **Literal-`33` end-of-insertion filler rule:** When an insertion ends with 2 letters (`xx yy`), the clerk adds the first 4 digits of the current additive (`1287` for `A`, `2378` for `B`) to `xxyy` and appends literal `33` unadded:
  - `B1.4` (`460633`, `B`): `4606 - 2378 = 22 28` (`ле`) + `33`
  - `B2.4` (`339833`, `B`): `3398 - 2378 = 10 20` (`на`) + `33`
  - `B4.5` (`23073`, `A`, 5 digits): `2307 - 1287 = 10 20` (`на`) + `3[3]` (final `3` dropped in transmission/copying)
  - `B6.6` (`350783`, `A`): expected `ка` (`12 20`) + `1287` + `33` = `250733` (see slips table below: `22:л` sits immediately beside `12:к` in row 3 of the `СНАРЯД` grid, and `8` replaces `3` in `33`).

---

## Visual Bare-Ink Audit, Word Counts & Statistical Checks

All **28** cipher groups (`27` six-figure + `1` five-figure `23073`) were audited at 2×–4× native resolution directly on the CAW-WBH archival scans (`I_301_8_665_2.pdf`, pp. 65–66). Every crisp telegraph/clerk slip is kept verbatim in `groups.tsv` and never normalized:

- **Valid six-figure groups (all 3 pairs in `01–29` on raw subtraction):** **`23 / 27` (`85.2%`)**; **`77 / 81` (`95.1%`)** individual pairs in `01–29`. (Sensitivity check: if the clerk-corrected overwritten digit 2 of `B3.1` [`299452`, `9` over `4`] is read as its underlying `4` [`249452` → `12 07 20` `кпа`], the valid counts remain **`23 / 27`** groups and **`77 / 81`** pairs.)
- **Phase-reset ablation (Insertion 3 → 4):** Without resetting to `A` at Insertion 4 after odd-length Insertion 3 (`11` groups ending on `A`), valid six-figure groups drop from **`23 / 27`** to **`17 / 27`** (`68 / 81` pairs), and Insertion 4 collapses from **`8 / 9`** readable Russian groups to **`2 / 9`** gibberish.
- **Zero-fitted-parameter statistical checks:**
  - Analytical binomial probability under uniform null: `P(>= 23/27 groups in 01–29 | p = 0.29^3) = 1.284e-33`; `P(>= 77/81 pairs in 01–29 | p = 0.29) = 1.737e-36`.
  - Monte Carlo random additive pairs (`N = 10,000`, `seed = 13096`): max random valid groups = `12/27` (`0/10,000` `>= 23`), max random in-range pairs = `62/81` (`0/10,000` `>= 77`).
  - Monte Carlo random 29-letter table permutations on Russian unigram log-likelihood across the `77` in-range filler-aware pairs (`N = 10,000`, `seed = 13097`): `СНАРЯД` = `-2.8956` vs. null `-3.7698 +/- 0.2151` (**`z = +4.06`, `0/10,000`**).
- **Key attestation (`key.tsv`, `0` unused entries):** **`17` active entries = `14` attested `>= 2×` + `3` singletons (`1×`: `18:ж` [in raw slip `B3.5`], `25:ы` [in `B5.3`], `26:х` [in `B5.3`])** across `77` filler-aware in-range letter pairs. The `12` remaining letters generated by the `СНАРЯД` rule (`02:б, 05:ш, 06:ч, 13:у, 14:щ, 15:ю, 16:ц, 19:я, 21:г, 23:ф, 24:ь, 27:м`) do not occur in this short message and are omitted from `key.tsv`.
- **Exact unmodified received whole cipher words (`4 / 10`, both letter-exact AND clean-group-only):**
  1. `в` (Ins 1, `B1.1`) — **exact unmodified**
  2. `севстод[47]ле` (*Севастополе*, Ins 1, `B1.1–B1.4`) — damaged (`а` omitted; `B1.3` out-of-range `47`, `д` for `п`)
  3. `пе[37]ексилина` (*пироксилина*, Ins 2, `B2.1–B2.4`) — damaged (`B2.1` out-of-range `37`) + phonetic spelling
  4. `опасно[81]ти` (*опасности*, Ins 3, `B3.1–B3.3`) — damaged (`B3.3` out-of-range `81`)
  5. `при` (Ins 3, `B3.4`) — **exact unmodified**
  6. `зжревозке` (*перевозке*, Ins 3, `B3.5–B4.1`) — damaged (`B3.5` transposition `210561`)
  7. `пирекселина` (*пироксилина*, Ins 3, `B4.2–B4.5`) — damaged (`B4.5` truncated 5-digit `23073`) + phonetic spelling
  8. `активных` (*активных*, Ins 4, `B5.1–B5.3`) — **exact unmodified** (clean groups `B5.1–B5.3`; under the authentic `ь`-before-`ы` `СНАРЯД` table, `25 = ы` in `B5.3` `381341 → 25 26 09 = ыхд`)
  9. `деиствии` (*действий*, Ins 4, `B5.3–B6.3`) — **exact unmodified** across all 8 pairs and all containing clean groups under the 29-letter `й→и` alphabet (`09 28 03 01 04 11 03 03`)
  10. `противнила[51]` (*противника*, Ins 4, `B6.3–B6.6`) — damaged (`B6.6` `350783` → `ла[51]`)

---

## Documented Bare-Ink Slips & Anomalies (Not Normalized in Raw Transcription)

| Group | Location | Bare Ink | Add | Raw Decode | Explanation / Editorial Repair |
|---|---|---|---|---|---|
| `B1.3` | `p65 L04` | `299679` | `A` | `17 09 47` (`од[47]`) | Crisp bare ink; expected `опо` = `170717 + A = 299449` (`09:д` shares col 6 with `07:п`; `7` for `4` in digit 5). |
| `B1.4` | `p65 L04` | `460633` | `B` | `22 28 [33]` (`ле`) | End-of-insertion literal `33` filler (`4606 - 2378 = 2228`; naive 6d subtraction yields spurious `12:к`). |
| `B2.1` | `p65 L05` | `201569` | `A` | `07 28 37` (`пе[37]`) | Crisp bare-ink 1-digit slip (`9` for `1`) for `201561` → `07 28 29` (`пер`). |
| `B2.4` | `p65 L05` | `339833` | `B` | `10 20 [33]` (`на`) | End-of-insertion literal `33` filler (`3398 - 2378 = 1020`; naive 6d subtraction yields spurious `12:к`). |
| `B3.1` | `p65 L08` | `299452` | `A` | `17 07 20` (`опа`) | Overwritten 2nd digit: clerk corrected initial `4` to bold `9` (`299452` → `опа`; underlying `249452` → `кпа`). |
| `B3.3` | `p65 L08` | `939135` | `A` | `81 04 03` (`[81]ти`) | Crisp bare-ink 1-digit slip (`9` for `1`) for `139135` → `01 04 03` (`сти`). |
| `B3.5` | `p65 L08` | `210561` | `A` | `08 18 29` (`зжр`) | Crisp bare-ink adjacent-digit transposition (`10` for `01`) of `201561` → `07 28 29` (`пер`). |
| `B4.5` | `p65 L09` | `23073` | `A` | `10 20 [3]` (`на`) | Crisp 5-digit group followed by period; missing final `3` of literal `33` filler (`2307 - 1287 = 1020`, full `23073[3]`). |
| `B6.6` | `p66 L01` | `350783` | `A` | `22 20 51` (`ла[51]`) | Crisp bare ink; expected `ка` + literal `33` = `1220 + 1287` + `33` = `250733` (`22:л` is horizontally adjacent to `12:к` in row 3 of `СНАРЯД` grid, plus `8` for `3` in filler `33`). |

---

## Raw Decode vs. Full Clear-Text Context, Cleaned Reading & Translation

- **Raw bare-ink insertion decodes (literal-`33` end filler applied):**
  - Ins 1 (`p65 L04`): `всевстод[47]ле`
  - Ins 2 (`p65 L05`): `пе[37]ексилина`
  - Ins 3 (`p65 L08–L09`): `опасно[81]типризжревозкепирекселина`
  - Ins 4 (`p65 L12–p66 L01`): `активныхдеиствиипротивнила[51]`
- **Full cleaned Russian reading (cipher insertions in `«…»`, editorial repairs in `[brackets]`):**
  Срочно секретно. Москва Чус[ч?]реском. Взрывн[ых] снар[ядов] (снаряд) тчк. «В Сев[а]ст[опо]ле» и[ме]ется бол[ь]шо[е] количество «пе[р]ексилина» [пироксилина], от использования которого Мор[ве]д от-казыв[ает]ся категорически тчк. В виду б[о]л[ь]шой «опасно[с]ти при [пер]евозке пирекселина» [пироксилина], благодаря до[л]го[го?] пре[бы]вания [обзнаблив...ия?] тчк. Морвед [п]редпол[агает] [— помеха / przeszkoda —] [содеуно?] в случае «активных деиствии противни[ка]» тчк. Севастополь, 3 января 1921 года № 118/12/х. Предкрымчрезком[...] Володин. Зашифровал Никюден.
- **English translation:**
  Urgent, secret. Moscow, [Chus-chrezkom / Cheka supply authority]. Explosives / shells (keyword: SNARYAD [shell]). Period. In Sevastopol there is a large quantity of guncotton (pyroxylin), which the Naval Department [Morved] categorically refuses to use. Period. In view of the great danger in transporting the guncotton, owing to prolonged storage [Morse-garbled clear text]. Period. The Naval Department proposes [— radio interference —] [garbled word] in the event of active operations by the enemy. Period. Sevastopol, 3 January 1921, no. 118/12/kh. Chairman of the Crimean Cheka [...] Volodin. Enciphered by Nikyuden. [Polish intercept service footer: Station No. 11, 3 January, 23:00, Senior Private Tokarski.]
- **Paleographic note on surrounding clear text:** The Polish intercept form (`2. Sekcja 1. Pluton Kompanji Radjotelegraficznej Nr 1, Stacja Nr 11`, routed to `Nacz. Dow. W. P. sekcja szyfr. oddz. II` and `Dow. 6 armji oddz. II Oficer szyfr.`, marked in red `B. Pilny. S. Tajne`, received 3 January 23:00 by `st. szer. Tokarski`, stamped `WYDANO` 4/I 12:50) transliterates Russian Morse systematically with `ä = я`, `ü = ю`, `ć = ч`, `ch = ш` (`zachifrował` = *зашифровал*, `borxchot` = *большое*), and `x = ь` (Russian Morse `-..-` = International `X`: `sewastopolx` = *Севастополь*, `borxchot` = *большое*, `dorxohoj` = *большой*). Line 11 records explicit radio interference (`- przeszkoda -`) interrupting the Naval Department's proposal before Insertion 4.

---

<details>
<summary>Inline key.tsv (17 active attested entries = 14 >= 2x + 3 singletons 1x; 0 unused; SHA-256 a1725086b45b28e57c9faeb889d77c7ab4c2afa84deb616d75642cdf03224fa9)</summary>

```tsv
pair	letter	raw_count	grid_row	grid_col	status	note
01	с	6	1	1	attested_ge2	in-range letter pair in raw stream
03	и	12	3	1	attested_ge2	in-range letter pair in raw stream
04	т	5	4	1	attested_ge2	in-range letter pair in raw stream
07	п	5	3	6	attested_ge2	in-range letter pair in raw stream
08	з	2	2	6	attested_ge2	in-range letter pair in raw stream
09	д	2	1	6	attested_ge2	in-range letter pair in raw stream
10	н	5	1	2	attested_ge2	in-range letter pair in raw stream
11	в	6	2	2	attested_ge2	in-range letter pair in raw stream
12	к	4	3	2	attested_ge2	in-range letter pair in raw stream
17	о	5	3	5	attested_ge2	in-range letter pair in raw stream
18	ж	1	2	5	singleton_1x	occurs only inside bare-ink transposition slip B3.5 (210561)
20	а	5	1	3	attested_ge2	in-range letter pair in raw stream
22	л	4	3	3	attested_ge2	in-range letter pair in raw stream
25	ы	1	5	4	singleton_1x	genuine letter in B5.3 (активных)
26	х	1	4	4	singleton_1x	genuine letter in B5.3 (активных)
28	е	9	2	4	attested_ge2	in-range letter pair in raw stream
29	р	4	1	4	attested_ge2	in-range letter pair in raw stream
```
</details>

<details>
<summary>Inline groups.tsv (all 28 bare-ink cipher groups across 4 insertions; SHA-256 ec6de9634ba9bc20e23741382a99064d8123f7cff00e56881071d09b0164d8ed)</summary>

```tsv
group_id	insertion	page	line	raw_cipher	additive_id	additive	raw_diff_mod1e6	raw_pairs	raw_plaintext	in_range_all	filler_rule	editorial_note
B1.1	1	p65	L04	238860	A	128732	110128	11 01 28	все	Y	none	
B1.2	1	p65	L04	347925	B	237821	110104	11 01 04	вст	Y	none	Encipherer omitted 'а' in 'в Сев[а]ст[опо]ле'
B1.3	1	p65	L04	299679	A	128732	170947	17 09 47	од[47]	N	none	Out-of-range pair 47; bare ink crisp 299679; expected 'опо' = 170717+A = 299449 (same-col 09:д vs 07:п and 7 for 4)
B1.4	1	p65	L04	460633	B	237821	222812	22 28 [33:filler]	ле	Y	literal_33_end_filler	End-of-insertion literal '33' two-digit filler (4606-2378=2228='ле' + '33'; naive 6d subtraction gives spurious 'к' from 33-21=12)
B2.1	2	p65	L05	201569	A	128732	072837	07 28 37	пе[37]	N	none	Out-of-range pair 37; bare ink crisp 201569; 1-digit slip for 201561 -> 072829 ('пер')
B2.2	2	p65	L05	519022	B	237821	281201	28 12 01	екс	Y	none	Phonetic 'екс' in 'пе[р]ексилина' (matches B4.3 independently)
B2.3	2	p65	L05	160935	A	128732	032203	03 22 03	или	Y	none	
B2.4	2	p65	L05	339833	B	237821	102012	10 20 [33:filler]	на	Y	literal_33_end_filler	End-of-insertion literal '33' two-digit filler (3398-2378=1020='на' + '33'; naive 6d subtraction gives spurious 'к' from 33-21=12)
B3.1	3	p65	L08	299452	A	128732	170720	17 07 20	опа	Y	none	Clerk-corrected bare ink '9' overwritten over '4' (299452 -> 'опа'; underlying 249452 -> 120720 'кпа')
B3.2	3	p65	L08	248838	B	237821	011017	01 10 17	сно	Y	none	
B3.3	3	p65	L08	939135	A	128732	810403	81 04 03	[81]ти	N	none	Out-of-range pair 81; bare ink crisp 939135; 1-digit slip (9 for 1) for 139135 -> 010403 ('сти')
B3.4	3	p65	L08	310724	B	237821	072903	07 29 03	при	Y	none	Exact unmodified whole cipher word 'при'
B3.5	3	p65	L08	210561	A	128732	081829	08 18 29	зжр	Y	none	In-range bare-ink adjacent-digit transposition (10 for 01) of 201561 -> 072829 ('пер')
B3.6	3	p65	L08	518938	B	237821	281117	28 11 17	ево	Y	none	
B4.1	3	p65	L09	209960	A	128732	081228	08 12 28	зке	Y	none	
B4.2	3	p65	L09	308150	B	237821	070329	07 03 29	пир	Y	none	
B4.3	3	p65	L09	409933	A	128732	281201	28 12 01	екс	Y	none	Internal group (not end filler): 33-32=01='с'; phonetic 'екс' in 'пирекселина'
B4.4	3	p65	L09	520024	B	237821	282203	28 22 03	ели	Y	none	
B4.5	3	p65	L09	23073	A	128732	N/A (5-digit)	10 20 [3:trunc_filler]	на	5d	truncated_33_end_filler	5-digit truncated end group (followed by period): 2307-1287=1020='на' + truncated literal '3[3]' filler (23073[3])
B5.1	4	p65	L12	329936	A	128732	201204	20 12 04	акт	Y	none	Resets to A after odd-length Insertion 3 (11 groups ending on A)
B5.2	4	p65	L12	268931	B	237821	031110	03 11 10	ивн	Y	none	
B5.3	4	p65	L12	381341	A	128732	252609	25 26 09	ыхд	Y	none	
B6.1	4	p66	L01	518122	B	237821	280301	28 03 01	еис	Y	none	
B6.2	4	p66	L01	169835	A	128732	041103	04 11 03	тви	Y	none	
B6.3	4	p66	L01	268550	B	237821	030729	03 07 29	ипр	Y	none	
B6.4	4	p66	L01	299135	A	128732	170403	17 04 03	оти	Y	none	
B6.5	4	p66	L01	348824	B	237821	111003	11 10 03	вни	Y	none	
B6.6	4	p66	L01	350783	A	128732	222051	22 20 51	ла[51]	N	none	Out-of-range pair 51; bare ink crisp 350783; expected 'ка'+filler '33' = 1220+1287+'33' = 250733 (adjacent table cell 22:л for 12:к + 8 for 3)
```
</details>

<details>
<summary>Verbatim bare-ink intercept transcript (CAW-WBH I.301.8.665 pt. 2, PDF pp. 65–66)</summary>

```text
# CAW-WBH, Warsaw, NDWP Division II, I.301.8.665, part 2, PDF pp. 65-66 (ff. 204-205 / pencil 176-177)
# Top margin (p. 65): 101   4/I   1020
# Stamp (p. 65): 2. Sekcja 1. Pluton / Kompanji Radjotelegraficznej Nr 1 / (Stacja Nr 11)
# Routing (p. 65): Nacz. Dow. W. P. sekcja szyfr. oddz. II / Dow. 6 armji oddz. II Oficer szyfr.
# Red underline (p. 65): B. Pilny. S. Tajne
# p65
L01: sew de reg = plohita nr 13, 51 sł 60 gr 3/1, 18 =
L02: sroćno sekretno = moskwa ćusgreskom =
L03: = wzrywni snarkasnaräd tćk =
L04: 238860, 347925, 299679, 460633, iaetsä borxchot =
L05: kalićestwo 201569, 519022, 160935, 339833, ot
L06: ispolyzowaniä kotorago marzdot kazyw...
L07: sä kategorićeski tćk w widu dorxohoj
L08: 299452, 248838, 939135, 310724, 210561, 518938,
L09: 209960, 308150, 409933, 520024, 23073. blagoda-
L10: rä do dga pre[crossed-out]waniä obznabliwc iä
L11: tćk morwed redpol - przeszkoda -
L12: sodeuno wslüćae 329936, 268931, 381341,
# p66
L01: 518122, 169835, 268550, 299135, 348824, 350783,
L02: tćk sewastopolx 3 änwarä 1921 goda nr
L03: 118/12/ch prodkrym ćerez kamok
L04: da wolodin zachifrował niküden.
L05: stop stacja nr 11 stop 3/I stop 2300
L06: stop st. szer Tokarski.
# Stamps (p. 66): WYDANO (4/I 1250), Porucznik i D-ca [signed], f. 205 (pencil 177)
```
</details>
