# Archival & Paleographic Follow-Up Report: Catalogue #531 (`HStA Darmstadt, D 4 Nr. 343/1`) — CC BY 4.0 Licensing and Complete Bare-Ink Person-Sign Sentence Corpus (`♁`/`♁̈`, `Q`, `X`, `122`)

**Attribution:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity)  
**Catalogue Target:** Catalogue `#531` (`Hessisches Staatsarchiv Darmstadt, D 4 Nr. 343/1`)  
**Follow-Up Reference:** Issue `#4606` (two explicit follow-up requests: explicit data licence such as CC BY 4.0 for the symbol table, and a complete dated bare-ink list of sentences containing `♁`, `Q`, `X`, and `122` for cross-checking against contemporary court records)  
**Primary Archival Sources:**
- Arcinsys Hessen digitized scans (`000`–`139`, 3500 px wide): <https://digitalisate-he.arcinsys.de/hstad/d_4/343--1/>
- Archivportal-D catalogue record: <https://www.archivportal-d.de/item/HPVPDMGL7RLOHV5NSUORWMAZQOPRAOBN>

---

## 1. Licensing Scope

To allow direct retention of both tables alongside Catalogue `#531`:
- **CC BY 4.0 ([Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/))** applies to **both** `#4606`'s `symbol_inventory.tsv` and this follow-up's `person_sign_sentences.tsv`, `cat531_followup_verified.json`, `FOLLOWUP_4606_cat531.md`, `GITHUB_COMMENT_4606.md`, and `REPORT_cat531_followup.md`.
- **MIT License** applies to the standalone verification script `verify_cat531_followup.py`.
- **Required credit line:** `Vincent Johansson, assisted by Google Gemini (via Google Antigravity)`.
- **Archival exclusion:** All digitized manuscript images (`hstad_d_4_nr_343--1_000.jpg` through `139.jpg`), microfilm reproductions, and archival finding-aid descriptions remain the property/responsibility of **Hessisches Staatsarchiv Darmstadt** (`D 4 Nr. 343/1`) and are expressly excluded from these licences. No archival images are redistributed in this packet.

---

## 2. Methodology & Bare-Ink Verification Standards

1. **Exhaustive 33-scan coverage:** Every one of the **33 unique cipher-bearing scans** (`002`–`010`, `012`–`024`, `049`, `051`, `131`–`139`; duplicate microfilm rescans `011` [dup of `010`] and `050` [dup of `049`] excluded) was cropped into overlapping high-resolution quadrant panels and inspected directly from bare ink, supplemented by 3×–4× micro-zooms for every ambiguous glyph, ligature, and marginal insertion.
2. **Complete verbatim diary entries:** Because Landgrave Ernst Ludwig writes daily entries as continuous chains of clauses without modern sentence periods — and because court-record anchors (named courtiers, envoys, places, illnesses, journeys) frequently sit in the adjoining clause of the same day — each qualifying dated entry containing `>= 1` occurrence of `♁`, `♁̈`, `Q`, `X`, or `122` is copied **in full** (`287` dated entries, `964` total target-sign tokens). Genuinely illegible Kurrent words are marked `[?]` rather than guessed.
3. **Calendrical verification:** Every single entry's left-margin astronomical weekday glyph (`☉` Sun .. `♄` Sat) was mechanically cross-checked against the **Julian** calendar for `1698` (`71` entries, `131`–`139`) and the **Gregorian** calendar for `1701` (`50` entries), `1702` (`5` entries), and `1704` (`161` entries): **`287/287` exact matches, `0` discrepancies**.
4. **Strict graphic separation:**
   - **Plain `♁` vs. two-dot `♁̈`:** Close inspection revealed two consistently distinguished globus-cruciger drawings: plain `♁` (`477` tokens across `205` entries) and two-dot `♁̈` (`250` tokens across `151` entries, bearing two deliberate dots flanking the upper cross stem), appearing side by side in the same phrase (`19 Jan 1698`: `122. beij ♁. ♁̈. Q.`; `1 May 1704`: `♁. ♁̈. l. ♁.`). Both are preserved distinctly in `person_sign_sentences.tsv` so historians can evaluate whether they denote two people or two grammatical/relational forms.
   - **Single `X` vs. `XX` and `※`:** Plain letter `X` (`58` tokens across `49` entries) is strictly separated from the recurring double-`X` event/action code `XX` (`20–25 Jan 1701`, scan `004`), the barred four-dot saltire `※` (`3–9 Mar 1704`, scan `016`, recurring after `immer`/`wieder`), dotted potent cross `☩`, and bedtime spectacles `⧖`.
   - **Isolated `Q` vs. Kurrent `a` / `O.` / `D.`:** Only standalone Roman/cursive capital `Q` (`170` tokens across `118` entries) is counted; closed oval `O.` (`27 Feb 1698`), cursive `D.` (`27 Mar 1698`), and lowercase Kurrent `a` are excluded.
   - **Numeric `122` vs. quantities:** All `9` occurrences of `122` (`8` dates in Jan–Feb 1698) are captured; non-person quantities (`300 mann`, `2400 fl`, `100 f.`, `700 fl`, `500 fl`) are excluded. Zero other 3-digit numeric person codes appear in the 33 scans.

---

## 3. Reconciliation Against `#4606` `symbol_inventory.tsv`

Re-examining every page at 3×–4× resolution uncovered concrete scan-level deltas relative to the initial `#4606` overview table, logged transparently below:

| Symbol (`#4606` ID) | `#4606` Scans | 4× Verified Scans | Scans Added | Scans Removed | Bare-Ink Explanation |
|---|---:|---:|---|---|---|
| `CIPHER_GLOBUS_CRUCIGER` (`♁` / `♁̈`) | 28 | **28** | `135` | `136` | Scan `135` has `♁̈.` (`22 Feb`) and `♁̈ Q.` (`26 Feb`); scan `136` (`28 Feb–6 Mar`, away in Darmstadt) has `0` orbs on bare ink. |
| `CIPHER_CODE_Q` (`Q`) | 22 | **26** | `005`, `006`, `018`, `023`, `135` | `136` | Added `005` (`3–5 Feb 1701`), `006` (`19, 23 Feb 1701`), `018` (`29 Mar 1704`), `023` (`14, 20, 23 Jun 1704`), `135` (`26 Feb 1698`); removed `136` (`0` Q on bare ink). |
| `CIPHER_CODE_X` (`X`) | 18 | **22** | `003`, `015`, `020`, `021`, `023`, `138` | `016`, `017` | Added `003` (`6, 13 Jan 1701`), `015` (`17, 22 Feb 1704`), `020` (`2, 5, 7 May 1704`), `021` (`24 May 1704`), `023` (`15, 19 Jun 1704`), `138` (`22, 23 Mar 1698`); removed `016` (barred four-dot `※`) and `017` (`NB. NB.`). |
| `CIPHER_CODE_122` (`122`) | 3 | **3** | *(none)* | *(none)* | Exact 3-scan match (`132`, `133`, `135`; `9` tokens / `8` dates). Bare-ink correction on `26 Feb 1698` (`135`): `die zweij frantzosen` replaces earlier `die frau von Goß`. |

---

## 4. Per-Sign Dossiers for Archival Cross-Checking (Identities Kept Open)

No personal identity is claimed here; the dated contexts below are organized directly for lookup in HStA Darmstadt court protocols, Fourierbücher, cabinet correspondence, and Huguenot settlement files.

### 4.1 `122` — Complete 8-Date Dossier (Jan–Feb 1698, Julian)
All `9` occurrences fall in a tight 6-week window (`15 Jan – 26 Feb 1698`, Julian) during Count von Wittgenstein's visit and the negotiations with two Reformed Frenchmen (`zweij reformirte frantzosen`) seeking to settle families in Hesse-Darmstadt, with a recorded clash (`collis:`) and complaint (`beschweret`) involving `$`:
- **P015 (`1698-01-15`, scan `132`, ♄ 15., Sat (♄, Julian OK)):** `♄ 15. [?]. ♁. Q. - [sign]. ♁̈. ist der Graff Von Witgenstein herkommen, den ich abhohlen laßen der selbige [sign]. ⊔. ♁. Q. 122. ♁̈. - [sign]. [?]. Ludwig.`
- **P017 (`1698-01-17`, scan `132`, ☽ 17., Mon (☽, Julian OK)):** `☽ 17. habe des morgens fur 7 uhren viele sachen expediret ⊔ ① [sign]. hat der Graff Von Witgenstein undt $ mit geßen ist hernach der [crossed out] Graff wieder beij mir gewesen, undt hat seine proposition gethan darauf - [sign]. 122. ♁̈. ⊔. habe den gantzen tag mit expediren zubracht ☿. beij ♁. ♁̈. Q. D. habe an meine gescheij [?] nach Winnethal undt an Graff Von Lungenbering [?] geschrieben. W. [sign]. Magdalena. ♁̈. ob Q et alia ext exorta Y.`
- **P018 (`1698-01-18`, scan `132`, ♂ 18, Tue (♂, Julian OK)):** `♂ 18 hab an $ geschrieben, habe die Von dem Landt gestelte 300 mann wieder dimidiret, hat $ mit geßen, Vorhero ist [sign] ♁̈ nachmitag habe das weiße Regiment herein marchiren sehen hab einen roth schimmel Von Baruck gekauffet ist 122. ♁̈ ♁̈ Q. hab nach Caßell geschrieben. Theresia. haben die Languedoker ihre praetensiones eingeben hab an $ geschrieben ist - [sign]. ♁̈. gewesen. NB ist ⊡. △. [crossed out: Schenck]`
- **P019 (`1698-01-19`, scan `133`, ☿ 19., Wed (☿, Julian OK)):** `☿ 19. ist der Neue Wagener Von Caßell kommen binn mit ihme im Reithauße gewesen undt [interlined: hab] die gebrochene Calesch wieder zu machen befohlen ⊔. ①. hat der alte Schleritz [?] mit geßen undt ist der graff Von Witgenstein wieder weg ▷. ⊔ 122. beij ♁. ♁̈. Q. habe sachen Von der hof Comiß expediret — Bernhardus, Schenck`
- **P020 (`1698-01-20`, scan `133`, ♃ 20., Thu (♃, Julian OK)):** `♃ 20. binn umb 7 uhrn zu meiner Gemahlinn gangen da ihr die Medici das fieber pulver gegeben, habe sachen expediret undt hernach an der Neuen [?] gerißen ♁̈. P. da D. L. // [sign]. hab wieder an der [?] gerißen ♁̈ Q. ▷. ⊔. 122. beij ♁̈ et - [sign] hab an Q $ geschrieben D. hab wieder an dem riß gearbeitet Ernst ☩ X`
- **P021 (`1698-01-21`, scan `133`, ♀ 21., Fri (♀, Julian OK)):** `♀ 21. [interlined: Bob?] ①. ♁̈. Q. hat der Obrist Schrautenbach mit geßen habe zweij reformirte frantzosen, so sich mit familien ins landt setzen wolen, beij mir gehabt hat 122 [crossed out] abschiedt genommen vorhero hats es mit $ et 122: collis: geben ♁. Q. ♁̈. [sign] et [sign]. Petrus. D. W. Le Bouffon, Schad`
- **P031 (`1698-01-31`, scan `133`, ☽ 31., Mon (☽, Julian OK)):** `☽ 31. ①. ♁̈. ⊗ [sign]. ⊔. ①. hat $ ob: 122: beschweret ♁̈. Q. ▷. ⊔. hat Mons: Steprast abschiedt genommen ⊡. ♁̈. ♁̈. Q. D. W. [sign]. ♁̈. ⊔. Juliana Gelfus, hab die abgangige leute Von dem weißen Regiment gesehen [sign]. Le Bouffon.`
- **P050 (`1698-02-26`, scan `135`, ♄ 26., Sat (♄, Julian OK)):** `♄ 26. binn fruhe im garten undt im stall gewesen, wie auch beij denen neuen haußern, ist 122. undt die zweij frantzosen undt der OberjagerM: wieder kommen, undt [interlined: habe] alles wohl gefundt habe das Eckhauß an dem neuen wirthshauß an den Maj: Burckhaußen Vor 2400 fl Verkaufft, nachmitag binn wieder im stall gewesen undt hab meine Reitpferdt undt neue Gutschenpferdt spatziren gehen laßen binn darnach wieder nach denen neuen haußern undt ins feldt spatziren gangen ♁̈ Q. [sign] [interlined: ☩ ist der [?] herkommen Andreas]`

### 4.2 `X` — Key Archival Anchors (`58` Tokens, `49` Dates, 1698 / 1701 / 1704)
- **Jan 1701 illness and 17-day court-table absence:** `X` is noted as unwell on `13 Jan 1701` (`P081`: `ist X nicht recht wohl gewesen`), absent from table on `15 Jan 1701` (`P083`: `ist X. nicht [table]` ... `sindt wir noch beij X gewesen`), visited by `♁` and `Q` on `16 Jan 1701` (`P084`: `sindt ♁ Q. beij X.`), and explicitly logged as returning to the court table on `30 Jan 1701` (`P096`: `NB ist X wieder [table]`).
- **Feb 1701 financial accounting & formal `Vorstellungs-Schreiben` dispute:** Elder Kameitzky reports on `X`'s account settlement on `4 Feb 1701` (`P099`: `wegen X abrechnung relat: gethan`); between `11` and `26 Feb 1701` (`P106`–`P121`), Ernst Ludwig sends `$` and later the Amtmann of Butzbach to `X`, receives `böse gesichter` (`12 Feb`, `P107`) and draft articles (`punctat: von X`, `17 Feb`, `P112`), rises at 4:00 a.m. (`18 Feb`, `P113`) to write an eight-hour `Vorstellungs schreiben`, and dispatches the sealed document to `X` on `20 Feb` (`P115`).
- **1704 portrait frame & correspondence:** On `17 Jan 1704` (`P142`), Ernst Ludwig orders a frame for `X`'s portrait (`Rahme zu X contrefait bestelt`), and on `22 Feb 1704` (`P177`) writes `wie auch an X`.

### 4.3 `Q` — Key Archival Anchors (`170` Tokens, `118` Dates, 1698 / 1701 / 1702 / 1704)
- **Dated illnesses:** Sweating/absent on `1 Jan 1698` (`P001`: `ist Q nicht mitgewesen ... hats Q sehr geschwitzet`), unwell on `3 Feb 1701` (`P098`) yet at table on `4 Feb` (`P099`: `ist Q doch [table]`), quite unwell on `19 Feb 1701` (`P114`: `ist Q gar nicht wohl gewesen`), absent from table on `1 Jan 1704` (`P127`: `ist Q. ō [table]`), and unwell on `2 Feb 1704` (`P157`: `gar nicht wohl worden`).
- **Dated gifts & outings:** Shown a rifle (`mulder büchße`) on `30 Jan 1704` (`P154`), gifted a bracelet by `♁` on `6 Feb 1704` (`P161`: `hat ♁. Q. ein brasselet`), gifted a fine pearl on `13 May 1704` (`P251`: `l. ♁. ♁̈. Q die schöne perle geschencket`), named near Madame Hamilton (`30 May 1704`, `P264`) and Countess von Wittgenstein (`31 May 1704`, `P265`), and boarding a Rhine boat on `23 Jun 1704` (`P286`: `W^s. ♂. Q. ins schiff ∴`).

### 4.4 `♁` and `♁̈` — Frequency & Geographic Presence Indication (`727` Combined Tokens, `269` Dates)
- Plain `♁` (`477` tokens) and two-dot `♁̈` (`250` tokens) are by far the highest-frequency personal signs in `1698`, `1701`, and `1704`, acting as grammatical subjects (`hat ♁. Q. ein brasselet`, `hatt ♁. ♃. die acta wegen des mullers alß falßh münzers geschickt`, `[sign]. ♁. lang △. wartensleben`) and recipients of visits (`beij ♁`, `beij ♁̈`).
- **Geographic co-presence indication (Feb–Mar 1698):** When Ernst Ludwig travels from Gießen to Darmstadt on `16 Feb 1698` leaving his ill consort behind, both `♁`/`♁̈` and `Q` drop off almost completely during the entire Darmstadt stay (`17 Feb – 6 Mar 1698`, scans `134`–`136`, only 3 brief mentions on `18`, `22` & `26 Feb`), then immediately resume on his return to Gießen (`7–8 Mar 1698`, scan `137`) and again immediately after Landgrave Carl of Hesse-Kassel departs (`21 Mar 1698`, scan `138`).

---

## 5. Complete 33-Scan Coverage Matrix

| Scan | Volume | Qualifying Entries | Plain `♁` | Dotted `♁̈` | `Q` | `X` | `122` | Qualifying Date Span |
|---|---|---:|---:|---:|---:|---:|---:|---|
| `002` | Vol. 1 (1701–1704) | 3 | 5 | 0 | 0 | 2 | 0 | `1701-01-01..1701-01-03` |
| `003` | Vol. 1 (1701–1704) | 7 | 12 | 10 | 2 | 2 | 0 | `1701-01-04..1701-01-13` |
| `004` | Vol. 1 (1701–1704) | 13 | 14 | 9 | 8 | 4 | 0 | `1701-01-14..1701-01-28` |
| `005` | Vol. 1 (1701–1704) | 11 | 12 | 0 | 3 | 2 | 0 | `1701-01-29..1701-02-10` |
| `006` | Vol. 1 (1701–1704) | 13 | 10 | 5 | 2 | 12 | 0 | `1701-02-11..1701-02-23` |
| `007` | Vol. 1 (1701–1704) | 7 | 7 | 0 | 1 | 2 | 0 | `1701-02-24..1702-01-05` |
| `008` | Vol. 1 (1701–1704) | 0 | 0 | 0 | 0 | 0 | 0 | `none (0 target person signs)` |
| `009` | Vol. 1 (1701–1704) | 0 | 0 | 0 | 0 | 0 | 0 | `none (0 target person signs)` |
| `010` | Vol. 1 (1701–1704) | 4 | 6 | 0 | 1 | 1 | 0 | `1702-01-26..1704-01-03` |
| `012` | Vol. 1 (1701–1704) | 10 | 28 | 7 | 3 | 2 | 0 | `1704-01-05..1704-01-14` |
| `013` | Vol. 1 (1701–1704) | 13 | 41 | 3 | 2 | 4 | 0 | `1704-01-15..1704-01-28` |
| `014` | Vol. 1 (1701–1704) | 18 | 64 | 4 | 5 | 0 | 0 | `1704-01-29..1704-02-15` |
| `015` | Vol. 1 (1701–1704) | 13 | 29 | 1 | 3 | 3 | 0 | `1704-02-16..1704-02-28` |
| `016` | Vol. 1 (1701–1704) | 16 | 75 | 6 | 4 | 0 | 0 | `1704-02-29..1704-03-15` |
| `017` | Vol. 1 (1701–1704) | 12 | 35 | 13 | 2 | 0 | 0 | `1704-03-16..1704-03-28` |
| `018` | Vol. 1 (1701–1704) | 11 | 10 | 9 | 1 | 1 | 0 | `1704-03-29..1704-04-11` |
| `019` | Vol. 1 (1701–1704) | 11 | 15 | 8 | 6 | 3 | 0 | `1704-04-12..1704-04-24` |
| `020` | Vol. 1 (1701–1704) | 18 | 40 | 11 | 8 | 3 | 0 | `1704-04-25..1704-05-13` |
| `021` | Vol. 1 (1701–1704) | 10 | 14 | 11 | 4 | 1 | 0 | `1704-05-14..1704-05-25` |
| `022` | Vol. 1 (1701–1704) | 16 | 9 | 16 | 11 | 0 | 0 | `1704-05-28..1704-06-12` |
| `023` | Vol. 1 (1701–1704) | 9 | 4 | 9 | 3 | 3 | 0 | `1704-06-13..1704-06-23` |
| `024` | Vol. 1 (1701–1704) | 1 | 3 | 1 | 0 | 0 | 0 | `1704-06-27..1704-06-27` |
| `049` | Vol. 2 (1703) | 0 | 0 | 0 | 0 | 0 | 0 | `none (0 target person signs)` |
| `051` | Vol. 2 (1703) | 0 | 0 | 0 | 0 | 0 | 0 | `none (0 target person signs)` |
| `131` | Vol. 3 (1698) | 3 | 5 | 5 | 8 | 1 | 0 | `1698-01-01..1698-01-03` |
| `132` | Vol. 3 (1698) | 15 | 12 | 24 | 15 | 3 | 3 | `1698-01-04..1698-01-18` |
| `133` | Vol. 3 (1698) | 17 | 9 | 49 | 37 | 2 | 5 | `1698-01-19..1698-02-04` |
| `134` | Vol. 3 (1698) | 13 | 6 | 19 | 16 | 2 | 0 | `1698-02-05..1698-02-18` |
| `135` | Vol. 3 (1698) | 2 | 0 | 2 | 1 | 0 | 1 | `1698-02-22..1698-02-26` |
| `136` | Vol. 3 (1698) | 1 | 0 | 0 | 0 | 1 | 0 | `1698-03-01..1698-03-01` |
| `137` | Vol. 3 (1698) | 10 | 8 | 14 | 14 | 2 | 0 | `1698-03-07..1698-03-17` |
| `138` | Vol. 3 (1698) | 6 | 2 | 9 | 6 | 2 | 0 | `1698-03-21..1698-03-26` |
| `139` | Vol. 3 (1698) | 4 | 2 | 5 | 4 | 0 | 0 | `1698-03-27..1698-04-01` |

---

## 6. Verification & Reproducibility

Run `python -W error -B verify_cat531_followup.py` (Python standard library only, strictly read-only, zero side-effect files) both inside this packet directory and copied alone into an empty temporary directory. It verifies all 33 scan IDs, all `287` Julian/Gregorian weekdays, exact bare-ink regex token counts for every entry, JSON ↔ TSV parity, year-breakdown and scan-`023` `Q`-date parity, byte-identical inline `<details>` TSV parity in `FOLLOWUP_4606_cat531.md`, GitHub comment bounds (`<= 65,536` chars) and SHA-256 parity in `GITHUB_COMMENT_4606.md`, text hygiene (UTF-8, pure LF, zero BOM/CR/control chars/local paths), and CC BY 4.0 / MIT / HStA Darmstadt exclusion terms.
