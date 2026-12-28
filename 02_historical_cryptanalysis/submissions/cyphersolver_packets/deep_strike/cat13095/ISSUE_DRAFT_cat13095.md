# Catalogue #13095: Decipherment and Bare-Ink Audit of Sevastopol to Moscow Radiogram `SER no. 286` (`more nr 3`, Dec 1920, CAW-WBH `I.301.8.664` pt. 1, PDF pp. 104–107)

- **Catalogue entry:** `#13095` — Sevastopol to Moscow, radiogram `SER no. 286` on decaying munitions in the harbour magazines (`cls: A`, currently `open`)
- **Archival source:** Central Military Archive — Military Historical Bureau (**CAW-WBH**, Warsaw), NDWP Division II, **`I.301.8.664`**, part 1, PDF pp. 104–107 (archive folios `103–106`; form nos. `87–90`; Polish intercept ref. `722/I–IV`), [Wayback scan](https://web.archive.org/web/20200703173143id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_1.pdf#page=104)
- **Prior work credited:**
  - **dbourdeau (23 Dec 2026 screening draft in `catalogue.json`):** recovered the keyword **`МОРЕ`** and alternating additives **`128732` / `237821`** and recorded a partial draft reading not yet written up.
  - **`targets/dubinushka1920` and `targets/moskva1920`:** documented the identical 29-letter alternating-columnar table construction and `128732` / `237821` additive pair from the Polish cipher bureau sheet (`CAW-WBH I.301.8.631` pt. 1, PDF p. 80).
- **Result:** **Decoded** — full bare-ink transcription and verification of all **93 received groups** across **9 cipher insertions** embedded in clear Russian prose, plus complete clear-text header/body/sign-off transcription.
  - **Exact unmodified received whole cipher words:** **`16 / 32` (`50.0%`)** in standard/period Russian orthography under the cipher's `й→и` folding rule (`19 / 32 = 59.4%` including `3` unmodified words reflecting the 1920 encipherer's own phonetic/orthographic spelling: `колосальное`, `взрывчетых`, `угражают`; `13 / 32 = 40.6%` slip-affected or truncated).
  - **Group-level fidelity:** **`80 / 93` (`86.0%`)** clean under strictly literal unmodified alternation (`81 / 93 = 87.1%` once spurious duplicate `B5.08` `579252` is skipped to restore additive `B` on `B5.09` `518054 → ва[33]`). Every bare-ink clerk/transmission slip is preserved verbatim in `groups.tsv` and logged separately with exact page, folio, and line coordinates.
- **Contributor & Licence:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — MIT License (scoped to original transcriptions, key table, audit tables, verification script, and commentary; CAW-WBH scans excluded).

---

## Cipher System Explanation (Verified Against `dubinushka1920` and `moskva1920`)

1. **Key indicator on scan:** Clear header line `p. 104 L04` explicitly gives **`more nr 3`**.
2. **29-letter Cyrillic table (`море`, width 4):**
   - Alphabet: `абвгдежзиклмнопрстуфхцчшщьыюя` (29 letters; `ё й ъ э` excluded, `й` folded to `и`).
   - Write keyword `море` across row 1, then unused alphabet letters in rows of width 4:
     ```text
     м о р е
     а б в г
     д ж з и
     к л н п
     с т у ф
     х ц ч ш
     щ ь ы ю
     я
     ```
   - Number columns alternating from left (downwards) and right (upwards): col 1 down (`01–08`), col 4 up (`09–15`), col 2 down (`16–22`), col 3 up (`23–29`). The exact same table builder reproduces both `targets/dubinushka1920/key.json` (`29/29`) and `targets/moskva1920/key.json` (`29/29`).
   - **Pair attestation in `#13095` clean groups (`81` aligned clean groups):** **`27 / 29`** pairs attested (`24` at `>= 2×` + `3` singletons `10=ш, 17=б, 22=ь`); **`2 / 29`** (`11=ф, 21=ц`) do not occur in this message, are fixed strictly by the `море` table rule, and are omitted from `key.tsv` (`27` active letter entries = `24 >= 2× + 3` singletons, `0` unused, plus the `33` terminal padding marker).
3. **Alternating additives & reset rule:**
   - Subtract **`A = 128732`** and **`B = 237821`** alternately (`mod 1,000,000`).
   - Each of the **9 cipher insertions** resets to **`A = 128732`** on its first group, and runs continuously across the `p. 104 → p. 105` page break inside `B2`.
4. **Terminal `33` padding marker:**
   - A 2-letter final group is padded with **`33`** before adding `A`/`B`: cleanly attested **4×** (`B2.18` `387954 → 150133 = ем[33]`, `B3.07` `291565 → 162833 = ов[33]`, `B8.04` `400654 → 162833 = ов[33]`, and `B5.09` `518054 → 280233 = ва[33]` after skipping spurious duplicate `B5.08`).
   - A 1-letter final group uses doubled **`3333`** before adding `A`/`B`: seen in repaired `B7.08` (`391154 - 237821 = 153333 = е[33][33]`; raw ink has 7 digits `3911254`).

---

## Notable Bare-Ink & Archival Findings (Direct Inspection of Unwatermarked Native Scans)

Extracting the underlying native JPEG scan layer (`~2442×2019` px per page, without the PDF watermark overlay) and inspecting every contested group at 3×–6× zoom resolved four points that single-pass readings missed:

1. **Date on the intercept is December 1920 (`27/12` and `28/XII`), not November 1920:**
   - `p. 104 L02` Soviet transmission header: **`27/12 = 1205 =`** (27 December 1920, 12:05).
   - `p. 104` top-right Polish reception log: **`2375 28/XII 1600`** (clear Roman `XII` with overbar and underbar).
   - `p. 107 L11` Polish operator sign-off: **`28/XII stop 1320 stop st. szer Dudek`** (clear Roman `XII`).
   - Corroborated by the immediately preceding sheet in the same folder (`PDF p. 103`, folio `102`, form `86`), dated `24/12` and `24/XII`.
2. **Addressee on `p. 104 L03`:**
   - Bare ink reads **`1205 = moskwa, cus, čreskonfrzbyru =`** — i.e., **Moscow**, **`ЦУС` / `ЧУС`** (Central Supply Administration), and **`Чрезкомвзрыву`** (dative of *Чрезкомвзрыв*, Extraordinary Commissar of Ammunition and Explosives Depots, established by RVSR Order No. 836 of 15 May 1920), rather than the Cheka.
3. **Spurious duplicated group `B5.08` (`579252`) explains `B5.09` (`518054 → ва[33]`):**
   - On `p. 106 L03`, `B5.07` is `279252` (`- A = 150520 = ест`), followed by `B5.08` `579252` (repeating the last five digits `79252` with a retouched leading `5`), followed by `B5.09` `518054` (clean cursive `0` with horizontal connecting tail in d4). Skipping the stuttered duplicate `B5.08` restores additive `B = 237821` on `B5.09`, giving **`518054 - 237821 = 280233 = ва[33]`**, completing **`отвозимаго огнеимущества`** cleanly.
4. **Strict separation of clerk self-corrections vs. true bare-ink slips:**
   - **`7` clerk self-corrections** (heavy pencil overwrite resolving cleanly to the intended digit): `B1.07` (`331548`, `4` over `6`), `B2.13` (`220737`), `B3.04` (`279449`), `B5.05` (`390245`, `4` over `6`), `B6.09` (`248961`, `4` over `1`), `B9.07` (`231355`, `3` over `8`), `B9.10` (`519129`, heavy tall `1` over `6`/`0` → `вия`).
   - **`12` genuine bare-ink slips & anomalies kept verbatim (never normalized: `11` mid-message defects + `1` terminal cutoff garble at `B9.15`; `93 - 81 = 12`):**
     - `B1.17` `180750` (d5 `5` for `6`: `стж` for `ств`), `B2.10` `988684` (d1 `9` for `2`, d5 `8` for `3`: `[75]я[63]` for `сяи`), `B3.03` `191355` (d5 `5` for `4`: `хны` for `хни`, with small marginal `45` above L05 left), `B3.06` `299125` (d2 closed `9` for `4`: `хик` for `мик`), `B5.08` `579252` (spurious duplicate of `B5.07`), `B6.07` `328970` (d5 barred `7` for `6`: `та[38]` for `тав`), `B7.03` `268945` (d1 tailed `2` for `3`: `гаи` for `чаи`), `B7.08` `3911254` (7 digits; dropping extra d5 `2` gives `391154 - B = 153333 = е[33][33]`, vs. expected plural `я[33][33]` = `321154`), `B9.01` `140396` (d5 closed `9` for `4`: `мо[64]` for `мог`), `B9.03` `420325` (d5 cursive `2` for `4`: `ре[93]` for `рои`), `B9.09` `159352` (d4 crisp `3` for `2`: `дхт` for `дст`).
     - **Abrupt end at `B9.15` (`369038 → 240306 = чдх`, 12th non-clean group):** `p. 107 L10` jumps straight from `369038` to `stop stacja nr 11 stop 28/XII stop 1320 stop st. szer Dudek`, with no closing `tčk` and no sender signature; `p. 108` begins an unrelated radiogram (`718/I`, `ala de rar`, `kawalerja`).

---

## Raw Unedited Cipher Decode vs. Cleaned Reading & Translation

### Raw Unedited Decode of All 9 Insertions (Verbatim Bare Ink, Strictly Literal Alternation)

- `B1` (17 gr.): `колосальноеколичествоогнеприпасовивзрывчетыхвещестж`
- `B2` (18 gr.): `взрывчатыявеществаразлагают[75]я[63]угражаютсамовозгоранием[33]`
- `B3` (7 gr.): `пиротехныковихихиков[33]`
- `B4` (4 gr.): `взрыввеществ`
- `B5` (9 gr., literal): `отвозимагоогнеимущест[34]г[31][38][93]ь` *(skipping spurious duplicate `B5.08` `579252`: `отвозимагоогнеимущест[DUP]ва[33]`)*
- `B6` (11 gr.): `железнодорожныхсоста[38]овипаровозов`
- `B7` (8 gr.): `чрезвыгаиныеполномочи<3911254>`
- `B8` (4 gr.): `огнескладов[33]`
- `B9` (15 gr.): `мо[64]утпре[93]зоитистрашныебедхтвиясутратоинеисчдх`

### Full Cleaned Russian Reading (Clear Prose + Decoded Insertions; Damaged Words Bracketed)

> **Море № 3.** В погребах и складах севастопольских бухт содержится **колосальное количество огнеприпасов и взрывчетых [веществ]**, до сих пор неподдающихся учету. Имеются точныя сведения, что в некоторых складах **взрывчатыя вещества [разлагаются] [и] угражают самовозгоранием**. Немедля ни минуты дайте сюда максимальное количество надежных *[рук. `nadležnyh`]* **[пиротехников] и [химиков]** для учета и *[рук. `sajtič`]* морских **взрыввеществ** и арт. специалистов на административные *[рук. `administrativnoe`]* должности. Необходимо также срочно дать трофкому определенные указания относительно размеров и категорий **отвозимаго [огнеимущества]** и предоставить возможное количество *[рук. `moličestvo`]* **железнодорожных [составов] и паровозов**. Мне *[рук. `lone`]* необходимо получить **[чрезвычайные] [полномочия]** в смысле исполнения местными органами моих указаний в области охраны **огнескладов** и предоставления для разгрузки, уборки и рабочей силы, передвижных средств и горючей смеси. Все это диктуется создавшейся обстановкой *[рук. `obstanovkoe`]* [как] требование момента. В противном случае **[могут] [произойти] страшные [бедствия] с утратой [неисч...]** *(перехват обрывается на `stop stacja nr 11 stop 28/XII stop 1320 stop st. szer Dudek`)*.

### English Translation

> *More no. 3. The magazines and depots of the Sevastopol bays contain a **colossal quantity of ammunition and explosives**, hitherto impossible to inventory. Exact reports exist that in certain depots **the explosives [are decomposing] [and] threaten spontaneous combustion**. Without losing a single minute, send here the maximum number of reliable **[pyrotechnicians] and [chemists]** for accounting and [sorting/handling?] of naval **explosives**, and artillery specialists for administrative posts. It is also necessary urgently to issue definite instructions to the Trophy Commission (`trofkom`) regarding the scale and categories of **evacuated [ordnance property]**, and to provide the maximum possible number of **railway [trains] and locomotives**. It is necessary for me to receive **[extraordinary] [powers]** so that local organs execute my instructions in the area of guarding the **ammunition depots** and supplying [means] for unloading, clearing, and labour, transport vehicles, and fuel mixture. All of this is dictated by the situation that has arisen as a demand of the moment. Otherwise **terrible [disasters] [may] [occur] with the loss of [incalc...]** (intercept cuts off at `stop stacja nr 11 stop 28/XII stop 1320 stop st. szer Dudek`).*

---

## Inline Tables and Verbatim Archival Transcript

<details>
<summary><code>key.tsv</code> — 27 active attested <code>МОРЕ</code> letter pairs (<code>24 >= 2× + 3 singletons</code>, <code>0</code> unused; rule-fixed unattested <code>11=ф, 21=ц</code> omitted) + <code>33</code> terminal padding marker (byte-identical to standalone <code>key.tsv</code>)</summary>

```tsv
pair	letter	grid_row	grid_col	read_dir	clean_count	aligned_raw_count	literal_raw_count	status	notes
01	м	1	1	down	5	6	6	attested_multi	attested 5x in clean groups of Cat #13095
02	а	2	1	down	17	19	18	attested_multi	attested 17x in clean groups of Cat #13095
03	д	3	1	down	2	4	4	attested_multi	attested 2x in clean groups of Cat #13095
04	к	4	1	down	4	5	5	attested_multi	attested 4x in clean groups of Cat #13095
05	с	5	1	down	13	14	14	attested_multi	attested 13x in clean groups of Cat #13095
06	х	6	1	down	3	7	7	attested_multi	attested 3x in clean groups of Cat #13095
07	щ	7	1	down	4	4	4	attested_multi	attested 4x in clean groups of Cat #13095
08	я	8	1	down	2	3	3	attested_multi	attested 2x in clean groups of Cat #13095
09	ю	7	4	up	2	2	2	attested_multi	attested 2x in clean groups of Cat #13095
10	ш	6	4	up	1	1	1	attested_singleton	attested 1x in clean groups of Cat #13095; fixed by keyword table rule
12	п	4	4	up	6	6	6	attested_multi	attested 6x in clean groups of Cat #13095
13	и	3	4	up	16	18	18	attested_multi	attested 16x in clean groups of Cat #13095
14	г	2	4	up	7	8	9	attested_multi	attested 7x in clean groups of Cat #13095
15	е	1	4	up	22	23	23	attested_multi	attested 22x in clean groups of Cat #13095
16	о	1	2	down	32	33	33	attested_multi	attested 32x in clean groups of Cat #13095
17	б	2	2	down	1	1	1	attested_singleton	attested 1x in clean groups of Cat #13095; fixed by keyword table rule
18	ж	3	2	down	3	4	4	attested_multi	attested 3x in clean groups of Cat #13095
19	л	4	2	down	7	7	7	attested_multi	attested 7x in clean groups of Cat #13095
20	т	5	2	down	15	18	18	attested_multi	attested 15x in clean groups of Cat #13095
22	ь	7	2	down	1	1	2	attested_singleton	attested 1x in clean groups of Cat #13095; fixed by keyword table rule
23	ы	7	3	up	9	10	10	attested_multi	attested 9x in clean groups of Cat #13095
24	ч	6	3	up	5	6	6	attested_multi	attested 5x in clean groups of Cat #13095
25	у	5	3	up	4	4	4	attested_multi	attested 4x in clean groups of Cat #13095
26	н	4	3	up	11	12	12	attested_multi	attested 11x in clean groups of Cat #13095
27	з	3	3	up	10	10	10	attested_multi	attested 10x in clean groups of Cat #13095
28	в	2	3	up	24	24	23	attested_multi	attested 24x in clean groups of Cat #13095
29	р	1	3	up	13	14	14	attested_multi	attested 13x in clean groups of Cat #13095
33	[pad]	0	0	none	4	4	3	terminal_padding	terminal single-pair null marker (B2.18, B3.07, B8.04, B5.09; doubled 3333 in repaired B7.08)
```

</details>

<details>
<summary><code>groups.tsv</code> — All 93 received groups in manuscript order with bare-ink audit notes (byte-identical to standalone <code>groups.tsv</code>)</summary>

```tsv
group_id	block	idx_in_block	pdf_page	folio	line	raw_ink	literal_additive	literal_remainder	literal_decode	aligned_additive	aligned_remainder	aligned_decode	status	repaired_group	repaired_decode	bare_ink_note
B1.01	B1	1	104	103	L06	170351	A:128732	041619	кол	A:128732	041619	кол	clean			exact
B1.02	B1	2	104	103	L06	398323	B:237821	160502	оса	B:237821	160502	оса	clean			encipherer spelling колосальное (single с)
B1.03	B1	3	104	103	L06	320958	A:128732	192226	льн	A:128732	192226	льн	clean			exact
B1.04	B1	4	104	103	L06	399325	B:237821	161504	оек	B:237821	161504	оек	clean			exact
B1.05	B1	5	104	103	L06	290645	A:128732	161913	оли	A:128732	161913	оли	clean			exact
B1.06	B1	6	104	103	L06	479326	B:237821	241505	чес	B:237821	241505	чес	clean			exact
B1.07	B1	7	104	103	L07	331548	A:128732	202816	тво	A:128732	202816	тво	clean_self_corrected			clerk overwrote heavy 4 over 6 in d5
B1.08	B1	8	104	103	L07	399247	B:237821	161426	огн	B:237821	161426	огн	clean			exact
B1.09	B1	9	104	103	L07	279961	A:128732	151229	епр	A:128732	151229	епр	clean			exact
B1.10	B1	10	104	103	L07	369023	B:237821	131202	ипа	B:237821	131202	ипа	clean			exact
B1.11	B1	11	104	103	L07	180360	A:128732	051628	сов	A:128732	051628	сов	clean			exact
B1.12	B1	12	104	103	L07	370648	B:237821	132827	ивз	B:237821	132827	ивз	clean			exact
B1.13	B1	13	104	103	L08	421060	A:128732	292328	рыв	A:128732	292328	рыв	clean			exact
B1.14	B1	14	104	103	L08	479341	B:237821	241520	чет	B:237821	241520	чет	clean			encipherer spelling взрывчетых (е for а)
B1.15	B1	15	104	103	L08	359360	A:128732	230628	ыхв	A:128732	230628	ыхв	clean			exact
B1.16	B1	16	104	103	L08	388536	B:237821	150715	еще	B:237821	150715	еще	clean			exact
B1.17	B1	17	104	103	L08	180750	A:128732	052018	стж	A:128732	052018	стж	slip_valid_pair	180760	ств	bare ink crisp 5 in d5; 1-digit slip 6->5 (стж for ств in веществ)
B2.01	B2	1	104	103	L11	411461	A:128732	282729	взр	A:128732	282729	взр	clean			exact
B2.02	B2	2	104	103	L11	470645	B:237821	232824	ывч	B:237821	232824	ывч	clean			exact
B2.03	B2	3	104	103	L11	150755	A:128732	022023	аты	A:128732	022023	аты	clean			exact
B2.04	B2	4	104	103	L11	320636	B:237821	082815	яве	B:237821	082815	яве	clean			pre-1918 fem. pl. взрывчатыя
B2.05	B2	5	104	103	L11	200237	A:128732	071505	щес	A:128732	071505	щес	clean			exact
B2.06	B2	6	104	103	L11	440623	B:237821	202802	тва	B:237821	202802	тва	clean			exact
B2.07	B2	7	105	104	L01	418959	A:128732	290227	раз	A:128732	290227	раз	clean			continuous across page break p.104->p.105
B2.08	B2	8	105	104	L01	428035	B:237821	190214	лаг	B:237821	190214	лаг	clean			exact
B2.09	B2	9	105	104	L01	149652	A:128732	020920	ают	A:128732	020920	ают	clean			exact
B2.10	B2	10	105	104	L01	988684	B:237821	750863	[75]я[63]	B:237821	750863	[75]я[63]	slip_oob_pair	288634	сяи	bare ink 988684; 2-digit slip d1 2->9, d5 3->8 ([75]я[63] for сяи in разлагаются и)
B2.11	B2	11	105	104	L01	380161	A:128732	251429	угр	A:128732	251429	угр	clean			exact
B2.12	B2	12	105	104	L01	259623	B:237821	021802	ажа	B:237821	021802	ажа	clean			encipherer spelling угражают (а for о)
B2.13	B2	13	105	104	L01	220737	A:128732	092005	ютс	A:128732	092005	ютс	clean_self_corrected			bold 3 in d5 at right border
B2.14	B2	14	105	104	L02	257937	B:237821	020116	амо	B:237821	020116	амо	clean			exact
B2.15	B2	15	105	104	L02	410359	A:128732	281627	воз	A:128732	281627	воз	clean			exact
B2.16	B2	16	105	104	L02	379450	B:237821	141629	гор	B:237821	141629	гор	clean			exact
B2.17	B2	17	105	104	L02	151345	A:128732	022613	ани	A:128732	022613	ани	clean			exact
B2.18	B2	18	105	104	L02	387954	B:237821	150133	ем[33]	B:237821	150133	ем[33]	clean_pad33			terminal 33 padding (ем[33])
B3.01	B3	1	105	104	L04	250061	A:128732	121329	пир	A:128732	121329	пир	clean			exact
B3.02	B3	2	105	104	L04	399836	B:237821	162015	оте	B:237821	162015	оте	clean			exact
B3.03	B3	3	105	104	L04	191355	A:128732	062623	хны	A:128732	062623	хны	slip_valid_pair	191345	хни	bare ink 191355 at right margin; 1-digit slip d5 4->5 (хны for хни); small marginal 45 above L05 left
B3.04	B3	4	105	104	L05	279449	B:237821	041628	ков	B:237821	041628	ков	clean_self_corrected			clerk overwrote heavy 4 in d5
B3.05	B3	5	105	104	L05	259345	A:128732	130613	ихи	A:128732	130613	ихи	clean			exact
B3.06	B3	6	105	104	L05	299125	B:237821	061304	хик	B:237821	061304	хик	slip_valid_pair	249125	мик	bare ink closed-loop 9 in d2; 1-digit slip d2 4->9 (хик for мик in химиков)
B3.07	B3	7	105	104	L05	291565	A:128732	162833	ов[33]	A:128732	162833	ов[33]	clean_pad33			terminal 33 padding (ов[33])
B4.01	B4	1	105	104	L06	411461	A:128732	282729	взр	A:128732	282729	взр	clean			exact
B4.02	B4	2	105	104	L06	470649	B:237821	232828	ывв	B:237821	232828	ывв	clean			exact
B4.03	B4	3	105	104	L06	279447	A:128732	150715	еще	A:128732	150715	еще	clean			exact
B4.04	B4	4	105	104	L06	289849	B:237821	052028	ств	B:237821	052028	ств	clean			exact
B5.01	B5	1	106	105	L02	290760	A:128732	162028	отв	A:128732	162028	отв	clean			exact
B5.02	B5	2	106	105	L02	400534	B:237821	162713	ози	B:237821	162713	ози	clean			exact
B5.03	B5	3	106	105	L02	138946	A:128732	010214	маг	A:128732	010214	маг	clean			pre-1918 gen. sg. отвозимаго
B5.04	B5	4	106	105	L02	399435	B:237821	161614	оог	B:237821	161614	оог	clean			exact
B5.05	B5	5	106	105	L03	390245	A:128732	261513	неи	A:128732	261513	неи	clean_self_corrected			clerk overwrote heavy 4 over 6 in d5
B5.06	B5	6	106	105	L03	250328	B:237821	012507	мущ	B:237821	012507	мущ	clean			exact
B5.07	B5	7	106	105	L03	279252	A:128732	150520	ест	A:128732	150520	ест	clean			exact
B5.08	B5	8	106	105	L03	579252	B:237821	341431	[34]г[31]	SKIP	SKIP	[DUP]	spurious_duplicate			stuttered duplicate of B5.07 (79252 repeated with retouched leading 5); shifts literal parity
B5.09	B5	9	106	105	L03	518054	A:128732	389322	[38][93]ь	B:237821	280233	ва[33]	clean_pad33_after_dup_skip			bare ink 518054; under restored additive B gives 280233 = ва[33] (огнеимущества)
B6.01	B6	1	106	105	L04	310251	A:128732	181519	жел	A:128732	181519	жел	clean			exact
B6.02	B6	2	106	105	L05	390547	B:237821	152726	езн	B:237821	152726	езн	clean			exact
B6.03	B6	3	106	105	L05	289048	A:128732	160316	одо	A:128732	160316	одо	clean			exact
B6.04	B6	4	106	105	L05	529439	B:237821	291618	рож	B:237821	291618	рож	clean			exact
B6.05	B6	5	106	105	L05	391038	A:128732	262306	ных	A:128732	262306	ных	clean			exact
B6.06	B6	6	106	105	L05	289426	B:237821	051605	сос	B:237821	051605	сос	clean			exact
B6.07	B6	7	106	105	L05	328970	A:128732	200238	та[38]	A:128732	200238	та[38]	slip_oob_pair	328960	тав	bare ink crossed European 7 in d5; 1-digit slip d5 6->7 (та[38] for тав in составов)
B6.08	B6	8	106	105	L06	400634	B:237821	162813	ови	B:237821	162813	ови	clean			exact
B6.09	B6	9	106	105	L06	248961	A:128732	120229	пар	A:128732	120229	пар	clean_self_corrected			clerk overwrote heavy 4 over 1 in d2
B6.10	B6	10	106	105	L06	400637	B:237821	162816	ово	B:237821	162816	ово	clean			exact
B6.11	B6	11	106	105	L06	400360	A:128732	271628	зов	A:128732	271628	зов	clean			exact
B7.01	B7	1	106	105	L07	371647	A:128732	242915	чре	A:128732	242915	чре	clean			exact
B7.02	B7	2	106	105	L07	510644	B:237821	272823	звы	B:237821	272823	звы	clean			unbarred 1 in d2 (confirmed vs barred 7 in B7.01)
B7.03	B7	3	106	105	L07	268945	A:128732	140213	гаи	A:128732	140213	гаи	slip_valid_pair	368945	чаи	bare ink baseline-tailed 2 in d1; 1-digit slip d1 3->2 (гаи for чаи in чрезвычайные)
B7.04	B7	4	106	105	L07	500136	B:237821	262315	ные	B:237821	262315	ные	clean			exact
B7.05	B7	5	106	105	L08	250351	A:128732	121619	пол	A:128732	121619	пол	clean			exact
B7.06	B7	6	106	105	L08	499422	B:237821	261601	ном	B:237821	261601	ном	clean			exact
B7.07	B7	7	106	105	L08	291145	A:128732	162413	очи	A:128732	162413	очи	clean			exact
B7.08	B7	8	106	105	L08	3911254	B:237821	NON6	<3911254>	B:237821	NON6	<3911254>	slip_7digit	391154	е[33][33]	bare ink 7 digits 3911254; dropping extra d5 2 gives 391154 - B = 153333 = е[33][33] (expected plural я[33][33] would be 321154)
B8.01	B8	1	107	106	L02	290158	A:128732	161426	огн	A:128732	161426	огн	clean			exact
B8.02	B8	2	107	106	L03	388325	B:237821	150504	еск	B:237821	150504	еск	clean			exact
B8.03	B8	3	107	106	L03	318935	A:128732	190203	лад	A:128732	190203	лад	clean			exact
B8.04	B8	4	107	106	L03	400654	B:237821	162833	ов[33]	B:237821	162833	ов[33]	clean_pad33			terminal 33 padding (ов[33])
B9.01	B9	1	107	106	L08	140396	A:128732	011664	мо[64]	A:128732	011664	мо[64]	slip_oob_pair	140346	мог	bare ink closed-loop 9 in d5 (distinct from open-top 4 in d2); 1-digit slip d5 4->9 (мо[64] for мог)
B9.02	B9	2	107	106	L08	489833	B:237821	252012	утп	B:237821	252012	утп	clean			exact
B9.03	B9	3	107	106	L08	420325	A:128732	291593	ре[93]	A:128732	291593	ре[93]	slip_oob_pair	420345	рои	bare ink cursive 2 in d5 (twin of d2); 1-digit slip d5 4->2 (ре[93] for рои in произойти)
B9.04	B9	4	107	106	L08	509434	B:237821	271613	зои	B:237821	271613	зои	clean			exact
B9.05	B9	5	107	106	L08	330037	A:128732	201305	тис	A:128732	201305	тис	clean			exact
B9.06	B9	6	107	106	L09	440723	B:237821	202902	тра	B:237821	202902	тра	clean			exact
B9.07	B9	7	107	106	L09	231355	A:128732	102623	шны	A:128732	102623	шны	clean_self_corrected			clerk overwrote heavy 3 over 8 in d4
B9.08	B9	8	107	106	L09	389536	B:237821	151715	ебе	B:237821	151715	ебе	clean			exact
B9.09	B9	9	107	106	L09	159352	A:128732	030620	дхт	A:128732	030620	дхт	slip_valid_pair	159252	дст	bare ink crisp 3 in d4; 1-digit slip d4 2->3 (дхт for дст in бедствия)
B9.10	B9	10	107	106	L09	519129	B:237821	281308	вия	B:237821	281308	вия	clean_self_corrected			clerk overwrote heavy tall 1 over 6/0 in d4
B9.11	B9	11	107	106	L09	181252	A:128732	052520	сут	A:128732	052520	сут	clean			exact
B9.12	B9	12	107	106	L10	528041	B:237821	290220	рат	B:237821	290220	рат	clean			exact
B9.13	B9	13	107	106	L10	290058	A:128732	161326	оин	A:128732	161326	оин	clean			exact
B9.14	B9	14	107	106	L10	389126	B:237821	151305	еис	B:237821	151305	еис	clean			exact
B9.15	B9	15	107	106	L10	369038	A:128732	240306	чдх	A:128732	240306	чдх	terminal_truncated_garble			bare ink 369038 -> 240306 = чдх; intercept breaks off at stop stacja nr 11 without tčk or signature
```

</details>

<details>
<summary>Complete bare-ink line-by-line archival transcript (PDF pp. 104–107 / folios 103–106)</summary>

```text
p.104 (f.103, 722/I) HDR1: [Stamp] 2. Sekcja 1. Pluton / Kompanji Radjotelegraficznej Nr ... / (Stacja Nr 5.)
p.104 (f.103, 722/I) HDR2: [Routing] Nacz. Dow. W. P. Sekcja szyfr. oddz. II. / [crossed out: Dow. 6. Armji oddz. II oficer szyfr.]
p.104 (f.103, 722/I) HDR3: [Red pencil] B. Pilny i Tajne | [Log] 2375 28/XII 1600 | 722/I | 103
p.104 (f.103, 722/I) L01: tner de ser = msk iz ecf
p.104 (f.103, 722/I) L02: čerez ser = nr 286, v 181 gr 120 sl 27/12 =
p.104 (f.103, 722/I) L03: 1205 = moskwa, cus, čreskonfrzbyru =
p.104 (f.103, 722/I) L04: more nr 3 tčk v pogrebah i skladah
p.104 (f.103, 722/I) L05: sewastopolxskih buht soderžitsă
p.104 (f.103, 722/I) L06: 170351, 398323, 320958, 399325, 290645, 479326,
p.104 (f.103, 722/I) L07: 331548, 399247, 279961, 369023, 180360, 370648,
p.104 (f.103, 722/I) L08: 421060, 479341, 359360, 388536, 180750, zpt, do sih
p.104 (f.103, 722/I) L09: por nepoddaŭqicsă učtu tčk imieŭtsa
p.104 (f.103, 722/I) L10: točnăă svedenija čto v nekotoryh skladah
p.104 (f.103, 722/I) L11: 411461, 470645, 150755, 320636, 200237, 440623
p.105 (f.104, 722/II) L01: 418959, 428035, 149652, 988684, 380161, 259623, 220737
p.105 (f.104, 722/II) L02: 257937, 410359, 379450, 151345, 387954, tčk nemedlă
p.105 (f.104, 722/II) L03: ni minuty dajte sŭda maksimalxnoe
p.105 (f.104, 722/II) L04: količestvo nadležnyh 250061, 399836, 191355- [marginal 45 above L05 left]
p.105 (f.104, 722/II) L05: 279449, 259345, 299125, 291565, dlă učetaj sajtič
p.105 (f.104, 722/II) L06: morskih 411461, 470649, 279447, 289849,
p.105 (f.104, 722/II) L07: i art specialistov na administrativ
p.105 (f.104, 722/II) L08: noe dolžnosti tčk neobhodimo
p.105 (f.104, 722/II) L09: takže sročno datx trofkomu opredelennye
p.106 (f.105, 722/III) L01: ukazanija otnositelxno razmerov
p.106 (f.105, 722/III) L02: i categorij 290760, 400534, 138946, 399435,
p.106 (f.105, 722/III) L03: 390245, 250328, 279252, 579252, 518054, i predosta-
p.106 (f.105, 722/III) L04: vitx vozmožnoe moličestvo 310251,
p.106 (f.105, 722/III) L05: 390547, 289048, 529439, 391038, 289426, 328970,
p.106 (f.105, 722/III) L06: 400634, 248961, 400637, 400360, tčk lone / neobho
p.106 (f.105, 722/III) L07: dimo polučitx 371647, 510644, 268945, 500136
p.106 (f.105, 722/III) L08: 250351, 499422, 291145, 3911254, v smysle
p.107 (f.106, 722/IV) L01: ispolne niă mestnymi organami moih
p.107 (f.106, 722/IV) L02: ukazanij v oblasti ohrany 290158,
p.107 (f.106, 722/IV) L03: 388325, 318935, 400654, i predostavlenija dlă
p.107 (f.106, 722/IV) L04: razgruzki uborki i rabočej sily zpt,
p.107 (f.106, 722/IV) L05: peredvižnyh sredstv [crossed out] i gorŭčej smesi
p.107 (f.106, 722/IV) L06: tčk vse eto diktuetsă sozdavšejsă obstanov
p.107 (f.106, 722/IV) L07: koe trebovanie momenta tčk v protivnom
p.107 (f.106, 722/IV) L08: slučaie 140396, 489833, 420325, 509434, 330037,
p.107 (f.106, 722/IV) L09: 440723, 231355, 389536, 159352, 519129, 181252
p.107 (f.106, 722/IV) L10: 528041, 290058, 389126, 369038, stop stacja nr 11 stop
p.107 (f.106, 722/IV) L11: 28/XII stop 1320 stop st. szer Dudek [right margin: 16.45, signature, red stamp PODPORUCZNIK I DOWÓDCA]
```

</details>
