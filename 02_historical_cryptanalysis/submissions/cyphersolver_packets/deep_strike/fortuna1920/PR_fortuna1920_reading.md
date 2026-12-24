# Full Ciphertext, Deterministic Raw Decode, Russian Reading, and English Translation (`"Fortuna"`, `CAW-WBH I.301.8.648/1 pp. 82–84, 86–87`)

- **Key Sheet:** `CAW-WBH I.301.8.631/5`, PDF p. 30 (folio `430`, Key `№ 34`, `"Fortuna" 17 Kawdywizji`, solved by Lt. Jan Kowalewski on 31 March 1920) — `I_301_8_631_5.pdf` (`96554477` bytes, SHA-256 `62f091e58766f2c13db196ade811df0e3423409fdf12ce16d227f36a48ae9c6a`).
- **Intercept Volume:** `CAW-WBH I.301.8.648/1`, PDF pp. 82–84 and pp. 86–87 (folios `74–76, 78–79`; `p. 85` is Catalogue ID `7081`, excluded) — `I_301_8_648_1.pdf` (`133014672` bytes, SHA-256 `be7eaa83dbbcb148cbe6689599556facd49825f7cdc06d3038de808e7a21c386`).
- **Editorial Discipline:** Every raw ciphertext group below matches the Hughes-tape scan verbatim and is replayed deterministically by `replay_fortuna1920.py` against the unmodified 30-cell `I.301.8.631/5 p. 30` key table (`fortuna1920_key.tsv`). Raw unedited decodes are kept strictly separate from cleaned Russian readings and English translations; every clerk slip, transmission garble, and 4-digit drop is logged with exact page and token coordinates.
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity).
- **License:** MIT License

---

## Message 1 (`M1_p83_p84`): Primary Full Witness — 8 April 1920, 09:00 (`pp. 83–84`, fols. `75–76`, `nr 180`)

### Archival Headers & Footers (Verbatim)
- **Top-left purple docket (`p. 83`):** `Rowne 8/4 22 [signature]` (pencil folio `75`, red-circled `70`; `p. 84`: pencil folio `76`, purple `II 618`).
- **Polish relay tapes (`p. 83`):**
  - `= nacz do wp szefostwo laczn sekc radiotelegr :=`
  - `dov 2;- ej armji 618-8/4-20-30 b pylny :`
  - `3;- ap 5;- gi 9- oel a 1;- uch nr 180- 13 148 gr 8 12 20 min 1;- a 1420`
- **4-digit station-code preamble (`p. 83`, Strip 1 left):**
  - `mmt 5645 4850 1290 9011 6986 5645 0186 58 47 7 5293 5013 4766`
- **Footer (`p. 84`):** `18 uch stcp n 21;- stcp 8/4- stcp 1042 syerz labus =" .+`

### Verbatim 5-Digit Ciphertext (`87` groups = `86×5d + 1×4d`, `434` digits, `4` clear separators)
```text
[p.83 S1] 63142 41617
[p.83 S2] 13632 33110 71191 01210 17243 24210 23411 01963 21311 01323 21311 01323
[p.83 S3] 10121 21310 23241 30319 21611 01710 32136 31791 32631 56310 14162 45203
[p.83 S4] 63231 14223 24130 31991 23131 04263 51911 56323 10000 ogk 31101 61910 23241
[p.83 S5] 70319 91132 41617 19132 32211 32240 ogk 14635 16346 24422 12412 24011 24416
[p.84 S6] 24322 44200 64131 26313 42632 18119 1021 62115 23131 03110 13105 12416 21211
[p.84 S7] 73163 21000 17243 29110 14163 45103 14241 62413 24232 44200 21010 36211 96332
[p.84 S8] 21161 01332 19166 30342 62190 ogk 14631 56323 10187 21610 03000 zptu 23631
```

### Side-by-Side Segment Decode (`204 / 213 = 95.8%` exact archival + `00` lookup)

| Segment (Pages, Offset) | Raw Unedited Deterministic Decode (`replay_fortuna1920.py`) | Cleaned Russian Reading | English Translation |
|---|---|---|---|
| `M1_S01` (`p.83`, `off=0`) | `оперсводкаштабасемнадцатоикавдикавдаббвадевятичасамвосьмогоапре[52?]яод-ндевятьдванольгода[00]{0}` | Оперсводка штаба Семнадцатой кавдивизии к девяти часам восьмого апреля один девять два ноль года. | Operational summary of the Staff of the Seventeenth Cavalry Division as of 09:00 on 8 April 1920. |
| `M1_S02` (`p.83`, `off=0`, after `ogk`) | `картадесятьверствд[22?]-ме{0}` | Карта десять верст в дюйме. | Map: ten versts to the inch. |
| `M1_S03` (`pp.83–84`, `off=0`, after `ogk`) | `поло[46?]ениебезб[44?]ремен[00]` | Положение без перемен. | Situation unchanged. |
| `M1_S04a` + `M1_S04b` (`p.84`, `off=0` / `off=1` after 4d `1021`) | `[64?]вбовнои[81?]таи` \| `{6}игдвакавалериискои[00]{0}` | Основной штабриг два кавалерийской *(confirmed cleanly on `p. 82`)* | The main staff of the 2nd Cavalry Brigade |
| `M1_S05` (`p.84`, `off=0`) | `семьапр[34?]ляпереведен[00]` | семь апреля переведен | was transferred on 7 April |
| `M1_S06a` + `M1_S06b` (`p.84`, `off=0`) | `из{0}` \| `житомиравмтроян[62?]т{0}` | из Житомира в м. Троянов. | from Zhitomir to the town (*mestechko*) of Troyanov. |
| `M1_S07` (`p.84`, `off=0`, after `ogk`) | `погода[18?]ырая[00]{0}` | Погода сырая, | Weather damp, |
| `M1_S08` (`p.84`, `off=0`, after `zptu`) | `до{1}` | до[роги...] *(tape ends mid-word)* | ro[ads...] |

---

## Message 2 (`M2_p82`): Parallel Independent Reception — 8 April 1920 (`p. 82`, fol. `74`, `nr 199`)

### Archival Headers & Footers (Verbatim)
- **Top-left purple docket (`p. 82`):** `Rowne 8/4 22 35 [signature]` (pencil folio `74`, red-circled `69`).
- **Polish relay tapes (`p. 82`):**
  - `nacz dow wp sekc radiotelegr :=`
  - `+ + .+ szepyetowka 287-8/4-19=`
  - `nr 205, gr 85 = 9 ol - luch = 81 nr 199 0407`
- **Footer (`p. 82`):** `18 + przejal dn 8- kwietnia godz 14/05 telegr szenajch - stacja rit no 5 ="`

### Verbatim 5-Digit Ciphertext (`64` groups = `62×5d + 2×4d`, `318` digits, `3` clear `toczka` separators)
```text
[p.82 S1] 24210 23411 01963 01323 21132
[p.82 S2] 10121 21310 23241 30319 21611 01710 22631 56310 14162 45101 6323 14223
[p.82 S3] 24130 31991 23131 94263 51911 56323 10000 toczka 71101 61910 70319 41617
[p.82 S4] 19132 19132 38221 32240 toczka 14635 16336 2423 12412 24011 24416 24322 44200
[p.82 S5] toczka 63174 26313 42632 17119 10121 62115 23131 03110 13105 12416 21211
[p.82 S6] 73163 21000 17243 29110 14162 45103 14241 62413 24232 44200 44200 21010 36211
```

### Raw Unedited Deterministic Decode (`150 / 152 = 98.7%` exact archival + `00` lookup)
```text
{2}надцато | {0}вдивизиик{0} | девятичаса[22?]огоапрелзод | {1}ндевятьдвтнольгода[00]{0}
| шарта | {7}ят | {4}рств{2} | твдыиме{0}
| положед | {1}ебезб[44?]ремен[00]
| основноиштабригдвакавалериискои[00]{0}
| семьапреляпереведен[00] | {4}н[00] | из{0} | жи{1}
```
- **Why `M2_p82` is decisive alongside `M1_p83_p84`:**
  - `M2_S01b` (`01323 21132 10121 21310` → `{0}вдивизиик{0}`) supplies the missing group `21132` (`дивизии`) omitted by `p. 83`.
  - `M2_S04` (`63174 26313 42632 17119 10121 62115 ... 21000` → **`основноиштабригдвакавалериискои[00]{0}`**, `32/32` pairs zero-error) and `M2_S05` (`17243 ... 44200` → **`семьапреляпереведен[00]`**, `20/20` pairs zero-error) resolve every Hughes-tape garble on `p. 84`.
  - `M2_S02d` (`38221 32240` → `твдыиме{0}`) directly attests Kowalewski's parenthetical cell **`82 = (ы)`** on `I.301.8.631/5 p. 30` (used for `ю` in `дюйме`, matching `p. 79` `38221`).

---

## Message 3 (`M3_p86_p87`): Second Distinct Dispatch — 7 April 1920, 20:44 (`pp. 86–87`, fols. `78–79`, `nr 187`)

### Archival Headers & Footers (Verbatim)
- **Top-left pencil docket (`p. 86`):** `z Rowne 8/4 20.40 [signature]` (folio `78`, red-circled `72`; `p. 87`: pencil `Nr 123 / II`, folio `79`).
- **Polish relay tapes (`p. 86`):**
  - `pylne !=` / `nacz dov rzm 3- a warszawa =`
  - `.+ z 15;- ej div p 123;-8/4;-10-30=`
  - `radiotelegram przyjety dnia 7/4-20- r o godzinye 20.44;- przes stisk o / gotizinye 20.44 smiglaka ze stacji 1;- uch do stacji 9- oel i 5;- gi`
  - `nr 187 r 13;- r 119- r 7, r 22;- r 30-`
- **4-digit station-code preamble (`p. 86`, Strips 3–4, separated by `r`):**
  - `5645 4850 0210 9012 6876 545 0186 58 7 47 5293 1645 5765`
- **Closing service line (`p. 87`):** `r 13 r 18 r 13` / `ar ar = radiostacja pol 12.+`

### Verbatim 5-Digit Ciphertext (`35` legible groups = `31×5d + 4×4d`, `171` digits, `3` clear separators, `4` interference markers)
```text
[p.86 S5] / przeszkoda / 32101 ?? 2121 ?? 36632 32141 71241
[p.87 S6] ???? 901? 71?? 2;- 17143 10141 6249 04631 31141 13241
[p.87 S7] 30313 96231 31023 41101 99115 63231 0000 toek 3101 61910
[p.87 S8] 23241 70319 91000 23000 tnek 14635 16336 24422 12412 24011
[p.87 S9] rb 42422 24322+ 44200 toek 21232. 41923 63302
```
*(In the original tape on `pp. 86–87`, the station separator `r` stands between consecutive groups.)*

### Side-by-Side Segment Decode (`77 / 82 = 93.9%` exact archival + `00` lookup)

| Segment (Pages, Offset) | Raw Unedited Deterministic Decode (`replay_fortuna1920.py`) | Cleaned Russian Reading | English Translation |
|---|---|---|---|
| `M3_S01..S03` (`p.86`, `off=0`) | `ма{1}` \| `ии` \| `жодицше{1}` | *(interference-broken fragments)* | *(interference-broken fragments)* |
| `M3_S04` (`p.87`, `off=0`) | `спкзц[62?][49?][04?]ов-цвевяв[96?]двадцатьгода[00]{0}` | ...[один] девять двадцать года. | ...[19]20 [lit. "[one] nine twenty year"]. |
| `M3_S05a` + `M3_S05b` (`p.87`, `off=0` / `off=1` after 4d `3101`) | `кз` \| `{6}тадесять[00]{0}` | Карта десять | Map: ten |
| `M3_S06` (`p.87`, `off=0`) | `д[00]{0}` | д[юйме]. | [versts to the] i[nch]. |
| `M3_S07` (`p.87`, `off=0`, after `tnek`) | `положениебезпе[22?]емен[00]` | Положение без перемен. | Situation unchanged. |
| `M3_S08` (`p.87`, `off=0`, after `toek`) | `идетдох{2}` | Идет дох[...] *(likely truncated/garbled «идет дож[дь]»)* | [It is raining / raw: *idet dokh...*] |

---

## Complete Explicit Clerk-Slip & Phase-Resync Ledger (`pp. 82–84, 86–87`)

| Coordinate | Raw Tape Token | Raw Decoded Pair(s) | Explanation / Independent Witness Confirmation |
|---|---|---|---|
| `p.83 M1_013..014` | `21311 01323` | `икавд` (repeat) | Operator repeated `M1_011..012` and dropped `21132`; `p.82 M2_005..007` (`21132 10121 21310`) restores `кавдивизии к (0)`. |
| `p.83 M1_026` | `45203` | `[52?]` | Single-digit slip `2` for `1` (`51 = л` in `апреля`); `p.82 M2_015`/`M2_060` confirm `51`. |
| `p.83 M1_027` | `63231` | `11` (`-`) | Single-digit slip `1` for `2` (`21 = и` in `один`); `p.79` confirms `63232`. |
| `p.83 M1_044` | `32211` | `[22?]`, `11` (`-`) | Unrecorded `22` (`ю`) + slip `11` for `21` (red ink `2` on scan corrects `11`→`21` = `й`); `p.82 M2_032` and `p.79` have `38221` (`82 = (ы)` + `21 = и`). |
| `p.83 M1_048` | `16346` | `[46?]` | Single-digit slip `4` for `3` (`36 = ж` in `положение`); `p.82 M2_036` and `p.87 M3_028` confirm `16336`. |
| `p.83 M1_052` & `p.82 M2_040` | `24416` | `12` (`б`), `[44?]` | Soviet enciphering clerk transposed `42`→`24` in `1\|42416` (`пер` of `перемен`); identical on both stations, while 7 April (`p.87 M3_032`) preserves `424..`. |
| `p.84 M1_055..059` | `64131 ... 18119 1021` | `[64?]`, `[81?]`, 4d drop | Heavy Hughes garble + dropped `1` in `1021` (forcing `phase_offset = 1` at `M1_060`); `p.82 M2_044..048` (`63174 26313 42632 17119 10121`) resolves `основнои штаб` cleanly. |
| `p.84 M1_070` | `14163` | `[34?]` | Single-digit slip `3` for `2` (`24 = е` in `апреля`); `p.82 M2_059` confirms `14162`. |
| `p.84 M1_083` | `62190` | `[62?]`, `19` (`т`) | Slips `62` for `63` (`о`) and `19` for `13` (`в`) in `Троянов`; contemporary red ink corrects `2`→`3` and `т`→`в`. |
| `p.84 M1_087` | `10187` | `[18?]` | Single-digit slip `8` for `7` (`17 = с` in `сырая`); red ink corrects over `18`. |
| `p.82 M2_012, M2_015, M2_021, M2_026` | `22631, 45101, 94263, 71101` | `[22?]`, `01`, `19`, `71` | Single-digit slips (`22`→`32=м`, `01`→`03=я`, `9`→`0` in `04263`, `71`→`31=к`), all confirmed clean on `p.83`. |
| `p.82 M2_016, M2_037` | `6323`, `2423` | 4d drops | Missing 1 digit each; explicit `phase_offset = 1` at `M2_017` and `M2_038` restores alignment verbatim. |
| `p.87 M3_011..013` | `13241 30313 96231` | `13`, `13`, `[96?]` | Slips in `девять` (`13`→`23=д`, `13`→`19=т`, `96`→`91=ь`). |
| `p.87 M3_020` | `3101` | 4d drop | Missing digit `1` of `31101` (`ка[р]`); explicit `phase_offset = 1` at `M3_021` (`61910`) restores `та десять`. |
| `p.87 M3_032` | `42422` | `[22?]` | Transmission slip `22` for `16 = р` in `перемен` (red ink corrects final digit on scan). |
| `p.87 M3_038` | `63302` | `30` (`х`) | Attests `30 = х` directly on `631/5 p. 30`; likely single-digit slip `0` for `6` (`36 = ж`) in truncated `идет дож[дь]`. |

---

## Historical & Orthographic Notes

- **Telegraph & 1920 Russian conventions:** Dates and unit numbers are spelled out in words (`семнадцатой`, `восьмого апреля один девять два ноль года`, `семь апреля`, `два кавалерийской`) — standard Red Army cipher security practice to prevent digit-pattern cribs. `21 = и` serves for both `и` and `й` (`семнадцатои`, `основнои`, `кавалериискои`), and `штабриг` is the standard Soviet military abbreviation for *штаб бригады* ("brigade staff").
- **Map & Geography:** `карта десять верст в дюйме` refers to the standard 1:420,000 Strelbitsky Special Map (10 versts per inch). On 7 April 1920 the 2nd Cavalry Brigade staff of the Soviet 17th Cavalry Division (12th Army, RKKA) relocated from **Zhitomir** (`Житомир`) to the town (*mestechko*) of **Troyanov** (`м. Троянов`, ~22 km SSW of Zhitomir on the Hnylopiat River).
