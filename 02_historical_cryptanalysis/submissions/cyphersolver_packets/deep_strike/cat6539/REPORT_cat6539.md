# Analysis Report: Soviet SWET Radiogram Nr 370 (`Catalogue #6539`, 13 May 1921)

## 1. Archival Witness & 6x Bare-Ink Paleographic Audit

- **Catalogue record:** `#6539` — *Soviet cipher radiogram no. 370, Berlin to Moscow, 13 May 1921* (Yuri Lutovinov, Berlin mission -> Georgy Chicherin, NKID Moscow).
- **Archival shelfmark:** Central Military Archive - Military Historical Bureau, Warsaw (`CAW-WBH`), Naczelne Dowodztwo Wojska Polskiego, Oddzial II, `I.301.8.660`, part 5 (`I_301_8_660_5.pdf`), PDF pp. 12-13 (archival pencil foliations `571` and `572`, with crossed-out earlier pencil `569`/`570` at bottom right; Torun blue-pencil file `3444`, overmarked with circled ink sheet numbers `(1)` and `(2)`).
- **Printed Polish intercept form:** `Radjotelegram.` with red station stamp `Dowodztwo stalej stacji radiotelegraficznej == Torun. ==`, callsigns `z poz` (Nauen/Berlin) `do msp` (Moscow), reception line on p. 12: **`odebrano dnia 16. V. 1921  09 godz. 14 min. przez Wybiera st. szer.`** (Private First Class Wybiera), copyist endorsement **`przep. Zymanski kapr.`** (copied by Corporal Zymanski), and `Dopiski sluzbowe: ciag dalszy.` on p. 13.
- **Clear radio heading (p. 12, 6x verified):**
  - Line H1: `nr 195 berlin w 214/213 - Tschitscherin moskau -`
  - Line H2: `funkspruch nummer 1370 vom 13 mai 1921 swet,` — at 6x zoom, the clerk unambiguously inked an extra leading `1` (`1370`) before `370` (matching the hooked `1` in `13` and `1921` on the same line); the cipher opening (`прод нр три [ш]есть девять` = continuation of Nr 369) and the immediately following dispatch `targets/lutovinov1921no371/` (`#6541`, PDF pp. 15-17, Nr 371 of 13 May 1921) independently confirm serial **370**.
- **Clear closing (p. 13, 6x verified):** `00000 - lutowinow ar.` (cramped right at the right edge of line 26).
- **6x bare-ink audit of all 190 groups (`p. 12` L01-L12, `p. 13` L13-L26):**
  - Catalogue OCR correction: `raw[2]` is unambiguously **`12773`** (two crossed `7`s; catalogue verification note read `12273`).
  - Four bare-ink corrections caught at 6x zoom against Corporal Zymanski's cursive exemplars (`7` always crossed horizontally, `1` hooked at top without crossbar, `9` closed high loop without `2`'s bottom loop), every single one turning a garbled word into exact Russian:
    1. `L02G7` (`raw[13]`): **`87996`** (two identical `9`s, not `87926`) -> restores `наше прав.`.
    2. `L06G6` (`raw[40]`): **`42090`** (`9` at slot 3, not `42020`) -> restores `слолонить` (`ть` = `59`).
    3. `L08G1` (`raw[49]`): **`29072`** (`9` at slot 1, not `22072`) -> restores `п[5?]сса осуждает` (`са` = `19`).
    4. `L24G8` (`raw[172]`): **`35146`** (uncrossed `1` at slot 2, not `35746`) -> restores `такои нации` (`и` = `01`).
  - **Overstrike note on `L01G7` (`raw[6]`):** Digit 2 shows a `9`/`1` overstrike (`40111` vs `40911`); because digit 2 of `raw[6]` is strictly an early-indicator digit (excluded from the 901-digit payload), reading `1` yields `early = 2748512371` (`c = 901`, matching `late` `e = 901`), whereas reading `9` yields `c = 001` (hundreds-digit slip) with zero effect on the decoded body.
  - **Single missing digit (`L17G3`, `raw[114]`):** Inked **`1992.`** with an explicit ink dot at slot 4 (-> `1992?`, aligns to `азиат[1?]кие` -> `12` = `с`).
  - **Copyist dittography discovered on bare ink (`L24G4-G5`, `raw[168..169]`):** Corporal Zymanski inked **`14322 14328`** side by side. `14322` decodes cleanly across all five digits (`отказу`, `притязании`, `англииская`, `востание`), while the first four digits of `14328` (`1432`) repeat `14322`'s prefix and corrupt four exact words in the tail (`счита[ет]`, `не [с]только`, `гер[ма]нии`, `[ан]танты`) while its 5th digit (`8`) decodes cleanly (`подрывающеи`). Preserved verbatim in `transcription.txt` and `decode_positions.tsv`.

## 2. Prior Work & Cross-Alphabet Confirmation of Order `015`

- **Russian SWET substitution table (`targets/swet1921/`):** Unchanged frozen 96-cell Russian table `targets/swet1921/key.tsv` (SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) and `targets/swet1921/decimal.txt` (SHA-256 `b52254cb0447f19233f049bc83ffc84275ba79b9aaed012b03eee4dad61fd434`) recovered by **Craig Vander Galien** (PR `#2420`, 14 Dec 2026).
- **23-column Order `015` (`targets/swet1921_latin/orders.tsv`):** Order `015` (`w = 23`: `4 20 22 13 16 18 10 8 15 12 14 17 11 21 9 2 7 19 5 1 6 0 3`) does **not** appear in `targets/swet1921/pool.tsv` or `pool_added.tsv`. Its sole upstream witness in the repository is **`targets/swet1921_latin/orders.tsv`** (SHA-256 `fe3e5bbd43626a9aedb0177c76e56c355ce4fe02315d41f464f6bcd57b5ccbc6`), committed 28 Dec 2026 by **Craig Vander Galien** (commit `6334f93f98`) from the German/Latin SWET dispatch No. 742 (`Catalogue #11239`, CAW I.301.8.660/1 p. 122). Replaying that Latin-recovered 23-column permutation unchanged onto the Russian substitution table produces immediate, continuous Russian across `#6539` with zero free parameters — an independent cross-alphabet confirmation of Order `015`.
- **Direct sequel already in repository:** `targets/lutovinov1921no371/` (`Catalogue #6541`, PDF pp. 15-17, Nr 371, 13 May 1921, PR `#3095`, contributor `agp1p7`) opens immediately after Nr 370's closing `прслед.` (*"Прод след номера три семь один. Такую же позицию заняла и вся чешская пресса..."*).
- **Prior-art check:** Catalogue `#6539` (Nr 370) is open in `catalogue.json`, absent from `targets/swet1921/`, `targets/swet1921_latin/`, `targets/lutovinov1921*`, and open/closed repository issues/PRs checked against `HEAD`.

## 3. Exact Framing, Block-3 Missing Groups & Single-Digit Berlin Encipherer Phase Slip (`idx = 802`)

- **Block counts across all seven 25-group counters (`190` raw groups -> `182` received body groups):**
  - Block 0 (`raw[0]` opener `24068` + `raw[1..24]` = `25` groups before `00025`): **complete (`0` missing groups)**.
  - Blocks 1, 2, 4, 5, 6 (`00025->00050`, `00050->00075`, `00100->00125`, `00125->00150`, `00150->00175`): **all complete (`25` groups each)**.
  - Block 3 (`raw[78..99]` between `00075` and `00100`): **`22` groups received (`3` missing groups = `15` missing digits)**.
  - Tail (`raw[179..189]` after `00175`): **`11` groups** (`8` payload groups + `2` late indicator groups `47781 78635` + `1` terminal `00000` group).
- **Exact Block-3 missing-group placement (exhaustive `C(25,3) = 2,300` search):**
  - The 3 omitted groups sit right across the end of `p. 13` line 13: **2 omitted groups immediately before `raw[90]=44930` (`body_base` index `86`) and 1 omitted group immediately after `raw[90]=44930` (before `raw[91]=27144`, `body_base` index `87`)**. Under this placement, `raw[90]=44930` drops into column `17` rows `1-5` and hits `4/5` exact plaintext digits (`отнош[е]ние`, `опреде[ле]нно`, `отрицательное[.]`, `заяви[л]`).
- **Dual indicators & odd payload length `901` explained mechanically:**
  - Total aligned body groups: `182 + 3 = 185` -> `185 * 5 - 20 = 905` raw digits ending in `00000`.
  - Both early (`2748512371`, with `raw[6]=40111`) and late (`4778178635`) indicators agree doubly on **`a = b = 015`** and **`c = e = 901`**.
  - Stripping `terminal_zero_fill = 4` from `00000` leaves **`901` payload digits** (columns `0..3` have length **`40`**; columns `4..22` have length **`39`**), preserving the first `0` of `00000` as the second digit of the final period `90` = `.`!
  - **Cause of odd length `901`:** At grid index **`802`** (`raw[17][3] = '4'` in `71449`, inside `проти[в]`), the Berlin encipherer inserted **one stray single digit `4`** between `29` (`ти`) and `47` (`в`) before transposing into the 23-column grid. Grid indices `0..801` (`401` pairs) therefore decode cleanly on even boundaries (`0, 2, ..., 800`), index `802` is the stray digit `'4'`, and indices `803..900` (`49` pairs) decode cleanly on odd boundaries (`803, 805, ..., 899`) right to the closing **`прслед.`** (`90 = .`).

## 4. Quantitative Verification & Disjoint Statistical Controls

- **Status:** **Decoded (read in part — continuous Russian with 3 omitted Block-3 groups, 1 missing digit, local Morse slips, copyist dittography on `raw[169]`, and the Berlin encipherer stray digit at grid index `802`).**
- **Strict unmodified whole-word accuracy:** **`65 / 103` (`63.1%`)** across the entire dispatch (`62 / 93 = 66.7%` in Part 1 before grid index `802`), counting every missing-group, missing-digit, Morse-slip, copyist-dittography, clerk-clipping, and phase-slip word against the exact count.
- **Intact-pair & character accuracy:** **`406 / 434` (`93.5%`)** exact scored intact pairs (`406 / 450 = 90.2%` of all `450` pairs; `16` pairs contain a `?` from the 3 omitted groups + `1992.`, `28` intact pairs carry reception/dittography slips, plus `1` stray digit at index `802`); **`580 / 625` (`92.8%`)** decoded Cyrillic characters from intact pairs.
- **5,000-trial Monte Carlo controls (disjoint Russian 3-gram model from `124` upstream `targets/swet1921/texts/*/ru.txt` dispatches, `52334` chars, seed `20261229`):**
  - **Unadjusted even-pair decode (`0..900`, zero phase adjustment):**
    - `23`-column order permutation: `real = -8.6483` vs `null = -10.2092 +/- 0.1250`, **`z = +12.49`**, **`0 / 5,000` exceedances** (`p <= 0.0002`).
    - `100`-cell substitution-table permutation: `real = -8.6483` vs `null = -10.1300 +/- 0.2378`, **`z = +6.23`**, **`0 / 5,000` exceedances** (`p <= 0.0002`).
    - `901`-digit payload-stream permutation: `real = -8.6483` vs `null = -10.2097 +/- 0.1245`, **`z = +12.54`**, **`0 / 5,000` exceedances** (`p <= 0.0002`).
  - **Phase-aware decode (skipping Berlin encipherer stray digit at grid index `802`):**
    - `23`-column order permutation: `real = -8.4941` vs `null = -10.2096 +/- 0.1255`, **`z = +13.67`**, **`0 / 5,000` exceedances** (`p <= 0.0002`).
    - `100`-cell substitution-table permutation: `real = -8.4941` vs `null = -10.1308 +/- 0.2610`, **`z = +6.27`**, **`0 / 5,000` exceedances** (`p <= 0.0002`).
    - `901`-digit payload-stream permutation: `real = -8.4941` vs `null = -10.2104 +/- 0.1250`, **`z = +13.73`**, **`0 / 5,000` exceedances** (`p <= 0.0002`).

## 5. Readings (Raw Unedited Output Strictly Separated from Cleaned Russian & Translation)

### 5.1 Raw Unedited Mechanical Output (Zero Repairs, Word-Segmented — 103 Words)

```text
прод нр три [7?]есть девять. отношение англии определенно отрицательноед варшавскии щгл нсол максмилеп заявил тов минодел пильцу[6?] "наше правми осуж[?9]ет азиат[1?]кие ф[4?]рмы польскои политики [?1] сожалеет что имен[2?] такои нации суждено было вновь воити в семью свободных и нерависимых народовми наше прав. полагает одвико что в польше наидутся болеша благоразумные факторы которые полмут вооремя всю отвратительность примегония такои аз?атскои дипломатил в центре европы". лондонское прав енергично воздеиствет на францию с целью слолонить ее к отказу от поддершки притязании польши. также и вся [?3]чти моглииская п[5?]сса осуждает вовоста[?8]е и считасо его на[9?]равленным не иятолько [?3]роти[STRAY:4]в герконии с[?6]лько псотив музнт[8?] и подрывающеи ма[?7]торитела верхльми[1?] прслед.
```

### 5.2 Cleaned Russian Reading (Editorial Restorations in Square Brackets)

> Прод нр три [ш]есть девять. Отношение Англии определенно отрицательное[.] Варшавскии [ан]гл[иискии] [по]сол Макс Миле[р] заявил тов[арищу] мин[истра] ино[странных] дел Пильцу[: ] "Наше прав[ительство] осуж[да]ет азиат[с]кие ф[о]рмы польскои политики [и] сожалеет, что имен[но] такои нации суждено было вновь воити в семью свободных и не[з]ависимых народов[.] Наше прав[ительство] полагает од[на]ко, что в Польше наидутся боле[е] благоразумные факторы, которые по[и]мут во[в]ремя всю отвратительность приме[не]ния такои аз[и]атскои дипломати[и] в центре Европы". Лондонское прав[ительство] енергично воздеиств[у]ет на Францию с целью с[к]лонить ее к отказу от поддер[ж]ки притязании Польши. Также и вся [по]чти [ан]глииская п[ре]сса осуждает во[с]ста[ни]е и счита[ет] его на[п]равленным не [с]только [п]ротив Гер[ма]нии, с[ко]лько п[р]отив [Ан]тант[ы] и подрывающеи [ее] а[в]торите[т] [Верх... ком.?]. Пр[од] след.

### 5.3 English Translation

> Continuation of No. 369. Britain's attitude is decidedly negative. The British Minister in Warsaw, [William] Max Muller, declared to Deputy Foreign Minister [Erazm] Piltz: "Our government condemns the Asiatic methods of Polish policy and regrets that it has fallen to such a nation to re-enter the family of free and independent peoples. Our government believes, however, that more prudent elements will be found in Poland who will realize in time the full repulsiveness of employing such Asiatic diplomacy in the center of Europe." The London government is vigorously pressuring France in order to persuade it to abandon its support for Poland's claims. Almost the entire British press likewise condemns the uprising and regards it as directed not so much against Germany as against the Entente, and undermining the authority of [the Supreme Council / Inter-Allied Commission, damaged in tail]. Continuation follows.

## 6. Historical Context

Written in Berlin on 13 May 1921 at the height of the Third Silesian Uprising (begun 2-3 May 1921), Yuri Lutovinov reports to Chicherin on British diplomatic pressure against Warsaw — quoting British Minister in Warsaw Sir William Grenfell Max Muller's sharp demarche to Polish Undersecretary of Foreign Affairs Erazm Piltz — and British pressure on Paris. Its closing `Пр[од] след.` leads seamlessly into `targets/lutovinov1921no371/` (`#6541`, Nr 371 of the same date, 13 May 1921), which immediately picks up the thread: *"Такую же позицию заняла и вся чешская пресса..."* ("The entire Czech press has adopted the same stance...").
