# Cryptanalytic & Philological Report — Catalogue `#12166` (1920 `MSK -> TCHK`)

- **Classification:** **Decoded** (brand-new static 100-pair Russian homophonic cipher table recovered; all 6 previously unread sheets plus the unglossed first line of the glossed sheet decoded continuously into Russian; minor transmission garbles, missing-digit dots, and sender/Morse slips preserved separately from editorial readings).
- **Archival Source:** Central Military Archive (CAW-WBH), Division II NDWP, `I.301.8.657`, part 2, PDF pp. 118 and 130–135 (`I_301_8_657_2.pdf`, `139,549,335` bytes, SHA-256 `0d23783a3fc85e7a3e902b7b82c40a8eea12529db688cfd1dbc29cb793e0e833`).
- **Form Imprint:** `Druk. Nacz. Dow. Nr. 898. 5,000. 16.II.20. Wydawn. Szefostwa Służby Łączności N. D. Stacji Radjotel. № 7301 łącz.` (forms printed 16 February 1920).
- **Correspondents & Historical Dating:** **Moscow (NKID / G. V. Chicherin)** to **Tashkent (`TCHK` / Turkestan Commission, *Туркомиссия*)**, **spring 1920 (most likely March 1920)** — directly addressing the jurisdictional clash with Turkestan Commission official **G. I. Broido** over Turkestan's foreign policy, Persia, the "Turkmen Republic", the Khiva expedition, Afghanistan, and **M. M. Litvinov's** negotiations with Britain.
- **Prior-Work & Novelty Status:** **Both key and unread text unpublished as far as checked.** Zero matching keys across upstream Soviet/CAW targets, zero DECODE records, and no printed edition located for the unread sheets. Ciphertext-only with respect to key material beyond the 1920 Polish Bureau's pencil gloss on PDF p. 135 Lines 2–10.

---

## 1. Root-Cause Cryptanalytic Breakthrough

Prior catalogue vetting noted that on the glossed sheet (PDF p. 135), two digits answer to one Cyrillic letter throughout, yet *"no fixed pair table fits: for example 89 stands for both л and к in the first glossed line"*, prompting suspicion of a running or changing key.

**That apparent ambiguity was a 1-digit parity misalignment (`off = 0` vs. `off = -1`)**:
1. PDF p. 135 Line 1 (unglossed) contains **9 five-figure groups (45 digits — an odd count)**, joining from the final digit (`0`) of PDF p. 134 Line 12 (`42300` + `71902` → `07 = е`, completing `не умаляется`).
2. PDF p. 135 Line 2 Group 3 (`89189`) is an **inserted 5-digit garbled duplicate** of Group 4 (`86189`), shifting pair alignment by 1 digit across Lines 2–9 until another 5-digit radio drop at Line 9 Group 5 (`17189`, dropping `пол-` of `политику`) shifts parity back.
3. Once pair alignment accounts for odd-length radio repeats and 5-digit drops, the entire 7-sheet, **750-group** intercept is governed by a **pure, static, unsuperenciphered 100-pair (`00`–`99`) Russian homophonic substitution table** covering all **31 letters** of the 1918 Soviet Russian alphabet (`а–я` excluding `ё` and `ъ`).

---

## 2. Proof of Sheet Sequence (`p. 118` = Detached Old Sheet 2)

Prior archival vetting left the detached 90-group sheet on PDF p. 118 (pencil folios `256 / 214`, top 3 rows cropped) unplaced relative to PDF pp. 130–135 (old sheets `3, 4, 5, 6, [7], 8`). Full decoding proves all **6 inter-sheet joins** with zero gaps — establishing that **PDF p. 118 is old sheet 2**, immediately preceding PDF p. 130 (old sheet 3):

| Transition | Exact Boundary Groups | Decoded Continuity |
| :--- | :--- | :--- |
| **p. 118 → p. 130** (Sheet 2 → 3) | `p118 L9g9-10: 17310 78603` \| `p130 L1g1: 58401` | `...и нежела-` \| `-ние проводить...` |
| **p. 130 → p. 131** (Sheet 3 → 4) | `p130 L12g8-10: 60986 40421 81027` \| `p131 L1g1-2: 78030 20937` | `...вел политику` \| `за москву...` |
| **p. 131 → p. 132** (Sheet 4 → 5) | `p131 L12g9-10: 96201 83940` \| `p132 L1g1-4: .5861 02296 89013 71607` | `...вашей хиви-` \| `-[н]ской экспедицией...` |
| **p. 132 → p. 133** (Sheet 5 → 6) | `p132 L12g10: 94398` + `p133 L1g1: 95922` (`8`+`9`=`89=э`) | `...комиссия в э-` \| `-том фактически...` |
| **p. 133 → p. 134** (Sheet 6 → [7]) | `p133 L12g10: 07374` + `p134 L1g1: 71825` (`4`+`7`=`47=л`) | `...в ташкенте точк ес-` \| `-ли вы будете...` |
| **p. 134 → p. 135** (Sheet [7] → 8) | `p134 L12g10: 42300` + `p135 L1g1: 71902` (`0`+`7`=`07=е`) | `...оритет не` \| `умаляется от того...` |

Note that three inter-sheet joins (`p. 132→133`, `p. 133→134`, `p. 134→135`) split a single 2-digit cipher pair across the page boundary (`8`+`9`=`89=э`, `4`+`7`=`47=л`, `0`+`7`=`07=е`), providing mechanical, non-coincidental proof of exact physical sequence.

---

## 3. Recovered Key Table, Attestation Split & Provenance

Across the **750 raw five-figure groups** (`1,835` deduplicated true-parity cipher pairs plus `13` pairs containing an explicit radio-interceptor missing-digit dot `.`):
- **Active entries:** **`98 / 100`** (`0` unused entries; pairs **`65`** and **`83`** have `0` true-parity occurrences and are omitted from `key.tsv`).
- **Attestation split:** **`89` attested `>= 2×`** + **`9` singletons (`1×`)**.
- **Provenance split:** **`72`** pairs attested on glossed PDF p. 135 (Lines 2–10) + **`26`** pairs inferred exclusively from the 6 unglossed sheets (`p. 118, p. 130–134, p. 135 L1`).
- **Alphabet coverage:** All **31 Cyrillic letters** (`а–я` excluding `ё`, `ъ`), with 2 to 5 homophones per letter.

| Letter | Homophones (dedup count) | Letter | Homophones (dedup count) | Letter | Homophones (dedup count) |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **а** | `03`(53) `14`(2) `15`(42) `21`(10) `74`(13) | **л** | `47`(15) `80`(2) `86`(55) `90`(6) | **ц** | `00`(1) `35`(1) `72`(4) |
| **б** | `33`(5) `79`(13) | **м** | `02`(38) `69`(21) `76`(6) | **ч** | `23`(4) `56`(24) `84`(7) |
| **в** | `25`(30) `39`(44) `82`(4) `92`(20) | **н** | `30`(35) `36`(2) `58`(74) `95`(16) | **ш** | `26`(6) `67`(19) `71`(2) |
| **г** | `04`(7) `13`(13) | **о** | `09`(51) `22`(85) `64`(22) `88`(11) | **щ** | `49`(4) `53`(5) `60`(1) |
| **д** | `28`(10) `32`(1*) `52`(19) `75`(10) | **п** | `16`(32) `63`(17) `77`(5) | **ы** | `12`(26) `44`(2) |
| **е** | `07`(74) `17`(67) `45`(4) `55`(12) `68`(8) | **р** | `41`(1*) `43`(21) `66`(34) `98`(7) | **ь** | `54`(12) `85`(7) |
| **ж** | `31`(3) `57`(7) `73`(1) | **с** | `34`(1) `37`(55) `46`(33) | **э** | `62`(4) `89`(4) |
| **з** | `08`(4) `78`(12) `81`(5) | **т** | `42`(68) `59`(50) `87`(5) `97`(20) | **ю** | `24`(7) `29`(14) `61`(11) |
| **и** | `18`(94) `40`(57) `51`(13) `99`(8) | **у** | `19`(30) `27`(29) `93`(5) | **я** | `48`(6) `50`(15) `94`(6) |
| **й** | `38`(9) `96`(25) | **ф** | `06`(1) `11`(4) | *(0×)* | `65`, `83` *(omitted)* |
| **к** | `01`(30) `10`(39) `70`(8) | **х** | `05`(2) `20`(7) `91`(1) |  |  |

### Key Philological & Paleographic Findings
1. **Six rare homophones resolved cleanly across unglossed sheets (correcting context-driven Polish Bureau or single-sheet estimates):**
   - **`11 = ф`**: Attested in `Афганистана` (`p132 L3g6`) and `фактически` (`p133 L1g2`); single-digit slip for `01/10 = к` in `политифу` (`p130 L2g2`).
   - **`31 = ж`**: Attested `3×` across `нежела-` (`p118 L9g9`), `нужно` (`p133 L9g8`), and glossed `престижем` (`p135 L9g1`).
   - **`49 = щ`**: Attested in `облегчающим` (`p118 L3g2`) and `осуществляющим` (`p118 L5g3`). Remarkably, on `p135 L4g8` (`49457`), the 1920 Polish Bureau **first wrote `щ`** under `49` before crossing it out and overwriting `ве` (`ведется`) by context, confirming that the Bureau itself knew `49 = щ` and that `49` was a 1-Morse-element slip for `39 = в`.
   - **`53 = щ`**: Attested `3×` in `осуществляющим` (`p118 L5g6`), `срывающий` (`p131 L3g7–8`), and `меняющаяся` (`p133 L10g4`), with 1-digit slips for `43 = р` (`пщоводить`, `p130 L1g2`) and `93 = у` (`противоположнщю`, `p134 L10g5`).
   - **`62 = э`** & **`89 = э`**: Dedicated `э` homophones — `62` attested `3×` in `это` (`p131 L3`), `эти` (`p133 L8`), `этих` (`p133 L11`); `89` attested `3×` in `экспедицией` (`p132 L1`), `этим` (`p132 L10`), and `в этом` (`p132 L12g10 + p133 L1g1`). On `p135 L7g2–3` (`21168 95102`), `89` in `напэимер` (`например`) is a digit transposition of `98 = р`.
   - **`91 = х`**: Singleton (`1×`) in `одно из двух` (`p130 L2g10 + L3g1`).
2. **Two tentative singletons flagged transparently (`*`):**
   - **`32 = д`** (`1×`, `p133 L6g8`, bare ink verified `32011` at 4× in `поездке`): could be a 4th homophone of `д` or a slip for `52 = д`.
   - **`41 = р`** (`1×`, `p131 L9g7`, bare ink verified `86441` at 4× in `препятствуете`): appears inside a 4-slip Morse cluster (`64 41 07 77 51 42 37 59 38` = `орепитстй`), so could be a 4th homophone of `р` or a slip for `43 = р`.
3. **4× Bare-Ink Verification Fixes vs. Initial Pass:** Four visual misreads were caught on 4× native-resolution zoom crops (`p118 L2g3`: `66130` not `66180` → `органом`; `p118 L4g3`: `10183` not `10185` → `в прилегающих`; `p131 L7g3`: `83909` not `03909` → `противореча`; `p135 L9g2`: `69255` not `68255` → `престижем`). All remaining anomalous letters are verified bare-ink Morse/clerk slips preserved unaltered in the raw stream.

---

## 4. Anti-Overfitting Validation (`10,000`-Trial Shuffled-Key Null Tests)

All permutation tests shuffle plaintext letter assignments across the exact active ciphertext keys (preserving homophone multiplicity) for **`N = 10,000` trials** (`seed = 20261226`), scoring against two fixed *a priori* Russian metrics: (i) hit rate on 80 standard high-frequency Russian character bigrams, and (ii) exact hit count on 42 fixed Russian word stems (`>= 3` chars). Exact permutation p-values follow `p = (ge + 1) / (N + 1)`.

| Test Configuration | Key Size | Target Pairs | Observed Bigrams | Null Bigram Mean ± SD (Max) | Bigram Z / Exact `p` | Observed Stems (Null Max) | Stem Exact `p` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Strict Out-of-Sample: Zero-DOF p. 135 Bureau Key → 6 Unglossed Sheets** | `71` | `1,364 / 1,634` (`83.48%` cov.) | **`614 / 1,126`** (`54.53%`) | `198.71 ± 40.71` (`361`) | **`+10.20 SD`** / `9.999e-05` (`0/10,000`) | **`40`** (`7`) | `9.999e-05` (`0/10,000`) |
| **Out-of-Sample: Full 98-Pair Key → 6 Unglossed Sheets** | `98` | `1,634` | **`792 / 1,615`** (`49.04%`) | `201.03 ± 46.04` (`406`) | **`+12.84 SD`** / `9.999e-05` (`0/10,000`) | **`90`** (`9`) | `9.999e-05` (`0/10,000`) |
| **Full Corpus: Full 98-Pair Key → All 7 Sheets** | `98` | `1,835` | **`890 / 1,810`** (`49.17%`) | `225.46 ± 49.25` (`448`) | **`+13.49 SD`** / `9.999e-05` (`0/10,000`) | **`96`** (`9`) | `9.999e-05` (`0/10,000`) |

The strictly zero-DOF key extracted mechanically from the 1920 Polish Bureau's p. 135 pencil gloss alone — with zero exposure to any digit of PDF pp. 118 or 130–134 — covers **83.48%** of the unglossed corpus and achieves **`Z = +10.20 SD`** (`p = 9.999 × 10⁻⁵`) out-of-sample.

---

## 5. Parity-Shift, Radio-Repeat & Transmission-Event Ledger

Every parity flip, odd-length repeat, 5-digit drop, and operator interruption is logged below without altering raw ink:

1. **`p. 130 L09g5–g6`** (`24610 24610`): Repeated 5-digit group flips parity by 1 digit; resuming at `g5[-1] + g6` yields `мскву и в [т]аком случае...`.
2. **`p. 131 L11g3–g4`** (`69212 | 94319`): Exact 1-group (5-digit) radio drop (`за` + first digit of `59 = т`) leaves `9` at `g4[0]` and shifts parity by 1 digit (`вы [зат]рудняете`).
3. **`p. 132 L05–L06g2`**: Operator clear-text pause (`as 5 min as - segodniä budem gepedau nuwno dalche bsrasp....`), followed by exact 2-group resumption repeat `71837 54301` (`L04g9–10` = `L06g1–2`; 10 digits, even, no net parity shift).
4. **`p. 132 L06g8`** (`10046`): Exact 1-group (5-digit) radio drop (`-мен-`) between `10 = к` and `46 = с`, leaving single digit `0` and shifting parity by 1 digit (`турк[мен]ская`).
5. **`p. 132 L12g6–g7`** (`31022 31022`): Repeated 5-digit group flips parity by 1 digit (`турко [rep] миссия в э-`), with trailing `8` joining `p. 133 L01g1` (`9`) → `89 = э` (`в этом`).
6. **`p. 133 L02–L04g2`**: Operator interruption (`as mom as 5j de msk - nr nr nil nil - / k k lch de msk - gm gm kk tchk de msk -`, including the single `lch` slip corrected immediately to `tchk`), followed by 2-group resumption repeat `59701 02201` (`L02g2–3` was `59707 02201`).
7. **`p. 134 L12g4–g10 → p. 135 L01g1`**: After garbled `g4–g7` (`71402 21865 05597 59259` = `амаляеттв`), `g8–g10` repeats `g1–g3` (`09431 89768 42300` = `оритет н`), whose trailing `0` joins `p. 135 L01g1` (`71902`) → `07 = е` (`не умаляется`).
8. **`p. 135 L02g3`** (`89189` before `86189`): Inserted 5-digit garbled duplicate shifts parity by 1 digit across Lines 2–9.
9. **`p. 135 L09g5`** (`17189`): Exact 1-group (5-digit) radio drop (`пол-` minus trailing `7` of `47 = л`) after `61 = ю` shifts parity by 1 digit (`внешнюю [пол]итику фактически`).

---

## 6. Raw Unedited Decodes (Per Sheet & Segment)

Raw unedited output directly from `verify_cat12166.py` with zero normalization of clerk/Morse slips (`[..]` marks explicit interceptor missing-digit dots):

- **PDF p. 118 (old sheet 2, unglossed, 90 groups):**
  - `L01–L09`: `тикибудетенашимисполнителчныморганомтехническиоблегчающимнамведениевнешнейполитикивприлегающихстранахнвосуществлнющимнашидярективыточкмксожалениввыповелисвоюеобственнуювнешнююполитикунесчитаясьсцентромипрояв[4.]зинеумениеинежела`
- **PDF p. 130 (old sheet 3, unglossed, 119 groups):**
  - `L01–L09g4`: `ниепщоводитьвнешнююполитифу[.5]мзтраточкаодноиздвухдвоеточиелибмтуркечтанестьавтономнмяколониякакавитралияиимеетсвоювнешнююполитикуновтакомслучаеташкентнеговоритзамоскюуатол[.4]иозасебнзапнтаялиботашкентговоритзнв`
  - `L09g6–L12` *(after `24610` repeat)*: `мсквуивщакомслучаевташкентеисполн[.8]тельныйорганнаркоминоделаточканочтобташкентвелполитику`
- **PDF p. 131 (old sheet 4, unglossed, 119 groups):**
  - `L01–L11g3`: `замосквунесчитаясьитейииногдаюпротивоположномсмыслеэтоабсурдсрывающийвсюнашювнешнююполитикуточканемогутдвацентравестивесривсеротсийскуювнешнююполикупротиворечадругдругумыусданавливаемротсийскуюполитикувберсииавыейорепитстйуетеважейнуркменскойреспубликойвы`
  - `L11g4–L12` *(after 5-digit drop)*: `рудняетенашумусульмансмююполитикувашейхиви`
- **PDF p. 132 (old sheet 5, unglossed, 109 groups):**
  - `L01–L04 + L06g3–g8[:2]` *(deduping L06g1–2 repeat)*: `[.5]лкойэкспедициейчыбросаедевкорзинунашиинструкцииотносительноафган[.4]станавочкамыпотомуостановижисьнаоройдочтотурк`
  - `L06g8[3:]–L12g6` *(after 5-digit drop)*: `скаяреспубликабылаеговыдумкоймыеекатегорическиотверглиониепользуясеполнотойвластиэтимпренетрегатакжепотомучтоименноонбылвааипосланвхивуноеслитурко`
  - `L12g8–g10 → p. 133 L01–L02` *(after `31022` repeat)*: `миссиявэтомфактичевкиответственна` *(+ `темх` repeated at L04)*
- **PDF p. 133–134 (old sheets 6–[7], unglossed, 102 + 119 groups):**
  - `p133 L04–L12 → p134 L01–L12g7`: `ткмхужедлятуркахдсеииточканамвовиененадочтозвыпосвоемуучитывалипоездкелинвиноваперипетиикоторойваэнеизвестйыэтипзрипетиимыздесьучитываеминамнужночтобнашаменяющаясявзависямостиотэтихперипенийполитикапроводиласьвташкентеточкесливыбудетевыдумыватьсвоюполитикуотносителььоанглиивысорвейен[2.]ычдочк[.4]делтидетнеозаменетуркомиссиималоавторитетнойкмллегиейаозаменевашейпараллмльнойюнешнейполптху[.1]едбфзв[..]серосвийскюййскойточкаеслибройдотылумнееновелпожитикупротимдположнщюнашейегоумприносиллишьвредточкавашквторитетнеамаляеттв`
- **PDF p. 134 L12g10 → p. 135 (old sheet 8, L1 unglossed + L2–L10 glossed, 92 groups):**
  - `p134 L12g10 + p135 L01` *(UNGLOSSED)*: `еумаляетсяоттогочтовнеш`
  - `p135 L02g1–g2` *(glossed)*: `няяпо`
  - `p135 L02g4–L09g5[:1]` *(glossed, after `89189` garble)*: `литикаведетсянамиитониктонеудивитсаам[1.]ивнешняяполитикароссиищедетсяеец[.0]нтромточкааппаранзылегкосоорудитьеслионийамнулнынапэимервицекорольиндиипользуетсявелочайшимпрестижемв[5.]ешнюю`
  - `p135 L09g5[2:]–L10` *(glossed, after 5-digit drop)*: `итикуфактическиведитл`

---

## 7. Clean Editorial Russian Reading

> `[...поли]тики, будете нашим исполнительным органом, технически облегчающим нам ведение внешней политики в прилегающих странах и осуществляющим наши директивы. К сожалению, вы повели свою собственную внешнюю политику, не считаясь с центром, и проявили(?) неумение и нежелание проводить внешнюю политику центра. Одно из двух: либо Туркестан есть автономная колония, как Австралия, и имеет свою внешнюю политику, но в таком случае Ташкент не говорит за Москву, а только за себя, либо Ташкент говорит за Москву, и в таком случае в Ташкенте исполнительный орган Наркоминодела. Но чтоб Ташкент вел политику за Москву, не считаясь с ней и иногда в противоположном смысле — это абсурд, срывающий всю нашу внешнюю политику. Не могут два центра вести [вести] всероссийскую внешнюю политику, противореча друг другу. Мы устанавливаем российскую политику в Персии, а вы ей препятствуете вашей Туркменской республикой. Вы [зат]рудняете нашу мусульманскую политику вашей хиви[н]ской экспедицией. Вы бросаете в корзину наши инструкции относительно Афганистана. Мы потому остановились на Бройдо, что Турк[мен]ская республика была его выдумкой. Мы ее категорически отвергли. Он же, пользуясь полнотой власти, этим пренебрег, а также потому, что именно он был вами послан в Хиву. Но если Туркомиссия в этом фактически ответственна, тем хуже для Туркомиссии. Нам вовсе не надо, чтоб вы по-своему учитывали поездку Литвинова, перипетии которой вам неизвестны. Эти перипетии мы здесь учитываем, и нам нужно, чтоб наша меняющаяся в зависимости от этих перипетий политика проводилась в Ташкенте. Если вы будете выдумывать свою политику относительно Англии, вы сорвете н[ашу?]. Дело идет не о замене Туркомиссии малоавторитетной коллегией, а о замене вашей параллельной внешней политики [единой?] [в]сероссийской. Если Бройдо был умнее, но вел политику противоположную нашей, его ум приносил лишь вред. Ваш авторитет не умаляется от того, что внешняя политика ведется нами, ибо никто не удивится, [если?] внешняя политика России ведется ее центром. Аппарат вы легко соорудите(?), если он вам нужен(?). Например, вице-король Индии пользуется величайшим престижем, [а] внешнюю [пол]итику фактически [не] ведет.`

---

## 8. English Translation

> `[...foreign pol]icy, you will be our executive organ, technically facilitating for us the conduct of foreign policy in the adjacent countries and carrying out our directives. Unfortunately, you have pursued your own independent foreign policy without regard for the center, and have displayed(?) ineptitude and unwillingness to carry out the foreign policy of the center. One of two things: either Turkestan is an autonomous colony, like Australia, and has its own foreign policy — in which case Tashkent does not speak for Moscow, but only for itself — or else Tashkent speaks for Moscow, and in that case there is an executive organ of the People's Commissariat of Foreign Affairs (Narkominodel) in Tashkent. But for Tashkent to conduct policy on behalf of Moscow, without regard for it and sometimes in the opposite sense — that is an absurdity that wrecks our entire foreign policy. Two centers cannot conduct [dittography: conduct] all-Russian foreign policy while contradicting each other. We establish Russian policy in Persia, and you obstruct it with your Turkmen Republic. You [ham]per our Muslim policy with your Khiv[an] expedition. You throw our instructions regarding Afghanistan into the wastebasket. We focused on Broido because the Turk[men] Republic was his invention. We categorically rejected it. Yet he, taking advantage of his plenipotentiary authority, disregarded this — and also because it was specifically he who was sent by you to Khiva. But if the Turkcommission is factually responsible for this, so much the worse for the Turkcommission. We have no need whatsoever for you to interpret Litvinov's trip in your own way, whose twists and turns are unknown to you. We take account of these twists and turns here, and we need our policy, which changes depending on these developments, to be carried out in Tashkent. If you invent your own policy regarding England, you will wreck [ours?]. It is not a question of replacing the Turkcommission with a low-authority collegium, but of replacing your parallel foreign policy with [a single?] all-Russian one. If Broido was cleverer, yet pursued a policy opposite to ours, his cleverness brought only harm. Your authority is not diminished by the fact that foreign policy is conducted by us, for no one will be surprised [if?] Russia's foreign policy is conducted by its center. You can easily set up an apparatus if [it is / they are] needed by you. For example, the Viceroy of India enjoys the greatest prestige, [yet] does [not] in fact conduct foreign policy.`

---

## 9. Attribution & License

- AI assistance credit: **Google Gemini (via Google Antigravity)**.
- License: **MIT License** (see `LICENSE`).
