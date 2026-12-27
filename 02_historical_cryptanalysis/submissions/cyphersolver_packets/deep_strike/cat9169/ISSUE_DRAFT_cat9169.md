# Solution: Catalogue #9169 — Viktor Kopp to Georgy Chicherin, SWET Radiogram 685 (21 July 1921): Exact Clerical-Shift Proof of Order `005` (`005b`, `col 0: 9 -> 19`) and Full Russian Edition

- **Catalogue entry:** `#9169` — Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), SWET radiogram `nummer 685` (`Berlin nr 248 167`, 21 July 1921; intercepted 23 July 1921, 20:00, register `L. 681`)
- **Archival source:** Central Military Archive of the Military Historical Bureau (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 1, PDF p. 120 (pencil f. `119`, [Wayback scan p. 120](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=120); source PDF SHA-256 `87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20`, 138,434,621 bytes). Inspection of `I.301.8.660/1` (pp. 113–128), `I.301.8.660/2` (pp. 1–20, including p. 13 carrying same-day continuation wire `686`), and `I.301.8.660/3` confirms no duplicate Polish reception of wire `685` survives in those parts.
- **Prior art & honest framing:**
  - **Repository openness:** Confirmed **open** in `dbourdeau/cyphersolver` (`catalogue.json`: `counted: true`, `verdict: "open"`; zero open or closed GitHub issues/PRs and no entry under `targets/`).
  - **Prior public English gist (David Oranchak, December 2026):** David Oranchak's public report (§12, updated 21 December 2026) already published a machine-decoded English gist for `#9169` labeled `new 005b (9169)` (noting that `005` in the edition did not read `#9169` and that `#9169` read with a new width-30 order), **without publishing the transposition permutation, bare-ink transcription, or Russian plaintext**.
  - **Upstream SWET table & Order `005` credit:** The frozen SWET 1921 Russian dinome table (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`), indicator table (`decimal.txt`), pair-contact table (`contacts.tsv`), DVP 4-gram LM (`dvp.u32.gz`), and width-30 Order `005` (`pool.tsv`, `joint-005`) are credited to **Craig Vander Galien** and contributors in `dbourdeau/cyphersolver`.
  - **What this submission contributes:** An **independent solution, first complete repository-grade Russian/English edition, verified 4x bare-ink transcription, and exact structural key-sheet proof** showing that `005b` is **not** an independent width-30 permutation at all, but exact frozen `pool.tsv` Order `005` with **one single-message clerical column shift (`col 0` moved from readout block `9` to `19`, 1-based `10 -> 20`)**. Because clear-text service headers name Berlin, Chicherin, Kopp, `nummer 685`, and `swet`, this is ciphertext-only with respect to the shifted transposition order (not blind to historical context).
- **Classification:** **Read (verified single-column clerical variant `005b` of frozen Order `005`)** — **`79 / 83` literal words (`95.2%`)** under the exact `targets/swet1921/replay.py` strict word-counting rule (`4` holes: `отт~От`, `восем~восемь`, `холо~дало`, `породолжение~Продолжение`; `78 / 82 = 95.1%` if `зпт` is excluded as punctuation; `365 / 365` dinomes decoded with zero dropped groups and zero trailing fill).
- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`).

---

## Structural Key-Sheet Proof: Why `005b` Is a Single Clerical Slip on Frozen Order `005`

Four independent proofs establish that `005b` is **exact frozen `targets/swet1921/pool.tsv` Order `005`** with a single clerical readout shift rather than a separate key-sheet edition:

1. **Same-day immediate continuation wire `686` uses unmodified Order `005`:** Our wire `685` (`#9169`, 21 July 1921, *"From Michalski No. 120"*, Polish Foreign Ministry bulletin of 18–19 July) closes with *"To be continued"*. The very next dispatch in the series, **Berlin → Moscow wire `686` (same day, 21 July 1921)**, already in `targets/swet1921/texts/686/` (`M316-044-0187` and `CAW I.301.8.660/2` p. 13), literally opens **`Прод нр шесть восемь пять`** (*"Continuation of no. 685"*) and decodes cleanly with **unmodified `pool.tsv` Order `005`** — just like four earlier Berlin → Moscow wires (`#177` 4 April, `#630` 11 July, `#645` 14 July, `#672` 19 July).
2. **Exact single-column move (`col 0`: readout block `9 -> 19`, 1-based `10 -> 20`):**
   - Frozen `pool.tsv` Order `005`: `[11, 12, 7, 1, 15, 24, 2, 6, 23, 0, 10, 16, 25, 28, 8, 5, 13, 27, 9, 22, 3, 19, 21, 17, 14, 26, 29, 4, 18, 20]`
   - Exact `#9169` Order `005b`:    `[11, 12, 7, 1, 15, 24, 2, 6, 23, 10, 16, 25, 28, 8, 5, 13, 27, 9, 22, 0, 3, 19, 21, 17, 14, 26, 29, 4, 18, 20]`
   - Mechanically, the Berlin cipher clerk skipped plain column `0` (key-sheet label `10`) when reading off the 10th column and read it as the 20th column (`10 -> 20`), sliding the intervening ten columns (`10, 16, 25, 28, 8, 5, 13, 27, 9, 22`) left by one step (`10..19 -> 9..18`) while leaving all 19 other blocks (`0..8` and `20..29`) completely unchanged.
3. **Unmodified `pool 005` already emits a `+4.42σ` / `+5.42σ` residual signal on `#9169`:** Because 19 of 30 columns remain in exact alignment, testing unmodified frozen `pool 005` directly on `#9169` already scores `z = +4.42` (frozen DVP+contact scorer) and `z = +5.42` (standalone pair+contact scorer).
4. **Unique `#1 / 870` single-column move and strict 2-swap local optimum:** Exhaustively scoring all `870` possible single-column moves from frozen `pool 005` ranks `(block 9 -> 19, plain col 0)` **`#1 / 870`** by a massive margin (`+1.2681` vs `#2` `+0.5675` at `9 -> 20`), and `005b` is strictly locally optimal across all `435` pairwise column swaps (`best neighbor +1.0288`).

---

## Statistical Validation (`N = 5,000` Random Width-30 Column Permutations)

To demonstrate that the break does not depend on any 4x bare-ink resolution, we report all three transcription states — **4x scan-verified bare ink** (primary), **all 3 faint/pencil-crossed digits strictly masked** (`010?0`, `1482?`, `?0320`), and the **pre-audit initial transcription** (`01080`, `14826`, `30320`) — on three independent scorers (`seed = 9169`, `N = 5,000` random width-30 permutations):

| Transcription Variant | Frozen `swet1921` Table Scorer (`z`, `ge/5000`) | Standalone Stdlib Pair+Contact Scorer (`z`, `ge/5000`) | Disjoint DVP 4-gram LM (`z`, `ge/5000`) | Unmodified `pool 005` Residual |
|---|---|---|---|---|
| **Scan-verified 4x bare ink** (`01020`, `14820`, `20320`) | `+1.2681` (`Null -1.9026 ± 0.1049`, **`z = +30.24`**, **`0/5000`**) | `+0.6440` (`Null -0.6386 ± 0.0531`, **`z = +24.15`**, **`0/5000`**) | `-2.2278` (`Null -4.3116 ± 0.1136`, **`z = +18.34`**, **`0/5000`**) | Table `-1.4394` (`z = +4.42`) / Pairs `-0.3509` (`z = +5.42`) |
| **All 3 contested digits masked** (`010?0`, `1482?`, `?0320`) | `+1.2401` (`Null -1.8693 ± 0.1041`, **`z = +29.87`**, **`0/5000`**) | `+0.6384` (`Null -0.6305 ± 0.0527`, **`z = +24.06`**, **`0/5000`**) | `-2.2779` (`Null -4.3137 ± 0.1147`, **`z = +17.75`**, **`0/5000`**) | Table `-1.4070` (`z = +4.44`) / Pairs `-0.3464` (`z = +5.39`) |
| **Pre-audit initial draft** (`01080`, `14826`, `30320`) | `+1.2130` (`Null -1.9021 ± 0.1054`, **`z = +29.56`**, **`0/5000`**) | `+0.6359` (`Null -0.6375 ± 0.0531`, **`z = +23.99`**, **`0/5000`**) | `-2.2742` (`Null -4.3116 ± 0.1140`, **`z = +17.87`**, **`0/5000`**) | Table `-1.4664` (`z = +4.13`) / Pairs `-0.3578` (`z = +5.27`) |

- **Framing & indicators:** `156` printed groups = opener `40604` + `150` body groups + `5` counters (`00025`, `00050`, `00075`, `00100`, `00125` at exact 26-step raw indices `[25, 51, 77, 103, 129]`). Early indicator (`15275 11750` → **`005 / 730`**) and late indicator (`17320 19375` before `99443` → **`730 / 005`**) agree to the exact digit (`730` ciphertext digits, `365` dinomes, `0` trailing fill).
- **Active key attestation:**
  - **Transposition Order `005b`:** `30 / 30` columns attested (`24`–`25` digits per column; `0` zero-occurrence columns).
  - **Frozen SWET 1921 Russian dinome table (`key.tsv`):** `83 / 100` dinomes active in `#9169` = **`62` attested `>= 2×` + `21` singletons (`1×`)** (`17` entries of the frozen 100-entry upstream table do not occur in this single dispatch; `365 / 365` dinomes observed).

---

## 4x Visual Bare-Ink Audit (`I.301.8.660/1` p. 120, 400 DPI)

Inspecting native 400-DPI (`11912 × 12795` px) side-by-side raw and autocontrast crops of all 156 groups against unambiguous reference digits on the same page established:

- **Opener `raw000` (`40604`):** Unambiguous typewriter `6` in digit 3 (open upper-right curve and round bottom bowl), correcting `40804` in `catalogue.json`'s 1500-px folio note (excluded from the 730-digit payload).
- **Three faint/pencil-crossed digits resolved directly on bare ink** (lifting strict literal word share from `76/83 = 91.6%` to **`79/83 = 95.2%`**):
  - `raw010` (`R02C01`): **`01020`** (initial draft `01080`) — crisp curved top, diagonal stroke, and flat horizontal base of `2` in digit 4 → `плану` (pair 216: `23=н`).
  - `raw036` (`R04C01`): **`14820`** (initial draft `14826`) — continuous closed oval right wall of `0` (matching `0` in `04804`, versus the open upper-right gap of `6` in `62738` and `96406` on the same/next lines; a red pencil slash crosses the left edge) → `является` (pair 271: `07=л`).
  - `raw060` (`R05C12`): **`20320`** (initial draft `30320`) — flat horizontal base of `2` identical to digit 4 `2` and distinct from adjacent `3` → `вопросе` (pair 117: `22=во`).
- **Typist mechanics (kept outside body stream):** Row 1 ends with a 3-character stub (`010`, the aborted start of Row 2's `01020`) cancelled with `xxx`; `raw028` (`20424`) has digit 3 struck slightly below baseline; `raw041` (`24093`) has heavily inked digit 3 `0`; `raw055` (`92240`) has clarifying `22` typed directly above overstruck `22`.
- **Four genuine encipherer / transmission slips verified crisp in bare ink (kept raw in all verbatim decodes):**
  1. `отт` (`66=от`, `14=т` via crisp `raw033=31547`, `raw104=71148`) — encipherer doubled `т`.
  2. `восем` (omitted final soft sign `ь`, standard telegraphic Russian; counted conservatively as a hole per `targets/swet1921/texts/628/division.txt`).
  3. `холо` (`89=хо` for `99=да` via crisp `raw070=84386` d1=`8`, `raw090=34890` d4=`9`) — single-digit reception/transmission slip `8` for `9` (`дало`).
  4. `породолжение` (`38=ро` for `03=р` via crisp `raw149=32733`, `raw114=18322`) — encipherer syllable slip (`Продолжение`).

---

## Raw Unedited Decode, Normalized Russian Reading, and English Translation

**Raw unedited decode (scan-verified 4x bare ink, 365 dinomes):**
```text
отт"михальскогонродиндваноль.избюльпольминоделотодинвосемиодиндевятьиюля?францпосолв"варшаве""панафие"отименифранцпрапотребовалу"скирмунта"точнопридерживатьсяввиленскомвопросеуказаниифранцпра.польминоделхолосвоемуделегатув"лигенации""аскенази"неограниченныеполномочияпоручаяемуразрешить"виленскии"вопроссогласноплану"франциинивкоемслучаенедопускаясрывапереговоров.мотивометоиуступчивостиявляетсяфактбалтиискогосоюзазптукреплениюкоторого"францияпридаетгромадноезначениечтодолжнобылоповлиятьинапольскуюполитику.породолжениеследует
```

**Normalized Russian reading** *(exact `targets/swet1921/replay.py` bracket conventions; `?` at `июля?` is literal dinome `61` = `[?:]` punctuation; `«Панафие»`, `зпт`, `нр`, `бюль`, `Польминодел`, `францпра` are literal per upstream `texts/627/`, `628/`, `676/`)*:
> [?От] «Михальского» нр один два ноль. Из бюль Польминодел от один [?восемь] и один девять июля [?:] Францпосол в «Варшаве» «Панафие» от имени францпра потребовал у «Скирмунта» точно придерживаться в виленском вопросе указаний францпра. Польминодел [?дало] своему делегату в «Лиге наций» «Аскенази» неограниченные полномочия, поручая ему разрешить «виленский» вопрос согласно плану «Франции», ни в коем случае не допуская срыва переговоров. Мотивом этой уступчивости является факт балтийского союза зпт, укреплению которого «Франция» придает громадное значение, что должно было повлиять и на польскую политику. [?Продолжение] следует.

**English translation:**
> [From] "Michalski" No. 120. From the bulletin of the Polish Foreign Ministry of 18 and 19 July: The French envoy in "Warsaw", "Panafieu" [Hector de Panafieu], demanded in the name of the French government that "Skirmunt" [Konstanty Skirmunt, Polish Foreign Minister] strictly adhere in the Vilna question to the instructions of the French government. The Polish Foreign Ministry [gave] its delegate to the "League of Nations", "Askenazy" [Szymon Askenazy], unlimited full powers, instructing him to settle the "Vilna" question according to the plan of "France", in no case permitting a breakdown of negotiations. The motive of this concession is the fact of the Baltic union, to whose strengthening "France" attaches enormous importance, which was bound to influence Polish policy as well. [To be] continued.

*(Historical context: This is Part 1 of **Michalski No. 120** — following Michalski No. 119 in `targets/swet1921/texts/676/` and immediately continued on the same day in `targets/swet1921/texts/686/` — reporting from Warsaw on French diplomatic pressure by Hector de Panafieu on Polish Foreign Minister Konstanty Skirmunt to back the Hymans/French settlement formula for Vilna at the League of Nations via Szymon Askenazy.)*

---

## Inline Machine-Readable Verification Data

<details>
<summary>1. Inline order_005b.tsv (byte-identical to companion order_005b.tsv; pool.tsv schema)</summary>

```tsv
code	source	width	order
005b	P9169	30	11 12 7 1 15 24 2 6 23 10 16 25 28 8 5 13 27 9 22 0 3 19 21 17 14 26 29 4 18 20
```

</details>

<details>
<summary>2. Inline frozen key.tsv (byte-identical to targets/swet1921/key.tsv, SHA-256 7d0a1868...)</summary>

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
<summary>3. Verbatim 156-Group Bare-Ink Ciphertext (CAW-WBH I.301.8.660/1 p. 120) and Variant Raw Decodes</summary>

```text
# Header (bare ink): Msp do Poz dnia 23/7 godzina2000  [pencil: - 3 -, 119, L. 681]
# Header (bare ink): z Berlin nr 248 167 -tschotscherin mosku -funkspruch nummer 685 vom 21
# Header (bare ink): juli 1921 (swet)  [Row 1 ends with cancelled 3-char stub 'xxx' after 51524]
40604 18174 33557 10286 33772 81543 60179 73121 51784 51524
01020 78512 19102 22432 96754 19503 70641 04161 61382 37078 55588 27575 31226
13837 46216 00025 10110 19118 20424 46002 98141 32991 00097 31547 45801 28155
14820 33327 62738 82652 04804 24093 28969 13077 48346 41223 39729 43237 51859
96406 44321 00050 15159 14463 74251 92240 04084 59160 65365 77671 20320 68130
21817 27305 51803 71405 30128 33306 40926 82200 84386 92800 15232 34517 66388
74124 26202 00075 65383 12446 16494 21532 37051 43541 17241 17334 93521 17926
99289 02141 34890 52434 61454 53900 27085 02165 06923 42260 93069 60001 78244
29409 24594 00100 71148 66140 11545 79772 47188 56453 13105 21243 24402 25028
18322 10836 37430 26581 73308 96261 44233 01841 44534 91393 17024 39612 01181
15161 24899 00125 78801 79316 31101 52179 31027 98043 82107 01129 26607 90829
09105 97909 81314 87558 39539 30521 26868 85429 75800 32733 42939 78242 13300
17320 19375 99443
# Footer (bare ink): Kopp  [violet ink: Przyjął kapr. Olejniczak st. r. Nr 2.]
```

**Raw unedited decodes across all three verification variants:**
```text
scan_verified:  отт"михальскогонродиндваноль.избюльпольминоделотодинвосемиодиндевятьиюля?францпосолв"варшаве""панафие"отименифранцпрапотребовалу"скирмунта"точнопридерживатьсяввиленскомвопросеуказаниифранцпра.польминоделхолосвоемуделегатув"лигенации""аскенази"неограниченныеполномочияпоручаяемуразрешить"виленскии"вопроссогласноплану"франциинивкоемслучаенедопускаясрывапереговоров.мотивометоиуступчивостиявляетсяфактбалтиискогосоюзазптукреплениюкоторого"францияпридаетгромадноезначениечтодолжнобылоповлиятьинапольскуюполитику.породолжениеследует
all_3_masked:   отт"михальскогонродиндваноль.избюльпольминоделотодинвосемиодиндевятьиюля?францпосолв"варшаве""панафие"отименифранцпрапотребовалу"скирмунта"точнопридерживатьсяввиленском?просеуказаниифранцпра.польминоделхолосвоемуделегатув"лигенации""аскенази"неограниченныеполномочияпоручаяемуразрешить"виленскии"вопроссогласнопла?у"франциинивкоемслучаенедопускаясрывапереговоров.мотивометоиуступчивостияв?яетсяфактбалтиискогосоюзазптукреплениюкоторого"францияпридаетгромадноезначениечтодолжнобылоповлиятьинапольскуюполитику.породолжениеследует
pre_audit:      отт"михальскогонродиндваноль.избюльпольминоделотодинвосемиодиндевятьиюля?францпосолв"варшаве""панафие"отименифранцпрапотребовалу"скирмунта"точнопридерживатьсяввиленскомнпросеуказаниифранцпра.польминоделхолосвоемуделегатув"лигенации""аскенази"неограниченныеполномочияпоручаяемуразрешить"виленскии"вопроссогласноплагау"франциинивкоемслучаенедопускаясрывапереговоров.мотивометоиуступчивостияваняетсяфактбалтиискогосоюзазптукреплениюкоторого"францияпридаетгромадноезначениечтодолжнобылоповлиятьинапольскуюполитику.породолжениеследует
```

</details>

---

## Reproducibility

Companion files: `verify_cat9169.py`, `order_005b.tsv`, `key.tsv`, `cat9169_verified.json`, `REPORT_cat9169.md`, `LICENSE`.
Run `python -B verify_cat9169.py` (100% Python stdlib, strictly read-only, zero external dependencies, exits `0` both in-place and when copied standalone to any temporary directory).
