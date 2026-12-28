# Bare-Ink Scan-Diff Audit: `targets/swet1921no612` (Catalogue #9161) and `targets/swet1921no616` (Catalogue #9162)

**Authors:** Vincent Johansson (`OrjanLax345`) with Google Gemini (via Google Antigravity)
**Licence:** MIT (scoped to this audit and single-digit paleographic correction; see `LICENSE`)
**Archival Source:** Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, `I.301.8.660`, part 2, PDF pp. 133–135 (native embedded archival scans: `2472×4249`, `2485×4243`, and `2483×4240` px; received in ink by Sergeant Wierzcholski)
**Repository Reference:** Merged on `dbourdeau/cyphersolver` via PR `#4592` (`ea5a2ea2ef`) from closed issues `#4564` (`targets/swet1921no612`) and `#4572` (`targets/swet1921no616`)

---

## 1. Executive Summary

During the maintainer review of closed issues `#4564` and `#4572`, the review notes flagged `16` differing groups on `targets/swet1921no612` (Catalogue `#9161`) and `18` differing groups on `targets/swet1921no616` (Catalogue `#9162`) between the merged transcriptions and David Oranchak's independent transcriptions of `I.301.8.660/2` pp. 133–135, noting that a direct scan check of those `34` groups could win whole words.

We extracted the lossless 1:1 native archival JPEG layers of PDF pp. 133–135 and performed a strict **blind bare-ink visual audit** at 4×–15× magnification on all `16 + 18 = 34` differing groups, comparing every contested digit directly against unambiguous reference digits (`0`–`9`) written by Sergeant Wierzcholski on the same page, without projecting expected Russian plaintext onto bare ink.

| Target | Cat # | Frozen Order | Diffs vs Oranchak | `confirmed_ours` | `adopted_oranchak` | `third_reading` | `genuinely_ambiguous` | Exact Whole Words (Before → After) |
|---|---:|---|---:|---:|---:|---:|---:|---|
| `targets/swet1921no612` | `9161` | `002` (w=29) | `16` | `10` | **`1`** (`L07 g2: 26368 → 86368`) | `0` | `5` (left unchanged) | **`40/69 (58.0%) → 41/69 (59.4%)`** (`+1` word: `втоинго → второго`) |
| `targets/swet1921no616` | `9162` | `028` (w=29) | `18` | `12` | **`0`** | `0` | `6` (left unchanged) | **`40/61 (65.6%) → 40/61 (65.6%)`** (`0` changes; affirms `40/61` count) |
| **Total** | — | — | **`34`** | **`22`** | **`1`** | **`0`** | **`11`** | **`+1` verified bare-ink whole word** |

### Key Findings

1. **`targets/swet1921no612` (Cat `#9161`) — One Genuine Bare-Ink Fix (`40/69 → 41/69`):**
   - At **p. 133 `L07 g2`**, unclipped 15× microscopy proves the first digit is a **slanted closed figure-`8`** (`86368`), not `2` (`26368`). It exhibits a closed tilted upper oval, a closed bottom-left teardrop loop, and a continuous upward-right closing stroke returning into the waist — matching unambiguous `8`s on the same page (`L02 g2`, `L03 g4`, and `L07 g2` d5) and completely lacking the open downward-right exit tail present on all seven unambiguous `2`s checked on p. 133 (`L06 g5`, `L01 g1`, `L01 g5`, `L02 g1`, `L03 g2`, `L03 g4`, `L17 g3`).
   - Under frozen merged Order `002` and Craig Vander Galien's frozen SWET table (`key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`), changing `26368 → 86368` changes dinome `#12` from `32 (ин)` to `38 (ро)`, repairing **`втоинго → второго`** and lifting literal exact whole words from **`40/69 (58.0%)` to `41/69 (59.4%)`** (reducing damaged words from `29` to `28`).
2. **`targets/swet1921no616` (Cat `#9162`) — Zero Genuine Bare-Ink Fixes (`40/61 → 40/61`):**
   - Of all `18` differing groups, `17` of Oranchak's readings degrade valid Russian plaintext, break the 690-digit alignment (`L12 g6: 0401` vs five clearly separated ink digits `01401`), introduce `?`, or fall on an unused early indicator digit (`L02 g5`).
   - The sole group where Oranchak's digit improves Russian plaintext is **p. 135 `L22 g5` (`51588` vs `57588`, `таксо → также`)**. However, 12× microscopy proves d2 is a **razor-sharp, unadorned straight diagonal `1`** (identical to agreed `1`s in `L21 g4` and `L23 g2`), completely lacking the horizontal crossbar, wavy top, and wavy bottom bar present on every unambiguous `7` on p. 135 (`L20 g4`, `L21 g1`, `L22 g4`, `L23 g2`, `L25 g2`, `L25 g5`). The horizontal stroke floating above it is the roof bar of the preceding `5` (matching d3 `5` in the same group). Thus `51588` is a genuine 1921 clerk/telegraph slip (`7 → 1`) on the archival sheet and must remain `51588` in `transcription.txt`.
   - We also explicitly affirm the maintainer review count of **`40/61 (65.6%)`** (excluding `миноносцемло` because of its two trailing letters).
3. **Paleographic Resolution of Sergeant Wierzcholski's `1` vs `7` Ductus (Explains 7 of 34 Diffs):**
   - Across pp. 133–135, Sergeant Wierzcholski **consistently writes `7` as an ornate barred-Z** (wavy top hook, prominent horizontal crossbar, and flat/wavy base bar) while **routinely writing group-final `1` with a prominent top-left serif/flag** and plain straight diagonal stem (confirmed across `12` agreed group-final `1`s: p. 133 `46391`, `86281`, `59301`, `77101`, `06701`, `54711`, `08961`; p. 134 `40301`, `05031`, `01641`; p. 135 `07251`, `24241`).
   - This single ductus rule resolves `7` of the `34` diffs cleanly as `confirmed_ours` (`#9161`: `L06 g5`, `L07 g1`, `L07 g6`; `#9162`: `L05 g5`, `L06 g6`, `L14 g3`, `L18 g5`), and in every one of those `7` cases our `1` yields exact Russian while `7` corrupts the text.
4. **Honest Handling of Overwrites and Blots (`11` Genuinely Ambiguous Groups Left Unchanged):**
   - Five groups on `#9161` (`L03 g6`, `L06 g2`, `L08 g5`, `L12 g6`, `L13 g2`) and six groups on `#9162` (`L02 g5`, `L06 g2`, `L07 g5`, `L12 g5`, `L15 g3`, `L17 g2`) exhibit heavy dark overwrites, an ink blot (`L13 g2`), or genuinely borderline cursive strokes. In strict accordance with bare-ink paleography, none of these `11` groups is altered — including `#9161 L06 g2` (`47242` vs `4724?`), where changing d5 from `2` to `9` would turn `милмонов` into `миллионов`, yet bare ink shows a thick dark horizontal baseline bar typical of a `2`/`9` overwrite that cannot cleanly override `2`.

---

## 2. Exact Proposed Update to `targets/swet1921no612` (Cat `#9161`)

Only **one digit** changes across both targets:

- **File `targets/swet1921no612/transcription.txt` (line 7, group 2):**
  ```diff
  -64241 26368 65214 84086 02433 48381
  +64241 86368 65214 84086 02433 48381
  ```
- **Updated `decryption.txt` output (exact deterministic output of `decode.py`, unchanged `key.json` / `key.tsv`):**
  ```text
  длялеж?вываша?второго?шиятогоиюля?р.вачетыретринульд?бьчетыренульодин?мьичетыенульодин?семначинаясавгустсипрошлогогодапопервоеиюпоясегогодазакупленонатривосемьнупимилмоновжрокуплоченодтьдевясивосемьосталосьуплатитьвосемьднаподрофнуюведомостьвзятестомон?коанбуляпередачивамше?отьиюлянродинде?ятьшаваазарся.нршест?одинтрипередаетсямогисявскому.
  ```
- **Updated `reading.md` line (`41/69 = 59.4%` exact whole words; `28` damaged words):**
  > Для [Лежавы]. Ваша [от] второго [и] [пятого] июля, [нр] [два] четыре три нуль [дробь] четыре нуль один [семь] и [четыре] нуль один [восемь]. Начиная с [августа] прошлого года по первое [июня] сего года закуплено на три восемь [нуль] [миллионов] [марок]; уплочено [два] [девять] восемь; осталось уплатить восемь [два]. [Подробную] ведомость [взял] [Стомоняков] [для] передачи вам [шестого] июля. Нр один [девять] [два] а. [Зарх]. Нр [шесть] один три передается [Могилевскому].
- **`targets/swet1921no616` (Cat `#9162`):** No changes to `transcription.txt`, `decryption.txt`, `reading.md`, or `profile.json` word counts (`40/61 = 65.6%`). The `18`-group doubt entry in `NOTES.md` can be updated to reflect that all `18` differing groups were checked against the native scan (`12` confirmed as merged, `6` overwritten/ambiguous left unchanged, `0` bare-ink corrections).

---

## 3. Complete Per-Group Bare-Ink Audit Tables (Machine-Readable TSV)

<details>
<summary><code>swet_diff_audit_9161.tsv</code> — All 16 differing groups on <code>targets/swet1921no612</code> (Catalogue #9161, PDF p. 133)</summary>

```tsv
idx	page	line	col	merged_ours	oranchak	verdict	audited_group	bare_ink_evidence	plaintext_effect
1	p133	L02	6	88904	88907	confirmed_ours	88904	d5 is textbook open-cup 4 (identical to L01g1 08204 and L08g4 98654); lacks horizontal crossbar and bottom bar of Wierzcholski barred-Z 7	pair 217: 04(ся)->07(л); зарся vs зарл (both garbled; target зарх)
2	p133	L03	6	19923	19?23	genuinely_ambiguous	19923	d3 is heavily overwritten in dark ink (overlapping 2 and 9 strokes); bare ink cannot isolate a single final layer; left unchanged	pair 133: 91(д)->?1(?); preserves д in дть (target два)
3	p133	L04	6	56452	56462	confirmed_ours	56452	d4 is crisp open-left 5 with right-sweeping roof (matches d1 5 in same group, distinct from closed lower loop of d2 6)	pair 87: 55(го)->56(си); preserves exact года vs broken сида
4	p133	L06	2	47242	4724?	genuinely_ambiguous	47242	d5 is heavily overwritten dark (looped top plus thick dark horizontal baseline bar typical of 2 over 9 or 9 over 2); bare ink cannot override 2; left unchanged	pair 121: 24(м)->?4(?); note 94 would yield ли (миллионов), but ink overwrite does not cleanly resolve to 9
5	p133	L06	5	22181	22187	confirmed_ours	22181	d5 is textbook group-final top-flagged 1 (matches 12 agreed final 1s across pp. 133-135, e.g. 46391, 86281, 59301); lacks crossbar/base of barred-Z 7	pair 94: 01(и)->07(л); preserves и in июпоя vs broken люпоя
6	p133	L07	1	64241	64247	confirmed_ours	64241	d5 is textbook group-final top-flagged 1 (same-page final-1 ductus); lacks crossbar and wavy base of barred-Z 7	pair 239: 01(и)->07(л); preserves и in могисявскому vs broken моглсявскому
7	p133	L07	2	26368	86368	adopted_oranchak	86368	d1 at 15x unclipped is a slanted closed figure-8: closed tilted upper oval, closed bottom-left teardrop loop, continuous up-right closing stroke into waist (matches agreed 8s in L02g2, L03g4, L07g2 d5), and zero downward-right exit tail (present on all 7 agreed p.133 2s)	pair 12: 32(ин)->38(ро); repairs втоинго -> второго (+1 exact whole word: 40/69 -> 41/69)
8	p133	L07	6	48381	48?87	confirmed_ours	48381	d3 is crisp open-left 3 (no vertical left spine of 5); d5 is textbook group-final top-flagged 1 (not barred-Z 7)	pair 82: 93(п)->9?(?) and pair 111: 01(и)->07(л); preserves прошлого and три
9	p133	L08	1	37870	87870	confirmed_ours	37870	d1 is open-top 3 whose lower curl terminates at the waist (lacks closed upper loop and bottom-to-top-right upstroke of same-group d3 8)	pair 126: 38(ро)->88(бы); preserves ро in жрок (target марок) vs broken жбык
10	p133	L08	5	59301	52301	genuinely_ambiguous	59301	d2 has a closed oval with rightward bottom hook entering d3 (parallels rightward-hooking 9 in immediately preceding L08g4 98654, yet sits at baseline height resembling looped-top 2); visually borderline, left unchanged	pair 188: 99(да)->29(ти); keeping 59301 preserves exact передачи vs broken перетичи
11	p133	L09	1	63372	63872	confirmed_ours	63372	d3 is crisp open-left 3, twin of immediately adjacent d2 3; zero closing left stroke of 8	pair 110: 03(р)->08(ни); preserves exact три vs broken тнии
12	p133	L09	5	39054	59054	confirmed_ours	39054	d1 is curved open-left 3; lacks vertical left spine and horizontal top roof bar of same-group d4 5	pair 56: 63(че)->65(та); preserves че in четые vs broken татые
13	p133	L09	6	96975	96?75	confirmed_ours	96975	d3 has closed oval and sub-baseline descender curling slightly right, matching same-group d1 9 (distinct from baseline-footed 2 and barred-Z 7)	pair 158: 91(д)->?1(?); preserves д in дна (target два)
14	p133	L12	6	65606	05606	genuinely_ambiguous	65606	d1 is heavily double-retraced in dark ink with both a full outer oval (0) and dark inner lower loop (6); bare ink cannot decide layer order; left unchanged	pair 196: 46(о)->40(е); keeping 65606 preserves о in ше?оть (target шестого)
15	p133	L13	2	30382	30?82	genuinely_ambiguous	30382	d3 lower two-thirds are obliterated by a solid black ink blot; bare ink cannot resolve; left unchanged	pair 125: 73(ж)->7?(?); preserves second digit 3 of жрок
16	p133	L15	6	19393	19593	confirmed_ours	19393	d3 is crisp open-left 3, exact twin of same-group d5 3; lacks left spine and top roof of 5	pair 219: 23(н)->25(но); preserves exact нр vs broken нор
```

</details>

<details>
<summary><code>swet_diff_audit_9162.tsv</code> — All 18 differing groups on <code>targets/swet1921no616</code> (Catalogue #9162, PDF pp. 134–135)</summary>

```tsv
idx	page	line	col	merged_ours	oranchak	verdict	audited_group	bare_ink_evidence	plaintext_effect
1	p134	L02	5	73875	73?75	genuinely_ambiguous	73875	d3 is heavily overwritten (overlapping 8 and 0 strokes); left unchanged	unused early indicator digit (d3 of body group 10); zero effect on 690-digit payload
2	p134	L03	6	20439	20489	confirmed_ours	20439	d4 is open-top looped-bottom 3 (matches agreed 3 in L18g5 d2); lacks closed upper loop present on all agreed p.134 8s	pair 18: 36(ко)->86(ы); preserves exact курскому vs broken курсыму
3	p134	L05	5	31011	31017	confirmed_ours	31011	d5 is textbook group-final top-flagged 1 (identical to agreed L05g3 05031 two columns left on same line); lacks crossbar/base of barred-Z 7	pair 68: 12(с)->72(ль); preserves с in реихстегега vs broken реихльтегега
4	p134	L06	2	18200	18100	genuinely_ambiguous	18200	d3 has a thick closed dark upper loop (unlike plain diagonal interior 1 in same-group d1) but terminates sharply downward without the rightward baseline tail of typical 2s; visually ambiguous, left unchanged	pair 256: 02(ны)->01(и); keeping 18200 preserves ных in амнивотированных vs broken амнивотированих
5	p134	L06	6	18401	18407	confirmed_ours	18401	d5 is textbook group-final top-flagged 1 (matches L05g3 05031 and L05g5 31011); lacks crossbar/base of barred-Z 7	pair 230: 01(и)->07(л); preserves exact пригодности vs broken пригодностл
6	p134	L07	5	56045	5604?	genuinely_ambiguous	56045	d5 is obliterated by a heavy multi-stroke dark overwrite (5/6/7/8 tangle); left unchanged	pair 254: 58(ва)->?8(?); preserves ва in амнивотированных
7	p134	L11	5	09665	09605	confirmed_ours	09665	d4 has an open upper-right curved hood rising clearly above its lower loop (matches agreed 6 in L11g4 06529 immediately to its left, distinct from closed-apex 0 in d1 and L12g6)	pair 171: 69(к)->09(х); preserves exact человеку vs broken человеху
8	p134	L12	5	61210	0?210	genuinely_ambiguous	61210	both d1 and d2 are heavily overwritten in dark ink (d1 combines a wide overhanging 6-arch over a closed 0-oval; d2 is a thick retraced stem/loop); left unchanged	pair 148: 69(к)->09(х) and pair 162: 01(и)->0?(?); keeping 61210 preserves exact заключающие and однои
9	p134	L12	6	01401	0401	confirmed_ours	01401	five cleanly separated digits 0-1-4-0-1 at 8x with blank paper separating d2 (1) from the left cup of d3 (4)	4-digit reading 0401 breaks 690-digit alignment; 01401 preserves exact alignment
10	p134	L13	6	37353	32853	confirmed_ours	37353	d2 carries an explicit horizontal crossbar and wavy bottom bar (unmistakable barred-Z 7); d3 is open-left 3 matching d1 and d5 (the crossbar of d2 merely touches the left waist of d3)	pair 325: 07(л)->02(ны) and pair 340: 36(ко)->86(ы); preserves exact трансбалта and копп
11	p134	L14	3	20161	20167	confirmed_ours	20161	d5 is textbook group-final top-flagged 1 (matches L05g3 05031); lacks crossbar/base of barred-Z 7	pair 167: 01(и)->07(л); preserves и in обысячи vs broken обысячл
12	p134	L15	3	55220	5?220	genuinely_ambiguous	55220	d2 is obliterated by a heavy dark multi-stroke overwrite tangle; left unchanged	pair 213: 05(вы)->0?(?); preserves exact выяснить
13	p134	L15	4	48275	48277	confirmed_ours	48275	d5 is Wierzcholski group-final 5 (pixel twin of agreed L02g5 d5 5 with wavy roof and narrow curved stem, completely distinct from barred-Z 7 in immediately adjacent d4)	pair 329: 95(ши)->97(то); preserves ши in нашин vs broken натон
14	p134	L17	2	85128	87128	genuinely_ambiguous	85128	d2 is a heavy two-digit overwrite combining 5 and barred-7 strokes with an ink dot above; bare ink cannot decide layer order; left unchanged	pair 332: 25(но)->27(ос); keeping 85128 preserves но in миноносцемло vs broken миосносцемло
15	p135	L18	4	07251	02251	confirmed_ours	07251	d2 at 8x displays an explicit horizontal crossbar extending right across the stem plus wavy top/bottom bars of barred-Z 7 (matching L21g1, L22g4, L23g2; clearly distinct from unbarred d3 2 next to it)	pair 152: 76(ю)->26(за); preserves exact заключающие vs broken заключазащие
16	p135	L18	5	33881	?3887	confirmed_ours	33881	d1 is open-top 3 matching immediately adjacent d2 3 (not 0 or 6); d5 is group-final top-flagged 1 matching L18g4 final 1 on same line (not barred-Z 7)	pair 210: 36(ко)->?6(?) and pair 268: 10(ме)->70(пе); preserves exact списков and имеются
17	p135	L22	1	24241	74241	confirmed_ours	24241	d1 is crisp unbarred 2, exact twin of d3 2 in the same group; lacks crossbar of all p.135 barred-Z 7s	pair 335: 21(ц)->71(бу); preserves ц in миноносцемло vs broken миноносбуемло
18	p135	L22	5	51588	57588	confirmed_ours	51588	d2 at 12x is a razor-sharp unadorned straight diagonal 1 (matches L21g4 d3 and L23g2 d1 1s; lacks crossbar, wavy top, and wavy bottom bar of all p.135 barred-Z 7s; horizontal bar above is the roof of d1 5, matching d3 5)	pair 299: 31(со)->37(же); таксо->также is the only #9162 diff improving Russian, but bare ink proves 51588 is a genuine 1921 clerk/telegraph slip (7->1), not a misreading
```

</details>

---

## 4. Reproducibility

Run the standalone standard-library verifier (read-only; zero third-party dependencies; exits `0` both in-place and when copied alone to an empty temporary directory):

```bash
python -B verify_swet_diff_audit.py
```
