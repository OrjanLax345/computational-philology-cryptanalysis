# Solution: Catalogue #13094 — Sapozhnikov (29 September 1919) and Chernyavsky / Agent 137 (5 November 1919) to the Central Committee of the CP(b)U: Full Bare-Ink Audit, Shared Homophonic Key, and Archival Division Identification

- **Catalogue entry:** `#13094` — Two Russian cipher telegrams from Ukrainian Bolshevik underground plenipotentiaries to the Central Committee of the CP(b)U (`ЦК КП(б)У` / `Цеканажу`), Moscow:
  1. **Sapozhnikov** (13th Army area) to CC CP(b)U, **29 September 1919** (`13:20`; received Moscow `29/IX 1919, 14:20`, telegram `№ 2803`) — `TsDAHOU f. 1, op. 18, spr. 37, f. 12` ([File 23786, image 18](https://e.tsdahou.archives.gov.ua/file-viewer/23786), SHA-256 `94a1766e6feb3aff5713e72c78ce087c41aae6221fa2df39e72c85631b253799`).
  2. **V. Chernyavsky** (agent `137`, near Zernovo / Seredyna-Buda) to Organizational Bureau, CC CP(b)U (`Моховая-7`), **5 November 1919** (`11:15`; incoming stamp Moscow CC RCP(b) `6/XI 1919, Вход № 3739/с`) — `TsDAHOU f. 1, op. 18, spr. 38, f. 26` ([File 23787, image 49](https://e.tsdahou.archives.gov.ua/file-viewer/23787), SHA-256 `b670b25c88e4be10b7720a20cf6024419e9c76b9878b5fda0beb51fa39d0fd23`).
  - **Contemporary key witness (same shared cipher):** Sapozhnikov's handwritten letter of **13 October 1919** (`spr. 37, f. 14`, image 21, `104` cipher groups in 3 blocks) with its contemporary pencilled decipherment on the verso (`f. 14v`, image 22).
- **Prior art & honest framing:**
  - **Repository openness:** Confirmed **open** (`counted: true`, `verdict: "open"`, no existing `targets/` folder, no open/closed issues or PRs).
  - **Prior screening & vetting credit (`dbourdeau with Claude (Opus 5.6)`):** Seen by hunt lane `21/velikie` on 21 Dec 2026 and vetted on 27 Dec 2026 by **`dbourdeau with Claude (Opus 5.6)`** in `catalogue.json`, which first noted that a pencilled decipherment on `spr. 37, f. 14v` opens the cipher and quoted an unverified draft gist (*«Сейчас происходит перегруппировка дивизий на боевых участках … Я остаюсь здесь при … дивизии»* and *«был ли послан тов. Сотворенн[ый?]»*), noting that *"the text has not been read and written up. Division numbers and some groups are open."* Web and archival-inventory searches find no printed edition of these telegrams.
  - **Not blind to historical context:** Clear-text headers, senders, dates, Moscow addresses, the contemporary pencil crib on `f. 14v`, and plain-text reports in the same files (`spr. 37` and `spr. 38`) are directly visible in the archival scans; this work is a **first complete bare-ink diplomatic transcription, conflict-free homophonic key reconstruction with per-value provenance, Hughes-telegraph anomaly audit, and archival corroboration of every open item and division number**.
- **Complete volume sweep (`136` scans inspected):** Every image of `spr. 37` (`49` images, file `23786`) and `spr. 38` (`87` images, file `23787`) was visually inspected. No other enciphered telegrams and no standalone key sheets survive in either file; however, neighboring plain-text documents independently confirm every open historical detail in both target telegrams (`spr. 37, f. 17, 24, 29` for `f. 12`; `spr. 38, f. 23–25, 27–28` for `f. 26`).
- **Classification:** **Decoded** (shared two-figure homophonic substitution cipher `00`–`99`, with `07` = `,`, `08` = word space, `92` = `.`, plus crib-only codeword `06` = `предлагаем`).
  - **Target token coverage:** `180 / 188` bare-ink tokens mapped (`95.7%`): `f. 12` = `44 / 44` (`100.0%`, `0` garbles; inline clear `ПО` kept separate); `f. 26` = `136 / 144` (`94.4%`, `8` raw Hughes-telegraph garbles preserved verbatim unmapped: `637,01`, `100`, `A5`, `55`, `3`, `0-65`, `701,20,`, `8`).
  - **Exact unmodified whole-word count (strict raw decode, excluding inline clear `ПО`):**
    - **`f. 12`:** **`7 / 8` exact unmodified lexical words/abbreviations (`87.5%`)** (`Был`, `ли`, `послан`, `тов.`, `полот.`, `манд.`, `Львов`; `1` hole: `СОТВОРЕННЫ` missing final `-й`; or `5 / 7 = 71.4%` if unspaced `БЫЛЛИ` is counted as a single token).
    - **`f. 26`:** **`14 / 23` exact unmodified whole words (`60.9%`)** (`ПРОИСХОДИТ`, `НА`, `БОЕВЫХ`, `В`, `ПЕРЕХОДИТ`, `ШТАБ` ×2, `ДИВИЗИИ`, `А`, `ОТСЮДА`, `УХОДИТ`, `Я`, `ОСТАЮСЬ`, `ЗДЕСЬ`; `9` holes: `4` single-digit cipher slips, `2` unmapped garbled division numbers, `2` Hughes cluster/truncation garbles, and conservative `ПРИ[701,20,]` repeat).
    - **Combined target (`f. 12` + `f. 26`):** **`21 / 31` (`67.7%`)** exact unmodified lexical words. Because `f. 26` preserves genuine Hughes-telegraph garbles and single-digit slips verbatim, we classify the item honestly as **Decoded** rather than claiming a noise-free reading.
- **Attribution:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`).

---

## Key Hygiene, Provenance Split, and Out-of-Sample Validation

Every entry in `key.tsv` is single-valued (deterministic, zero conflicts) and occurs `>= 1×` in the corpus (`0` zero-occurrence entries anywhere). Active target codes (`f. 12` + `f. 26`) are strictly separated from crib-only codes (`f. 14` only):

| Key Partition | Distinct Codes | Attestation Split (`>=2×` + `1×`) | Provenance Breakdown |
|---|---|---|---|
| **Active target (`f. 12` + `f. 26`)** | **`62`** (`0` zero-occ.) | **`62 = 40 >=2× + 22 singletons (1×)`** *(bare-ink counts; `39 >=2× + 23 singletons` excluding `93`'s L4 `8→9` slip)* | `35` attested by `f. 14/14v` pencil crib & confirmed in target; `5` deduced in `f. 12` & independently confirmed in `f. 26` (`22, 38, 44, 47, 83`); `2` deduced in `f. 12` only (`03, 54`); `20` deduced in `f. 26` only (`12 >=2× + 8` singletons raw; `11 >=2× + 9` singletons non-slip semantic) |
| **Crib-only (`f. 14/14v` only)** | **`13`** (`0×` in target) | `13` (`06, 26, 27, 36, 40, 42, 45, 46, 53, 57, 60, 64, 69`) | Kept strictly in `scope=crib_only_f14` so the full 3-document cipher table (`75` entries = `57 >=2× + 18 singletons`) is reproducible without polluting the active target key |

### Out-of-Sample Held-Out Transfer (`f. 14/14v` Crib Alone → `f. 12` + `f. 26`)

Applying **only** the `48` codes observed in `f. 14`/`14v` blindly to the two held-out target telegrams yields immediate high-coverage Russian stems before fitting a single target-only value:

- **`f. 12` (`33 / 44 = 75.0%` tokens decoded out-of-sample):**
  `БЫ[38]ЛИ ПОС[54]АН Т[22]В.[47]ОТВОРЕНН[03] [ПО] П[22][38]ОТ.МАНД.[54][44]В[22][83] `
- **`f. 26` (`88 / 144 = 61.1%` tokens decoded out-of-sample; `121 / 188 = 64.4%` combined):**
  `АЕИЧА[47] [76]РО[63][90][21][22][94][79]Т [97]Е[82][637,01]УП[65][82]ОВК[89] Д[79][83]И[100][67] НА БОЕ[83]Ы[21] УЧА[90]ТК[89]А.В [00]ЕРНО[93][22] [97]ЕРЕХОДИТ [50]ТАБ [A5][55] ДИВ[63][00]И[79],А [93]ТА[96][3][0-65]ОТС[24]Д[89] У[21]О[94][79]Т.[12] [22][90]ТА[24]С[44] [11]ДЕ[47][75] [76]РИ[701,20,] Д[38][8][79][70][63]И.`
- **Monte Carlo permutation null test (`N = 10,000`, `seed = 13094`, standard Russian character-bigram rate on held-out `f. 12` + `f. 26`):**
  - **Crib-only `48`-code transfer (strictly out-of-sample):** observed **`39/50` (`78.0%`)** vs null `35.7% ± 8.5%`, **`z = +4.98`**, **`0 / 10000`** (`p < 0.0001`).
  - **Full `62`-code active target key:** observed **`94/122` (`77.0%`)** vs null `32.3% ± 5.6%`, **`z = +7.94`**, **`0 / 10000`** (`p < 0.0001`).

---

## 4× Bare-Ink Visual Audit & Archival Resolution of Open Items

1. **Zero key conflicts in `f. 14` (`51 = Е` vs `57 = А`; `56 = Х`):** High-resolution 4× crops of Sapozhnikov's handwriting on `spr. 37, f. 14` show that Sapozhnikov consistently crosses every digit `7` with a bold European horizontal crossbar (`17`, `27`, `07`, `72`, and `57` in `ОСТАВИЛ` and `РАБОТУ`), whereas `1` has only a slight top-left serif and no crossbar. Re-reading the four apparent `Е`-positions (`ОСТАВЛЕНИЕ` B1 L1 pos 7, `ГАЗЕТЧИКОВ` B1 L2 pos 17, `НЕПРОДЕРЖИТ` B1 L4 pos 10, `НИЧЕГО` B2 L1 pos 4) directly on bare ink shows all four are **`51 = Е`** (confirmed in `f. 26` `СЕЙЧАС`), while both `А`-positions (`ОСТАВИЛ` B2 L1 pos 13 and `РАБОТУ` B3 L1 pos 12) carry crisp crossbars (**`57 = А`**). Likewise B3 L1 pos 2 is crisp **`56 = Х`** (`ВХАРКОВЕ`), matching `56` in `СПЕЦИАЛЬНЫХ`. All seeming conflicts vanish completely.
2. **Exact date and meaning of `f. 12` (`ПОЛОТ. МАНД. ЛЬВОВ`):** The Moscow reception entry on `f. 12` dates the telegram precisely to **29 September 1919** (`Прин. 29/IX 1919 г. в 14 ч. 20 м.`, filed `29`, `13:20`). The abbreviation `ПОЛОТ.` (`34,22,38,72 -,25,92`) is **not** a typo for `ПОЛИТ.` (Political Department): in Sapozhnikov's own report in the same file (`spr. 37, f. 17`, 23 Oct 1919), he writes **`тов. Гаврилей № полот. 897`** (matching `№ мандата Ц.К. 897` in `f. 28`), establishing `полот. манд.` = **`полотняный мандат`** (a secret Bolshevik mandate printed on linen cloth for sewing into clothing across the White front line). Courier **`Львов`** (`54,44,19,22,83`) is independently listed as Sapozhnikov's cross-front courier in `spr. 37, f. 24` (item 7) and `f. 29` (item 5).
3. **`f. 26` Line 5 `93 80 41 96 /` = `ШТАБ` and `L4 93` (`8→9` slip):** Side-by-side 8× crops confirm that both `L4 pos 2` (`00 10 01 17 09 93 22` = `ЗЕРНОВО`) and `L5 pos 12` (`93 80 41 96`) are printed `93` in bare ink. On Line 5, `93 80 41 96` matches `L4`'s `50 80 13 15` (`ШТАБ`) by homophone rotation (`50→93`, `13→41`, `15→96`), is immediately bounded on the right by the contemporary clerk's word-boundary pen slash (`96 / 3`), and parallels Chernyavsky's own clear-text reports in `spr. 38, f. 23` and `f. 25` (*«штаб 57-ой дивизии отсюда должен уйти»*). `L4 pos 2` (`93` in `ЗЕРНОШО`) is therefore logged as an adjacent-digit `8→9` Hughes slip for `83 = В` (the exact inverse of the `9→8` slip `39→38` in `L7` `ДИВИЗИИ.`).
4. **Archival identification of the two garbled division numbers in `f. 26` (`A5 55` = `46th`, `3 0-65` = `57th`):** On `f. 26`, both division-number positions suffered Hughes-telegraph garbling (`L4`: `A5 55`, underlined in pencil by the clerk; `L5`: `3 0-65`, where the worn right wall of `0` resembles `C` across the tape; `L7`: `701,20,`, a garbled repeat of the immediately preceding `76 01,20,` = `ПРИ`). Because no digit sub-table (`0`–`9`) is attested in `f. 14` or `f. 12`, we leave all 8 garbled tokens **unmapped** in `key.tsv` rather than fabricating unattested entries. However, Chernyavsky's own plain-text reports in the **same archival file** establish both divisions unambiguously:
   - **`spr. 38, f. 23–24` (1 Nov 1919, Seredyna-Buda / Zernovo):** *«сейчас происходит перемещение дивизий и бригад на боевых участках. Так, например, штаб **57-ой** дивизии отсюда должен уйти, а сюда переезжает штаб **46-ой** дивизии… Придется остаться здесь при **46-ой**…»*
   - **`spr. 38, f. 25` (3 Nov 1919):** *«Теперь штаб **57-ой** дивизии уже выехал отсюда на Камаричи, а штаб **46-ой** сюда переехал и здесь остается.»*
   - **`spr. 38, f. 27` (8 Nov 1919, Kosior) & `f. 28` (10 Nov 1919, Rafail):** Kosior's 8 Nov letter acknowledges an earlier dispatch from the **57th Division**, while Rafail's 10 Nov reply to Chernyavsky's 3 Nov report directs him to *"remain in Zernovo with the staff of the **46th Division**."*
5. **Other bare-ink Hughes slips on `f. 26` (all kept verbatim in raw decode):**
   - `L1 pos 1`: `13` (`А`) for `16`/`53` (`С`) in `СЕЙЧАС` (`АЕИЧАС`).
   - `L2 pos 1`: `637,01` (garbled `Е/И + 27(Г) + 01(Р)`) + omitted `И` in `ПЕРЕГРУППИРОВКА`; `L2 pos 15`: `100` for `00(З)` + omitted `И` in `ДИВИЗИЙ`.
   - `L3 pos 15`: `59` (`А`) `6→9` slip for `56` (`Х`) in `УЧАСТКАХ.` (`УЧАСТКАА.`).
   - `L7 pos 12–13`: `38` (`Л`, `9→8` slip for `39=И`) and truncated `8` (for `83=В`) in `ДИВИЗИИ.` (`ДЛ[8]ИЗИИ.`).
   - Signature line: Hughes tape printed `ЦЕКАНАЖУ-13,АЕРНЯВСКІЙ-` (with `,` corrected in pencil to `7`, and `Ч` shifted to `А`).

---

## Raw Unedited Decodes, Normalized Russian Readings, and English Translations

### 1. Target Telegram 1 — Sapozhnikov (`spr. 37, f. 12`, 29 September 1919)

**Raw unedited cipher decode (`44 / 44` tokens mapped; inline clear `ПО` marked `[ПО]`):**
```text
БЫЛЛИ ПОСЛАН ТОВ.СОТВОРЕННЫ [ПО] ПОЛОТ.МАНД.ЛЬВОВ 
```

**Normalized Russian (full telegram with clear header and clear postscript):**
> **=НЕМЕДЛЕННО СООБЩИТЕ:** Был ли послан тов. Сотворенны[й] по полот[няному] манд[ату] Львов **за № А-10-Ф еще с 21 августа. По дороге заболел, находился в месте[чке] Забелишен Мог[илевской] губ., сейчас находится у меня. =Уполн[омоченный] по агентделам ЦК КПУ в районе 13 [армии] Сапожников.**

**English translation:**
> **IMMEDIATELY REPORT:** Was Comrade Sotvorenny sent on the linen mandate [in the name of] Lvov, **No. A-10-F, back on 21 August? He fell ill on the road, stayed in the town of Zabelishen, Mogilev Governorate, and is now with me. — Plenipotentiary for Agent Affairs of the CC CP(b)U in the 13th [Army] area, Sapozhnikov.**

### 2. Target Telegram 2 — Chernyavsky / Agent 137 (`spr. 38, f. 26`, 5 November 1919)

**Raw unedited cipher decode (`136 / 144` bare-ink tokens mapped; `8` Hughes garbles left verbatim in brackets):**
```text
АЕИЧАС ПРОИСХОДИТ ПЕР[637,01]УППРОВКА ДИВИ[100]Й НА БОЕВЫХ УЧАСТКАА.В ЗЕРНОШО ПЕРЕХОДИТ ШТАБ [A5][55] ДИВИЗИИ,А ШТАБ[3][0-65]ОТСЮДА УХОДИТ.Я ОСТАЮСЬ ЗДЕСЬ ПРИ[701,20,] ДЛ[8]ИЗИИ.
```

**Normalized Russian (with archival division identifications from `spr. 38, f. 23–25` & `f. 28`):**
> [С]ейчас происходит пер[ег]рупп[и]ровка диви[зи]й на боевых участка[х]. В Зерно[в]о переходит штаб [46-й] дивизии, а штаб [57-й] отсюда уходит. Я остаюсь здесь при д[ив]изии. **=Уполномоченный Цеканажу-137 Чернявский.**

**English translation:**
> At present a regrouping of divisions is taking place on the combat sectors. The staff of the [46th] Division is moving to Zernovo, while the staff of the [57th] is leaving here. I am remaining here with the division. **— Plenipotentiary of Tsekanazhu [CC CP(b)U] 137 Chernyavsky.**

### 3. Contemporary Key Witness — Sapozhnikov (`spr. 37, f. 14` + `f. 14v`, 13 October 1919)

**Raw unedited cipher decodes (`104 / 104` tokens mapped; `0` conflicts with `f. 14v` pencil decipherment):**
```text
Block 1: ОСТАВЛЕНИЕ СПЕЦИАЛЬНЫХ ГАЗЕТЧИКОВ.предлагаемЧЕМ СКОРЕЕ,ИБОКУРСДОЛГО НЕПРОДЕРЖИТ.
Block 2: НИЧЕГО НЕОСТАВИЛ.
Block 3: ВХАРКОВЕ АРАБОТУ
```

**Normalized Russian & English:**
> Block 1: *оставление специальных газетчиков. [предлагаем] чем скорее, ибо Курс[к] долго не продержит[ся].* ("leaving behind special newspaper-couriers. [We propose] as soon as possible, for Kursk will not hold out long.")
> Block 2: *ничего не оставил.* ("left nothing.")
> Block 3: *в Хар[ь]кове [н]а работу.* ("in Kharkov for work.")

---

## Inline Machine-Readable Verification Data

<details>
<summary>1. Inline key.tsv (byte-identical to companion key.tsv; SHA-256 db3b4ab93459698e...)</summary>

```tsv
code	value	scope	provenance	f14_count	f12_count	f26_count	target_count	total_count	target_tier	notes
00	З	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ЗЕРНОВО, ДИВИЗИИ)
01	Р	active_target	f14_crib_confirmed	3	1	3	4	7	>=2x	Attested by f.14/14v (СКОРЕЕ, КУРС, ПРОДЕРЖИТ); confirmed in f.12 and f.26
03	Ы	active_target	f12_only	0	1	0	1	1	1x	Deduced in f.12 (СОТВОРЕННЫ[Й]); singleton
05	Л	active_target	f14_crib_confirmed	3	1	0	1	4	1x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, ОСТАВИЛ); confirmed in f.12 (БЫЛЛИ)
07	,	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (скорее, ибо); confirmed in f.26 (дивизии, а)
08	<SPACE>	active_target	f14_crib_confirmed	6	3	17	20	26	>=2x	Word space across all 3 documents (26x total: 6x f.14, 3x f.12, 17x f.26)
09	О	active_target	f14_crib_confirmed	6	2	5	7	13	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, ГАЗЕТЧИКОВ, СКОРЕЕ, ИБО, ОСТАВИЛ, РАБОТУ); confirmed in f.12 and f.26
10	Е	active_target	f14_crib_confirmed	7	1	4	5	12	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, ЧЕМ, СКОРЕЕ, НЕПРОДЕРЖИТ, НЕОСТАВИЛ, ВХАРКОВЕ); confirmed in f.12 and f.26
11	З	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 (ЗДЕСЬ); singleton
12	Я	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 (Я ОСТАЮСЬ); singleton
13	А	active_target	f14_crib_confirmed	1	1	4	5	6	>=2x	Attested by f.14/14v (СПЕЦИАЛЬНЫХ); confirmed in f.12 (МАНД.) and f.26 (НА, ШТАБ, А; plus 1 slip in L1 СЕЙЧАС)
15	Б	active_target	f14_crib_confirmed	1	1	2	3	4	>=2x	Attested by f.14/14v (ИБО); confirmed in f.12 (БЫЛЛИ) and f.26 (БОЕВЫХ, ШТАБ)
16	С	active_target	f14_crib_confirmed	4	1	2	3	7	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, СКОРЕЕ, ОСТАВИЛ); confirmed in f.12 (ПОСЛАН) and f.26 (ОТСЮДА, ОСТАЮСЬ)
17	Н	active_target	f14_crib_confirmed	3	2	2	4	7	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, НЕПРОДЕРЖИТ); confirmed in f.12 and f.26
18	К	active_target	f14_crib_confirmed	3	0	1	1	4	1x	Attested by f.14/14v (ГАЗЕТЧИКОВ, СКОРЕЕ, КУРС); confirmed in f.26 (ПЕРЕГРУППИРОВКА)
19	В	active_target	f14_crib_confirmed	3	3	3	6	9	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, ВХАРКОВЕ x2); confirmed in f.12 and f.26
20	И	active_target	f14_crib_confirmed	5	1	3	4	9	>=2x	Attested by f.14/14v (ОСТАВЛЕНИЕ, СПЕЦИАЛЬНЫХ, ГАЗЕТЧИКОВ, ИБО, ОСТАВИЛ); confirmed in f.12 and f.26
21	Х	active_target	f26_only	0	0	3	3	3	>=2x	Confirmed 3x in f.26 (ПРОИСХОДИТ, БОЕВЫХ, УХОДИТ)
22	О	active_target	f12_confirmed_f26	0	3	3	6	6	>=2x	Deduced in f.12 (ТОВ., ПОЛОТ., ЛЬВОВ); confirmed 3x in f.26 (ПРОИСХОДИТ, ЗЕРНОВО, ОСТАЮСЬ)
23	Ч	active_target	f14_crib_confirmed	2	0	1	1	3	1x	Attested by f.14/14v (ГАЗЕТЧИКОВ, ЧЕМ); confirmed in f.26 (УЧАСТКАХ)
24	Ю	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ОТСЮДА, ОСТАЮСЬ)
25	Т	active_target	f14_crib_confirmed	1	2	4	6	7	>=2x	Attested by f.14/14v (ОСТАВИЛ); confirmed in f.12 (ТОВ., ПОЛОТ.) and f.26 (ПРОИСХОДИТ, УЧАСТКАХ, ПЕРЕХОДИТ, УХОДИТ)
29	Д	active_target	f14_crib_confirmed	1	1	5	6	7	>=2x	Attested by f.14/14v (ДОЛГО); confirmed in f.12 (МАНД.) and 5x in f.26
30	М	active_target	f14_crib_confirmed	1	1	0	1	2	1x	Attested by f.14/14v (ЧЕМ); confirmed in f.12 (МАНД.)
31	У	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (КУРС); confirmed in f.26 (УЧАСТКАХ)
34	П	active_target	f14_crib_confirmed	2	2	1	3	5	>=2x	Attested by f.14/14v (СПЕЦИАЛЬНЫХ, ПРОДЕРЖИТ); confirmed in f.12 (ПОСЛАН, ПОЛОТ.) and f.26 (ПЕРЕГРУППИРОВКА)
38	Л	active_target	f12_confirmed_f26	0	2	1	3	3	>=2x	Deduced 2x in f.12 (БЫЛЛИ, ПОЛОТ.); occurs in f.26 L7 as 9->8 slip for 39=И in ДИВИЗИИ
39	И	active_target	f14_crib_confirmed	2	0	4	4	6	>=2x	Attested by f.14/14v (ПРОДЕРЖИТ, НИЧЕГО); confirmed 4x in f.26
41	А	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (ОСТАВЛЕНИЕ); confirmed in f.26 L5 (ШТАБ)
43	К	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (ВХАРКОВЕ); confirmed in f.26 (УЧАСТКАХ)
44	Ь	active_target	f12_confirmed_f26	0	1	1	2	2	>=2x	Deduced in f.12 (ЛЬВОВ); confirmed in f.26 (ОСТАЮСЬ)
47	С	active_target	f12_confirmed_f26	0	1	2	3	3	>=2x	Deduced in f.12 (СОТВОРЕННЫ); confirmed 2x in f.26 (СЕЙЧАС, ЗДЕСЬ)
49	Р	active_target	f14_crib_confirmed	3	0	1	1	4	1x	Attested by f.14/14v (ПРОДЕРЖИТ, ВХАРКОВЕ, РАБОТУ); confirmed in f.26 (ПЕРЕХОДИТ)
50	Ш	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L4 (ШТАБ); singleton
51	Е	active_target	f14_crib_confirmed	4	0	1	1	5	1x	Attested 4x by f.14/14v (ОСТАВЛЕНИЕ, ГАЗЕТЧИКОВ, ПРОДЕРЖИТ, НИЧЕГО — bare ink 51, no crossbar); confirmed in f.26 (СЕЙЧАС)
52	Ы	active_target	f14_crib_confirmed	1	1	1	2	3	>=2x	Attested by f.14/14v (СПЕЦИАЛЬНЫХ); confirmed in f.12 (БЫЛЛИ) and f.26 (БОЕВЫХ)
54	Л	active_target	f12_only	0	2	0	2	2	>=2x	Deduced 2x in f.12 (ПОСЛАН, ЛЬВОВ)
56	Х	active_target	f14_crib_confirmed	2	0	1	1	3	1x	Attested 2x by f.14/14v (СПЕЦИАЛЬНЫХ, ВХАРКОВЕ); confirmed in f.26 (ПЕРЕХОДИТ)
58	Ч	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (НИЧЕГО); confirmed in f.26 (СЕЙЧАС)
59	А	active_target	f14_crib_confirmed	3	1	4	5	8	>=2x	Attested 3x by f.14/14v (ГАЗЕТЧИКОВ, ВХАРКОВЕ, АРАБОТУ); confirmed in f.12 (ПОСЛАН) and f.26 (СЕЙЧАС, УЧАСТКАХ, ОСТАЮСЬ; plus 1 slip in L3 УЧАСТКАА)
61	Д	active_target	f14_crib_confirmed	1	0	1	1	2	1x	Attested by f.14/14v (ПРОДЕРЖИТ); confirmed in f.26 L7 (ДИВИЗИИ)
63	И	active_target	f26_only	0	0	3	3	3	>=2x	Confirmed 3x in f.26 (ПРОИСХОДИТ, ДИВИЗИИ x2)
65	П	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L2 (ПЕРЕГРУППИРОВКА); singleton
66	Е	active_target	f14_crib_confirmed	1	0	2	2	3	>=2x	Attested by f.14/14v (СКОРЕЕ); confirmed 2x in f.26 (ПЕРЕХОДИТ, ЗДЕСЬ)
67	Й	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L2 (ДИВИЗИЙ); singleton
68	Н	active_target	f14_crib_confirmed	2	2	0	2	4	>=2x	Attested 2x by f.14/14v (НИЧЕГО, НЕОСТАВИЛ); confirmed 2x in f.12 (СОТВОРЕННЫ, МАНД.)
70	З	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L7 (ДИВИЗИИ); singleton
72	О	active_target	f14_crib_confirmed	5	2	2	4	9	>=2x	Attested 5x by f.14/14v (ДОЛГО x2, ПРОДЕРЖИТ, НИЧЕГО, ВХАРКОВЕ); confirmed in f.12 and f.26
75	Ь	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L7 (ЗДЕСЬ); singleton
76	П	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ПРОИСХОДИТ, ПРИ)
79	И	active_target	f26_only	0	0	5	5	5	>=2x	Confirmed 5x in f.26 (ПРОИСХОДИТ, ДИВИЗИЙ, ДИВИЗИИ x2, УХОДИТ)
80	Т	active_target	f14_crib_confirmed	1	1	4	5	6	>=2x	Attested by f.14/14v (РАБОТУ); confirmed in f.12 (СОТВОРЕННЫ) and 4x in f.26
82	Р	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ПЕРЕГРУППИРОВКА x2)
83	В	active_target	f12_confirmed_f26	0	1	2	3	3	>=2x	Deduced in f.12 (ЛЬВОВ); confirmed 2x in f.26 (ДИВИЗИЙ, БОЕВЫХ)
85	У	active_target	f14_crib_confirmed	1	0	2	2	3	>=2x	Attested by f.14/14v (РАБОТУ); confirmed 2x in f.26 (ПЕРЕГРУППИРОВКА, УХОДИТ)
89	А	active_target	f26_only	0	0	3	3	3	>=2x	Confirmed 3x in f.26 (ПЕРЕГРУППИРОВКА, УЧАСТКАХ, ОТСЮДА)
90	С	active_target	f26_only	0	0	3	3	3	>=2x	Confirmed 3x in f.26 (ПРОИСХОДИТ, УЧАСТКАХ, ОСТАЮСЬ)
92	.	active_target	f14_crib_confirmed	3	3	3	6	9	>=2x	Period/abbreviation stop across all 3 documents (9x total: 3x f.14, 3x f.12, 3x f.26)
93	Ш	active_target	f26_only	0	0	2	2	2	>=2x	Deduced in f.26 L5 (ШТАБ, bounded by clerk slash); also occurs in f.26 L4 as 8->9 slip for 83=В in ЗЕРНОВО (1 semantic + 1 slip)
94	Д	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ПРОИСХОДИТ, УХОДИТ)
96	Б	active_target	f26_only	0	0	1	1	1	1x	Deduced in f.26 L5 (ШТАБ, bounded by clerk slash); singleton
97	П	active_target	f26_only	0	0	2	2	2	>=2x	Confirmed 2x in f.26 (ПЕРЕГРУППИРОВКА, ПЕРЕХОДИТ)
06	предлагаем	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only single-group codeword matching f.14v pencil "предлагаем" between 92 and 23,10,30 (ЧЕМ)
26	З	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (ГАЗЕТЧИКОВ)
27	Г	crib_only_f14	f14_crib_only	3	0	0	0	3	crib_only	Crib-only: attested 3x by f.14/14v (ГАЗЕТЧИКОВ, ДОЛГО, НИЧЕГО); garbled as 7, inside f.26 L2 637,01
36	Ц	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (СПЕЦИАЛЬНЫХ)
40	Л	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (ДОЛГО)
42	Т	crib_only_f14	f14_crib_only	2	0	0	0	2	crib_only	Crib-only: attested 2x by f.14/14v (ОСТАВЛЕНИЕ, ГАЗЕТЧИКОВ)
45	В	crib_only_f14	f14_crib_only	2	0	0	0	2	crib_only	Crib-only: attested 2x by f.14/14v (ГАЗЕТЧИКОВ, ОСТАВИЛ)
46	Ь	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (СПЕЦИАЛЬНЫХ)
53	С	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (КУРС)
57	А	crib_only_f14	f14_crib_only	2	0	0	0	2	crib_only	Crib-only: attested 2x by f.14/14v (ОСТАВИЛ, РАБОТУ — bare ink 57 with bold crossbar on 7)
60	Ж	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (ПРОДЕРЖИТ)
64	Т	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (ПРОДЕРЖИТ)
69	Б	crib_only_f14	f14_crib_only	1	0	0	0	1	crib_only	Crib-only: attested by f.14/14v (РАБОТУ)
```

</details>

<details>
<summary>2. Inline tokens.tsv (byte-identical to companion tokens.tsv; SHA-256 ef91a1fa0c594676...)</summary>

```tsv
doc_id	folio	block	line	pos	raw_ink	token_class	decoded_raw	editorial_note
f14_crib	spr.37 f.14	B1	1	1	09	cipher	О	
f14_crib	spr.37 f.14	B1	1	2	16	cipher	С	
f14_crib	spr.37 f.14	B1	1	3	42	cipher	Т	
f14_crib	spr.37 f.14	B1	1	4	41	cipher	А	
f14_crib	spr.37 f.14	B1	1	5	19	cipher	В	
f14_crib	spr.37 f.14	B1	1	6	05	cipher	Л	
f14_crib	spr.37 f.14	B1	1	7	51	cipher	Е	Bare ink 51 (no crossbar on 1; compare crossbarred 7 in adjacent 17)
f14_crib	spr.37 f.14	B1	1	8	17	cipher	Н	
f14_crib	spr.37 f.14	B1	1	9	20	cipher	И	
f14_crib	spr.37 f.14	B1	1	10	10	cipher	Е	
f14_crib	spr.37 f.14	B1	2	11	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B1	2	12	16	cipher	С	
f14_crib	spr.37 f.14	B1	2	13	34	cipher	П	
f14_crib	spr.37 f.14	B1	2	14	10	cipher	Е	
f14_crib	spr.37 f.14	B1	2	15	36	cipher	Ц	
f14_crib	spr.37 f.14	B1	2	16	20	cipher	И	
f14_crib	spr.37 f.14	B1	2	17	13	cipher	А	
f14_crib	spr.37 f.14	B1	2	18	05	cipher	Л	
f14_crib	spr.37 f.14	B1	2	19	46	cipher	Ь	
f14_crib	spr.37 f.14	B1	2	20	17	cipher	Н	
f14_crib	spr.37 f.14	B1	2	21	52	cipher	Ы	
f14_crib	spr.37 f.14	B1	2	22	56	cipher	Х	
f14_crib	spr.37 f.14	B1	2	23	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B1	2	24	27	cipher	Г	
f14_crib	spr.37 f.14	B1	2	25	59	cipher	А	
f14_crib	spr.37 f.14	B1	2	26	26	cipher	З	
f14_crib	spr.37 f.14	B1	2	27	51	cipher	Е	Bare ink 51 (no crossbar on 1)
f14_crib	spr.37 f.14	B1	2	28	42	cipher	Т	
f14_crib	spr.37 f.14	B1	2	29	23	cipher	Ч	
f14_crib	spr.37 f.14	B1	2	30	20	cipher	И	
f14_crib	spr.37 f.14	B1	2	31	18	cipher	К	
f14_crib	spr.37 f.14	B1	2	32	09	cipher	О	
f14_crib	spr.37 f.14	B1	2	33	45	cipher	В	
f14_crib	spr.37 f.14	B1	3	34	92	cipher	.	
f14_crib	spr.37 f.14	B1	3	35	06	cipher	предлагаем	Single-group codeword matching f.14v pencil "предлагаем"
f14_crib	spr.37 f.14	B1	3	36	23	cipher	Ч	
f14_crib	spr.37 f.14	B1	3	37	10	cipher	Е	
f14_crib	spr.37 f.14	B1	3	38	30	cipher	М	
f14_crib	spr.37 f.14	B1	3	39	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B1	3	40	16	cipher	С	
f14_crib	spr.37 f.14	B1	3	41	18	cipher	К	
f14_crib	spr.37 f.14	B1	3	42	09	cipher	О	
f14_crib	spr.37 f.14	B1	3	43	01	cipher	Р	
f14_crib	spr.37 f.14	B1	3	44	10	cipher	Е	
f14_crib	spr.37 f.14	B1	3	45	66	cipher	Е	
f14_crib	spr.37 f.14	B1	3	46	07	cipher	,	Comma separator matching f.14v "скорее," and f.26 "дивизии, а"
f14_crib	spr.37 f.14	B1	3	47	20	cipher	И	
f14_crib	spr.37 f.14	B1	3	48	15	cipher	Б	
f14_crib	spr.37 f.14	B1	3	49	09	cipher	О	
f14_crib	spr.37 f.14	B1	3	50	18	cipher	К	
f14_crib	spr.37 f.14	B1	3	51	31	cipher	У	
f14_crib	spr.37 f.14	B1	3	52	01	cipher	Р	
f14_crib	spr.37 f.14	B1	3	53	53	cipher	С	Sapozhnikov omitted final К of Курск before 29 (ДОЛГО) and omitted 08 space
f14_crib	spr.37 f.14	B1	3	54	29	cipher	Д	
f14_crib	spr.37 f.14	B1	3	55	72	cipher	О	
f14_crib	spr.37 f.14	B1	3	56	40	cipher	Л	
f14_crib	spr.37 f.14	B1	4	57	27	cipher	Г	
f14_crib	spr.37 f.14	B1	4	58	72	cipher	О	
f14_crib	spr.37 f.14	B1	4	59	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B1	4	60	17	cipher	Н	
f14_crib	spr.37 f.14	B1	4	61	10	cipher	Е	
f14_crib	spr.37 f.14	B1	4	62	34	cipher	П	
f14_crib	spr.37 f.14	B1	4	63	01	cipher	Р	
f14_crib	spr.37 f.14	B1	4	64	72	cipher	О	
f14_crib	spr.37 f.14	B1	4	65	61	cipher	Д	
f14_crib	spr.37 f.14	B1	4	66	51	cipher	Е	Bare ink 51 (no crossbar on 1; compare crossbarred 07 directly above)
f14_crib	spr.37 f.14	B1	4	67	49	cipher	Р	
f14_crib	spr.37 f.14	B1	4	68	60	cipher	Ж	
f14_crib	spr.37 f.14	B1	4	69	39	cipher	И	
f14_crib	spr.37 f.14	B1	4	70	64	cipher	Т	
f14_crib	spr.37 f.14	B1	4	71	92	cipher	.	Sapozhnikov omitted reflexive suffix -ся before period 92 (f.14v supplies "не продержится")
f14_crib	spr.37 f.14	B2	1	72	68	cipher	Н	
f14_crib	spr.37 f.14	B2	1	73	39	cipher	И	
f14_crib	spr.37 f.14	B2	1	74	58	cipher	Ч	
f14_crib	spr.37 f.14	B2	1	75	51	cipher	Е	Bare ink 51 (no crossbar on 1; contrast adjacent crossbarred 27)
f14_crib	spr.37 f.14	B2	1	76	27	cipher	Г	
f14_crib	spr.37 f.14	B2	1	77	72	cipher	О	
f14_crib	spr.37 f.14	B2	1	78	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B2	1	79	68	cipher	Н	
f14_crib	spr.37 f.14	B2	1	80	10	cipher	Е	
f14_crib	spr.37 f.14	B2	1	81	09	cipher	О	
f14_crib	spr.37 f.14	B2	1	82	16	cipher	С	
f14_crib	spr.37 f.14	B2	1	83	25	cipher	Т	
f14_crib	spr.37 f.14	B2	1	84	57	cipher	А	Bare ink 57 (bold horizontal crossbar on 7 = А in ОСТАВИЛ)
f14_crib	spr.37 f.14	B2	1	85	45	cipher	В	
f14_crib	spr.37 f.14	B2	1	86	20	cipher	И	
f14_crib	spr.37 f.14	B2	1	87	05	cipher	Л	
f14_crib	spr.37 f.14	B2	1	88	92	cipher	.	
f14_crib	spr.37 f.14	B3	1	89	19	cipher	В	
f14_crib	spr.37 f.14	B3	1	90	56	cipher	Х	Bare ink 56 (= Х in ВХАРКОВЕ, identical to 56 in СПЕЦИАЛЬНЫХ)
f14_crib	spr.37 f.14	B3	1	91	59	cipher	А	
f14_crib	spr.37 f.14	B3	1	92	49	cipher	Р	
f14_crib	spr.37 f.14	B3	1	93	43	cipher	К	
f14_crib	spr.37 f.14	B3	1	94	72	cipher	О	
f14_crib	spr.37 f.14	B3	1	95	19	cipher	В	
f14_crib	spr.37 f.14	B3	1	96	10	cipher	Е	
f14_crib	spr.37 f.14	B3	1	97	08	cipher	<SPACE>	
f14_crib	spr.37 f.14	B3	1	98	59	cipher	А	Sapozhnikov omitted initial Н of НА before 59 (АРАБОТУ; f.14v supplies "на работу")
f14_crib	spr.37 f.14	B3	1	99	49	cipher	Р	
f14_crib	spr.37 f.14	B3	1	100	57	cipher	А	Bare ink 57 (bold horizontal crossbar on 7 = А in РАБОТУ)
f14_crib	spr.37 f.14	B3	1	101	69	cipher	Б	
f14_crib	spr.37 f.14	B3	1	102	09	cipher	О	
f14_crib	spr.37 f.14	B3	1	103	80	cipher	Т	
f14_crib	spr.37 f.14	B3	1	104	85	cipher	У	
f12_target	spr.37 f.12	B1	1	1	15	cipher	Б	
f12_target	spr.37 f.12	B1	1	2	52	cipher	Ы	
f12_target	spr.37 f.12	B1	1	3	38	cipher	Л	
f12_target	spr.37 f.12	B1	1	4	05	cipher	Л	
f12_target	spr.37 f.12	B1	1	5	20	cipher	И	
f12_target	spr.37 f.12	B1	1	6	08	cipher	<SPACE>	
f12_target	spr.37 f.12	B1	1	7	34	cipher	П	
f12_target	spr.37 f.12	B1	1	8	09	cipher	О	
f12_target	spr.37 f.12	B1	1	9	16	cipher	С	
f12_target	spr.37 f.12	B1	1	10	54	cipher	Л	
f12_target	spr.37 f.12	B1	1	11	59	cipher	А	
f12_target	spr.37 f.12	B1	2	12	17	cipher	Н	
f12_target	spr.37 f.12	B1	2	13	08	cipher	<SPACE>	
f12_target	spr.37 f.12	B1	2	14	25	cipher	Т	
f12_target	spr.37 f.12	B1	2	15	22	cipher	О	
f12_target	spr.37 f.12	B1	2	16	19	cipher	В	
f12_target	spr.37 f.12	B1	2	17	92	cipher	.	
f12_target	spr.37 f.12	B1	2	18	47	cipher	С	
f12_target	spr.37 f.12	B1	2	19	72	cipher	О	
f12_target	spr.37 f.12	B1	2	20	80	cipher	Т	
f12_target	spr.37 f.12	B1	2	21	19	cipher	В	
f12_target	spr.37 f.12	B1	2	22	09	cipher	О	
f12_target	spr.37 f.12	B1	2	23	01	cipher	Р	
f12_target	spr.37 f.12	B1	2	24	10	cipher	Е	
f12_target	spr.37 f.12	B1	2	25	17	cipher	Н	
f12_target	spr.37 f.12	B1	2	26	68	cipher	Н	
f12_target	spr.37 f.12	B1	2	27	03	cipher	Ы	03=Ы; final Й of Сотворенный omitted (or short form Сотворенны)
f12_target	spr.37 f.12	B1	2	28	ПО	clear_inline	[CLEAR:ПО]	Inline clear-text Russian preposition ПО on telegraph tape
f12_target	spr.37 f.12	B1	2	29	34	cipher	П	
f12_target	spr.37 f.12	B1	2	30	22	cipher	О	
f12_target	spr.37 f.12	B1	2	31	38	cipher	Л	
f12_target	spr.37 f.12	B1	2	32	72	cipher	О	
f12_target	spr.37 f.12	B1	3	33	25	cipher	Т	Preceded on tape by line-wrap hyphen -,25,92 (continuation of ПОЛОТ.)
f12_target	spr.37 f.12	B1	3	34	92	cipher	.	
f12_target	spr.37 f.12	B1	3	35	30	cipher	М	
f12_target	spr.37 f.12	B1	3	36	13	cipher	А	
f12_target	spr.37 f.12	B1	3	37	68	cipher	Н	
f12_target	spr.37 f.12	B1	3	38	29	cipher	Д	
f12_target	spr.37 f.12	B1	3	39	92	cipher	.	
f12_target	spr.37 f.12	B1	3	40	54	cipher	Л	
f12_target	spr.37 f.12	B1	3	41	44	cipher	Ь	
f12_target	spr.37 f.12	B1	3	42	19	cipher	В	
f12_target	spr.37 f.12	B1	3	43	22	cipher	О	
f12_target	spr.37 f.12	B1	3	44	83	cipher	В	
f12_target	spr.37 f.12	B1	3	45	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	1	1	13	cipher_slip	А	Bare ink crisp 13 (=А); 1-digit slip for 16 or 53 (=С) in СЕЙЧАС
f26_target	spr.38 f.26	B1	1	2	51	cipher	Е	
f26_target	spr.38 f.26	B1	1	3	20	cipher	И	20=И used for Й in СЕЙЧАС (standard telegraph orthography)
f26_target	spr.38 f.26	B1	1	4	58	cipher	Ч	
f26_target	spr.38 f.26	B1	1	5	59	cipher	А	
f26_target	spr.38 f.26	B1	1	6	47	cipher	С	
f26_target	spr.38 f.26	B1	1	7	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	1	8	76	cipher	П	
f26_target	spr.38 f.26	B1	1	9	01	cipher	Р	
f26_target	spr.38 f.26	B1	1	10	09	cipher	О	
f26_target	spr.38 f.26	B1	1	11	63	cipher	И	
f26_target	spr.38 f.26	B1	1	12	90	cipher	С	
f26_target	spr.38 f.26	B1	1	13	21	cipher	Х	
f26_target	spr.38 f.26	B1	1	14	22	cipher	О	
f26_target	spr.38 f.26	B1	1	15	94	cipher	Д	
f26_target	spr.38 f.26	B1	1	16	79	cipher	И	
f26_target	spr.38 f.26	B1	1	17	25	cipher	Т	
f26_target	spr.38 f.26	B1	1	18	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	1	19	97	cipher	П	
f26_target	spr.38 f.26	B1	1	20	10	cipher	Е	
f26_target	spr.38 f.26	B1	1	21	82	cipher	Р	
f26_target	spr.38 f.26	B1	2	22	637,01	garble_unmapped	[637,01]	Raw Hughes cluster 637,01 for Е/И + Г(27) + Р(01) in ПЕРЕГРУППИРОВКА; И also omitted between 65(П) and 82(Р)
f26_target	spr.38 f.26	B1	2	23	85	cipher	У	
f26_target	spr.38 f.26	B1	2	24	34	cipher	П	
f26_target	spr.38 f.26	B1	2	25	65	cipher	П	
f26_target	spr.38 f.26	B1	2	26	82	cipher	Р	
f26_target	spr.38 f.26	B1	2	27	09	cipher	О	
f26_target	spr.38 f.26	B1	2	28	19	cipher	В	
f26_target	spr.38 f.26	B1	2	29	18	cipher	К	
f26_target	spr.38 f.26	B1	2	30	89	cipher	А	Contemporary clerk pen slash after 89
f26_target	spr.38 f.26	B1	2	31	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	2	32	29	cipher	Д	
f26_target	spr.38 f.26	B1	2	33	79	cipher	И	
f26_target	spr.38 f.26	B1	2	34	83	cipher	В	
f26_target	spr.38 f.26	B1	2	35	39	cipher	И	
f26_target	spr.38 f.26	B1	2	36	100	garble_unmapped	[100]	Raw 3-digit token 100 for З(00) + omitted И in ДИВИЗИЙ
f26_target	spr.38 f.26	B1	2	37	67	cipher	Й	Contemporary clerk pen slash after 67
f26_target	spr.38 f.26	B1	2	38	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	2	39	17	cipher	Н	
f26_target	spr.38 f.26	B1	2	40	13	cipher	А	
f26_target	spr.38 f.26	B1	2	41	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	3	42	15	cipher	Б	
f26_target	spr.38 f.26	B1	3	43	09	cipher	О	
f26_target	spr.38 f.26	B1	3	44	10	cipher	Е	
f26_target	spr.38 f.26	B1	3	45	83	cipher	В	
f26_target	spr.38 f.26	B1	3	46	52	cipher	Ы	
f26_target	spr.38 f.26	B1	3	47	21	cipher	Х	Contemporary clerk pen slash after 21
f26_target	spr.38 f.26	B1	3	48	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	3	49	31	cipher	У	
f26_target	spr.38 f.26	B1	3	50	23	cipher	Ч	
f26_target	spr.38 f.26	B1	3	51	59	cipher	А	
f26_target	spr.38 f.26	B1	3	52	90	cipher	С	
f26_target	spr.38 f.26	B1	3	53	25	cipher	Т	
f26_target	spr.38 f.26	B1	3	54	43	cipher	К	
f26_target	spr.38 f.26	B1	3	55	89	cipher	А	
f26_target	spr.38 f.26	B1	3	56	59	cipher_slip	А	Bare ink crisp 59 (=А); 1-digit 6->9 slip for 56 (=Х) in УЧАСТКАХ; clerk pen slash after 59
f26_target	spr.38 f.26	B1	3	57	92	cipher	.	
f26_target	spr.38 f.26	B1	3	58	19	cipher	В	Contemporary clerk pen slash after 19
f26_target	spr.38 f.26	B1	3	59	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	3	60	00	cipher	З	
f26_target	spr.38 f.26	B1	3	61	10	cipher	Е	
f26_target	spr.38 f.26	B1	3	62	01	cipher	Р	
f26_target	spr.38 f.26	B1	3	63	17	cipher	Н	
f26_target	spr.38 f.26	B1	4	64	09	cipher	О	
f26_target	spr.38 f.26	B1	4	65	93	cipher_slip	Ш	Bare ink crisp 93 (=Ш); 1-digit adjacent-digit 8->9 Hughes slip for 83 (=В) in ЗЕРНОВО
f26_target	spr.38 f.26	B1	4	66	22	cipher	О	Contemporary clerk pen slash after 22
f26_target	spr.38 f.26	B1	4	67	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	4	68	97	cipher	П	
f26_target	spr.38 f.26	B1	4	69	10	cipher	Е	
f26_target	spr.38 f.26	B1	4	70	49	cipher	Р	
f26_target	spr.38 f.26	B1	4	71	66	cipher	Е	
f26_target	spr.38 f.26	B1	4	72	56	cipher	Х	
f26_target	spr.38 f.26	B1	4	73	72	cipher	О	
f26_target	spr.38 f.26	B1	4	74	29	cipher	Д	
f26_target	spr.38 f.26	B1	4	75	39	cipher	И	
f26_target	spr.38 f.26	B1	4	76	25	cipher	Т	Contemporary clerk pen slash after 25
f26_target	spr.38 f.26	B1	4	77	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	4	78	50	cipher	Ш	
f26_target	spr.38 f.26	B1	4	79	80	cipher	Т	
f26_target	spr.38 f.26	B1	4	80	13	cipher	А	
f26_target	spr.38 f.26	B1	4	81	15	cipher	Б	
f26_target	spr.38 f.26	B1	4	82	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	4	83	A5	garble_unmapped	[A5]	Garbled Hughes letter-shift token A5 (clerk underlined 08 A5 55); historically 46th Division per spr.38 f.23, f.25, f.28
f26_target	spr.38 f.26	B1	4	84	55	garble_unmapped	[55]	Unused code 55 paired with A5 (clerk pen slash after 55); historically 46th Division per spr.38 f.23, f.25, f.28
f26_target	spr.38 f.26	B1	5	85	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	5	86	29	cipher	Д	
f26_target	spr.38 f.26	B1	5	87	20	cipher	И	
f26_target	spr.38 f.26	B1	5	88	19	cipher	В	
f26_target	spr.38 f.26	B1	5	89	63	cipher	И	
f26_target	spr.38 f.26	B1	5	90	00	cipher	З	
f26_target	spr.38 f.26	B1	5	91	39	cipher	И	
f26_target	spr.38 f.26	B1	5	92	79	cipher	И	
f26_target	spr.38 f.26	B1	5	93	07	cipher	,	
f26_target	spr.38 f.26	B1	5	94	13	cipher	А	
f26_target	spr.38 f.26	B1	5	95	08	cipher	<SPACE>	Contemporary clerk pen slash through 08
f26_target	spr.38 f.26	B1	5	96	93	cipher	Ш	93=Ш in ШТАБ (homophone rotation from L4 50 80 13 15 -> 93 80 41 96)
f26_target	spr.38 f.26	B1	5	97	80	cipher	Т	
f26_target	spr.38 f.26	B1	5	98	41	cipher	А	
f26_target	spr.38 f.26	B1	5	99	96	cipher	Б	96=Б in ШТАБ; contemporary clerk drew word-boundary pen slash between 96 and 3
f26_target	spr.38 f.26	B1	5	100	3	garble_unmapped	[3]	Truncated/garbled token 3 after clerk slash; with 0-65 historically 57th Division per spr.38 f.23 and f.25
f26_target	spr.38 f.26	B1	5	101	0-65	garble_unmapped	[0-65]	Raw tape 0-65 (worn right wall of 0 resembles C across tape); historically 57th Division per spr.38 f.23 and f.25
f26_target	spr.38 f.26	B1	5	102	09	cipher	О	
f26_target	spr.38 f.26	B1	5	103	80	cipher	Т	
f26_target	spr.38 f.26	B1	5	104	16	cipher	С	
f26_target	spr.38 f.26	B1	5	105	24	cipher	Ю	
f26_target	spr.38 f.26	B1	6	106	29	cipher	Д	
f26_target	spr.38 f.26	B1	6	107	89	cipher	А	
f26_target	spr.38 f.26	B1	6	108	08	cipher	<SPACE>	Contemporary clerk pen slash after 08
f26_target	spr.38 f.26	B1	6	109	85	cipher	У	
f26_target	spr.38 f.26	B1	6	110	21	cipher	Х	
f26_target	spr.38 f.26	B1	6	111	72	cipher	О	
f26_target	spr.38 f.26	B1	6	112	94	cipher	Д	
f26_target	spr.38 f.26	B1	6	113	79	cipher	И	
f26_target	spr.38 f.26	B1	6	114	25	cipher	Т	
f26_target	spr.38 f.26	B1	6	115	92	cipher	.	Contemporary clerk pen slash after 92
f26_target	spr.38 f.26	B1	6	116	12	cipher	Я	
f26_target	spr.38 f.26	B1	6	117	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	6	118	22	cipher	О	
f26_target	spr.38 f.26	B1	6	119	90	cipher	С	
f26_target	spr.38 f.26	B1	6	120	80	cipher	Т	
f26_target	spr.38 f.26	B1	6	121	59	cipher	А	
f26_target	spr.38 f.26	B1	6	122	24	cipher	Ю	
f26_target	spr.38 f.26	B1	6	123	16	cipher	С	
f26_target	spr.38 f.26	B1	6	124	44	cipher	Ь	Contemporary clerk pen slash after 44
f26_target	spr.38 f.26	B1	6	125	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	6	126	11	cipher	З	
f26_target	spr.38 f.26	B1	7	127	29	cipher	Д	
f26_target	spr.38 f.26	B1	7	128	66	cipher	Е	
f26_target	spr.38 f.26	B1	7	129	47	cipher	С	
f26_target	spr.38 f.26	B1	7	130	75	cipher	Ь	
f26_target	spr.38 f.26	B1	7	131	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	7	132	76	cipher	П	
f26_target	spr.38 f.26	B1	7	133	01	cipher	Р	Bare ink comma-delimited 01,20, (part of 76 01 20 = ПРИ)
f26_target	spr.38 f.26	B1	7	134	20	cipher	И	Bare ink comma-delimited 01,20, (part of 76 01 20 = ПРИ)
f26_target	spr.38 f.26	B1	7	135	701,20,	garble_unmapped	[701,20,]	Garbled Hughes repeat 701,20, echoing preceding 76 01,20, (missing 6 and space)
f26_target	spr.38 f.26	B1	7	136	08	cipher	<SPACE>	
f26_target	spr.38 f.26	B1	7	137	61	cipher	Д	
f26_target	spr.38 f.26	B1	7	138	38	cipher_slip	Л	Bare ink crisp 38 (=Л); 1-digit adjacent-digit 9->8 Hughes slip for 39 (=И) in ДИВИЗИИ
f26_target	spr.38 f.26	B1	7	139	8	garble_unmapped	[8]	Single digit 8; truncated 83 (=В) in ДИВИЗИИ
f26_target	spr.38 f.26	B1	7	140	79	cipher	И	
f26_target	spr.38 f.26	B1	7	141	70	cipher	З	
f26_target	spr.38 f.26	B1	7	142	63	cipher	И	
f26_target	spr.38 f.26	B1	7	143	39	cipher	И	
f26_target	spr.38 f.26	B1	7	144	92	cipher	.	
```

</details>
