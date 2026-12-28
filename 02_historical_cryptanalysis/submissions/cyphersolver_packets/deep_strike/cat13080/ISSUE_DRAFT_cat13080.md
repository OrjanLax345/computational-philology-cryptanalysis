# Cat `#13080` (Cornelis Moeringh -> Gaspar Fagel, 1680/1681-1684): Authentic 4-Block Multi-Alphabet Key Rebuilt from 22 Glossed Sibling Runs & Reading of All Three Target Letters

**Target:** Catalogue `#13080` (`cls: A`, `vetting.verdict: open`; no earlier published decipherment found in DECODE, Cryptiana/Lasry, or open web)
**Prior-work credit:** Explicitly credits **dbourdeau with Claude (Opus 5.6)** (23/27 December 2026 `catalogue.json` screening note), who first noted Fagel's 1681–1682 clerk-glossed sibling runs as the key source and drafted `"dat den Coninck [geen] geweten [heeft]"` for the unglossed run of 13/23 September 1684 (`358_0064L`, partly by inference, leaving numbers `267` and `392` open and flagging the draft for a second reader). Building on that screening note, this submission provides an independent high-resolution visual verification of all three target letters and 22 clerk-glossed sibling runs, works out the full 4-block multi-alphabet key algebra, resolves `82` (`geen`), `91` (`heeft`), `SW:23` (`geweten`), and `392` (`Vranckrijck`), and transcribes/decodes `355_0002L` (`Heer Graeff Alefelt`) and `355_0101R`–`0102L`.
**Archival source:** Nationaal Archief (The Hague), `3.01.18` (Archief van Gaspar Fagel), inv. `355` (scans `0002`, `0101`-`0102`) and inv. `358` (scan `0064`), plus contemporary clerk-glossed sibling letters in inv. `355` and inv. `356` (1681-1682)
**Attribution:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity)
**License:** All original contributions in this submission (transcriptions, key/token TSV tables, JSON summary, standalone verifier, and notes) are released under the **MIT License** (underlying Nationaal Archief manuscript facsimiles are excluded and remain under their original archival/public-domain status).

---

## Summary & Honest Counts

Using high-resolution Nationaal Archief IIIF scans of the three target letters and an exhaustive screen of `3.01.18` inv. `355` (all 125 scans) and inv. `356` (1682), we extracted **22 contemporary clerk-glossed cipher runs** from Fagel's office (1681-1682) and worked out the exact structure of Cornelis Moeringh's nomenclator:

- **24-letter Dutch cipher alphabet (`a b c d e f | g h i k l m | n o p q r s | t u w x y z`):** encoded on the 24 numbers `9..19, 26..38` partitioned into four 6-number blocks `B1=[9..14]`, `B2=[15..19,26]`, `B3=[27..32]`, `B4=[33..38]`.
- **Switch signs `20..25`:** select deterministic block permutations of those four 6-number blocks (`20 = B1,B2,B3,B4` forward; `21 = rev(B4..B1)` full reversal; `23 = B3,B4,B1,B2` half-swap; `24 = B2,B1,B4,B3` adjacent pair-swap; `25 = B4,B3,B2,B1` block-order reversal). The active alphabet persists across word codes until another switch sign appears (verified directly on `355_0034L`).
- **Word codes (`>= 39`):** strictly alphabetical common Dutch words (`39=aen` .. `165=wel`), followed by alphabetical titles/offices (`205=Envoye` .. `244=Stat`) and polities/sovereigns/institutions (`265=Keijser` .. `392=Vranckrijck`). Across all 22 clerk-glossed sibling runs (**43** clerk-glossed sibling word codes + 4 glossed alphabets `20, 21, 24, 25`), the table reproduces every glossed passage with **0 conflicts**; combined with **3** word codes clerk-glossed on target `355_0101R` (`142, 149, 302`) and **3** deduced from unglossed letters (`67, 82, 91`), the full resolved word table comprises **49** entries.

### Exact Whole-Word Counts (Unmodified Received Words Only)

| Scope | Raw Tokens | Whole Words | Strictly Clerk-Glossed / Sibling-Attested | Full Key (incl. 3 Deduced Entries `82`, `91`, `SW:23`) | Open |
|---|---:|---:|---:|---:|---:|
| **Letter 1 (`355_0002L`, 25 Dec. 1680 / 4 Jan. 1681, UNGLOSSED)** | `11` | `3` | **`3/3` (`100.0%`)** | **`3/3` (`100.0%`)** | `0` |
| **Letter 2 (`355_0101R`, 12/22 Nov. 1681, 4 clerk-glossed runs)** | `16` | `10` | **`10/10` (`100.0%`)** | **`10/10` (`100.0%`)** | `0` |
| **Letter 2 cont. (`355_0102L`, 12/22 Nov. 1681, UNGLOSSED)** | `2` | `2` | `0/2` (`0.0%`) | `0/2` (`0.0%`) | `2` (`139`, `108`) |
| **Letter 3 (`358_0064L`, 13/23 Sept. 1684, UNGLOSSED)** | `15` | `6` | `3/6` (`50.0%`) + `5/7` letters of `geweten` | **`6/6` (`100.0%`)** | `0` |
| **All unglossed target passages (`L1 + L2e + L3`)** | `28` | `11` | `6/11` (`54.5%`) | **`9/11` (`81.8%`)** | `2` (`139`, `108`) |
| **All 3 target letters combined (`L1 + L2a-e + L3`)** | `44` | `21` | `16/21` (`76.2%`) | **`19/21` (`90.5%`)** | `2` (`139`, `108`) |

### Active Key Hygiene & Attestation Split (`key.tsv`)

- **Active target key (`key.tsv`):** **`34` active entries** (`4` switches + `16` alphabet-letter pairs + `14` word codes), **`0` zero-occurrence entries** (every entry occurs `>= 1x` in the 3 target letters; the 2 unresolved codes `139`, `108` on `355_0102L` are excluded from `key.tsv` and left open).
- **Target-only attestation split:** **`34` active entries = `6` attested `>= 2x` + `28` singletons (`1x`)**.
- **Full-corpus attestation split (targets + 22 glossed sibling runs):** **`34` active entries = `24` attested `>= 2x` + `10` singletons (`1x`)**.
- **Provenance split of the `34` active entries:** `24` independently attested in clerk-glossed sibling letters (`355_0006`..`356_0126`) + `3` attested by contemporary clerk glosses on `355_0101R` itself (`W:142`, `W:149`, `W:302`) + `2` structurally fixed within sibling-glossed alphabets (`A20:35`, `A25:11`) + `5` deduced from target/cross-document context & 4-block symmetry (`SW:23=A23`, `A23:9=n`, `A23:31=e`, `W:82=geen`, `W:91=heeft`).
- **Reconciliation with the 23/27 Dec 2026 screening note (`dbourdeau with Claude (Opus 5.6)` — `267` and `392`):** The screening note drafted `"dat den Coninck [geen] geweten [heeft]"` for `358_0064L` and noted numbers `267` and `392` as open. Visual 4x inspection of `358_0064L` establishes that its two bracketed slots correspond to bare-ink **`82`** (`geen`, token 4; Moeringh's cursive Dutch `8` is written as an open-top U-cup plus downstroke, confirmed pixel-for-pixel against `1684` on the exact same page `358_0064L` and against `83` on `355_0028R` and `80` on `356_0022R`) and **`91`** (`heeft`, token 15; independently confirmed in unglossed sibling `355_0072L`, `67 . 215 . 91` = `die Heer heeft`), with `SW:23` (`31=e, 9=n`) completing `geweten`. Neither `267` nor `392` appears in the bare-ink tokens of the three target letters (`355_0002L`, `355_0101R`–`0102L`, `358_0064L`): genuine **`392`** is independently attested in clerk-glossed sibling `355_0006L` (`113 . 392` glossed `met Vrc:` = `met Vranckrijck`), while **`267`** does not occur in any of the three target letters or our 22 clerk-glossed sibling runs (it either reflects a low-zoom screening reading or belongs to another unscreened folio in the `265–392` sovereign/polity block between `265=Keijser` and `275=Brandenburgh`). Meanwhile, `355_0101R` is clerk-glossed in Fagel's hand, and its unglossed concluding page `355_0102L` holds the two genuinely open target codes **`139`** and **`108`**.
- **No human Dutch historian has reviewed this reading.**

---

## Raw Bare-Ink Transcription, Unedited Key Output, Editorial Reading & Translation

### Letter 1: Copenhagen, 25 December 1680 (OS) / 4 January 1681 (NS) — `NL-HaNA_3.01.18_355_0001`–`0002` (UNGLOSSED)
- **Clear Dutch context (`355_0002L`, lines 22–28):** `... datmen al enich berouw soude gevoelen over de evacuatie van Wismar, waer van men de overgave om vele redenen noch wel hadde konnen procrastineren; ende datmen selfs al wat onvernoecht soude wesen tegen den` **`[CIPHER]`** `dewelcke de inruyminge van die Stadt, conform de tractaten, al wat hevig (misschien ter believen van Vranckr:, ende om tot Parys beter faveur te wacken) soude hebben aengebonden;`
- **Raw bare-ink ciphertext (`355_0002L`, line 25):** `215 . 210 . 20 . 9 . 19 . 13 . 14 . 21 . 34 . 28 . 14 .`
- **Unedited raw key output (100% sibling-attested):** `Heer Graeff alefelt`
- **Editorial Dutch reading:** `Heer Graeff Alefelt` (Count Frederik Ahlefeldt, Grand Chancellor of Denmark)
- **English translation:** "...that some regret is felt over the evacuation of Wismar, the handover of which could for many reasons still have been delayed; and that one is even somewhat displeased with the **Lord Count Ahlefeldt**, who allegedly pressed the surrender of that town according to the treaties rather eagerly (perhaps to please France and to gain greater favour at Paris)."

### Letter 2: Copenhagen, 12/22 November 1681 — `NL-HaNA_3.01.18_355_0100R`–`0102L` (`0101R` glossed; `0102L` UNGLOSSED)
- **Run 2a (`355_0101R`, line 2; margin gloss `aen [?] welgem. Hr.`):**
  - Raw bare-ink: `39 . 165 . 85 . 215`
  - Unedited raw key output: `aen wel gemelte Heer`
- **Run 2b (`355_0101R`, line 5; interlinear gloss `den selven`):**
  - Raw bare-ink: `64 . 142`
  - Unedited raw key output: `den selven`
- **Run 2c (`355_0101R`, lines 7–8; margin gloss `tot Weenen.`):**
  - Raw bare-ink: `149 . 20 . 35 . 13 . 27 . 21 . 34 . 26`
  - Unedited raw key output: `tot wenen`
- **Run 2d (`355_0101R`, line 10; inline gloss `in Hollant.`):**
  - Raw bare-ink: `103 . 302 .`
  - Unedited raw key output: `in Hollant`
- **Editorial Dutch reading (`355_0101R`, lines 2–10):** `want men aen wel gemelte Heer in verscheyde rencontres niet alleen heeft belooft, dat men in sijne eyschen op den Staet (alhoewel dit juyst soo groot niet uytvalt) noch onredelijk noch exorbitant soude wesen, ne maer ook den selven heeft gebeden (het geene U Wel Ed. Gestr. gelieve te mesnageren) dat deselve sijne devoiren wilde employeren tot Wenen ten eynde van die sijde mede een hant mochte geleent worden om in die saken tot eene goede afkomste te laten arbeyden in Hollant.`
- **English translation (`355_0101R`):** "...for one has not only promised **to the aforementioned Lord** [the Imperial envoy Count Berka, introduced on `355_0101L`] in several meetings that in one's demands upon the State (though this may not turn out quite so large) one would be neither unreasonable nor exorbitant, but also requested **the same** (which Your Honour will please handle discreetly) that he would employ his efforts **at Vienna**, so that from that side too a hand might be lent to work toward a good settlement of those affairs **in Holland**."
- **Run 2e (`355_0102L`, line 10; UNGLOSSED concluding page of the same letter):**
  - Clear Dutch context: `Daer tegens wert mij versekert, dat desen Conink den 11 deser met sijn eyge handt aenden Keurvorst heeft geschreven: en aengesien` **`[CIPHER]`** `eens sijne bekommeringe toonde, wanneer de tijdinge hier in viel van het slaen en dissiperen der Brandenburghse schepen op de Spaense kusten...`
  - Raw bare-ink: `139 . 108`
  - Unedited raw key output: `[139] [108]`
  - Editorial reading (open codes bracketed): `[?sijne] [?Majesteit]` (tentative only: `139` follows attested `138=sijn`; `108` precedes attested `113=met`, with visual runner-up `100` for the final cursive loop).
  - English translation: "On the other hand, I am assured that this King wrote on the 11th of this month in his own hand to the Elector [of Brandenburg]; and seeing that **`[139] [108]`** (`[?His] [?Majesty]`) once showed his concern when the news arrived here of the defeat and dispersal of the Brandenburg ships on the Spanish coasts..."

### Letter 3: Copenhagen, 13/23 September 1684 — `NL-HaNA_3.01.18_358_0063R`–`0064L` (UNGLOSSED)
- **Clear Dutch context (`358_0063R` bottom – `358_0064L` lines 1–4):** `Heel anders schijnt daer van geoordeelt te hebben den C. F. van Brandenb. dewelcke de prediker van hare Majesteit de regerende Coninginne van Denem: aen sijn Hoff ontmoetende ontrent der uure als daer van, bij lopende maer goede sekerh: was ingekomen, hem seide, vandage hebbe ik wat nieuws ervaren` **`[CIPHER]`** `welcke vergaende woorden het object van een Minister in Coppenh: wel niet schijnen te constitueren...`
- **Raw bare-ink ciphertext (`358_0064L`, line 2):** `62 . 64 . 373 . 82 . 25 . 27 - 37 . 11 - 20 . 13 , 33 . 23 - 31 . 9 . 91 .`
- **Unedited raw key output (strict sibling-glossed only):** `dat den Coninck [82] gewet[23:31][23:9] [91]`
- **Unedited raw key output (full key with `82`, `91`, and 4-block `SW:23`):** `dat den Coninck geen geweten heeft`
- **Editorial Dutch reading:** `dat den Coninck geen geweten heeft`
- **English translation:** "Quite differently seems the Elector of Brandenburg to have judged of it [the Danish occupation of Holstein-Gottorp], who, meeting the chaplain of Her Majesty the reigning Queen of Denmark at his court around the hour when running but reliable news of it arrived, said to him: 'Today I have learned something new: **that the King has no conscience**' — which far-going words would scarcely seem to constitute the proper matter for a Minister in Copenhagen..."

---

## Transcription Doubts & Visual Ink Audit

- `82` (`358_0064L` line 2, token 4) — read: `82`; checked: 4x native IIIF image against same-hand `1684` on `358_0064L`, `83` on `355_0028R`, and `80` on `356_0022R`, plus alphabetical slot `80=en < 82=geen < 83=gene` and Dutch context. Moeringh writes `8` as an open-top U-cup followed by a diagonal downstroke, which can resemble `01` at low zoom; same-page `1684` settles it unambiguously as `8`.
- `85` (`355_0101R` line 2, token 3) — read: `85`; checked: 6x native IIIF image against `9` in `39`/`149` on the same page (Moeringh's `9` descends far below the baseline, whereas `85` ends at the baseline), `85 . 210` on `355_0019L`, the margin gloss `welgem.` (`welgemelte`), and alphabetical slot `83=gene < 85=gemelte`.
- `108` (`355_0102L` line 10, token 2) — read: `108` (visual runner-up `100`); checked: 2.5x native IIIF comparison against `138` (`355_0034L`, `355_0006R`) and `298`/`290` (`355_0036L`). Both `139` and `108` lack glossed sibling attestation and are kept open in `tokens.tsv` and excluded from `key.tsv`.
- `64` (`358_0064L` line 2, token 2) — read: `64`; checked: 4x native IIIF image shows crisp triangular `4` identical to `1684` on the same page (distinct from `9` in `9 . 91`).

---

## Bonus Unglossed Passages Verified in the Same Bundles (Outside the 3 Target Letters)

While screening inv. `355` and inv. `356` for glossed siblings, we also verified four additional short unglossed runs in Moeringh's hand (not counted in the Cat `#13080` target totals above):
- `355_0036R`: `64 . 235 . 152 . 275` -> `den Resident van den Brandenburgh` (`4/4` sibling-attested).
- `355_0040L`: `277` -> `Lunenburgh` (`1/1` sibling-attested).
- `355_0072L` (28 Sept. / 8 Oct. 1681): `67 . 215 . 91` -> `die Heer heeft` (confirming `91 = heeft` independently of `358_0064L`!) and `129 . 195 . 20 . 27 . 28 . 31 . 35 . 13 . 15 . 21 . 34 . 26` -> `[129] [195] norwegen` (`Norwegen` 100% decoded; `129`, `195` open).
- `356_0163L` (9/19 Dec. 1682): `372 . 80 . 275` (`Denemarcken en Brandenburgh`) and `350` (`Sweden`) (`4/4` sibling-attested).

---

## Inline Tables (`key.tsv` and `tokens.tsv` — Byte-Identical to Packet Files)

<details>
<summary>key.tsv (34 active target entries; 0 zero-occurrence entries)</summary>

```tsv
key_id	type	code	value	target_count	glossed_sibling_count	provenance_class	provenance_detail
SW:20	switch	20	A20 (B1,B2,B3,B4 forward)	3	5	glossed_sibling	glossed siblings: 355_0006L_c,355_0025L_b,355_0034L_a,355_0098L,355_0103R
SW:21	switch	21	A21 (rev B4..B1)	2	2	glossed_sibling	glossed siblings: 355_0034L_a,355_0098L
SW:23	switch	23	A23 (B3,B4,B1,B2 half-swap)	1	0	deduced_4block	deduced from 4-block alphabet algebra + 358_0064L 'geweten' (not in 1681-82 glossed corpus)
SW:25	switch	25	A25 (B4,B3,B2,B1 block-reverse)	1	6	glossed_sibling	glossed siblings: 355_0034L_b,356_0102L,356_0120L,356_0126L
A20:9	letter_A20	9	a	1	2	glossed_sibling	glossed siblings: 355_0006L_c,355_0103R
A20:13	letter_A20	13	e	3	4	glossed_sibling	glossed siblings: 355_0025L_b,355_0034L_a,355_0103R
A20:14	letter_A20	14	f	1	2	glossed_sibling	glossed siblings: 355_0025L_b
A20:19	letter_A20	19	l	1	1	glossed_sibling	glossed siblings: 355_0098L
A20:27	letter_A20	27	n	1	2	glossed_sibling	glossed siblings: 355_0006L_c,355_0034L_a
A20:33	letter_A20	33	t	1	2	glossed_sibling	glossed siblings: 355_0006L_c,355_0098L
A20:35	letter_A20	35	w	1	0	structural_glossed_alphabet	fixed by 6-letter block order of sibling-glossed alphabet A20 (5 glossed sibling runs)
A21:14	letter_A21	14	t	1	1	glossed_sibling	glossed siblings: 355_0034L_b
A21:26	letter_A21	26	n	1	2	glossed_sibling	glossed siblings: 355_0034L_b,355_0098L
A21:28	letter_A21	28	l	1	1	glossed_sibling	glossed siblings: 355_0098L
A21:34	letter_A21	34	e	2	5	glossed_sibling	glossed siblings: 355_0034L_a,355_0034L_b,355_0098L
A23:9	letter_A23	9	n	1	0	deduced_4block	fixed by 4-block half-swap alphabet A23 + 358_0064L 'geweten'
A23:31	letter_A23	31	e	1	0	deduced_4block	fixed by 4-block half-swap alphabet A23 + 358_0064L 'geweten'
A25:11	letter_A25	11	w	1	0	structural_glossed_alphabet	fixed by 6-letter block order of sibling-glossed alphabet A25 (4 glossed sibling runs)
A25:27	letter_A25	27	g	1	2	glossed_sibling	glossed siblings: 355_0034L_b
A25:37	letter_A25	37	e	1	9	glossed_sibling	glossed siblings: 355_0034L_b,356_0102L,356_0120L,356_0126L
W:39	word	39	aen	1	2	glossed_sibling	356_0022L ('aen den Heer Envoye van Sueden'); 356_0024R ('aen den voors. Heer Envoye van Lunenb.'); 355_0101R
W:62	word	62	dat	1	2	glossed_sibling	355_0025L ('dat den Resident van Brandenb.'); 355_0034L ('dat')
W:64	word	64	den	2	6	glossed_sibling	355_0006L; 355_0025L; 355_0028R; 355_0101R; 356_0022L; 356_0022R; 356_0024R
W:82	word	82	geen	1	0	deduced_context	358_0064L unglossed ('dat den Coninck geen geweten heeft'); alphabetical slot between 80=en and 83=gene; ink open-8 verified against '1684' on same page
W:85	word	85	gemelte	1	1	glossed_target_and_sibling	355_0101R margin gloss ('aen ... welgem. Hr.'); 355_0019L ('85.210', margin 'de Graeff'); alphabetical slot after 83=gene
W:91	word	91	heeft	1	0	deduced_cross_doc	358_0064L unglossed ('... geweten heeft') + independent unglossed sibling 355_0072L ('die Heer heeft'); alphabetical slot between 85=gemelte and 94=het
W:103	word	103	in	1	1	glossed_sibling	355_0025L ('in t cyffer'); 355_0101R ('in Hollant.')
W:142	word	142	selven	1	0	glossed_target	355_0101R interlinear gloss ('den selven'); alphabetical slot directly after 141=selfs (356_0120L)
W:149	word	149	tot	1	0	glossed_target	355_0101R margin gloss ('tot Weenen.'); alphabetical slot between 145=te and 151=van
W:165	word	165	wel	1	1	glossed_sibling	355_0034L ('niet te min wel'); 355_0101R ('welgem.')
W:210	word	210	Graeff	1	2	glossed_sibling	355_0019L ('de Graeff'); 355_0103R ('Heer Graeff van Berca')
W:215	word	215	Heer	2	7	glossed_sibling	355_0006L (2x); 355_0006R; 355_0028R; 355_0101R; 355_0103R; 356_0022L; 356_0024R
W:302	word	302	Hollant	1	0	glossed_target	355_0101R inline gloss ('in Hollant.')
W:373	word	373	Coninck	1	1	glossed_sibling	356_0022R ('den Co: [van Denem.]')
```

</details>

<details>
<summary>tokens.tsv (44 raw tokens across the 3 target letters)</summary>

```tsv
run_id	scan	page_line	pos	raw_token	token_type	active_alphabet	key_id	raw_decode	gloss_status	notes
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	1	215	word	A20	W:215	Heer	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	2	210	word	A20	W:210	Graeff	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	3	20	switch	A20	SW:20	<A20>	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	4	9	letter	A20	A20:9	a	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	5	19	letter	A20	A20:19	l	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	6	13	letter	A20	A20:13	e	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	7	14	letter	A20	A20:14	f	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	8	21	switch	A21	SW:21	<A21>	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	9	34	letter	A21	A21:34	e	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	10	28	letter	A21	A21:28	l	unglossed	
L1_355_0002L	NL-HaNA_3.01.18_355_0002	355_0002L line 25	11	14	letter	A21	A21:14	t	unglossed	
L2a_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R line 2	1	39	word	A20	W:39	aen	glossed_margin	
L2a_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R line 2	2	165	word	A20	W:165	wel	glossed_margin	
L2a_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R line 2	3	85	word	A20	W:85	gemelte	glossed_margin	open-top cursive 8 verified against 355_0019L (85.210) and 358_0064L (1684); distinct from long-descender 9 in 39/149
L2a_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R line 2	4	215	word	A20	W:215	Heer	glossed_margin	
L2b_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R line 5	1	64	word	A20	W:64	den	glossed_interlinear	
L2b_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R line 5	2	142	word	A20	W:142	selven	glossed_interlinear	
L2c_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R lines 7-8	1	149	word	A20	W:149	tot	glossed_margin	
L2c_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R lines 7-8	2	20	switch	A20	SW:20	<A20>	glossed_margin	
L2c_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R lines 7-8	3	35	letter	A20	A20:35	w	glossed_margin	
L2c_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R lines 7-8	4	13	letter	A20	A20:13	e	glossed_margin	
L2c_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R lines 7-8	5	27	letter	A20	A20:27	n	glossed_margin	
L2c_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R lines 7-8	6	21	switch	A21	SW:21	<A21>	glossed_margin	
L2c_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R lines 7-8	7	34	letter	A21	A21:34	e	glossed_margin	
L2c_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R lines 7-8	8	26	letter	A21	A21:26	n	glossed_margin	
L2d_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R line 10	1	103	word	A20	W:103	in	glossed_inline	
L2d_355_0101R	NL-HaNA_3.01.18_355_0101	355_0101R line 10	2	302	word	A20	W:302	Hollant	glossed_inline	
L2e_355_0102L	NL-HaNA_3.01.18_355_0102	355_0102L line 10	1	139	word	A20	OPEN	[139]	unglossed	unattested in glossed siblings; open (tentative [?sijne], after 138=sijn)
L2e_355_0102L	NL-HaNA_3.01.18_355_0102	355_0102L line 10	2	108	word	A20	OPEN	[108]	unglossed	unattested in glossed siblings; cursive open-8 ending (runner-up 100); open (tentative [?Majesteit], before 113=met)
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	1	62	word	A20	W:62	dat	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	2	64	word	A20	W:64	den	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	3	373	word	A20	W:373	Coninck	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	4	82	word	A20	W:82	geen	unglossed	open-top cursive 8 verified against '1684' on same page 358_0064L and 83/80 on 355_0028R/356_0022R; alphabetical slot 80<82<83
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	5	25	switch	A25	SW:25	<A25>	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	6	27	letter	A25	A25:27	g	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	7	37	letter	A25	A25:37	e	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	8	11	letter	A25	A25:11	w	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	9	20	switch	A20	SW:20	<A20>	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	10	13	letter	A20	A20:13	e	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	11	33	letter	A20	A20:33	t	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	12	23	switch	A23	SW:23	<A23>	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	13	31	letter	A23	A23:31	e	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	14	9	letter	A23	A23:9	n	unglossed	
L3_358_0064L	NL-HaNA_3.01.18_358_0064	358_0064L line 2	15	91	word	A23	W:91	heeft	unglossed	cross-document confirmation in unglossed 355_0072L ('die Heer heeft'); alphabetical slot 85<91<94
```

</details>
