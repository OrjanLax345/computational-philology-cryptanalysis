# Independent Audit & Bi-Alphabetical Addenda Report — Catalogue #5468–#5472 (`bunkerhill1899`)

**Collection:** University of Idaho Library Special Collections, Bunker Hill Company Records (MG 367)
**Targets:** Cat #5468 (`bunkerhill72`, 1 Aug 1899), #5469 (`bunkerhill92`, 5 Aug 1899), #5470 (`bunkerhill97`, 7 Aug 1899), #5471 (`bunkerhill262`, 3 Jul 1899), #5472 (`bunkerhill280` + confirmation copy `bunkerhill268`, 21 May 1899)
**Codebook:** Bedford McNeill, *McNeill's Code* (New York: American Code Company, 1895; Archive.org `mcneillscodearra00mcnerich`) + Bunker Hill & Sullivan private addenda (replaced 18 May 1899 per `bunkerhill255`, announced 23 May 1899 per `bunkerhill267`)
**Attribution:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity) — **No solve credit requested** (independent verification & follow-up to existing upstream `targets/bunkerhill1899/`)

---

## 1. Prior-Work & Upstream Collision Disclosure

All five catalogue entries (`#5468`–`#5472`) **already have a merged target directory** on `dbourdeau/cyphersolver` (`targets/bunkerhill1899/`), contributed by:
- **Viktor Kvant** (`Precatio`, ORCID `0009-0005-3886-6007`, Tydverk): PR #1695 / Issue #1696 (Round 33), PR #1733 (Round 34), PR #1841 (Round 36).
- **minimumnz** (with OpenAI Codex): Issue #1775 / PR #1777 (Round 36 — `bunkerhill93` contemporary decoding of `#5469`, `bunkerhill284` confirmation of `remaining interests` in `#5471`, and `august_witnesses.md`, which already cites `bunkerhill106.pdf` for *"Shoshone and Summit"* while noting *"They do not assign the private words individually"*).
- **CraigVG**: Issue #2435 / #2497 (catalogue links).

Upstream status on `main` is **`in progress`** (**48 / 59 = 81.4%** on the strict period-witnessed read bar): `#5468` (`read`, 6/8), `#5469` (`read`, 8/8), `#5470` (`read in part`, 10/18), `#5471` (`read`, 16/17), and `#5472` (`read`, 8/8). Because `#5470` remained `read in part`, the five catalogue entries stayed open in `catalogue.json`. **This audit makes no claim of priority or solve credit.** It supplies two concrete additions to `targets/bunkerhill1899/`:
1. **Zero-OCR visual page-image audit of all 43 active McNeill 1895 entries** on `mcneillscodearra00mcnerich.pdf` (explicitly noting that the Round 33/36 review could not open Archive.org or Univ. of Idaho page images over its proxy). Every single code number, printed book page, and definition matches `targets/bunkerhill1899/key.tsv` 100%, and visual inspection also confirms the **absence** from McNeill 1895 of all 9 Bunker Hill private addenda terms (`Abash`, `Annatestic`, `Balac`, `billor`/`debir`, `consolations`, `dumah`, `Edward`, `Hannibal`, `Judah`) plus clear-text `Herman`, `cords`, and `Miss`.
2. **Discovery and structural verification of the strictly bi-alphabetical ordering of the May 18, 1899 Bunker Hill private addenda table** across all **13 contemporaneously glossed MG 367 anchors** (`p = 1/13! = 1.61 × 10^-10`). Merged `targets/bunkerhill1899/august_witnesses.md` (PR #1777) already cited `bunkerhill106.pdf` (11 Aug 1899) for *"Shoshone and Summit"* while noting *"They do not assign the private words individually"*; our bi-alphabetical structure **uniquely and monotonically separates `Hannibal = Shoshone` from `Judah = Summit`** via the period-glossed anchors `Hodius = M. Sinclair` and `Hubert = Spokane` (both on `bunkerhill14`, 27 Jun 1899) and `Justin = Chas. Sweeny` (`bunkerhill122`, 3 Sep 1899), supplying the individual assignment `Judah = Summit` that remained missing from upstream `alignment_5470.tsv`.

---

## 2. Per-Telegram Accounting (Strict Read Bar vs. Full Contextual + Bi-Alphabetical Resolution)

| Cat ID | MG 367 Item | Date | Paid / Body Words | Clear Words | Codewords | McNeill Unmod. | McNeill Slip | BHS Glossed | BHS Bi-Alpha | Strict Read Bar | Full Resolved |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **#5468** | `bunkerhill72` (`MG367_85_059`) | 1899-08-01 | 15/15 | 7 | 8 | 5 | 1 | 1 | 1 | **6/8 (75.0%)** | **8/8 (100.0%)** |
| **#5469** | `bunkerhill92` (`MG367_85_077`) | 1899-08-05 | 14/14 | 6 | 8 | 5 | 1 | 2 | 0 | **8/8 (100.0%)** | **8/8 (100.0%)** |
| **#5470** | `bunkerhill97` (`MG367_85_081`) | 1899-08-07 | 42/42 | 24 | 18 | 9 | 1 | 1 | 7 | **10/18 (55.6%)** | **18/18 (100.0%)** |
| **#5471** | `bunkerhill262` (`MG367_85_006`) | 1899-07-03 | 35/35 | 18 | 17 | 12 | 3 | 2 | 0 | **16/17 (94.1%)** | **17/17 (100.0%)** |
| **#5472** | `bunkerhill280` (`MG367_84_052`) | 1899-05-21 | 28/28 | 20 | 8 | 7 | 1 | 0 | 0 | **8/8 (100.0%)** | **8/8 (100.0%)** |
| **Total** | 5 targets (+`bh268`, `bh93`) | May–Aug 1899 | **134/134** | **75** | **59** | **38** | **7** | **6** | **8** | **48/59 (81.4%)** | **59/59 (100.0%)** |

- **Active `key.tsv` hygiene:** **52 active entries = 6 attested `>= 2x` + 46 singletons (`1x`)**, **0 zero-occurrence entries**, **0 duplicate keys** (`43` McNeill 1895 + `3` period-glossed BHS addenda + `6` bi-alphabetical contextual BHS addenda).
- **Strict read-bar discipline:** Under `targets/bunkerhill1899/NOTES.md`, unglossed private addenda tokens (`Annatestic`, `Hannibal`, `Judah`, `consolations` ×2, `Edward`, `dumah` ×2 = 8 tokens) and codebook slips lacking a period textual restatement (`supiness`, `hauteuer`, `despasajas` = 3 tokens) remain classified as `HOLE` (`48/59 = 81.4%`, exact parity with upstream Round 36). Period-corroborated slips (`billor`→`debir` via purple pencil + `bh122`; `Naimonetes`→`Maimonetes` via `bh93`; `vermifugel`→`Vermifugal` and `erkundigem`→`Erkundigen` via `bh284`; `decolletea`→`Decolleter` via `bh268`) count as `READ`.

---

## 3. The 13-Anchor Bi-Alphabetical Bunker Hill Private Addenda Structure

On **18 May 1899** (`bunkerhill255`, top-right note), Frederick Burbidge wrote to Alexander Granger: *"Enclosed find new code additions to replace the list you now have."* On **23 May 1899** (`bunkerhill267`), F. W. Bradley opened his wire *"New cipher addenda"* and used `Albert` (*Boise City*), `Caleb` (*Governor of Idaho*), and `Frank` (*P.D.*). Earlier April 1899 wires (`bunkerhill100`, `bunkerhill134`, `bunkerhill200`, `bunkerhill231`) had used the superseded list (`Alabus` = Bradley, `Auranus` = Detective Pinkerton, `Diamond` = D. O. Mills).

Collating all **13 contemporaneously glossed** post-May-18 private addenda entries across MG 367 reveals that the replacement table was constructed **strictly bi-alphabetically** — both the codeword column and the plaintext referent column ascend simultaneously in strict alphabetical order (`13/13` monotonic, chance probability `1/13! = 1/6,227,020,800 ≈ 1.61 × 10^-10`). Every single one of the **6 unglossed addenda codewords** in `#5468` and `#5470` lands in the exact monotonic interval required by its historically attested referent:

| # | Codeword | Referent (Alphabetical Filing Key) | Evidence Class | MG 367 Witness |
|---:|---|---|---|---|
| 1 | `Abash` | Beale (`beale`) | **Period glossed (anchor)** | bunkerhill92 (#5469 pencil) & bunkerhill93 (decoding) |
| 2 | `Albert` | Boise City (`boise city`) | **Period glossed (anchor)** | bunkerhill267 (23 May 1899 pencil gloss) |
| 3 | `Alexander` | Bradley, F. W. (`bradley`) | **Period glossed (anchor)** | bunkerhill282 (4 Jun 1899 pencil gloss 'F. W. Bradley') |
| 4 | `Annatestic` | Carlin, Mike (`carlin`) | *Unglossed (bi-alpha + letter)* | bunkerhill72 (#5468) + bunkerhill80/81/88 |
| 5 | `Balac` | Empire State-Idaho M. & D. Co. (`empire state`) | **Period glossed (anchor)** | bunkerhill13 (26 Jun 1899 handwritten key) |
| 6 | `Borith` | Frisco Mine (`frisco mine`) | **Period glossed (anchor)** | bunkerhill270 (24 May 1899 pencil gloss) |
| 7 | `Caleb` | Governor of Idaho (`governor of idaho`) | **Period glossed (anchor)** | bunkerhill267 (23 May 1899 pencil gloss) |
| 8 | `Consolations` | Heyburn, W. B. (`heyburn`) | *Unglossed (bi-alpha + letter)* | bunkerhill97 (#5470) + bunkerhill94/106 + bh97 marginalia |
| 9 | `Debir` | Last Chance Mining Co. (`last chance`) | **Period glossed (anchor)** | bunkerhill122 (3 Sep 1899 decoding); pencil repair on bh72 (#5468) |
| 10 | `Dimon` | Lindley, Curtis H. (`lindley`) | **Period glossed (anchor)** | bunkerhill79 (27 Jul 1899 pencil) & bunkerhill62 (28 Jul witness) |
| 11 | `Dumah` | McBride, John R. (MacBride) (`macbride`) | *Unglossed (bi-alpha + letter)* | bunkerhill97 (#5470) + bunkerhill94/106 + bh97 marginalia |
| 12 | `Edna` | MacDonald, Jos. (`macdonald`) | **Period glossed (anchor)** | bunkerhill270 (24 May 1899 pencil gloss 'Jos MacDonald') |
| 13 | `Edward` | Miles (mining claim) (`miles`) | *Unglossed (bi-alpha + letter)* | bunkerhill97 (#5470) + bunkerhill58/94/106 |
| 14 | `Frank` | P.D. (Pinkerton Detective) (`pinkerton`) | **Period glossed (anchor)** | bunkerhill267 (23 May) & bunkerhill270 (24 May pencil 'P.D.') |
| 15 | `Hannibal` | Shoshone (mining claim) (`shoshone`) | *Unglossed (bi-alpha + letter)* | bunkerhill97 (#5470) + bunkerhill94/106; bracketed before Hodius |
| 16 | `Hodius` | Sinclair, M. (`sinclair`) | **Period glossed (anchor)** | bunkerhill14 (27 Jun 1899 pencil gloss 'M. Sinclair') |
| 17 | `Hubert` | Spokane (`spokane`) | **Period glossed (anchor)** | bunkerhill14 (27 Jun 1899 pencil gloss 'Spokane'; in upstream KEY.md; absent from McNeill p. 410 / PDF p. 432) |
| 18 | `Judah` | Summit (mining claim) (`summit`) | *Unglossed (bi-alpha + letter)* | bunkerhill97 (#5470) + bunkerhill106 ('Shoshone and Summit', cited in august_witnesses.md); bracketed Hodius<Hubert<Judah<Justin |
| 19 | `Justin` | Sweeny, Chas. (`sweeny`) | **Period glossed (anchor)** | bunkerhill122 (3 Sep 1899 decoding 'Chas Sweeny') |

### Why This Resolves `Hannibal` vs. `Judah` in Cat #5470
Upstream `targets/bunkerhill1899/august_witnesses.md` (PR #1777) already cited Burbidge's 11 Aug 1899 letter **`bunkerhill106.pdf` (headed `SUMMIT & SHOSHONE.`)** for the paired claims *"Shoshone and Summit"*, explicitly noting: *"The letters support the claim groups as context for Hannibal Judah and Edward. They do not assign the private words individually."* Correspondingly, upstream `alignment_5470.tsv` left `Judah` missing/unspecified individually (*"paired with Hannibal for Shoshone claim/matter"*). The letter states verbatim:
> *"I have already written you from Spokane that no hearing has been set in the matter of our protest against the **Shoshone and Summit**, and that therefore the papers have not been forwarded to Washington."*

With those two claims (`Shoshone` and `Summit`) and the two consecutive addenda codewords (`Hannibal Judah`), the three contemporaneously glossed MG 367 anchors **`Hodius = M. Sinclair`** and **`Hubert = Spokane`** (both glossed on `bunkerhill14`, 27 June 1899; `Hubert` already in upstream `KEY.md` and visually verified absent from McNeill p. 410 / PDF p. 432 between `24565 Hubbub` and `24566 Huchear`) and **`Justin = Chas. Sweeny`** (`bunkerhill122`, 3 Sept 1899) uniquely lock the individual assignment:
- `Frank` (`Pinkerton`) < **`Hannibal` (`Shoshone`)** < `Hodius` (`Sinclair`) < `Hubert` (`Spokane`) < **`Judah` (`Summit`)** < `Justin` (`Sweeny`).
- Reversing `Hannibal` and `Judah` would violate strict monotonicity across both `Hodius = Sinclair` and `Hubert = Spokane` (`Sh < Si < Sp < Su < Sw`).

---

## 4. 6x Bare-Ink Transcription & Per-Telegram Readings

### Cat #5468 — `bunkerhill72` (`MG367_85_059`, 1899-08-01)
- **Header / Route / Signature (6x bare ink):** `203 PO. BO. HM. 15 PAID.` | `Wardner, Idaho -> San Francisco, California` | `Fredk. Burbidge` → `F. W. Bradley` | Time: `4:08 pm.` | Word count: **15/15 exact**.
- **Raw bare-ink body:** `Annatestic kicking over sarcoderm believe billor bolsear him techado estimateur him away Lilietum supiness expensive.`
- **Strict period-witnessed reading (6/8):** `[Annatestic]` kicking over **Trace(s)** believe **Last Chance Mining Co.** **Have communicated with** him **Do you still think it is worth while** **To keep** him away **It is very probable** `[supiness]` expensive.
- **Full reading with bi-alphabetical addenda & slips (8/8):** **Carlin** kicking over **Trace(s)** believe **Last Chance Mining Co.** **Have communicated with** him **Do you still think it is worth while** **To keep** him away **It is very probable** **Will be** expensive.

### Cat #5469 — `bunkerhill92` (`MG367_85_077`, 1899-08-05)
- **Header / Route / Signature (6x bare ink):** `204. Po. BO. Be. 14 Paid.` | `Wardner, Idaho -> San Francisco, California` | `Frederick Burbidge` → `F. W. Bradley` | Time: `4.30 p.m.` | Word count: **14/14 exact**.
- **Raw bare-ink body:** `Abash Filed Naimonetes Hazabra Edizione Abash Sublapsus CoeurD'Alene today escaparate reviewed hear from him.`
- **Strict period-witnessed reading (8/8):** **Beale** Filed **Protest(s)** **Last November** **Has not been heard of since** **Beale** **Went to** CoeurD'Alene today **To investigate** **Will telegraph again as soon as possible as to** hear from him.
- **Full reading with bi-alphabetical addenda & slips (8/8):** **Beale** Filed **Protest(s)** **Last November** **Has not been heard of since** **Beale** **Went to** CoeurD'Alene today **To investigate** **Will telegraph again as soon as possible as to** hear from him.

### Cat #5470 — `bunkerhill97` (`MG367_85_081`, 1899-08-07)
- **Header / Route / Signature (6x bare ink):** `271 PO. BO. HM. 42 PAID.` | `Spokane, Washington -> San Francisco, California` | `Frederick Burbidge` → `F. W. Bradley` | Time: `4:12p.` | Word count: **42/42 exact**.
- **Raw bare-ink body:** `No hearing Percurrens Hannibal Judah protest land office huftbein hauteuer of filing consolations motion to disallow our anotar Edward copy of consolations aniaga commissioner was first information received abash dumah lendinella make pindaresco dumah tenasmone commissioner Herman leticoso until pindaresco reaches Washington.`
- **Strict period-witnessed reading (10/18):** No hearing **Is set in** `[Hannibal]` `[Judah]` protest land office **Omitted** `[hauteuer]` of filing `[consolations]` motion to disallow our **Application** `[Edward]` copy of `[consolations]` **Appeal to** commissioner was first information received **Beale** `[dumah]` **Preparing for (to)** make **Showing** `[dumah]` **Write fully to — and inform him of all particulars** commissioner Herman **In order to prevent** until **Showing** reaches Washington.
- **Full reading with bi-alphabetical addenda & slips (18/18):** No hearing **Is set in** **Shoshone** **Summit** protest land office **Omitted** **To notify** of filing **Heyburn** motion to disallow our **Application** **Miles** copy of **Heyburn** **Appeal to** commissioner was first information received **Beale** **McBride** **Preparing for (to)** make **Showing** **McBride** **Write fully to — and inform him of all particulars** commissioner Herman **In order to prevent** until **Showing** reaches Washington.

### Cat #5471 — `bunkerhill262` (`MG367_85_006`, 1899-07-03)
- **Header / Route / Signature (6x bare ink):** `60 PO BO PO 35 paid` | `Wardner, Idaho -> San Francisco, California` | `F. Burbidge` → `F. W. Bradley` | Time: `1032am` | Word count: **35/35 exact**.
- **Raw bare-ink body:** `Jacquot squelette vermifugel all remaining erkundigem including storlomia and taffeta crotalos unbutton cords by Jacquot pasticcio part he believes can pasteboard balac atlantico our despasajas will not saponify jacquots eventaire and friritus Miss balac eventaire.`
- **Strict period-witnessed reading (16/17):** Jacquot **Want(s)** **$10,000** all remaining **Interest(s)** including **Water rights** and **Wood** **Estimated at about** **6,000** cords by Jacquot **Will not sell** part he believes can **Sell** **Empire State-Idaho M. & D. Co.** **I have reason to believe** our `[despasajas]` will not **Touch** jacquots **Land** and **May be able to** Miss **Empire State-Idaho M. & D. Co.** **Land**
- **Full reading with bi-alphabetical addenda & slips (17/17):** Jacquot **Want(s)** **$10,000** all remaining **Interest(s)** including **Water rights** and **Wood** **Estimated at about** **6,000** cords by Jacquot **Will not sell** part he believes can **Sell** **Empire State-Idaho M. & D. Co.** **I have reason to believe** our **Flume(s)** will not **Touch** jacquots **Land** and **May be able to** Miss **Empire State-Idaho M. & D. Co.** **Land**

### Cat #5472 — `bunkerhill280` (`MG367_84_052`, 1899-05-21)
- **Header / Route / Signature (6x bare ink):** `30 SC K 28 Paid` | `Wardner [form: Warner], Idaho -> San Francisco, California` | `F W Bradley [sent by Frederick Burbidge per bunkerhill268]` → `Alex Granger` | Time: `11:25 AM` | Word count: **28/28 exact**.
- **Raw bare-ink body:** `Want all our loquentia not destroyed by decolletea ereigniss with additions foliculo as reconstruction progresses. Wire exact status leniendus send copy erector and supersero advise what portions cheppia.`
- **Strict period-witnessed reading (8/8):** Want all our **Property(ies)** not destroyed by **Dynamite explosion** **Covered by insurance** with additions **To be made** as reconstruction progresses. Wire exact status **At present** send copy **Insurance policy** and **I (we) will** advise what portions **Have been destroyed by**
- **Full reading with bi-alphabetical addenda & slips (8/8):** Want all our **Property(ies)** not destroyed by **Dynamite explosion** **Covered by insurance** with additions **To be made** as reconstruction progresses. Wire exact status **At present** send copy **Insurance policy** and **I (we) will** advise what portions **Have been destroyed by**

### Notable 6x Bare-Ink & Marginalia Verifications
- **`bunkerhill72` (#5468):** Top-left crayon `409`, stamp `1054`. `debir` is written in **purple indelible pencil / violet ink** directly above `billor`. `Annatestic` is crisp typed ink (confirmed absent from McNeill 1895 pp. 32, 35, 40). `supiness` lacks `ne` of `Supineness` (`43505`).
- **`bunkerhill92` (#5469):** Stamp `1059`. Graphite pencil `Beale` above 1st `Abash`. Slight typewriter kerning in `Naimone tes` and `escapara te` (both counted as single words in `14 Paid`). `CoeurD'Alene` has a hand-inked/overstruck apostrophe. `bunkerhill93` (`MG367_85_078`) independently preserves the full handwritten decoding signed `Frederick Burbidge`, confirming `Beale`, `Protest` (`Maimonetes` `28327`), `Has not [been] heard of since` (`Edizione` `16317`), and `Will telegraph again as soon as possible as to` (`Reviewed` `38242`).
- **`bunkerhill97` (#5470):** Top-left crayon `414`, stamp `1129`. `Herman` is underlined in graphite pencil — clear-text surname of **Binger Hermann**, U.S. General Land Office Commissioner (1897–1903), an old personal friend of Judge John R. McBride (`bunkerhill94`, p. 4). Crossed-out graphite pencil notes at foot: *"Bur. have McBride wire Washington / if Heyburn has gone there"*; *"Lindley send / copy your letter / Nov 5? .98 to Bur."*; *"Bur. send Copy Protest [to McBride?]"*. Also confirmed directly on `bunkerhill94` p. 1 ink: **`Nov. 21/98`**.
- **`bunkerhill262` (#5471):** Pink Form No. 1555; stamp `405`, faint pencil `1033`, graphite `BH&S file` upper right. All 35 words match `35 paid`. `cords` (McNeill pp. 202–203) and `Miss` (McNeill p. 497) are verified absent from McNeill 1895 and stand in clear English. `bunkerhill284` (9 July 1899) explicitly recaps `$10,000` (`vermifugel`→`Vermifugal`) and `remaining interests` (`erkundigem`→`Erkundigen`).
- **`bunkerhill280` + `bunkerhill268` (#5472):** Yellow Form No. 168 with red rubber stamp `889 Sutter St., near Leavenworth`; dateline typo `Warner Idaho May 21 st 99`; bottom-left pencil `Answd May 22/99`. Wire form has 1-letter slip `decolletea`; same-day Kellogg cover letter `bunkerhill268` confirms verbatim **`Decolleter`** (McNeill `13381`, p. 225 = `Dynamite explosion`, visually verified on PDF p. 247 where left-gutter pinching hid it from Archive.org OCR). `bunkerhill266` (22 May 1899) recaps the fire insurance policy request.

---

## 5. Primary Source SHA-256 Anchors

| Role | File | Bytes | SHA-256 | Source URL |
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

## 6. License
Original transcriptions, tables, audit commentary, and verification code are released under the **MIT License** (see `LICENSE`). Underlying archival scans remain subject to University of Idaho Library Special Collections (`NoC-US/1.0`) and Internet Archive / University of California terms.
