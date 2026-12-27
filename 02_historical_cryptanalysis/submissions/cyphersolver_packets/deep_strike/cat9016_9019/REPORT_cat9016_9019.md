# Cryptanalytic Report: Soviet SWET 1921 Order `028` — Cat #9019 and Blind Holdout Cat #9016 (29 June 1921)

**Attribution:** Google Gemini (via Google Antigravity)
**Archive Source:** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 3, PDF pp. 44–45, 66, 73–75
**Cipher System:** SWET 1921 Russian (frozen `targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, combined with **novel 29-column transposition Order `028`**)
**Publication Status:** Both dispatches (text and transposition Order `028`) are unpublished; neither appears in `targets/swet1921/` (which contains 53 distinct solved orders across 116 dispatches), *Documents of Soviet Foreign Policy* vol. IV, or *Soviet–German Relations* vol. II.
**Classification:** **Decoded and read in full** (with minor single-digit radio-reception slips and one dropped 5-digit group per wire explicitly documented; raw unedited output is strictly separated from cleaned Russian readings).

---

## 1. Executive Summary

Two open same-day Berlin → Moscow Soviet diplomatic radiograms intercepted by the Polish Cipher Bureau on 29 June 1921 — **Cat #9019** (wire 572/582, relay 338, 998 digits) and **Cat #9016** (wire 586, relay 332, 346 digits) — share **novel SWET 1921 transposition Order `028`**, previously absent from `targets/swet1921/pool.tsv` and `wires.json`.

Using a **ciphertext-only search with respect to key material** strictly on **Cat #9019** (998 digits, with zero look at Cat #9016), we recovered the complete 29-column transposition permutation:

```tsv
code	source	width	order
028	P9019	29	12 17 22 7 18 20 26 15 0 4 9 1 23 6 13 16 21 24 27 10 14 28 8 3 19 25 11 5 2
```

Applied **blindly with zero permutation parameters fitted** to **Cat #9016** (346 digits), Order `028` immediately decodes Cat #9016 into fluent Russian (`z = +17.22`, `0/5000` on uncollated single-witness handwritten ink; `z = +18.80`, `0/5000` on witness-collated HW+TY).

| Wire | Role | Digits (Pairs) | Stream Variant | SWET Table Score (`z`, `N=5000`) | Disjoint DVP 4-gram LM (`z`, `N=5000`) | Literal Words |
|---|---|---:|---|---:|---:|---:|
| **Cat #9019** (wire 572/582) | Fitted | 998 (499) | Uncollated HW (`pp. 73–75`) | `+0.989153` (`z = +31.99`, `0/5000`) | `-2.280363` (`z = +19.74`, `0/5000`) | 64/84 (76.2%) |
| **Cat #9019** (wire 572/582) | Fitted | 998 (499) | Collated HW+TY (`+11` TY digits) | `+1.112905` (`z = +33.42`, `0/5000`) | `-2.164442` (`z = +21.09`, `0/5000`) | 72/84 (85.7%) |
| **Cat #9016** (wire 586) | **Blind Holdout** | 346 (173) | Uncollated HW (`p. 66`) | `+0.840115` (`z = +17.22`, `0/5000`) | `-2.511167` (`z = +9.49`, `0/5000`) | 20/34 (58.8%) |
| **Cat #9016** (wire 586) | **Blind Holdout** | 346 (173) | Collated HW+TY (`+8` TY digits) | `+1.051265` (`z = +18.80`, `0/5000`) | `-2.277817` (`z = +10.91`, `0/5000`) | 26/34 (76.5%) |

---

## 2. Archival Witnesses, Indicators, and Exact Counter-Gap Proofs

Both dispatches survive in two independent Polish Cipher Bureau receptions inside `I.301.8.660/3`:
- **Cat #9019 (relay 338, 29 June 1921, Brodowski → Chicherin):**
  - **Handwritten witness (`pp. 73–75`, signed *odebrał plut. Wasilewski*):** Header reads `Nr 338 Berlin w 223 - 30/6 - 330 - Tschitscherin Moscou funkspruch numer 582 vom 29 juni 1921 swet!`. Complete 214 five-digit groups (212 after removing Wasilewski's uncorrected 2-group repetition `93073 02161` immediately before `93073 02261` after counter `00075` on p. 74 rows 3–4).
  - **Typed witness (`p. 45`, signed *przyjęli kapr. Ostrowski i Sierpiński*):** Header reads `nr 338 berlin w 113 30/6 3,10s- Tchitcherin moscou-funkspruch nummer 572 40 m 29 juni 1921 swet`. Contains 212 aligned groups (after removing the 4-group typed repetition `12920 62876 11681 15391` + struck-through `XXXXX` on row 2, and normalizing `0050.` on row 5 to `00050`).
  - **Indicators (`decimal.txt`):**
    - `early` (3rd digits of body groups 1–10): HW `78988 48498` → Order **`028`**, length `198` (1-digit slip `8` for `7` at body 7); TY `70988 47498` → Order `528` (1-digit slip `0` for `8` at body 2), length **`998`**.
    - `late` (body groups 201–202, identical in BOTH witnesses): `67718 83348` → length **`998`**, Order **`028`**.
  - **Counter proof of 1 dropped group:** Counters `00025`, `00050`, `00075`, `00100`, `00150`, `00175`, `00200` all stand exactly 25 body groups apart (24 + opener = 25 before `00025`), EXCEPT between `00100` (body 99) and `00125` (body 123), which contains **24** body groups instead of 25 in both witnesses. Inserting one missing 5-digit group (`?????`) between `00100` and `00125` gives `995 + 5 = 1000` digits, minus `fill = 2` (from terminal `84100` / `94100`) = **`998` digits**, matching both indicators exactly. Decryption uniquely pins the missing group to 0-based body index `109` (1-based body slot 110); its five missing digits are uniquely reconstructed from context (for commentary only, never inserted for scoring) as **`15068`** (`пилсу[д]ского`, `[ре]зультат`, `ук[ре]пление`, `[к]рестьянского`, `центр[из]ма`).

- **Cat #9016 (relay 332, 29 June 1921, Brodowski → Chicherin):**
  - **Handwritten witness (`p. 66`, signed *odebrał plut. Wasilewski*):** Header reads `Nr 332 Berlin 88-30 Tschitscherin Moscou funkspruch numer 586 vom 29 juni 1921 swet!`. Complete 76 five-digit groups (zero dotted gaps).
  - **Typed witness (`p. 44`):** Header reads `Nr,332 berlin 8830 Tchitcherin moscou-funkspruch nummer 586 von 29 juni 1921 swet`. Omits 1 group (`91780`) and 5 groups before `00050` (`11643 78319 21825 74483 80290`) and marks three partial dotted groups (`542..`, `66...`, `48...`), while independently preserving 8 single-digit corrections over p. 66.
  - **Indicators & counter proof of 1 dropped group:**
    - `00025` appears after only **23** body groups instead of 24 (raw idx 24), while `00050` follows exactly 25 body groups later.
    - Observed `early = 15078 04021` decodes to Order **`028`** and length `341`, whereas `late = 10226 19188` (before `50000`, `fill = 4`) decodes to length **`346`** and Order **`028`**.
    - Blind application of Order `028` uniquely pins the dropped group to **0-based body index `9` (1-based body slot 10)** — the final early-indicator group! Dropping body slot 10 simultaneously explains BOTH anomalies: `21141` (true body slot 11, 3rd digit `1`) slid into slot 10, turning `early[9]` from `6` (`04026 → 346`) into `1` (`04021 → 341`), and `345 + 5 - 4 = 346`. All five digits of the missing 10th group are uniquely reconstructed from context + early indicator (for commentary only) as **`65638`** (`переда[ю]`, `Лежа[ва]`, `early[9]=6`, `распо[р]яжения`, `стра[хо]вания`).

---

## 3. Recovery Methodology & Blind Holdout Protocol

1. **Key-table verification:** Digit frequencies of Cat #9019 (`[13.19, 15.81, 11.18, 10.27, 9.16, 8.96, 6.95, 7.45, 7.25, 9.77]%`) closely match the frozen SWET 1921 Russian distribution (`L1 = 6.10%` vs `20.91%` from uniform).
2. **Width discovery & recovery strictly on Cat #9019:** Masking the 24-group gap interval (`00100..00125`, stream offsets `485..610`) guaranteed zero positional drift across the remaining 873/998 digits. A compiled C++20/OpenMP multi-restart simulated-annealing scan across all widths `w = 14..32` using the exact frozen `targets/swet1921` scoring table (verified to `5.45e-11` parity against `wires.json` wire `638`) produced a single sharp spike at **`w = 29`** (`+0.1573` vs `-0.27..-0.50` for all other widths), locking 11 consecutive anchor columns. Sliding-window left/right chaining from those anchors closed the exact 29-column cycle with `+1`-row wraparound, and exhaustive evaluation over all `29` rotations × `25` gap slots (`99..123`) uniquely locked Order `028` and `gap = 109` (`+0.989153`, locally optimal under all 2-swaps).
3. **Blind out-of-sample test on Cat #9016:** Freezing Order `028` with zero re-fitting, applying it to Cat #9016 (`p. 66` uncollated HW) yielded `+0.840115` (`z = +17.22`, `0/5000`) at `gap = 9` (and `+0.671861` even at `gap = 10`).
4. **Dinome attestation across the pair:** Against the 100-entry frozen `targets/swet1921/key.tsv` table, **91/100** dinomes occur across `#9019` + `#9016`: on collated HW+TY, `79` attested `>= 2x` + `12` singletons `1x` (`9` unused, `65` shared between fitted `#9019` and blind holdout `#9016`); on uncollated HW, `80` attested `>= 2x` + `11` singletons `1x` (`9` unused, `67` shared).

---

## 4. Readings, Translations, and Witness Apparatus

### 4.1 Cat #9019 — Wire 572/582 (29 June 1921, Brodowski → Chicherin)

- **Raw unedited decode (uncollated HW `pp. 73–75`, `gap=109`):**
  `проц.номерапльтьвосемьодин.националтиредемократывторжествебеноидекларациивсеимезаявилиформальноопереходеотполитиетсвободныхруккоткрытоиоппозициииведутповсеилиниияруюаттакупротивправительства.дляновогоположенияхарактерныдвафакта?вопервыхзптнаетотразразделпрошелрезчепрежнегомеждуправымиицшантромзптчтодолжноусилитьсвязьцентровыхгруппслевымигруппами.вовторыхруководствособытиямиконцентрировалосьневруках"пилсла?ского"зпта"вилса"и?зультатобозвчаетук?плениеименноелементов?рестьянскогоцентр?ма.левотирекрестьянсдягруппа"выбаволене"останетсяначастичноиоппозиции.ноглавнаяборьбапроисетпеждутеперешнеилевотирецентровоикомбинациеииправыми.наетотразправительствонадеетсяиметибольшинствонабыимеиврстдлибудетспешисасвыборами.прод.следует`
- **Raw unedited decode (collated HW+TY, `gap=109`):**
  `проц.номерапятьвосемьодин.националтиредемократывторжествебеноидекларациивсеимезаявилиформальноопереходеотполитиетсвободныхруккоткрытоиоппозициииведутповсеилиниияруюаттакупротивправительства.дляновогоположенияхарактерныдвафакта?вопервыхзптнаетотразразделпрошелрезчепрежнегомеждуправымиицшантромзптчтодолжноусилитьсвязьцентровыхгруппслевымигруппами.вовторыхруководствособытиямиконцентрировалосьневруках"пилсу?ского"зпта"вилса"и?зультатобозначаетук?плениеименноелементов?рестьянскогоцентр?ма.левотирекрестьянскаягруппа"вызволене"останетсяначастичноиоппозиции.ноглавнаяборьбапроидетмеждутеперешнеилевотирецентровоикомбинациеииправыми.наетотразправительствонадеетсяиметьбольшинствовбыимеиврядлибудетспешисасвыборами.прод.следует`

**Cleaned Russian reading** *(editorial restorations in `[brackets]`; `?` at `два факта?` is literal dinome `61` = colon/punctuation in `key.tsv`)*:
> Про[д]. номера пять восемь один. Национал-демократы в торжестве[н]ной декларации в сейме заявили формально о переходе от полити[ки] свободных рук к открытой оппозиции и ведут по всей линии ярую аттаку против правительства. Для нового положения характерны два факта[:] во-первых, на этот раз раздел прошел резче прежнего между правыми и ц[е]нтром, что должно усилить связь центровых групп с левыми группами. Во-вторых, руководство событиями концентрировалось не в руках «Пилсу[д]ского», а «Ви[то]са», и [ре]зультат обозначает ук[ре]пление именно элементов [к]рестьянского центр[из]ма. Лево-крестьянская группа «Вызволене» останется на частичной оппозиции. Но главная борьба пройдет между теперешней лево-центровой комбинацией и правыми. На этот раз правительство надеется иметь большинство в [се]йме и вряд ли будет спеши[ть] с выборами. Прод. следует.

**English translation:**
> Continuation of number 581. The National Democrats, in a solemn declaration in the Sejm, formally announced their transition from a policy of free hands to open opposition and are conducting a fierce attack against the government all along the line. Two facts characterize the new situation: first, this time the split between the right and the center ran sharper than before, which should strengthen the link between the center groups and the left groups. Second, leadership of events has been concentrated not in the hands of "Piłsudski" but of "Witos", and the result signifies the strengthening precisely of the elements of peasant centrism. The left-peasant group "Wyzwolenie" will remain in partial opposition. However, the main struggle will take place between the present left-center combination and the right. This time the government hopes to have a majority in the Sejm and is unlikely to rush into elections. To be continued.

**Collation choices from Typed witness (`p. 45`) over Handwritten witness (`pp. 73–75`):**

| Body group | Digit | Handwritten | Typed (selected) | Plaintext effect |
|---:|---:|---|---|---|
| 29 | 5 | `8` | `7` | в (в сейме, p467) |
| 55 | 3 | `8` | `1` | из (центризма, p341; with GAP.5=8) |
| 55 | 4 | `1` | `8` | ка (крестьянская, p355) |
| 63 | 2 | `7` | `1` | ме (между, p406) |
| 96 | 4 | `7` | `8` | на (обозначает, p307) |
| 106 | 2 | `7` | `8` | я (пять, p008) |
| 118 | 2 | `2` | `5` | ть (иметь, p460) |
| 118 | 3 | `5` | `2` | я (вряд ли, p474) |
| 143 | 2 | `7` | `1` | у (Пилсудского, p282) |
| 179 | 2 | `8` | `7` | де (пройдет, p404) |
| 192 | 4 | `7` | `1` | з (Вызволене, p365) |

**Remaining single-digit reception slips confirmed in native 300-DPI ink spot-check (kept raw in verbatim decodes):**
- `pair 2` (`про[ц].` → `про[д].`): `64.4 = 2` (`27922` in both witnesses; `21` for `91`).
- `pair 38` (`торжестве[бе]нои` → `торжестве[н]нои`): `30.5 = 4` (`91574` on p. 73, dotted on p. 45; `43` for `23`).
- `pair 71` (`полити[ет]` → `полити[ки]`): `44.5 = 3` (`77643` in both witnesses; `30` for `80`).
- `pair 194` (`ц[ша]нтром` → `ц[е]нтром`): `4.2 = 1` HW (`51859`) / `3` TY (`53859`), vs `0` (`40 = е`).
- `pair 294` (`"ви[л]са"` → `"ви[то]са"`): `157.1 = 0` (`04108` HW / `04208` TY; `07` for `97`).
- `pair 468` (`в[бы]име` → `в[се]име`): `78.1 = 8` (`81139` HW, `.7139` TY; `88` for `87`).
- `pair 483` (`спеши[са]` → `спеши[ть]`): `78.2 = 1` (`81139` HW, `7` in `.7139` TY; `19` for `59`).

---

### 4.2 Cat #9016 — Wire 586 (29 June 1921, Brodowski → Chicherin) [BLIND HOLDOUT]

- **Raw unedited decode (uncollated HW `p. 66`, `gap=9`):**
  `переда?шичаровкукрасина"лежа?настаиваетнаотменераспо?яженияопрекращениистра?ваниягрузов.переговоритеобекамвваскве.ясчитаюстраховлоуввидуувеличенияразмеровинашихоперацииненужнои."двадцатььвятагоиюнянрстосемьдесятшестьазапнидлянатекомвнешторжыомонякову`
- **Raw unedited decode (collated HW+TY, `gap=9`):**
  `переда?шичаровкукрасина"лежа?настаиваетнаотменераспо?яженияопрекращениистра?ваниягрузов.переговоритеобетомвмоскве.ясчитаюстраховлоуввидуувеличенияразмеровнашихоперацииненужнои."двадцатьдевятагоиюнянрстосемьдесятшестьазаполдлянаркомвнешторжстомонякову`

**Cleaned Russian reading** *(editorial restorations in `[brackets]`; literal `азапол` retained verbatim)*:
> Переда[ю] ши[ф]ровку Красина: «Лежа[ва] настаивает на отмене распо[р]яжения о прекращении стра[хо]вания грузов. Переговорите об этом в Москве. Я считаю страхов[к]у ввиду увеличения размеров наших операций ненужной.» Двадцать девятого июня нр сто семьдесят шесть `азапол` для Наркомвнештор[га] Стомонякову.

**English translation:**
> I am transmitting Krasin's cipher telegram: "Lezhava [A. M. Lezhava, Deputy People's Commissar of Foreign Trade] insists on revoking the order discontinuing the insurance of cargoes. Discuss this in Moscow. I consider insurance unnecessary in view of the increased scale of our operations." 29 June, No. 176, `azapol` [unexpanded literal tag], for Narkomvneshtorg, to Stomonyakov [B. S. Stomonyakov, Soviet Trade Representative in Berlin].

**Collation choices from Typed witness (`p. 44`) over Handwritten witness (`p. 66`):**

| Body group | Digit | Handwritten | Typed (selected) | Plaintext effect |
|---:|---:|---|---|---|
| 3 | 5 | `6` | `5` | ст (Стомонякову, p165) |
| 22 | 4 | `9` | `7` | в (размеров, p101) |
| 32 | 5 | `6` | `3` | р (Наркомвнешторга, p156) |
| 37 | 4 | `8` | `7` | л (азапол, p151) |
| 49 | 3 | `9` | `3` | по (азапол, p150) |
| 60 | 1 | `8` | `7` | то (об этом, p067) |
| 60 | 5 | `8` | `7` | де (девятого, p125) |
| 62 | 3 | `8` | `7` | мо (в Москве, p070) |

**Remaining single-digit reception slips confirmed in native 300-DPI ink spot-check (kept raw in verbatim decodes):**
- `pair 5` (`ши[ча]ровку` → `ши[ф]ровку`): `47.3 = 4` (`74483` clear crossed `4` on p. 66, omitted on p. 44; `44` for `54`).
- `pair 85` (`страхов[ло]у` → `страхов[к]у`): `17.3 = 0` (`71033` clear `0` in both witnesses; `60` for `69`).
- `pair 164` (`внештор[ж]` → `внештор[га]`): `28.2 = 7` (`67066` clear `7` on p. 66, `66...` on p. 44; `73` for `83`).

---

## 5. Complete Typed-vs-Handwritten Discrepancy Logs

### 5.1 Cat #9019 (`48` differing groups across 212 aligned groups)

| Raw idx | Body idx | Handwritten | Typed |
|---:|---:|---|---|
| 2 | 2 | `53821` | `53011` |
| 4 | 4 | `51859` | `53859` |
| 7 | 7 | `15898` | `15798` |
| 15 | 15 | `57530` | `57520` |
| 30 | 29 | `13628` | `136?7` |
| 31 | 30 | `91574` | `9157?` |
| 41 | 40 | `43497` | `42497` |
| 49 | 48 | `11299` | `11219` |
| 50 | 49 | `89751` | `79751` |
| 54 | 52 | `10905` | `10005` |
| 55 | 53 | `13140` | `12140` |
| 57 | 55 | `57812` | `57182` |
| 58 | 56 | `37428` | `07428` |
| 61 | 59 | `31705` | `31795` |
| 65 | 63 | `57109` | `51109` |
| 68 | 66 | `73594` | `594??` |
| 75 | 73 | `07346` | `97346` |
| 81 | 78 | `81139` | `?7139` |
| 85 | 82 | `01944` | `01994` |
| 90 | 87 | `18139` | `17139` |
| 92 | 89 | `25824` | `25814` |
| 94 | 91 | `02252` | `42025` |
| 97 | 94 | `22581` | `22471` |
| 99 | 96 | `14476` | `14486` |
| 100 | 97 | `17527` | `17517` |
| 106 | 102 | `26412` | `28412` |
| 110 | 106 | `07890` | `08790` |
| 114 | 110 | `87183` | `77183` |
| 116 | 112 | `25543` | `25542` |
| 119 | 115 | `97885` | `97785` |
| 122 | 118 | `62592` | `65292` |
| 127 | 123 | `08294` | `07294` |
| 130 | 125 | `89386` | `89376` |
| 146 | 141 | `47657` | `48657` |
| 148 | 143 | `57094` | `51094` |
| 151 | 146 | `54916` | `92?16` |
| 161 | 155 | `50612` | `?0612` |
| 163 | 157 | `04108` | `04208` |
| 170 | 164 | `11550` | `11549` |
| 178 | 172 | `31913` | `31923` |
| 182 | 175 | `16065` | `17065` |
| 186 | 179 | `18903` | `17903` |
| 187 | 180 | `74300` | `74200` |
| 191 | 184 | `81191` | `71191` |
| 192 | 185 | `31336` | `33236` |
| 199 | 192 | `02572` | `02512` |
| 208 | 200 | `57006` | `57906` |
| 211 | 203 | `84100` | `94100` |

### 5.2 Cat #9016 (`20` differing/omitted groups across 76 aligned groups)

| Raw idx | Body idx | Handwritten | Typed |
|---:|---:|---|---|
| 3 | 3 | `25006` | `25005` |
| 22 | 22 | `79490` | `79470` |
| 27 | 26 | `54253` | `542..` |
| 28 | 27 | `91780` | `-----` |
| 29 | 28 | `67066` | `66...` |
| 31 | 30 | `17036` | `27036` |
| 33 | 32 | `51206` | `51203` |
| 38 | 37 | `21484` | `21475` |
| 45 | 44 | `11643` | `-----` |
| 46 | 45 | `78319` | `-----` |
| 47 | 46 | `21825` | `-----` |
| 48 | 47 | `74483` | `-----` |
| 49 | 48 | `80290` | `-----` |
| 51 | 49 | `93934` | `80344` |
| 53 | 51 | `61569` | `01569` |
| 56 | 54 | `44988` | `44987` |
| 62 | 60 | `81238` | `71237` |
| 64 | 62 | `64860` | `64760` |
| 66 | 64 | `48701` | `48...` |
| 69 | 67 | `15810` | `15819` |

---

## 6. Reproducibility

Run the standalone stdlib verifier in this directory:
```bash
python -B verify_cat9016_9019.py
```
It checks the SHA-256 of `key.tsv`, verifies exact deterministic inversion and forward re-encryption on all witnesses of `#9019` and `#9016`, and confirms parity with all recorded decodes and Monte Carlo control metrics.
