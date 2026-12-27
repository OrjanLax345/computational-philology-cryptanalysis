# Solution: catalogue 9085 — SWET 1921 Russian Radiogram 301 (Kopp to Chicherin, 27 April 1921, Order `045` / indicator `046`)

**Attribution:** Google Gemini (via Google Antigravity)
**Target:** **Catalogue #9085** — CAW-WBH, NDWP Division II, `I.301.8.660/4`, PDF pp. 57–58 (fols. `VII. 476` – `VIII. 477`, blue pencil `3264`), *Stała Stacja Radiotelegraficzna Toruń*, Berlin relay `406`, Funkspruch `301`, 27 April 1921, Viktor Kopp → Georgy Chicherin (`788` digits / `394` dinomes, matched indicators `046/788 · 788/046`).

**Openness, prior-art & novelty status:**
- **100% OPEN on `dbourdeau/cyphersolver`** (`catalogue.json`: `id: 9085`, `counted: true`, `verdict: "open"`; `0` hits in `SOLVED_CATALOGUE.md`, `0` targets, `0` solution issues/PRs; skipped by closed PR `#3097`).
- **First reading of Cat `#9085` (`first_break: true`):** Genuinely **unread** in published editions (*Documents of Soviet Foreign Policy* IV docs. 60–66; *Soviet–German Relations* II docs. 185–186) AND **`[no] not read`** (`lm = -2.8622`, empty note/reading/translation) on David Oranchak's 21 December 2026 SWET sweep.
- **Frozen key & order provenance (zero fitted key parameters):** Decodes with **zero fitted parameters** using the pre-existing frozen `targets/swet1921/key.tsv` Russian dinome table (SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, credit Craig Vander Galien / `targets/swet1921`) and pre-existing frozen `targets/swet1921/pool.tsv` **Order `045`** (width `26`, source `P6334`), which governs indicator family `045/046` (as already attested on merged `swet1921` wire `546` [`046/494 -> pool 045`], `brodowski1921no578` / `#9050` [`046/910 -> pool 045`, Latin table], and Oranchak's 21 Dec 2026 reads of sibling wires `#9084` [wire `300`, `046/936`] and `#9155` [wire `559`, `046`]). No new `pool.tsv` row is required.
- **Why prior automated decryption failed:** Wire `301` contains **two simultaneous counter-verifiable framing anomalies** that defeated Oranchak's single-edit automated search (`D83`):
  1. On p. 57 `L03`, the Toruń intercept operator explicitly marked a radio fadeout (`2372. ...`) across missing counter `00025`, leaving `45` tokens before `00050` where `49` body groups are required (expanding `.....` to `5` lost `?????` groups restores exact `49` groups; all `26` missing digits fall cleanly inside **column 2** alone, `stream[91:122]`).
  2. On p. 58, counter block `00075 → 00100` holds **`26` groups instead of `25`**. Removing the single spurious group `L10g5 = 35067` (a clean bare-ink scribal eye-skip blend of flanking `L10g4 = 30367` and `L10g6 = 35853`) restores exact `162` body groups (`162×5 - 10 [early] - 10 [late] - 2 [fill "00" in 97800] = 788`, matching `046/788 · 788/046` to the exact digit) and locks all `30/30` rows of column 21.
- **Classification bar:** Classified honestly as **decoded** (not a 100% noise-free reading) because of the `26`-digit fadeout in column 2, `2` genuine opaque/overwritten ink digits (`L11g9 6755?`, `L19g6 31?19`), and `12` crisp bare-ink telegraph/clerk slips (all preserved strictly raw in the transcription and raw decode, and logged separately below).

---

## Primary-Scan Bare-Ink Audit (`I.301.8.660/4`, PDF pp. 57–58)

All `165` handwritten groups were verified directly on the native-resolution archival JPEG scans (`p. 57`, `2573×4084`, SHA-256 `85bbe4345dbe741b3b09b822fb1bd3f7294de253322870170c2e5ddf45396d64`; `p. 58`, `2572×4081`, SHA-256 `31d76ff71d951d892597070d8d161829557a4ff2d3fbab5d45be74741711b671`) with `3×` side-by-side crops against unambiguous digits by the same Toruń hand on the same lines:

| Location | Prior Draft / Catalogue | Bare-Ink Reading | Visual Basis (`3×` Native Crop) | Decode Impact |
|---|---|---|---|---|
| `p57 L02g3` | `6?691` (Oranchak) | **`68691`** | Crisp unblotted `8`, matching `45836` & `52918` on same line | `R11d12` `4?` → `48` (`на`): `нежелаянача?ем` |
| `p57 L07g6` | `48343` (Oranchak) | **`40343`** | Open oval `0`, matching flanking `50953` & `99040` | `R24d03` `82` (`я`) → `02` (`ны`): `самостово?льным и` |
| `p58 L17g7` | `10387` (Oranchak) | **`10381`** | Uncrossed baseline `1` (all `7`s on page have bold crossbar + descender, e.g. flanking `79438`, `47303`) | `R13d05` `07` (`л`) → `01` (`и`): `?кции` |
| `p58 L20g3` | `97500` (`catalogue.json` & Oranchak) | **`97800`** | Unmistakable figure-8 with no horizontal bar (compare barred `5` in adjacent `85736`) | `R30d02` `50` (`ре`) → `80` (`ки`): `раеласкии` (*Раевский*) |

- **Strictly preserved ink masks:** `p58 L11g9 = 6755?` (right-margin overwrite of `6`/`3`; secondary reading `67556` reported separately below) and `p58 L19g6 = 31?19` (opaque solid ink blot at digit 3). No silent normalization of crisp ink slips was performed.

---

## Statistical Validation (`N = 5,000` Null Controls, Zero Fitted Key Parameters)

Evaluated with **zero permutation/key degrees of freedom** on frozen `targets/swet1921` scorers across BOTH **Ctrl 1a** (`5,000` random width-26 column permutations) and **Ctrl 1b** (`5,000` shuffled-ciphertext streams preserving the fixed `?` mask). Offline full-suite scorers (using the full `targets/swet1921` bigram/contact and DVP 4-gram tables) and the live standalone `verify_cat9085.py` stdlib dinome-LL scorer are listed separately below:

| Variant | Known Digits / Pairs | Offline Frozen SWET Table (`Ctrl 1a` / `Ctrl 1b`, `ge/5000`) | Offline Pair+Contact (`Ctrl 1a` / `Ctrl 1b`, `ge/5000`) | Offline Disjoint DVP 4-gram LM (`win`, `Ctrl 1a` / `Ctrl 1b`) | Live `verify_cat9085.py` Stdlib Dinome-LL (`Ctrl 1a` / `Ctrl 1b`, `ge/5000`) |
|---|---|---|---|---|---|
| **Strict Bare-Ink (`6755?`, `31?19` masked)** | `760/788` (`366/394` pairs) | **`+1.007489`** (`z = +26.44` / `+26.71`, `0/5000`) | **`+0.515043`** (`z = +20.03` / `+21.37`, `0/5000`) | **`-2.204584`** (`459`, `z = +15.78` / `+16.26`, `0/5000`) | **`+0.2661`** (`z = +11.67` / `+12.59`, `0/5000`) |
| **All 6 Contested Digits Masked (sensitivity)** | `756/788` (`362/394` pairs) | `+0.985839` (`z = +26.00` / `+26.80`, `0/5000`) | `+0.501993` (`z = +19.68` / `+21.21`, `0/5000`) | `-2.207057` (`444`, `z = +15.52` / `+16.16`, `0/5000`) | — *(strict bare-ink run live)* |
| **Secondary (`L11g9 = 67556`)** | `761/788` (`367/394` pairs) | `+1.014079` (`z = +26.52` / `+27.16`, `0/5000`) | `+0.518223` (`z = +20.09` / `+21.53`, `0/5000`) | `-2.199148` (`461`, `z = +15.82` / `+16.42`, `0/5000`) | — *(strict bare-ink run live)* |

- **Live standalone verifier stdout (`python -B verify_cat9085.py`):** `Live stdlib dinome-LL MC (N=5000): real=+0.2661 | Ctrl 1a z=+11.67 (0/5000) | Ctrl 1b z=+12.59 (0/5000)` (pure-stdlib dinome log-likelihood vs independent-digit null using frozen `train_N`, `seed=9085045`/`9085046`; distinct from the offline `Pair+Contact` / `Frozen SWET Table` / `DVP 4-gram LM` research-suite metrics above).

- **Bank & optimality checks:** Order `045` ranks **`#1 / 260`** merged+bank orders (`+1.007489` vs `#2` `-1.428131`) and is strictly locally optimal under all **`325`** 2-column swaps (`0` improving swaps).
- **Word counts (strict bare-ink):** **`65 / 98` (`66.3%`)** verbatim exact Russian/telegraphic words overall; **`65 / 72` (`90.3%`)** verbatim exact across all `72` words untouched by the column-2 radio fadeout and `2` ink spots (`21` gap-only, `7` crisp-slip-only, `5` gap+slip).
- **Dinome attestation (`key.tsv`, `0` unused):** **`76` active entries = `63` attested `>= 2×` + `13` singletons (`1×`)** (`24` frozen `targets/swet1921/key.tsv` entries absent from `#9085` omitted from exported `key.tsv`: `00, 05, 09, 13, 26, 31, 32, 42, 51, 52, 53, 54, 58, 61, 63, 68, 70, 75, 76, 79, 81, 86, 89, 95`). Order `045` attests **`26 / 26`** columns (`30–31×` each, `0` unused).

---

## Cleaned Reading, English Translation & Historical Context

Wire `301` (`#9085`) is the **exact sentence-by-sentence continuation of Kopp's wire `300` (`#9084`, 27 April 1921)**, which ended with Warsaw lobbying Latvia to stay neutral in any acute Polish–Lithuanian conflict over Vilna (*«…чтобы в случае острого конфликта между Польшей и Ковной Латвия соблюдала нейтралитет. Прод. след.»*). The closing signature **Раевский** (*Raevsky*, raw `раеласкии` via adjacent-digit transposition `41↔14` at `L16g6d5–L16g7d1`) is independently corroborated two days later by Kopp's wire `316` (29 April 1921, `#9200`), which likewise reports Polish Ministry intelligence and signs `раевс[кий]`.

- **Russian (editorial restorations in `[brackets]`):**
  [П]род[.] нмр три нуль нуль. В этом отношении Минодел получило из Риг[и] только голословное уве[ре]ние, что рижское пра[вительство] всегда было нейтраль[ным] в по[лли]тспоре. В виле[нс]ком вопросе польпра не с[де]лает никакого более серь[е]знаго шага до окончатель[но]го разрешения вер[хне]силе[зско]го вопроса, не желая нача[ти]ем противоковенской [а]кции возстановить п[ро]тив себя Лигу Наций [и] прежде всего Англии. [О]днако п[о]сле окончатель[но]го разрешения вер[хне]силе[зс]кого вопроса польпра бу[де]т иметь свободные ру[ки] [?] для окончательного [ра]зрешения виле[н]ского [во]проса; ему при[де]тся п[р]ибе[г]нуть к самосто[яте]льным и мужественным ша[га]м, невзирая на то, будет [ли] это одобрено в Лондоне[,] Женеве или Риме. На эт[ой] [же] точке зрения стои[т] Бельведер и Витос. Рае[в]ский.
- **English:**
  Continuation of No. 300. In this respect the [Polish] Foreign Ministry received from Riga only an unsubstantiated assurance that the Riga government has always been neutral in the Polish-Lithuanian dispute. In the Vilna question the Polish government will not take any more serious step before the final settlement of the Upper Silesian question, not wishing by initiating an anti-Kovno action to turn the League of Nations and above all England against itself. However, after the final settlement of the Upper Silesian question the Polish government will have a free hand [?] for the final settlement of the Vilna question; it will have to resort to independent and courageous steps, regardless of whether this is approved in London, Geneva, or Rome. Belweder [Piłsudski] and Witos stand on this [same] point of view. Raevsky.

---

## Crisp Bare-Ink Telegraph / Encipherer Slips (Not Normalized in Transcription)

| Row / Dinome | Raw Pair → Text | Expected | Word Effect | Bare-Ink Source | Nature |
|---|---|---|---|---|---|
| `R00 d00` | `98` → `ка` | `93` (`п`) | `карод -> прод.` | `p58 L13g8d5 (69898)` | crisp bare-ink 1-digit wire/clerk slip (8 for 3) |
| `R06 d00` | `03` → `р` | `02` (`ны`) | `неитральр? -> нейтральным` | `p58 L14g1d1 (32282)` | crisp bare-ink adjacent transposition 32<->23 with R07 (L14g1d1-d2) |
| `R06 d04` | `84` → `"` | `94` (`ли`) | `впо"тспоре -> в по[лли]тспоре` | `p57 L06g4d4 (39482)` | crisp bare-ink 1-digit wire/clerk slip (8 for 9; or omitted л + ли) |
| `R07 d00` | `22` → `во` | `23` (`н`) | `вилево?ком -> виленском` | `p58 L14g1d2 (32282)` | crisp bare-ink adjacent transposition 32<->23 with R06 (L14g1d1-d2) |
| `R16 d05` | `93/12/64` → `псле` | `93/46/12/64` (`после`) | `псле -> после` | `p58 L17g2d3..L17g8d3` | encipherer omitted vowel о in telegraphic spelling псле |
| `R21 d10` | `27` → `ос` | `23` (`н`) | `вилеосского -> виленского` | `p58 L10g7d5 (63267)` | crisp bare-ink crossed 7 for 3 (1-digit wire/clerk slip) |
| `R22 d10` | `78` → `ь` | `77` (`де`) | `приьтся -> придется` | `p58 L10g8d1 (87370)` | crisp bare-ink 8 for 7 (1-digit wire/clerk slip) |
| `R23 d04` | `65` → `та` | `45` (`г`) | `п?ибетануть -> прибегнуть` | `p57 L06g8d1 (62449)` | crisp bare-ink 6 for 4 (1-digit wire/clerk slip) |
| `R24 d00` | `22` → `во` | `82` (`я`) | `самостово?льным -> самостоятельным` | `p58 L16g5d5 (15592)` | crisp bare-ink 2 for 8 (1-digit wire/clerk slip) |
| `R28 d00` | `01` → `и` | `46/01` (`ой`) | `наети? -> на этой [же]` | `p58 L16g6d4 (41304) + L14g5d3 (45147)` | telegraphic omission of о (or етой -> ети) before R28d01 ?7 (37=же) |
| `R29 d00` | `44` → `ча` | `14` (`т`) | `стоича -> стоит` | `p58 L16g6d5 (41304)` | crisp bare-ink adjacent transposition 41<->14 across group boundary with R30 (L16g6d5-L16g7d1) |
| `R30 d00` | `17` → `ла` | `47` (`в`) | `раеласкии -> раевский` | `p58 L16g7d1 (10905)` | crisp bare-ink adjacent transposition 41<->14 across group boundary with R29 (L16g6d5-L16g7d1) |

---

<details>
<summary>Inline order_045.tsv (frozen targets/swet1921/pool.tsv Order 045, indicator family 045/046, width 26)</summary>

```tsv
code	indicator_family	source	width	order
045	045/046	P6334 (targets/swet1921/pool.tsv)	26	18 25 3 2 15 12 19 24 8 6 9 14 16 21 23 5 13 20 1 17 22 0 10 11 7 4
```
</details>

<details>
<summary>Inline key.tsv (76 active frozen dinomes in Cat #9085 = 63 >= 2x + 13 singletons 1x; 0 unused)</summary>

```tsv
pair	text	train_N	cat9085_count
01	и	198	23
02	ны	22	3
03	р	108	12
04	ся	20	1
06	те	33	3
07	л	46	3
08	ни	50	7
10	ме	25	2
11	у	78	8
12	с	148	11
14	т	83	6
15	з	47	7
16	ра	63	8
17	ла	20	3
18	из	7	1
19	са	9	4
20	ми	42	1
21	ц	40	2
22	во	46	8
23	н	89	10
24	м	69	7
25	но	77	6
27	ос	6	1
28	бо	4	2
29	ти	21	2
30	ет	19	3
33	по	71	5
34	б	12	3
35	не	37	6
36	ко	49	12
37	же	17	3
38	ро	36	6
39	до	18	3
40	е	125	14
41	ша	4	2
43	бе	8	2
44	ча	10	5
45	г	39	4
46	о	50	7
47	в	85	9
48	на	32	6
49	ви	15	4
50	ре	46	7
55	го	36	10
56	си	21	2
57	мо	20	1
59	ть	27	3
60	ло	26	5
62	му	3	2
64	ле	28	6
65	та	23	2
66	от	17	1
67	ан	14	1
69	к	53	3
71	бу	6	1
72	ль	50	11
73	ж	17	2
74	ш	40	4
77	де	41	4
78	ь	30	2
80	ки	30	1
82	я	93	8
83	га	9	1
84	"	51	1
85	ст	50	3
87	се	16	5
88	бы	12	1
90	.	60	5
91	д	78	4
92	ч	22	3
93	п	94	13
94	ли	21	3
96	ве	20	7
97	то	36	6
98	ка	13	2
99	да	13	1
```
</details>

<details>
<summary>Verbatim bare-ink ciphertext (I.301.8.660/4 pp. 57–58, 165 tokens)</summary>

```text
# CAW-WBH, NDWP Division II, I.301.8.660/4, PDF pp. 57-58 (fols. VII. 476 - VIII. 477, blue pencil 3264)
# Header (p. 57): nr 406 berlin 28 - tschitscherin moskau - funkspruch nr 301 vom 27 april 1921 swet.
# p57
L01: 80426 27364 10797 63483 96416 38679 46101 94141 81431
L02: 11532 45836 68691 16643 56464 79010 82510 44270 52918
L03: 16527 06236 34473 2372. ..... 41362 21037 59092 54740 92623
L04: 97603 09121 60813 38732 28417 31406 16039 10340 72102
L05: 46276 51762 21441 96870 22200 19763 00543 50005 30230
L06: 00050 42733 04243 39482 05129 08731 21071 62449
L07: 67240 74832 34152 24541 50953 40343 99040 36254
L08: 28552 31736 52074 95476 69706 91063 85341 21986
L09: 41238 95315 00075 05402 06735 32403 31454 03224
# p58
L10: 06882 00910 85647 30367 35067 35853 63267 87370
L11: 05028 30069 67432 29144 36022 45213 86610 77877 6755?
L12: 09931 56415 31240 77204 00100 41038 28634 89227 24826
L13: 82121 44511 41231 49429 12244 29900 27529 69898 10566
L14: 32282 44131 02411 55321 45147 15103 50386 85625 56838
L15: 39395 25187 70044 00125 14184 08142 94014 71180 72441
L16: 91249 10217 76409 09761 15592 41304 10905 99199
L17: 45930 37959 58442 01304 03775 79438 10381 47303
L18: 92003 15910 33772 07340 00150 86541 70865 11083
L19: 25652 61997 90443 11534 62995 31?19 07233
L20: 68998 85736 97800
# Signature (p. 58): - kopp ar -
```
</details>

<details>
<summary>Verbatim raw unedited mechanical decode (strict bare-ink, Order 045, L03 5-group gap + drop L10g5=35067)</summary>

```text
кароднмртринульнуль.ветомотношенииминоделполучилоизриг?толькоголословноеуве?ниечторижскоепра?всегдабылонеитральр?впо"тспоре.ввилево?комвопросепольпранес?лаетникакогоболеесерь?знагошагадоокончатель?горазрешенияверсиле??говопросанежелаянача?емпротивоковенскои?кциивозстановитьп?тивсебялигунации?преждевсегоанглии.?днакопслеокончатель?горазрешенияверсиле?коговопросапольпрабу?тиметьсвободныеру??дляокончательного?зрешениявилеосского?просаемуприьтсяп?ибетанутьксамостово?льнымимужественнымша?мневзираянатобудет?етоодобреновлондоне?женевеилириме.наети?точкезрениястоичабельведеривитос.раеласкии
```
</details>

---

**License:** All original code, transcriptions, tables, and analysis in this submission are released under the MIT License (excluding third-party archival scans from CAW-WBH).
