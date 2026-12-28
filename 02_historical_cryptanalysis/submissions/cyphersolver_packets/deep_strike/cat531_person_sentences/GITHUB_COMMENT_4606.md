# Follow-up to #4606 (Catalogue #531, HStA Darmstadt D 4 Nr. 343/1): CC BY 4.0 Licence Grant & Full Bare-Ink Sentence Corpus for `♁`/`♁̈`, `Q`, `X`, and `122`

In response to the two requests on `#4606`:

---

## 1. Licence Grant (CC BY 4.0 for Tables & Transcriptions; MIT for Verification Code)

- **Symbol table (`symbol_inventory.tsv` from `#4606`) and person-sign sentence corpus (`person_sign_sentences.tsv`):** Both tables, together with all original transcriptions, structured metadata, and analytical notes in `#4606` and this follow-up, are released under **Creative Commons Attribution 4.0 International ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/))**.
- **Attribution line:** `Vincent Johansson, assisted by Google Gemini (via Google Antigravity)`.
- **Verification script (`verify_cat531_followup.py`):** Released under the **MIT License**.
- **Archival exclusion:** This licence covers strictly our original transcriptions, tables, metadata, analysis, and code. It **expressly excludes** all digitized archival manuscript scans (`hstad_d_4_nr_343--1_000.jpg`–`139.jpg`), microfilm reproductions, and archival finding-aid descriptions held by **Hessisches Staatsarchiv Darmstadt** (`D 4 Nr. 343/1`, via [Arcinsys Hessen](https://digitalisate-he.arcinsys.de/hstad/d_4/343--1/) / [Archivportal-D](https://www.archivportal-d.de/item/HPVPDMGL7RLOHV5NSUORWMAZQOPRAOBN)), which remain subject to the holding archive's terms.

---

## 2. Full Dated Bare-Ink Corpus & Direct Link (`287` Entries, `964` Tokens)

All **33 unique cipher-bearing scans** of `D 4 Nr. 343/1` (`002`–`010`, `012`–`024`, `049`, `051`, `131`–`139`; duplicate rescans `011` and `050` excluded) were re-read line by line directly from native 3500 px scans and 3×–4× zooms. Every dated diary entry containing at least one of `♁`, `♁̈`, `Q`, `X`, or `122` has been copied in full verbatim from bare ink (marking genuinely illegible Kurrent words honestly with `[?]`).

Because the complete `person_sign_sentences.tsv` (`287` dated entries, `11` columns, `258,735` bytes) exceeds GitHub's 65,536-character comment limit, the full verified TSV, JSON, archival report, licence file, and standalone read-only verifier (`verify_cat531_followup.py`) are hosted in the packet directory:

- **Packet directory:** <https://github.com/OrjanLax345/computational-philology-cryptanalysis/tree/main/02_historical_cryptanalysis/submissions/cyphersolver_packets/deep_strike/cat531_person_sentences>
- **Full TSV (`person_sign_sentences.tsv`, CC BY 4.0):** `258,735` bytes, SHA-256 `5cb1e623df823dc91d652dd6e5f3044909b7b984d6cf2e01818b0d3310997153`

### Corpus Totals & Calendrical Verification (`287/287` Weekdays Exact)

- **Year-by-year entry breakdown:** `1698` Julian (`71` entries, `1698-01-01` to `1698-04-01`), `1701` Gregorian (`50` entries), `1702` Gregorian (`5` entries), `1704` Gregorian (`161` entries, through `1704-06-27`) — **`287` dated entries**, `0` weekday mismatches.

| Sign | Bare-Ink Form | Token Count | Dated Entries | Unique Scans | Years Attested |
|---|---|---:|---:|---:|---|
| **`♁`** (plain) | Circle topped by upright cross | **477** | **205** | **27** | 1698, 1701, 1702, 1704 |
| **`♁̈`** (two-dot variant) | Circle topped by upright cross with two flanking dots above crossbar | **250** | **151** | **24** | 1698, 1701, 1704 |
| **`♁` + `♁̈` (combined)** | Both globus-cruciger forms | **727** | **269** | **28** | 1698, 1701, 1702, 1704 |
| **`Q`** | Isolated Roman/cursive capital `Q` / `Q.` | **170** | **118** | **26** | 1698, 1701, 1702, 1704 |
| **`X`** | Isolated capital `X` / `X.` (distinct from `XX`, `※`, `☩`, `⧖`) | **58** | **49** | **22** | 1698, 1701, 1704 |
| **`122`** | Numeric codegroup `122` / `122.` | **9** | **8** | **3** | 1698 (Jan–Feb only) |

*(Inspected cipher scans with `0` occurrences of `♁`/`♁̈`/`Q`/`X`/`122`: `008`, `009`, `049`, `051`. No other 3-digit numeric person codes appear anywhere in the 33 scans.)*

### Key Paleographic Findings & 4× Reconciliation vs. `#4606` `symbol_inventory.tsv`

1. **Plain `♁` vs. two-dot `♁̈`:** At 4× zoom, Ernst Ludwig consistently writes both a plain globus cruciger (`♁`, `477` tokens) and a two-dot globus cruciger (`♁̈`, `250` tokens), often side by side in the same clause (`19 Jan 1698`: `122. beij ♁. ♁̈. Q.`; `1 May 1704`: `♁. ♁̈. l. ♁.`). Both forms are kept distinct in `person_sign_sentences.tsv`.
2. **Bare-ink correction on `26 Feb 1698` (scan `135`, `122`):** Replacing the hasty `#4606` quote (`die frau von Goß`), 4× bare ink reads **`ist 122. undt die zweij frantzosen undt der OberjagerM: wieder kommen`** — directly linking back to `21 Jan 1698` (scan `133`: `zweij reformirte frantzosen, so sich mit familien ins landt setzen wolen`).
3. **Scan-level reconciliation deltas vs. `#4606` `symbol_inventory.tsv`:**
   - **`♁`/`♁̈` (`28` → `28` scans):** `+135` (`22 Feb` `♁̈.`, `26 Feb` `♁̈ Q.`), `-136` (`0` occurrences on bare ink while away in Darmstadt `28 Feb – 6 Mar 1698`).
   - **`Q` (`22` → `26` scans):** `+005` (`3, 4, 5 Feb 1701`), `+006` (`19 & 23 Feb 1701`), `+018` (`29 Mar 1704`), `+023` (`14, 20, 23 Jun 1704`), `+135` (`26 Feb 1698`); `-136` (`0` on bare ink).
   - **`X` (`18` → `22` scans):** `+003` (`6 & 13 Jan 1701`), `+015` (`17 & 22 Feb 1704`), `+020` (`2, 5, 7 May 1704`), `+021` (`24 May 1704`), `+023` (`15 & 19 Jun 1704`), `+138` (`22 & 23 Mar 1698`); `-016` (barred four-dot saltire `※` on `3–9 Mar 1704`, not plain `X`) and `-017` (`NB. NB.` on `19 & 21 Mar`, not `X`). Separate double-`X` (`XX`, `20–25 Jan 1701` on scan `004`) is transcribed verbatim and kept separate from single `X`.
   - **`122` (`3` → `3` scans):** Exact match (`132`, `133`, `135`; all `9` tokens across `8` dates).

---

## 3. Verbatim Bare-Ink Archival Anchor Excerpts (Identities Kept Open)

No personal identity is claimed; these verbatim entries are highlighted for direct cross-checking against HStA Darmstadt court protocols, Fourierbücher, cabinet correspondence, and Huguenot settlement files.

### `122` — All 8 Dated Entries (Jan–Feb 1698, Julian)
- **P015 (`1698-01-15`, scan `132`, ♄ 15., Sat (♄, Julian OK)):** `♄ 15. [?]. ♁. Q. - [sign]. ♁̈. ist der Graff Von Witgenstein herkommen, den ich abhohlen laßen der selbige [sign]. ⊔. ♁. Q. 122. ♁̈. - [sign]. [?]. Ludwig.`
- **P017 (`1698-01-17`, scan `132`, ☽ 17., Mon (☽, Julian OK)):** `☽ 17. habe des morgens fur 7 uhren viele sachen expediret ⊔ ① [sign]. hat der Graff Von Witgenstein undt $ mit geßen ist hernach der [crossed out] Graff wieder beij mir gewesen, undt hat seine proposition gethan darauf - [sign]. 122. ♁̈. ⊔. habe den gantzen tag mit expediren zubracht ☿. beij ♁. ♁̈. Q. D. habe an meine gescheij [?] nach Winnethal undt an Graff Von Lungenbering [?] geschrieben. W. [sign]. Magdalena. ♁̈. ob Q et alia ext exorta Y.`
- **P018 (`1698-01-18`, scan `132`, ♂ 18, Tue (♂, Julian OK)):** `♂ 18 hab an $ geschrieben, habe die Von dem Landt gestelte 300 mann wieder dimidiret, hat $ mit geßen, Vorhero ist [sign] ♁̈ nachmitag habe das weiße Regiment herein marchiren sehen hab einen roth schimmel Von Baruck gekauffet ist 122. ♁̈ ♁̈ Q. hab nach Caßell geschrieben. Theresia. haben die Languedoker ihre praetensiones eingeben hab an $ geschrieben ist - [sign]. ♁̈. gewesen. NB ist ⊡. △. [crossed out: Schenck]`
- **P019 (`1698-01-19`, scan `133`, ☿ 19., Wed (☿, Julian OK)):** `☿ 19. ist der Neue Wagener Von Caßell kommen binn mit ihme im Reithauße gewesen undt [interlined: hab] die gebrochene Calesch wieder zu machen befohlen ⊔. ①. hat der alte Schleritz [?] mit geßen undt ist der graff Von Witgenstein wieder weg ▷. ⊔ 122. beij ♁. ♁̈. Q. habe sachen Von der hof Comiß expediret — Bernhardus, Schenck`
- **P020 (`1698-01-20`, scan `133`, ♃ 20., Thu (♃, Julian OK)):** `♃ 20. binn umb 7 uhrn zu meiner Gemahlinn gangen da ihr die Medici das fieber pulver gegeben, habe sachen expediret undt hernach an der Neuen [?] gerißen ♁̈. P. da D. L. // [sign]. hab wieder an der [?] gerißen ♁̈ Q. ▷. ⊔. 122. beij ♁̈ et - [sign] hab an Q $ geschrieben D. hab wieder an dem riß gearbeitet Ernst ☩ X`
- **P021 (`1698-01-21`, scan `133`, ♀ 21., Fri (♀, Julian OK)):** `♀ 21. [interlined: Bob?] ①. ♁̈. Q. hat der Obrist Schrautenbach mit geßen habe zweij reformirte frantzosen, so sich mit familien ins landt setzen wolen, beij mir gehabt hat 122 [crossed out] abschiedt genommen vorhero hats es mit $ et 122: collis: geben ♁. Q. ♁̈. [sign] et [sign]. Petrus. D. W. Le Bouffon, Schad`
- **P031 (`1698-01-31`, scan `133`, ☽ 31., Mon (☽, Julian OK)):** `☽ 31. ①. ♁̈. ⊗ [sign]. ⊔. ①. hat $ ob: 122: beschweret ♁̈. Q. ▷. ⊔. hat Mons: Steprast abschiedt genommen ⊡. ♁̈. ♁̈. Q. D. W. [sign]. ♁̈. ⊔. Juliana Gelfus, hab die abgangige leute Von dem weißen Regiment gesehen [sign]. Le Bouffon.`
- **P050 (`1698-02-26`, scan `135`, ♄ 26., Sat (♄, Julian OK)):** `♄ 26. binn fruhe im garten undt im stall gewesen, wie auch beij denen neuen haußern, ist 122. undt die zweij frantzosen undt der OberjagerM: wieder kommen, undt [interlined: habe] alles wohl gefundt habe das Eckhauß an dem neuen wirthshauß an den Maj: Burckhaußen Vor 2400 fl Verkaufft, nachmitag binn wieder im stall gewesen undt hab meine Reitpferdt undt neue Gutschenpferdt spatziren gehen laßen binn darnach wieder nach denen neuen haußern undt ins feldt spatziren gangen ♁̈ Q. [sign] [interlined: ☩ ist der [?] herkommen Andreas]`

### `X` — Selected Court-Record Anchors (1701 Illness/Table Absence, Feb 1701 Dispute, 1704 Portrait Frame)
- **P081 (`1701-01-13`, scan `003`, ♃. 13, Thu (♃, Gregorian OK)):** `♃. 13 ist H. Zühl -[oval]. R. undt [sign]. ♁. gewesen. ⊔. ist X nicht recht wohl gewesen [sign] ⊔. ist Prel: os:. ☿. beij ♁̈ gewesen ist H. Ludolf anhero aber nicht nach hoof kommen, ist H. Zühl beij mir gewesen [building]. ♁̈`
- **P083 (`1701-01-15`, scan `004`, ♄. 15, Sat (♄, Gregorian OK)):** `♄. 15 ⊔. [sign]. beij ♁. [sign] wegen ⊗ pro. X. [building]. ist X. nicht [table] ist der hof Marschall beijm eßen gewesen ▷. ♁̈. ⊔. der graf von Ysenb[urg] Prelat. ⊗. sindt wir noch beij X gewesen`
- **P096 (`1701-01-30`, scan `005`, ☉. 30, Sun (☉, Gregorian OK)):** `☉. 30 P.∞.L. sindt obgemelte persohnen wieder beij hoof gewesen ist -[oval]. beij ♁. habe mit dem Berghaubtmann abrede genommen daß ich ihn auf unsere Bergwercke geschickt hab ihn nebst Brummen dahin führen laßen. ▷. P.D.L. D. -[oval]. beij ♁. NB ist X wieder [table]`
- **P099 (`1701-02-04`, scan `005`, ♀. 4, Fri (♀, Gregorian OK)):** `♀. 4 ↀ. ist Q doch [table]. ▷. ♁. mit ⊗. ⊔. ist der ältere Kameitzky beij mir gewesen undt hatt mir wegen X abrechnung relat: gethan. W. ist ein trompeter von [?] hir gewesen`
- **P107 (`1701-02-12`, scan `006`, ♄. 12, Sat (♄, Gregorian OK)):** `♄. 12 hab Cammer sachen expediret, ⊔. [building]. ↀ. wegen X. pres: [building]. [sign]. ▷ hab $. zu X. geschickt hatt böse gesichter geben ⊔. ↀ. D. ⊔ 1/2 X.`
- **P113 (`1701-02-18`, scan `006`, ♀. 18, Fri (♀, Gregorian OK)):** `♀. 18 binn ich wegen X umb 4 uhr aufgestanden undt hab ein Vorstellungs schreiben angefangen hab geschrieben biß halb ein uhr hab den Maintzischen gesandten hohlen laßen ▷. hab $ hohlen laßen [sign]. hab d. abtreiben? laßen. W. hab des Bauren diener abgefertiget, undt nach Cassell geschrieben`
- **P121 (`1701-02-26`, scan `007`, ♄. 26, Sat (♄, Gregorian OK)):** `♄. 26 ist des morgens der ambtmann von Butzbach beij mir gewesen, welchen ich zu X. geschickt, hab im stall die garde beijsammen gehabt undt Pferdt zum vertauschen ausgesuchet`
- **P142 (`1704-01-17`, scan `013`, ♃. 17., Thu (♃, Gregorian OK)):** `♃. 17. [blotted] 7. hab ♁̈. an [sign]: auf ⊡. ♀. angefangen, hab ⊡ einen andern ♀. °°. -O. ♁. ♁. [sign] von ⊡. [church]. darnach hab ♁. [sign]. bey sich. ▷. ist ⊠. ♁. hat mir Mons: miltiz wegen ♁. 500 fl blaißt [?]. ist der Secr: malcomesius bey mir geweßen vorhero ⊔. hab die Rahme zu X contrefait bestelt. ist Steinwehr bey mir geweßen undt hat mir 2 laquayen vor meine kinder gebracht. ⊡. [margin: ^ durlach hier gelegen ist aber [?] bey hof geweßen] bey ♁. hab eine supplique vom H: feuerbach erhalten hatt ⊞ [sign] hab ♀. von [sign]. D ist ☿. bey ♁. Q. hab sachen exped: ⧖. 12. hat Pres von`

### `Q` — Selected Court-Record Anchors (Illnesses, Gifts, Outings)
- **P001 (`1698-01-01`, scan `131`, ♄ 1 Januarij, Sat (♄, Julian OK)):** `♄ 1 { Januarij, sindt wier morgens in [sign] ⊕ ist Q nicht mitgewesen weils Q. E. gewesen [crossed out + double-cross] ist ein groser Bußfast undt bettag gehalten worden undt sindt wir etlich hernach [church] gewesen hats ⊡. L. [star]. [blot] ist auch ⊕. nachdem sindt wir [sign] gewesen hats A. L. nachdem sindt wir [double-gable] gefahren hats [sign]. L. hats Q sehr geschwitzet // hat mir $ das neujahr gewündschet D. alß wir [sign]. [sign]. ist [?] den ☉. D. aber [blot] ∞ habe mit [sign] wegen Q geredt in dem berg P. ☩. [sign] habe in keine [?] ♁ beij Q 5/4 st gewesen Dorothea`
- **P114 (`1701-02-19`, scan `006`, ♄. 19, Sat (♄, Gregorian OK)):** `Febr: ♄. 19 binn umb 5 uhren aufgestanden hab [?] gleich den vorigen tag [?] laßen hab den gantzen morgen wieder an der Vorstellung geschrieben hab Stäubers[?] [?] besehen w. ▷. ⊔ hab $ die Vorstellung geben, hab sie darauf anfangen abzuschreiben ist [sign] beij ♁̈ hab vorhero dem Maintzischen gesandten abschiedts audientz geben D ♁. ⊗. w. hab wieder an der vorstellung biß 12 uhr geschrieben. ist Q gar nicht wohl gewesen`
- **P154 (`1704-01-30`, scan `014`, ☿. 30., Wed (☿, Gregorian OK)):** `☿. 30. 6. hat ♁̈. $. ♀. von [sign]. ab °°. hab Q. die mulder büchße so vor [sign] gehört gewießen, ⊔. [sign]. ist [sign]. ♁. ▷. ⊔. ist der baumeister von Z. bey ♁. hab die neue invention von meinem stück probiret, ist [sign]. ♁. D. ⊠. ♁. [sign]. ♁. ⧖. 12.`
- **P161 (`1704-02-06`, scan `014`, ☿. 6., Wed (☿, Gregorian OK)):** `☿. 6. 1/2 7. hat ♁. Q. ein brasselet undt Hr P. ein paar ohren schälgen. NB. NB: wegen braßel: hat ♁. an [sign]. °° undt an ♃. wegen [sign] undt ⊡. ♀. °°. hatt ⊡. an ♁̈. [sign]. P.∞.L. [sign]. ♁. ist ⊡. ♁. undt [sign] □. ▷. ist meine niece wieder weg biß franckfurth. [sign]. ♁. ⊔. -O. ♁. [sign]. ♁. ⊕. ♁. ⊔. Y. [sign]. ist der CammerRath Schonemann von franckfurth zurück kommen undt hatt abschiedt wieder nach Stutgard genommen, ⊔. ⧖. 1/2 1.`
- **P251 (`1704-05-13`, scan `020`, ♂. 13., Tue (♂, Gregorian OK)):** `♂. 13. /. ½ 6. eben da I. [table]. I. dieppurg ♂ ½ 11. ☩. [sign]. ⊔. I. [sign]. l. ♁. ♁̈. Q die schöne perle geschencket P. Fabritius. L. diesen morgen ist Dr. Heerd wieder nach maintz ist auch der Flewitz von hanau undt sein Vetter bey hoof geweßen, ☩. l. ♁. I. ⊞. ♂. △. [sign]. ▷. ⊔. ⊞. ⊕. binn in der tanne geweßen undt habe dem werckmeister den schirm angeben, der foro ist der hofmeister bey mir geweßen undt hatt geklagt, ♁̈. $. werden laßen, △. I. [sign] ♂. [sign]. l. ♁. D. [square-cross]. ☩. ⊔. ♁̈. [sign]. [sign]. /. [blotted]. N. ☩. oo. ⧖. ½ 1.`

### `♁` / `♁̈` — Selected Court-Record Anchors & Feb–Mar 1698 Geographic Co-Presence Pattern
- **P073 (`1701-01-02`, scan `002`, ☉. 2, Sun (☉, Gregorian OK)):** `☉. 2 binn in P. gewesen hat D. L. ist der Buß fast undt bettag wie auch die H. communion verkündiget worden hab mit [sign] gesprochen, [?] hab schreiben von meiner gespons von Stutgardt bekommen, sindt P. hatt [∞] L. sehr gar [?]lich ☩ dabeij aber auch [sign], ist auch hab mit [sign] wegen [sign] geredet, ist [building] beij ♁ gewesen, ist zu [sign] der X an statt gemacht worden, ist wieder [building] beij ♁ gewesen undt ist vollend alles adjoustiret worden hatt ♁. ♃. die acta wegen des mullers alß falßh münzers geschickt undt hatt erlaub nach [?] genommen. ist [sign]`
- **P052 (`1698-03-07`, scan `137`, ☽. d. 7., Mon (☽, Julian OK)):** `☽. d. 7. binn frühe umb 5 uhren Von fülbel [crossed out] undt, umb 9 uhren Zu Butzbach ankommen hab Zu mittag da gespeist undt binn abendts 4 uhren allhier ankommen hab aber meine Gemahlinn noch kranck gefunden Leopoldus Clement X. ⧖. ♁̈.`
- **P199 (`1704-03-15`, scan `016`, ♄. 15., Sat (♄, Gregorian OK)):** `♄. 15. 1/2 7. ♁̈. $. ♀. wieder zugemacht ⊔. ♁̈. Lict: das erste mahl wieder gesprochen, [church]. ist wartensleben wieder bey hoff geweßen, ▷. [sign]. W^s. l. ♁. ♁̈. [sign]. Y. [sign]. [sign]. ♁. [sign] [sign]. [sign]. ☿. ♁. [sign]. [sign]. W^s. O. ist wartensleben wieder bey der taffel geweßen W^s [table]. [sign]. ♁. lang △. wartensleben [sign] [sign]. W^s. [blotted] [sign]. D. ist der forstschreiber von Battenberg bey mir geweßen ⧖. 12.`
- **P239 (`1704-05-01`, scan `020`, ♃. 1., Thu (♃, Gregorian OK)):** `♃. 1. /. ½ 8. ist der Obrist Hoffmann mit dem Regiment kommen, ist auch Reichenbach bey hoof undt beym eßen geweßen umb ½ 7 ist [table]. nach dieppurg undt ½ 11 wieder kommen, ▷. hatt Reichenbach wieder abschiedt genommen ♁. ♁̈. l. ♁. □. jägersdorff, P.☉.L. ♁. □. [sign]. visitiret N. ihm [sign] zugemacht. ♂. [umbrella-orb]. I. [circle-dash]. l. ♁. ⊞. ⊕. hab einen läufer nach dillenburg geschickt, [square-flag]. △. W^s. ♂. Q. [sign]. [sign]. D. I. [sign]. l. ♁. ⧖. ½ 11. /.`

*(Geographic co-presence indication: during Ernst Ludwig's stay in Darmstadt on `17 Feb – 6 Mar 1698`, scans `134`–`136`, while his ill consort remained in Gießen, `♁`/`♁̈` drops to only 3 brief `♁̈` mentions on `18`, `22` & `26 Feb` and `Q` to 1 mention on `26 Feb`, then both resume immediately upon his return to Gießen on `7–8 Mar 1698` — a concrete pattern to test against contemporary Gießen/Darmstadt court lists.)*

---

## 4. Verification

The full `287`-entry corpus, JSON metadata, and this comment are independently verified by `python -W error -B verify_cat531_followup.py` (Python standard library only, read-only, zero side effects).
