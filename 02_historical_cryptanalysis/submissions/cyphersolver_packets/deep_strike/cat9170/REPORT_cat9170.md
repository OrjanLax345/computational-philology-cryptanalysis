# Cryptanalytic & Paleographic Report: Catalogue #9170 (SWET Wire Nr. 544, 18 June 1921, Order `076`) — Second-Witness Fuller Reading & Date Correction (`I.301.8.660/1` p. 40 upper + p. 93)

- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`).
- **Verdict:**
  - **Catalogue #9170 — SWET Wire Nr. 544 (`I.301.8.660/1` pp. 93 & 40 upper, 18 June 1921, Lutovinov → Chicherin / Lezhava / Yakubovich):** **SECOND-WITNESS FULLER READING & DATE CORRECTION (`first_break: false`, `method: "read with known key"`, 0 DOF)** under unchanged frozen `targets/swet1921/key.tsv` and frozen 21-column **Order `076`** (`076/556 · 556/076`, PR `#3095`). Open **PR `#4531`** (`@joaocpst-code`, `2026-12-27T22:12:08Z`, `targets/swet1921no544`) submitted a single-witness reading from `p. 93` alone (`61/71 = 85.9%` words [`60/70 = 85.7%` on our 70-word segmentation], `10` holes, `273/278` pairs, dated `8 June 1921` from `p. 93`'s `08 juni 1921` typo). Collating with the newly located complete second witness on **`I.301.8.660/1` p. 40 upper (`L. 313`)** settles the date to **`18 June 1921`**, restores dropped group `04249` and overstruck `69106`, and repairs all four single-digit reception errors on `p. 93`, raising `#9170` to **`68/70` (`97.1%`)** strict verbatim words (`69/70 = 98.6%` counting telegraphic genitive `лежавы`; **`70/70 = 100.0%`** under `CONTRIBUTING.md`'s single-digit-slip rule; `278/278` pairs observed, `277/278 = 99.6%` exact, `z = +24.03`, `0/5000`).
  - **Corroborating context on the same sheet (`p. 40 lower`, Wire Nr. 545 — NOT claimed here, `first_break: false`):** Immediately below `#9170` on `I.301.8.660/1` p. 40 sits continuation wire **Funkspruch Nr. 545** (`18 June 1921`, Order `005`, `Nr. 152-a`, signed `Стомоняков`). Wire `545` was **already read on `main`** by **`dbourdeau`** on 22 December 2026 in `research/hunt_2026-12-22/wbh_a/` (`held.json`, `README.md`, and `key_tests/swet/test_log.txt`, Order `005`, `315/315` pairs, score `1.165`) and is covered by live open **PR `#4560`** (`@bdudout`, `2026-12-27T23:07:15Z`, `research/swet1921_caw660-1_2712/`, including a second copy on `I.301.8.660/1` PDF pp. 137–139 in `frozen/545-second-copy-variants.txt`). It is cited here strictly as corroborating historical, date (`18 juni 1921`), continuation (`прод. нр. пять четыре четыре`), and author/serial (`Nr. 152-a`, Boris Stomonyakov) context for `#9170`.
- **Archival source:** Central Military Archive of the Military Historical Bureau (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660` part 1, PDF pp. 40 and 93.
  - Wayback p. 40: `https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=40`
  - Wayback p. 93: `https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=93`
  - Source PDF SHA-256: `87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20` (`138,434,621` bytes, `140` pages).

---

## 1. Prior-Work, Target-Repo & Print Sweep

- **Live GitHub & repository check (`dbourdeau/cyphersolver`, checked 2026-12-27):**
  - **Cat `#9170` (Wire 544):** Still `open` (`counted: true`) in `catalogue.json` and marked `not read` on David Oranchak's `cyphersolver-6254-radiogram` page (`1: 93 | 120 | 076/556 · 556/076 | not read`). Open **PR `#4531`** (`@joaocpst-code`, created `2026-12-27T22:12:08Z`, `targets/swet1921no544`, Zenodo DOI `10.5281/zenodo.25699393`) filed a single-witness solution from `p. 93` only. PR `#4531` did not locate `p. 40 upper`, consequently keeping `p. 93`'s `8 June 1921` date typo and 10 holes (`61/71 = 85.9%`). Accordingly, `#9170` is classified honestly as a **second-witness fuller reading & date correction (`first_break: false`)**, explicitly crediting `@joaocpst-code`'s PR `#4531` for the initial single-witness submission.
  - **Adjacent Wire `545` (`I.301.8.660/1` p. 40 lower, opener `20622`):** Already read on `main` by **`dbourdeau`** on 22 December 2026 in `research/hunt_2026-12-22/wbh_a/` (`held.json`, `README.md`, and `key_tests/swet/test_log.txt`, Order `005`, `315/315` pairs, score `1.165`) and covered by live open **PR `#4560`** (`@bdudout`, `2026-12-27T23:07:15Z`, `research/swet1921_caw660-1_2712/`, which also documents a second manuscript copy on `I.301.8.660/1` PDF pp. 137–139 in `frozen/545-second-copy-variants.txt`). Wire `545` is therefore **excluded from the claims of this packet (`first_break: false`)** and referenced solely as corroborating context on the same archival sheet (`p. 40`).
  - **Print check:** Neither *Documents of Soviet Foreign Policy IV* nor *Soviet–German Relations II* prints Wire `544`.
- **Upstream key credit & non-blindness disclosure:** Cat `#9170` uses unchanged frozen `targets/swet1921/key.tsv` (SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) and `decimal.txt` (credited to **Craig Vander Galien** and contributors in `dbourdeau/cyphersolver`), plus frozen 21-column Order `076` (`targets/kopp1921no313` & `targets/lutovinov1921no191`, PR `#3095`, `agp1p7` / David Oranchak). Because clear-text service headers name `Tschitscherin`, `Moskau`, `Lutowinoff`, `funkspruch nr 544`, `18 juni 1921`, and `swet`, this work is explicitly **not** blind to historical context; it is a **zero-DOF application of frozen upstream keys**.

---

## 2. Full 4x/600-DPI Paleographic Audit & Witness Collation (`#9170`)

### 2.1 `p. 40 upper` (`L. 313`) vs `p. 93` (`L 328`)
- **Date resolution:** `p. 40 upper` clearly types `Funkspruch nr 544 v 18 juni[xxx] 1921 swet .-` (received `21/6 godz. 0900`, signed `Lutowinoff .- / przyjal telegrafista chor. Hessel .-`), settling the catalogue's explicit doubt over `p. 93`'s `08 juni 1921` (serial `506` was already sent on `11 June`). The physically adjacent continuation Wire `545` immediately beneath it on `p. 40 lower` carries the same `18 juni 1921` date header (`funkspruch nr.545 v 18 juni 1921 swet .-`), independently corroborating `18 June 1921`.
- **Framing & radio repeat:** Both Polish interceptors recorded an operator radio repeat immediately after counter `00050`:
  - `p. 93` repeated **5 groups** (`00177 87300 20408 12801 23815` -> `00177 83300 20408 12801 23815`, introducing `83300` in the second pass) AND dropped 1 group (`04249`) between `76004` and `76315`, while overstriking `69106` into 4 printed columns (`6106`).
  - `p. 40 upper` repeated **6 groups verbatim** (`00177 87300 20408 12801 23815 10931` twice) and preserved `69106` and `04249` intact.
  - After removing the radio repeat (`6` groups on `p. 40`; `5` groups on `p. 93` + restoring `04249`), all four counters (`00025, 00050, 00075, 00100`) align to exact SWET indices `[25, 51, 77, 103]`, yielding `116` body groups, `early = 15116 00096 -> 076 / 556`, `late = 25316 19176 -> 556 / 076`, and `556` payload digits (`278` dinomes).
- **Special bare-ink features on `p. 40 upper`:**
  - `L02`: Five groups (`24110 24609 21857 24994 94080`) skipped during initial typing were inserted in neat violet ink above the line with a vertical insertion caret between `49914` and `81253`; all 5 match `p. 93` digit-for-digit.
  - `L03 g5`: Violet-ink `9` corrects typed digit 4 in `54594` (matching `p. 93`).
  - `L05–L07`: Purple ribbon replaces black ribbon at `00050`; four cancelled false starts (`12` at L06 margin, `6088` before `60898`, `64` after `70998`, `05` after `01001`) are crossed out cleanly on the sheet.
  - `L09 g3` (`04249`): At 600 DPI, every digit of `04249` is sharp and unambiguous — in particular digit 3 is a crisp `2` (compare adjacent `3` in `76315` and `32141`), proving `p151 = 92 = ч` (`чродаваться` for `продаваться`, `93 = п`) is a genuine single-digit transmission slip.
  - `L11 g6`: `p. 40 upper` types `0000 .-` (4 zeros) vs `p. 93` `00000` (5 zeros); because payload digit `#556` is the 1st digit (`0`) of the terminal group, both yield the exact same 556-digit stream.
- **Exact 8-position diff log (`p. 40 upper` dedup vs `p. 93` aligned, `121` groups):**
  1. `aligned 23 (b22)`: `19068` (`p. 40`) vs `19058` (`p. 93`) — `p. 40` restores `68=щ` in `меховщики` (fixes `меховваики`).
  2. `aligned 29 (b27)`: `57476` (`p. 40`) vs `57478` (`p. 93`) — `p. 40` restores `63=че` in `вчера` (fixes `вгара`).
  3. `aligned 33 (b31)`: `69106` (`p. 40`) vs `6106` (`p. 93`) — `p. 40` restores 5-digit group & digit 2 (`9`) for `p151`.
  4. `aligned 43 (b41)`: `18529` (`p. 40`) vs `28529` (`p. 93`) — `p. 40` restores `12=с` in `переписки` (fixes `перепивоки`).
  5. `aligned 85 (b81)`: `33194` (`p. 40`) vs `33184` (`p. 93`) — `p. 93` restores `58=ва` in `наше два` (fixes `наше дть`).
  6. `aligned 91 (b87)`: `62821` (`p. 40`) vs `62921` (`p. 93`) — `p. 40` restores `38=ро` in `шифровка` (fixes `шифдовка`).
  7. `aligned 93 (b89)`: `04249` (`p. 40`) vs *(dropped)* (`p. 93`) — `p. 40` restores all 5 pairs: `p130=е` (`поездке`), `p141=в` (`указав`), `p151=ч` (`чродаваться`), `p162=е` (`границей`), `p172=х` (`аукционах`).
  8. `aligned 120 (b115)`: `0000` (`p. 40`) vs `00000` (`p. 93`) — terminal fill length only; identical payload digit `#556` (`0`).

### 2.2 Corroborating Historical Context on `p. 40 lower` (Adjacent Wire 545 — Prior Art in `wbh_a` & PR `#4560`)
Immediately below Wire `544` on `I.301.8.660/1` PDF p. 40 sits `funkspruch nr.545 v 18 juni 1921 swet .-` (opener `20622`, `005/630 · 630/005`, same clerk `chor. Hessel`, wire signature `Lutowinoff`), already read on `main` in `research/hunt_2026-12-22/wbh_a/` (`dbourdeau`) and covered by live open **PR `#4560`** (`@bdudout`, also collating a second copy on `I.301.8.660/1` pp. 137–139). Its opening (`прод. нр. пять четыре четыре`, "Continuation of Nr. 544") and signature (`номер сто пятьдесят два тире а. Стомоняков.`) corroborate three points about Cat `#9170`:
1. The date is confirmed as **`18 June 1921`** (refuting `p. 93`'s `08 juni 1921` typo).
2. `#9170`'s ending `продслед` ("to be continued") links directly to the Leipzig fur auction continuation in Wire `545`.
3. The actual author of the combined dispatch is **Boris Stomonyakov** (head of the Soviet Trade Mission in Berlin, internal serial `152-a`, matching his consecutive June 1921 sequence `152-a` [18 June], `157-a` [20 June, `#9171`], `159-a` [21 June, `#9152`]), transmitting under Lutovinov's wire signature to Deputy Foreign Trade Commissar Andrei Lezhava with copy to Ignaty Yakubovich.

---

## 3. Word-by-Word Audit, Reading & Historical Context (`#9170`)

### 3.1 Exact Word Counts (`CONTRIBUTING.md` Criterion)
Cat `#9170` segments cleanly into **`70` words** (verified by exact letter-stream concatenation parity against the unedited decode; SWET Russian has no separate `й`, representing it systematically as `и`):
- **Cat `#9170` (`p. 93` single-witness, benchmark vs PR `#4531`):** `60/70` (`85.7%`, 10 holes: `лежавы`, `шифдовка`, `перепивоки`, `поездк?`, `указа?`, `?родаваться`, `границ?и`, `аукциона?`, `вгара`, `меховваики`).
- **Cat `#9170` (`p. 40` upper single-witness, bare `33194`):** `67/70` (`95.7%`, 3 non-verbatim: `лежавы`, `дть`, `чродаваться`).
- **Cat `#9170` (collated `p. 40 + p. 93`, `33184`):** **`68/70` (`97.1%`)** strict verbatim (`2` conservative holes: `лежавы` [telegraphic genitive `[для] Лежавы` or dative `Лежаве`] and `чродаваться` [1-digit wire slip `04249[3]=2` vs `3`]); `69/70` (`98.6%`) counting telegraphic genitive `лежавы`; **`70/70` (`100.0%`)** under `CONTRIBUTING.md`'s 1-digit-slip rule.

### 3.2 Raw Unedited Decode & Translation
- **`#9170` collated raw decode:**
  `лежавы"копия"якубовичу"нашедвачетыремаяномердевятьнольдевятьишифровкадвашестьмаянр.стосемнадцатьтиреанаоснованиипереговоровс"красиным"в"берлине"ипоследующеиперепискимыотказалимеховщикампоездке"москву"указавчтомехабудутчродаватьсязаграницеинааукционахичтопредварительныиосмотрвроссииизлишенибопробныепартиинашихмеховужеприбываютгерманию.последолгихпереговороввчерамеховщикисамиотказалисьпоездки.продслед`
- **`#9170` Russian / English:**
  > Лежавы [Лежаве]. «Копия» «Якубовичу». Наше два четыре мая номер девять ноль девять и шифровка два шесть мая нр. сто семнадцать тире а. На основании переговоров с «Красиным» в «Берлине» и последующей переписки мы отказали меховщикам [в] поездке [в] «Москву», указав, что меха будут [п]родаваться за границей на аукционах и что предварительный осмотр в России излишен, ибо пробные партии наших мехов уже прибывают [в] Германию. После долгих переговоров вчера меховщики сами отказались [от] поездки. Прод[олжение] след[ует].
  >
  > *For Lezhava. Copy to Yakubovich. Re our [telegram of] 24 May No. 909 and ciphergram of 26 May Nr. 117-a. On the basis of negotiations with Krasin in Berlin and subsequent correspondence, we refused the furriers a trip to Moscow, pointing out that the furs will be sold abroad at auctions and that preliminary inspection in Russia is superfluous, as trial shipments of our furs are already arriving in Germany. After lengthy negotiations yesterday, the furriers themselves abandoned the trip. To be continued.*

---

## 4. Key Attestation & Zero-DOF Null-Control Summary (`#9170`)

- **Active dinome table (`key.tsv`, 0 unused):** **`81` active dinomes** in Cat `#9170` (`p. 40` single-witness and `p. 40 + p. 93` collated share the exact same 81 active dinomes, summing to `278` pairs) = **`55` attested `>= 2x` + `26` singletons (`1x`)**. Nineteen dinomes of frozen `targets/swet1921/key.tsv` (`00, 13, 17, 30, 31, 32, 41, 42, 44, 60, 61, 62, 65, 67, 75, 83, 85, 95, 96`) do not appear in `#9170` and are omitted from `key.tsv`. Transposition columns: `21/21` columns of Order `076` attested `26–27x`.
- **Full `N = 5,000` null-control results (0 DOF; all 3 `#9170` variants `#1 / 78` bank orders, `0/210` improving 2-opt swaps, `0/5000` exceedances everywhere, forward re-encryption round-trip `reenc == stream` verified exact):**

| Variant (`#9170`, Order `076`) | Frozen DVP+Contact (`Ctrl 1a`) | Frozen DVP+Contact (`Ctrl 1b` Pair Perm) | Disjoint DVP 4-gram LM (`Ctrl 1a`) | Standalone Stdlib Pair+Contact (`Ctrl 1a`) |
|---|---|---|---|---|
| **`p. 93` aligned (PR `#4531` benchmark)** | `+1.0230` vs `-1.7793 +/- 0.1195` (`z = +23.44`) | `vs -1.8085 +/- 0.1669` (`z = +16.97`) | `-2.2947` vs `-4.1746 +/- 0.1253` (`z = +15.00`) | `+0.4791` vs `-0.6261 +/- 0.0620` (`z = +17.83`) |
| **`p. 40` upper single-witness** | `+1.0601` vs `-1.8555 +/- 0.1214` (`z = +24.02`) | `vs -1.8801 +/- 0.1725` (`z = +17.04`) | `-2.2796` vs `-4.2117 +/- 0.1247` (`z = +15.50`) | `+0.4969` vs `-0.6442 +/- 0.0621` (`z = +18.37`) |
| **Collated `p. 40 + p. 93`** | `+1.0860` vs `-1.8573 +/- 0.1225` (`z = +24.03`) | `vs -1.8803 +/- 0.1729` (`z = +17.15`) | `-2.2548` vs `-4.2128 +/- 0.1256` (`z = +15.59`) | `+0.5105` vs `-0.6438 +/- 0.0625` (`z = +18.48`) |

All framing checks, exact witness diffs, raw decodes, forward re-encryption round-trips (`reenc == stream`), active key attestation counts (`81 = 55 >=2x + 26 1x`, `0` unused), inline `<details>` TSV parity checks, and standalone stdlib null controls are reproduced offline by `python -B verify_cat9170.py`.
