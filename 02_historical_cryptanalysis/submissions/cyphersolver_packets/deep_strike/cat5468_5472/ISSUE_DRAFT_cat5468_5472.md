# Follow-up & Independent Codebook Audit (No Solve Credit): `targets/bunkerhill1899` (Catalogue #5468–#5472)

**Attribution:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity)  
**Scope / Credit:** **No solve credit requested.** All five targets (`#5468`–`#5472`) are already merged in `targets/bunkerhill1899/` (Viktor Kvant PR #1695 / #1733 / #1841; `@minimumnz` PR #1777; CraigVG #2435). This follow-up contributes:
1. **Zero-OCR visual page-image verification** of all **43 active Bedford McNeill (New York: American Code Company, 1895)** entries directly on `mcneillscodearra00mcnerich.pdf` (filling the Round 33/36 review note that Archive.org page images could not be opened over the review proxy), confirming 100% agreement with `targets/bunkerhill1899/key.tsv` and visually verifying the absence of all 9 private addenda terms plus `Herman`, `cords`, and `Miss`.
2. **Discovery and structural verification of the strictly bi-alphabetical ordering of the May 18, 1899 Bunker Hill private addenda table** across all **13 contemporaneously glossed MG 367 anchors** (`p = 1/13! = 1.61 × 10^-10`). Merged `targets/bunkerhill1899/august_witnesses.md` (PR #1777) already cited `bunkerhill106.pdf` (11 Aug 1899) for *"Shoshone and Summit"* while noting *"They do not assign the private words individually"*; our bi-alphabetical structure **uniquely and monotonically separates `Hannibal = Shoshone` from `Judah = Summit`** via the period-glossed anchors `Hodius = M. Sinclair` and `Hubert = Spokane` (both on `bunkerhill14`, 27 Jun 1899) and `Justin = Chas. Sweeny` (`bunkerhill122`, 3 Sep 1899), supplying the individual assignment **`Judah = Summit`** missing from upstream `alignment_5470.tsv`.

## Summary Metrics (Strict Period Read Bar vs. Full Contextual + Bi-Alphabetical Resolution)

| Cat ID | Item | Date | Paid Words | Codewords | McNeill Exact | McNeill Slip | BHS Glossed | BHS Bi-Alpha | Strict Read Bar | Full Resolved |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **#5468** | `bunkerhill72` | 1899-08-01 | 15/15 | 8 | 5 | 1 | 1 | 1 | **6/8 (75.0%)** | **8/8 (100.0%)** |
| **#5469** | `bunkerhill92` | 1899-08-05 | 14/14 | 8 | 5 | 1 | 2 | 0 | **8/8 (100.0%)** | **8/8 (100.0%)** |
| **#5470** | `bunkerhill97` | 1899-08-07 | 42/42 | 18 | 9 | 1 | 1 | 7 | **10/18 (55.6%)** | **18/18 (100.0%)** |
| **#5471** | `bunkerhill262` | 1899-07-03 | 35/35 | 17 | 12 | 3 | 2 | 0 | **16/17 (94.1%)** | **17/17 (100.0%)** |
| **#5472** | `bunkerhill280` | 1899-05-21 | 28/28 | 8 | 7 | 1 | 0 | 0 | **8/8 (100.0%)** | **8/8 (100.0%)** |
| **Total** | 5 targets | May–Aug 1899 | **134/134** | **59** | **38** | **7** | **6** | **8** | **48/59 (81.4%)** | **59/59 (100.0%)** |

- **Active `key.tsv`:** `52` entries (`6` attested `>= 2x` + `46` singletons `1x`; `0` zero-occurrence entries): `43` visually verified McNeill 1895 + `3` period-glossed BHS addenda + `6` bi-alphabetical contextual BHS addenda.
- **Strict read-bar parity:** Exact agreement with `targets/bunkerhill1899/NOTES.md` (`48/59 = 81.4%`; unglossed private addenda and uncorroborated wire slips remain marked `HOLE` in `strict_read_bar`).
- **Codebook name attested in archive:** J. R. Stephens to F. Burbidge, 29 Jul 1899 (`bunkerhill81`) explicitly names **`Bedford McNeil Code`**.

## Strictly Bi-Alphabetical Bunker Hill Private Addenda Table (Post-18 May 1899)

F. Burbidge's 18 May 1899 letter (`bunkerhill255`: *"Enclosed find new code additions to replace the list you now have"*) and F. W. Bradley's 23 May 1899 wire (`bunkerhill267`: *"New cipher addenda"*) introduce a replacement proper-name addenda list. Across all **13 contemporaneously glossed** post-May-18 entries in MG 367, both codewords and alphabetical filing keys ascend monotonically (`1/13! = 1/6,227,020,800 ≈ 1.61 × 10^-10`), and all **6 unglossed addenda codewords** in `#5468` and `#5470` fit their exact monotonic intervals:

| # | Codeword | Referent | Sort Key | Status | MG 367 Witness |
|---:|---|---|---|---|---|
| 1 | `Abash` | Beale | `beale` | `period_glossed` | bunkerhill92 (#5469 pencil) & bunkerhill93 (decoding) |
| 2 | `Albert` | Boise City | `boise city` | `period_glossed` | bunkerhill267 (23 May 1899 pencil gloss) |
| 3 | `Alexander` | Bradley, F. W. | `bradley` | `period_glossed` | bunkerhill282 (4 Jun 1899 pencil gloss 'F. W. Bradley') |
| 4 | `Annatestic` | Carlin, Mike | `carlin` | `bi_alphabetical_contextual` | bunkerhill72 (#5468) + bunkerhill80/81/88 |
| 5 | `Balac` | Empire State-Idaho M. & D. Co. | `empire state` | `period_glossed` | bunkerhill13 (26 Jun 1899 handwritten key) |
| 6 | `Borith` | Frisco Mine | `frisco mine` | `period_glossed` | bunkerhill270 (24 May 1899 pencil gloss) |
| 7 | `Caleb` | Governor of Idaho | `governor of idaho` | `period_glossed` | bunkerhill267 (23 May 1899 pencil gloss) |
| 8 | `Consolations` | Heyburn, W. B. | `heyburn` | `bi_alphabetical_contextual` | bunkerhill97 (#5470) + bunkerhill94/106 + bh97 marginalia |
| 9 | `Debir` | Last Chance Mining Co. | `last chance` | `period_glossed` | bunkerhill122 (3 Sep 1899 decoding); pencil repair on bh72 (#5468) |
| 10 | `Dimon` | Lindley, Curtis H. | `lindley` | `period_glossed` | bunkerhill79 (27 Jul 1899 pencil) & bunkerhill62 (28 Jul witness) |
| 11 | `Dumah` | McBride, John R. (MacBride) | `macbride` | `bi_alphabetical_contextual` | bunkerhill97 (#5470) + bunkerhill94/106 + bh97 marginalia |
| 12 | `Edna` | MacDonald, Jos. | `macdonald` | `period_glossed` | bunkerhill270 (24 May 1899 pencil gloss 'Jos MacDonald') |
| 13 | `Edward` | Miles (mining claim) | `miles` | `bi_alphabetical_contextual` | bunkerhill97 (#5470) + bunkerhill58/94/106 |
| 14 | `Frank` | P.D. (Pinkerton Detective) | `pinkerton` | `period_glossed` | bunkerhill267 (23 May) & bunkerhill270 (24 May pencil 'P.D.') |
| 15 | `Hannibal` | Shoshone (mining claim) | `shoshone` | `bi_alphabetical_contextual` | bunkerhill97 (#5470) + bunkerhill94/106; bracketed before Hodius |
| 16 | `Hodius` | Sinclair, M. | `sinclair` | `period_glossed` | bunkerhill14 (27 Jun 1899 pencil gloss 'M. Sinclair') |
| 17 | `Hubert` | Spokane | `spokane` | `period_glossed` | bunkerhill14 (27 Jun 1899 pencil gloss 'Spokane'; in upstream KEY.md; absent from McNeill p. 410 / PDF p. 432) |
| 18 | `Judah` | Summit (mining claim) | `summit` | `bi_alphabetical_contextual` | bunkerhill97 (#5470) + bunkerhill106 ('Shoshone and Summit', cited in august_witnesses.md); bracketed Hodius<Hubert<Judah<Justin |
| 19 | `Justin` | Sweeny, Chas. | `sweeny` | `period_glossed` | bunkerhill122 (3 Sep 1899 decoding 'Chas Sweeny') |

In `#5470`, merged `august_witnesses.md` (PR #1777) already cited `bunkerhill106.pdf` (11 Aug 1899, headed `SUMMIT & SHOSHONE.`) for the paired claims (*"our protest against the Shoshone and Summit"*) while noting *"They do not assign the private words individually"*. The glossed anchors `Hodius = M. Sinclair` and `Hubert = Spokane` (both on `bunkerhill14`, 27 Jun 1899; `Hubert` already in upstream `KEY.md` and visually absent from McNeill p. 410 / PDF p. 432 between `24565 Hubbub` and `24566 Huchear`) and `Justin = Chas. Sweeny` (`bunkerhill122`, 3 Sep 1899) tighten the bracket and uniquely separate **`Hannibal = Shoshone`** (`< Hodius`) from **`Judah = Summit`** (`Hodius < Hubert < Judah < Justin`), supplying `Judah = Summit` individually where upstream `alignment_5470.tsv` remained unspecified.

## Decoded Texts (Strict Read Bar vs. Full Contextual + Bi-Alphabetical)

- **Cat #5468 (`bunkerhill72`, 1899-08-01):**
  - Strict (6/8): `[Annatestic]` kicking over **Trace(s)** believe **Last Chance Mining Co.** **Have communicated with** him **Do you still think it is worth while** **To keep** him away **It is very probable** `[supiness]` expensive.
  - Full (8/8): **Carlin** kicking over **Trace(s)** believe **Last Chance Mining Co.** **Have communicated with** him **Do you still think it is worth while** **To keep** him away **It is very probable** **Will be** expensive.
- **Cat #5469 (`bunkerhill92`, 1899-08-05):**
  - Strict (8/8): **Beale** Filed **Protest(s)** **Last November** **Has not been heard of since** **Beale** **Went to** CoeurD'Alene today **To investigate** **Will telegraph again as soon as possible as to** hear from him.
  - Full (8/8): **Beale** Filed **Protest(s)** **Last November** **Has not been heard of since** **Beale** **Went to** CoeurD'Alene today **To investigate** **Will telegraph again as soon as possible as to** hear from him.
- **Cat #5470 (`bunkerhill97`, 1899-08-07):**
  - Strict (10/18): No hearing **Is set in** `[Hannibal]` `[Judah]` protest land office **Omitted** `[hauteuer]` of filing `[consolations]` motion to disallow our **Application** `[Edward]` copy of `[consolations]` **Appeal to** commissioner was first information received **Beale** `[dumah]` **Preparing for (to)** make **Showing** `[dumah]` **Write fully to — and inform him of all particulars** commissioner Herman **In order to prevent** until **Showing** reaches Washington.
  - Full (18/18): No hearing **Is set in** **Shoshone** **Summit** protest land office **Omitted** **To notify** of filing **Heyburn** motion to disallow our **Application** **Miles** copy of **Heyburn** **Appeal to** commissioner was first information received **Beale** **McBride** **Preparing for (to)** make **Showing** **McBride** **Write fully to — and inform him of all particulars** commissioner Herman **In order to prevent** until **Showing** reaches Washington.
- **Cat #5471 (`bunkerhill262`, 1899-07-03):**
  - Strict (16/17): Jacquot **Want(s)** **$10,000** all remaining **Interest(s)** including **Water rights** and **Wood** **Estimated at about** **6,000** cords by Jacquot **Will not sell** part he believes can **Sell** **Empire State-Idaho M. & D. Co.** **I have reason to believe** our `[despasajas]` will not **Touch** jacquots **Land** and **May be able to** Miss **Empire State-Idaho M. & D. Co.** **Land**
  - Full (17/17): Jacquot **Want(s)** **$10,000** all remaining **Interest(s)** including **Water rights** and **Wood** **Estimated at about** **6,000** cords by Jacquot **Will not sell** part he believes can **Sell** **Empire State-Idaho M. & D. Co.** **I have reason to believe** our **Flume(s)** will not **Touch** jacquots **Land** and **May be able to** Miss **Empire State-Idaho M. & D. Co.** **Land**
- **Cat #5472 (`bunkerhill280`, 1899-05-21):**
  - Strict (8/8): Want all our **Property(ies)** not destroyed by **Dynamite explosion** **Covered by insurance** with additions **To be made** as reconstruction progresses. Wire exact status **At present** send copy **Insurance policy** and **I (we) will** advise what portions **Have been destroyed by**
  - Full (8/8): Want all our **Property(ies)** not destroyed by **Dynamite explosion** **Covered by insurance** with additions **To be made** as reconstruction progresses. Wire exact status **At present** send copy **Insurance policy** and **I (we) will** advise what portions **Have been destroyed by**

## Primary Archival & Codebook SHA-256 Anchors

| Role | File | Bytes | SHA-256 | URL |
|---|---|---:|---|---|
| `target_5468` | `bunkerhill72.pdf` | 251233 | `421aa079523a4dbb4f80a7a6884819296631215389d14b612a901f4b204e5098` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill72.pdf |
| `target_5469` | `bunkerhill92.pdf` | 252196 | `6fb723619a6a08390a729cda0d306cbb0ba9328062935fda749fa082986a8525` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill92.pdf |
| `target_5470` | `bunkerhill97.pdf` | 294782 | `51bee5068a676d0320928e23734a1155a618416886f5938f5afb7318201f7356` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill97.pdf |
| `target_5471` | `bunkerhill262.pdf` | 362905 | `d1c9bca3740563ee1166582067ec93766c4a5dc863bed4559c5fe6734d2dcb8d` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill262.pdf |
| `target_5472_wire` | `bunkerhill280.pdf` | 258085 | `1a367e5f51f5928f1dd8e76a6e39cc4cf6842240c4bb9b32a8e7eeb46cca6f5b` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill280.pdf |
| `target_5472_witness` | `bunkerhill268.pdf` | 257987 | `3a0e738c55fc4294481418e4e7fcb5068d2da1e062338d6f81bf90b20fc95597` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill268.pdf |
| `codebook_primary` | `mcneillscodearra00mcnerich.pdf` | 59826738 | `61fafad959758f010b401912fe4d5f0834ccad450d0c8936b0c6359de4915a1e` | https://archive.org/download/mcneillscodearra00mcnerich/mcneillscodearra00mcnerich.pdf |
| `decoding_5469` | `bunkerhill93.pdf` | 308758 | `44e14c7054f3a54539e560db869aa16c96e1f4f5cbe2a181a67058866e242734` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill93.pdf |
| `key_anchor_balac` | `bunkerhill13.pdf` | 862605 | `ea9cc3ebfa6eb15f643c6ef7407b82dd16e60bf0233af4066b6a222002f58426` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill13.pdf |
| `key_anchor_debir_justin` | `bunkerhill122.pdf` | 276104 | `5f40a6f8a3af3858a64eccd736d5b901121da6148775d979cdc85413211239e5` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill122.pdf |
| `key_anchor_hodius_hubert` | `bunkerhill14.pdf` | 321366 | `5963520e48b32ce6749ab27a6c8b39e1b1200d5d7696786347be9801106fc049` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill14.pdf |
| `key_anchor_albert_caleb_frank` | `bunkerhill267.pdf` | 263468 | `fda3a53592e93aabd5691b4b8ef8cc78ec8fc546172002ab0484553b62b3fe5d` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill267.pdf |
| `key_anchor_borith_edna` | `bunkerhill270.pdf` | 305824 | `7593c67f9b74b8153a33b1fdd705470f8a19f4258bff3b277d85298a4447ad32` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill270.pdf |
| `key_anchor_alexander` | `bunkerhill282.pdf` | 267082 | `daf2de666606cf0bb5754446216719d1eafd02d9d8145a5e47d31b09528cc859` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill282.pdf |
| `key_anchor_dimon` | `bunkerhill79.pdf` | 257182 | `ed001617fd6be5312f5e45cc338cefd74ff62c0f88778b9b4338ab5469dce25c` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill79.pdf |
| `corroboration_addenda_date` | `bunkerhill255.pdf` | 331903 | `be929fde6c39ef4c1a38c25e42162324b1a3518b6dd6043e32550aa1055258cb` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill255.pdf |
| `corroboration_5468_cover` | `bunkerhill80.pdf` | 205867 | `67c308f492306208fc2e0b08f627cf213ca18aa7e781d407d4051ce2819d7572` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill80.pdf |
| `corroboration_5468_mcneill_named` | `bunkerhill81.pdf` | 299156 | `e62998bff57097c8bb2bdda8c35ab3e9f26974e9c105ebacae51e8982e3a395d` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill81.pdf |
| `corroboration_5468_carlin` | `bunkerhill88.pdf` | 353424 | `ca9d7c391e919a562f6d84ad8f4b9fcddc4ec939b835813e1b087fa8efb11645` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill88.pdf |
| `corroboration_5469_5470` | `bunkerhill94.pdf` | 1971566 | `398fecb40ea12e67f332b2c4862ea2ad164c960049ad0177efe8fa86bf875e44` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill94.pdf |
| `corroboration_5470_summit` | `bunkerhill106.pdf` | 1080254 | `6e103b4851b06d7561047128538bd2df623e1e3b707e30a302b0e06f60bd81c8` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill106.pdf |
| `corroboration_5471` | `bunkerhill284.pdf` | 862433 | `8b63163f41a5769b4c694059d7d938c1d927b50e584d965aa6f5dbbc3e335c15` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill284.pdf |
| `corroboration_5472` | `bunkerhill266.pdf` | 270707 | `ccfb7f06041f0cba54df1a19be22a5dddb9c6bcf7624b74c4e46e28482936921` | https://objects.lib.uidaho.edu/bunkerhill/bunkerhill266.pdf |

## Inline Data Tables (Byte-Identical to Companion Files)

<details>
<summary>key.tsv (52 active entries, 0 zero-occurrence)</summary>

```tsv
code	printed_word	code_no	book_page	pdf_page	value	system	evidence_tier	occurrences	cat_ids	source
abash	-	BHS_PRIV	-	-	Beale	bhs_private_addenda	period_witnessed	3	5469,5470	Absent from McNeill 1895 p. 1; pencilled 'Beale' above 1st Abash on bunkerhill92 (#5469) and decoded 'Beale' x2 on bunkerhill93
aniaga	Aniaga	02303	39	61	Appeal to	mcneill1895	period_witnessed	1	5470	McNeill 1895 (NY: American Code Co.), p. 39 (PDF p. 61), code 02303; page image visually verified
annatestic	-	BHS_PRIV	-	-	Carlin	bhs_private_addenda	bi_alphabetical_contextual	1	5468	Absent from McNeill 1895 pp. 32/35/40; contextually Mike Carlin (bunkerhill80/81/88); fits bi-alphabetical slot Alexander(Bradley)<Annatestic(Carlin)<Balac(Empire State); unglossed (strict bar=HOLE)
anotar	Anotar	02417	41	63	Application	mcneill1895	period_witnessed	1	5470	McNeill 1895 (NY: American Code Co.), p. 41 (PDF p. 63), code 02417; page image visually verified
atlantico	Atlantico	04024	68	90	I have reason to believe	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 68 (PDF p. 90), code 04024; page image visually verified
balac	-	BHS_PRIV	-	-	Empire State-Idaho M. & D. Co.	bhs_private_addenda	period_witnessed	2	5471	Absent from McNeill 1895 p. 83; explicitly glossed 'Empire State-Idaho M. & D. Co.' / 'Empire State' on bunkerhill13
bolsear	Bolsear	06955	117	139	Have communicated with	mcneill1895	period_witnessed	1	5468	McNeill 1895 (NY: American Code Co.), p. 117 (PDF p. 139), code 06955; page image visually verified
cheppia	Cheppia	10192	171	193	Have been destroyed by	mcneill1895	period_witnessed	1	5472	McNeill 1895 (NY: American Code Co.), p. 171 (PDF p. 193), code 10192; page image visually verified
consolations	-	BHS_PRIV	-	-	Heyburn	bhs_private_addenda	bi_alphabetical_contextual	2	5470	Absent from McNeill 1895 p. 197; contextually W. B. Heyburn (bunkerhill94/106 + bh97 marginalia); fits bi-alphabetical slot Caleb(Governor)<Consolations(Heyburn)<Debir(Last Chance); unglossed (strict bar=HOLE)
crotalos	Crotalos	12647	213	235	Estimated at about	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 213 (PDF p. 235), code 12647; page image visually verified
debir	-	BHS_PRIV	-	-	Last Chance Mining Co.	bhs_private_addenda	period_witnessed	1	5468	Absent from McNeill 1895 p. 223; purple-pencil repair above 'billor' on bunkerhill72 (#5468); glossed 'Last Chance Mining Co' on bunkerhill122
decolleter	Decolleter	13381	225	247	Dynamite explosion	mcneill1895	period_witnessed	1	5472	McNeill 1895 (NY: American Code Co.), p. 225 (PDF p. 247), code 13381; visually verified; confirmed verbatim on bunkerhill268
desposajas	Desposajas	14442	243	265	Flume(s)	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 243 (PDF p. 265), code 14442; visually verified (cf. desposajai='flumes(?)' on bunkerhill13)
dumah	-	BHS_PRIV	-	-	McBride	bhs_private_addenda	bi_alphabetical_contextual	2	5470	Absent from McNeill 1895 pp. 269-270; contextually John R. McBride (bunkerhill94/106 + bh97 marginalia); fits bi-alphabetical slot Dimon(Lindley)<Dumah(MacBride/McBride)<Edna(MacDonald); unglossed (strict bar=HOLE)
edizione	Edizione	16317	274	296	Has not been heard of since	mcneill1895	period_witnessed	1	5469	McNeill 1895 (NY: American Code Co.), p. 274 (PDF p. 296), code 16317; visually verified; confirmed on bunkerhill93
edward	-	BHS_PRIV	-	-	Miles	bhs_private_addenda	bi_alphabetical_contextual	1	5470	Absent from McNeill 1895 p. 274; contextually Miles claim patent application (bunkerhill58/94/106); fits bi-alphabetical slot Edna(MacDonald)<Edward(Miles)<Frank(P.D.); unglossed (strict bar=HOLE)
erector	Erector	18104	304	326	Insurance policy	mcneill1895	period_witnessed	1	5472	McNeill 1895 (NY: American Code Co.), p. 304 (PDF p. 326), code 18104; page image visually verified
ereigniss	Ereigniss	18107	304	326	Covered by insurance	mcneill1895	period_witnessed	1	5472	McNeill 1895 (NY: American Code Co.), p. 304 (PDF p. 326), code 18107; page image visually verified
erkundigen	Erkundigen	18175	305	327	Interest(s)	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 305 (PDF p. 327), code 18175; visually verified; confirmed by 'remaining interests' in bunkerhill284
escaparate	Escaparate	18391	309	331	To investigate	mcneill1895	period_witnessed	1	5469	McNeill 1895 (NY: American Code Co.), p. 309 (PDF p. 331), code 18391; visually verified; confirmed on bunkerhill93
estimateur	Estimateur	18905	317	339	To keep	mcneill1895	period_witnessed	1	5468	McNeill 1895 (NY: American Code Co.), p. 317 (PDF p. 339), code 18905; page image visually verified
eventaire	Eventaire	19152	322	344	Land	mcneill1895	period_witnessed	2	5471	McNeill 1895 (NY: American Code Co.), p. 322 (PDF p. 344), code 19152; page image visually verified
foliculo	Foliculo	20809	349	371	To be made	mcneill1895	period_witnessed	1	5472	McNeill 1895 (NY: American Code Co.), p. 349 (PDF p. 371), code 20809; page image visually verified
friritus	Friritus	21352	359	381	May be able to	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 359 (PDF p. 381), code 21352; page image visually verified
hannibal	-	BHS_PRIV	-	-	Shoshone	bhs_private_addenda	bi_alphabetical_contextual	1	5470	Absent from McNeill 1895 p. 397; Shoshone claim (bunkerhill94/106); ordered before Judah=Summit by glossed anchors Frank(P.D.)<Hannibal(Shoshone)<Hodius(Sinclair, bh14)<Hubert(Spokane, bh14)<Judah(Summit)<Justin(Sweeny, bh122); unglossed (strict bar=HOLE)
hauteur	Hauteur	23927	399	421	To notify	mcneill1895	period_witnessed	1	5470	McNeill 1895 (NY: American Code Co.), p. 399 (PDF p. 421), code 23927; page image visually verified
hazabra	Hazabra	23938	400	422	Last November	mcneill1895	period_witnessed	1	5469	McNeill 1895 (NY: American Code Co.), p. 400 (PDF p. 422), code 23938; visually verified; confirmed on bunkerhill93
huftbein	Huftbein	24580	410	432	Omitted	mcneill1895	period_witnessed	1	5470	McNeill 1895 (NY: American Code Co.), p. 410 (PDF p. 432), code 24580; page image visually verified
judah	-	BHS_PRIV	-	-	Summit	bhs_private_addenda	bi_alphabetical_contextual	1	5470	Absent from McNeill 1895 p. 441; Summit claim ('Shoshone and Summit', bunkerhill106); ordered after Hannibal=Shoshone by glossed anchors Hodius(Sinclair, bh14)<Hubert(Spokane, bh14)<Judah(Summit)<Justin(Sweeny, bh122); unglossed (strict bar=HOLE)
lendinella	Lendinella	27424	457	479	Preparing for (to)	mcneill1895	period_witnessed	1	5470	McNeill 1895 (NY: American Code Co.), p. 457 (PDF p. 479), code 27424; page image visually verified
leniendus	Leniendus	27433	457	479	At present	mcneill1895	period_witnessed	1	5472	McNeill 1895 (NY: American Code Co.), p. 457 (PDF p. 479), code 27433; page image visually verified
leticoso	Leticoso	27499	459	481	In order to prevent	mcneill1895	period_witnessed	1	5470	McNeill 1895 (NY: American Code Co.), p. 459 (PDF p. 481), code 27499; page image visually verified
lilietum	Lilietum	27656	461	483	It is very probable	mcneill1895	period_witnessed	1	5468	McNeill 1895 (NY: American Code Co.), p. 461 (PDF p. 483), code 27656; page image visually verified
loquentia	Loquentia	27925	466	488	Property(ies)	mcneill1895	period_witnessed	1	5472	McNeill 1895 (NY: American Code Co.), p. 466 (PDF p. 488), code 27925; page image visually verified
maimonetes	Maimonetes	28327	473	495	Protest(s)	mcneill1895	period_witnessed	1	5469	McNeill 1895 (NY: American Code Co.), p. 473 (PDF p. 495), code 28327; visually verified; confirmed by 'Protest' on bunkerhill93
pasteboard	Pasteboard	33131	553	575	Sell	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 553 (PDF p. 575), code 33131; page image visually verified
pasticcio	Pasticcio	33134	553	575	Will not sell	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 553 (PDF p. 575), code 33134; page image visually verified
percurrens	Percurrens	33630	561	583	Is set in	mcneill1895	period_witnessed	1	5470	McNeill 1895 (NY: American Code Co.), p. 561 (PDF p. 583), code 33630; page image visually verified
pindaresco	Pindaresco	34368	574	596	Showing	mcneill1895	period_witnessed	2	5470	McNeill 1895 (NY: American Code Co.), p. 574 (PDF p. 596), code 34368; page image visually verified
reviewed	Reviewed	38242	639	661	Will telegraph again as soon as possible as to	mcneill1895	period_witnessed	1	5469	McNeill 1895 (NY: American Code Co.), p. 639 (PDF p. 661), code 38242; visually verified; confirmed on bunkerhill93
saponify	Saponify	39597	662	684	Touch	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 662 (PDF p. 684), code 39597; page image visually verified
sarcoderm	Sarcoderm	39629	662	684	Trace(s)	mcneill1895	period_witnessed	1	5468	McNeill 1895 (NY: American Code Co.), p. 662 (PDF p. 684), code 39629; page image visually verified
squelette	Squelette	42510	710	732	Want(s)	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 710 (PDF p. 732), code 42510; page image visually verified
storlomia	Storlomia	42865	716	738	Water rights	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 716 (PDF p. 738), code 42865; page image visually verified
sublapsus	Sublapsus	43176	722	744	Went to	mcneill1895	period_witnessed	1	5469	McNeill 1895 (NY: American Code Co.), p. 722 (PDF p. 744), code 43176; visually verified; confirmed on bunkerhill93
supersero	Supersero	43497	727	749	I (we) will	mcneill1895	period_witnessed	1	5472	McNeill 1895 (NY: American Code Co.), p. 727 (PDF p. 749), code 43497; page image visually verified
supineness	Supineness	43505	727	749	Will be	mcneill1895	period_witnessed	1	5468	McNeill 1895 (NY: American Code Co.), p. 727 (PDF p. 749), code 43505; page image visually verified
taffeta	Taffeta	43863	733	755	Wood	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), p. 733 (PDF p. 755), code 43863; page image visually verified
techado	Techado	44163	738	760	Do you still think it is worth while	mcneill1895	period_witnessed	1	5468	McNeill 1895 (NY: American Code Co.), p. 738 (PDF p. 760), code 44163; page image visually verified
tenasmone	Tenasmone	44257	740	762	Write fully to — and inform him of all particulars	mcneill1895	period_witnessed	1	5470	McNeill 1895 (NY: American Code Co.), p. 740 (PDF p. 762), code 44257; page image visually verified
unbutton	Unbutton	TABLE_NUM	756	778	6,000	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), Numbers table p. 756 (PDF p. 778), Unbutton=6,000; page image visually verified
vermifugal	Vermifugal	TABLE_USD	767	789	$10,000	mcneill1895	period_witnessed	1	5471	McNeill 1895 (NY: American Code Co.), Money—American table p. 767 (PDF p. 789), Vermifugal=$10,000; confirmed in bunkerhill284
```
</details>

<details>
<summary>tokens.tsv (134 body tokens across Cat #5468–#5472)</summary>

```tsv
cat_id	item_id	word_no	line	raw_token	canonical_key	token_class	strict_read_bar	decoded_strict	decoded_full	note
5468	bunkerhill72	1	L1	Annatestic	annatestic	BHS_BI_ALPHA_CONTEXTUAL	HOLE	[Annatestic]	Carlin	Unglossed BHS private addenda word; Mike Carlin via bh80/bh81/bh88 + bi-alphabetical slot
5468	bunkerhill72	2	L1	kicking	-	CLEAR	CLEAR	kicking	kicking	
5468	bunkerhill72	3	L1	over	-	CLEAR	CLEAR	over	over	
5468	bunkerhill72	4	L1	sarcoderm	sarcoderm	MCNEILL_EXACT	READ	Trace(s)	Trace(s)	McNeill 39629 (p. 662); idiom 'kicking over the traces'
5468	bunkerhill72	5	L1	believe	-	CLEAR	CLEAR	believe	believe	
5468	bunkerhill72	6	L1	billor	debir	BHS_GLOSSED_PENCIL_REPAIR	READ	Last Chance Mining Co.	Last Chance Mining Co.	Contemporary purple-pencil repair 'debir' written directly above 'billor' on bh72; glossed 'Last Chance Mining Co' on bh122
5468	bunkerhill72	7	L1	bolsear	bolsear	MCNEILL_EXACT	READ	Have communicated with	Have communicated with	McNeill 06955 (p. 117)
5468	bunkerhill72	8	L1	him	-	CLEAR	CLEAR	him	him	
5468	bunkerhill72	9	L1	techado	techado	MCNEILL_EXACT	READ	Do you still think it is worth while	Do you still think it is worth while	McNeill 44163 (p. 738); confirmed by bh80 'worth while'
5468	bunkerhill72	10	L2	estimateur	estimateur	MCNEILL_EXACT	READ	To keep	To keep	McNeill 18905 (p. 317)
5468	bunkerhill72	11	L2	him	-	CLEAR	CLEAR	him	him	
5468	bunkerhill72	12	L2	away	-	CLEAR	CLEAR	away	away	
5468	bunkerhill72	13	L2	Lilietum	lilietum	MCNEILL_EXACT	READ	It is very probable	It is very probable	McNeill 27656 (p. 461)
5468	bunkerhill72	14	L2	supiness	supineness	MCNEILL_SLIP	HOLE	[supiness]	Will be	McNeill 43505 (p. 727); 2-letter telegraph omission 'supiness' for 'Supineness' (no period repair -> strict bar HOLE)
5468	bunkerhill72	15	L2	expensive.	-	CLEAR	CLEAR	expensive.	expensive.	
5469	bunkerhill92	1	L1	Abash	abash	BHS_GLOSSED	READ	Beale	Beale	Graphite pencil 'Beale' above 1st Abash on bh92; confirmed on bh93
5469	bunkerhill92	2	L1	Filed	-	CLEAR	CLEAR	Filed	Filed	
5469	bunkerhill92	3	L1	Naimonetes	maimonetes	MCNEILL_SLIP	READ	Protest(s)	Protest(s)	McNeill 28327 (p. 473); 1-letter M->N slip ('Naimonetes' for 'Maimonetes'); confirmed 'Protest' on contemporary decoding bh93
5469	bunkerhill92	4	L1	Hazabra	hazabra	MCNEILL_EXACT	READ	Last November	Last November	McNeill 23938 (p. 400); confirmed 'last November' on bh93
5469	bunkerhill92	5	L1	Edizione	edizione	MCNEILL_EXACT	READ	Has not been heard of since	Has not been heard of since	McNeill 16317 (p. 274); confirmed 'Has not heard of since' on bh93
5469	bunkerhill92	6	L1	Abash	abash	BHS_GLOSSED	READ	Beale	Beale	Confirmed 'Beale' on bh93
5469	bunkerhill92	7	L1	Sublapsus	sublapsus	MCNEILL_EXACT	READ	Went to	Went to	McNeill 43176 (p. 722); confirmed 'went to' on bh93
5469	bunkerhill92	8	L1	CoeurD'Alene	-	CLEAR	CLEAR	CoeurD'Alene	CoeurD'Alene	Overstruck/hand-inked apostrophe in D'A
5469	bunkerhill92	9	L2	today	-	CLEAR	CLEAR	today	today	
5469	bunkerhill92	10	L2	escaparate	escaparate	MCNEILL_EXACT	READ	To investigate	To investigate	McNeill 18391 (p. 309); slight typewriter kerning 'escapara te'; confirmed 'to investigate' on bh93
5469	bunkerhill92	11	L2	reviewed	reviewed	MCNEILL_EXACT	READ	Will telegraph again as soon as possible as to	Will telegraph again as soon as possible as to	McNeill 38242 (p. 639); confirmed verbatim 'Will telegraph again as soon as possible as to' on bh93
5469	bunkerhill92	12	L2	hear	-	CLEAR	CLEAR	hear	hear	
5469	bunkerhill92	13	L2	from	-	CLEAR	CLEAR	from	from	
5469	bunkerhill92	14	L2	him.	-	CLEAR	CLEAR	him.	him.	
5470	bunkerhill97	1	L1	No	-	CLEAR	CLEAR	No	No	
5470	bunkerhill97	2	L1	hearing	-	CLEAR	CLEAR	hearing	hearing	
5470	bunkerhill97	3	L1	Percurrens	percurrens	MCNEILL_EXACT	READ	Is set in	Is set in	McNeill 33630 (p. 561)
5470	bunkerhill97	4	L1	Hannibal	hannibal	BHS_BI_ALPHA_CONTEXTUAL	HOLE	[Hannibal]	Shoshone	Unglossed BHS private addenda; Shoshone claim (bh94/bh106); ordered <Hodius(Sinclair)<Hubert(Spokane)<Judah(Summit)
5470	bunkerhill97	5	L1	Judah	judah	BHS_BI_ALPHA_CONTEXTUAL	HOLE	[Judah]	Summit	Unglossed BHS private addenda; Summit claim ('Shoshone and Summit', bh106); ordered Hodius(Sinclair)<Hubert(Spokane)<Judah(Summit)<Justin(Sweeny)
5470	bunkerhill97	6	L1	protest	-	CLEAR	CLEAR	protest	protest	
5470	bunkerhill97	7	L1	land	-	CLEAR	CLEAR	land	land	
5470	bunkerhill97	8	L1	office	-	CLEAR	CLEAR	office	office	
5470	bunkerhill97	9	L1	huftbein	huftbein	MCNEILL_EXACT	READ	Omitted	Omitted	McNeill 24580 (p. 410)
5470	bunkerhill97	10	L2	hauteuer	hauteur	MCNEILL_SLIP	HOLE	[hauteuer]	To notify	McNeill 23927 (p. 399); 1-letter e-insertion 'hauteuer' for 'Hauteur' (no period repair -> strict bar HOLE)
5470	bunkerhill97	11	L2	of	-	CLEAR	CLEAR	of	of	
5470	bunkerhill97	12	L2	filing	-	CLEAR	CLEAR	filing	filing	
5470	bunkerhill97	13	L2	consolations	consolations	BHS_BI_ALPHA_CONTEXTUAL	HOLE	[consolations]	Heyburn	Unglossed BHS private addenda; W. B. Heyburn (bh94/bh106 + bh97 marginalia); bi-alphabetical slot Caleb(Governor)<Consolations(Heyburn)<Debir(Last Chance)
5470	bunkerhill97	14	L2	motion	-	CLEAR	CLEAR	motion	motion	
5470	bunkerhill97	15	L2	to	-	CLEAR	CLEAR	to	to	
5470	bunkerhill97	16	L2	disallow	-	CLEAR	CLEAR	disallow	disallow	
5470	bunkerhill97	17	L2	our	-	CLEAR	CLEAR	our	our	
5470	bunkerhill97	18	L2	anotar	anotar	MCNEILL_EXACT	READ	Application	Application	McNeill 02417 (p. 41)
5470	bunkerhill97	19	L2	Edward	edward	BHS_BI_ALPHA_CONTEXTUAL	HOLE	[Edward]	Miles	Unglossed BHS private addenda; Miles claim patent application (bh58/bh94/bh106); bi-alphabetical slot Edna(MacDonald)<Edward(Miles)<Frank(P.D.)
5470	bunkerhill97	20	L3	copy	-	CLEAR	CLEAR	copy	copy	
5470	bunkerhill97	21	L3	of	-	CLEAR	CLEAR	of	of	
5470	bunkerhill97	22	L3	consolations	consolations	BHS_BI_ALPHA_CONTEXTUAL	HOLE	[consolations]	Heyburn	Same unglossed BHS private addenda word as token 13 (W. B. Heyburn)
5470	bunkerhill97	23	L3	aniaga	aniaga	MCNEILL_EXACT	READ	Appeal to	Appeal to	McNeill 02303 (p. 39)
5470	bunkerhill97	24	L3	commissioner	-	CLEAR	CLEAR	commissioner	commissioner	
5470	bunkerhill97	25	L3	was	-	CLEAR	CLEAR	was	was	
5470	bunkerhill97	26	L3	first	-	CLEAR	CLEAR	first	first	
5470	bunkerhill97	27	L3	information	-	CLEAR	CLEAR	information	information	
5470	bunkerhill97	28	L3	received	-	CLEAR	CLEAR	received	received	
5470	bunkerhill97	29	L4	abash	abash	BHS_GLOSSED	READ	Beale	Beale	Glossed 'Beale' on bh92 (#5469) & bh93
5470	bunkerhill97	30	L4	dumah	dumah	BHS_BI_ALPHA_CONTEXTUAL	HOLE	[dumah]	McBride	Unglossed BHS private addenda; John R. McBride (bh94/bh106 + bh97 marginalia); bi-alphabetical slot Dimon(Lindley)<Dumah(McBride)<Edna(MacDonald)
5470	bunkerhill97	31	L4	lendinella	lendinella	MCNEILL_EXACT	READ	Preparing for (to)	Preparing for (to)	McNeill 27424 (p. 457)
5470	bunkerhill97	32	L4	make	-	CLEAR	CLEAR	make	make	
5470	bunkerhill97	33	L4	pindaresco	pindaresco	MCNEILL_EXACT	READ	Showing	Showing	McNeill 34368 (p. 574)
5470	bunkerhill97	34	L4	dumah	dumah	BHS_BI_ALPHA_CONTEXTUAL	HOLE	[dumah]	McBride	Same unglossed BHS private addenda word as token 30 (John R. McBride)
5470	bunkerhill97	35	L4	tenasmone	tenasmone	MCNEILL_EXACT	READ	Write fully to — and inform him of all particulars	Write fully to — and inform him of all particulars	McNeill 44257 (p. 740)
5470	bunkerhill97	36	L4	commissioner	-	CLEAR	CLEAR	commissioner	commissioner	
5470	bunkerhill97	37	L5	Herman	-	CLEAR	CLEAR	Herman	Herman	Clear-text surname: Binger Hermann, U.S. General Land Office Commissioner (1897-1903), underlined in pencil on bh97
5470	bunkerhill97	38	L5	leticoso	leticoso	MCNEILL_EXACT	READ	In order to prevent	In order to prevent	McNeill 27499 (p. 459)
5470	bunkerhill97	39	L5	until	-	CLEAR	CLEAR	until	until	
5470	bunkerhill97	40	L5	pindaresco	pindaresco	MCNEILL_EXACT	READ	Showing	Showing	McNeill 34368 (p. 574)
5470	bunkerhill97	41	L5	reaches	-	CLEAR	CLEAR	reaches	reaches	
5470	bunkerhill97	42	L5	Washington.	-	CLEAR	CLEAR	Washington.	Washington.	
5471	bunkerhill262	1	L1	Jacquot	-	CLEAR	CLEAR	Jacquot	Jacquot	
5471	bunkerhill262	2	L1	squelette	squelette	MCNEILL_EXACT	READ	Want(s)	Want(s)	McNeill 42510 (p. 710)
5471	bunkerhill262	3	L1	vermifugel	vermifugal	MCNEILL_SLIP	READ	$10,000	$10,000	McNeill Money—American table p. 767; 1-letter a->e slip ('vermifugel' for 'Vermifugal'); confirmed '$10,000' in bh284
5471	bunkerhill262	4	L1	all	-	CLEAR	CLEAR	all	all	
5471	bunkerhill262	5	L1	remaining	-	CLEAR	CLEAR	remaining	remaining	
5471	bunkerhill262	6	L1	erkundigem	erkundigen	MCNEILL_SLIP	READ	Interest(s)	Interest(s)	McNeill 18175 (p. 305); 1-letter n->m slip ('erkundigem' for 'Erkundigen'); confirmed 'remaining interests' in bh284
5471	bunkerhill262	7	L1	including	-	CLEAR	CLEAR	including	including	
5471	bunkerhill262	8	L2	storlomia	storlomia	MCNEILL_EXACT	READ	Water rights	Water rights	McNeill 42865 (p. 716)
5471	bunkerhill262	9	L2	and	-	CLEAR	CLEAR	and	and	
5471	bunkerhill262	10	L2	taffeta	taffeta	MCNEILL_EXACT	READ	Wood	Wood	McNeill 43863 (p. 733)
5471	bunkerhill262	11	L2	crotalos	crotalos	MCNEILL_EXACT	READ	Estimated at about	Estimated at about	McNeill 12647 (p. 213)
5471	bunkerhill262	12	L2	unbutton	unbutton	MCNEILL_EXACT	READ	6,000	6,000	McNeill Numbers table p. 756
5471	bunkerhill262	13	L2	cords	-	CLEAR	CLEAR	cords	cords	Verified absent from McNeill 1895 pp. 202-203
5471	bunkerhill262	14	L2	by	-	CLEAR	CLEAR	by	by	
5471	bunkerhill262	15	L3	Jacquot	-	CLEAR	CLEAR	Jacquot	Jacquot	
5471	bunkerhill262	16	L3	pasticcio	pasticcio	MCNEILL_EXACT	READ	Will not sell	Will not sell	McNeill 33134 (p. 553)
5471	bunkerhill262	17	L3	part	-	CLEAR	CLEAR	part	part	
5471	bunkerhill262	18	L3	he	-	CLEAR	CLEAR	he	he	
5471	bunkerhill262	19	L3	believes	-	CLEAR	CLEAR	believes	believes	
5471	bunkerhill262	20	L3	can	-	CLEAR	CLEAR	can	can	
5471	bunkerhill262	21	L3	pasteboard	pasteboard	MCNEILL_EXACT	READ	Sell	Sell	McNeill 33131 (p. 553)
5471	bunkerhill262	22	L4	balac	balac	BHS_GLOSSED	READ	Empire State-Idaho M. & D. Co.	Empire State-Idaho M. & D. Co.	Glossed 'Empire State-Idaho M. & D. Co.' on bh13
5471	bunkerhill262	23	L4	atlantico	atlantico	MCNEILL_EXACT	READ	I have reason to believe	I have reason to believe	McNeill 04024 (p. 68)
5471	bunkerhill262	24	L4	our	-	CLEAR	CLEAR	our	our	
5471	bunkerhill262	25	L4	despasajas	desposajas	MCNEILL_SLIP	HOLE	[despasajas]	Flume(s)	McNeill 14442 (p. 243); 1-letter o->a slip ('despasajas' for 'Desposajas'; cf. bh13 'desposajai'='flumes(?)'; bh284 writes 'grade line' -> strict bar HOLE)
5471	bunkerhill262	26	L4	will	-	CLEAR	CLEAR	will	will	
5471	bunkerhill262	27	L4	not	-	CLEAR	CLEAR	not	not	
5471	bunkerhill262	28	L4	saponify	saponify	MCNEILL_EXACT	READ	Touch	Touch	McNeill 39597 (p. 662)
5471	bunkerhill262	29	L4	jacquots	-	CLEAR	CLEAR	jacquots	jacquots	
5471	bunkerhill262	30	L5	eventaire	eventaire	MCNEILL_EXACT	READ	Land	Land	McNeill 19152 (p. 322)
5471	bunkerhill262	31	L5	and	-	CLEAR	CLEAR	and	and	
5471	bunkerhill262	32	L5	friritus	friritus	MCNEILL_EXACT	READ	May be able to	May be able to	McNeill 21352 (p. 359)
5471	bunkerhill262	33	L5	Miss	-	CLEAR	CLEAR	Miss	Miss	Verified absent from McNeill 1895 p. 497
5471	bunkerhill262	34	L5	balac	balac	BHS_GLOSSED	READ	Empire State-Idaho M. & D. Co.	Empire State-Idaho M. & D. Co.	Glossed 'Empire State-Idaho M. & D. Co.' on bh13
5471	bunkerhill262	35	L5	eventaire.	eventaire	MCNEILL_EXACT	READ	Land	Land	McNeill 19152 (p. 322)
5472	bunkerhill280	1	L1	Want	-	CLEAR	CLEAR	Want	Want	
5472	bunkerhill280	2	L1	all	-	CLEAR	CLEAR	all	all	
5472	bunkerhill280	3	L1	our	-	CLEAR	CLEAR	our	our	
5472	bunkerhill280	4	L1	loquentia	loquentia	MCNEILL_EXACT	READ	Property(ies)	Property(ies)	McNeill 27925 (p. 466)
5472	bunkerhill280	5	L1	not	-	CLEAR	CLEAR	not	not	
5472	bunkerhill280	6	L1	destroyed	-	CLEAR	CLEAR	destroyed	destroyed	
5472	bunkerhill280	7	L1	by	-	CLEAR	CLEAR	by	by	
5472	bunkerhill280	8	L1	decolletea	decolleter	MCNEILL_SLIP	READ	Dynamite explosion	Dynamite explosion	McNeill 13381 (p. 225); 1-letter r->a wire slip on bh280; confirmed verbatim 'Decolleter' in same-day letter witness bh268
5472	bunkerhill280	9	L1	ereigniss	ereigniss	MCNEILL_EXACT	READ	Covered by insurance	Covered by insurance	McNeill 18107 (p. 304)
5472	bunkerhill280	10	L2	with	-	CLEAR	CLEAR	with	with	
5472	bunkerhill280	11	L2	additions	-	CLEAR	CLEAR	additions	additions	
5472	bunkerhill280	12	L2	foliculo	foliculo	MCNEILL_EXACT	READ	To be made	To be made	McNeill 20809 (p. 349)
5472	bunkerhill280	13	L2	as	-	CLEAR	CLEAR	as	as	
5472	bunkerhill280	14	L2	reconstruction	-	CLEAR	CLEAR	reconstruction	reconstruction	
5472	bunkerhill280	15	L2	progresses.	-	CLEAR	CLEAR	progresses.	progresses.	
5472	bunkerhill280	16	L2	Wire	-	CLEAR	CLEAR	Wire	Wire	
5472	bunkerhill280	17	L3	exact	-	CLEAR	CLEAR	exact	exact	
5472	bunkerhill280	18	L3	status	-	CLEAR	CLEAR	status	status	
5472	bunkerhill280	19	L3	leniendus	leniendus	MCNEILL_EXACT	READ	At present	At present	McNeill 27433 (p. 457)
5472	bunkerhill280	20	L3	send	-	CLEAR	CLEAR	send	send	
5472	bunkerhill280	21	L3	copy	-	CLEAR	CLEAR	copy	copy	
5472	bunkerhill280	22	L3	erector	erector	MCNEILL_EXACT	READ	Insurance policy	Insurance policy	McNeill 18104 (p. 304)
5472	bunkerhill280	23	L3	and	-	CLEAR	CLEAR	and	and	
5472	bunkerhill280	24	L3	supersero	supersero	MCNEILL_EXACT	READ	I (we) will	I (we) will	McNeill 43497 (p. 727)
5472	bunkerhill280	25	L4	advise	-	CLEAR	CLEAR	advise	advise	
5472	bunkerhill280	26	L4	what	-	CLEAR	CLEAR	what	what	
5472	bunkerhill280	27	L4	portions	-	CLEAR	CLEAR	portions	portions	
5472	bunkerhill280	28	L4	cheppia.	cheppia	MCNEILL_EXACT	READ	Have been destroyed by	Have been destroyed by	McNeill 10192 (p. 171)
```
</details>

## License
Released under the **MIT License** (Copyright (c) 2026 Vincent Johansson, assisted by Google Gemini (via Google Antigravity)); underlying scans remain subject to University of Idaho Library Special Collections (`NoC-US/1.0`) and Internet Archive / University of California terms.
