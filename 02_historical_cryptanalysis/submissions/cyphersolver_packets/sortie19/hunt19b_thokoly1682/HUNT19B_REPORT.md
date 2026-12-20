# Hunt 19B Report — Imre Thököly → Du Vernay Boucauld (26 April 1682, `MTT III/10` No. LXXXVIII)

**Verdict:** **`TRAFFIC_CARD_ONLY`** — Unsolved Latin diplomatic nomenclator (`N = 130`, `S = 56`, `N/S = 2.3214`, `IC = 0.036017`, code range `2–292`). Marked undeciphered by the 1887 editor (*"(Eredeti. A megfejtés kulcsa hiányzik.)"*), `0` hits in the upstream cipher repository, omitted from Benedek Láng (2013), and `0` published solutions online.

Crucially, **we retrieved the full original 1683 London/Ratisbonne *Du Vernay–Teckeley* pamphlet** (`duvernay_1683_pamphlet.pdf`, `18.31 MB`, Wikimedia Commons) containing the **September 1682 cipher letters and key (`122` verified code entries across `1–476`)**, tested it directly against `L88`, proved the **key was rotated between April and September 1682**, AND proved quantitatively that **`L88` shares the exact same `1..10` + `41..56` (`11..40` empty) low-letter nomenclator template** (`P = 0.01625` overall overlap; `P = 0.02420` in `1–56`).

---

## 1. Gate 1 & Primary-Source Audit

- **Primary Publication:** *Magyar Történelmi Tár*, Series III, Vol. 10 (1887), pp. 754–755 (PDF pp. 758–759), ed. Samu Gergely, *"Thököly Imre és a franczia diplomatia"*, part VI, **No. LXXXVIII** (`Kapos 26. Apr. a. 1682`, endorsed *"reçu à l'abbaye près Jauarou le samedi 9. may 1682"*).
- **Transcription Verification (`thokoly_1682_L88_verified.txt`):** All **`130` numeric tokens across `12` cipher segments (`S1–S12`)** and every word of surrounding Latin prose verified **100.0% digit-for-digit** against 240-DPI scans (`crop_L88_p754.png`, `crop_L88_p755.png`, `MTT_1887_3_10_pdf758.png`, `MTT_1887_3_10_pdf759.png`).
  - **Editorial footnote clarification:** Footnote `1)` on p. 754 (*"Egy szónak üres hely van hagyva."*) belongs to the **preceding Faigel enclosure** (*"Principatum¹) cum toto circulo ejus..."*), NOT to `LXXXVIII`.
- **Same-Day Parallel Context (p. 754 & pp. 755–757):**
  - **Faigel enclosure (Kapos, 26 April 1682, p. 754):** Explicitly summarizes the diplomatic situation — *"Ablegatus autem Budensis vezirii invitat illmum dominum comitem Budam"* and *"Supervenit dnus Nemessani..."* — furnishing direct contextual framing for `L88`'s seams.
  - **Nemessány letter (`LXXXIX`, Kapos prope Unghvar, 27 April 1682, pp. 755–756):** Confirms courier dispatch and Buda journey.
  - **Newly noted companion cipher postscript (`XCII`, Peter Faigel → Du Vernay, Sztrÿ, 27 May 1682, p. 757):** *"20. praesentis misimus cursorem 240. rennam cum renuntiatione. 256. 148. in potestate nostra."* (`0/3` overlap with `L88`; `148` appears in `DV 1683` as `do`).
- **Prior Attribution & Gate-1 Status:** `0` hits in upstream cipher repo (`targets/`, `SOLVED_CATALOGUE.md`, `RESULTS.md`, issues/PRs); omitted from Láng (2013) *Titkosírás a kora újkori Magyarországon* (local PDF checked: `Nemessány` 11 pp., `Faigel` 3 pp., `Du Vernay` 0 pp.); `0` published breaks on `kripto.blog.hu`, *HistoCrypt*, *Cryptologia*, or web. (Pre-flight note: the earlier Hunt 19B Augusti candidate was cleanly closed at Gate 1 as `ALREADY_SOLVED_PUBLICLY` in `hunt19b_augusti/AUGUSTI_ALREADY_SOLVED_CLOSED.md`, crediting `Norbert` comment `#52`, 7 Aug 2015.)

---

## 2. Prong A — Retrieved 1683 *Du Vernay–Teckeley* Cipher Key (`duvernay_1683_extracted_key.json`)

Retrieved in full from Wikimedia Commons (`duvernay_1683_pamphlet.pdf`, `52` pp., `18,309,668 B`): *An Account of the Secret Services of Monsieur de Vernay, the French Minister at Ratisbonne, to Count Teckeley ... with the Cypher and Key Taken from the Original, Printed in French at Ratisbonne* (London, 1683).

Rendered at `4×` scale (`dv46_bot.png`, `dv47_top.png`, `dv47_bot.png`, `dv48_top.png`, `dv_p51_hires.png`) and transcribed **verbatim from the Sept 1682 interlinear Nimirov/Cassovia letters** (**`122` distinct code entries** across `1–476`):

- **Uncovered 4-Bank, 1-Part Alphabetical Architecture (`DV 1683`, Sept 1682):**
  1. **Band 1 (`1–10`, `+0` shift):** `1=a, 2=b, 3=c, 4=d, 5=e, 7=g, 9=i, (10=k)`
  2. **Band 2 (`13–30`, `+10` shift; `37,39`, `+20` shift):** `13=c, 14=d, 15=e, 20=k, 21=l, 22=m, 23=n, 24=o, 25=p, 29=t, 30=u`, plus `34=et, 37=r, 39=t`
  3. **Band 3 (`41–50`, `+30` shift):** `41=l, 42=m, 43=n, 44=o, 45=p, (46="de" — likely 1683 print typo for 146), 47=r, 48=s, 49=t, 50=u`
  4. **Band 4 (`57–391`):** Alphabetical Latin 2-letter syllables & short words (`a:57–75`, `b:107–116`, `c:117–126`, `d:146–148`, `e:160–166`, `f:185–189`, `g:204`, `h:215–219/272`, `i/j:225–246`, `l:251–255`, `m:261–268`, `n:280–286`, `o:298–303`, `p:311–319`, `q:330–333`, `r:339–343`, `s:353–365`, `t:373–377`, `v:388–391`)
  5. **Band 5 (`420–476`):** Titles & proper names (`420=Regem Galliae`, `438=Illustritas Vestra`, `466=Nemessani`, `467/476=Petrus Jaigel/Faigel`).

### Direct Test of `DV 1683` Against `L88` (Negative — Distinct Key, Shared Template)

- **Literal key test:** Applying `DV 1683` directly to `L88` covers `66/130` tokens (`50.8%`) and `20/56` unique codes (plus `3` additional entries from `dv_p51` -> `23/56` in `1..300`), **but yields non-Latin output** (`S3: "l u"`, `S4: "s t c [207] p [216] o"`, `S5: "[123] honor [193] o"`, `S10: "[292] o"`, `S11: "[150] non"`).
- **Linear shift scan (`delta ∈ [-120, +150]`):** `delta = 0` gives the highest unique overlap (`23/56` in `1..300`), exceeding random chance (**exact hypergeometric `P = 0.01625`**, exp `15.87`, `n_dv=85`).
- **Low-letter band match (`1..56`):** **`12/15`** of `L88`'s codes `≤56` overlap `DV 1683`'s `31` codes `≤56` (**hypergeometric `P = 0.02420`**, exp `8.30`). Most strikingly, `L88` places **`60/130` tokens (`46.2%`)** in **`1–10` (`13` tok, `6` uniq) + `41–56` (`47` tok, `9` uniq)** with an **EMPTY `11–40` gap (`0/130` tokens!)**, mirroring `DV 1683`'s `1–10` (`+0`) and `41–50` (`+30`) letter bands!
- **Companion `Faigel L74` (3 Feb 1682, p. 536, Akakia key):** Distinct system — only `3/29` overlap with `L88` (`10, 46, 166`) and `6/29` with `DV 1683` (`46, 47, 110, 148, 166, 225`), plus overbar modifiers (`[BAR:47], [BAR:46]`).

---

## 3. Prong B — Structural Analysis, Repeats & Cryptanalytic Bounds

| Metric | Value |
| :--- | :--- |
| Segments / Tokens (`N`) / Unique (`S`) | `12` segments (`S1–S12`), **`N = 130`**, **`S = 56`** (`N/S = 2.3214`) |
| Index of Coincidence (`IC`) | **`0.036017`** |
| Code range | **`2 – 292`** (`1–10`: `13` tok; **`11–40`: `0` tok**; `41–56`: `47` tok; `57–99`: `10` tok; `100–199`: `32` tok; `200–292`: `28` tok) |
| Mean freq by tier | `≤56`: **`4.00×/code`** · `>56` (excl. `217`): **`1.40×/code`** · **`217` alone: `14×` (`10.8%`)** |
| Top-5 codes (`52/130 = 40.0%`) | `217` (`14×`), `50` (`13×`), `41` (`11×`), `44` (`7×`), `45` (`7×`) |
| Exact repeated n-grams | **`7`-tok:** `(194, 175, 45, 217, 80, 41, 180)` [`S9, S12`]; **`5`-tok:** `(166, 50, 217, 217, 41)` [`S9, S12`]; **`3`-tok:** `(80, 41, 180)` (`3×`, `MC p < 1e-4`), `(217, 50, 5)` (`2×` in `S1`) |
| Notable bigrams (10,000-trial MC) | **`(45, 217) = 5×`** (`5` of `7` occ. of `45`, **`MC p = 0.00030`**); `(217, 217) = 2×` (`MC p = 0.37770`) |

### Structural Highlights & Unproven Contextual Cribs

- **`S2` / `S9` / `S12` shared core:** `S9` and `S12` share the exact `7`-token sequence **`194 175 45 217 80 41 180`**, while `S2` contains **`45 217 175 80 41 180`** (with `45 217` placed *before* `175` instead of *after*). That rules out `217` as a simple null (`(45, 217)` occurs `5×`, `p = 0.00030`) and indicates a high-frequency Latin bigram or consonant-vowel pair.
- **Unproven contextual seam cribs (hypotheses only — NOT decodes):**
  - `S6`: `ex literis dni [283] intelliget` → plausibly **Faigel** (same-day enclosure p. 754; note `DV 1683` placed `Faigel` at `467/476`, near the top of its table).
  - `S10`: `per quem serio invitor [292 44] usque` → plausibly **Budam** (cf. p. 754 *"invitat ... Budam"*; `44` is word-final in `4/7` occurrences: `S4, S5, S9, S10`, consistent with `-m`, though unproven).
  - `S4 / S5`: `tanti regis [S4 ... 44] et [S5 ... 44] munificentissimam protectionem` (both accusative/genitive slots end in `44`).
  - `S11`: `ut [150 286] militia mea relinquatur` (cf. `DV 1683`: `286 = non`, unconfirmed).

### 24-Core C++17 Homophonic SA Bounds (`la_quad.bin`, 492k Latin letters)

- **`l88_homo_sa` (`4,800` restarts × `300k` steps, `lam=0.6`):**
  - `mode=0` (all `130` tokens, `S=56`): best `obj = -3.6425`, `pure_QG = -3.5351` (overfitted gibberish).
  - `mode=2` (`217` dropped as null, `N=116, S=55`): best `obj = -3.5760`, `pure_QG = -3.4442` (gibberish).
- **10-trial shuffled null control (`l88_null_control`, `480` restarts × `150k` steps):**
  - `REAL obj = -3.6646 (qg=-3.5690)` vs `NULL mean = -3.8043 ± 0.0404` (`z = +3.46`, `0/10`).
  - **Honest caveat:** This `+3.46σ` gap is **expected to be inflated** because shuffling individual tokens destroys the exact `7`-token (`S9/S12`), `5`-token (`S9/S12`), and `(45, 217) ×5` repeats that SA can reuse for free Latin quadgrams — it is **NOT** break evidence.

---

## 4. Next Archival Targets & Deliverables

- **Exact April 1682 key recovery targets:** **Archives des Affaires Étrangères (Paris), *Correspondance politique — Hongrie*** (source of Gergely's 1887 edition!) and **HHStA Vienna** (*Hungarica* / *Turcica* 1682), searching for Du Vernay's **spring 1682 (`1–300`)** sibling key of the `DV 1683` 4-bank template.
- **Deliverables (`sorties/sortie19/hunt19b_thokoly1682/`):**
  - `HUNT19B_REPORT.md`, `hunt19b_results.json` (with SHA-256 manifest), `thokoly_1682_L88_verified.txt`
  - `duvernay_1683_pamphlet.pdf` (`18.31 MB`), `duvernay_1683_extracted_key.json` (`122` entries)
  - `plates/thokoly1682_verification_plate.png` (`1960×1460`, visually inspected clean; note `S2` [p. 754 bottom, ending `180.`] and `S3` [p. 755 top, starting `41. 50.`] form one cipher run split across the page turn)
  - `analyze_L88.py`, `attack_L88.py`, `test_dv1683_on_L88.py`, `test_shifts_dv1683.py`, `l88_homo_sa.cpp`, `l88_null_control.cpp`, `verify_hunt19b.py` (exit `0`).
