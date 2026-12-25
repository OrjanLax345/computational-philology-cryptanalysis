Follow-up to #3857 syncing `targets/athen1915` (Parts 1–3) against the live published Mackensen Satzbuch table on [`ww1ciphers.com/chapter/satzbuch-mackensen`](https://www.ww1ciphers.com/chapter/satzbuch-mackensen), with a complete per-line provenance audit across all **90** Mackensen message pages on that site (**72** non-Roll-854 telegrams across Early Variant, Bukarest/Konstantinopel, Konstantinopel–von Lossow, Sofia, Athens Rolls 694/695, and Galatz; plus **18** Roll 854 telegrams).

## Provenance Summary (Other Telegram vs. Roll 854 Only)

Checking every previously open codegroup across Parts 1–3 against the live chapter table on 25 December 2026 shows **56 newly published lines** (`61` occurrences: `37` lines / `41` occurrences in Part 1; `19` lines / `20` occurrences in Part 2, including `54078 = a785-40 -> b783-40 Lörrach` twice after Table 3 added `Athens 785 = Bukarest 783`), plus **1 updated existing exact gloss** (`67427 = b277-74`: `genutzt` → `gesandt(e)` in Part 2 `athen1915-08`):

- **Independently attested from another telegram on `ww1ciphers.com` (`1` of `56` newly published lines, plus `1` updated existing gloss):**
  - **`26960` (`a602-69 -> b603-69 = Zukunft`, Part 2 `athen1915-10`):** attested in Galatz telegram `paaa-rz201-20085-img246-sb-mackensen` (PAAA RZ 201/20085, Tgb. 320, 22 July 1916; decrypted 8 December 2026), as well as Roll 854 `f.477`.
  - **`67427` (`a276-74 -> b277-74 = gesandt(e)`, updated from `genutzt`, Part 2 `athen1915-08`):** attested in Galatz telegram `paaa-rz201-20053-img030-sb-mackensen` (PAAA RZ 201/20053, Tgb. VI/1620, 1 March 1916; decrypted 10 December 2026), as well as Roll 854 `f.443`.
- **Codegroup occurs on another roll unread (`?`), value from Roll 854 only (`1` of `56` newly published lines — not an independent check):**
  - **`37153` (`a533-71 -> b538-71 = überwiesen`, Part 2 `athen1915-10`):** `53713` (`b538-71`) occurs in Konstantinopel–von Lossow telegram `nara-rg242-t1022-r759-0669-unidentified` (NARA RG 242 T1022 Roll 759, f. 669, 14 November 1915; decrypted November 2026), but is explicitly **left unread (`?`)** there (footnote 4); the value *überwiesen* on the site rests on Roll 854 `f.477` only.
- **Occurs on `ww1ciphers.com` only in Roll 854 telegrams (`54` of `56` newly published lines — not independent checks):**
  - All **37/37** newly published Part 1 lines and **17/19** newly published Part 2 lines (including `54078 = Lörrach` twice) appear on `ww1ciphers.com` solely in Roll 854 telegrams added in December 2026 (just like `62714 = Bauer` from #3857), and therefore are **not independent checks** of Roll 854.
- **Part 3 (`athen1915-13..18`):** All 6 open lines of `athen1915-14` (`23135`, `23313`, `34253`, `71934`, `92936`, `94750`) remain absent from the published chapter table, and `65414` (`b140-54`) remains `Bedenken` in the chapter table; Part 3 files are unchanged.

## Before / After Counts

| Scope | Before (5-digit exact) | After (5-digit exact) | Before (all ciphered groups) | After (all ciphered groups) | Remaining holes |
| --- | ---: | ---: | ---: | ---: | --- |
| **Part 1** (`athen1915-01..05`) | 323/367 (88.0%) | **364/367 (99.2%)** (+41) | 367/411 (89.3%) | **408/411 (99.3%)** (+41) | 3 (1 open line `56284` + 2 slips `88513`, `21438`) |
| **Part 2** (`athen1915-06..12`) | 253/279 (90.7%) | **273/279 (97.8%)** (+20) | 261/287 (90.9%) | **281/287 (97.9%)** (+20) | 6 (4 open lines `68336`, `56068`, `11448`, `03817` + 2 slips `47241`, `68811`) |
| **Part 3** (`athen1915-13..18`) | 208/214 (97.2%) | **208/214 (97.2%)** (+0) | 212/219 (96.8%) | **212/219 (96.8%)** (+0) | 7 (6 open lines in `-14` + `65414` in `-18`) |
| **Overall** (`athen1915-01..18`) | 784/860 (91.2%) | **845/860 (98.3%)** (+61) | 840/917 (91.6%) | **901/917 (98.3%)** (+61) | **16** (11 open lines + 4 slips + 1 corrected word) |

### Document-Class Note

- Overall `outcome.class` remains **`read in part`** (`athen1915-06` is `54/57 = 94.7%`, `athen1915-14` is `61/67 = 91.0%`, and `athen1915-11` is `12/14 = 85.7%`).
- Following commit `35d9a8917c` (where `athen1915-12` stayed `read in part` at `0.95` because `62714 = Bauer` rested on Roll 854 only), all existing `2026-12-24` `reading_review` records and per-document `state` / `documents[].read` values are kept unchanged for maintainer decision: numerically, 8 documents (`athen1915-01, -02, -03, -05, -07, -08, -10, -12`) now stand at `98.7%–100.0%` (`athen1915-10` reaches `57/59 = 96.6%` even counting only the single independently attested line `26960 = Zukunft`), and `athen1915-11` moves from `9/14` (`64.3%`) to `12/14` (`85.7%`, 2 holes, kept as `decoded, not read` pending maintainer `reading_review`).

## Complete Per-Line Provenance Table (All 56 Newly Published Lines + 1 Updated Existing Gloss)

| # | Part | Codegroup | Athens | Bukarest | Previous value | Published value | Target msg(s) | Site provenance (other telegram vs. Roll 854 only) |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Part 1 | `11460` | `601-14` | `602-14` | `[Zeitungsmeldung?]` | **Zeitungsmeldung** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 2 | Part 1 | `12274` | `741-22` | `745-22` | `[griechisch?]` | **griechisch** | athen1915-02 | **Roll 854 only:** Roll 854 f.438, f.482, f.551 (Dec 2026; not an independent check) |
| 3 | Part 1 | `13019` | `191-30` | `191-30` | `[do?]` | **do** | athen1915-04 | **Roll 854 only:** Roll 854 f.475 (Dec 2026; not an independent check) |
| 4 | Part 1 | `13215` | `151-32` | `153-32` | `[besetzt?]` | **besetzt** | athen1915-05 | **Roll 854 only:** Roll 854 f.488 (Dec 2026; not an independent check) |
| 5 | Part 1 | `15034` | `341-50` | `341-50` | `[Küste(n)?]` | **Küsten** | athen1915-01 | **Roll 854 only:** Roll 854 f.310 (Dec 2026; not an independent check) |
| 6 | Part 1 | `16335` | `351-63` | `352-63` | `[laufen?]` | **laufen** | athen1915-01 | **Roll 854 only:** Roll 854 f.310 (Dec 2026; not an independent check) |
| 7 | Part 1 | `17856` | `561-78` | `564-78` | `[Verteidigung?]` | **Verteidigung** | athen1915-05 | **Roll 854 only:** Roll 854 f.488 (Dec 2026; not an independent check) |
| 8 | Part 1 | `19634` | `341-96` | `341-96` | `[landen?]` | **landen** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 9 | Part 1 | `21213` | `132-12` | `138-12` | `[Ausbau/Auswahl?]` | **Ausdehnung** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 10 | Part 1 | `23113` | `132-31` | `138-31` | `[Ausführung?]` | **Ausführung** | athen1915-01 | **Roll 854 only:** Roll 854 f.310 (Dec 2026; not an independent check) |
| 11 | Part 1 | `23935` | `352-39` | `353-39` | `[leitet?]` | **leitet** | athen1915-03 | **Roll 854 only:** Roll 854 f.447 (Dec 2026; not an independent check) |
| 12 | Part 1 | `24835` | `352-48` | `353-48` | `[lenken?]` | **lenken** | athen1915-05 | **Roll 854 only:** Roll 854 f.488 (Dec 2026; not an independent check) |
| 13 | Part 1 | `25130` | `302-51` | `303-51` | `[höhen?]` | **Höhe** | athen1915-05 | **Roll 854 only:** Roll 854 f.488 (Dec 2026; not an independent check) |
| 14 | Part 1 | `28124` | `242-81` | `241-81` | `[finanz?]` | **finanz** | athen1915-03 | **Roll 854 only:** Roll 854 f.447 (Dec 2026; not an independent check) |
| 15 | Part 1 | `30753` | `533-07` | `538-07` | `[überlassen?]` | **überlassen** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 16 | Part 1 | `32573` | `733-25` | `732-25` | `[Engländer?]` | **Engländer** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 17 | Part 1 | `36553` | `533-65` | `538-65` | `[überwachen?]` | **überwachen** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 18 | Part 1 | `54868` | `685-48` | `682-48` | `[Albani-?]` | **albanisch** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 19 | Part 1 | `55084` | `845-50` | `844-50` | `[Salonik?]` | **Salonik** | athen1915-01,athen1915-03 (×2) | **Roll 854 only:** Roll 854 f.310, f.447, f.450 (Dec 2026; not an independent check) |
| 20 | Part 1 | `56268` | `685-62` | `682-62` | `[Alexandrien?]` | **Alexandrien** | athen1915-01 | **Roll 854 only:** Roll 854 f.310 (Dec 2026; not an independent check) |
| 21 | Part 1 | `57533` | `335-75` | `338-75` | `[klein?]` | **klein** | athen1915-01,athen1915-02 (×2) | **Roll 854 only:** Roll 854 f.310, f.438 (Dec 2026; not an independent check) |
| 22 | Part 1 | `57847` | `475-78` | `477-78` | `[seitens?]` | **seitens** | athen1915-05 | **Roll 854 only:** Roll 854 f.488 (Dec 2026; not an independent check) |
| 23 | Part 1 | `63973` | `736-39` | `733-39` | `[Franzosen?]` | **Franzosen** | athen1915-05 | **Roll 854 only:** Roll 854 f.488 (Dec 2026; not an independent check) |
| 24 | Part 1 | `66657` | `576-66` | `577-66` | `[Wahrung?]` | **Wahrung** | athen1915-01 | **Roll 854 only:** Roll 854 f.310 (Dec 2026; not an independent check) |
| 25 | Part 1 | `77154` | `547-71` | `540-71` | `[Unterkunft/Unterbringung?]` | **Unterkunft** | athen1915-05 | **Roll 854 only:** Roll 854 f.488 (Dec 2026; not an independent check) |
| 26 | Part 1 | `81221` | `218-12` | `215-12` | `[einzubeziehen?]` | **einbeziehen** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 27 | Part 1 | `83131` | `318-31` | `315-31` | `[Inseln?]` | **Inseln** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 28 | Part 1 | `83968` | `688-39` | `683-39` | `[asiatisch?]` | **asiatisch** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 29 | Part 1 | `84512` | `128-45` | `127-45` | `[Aufmerksamkeit?]` | **Aufmerksamkeit** | athen1915-05 | **Roll 854 only:** Roll 854 f.488 (Dec 2026; not an independent check) |
| 30 | Part 1 | `84812` | `128-48` | `127-48` | `[aufnehmen?]` | **aufnehmen** | athen1915-03 | **Roll 854 only:** Roll 854 f.447 (Dec 2026; not an independent check) |
| 31 | Part 1 | `86121` | `218-61` | `215-61` | `[ellen?]` | **ellen** | athen1915-03 | **Roll 854 only:** Roll 854 f.447 (Dec 2026; not an independent check) |
| 32 | Part 1 | `89668` | `688-96` | `683-96` | `[Athen?]` | **Athen** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 33 | Part 1 | `91350` | `509-13` | `503-13` | `[Stützpunkt?]` | **Stützpunkt** | athen1915-02 | **Roll 854 only:** Roll 854 f.438 (Dec 2026; not an independent check) |
| 34 | Part 1 | `93715` | `159-37` | `152-37` | `[Beobachtung(s)-?]` | **Beobachtung** | athen1915-01 (×2) | **Roll 854 only:** Roll 854 f.310 (Dec 2026; not an independent check) |
| 35 | Part 1 | `95310` | `109-53` | `102-53` | `[abgegeben?]` | **abgegeben** | athen1915-03 | **Roll 854 only:** Roll 854 f.447, f.482 (Dec 2026; not an independent check) |
| 36 | Part 1 | `98044` | `449-80` | `440-80` | `[Richtung?]` | **Richtung** | athen1915-03 | **Roll 854 only:** Roll 854 f.447 (Dec 2026; not an independent check) |
| 37 | Part 1 | `99610` | `109-96` | `102-96` | `[Abmachung?]` | **Abmachung** | athen1915-01,athen1915-03 (×2) | **Roll 854 only:** Roll 854 f.310, f.447 (Dec 2026; not an independent check) |
| 38 | Part 2 | `01019` | `190-10` | `190-10` | `[Depeschen?]` | **Depesche(n)** | athen1915-12 | **Roll 854 only:** Roll 854 f.539 (Dec 2026; not an independent check) |
| 39 | Part 2 | `10230` | `301-02` | `302-02` | `[Heeresleitung?]` | **Heeresleitung** | athen1915-11 | **Roll 854 only:** Roll 854 f.521 (Dec 2026; not an independent check) |
| 40 | Part 2 | `13419` | `191-34` | `191-34` | `[Doktor?]` | **Doktor** | athen1915-06 | **Roll 854 only:** Roll 854 f.280 (Dec 2026; not an independent check) |
| 41 | Part 2 | `26960` | `602-69` | `603-69` | `[Zukunft?]` | **Zukunft** | athen1915-10 | **Other telegram (independent):** Galatz `paaa-rz201-20085-img246-sb-mackensen` (PAAA RZ 201/20085, 22 Jul 1916; decrypted 8 Dec 2026); also Roll 854 f.477 |
| 42 | Part 2 | `27340` | `402-73` | `402-73` | `[obersten?]` | **Obersten** | athen1915-11 | **Roll 854 only:** Roll 854 f.521 (Dec 2026; not an independent check) |
| 43 | Part 2 | `27526` | `262-75` | `265-75` | `[gebot?]` | **geboten** | athen1915-12 | **Roll 854 only:** Roll 854 f.539 (Dec 2026; not an independent check) |
| 44 | Part 2 | `30637` | `373-06` | `377-06` | `[Melde-?]` | **Melde-** | athen1915-06 | **Roll 854 only:** Roll 854 f.280 (Dec 2026; not an independent check) |
| 45 | Part 2 | `37153` | `533-71` | `538-71` | `[überwiesen?]` | **überwiesen** | athen1915-10 | **Roll 854 only (value):** occurs unread (`?`) in Konstantinopel–von Lossow `nara-rg242-t1022-r759-0669-unidentified` (Roll 759 f.669, Nov 2026); value *überwiesen* on site rests on Roll 854 f.477 only (Dec 2026) |
| 46 | Part 2 | `51655` | `555-16` | `552-16` | `[verdächtig?]` | **verdächtig** | athen1915-08 | **Roll 854 only:** Roll 854 f.443 (Dec 2026; not an independent check) |
| 47 | Part 2 | `65357` | `576-53` | `577-53` | `[Wagen?]` | **Wagen** | athen1915-06 | **Roll 854 only:** Roll 854 f.280 (Dec 2026; not an independent check) |
| 48 | Part 2 | `66643` | `436-66` | `438-66` | `[Räumen?]` | **Räume(n)** | athen1915-08 | **Roll 854 only:** Roll 854 f.443 (Dec 2026; not an independent check) |
| 49 | Part 2 | `67155` | `556-71` | `553-71` | `[Verrät?]` | **Verrat** | athen1915-08 | **Roll 854 only:** Roll 854 f.443 (Dec 2026; not an independent check) |
| 50 | Part 2 | `67533` | `336-75` | `339-75` | `[konnte/könnte?]` | **könnte** | athen1915-08 | **Roll 854 only:** Roll 854 f.443 (Dec 2026; not an independent check) |
| 51 | Part 2 | `71916` | `167-19` | `165-19` | `[gebeten/erbeten?]` | **erbeten** | athen1915-07 | **Roll 854 only:** Roll 854 f.410 (Dec 2026; not an independent check) |
| 52 | Part 2 | `76281` | `817-62` | `818-62` | `[Österreicher?]` | **Österreicher** | athen1915-06 | **Roll 854 only:** Roll 854 f.280 (Dec 2026; not an independent check) |
| 53 | Part 2 | `77354` | `547-73` | `540-73` | `[unterlassen?]` | **unterlassen** | athen1915-10 | **Roll 854 only:** Roll 854 f.477 (Dec 2026; not an independent check) |
| 54 | Part 2 | `84414` | `148-44` | `141-44` | `[behandelt?]` | **behandelt** | athen1915-08 | **Roll 854 only:** Roll 854 f.443 (Dec 2026; not an independent check) |
| 55 | Part 2 | `96115` | `159-61` | `152-61` | `[bereitstellen/bereithalten?]` | **bereitstellen** | athen1915-11 | **Roll 854 only:** Roll 854 f.521 (Dec 2026; not an independent check) |
| 56 | Part 2 | `54078` | `785-40` | `783-40` | `[open:geo a785-40]` | **Lörrach** | athen1915-06 (×2) | **Roll 854 only:** Roll 854 f.280 (Dec 2026; Table 3 now maps Athens 785 = Bukarest 783; not an independent check) |
| 57 | Part 2 | `67427` | `276-74` | `277-74` | `genutzt` | **gesandt(e)** | athen1915-08 | **Other telegram (independent, updated existing gloss):** Galatz `paaa-rz201-20053-img030-sb-mackensen` (PAAA RZ 201/20053, 1 Mar 1916; decrypted 10 Dec 2026); also Roll 854 f.443 |

## Verification

- `replay_athen1915.py` / `verify_athen1915.py`: **PASS** (`364/367` = `99.2%` exact 5-digit, `201` unique attested codegroups, `0` unused).
- `replay_athen1915_part2.py` / `verify_athen1915_part2.py`: **PASS** (`273/279` = `97.8%` exact 5-digit, `161` unique attested codegroups, `0` unused).
- `replay_athen1915_part3.py` / `verify_athen1915_part3.py`: **PASS** (`208/214` = `97.2%` exact 5-digit, `97` unique attested codegroups, `0` unused; unchanged).
- `docs/_check_profile.py`: `valid` (`0` schema errors; `18` pre-existing `"unknown"` sentinel gaps). `68841` (`a416-88 -> b414-88 = Pass-`) is also re-tiered to `ww1ciphers_exact` across Parts 1 & 2 (matching Part 3) because live Table 3 row `414` now maps `416 (Athens), 414 (Galatz)`, leaving only `Athens 533 = Bukarest 538` (plus 3-digit number pages `953`, `955`, `966`) outside Table 3.
- All `decryption*.txt` and `reading*.md` verified for 100% raw-decode parity, and all files checked for zero ASCII control characters.

AI assistance credit: **Google Gemini (via Google Antigravity)**.
