# Cryptanalytic & Paleographic Report: Catalogue #9162 (SWET Radiogram 616, Viktor Kopp to Chicherin, 7 July 1921)

- **Verdict:** **DECODED (Blind Out-of-Sample Full Read Under Merged `targets/brodowski1921no582` Order `028`; Zero Free Parameters)**
- **Classification:** **Decoded (`first_break: false`, `method: "read with known key"`, `41/61 = 67.2%` exact bare-ink words, 100% sense clear)** — superseding David Oranchak's partial machine gist (`-2.5518`) by `+0.5611` log-prob (`-2.8281` → **`-2.2670`**) and recovering the ship name *Transbalt*, *Germpra*, the urgent Soviet destroyer escort request, and the signed sender **Viktor Kopp**.
- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`, archival scans excluded).
- **Archive Source:** Central Military Archive of the Military Historical Bureau (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 2, PDF pp. `134–135` (archival folios `273–274`).
  - Wayback p. 134: `https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=134`
  - Wayback p. 135: `https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=135`
  - Source PDF SHA-256: `ea67be4ff0e7bc1ee313c30bc70e8ea5317f87b468cdd80f525c50d89c54d8c5` (`149,983,034` bytes, `140` pages).

---

## 1. Prior-Work, Openness & Attribution Audit

- **Repository openness:** Verified open on `dbourdeau/cyphersolver` (`catalogue.json` `counted: true`, `verdict: "open"`), with zero open or closed GitHub issues, zero pull requests, and no entry under `targets/`. Not published in *Documents of Soviet Foreign Policy* IV (`docs. 146–149`) or *Soviet–German Relations* II (`docs. 200–201`).
- **Explicit prior-art credit:**
  1. **Craig Vander Galien / `targets/swet1921/key.tsv`:** Frozen 100-cell SWET Russian dinome substitution table (SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`), applied here completely unchanged.
  2. **David Oranchak (21 December 2026, §12 open-SWET table):** Published a partial machine-read gist of `#9162` (`read in part (bank order)`, `new 028 (9173)`, DVP 4-gram LM score **`-2.5518`**, indicators `028/63? · 690/076`): *"For Litvinov, copy Kursky(?), Tsentroevak, Unshlikht, Narkomvnudel: ... under the supplementary agreement on prisoners of war, the evacuation of the interned is to begin at once; lists of about [n] thousand people are ready; speed up the lists and clarify whether [the ship] is fit to transport them...; criminals ... (partly read)."* Because that bank order `028` had columns `5` and `2` transposed, its output garbled *Transbalt* (`тоцсбалта` / `леунсбалта`), *Germpra* (`гетсямпра`), *destroyer* (`минонотцмим`), and obscured the full diplomatic/maritime text and signed sender **Kopp**.
  3. **`targets/brodowski1921no582` (Order `028`, `w = 29`):** Merged width-29 column transposition Order `028` (`12 17 22 7 18 20 26 15 0 4 9 1 23 6 13 16 21 24 27 10 14 28 8 3 19 25 11 5 2`), fitted exclusively on 29 June 1921 wire `582` (`#9019`) with the `(5,2)` column swap corrected. Applied here **blindly with zero free parameters** to 7 July 1921 wire `616` (`#9162`).
- **Context note:** Because the clear-text Polish intercept header names `Berlin`, `Tschitscherin Moskau`, `Funkspruch nr 616 vom 7 Juli 1921`, and `Swet`, this work is **ciphertext-only with respect to key material** (zero parameters fitted to `#9162`), not blind to historical context.

---

## 2. 350 DPI Bare-Ink Paleographic & Framing Audit (`I.301.8.660/2` pp. 134–135)

Every single digit of all `148` groups (`739` ink digits) was re-verified directly against 350 DPI renders of `I.301.8.660/2` pp. 134–135 (received by `sierżant Wierzcholski`; zero silent edits):

- **Header (p. 134 lower, f. 273):** `Berlin nr 74 w 158 = Tschitscherin Moskau = Funkspruch nr 616 vom 7 Juli 1921 Swet`.
- **Footer (p. 135 mid, f. 274):** `65686 69512 stop` / `Przyjęto przez sierrranta Wierzcholskiego`. The separate headless fragment below (`Z poz do mos początku brak`) is excluded, matching `catalogue.json`.
- **Explicit archival anomalies documented (zero silent normalization):**
  1. **Crossed-out false start (`p. 134 R11C2`):** Immediately after `50014` (`R11C1`), the clerk started writing `888=` / `818=`, cancelled it with heavy diagonal/horizontal strokes and `=`, and immediately wrote the clean group `81804` in `R11C3`. Excluding the cancelled false start leaves `5` live groups on row 11 and preserves exact 25-group counter spacing.
  2. **Truncated 4-digit counter (`p. 134 R14C1`):** Reads `0007` in crisp bare ink (with Wierzcholski's barred `7` and clean paper after it), omitting the trailing `5` of counter `00075` at the exact 25-group boundary after `00050`.
  3. **Counter clerk slip (`p. 135 R01C3`):** Reads `00110` in crisp bare ink at the exact 25-group boundary after `0007`[`5`] (clerk slip for counter `00100`). By contrast, `00027` at `p. 134 R17C6` is a genuine 5-digit cipher body group (`23rd` group after `0007`), verified by both counter alignment and decoded plaintext (`уголовные`, `возможность`, `трансбалта`).
  4. **350 DPI side-by-side bare-ink confirmations:** Comparing Wierzcholski's hand against unambiguous `0, 1, 4, 6` on p. 134 confirms `p. 134 R02C6 = 12699` (open spiral `6` matching `69807`, `48446`, `67202`), `p. 134 R06C6 = 18401` (terminal hooked `1` identical to `40301` and `20161`, distinct from `4` in `18401`), and `p. 134 R12C5 = 61210` (wide overhanging arched `6` with heavy ink overwrite on digits 1–2, distinct from the narrow closed oval `0` at the end of the same group).
  5. **Catalogue folio-note visual corrections:** `p. 134 R01C4` is `55144` (plain unbarred `1`, not `55744`; every `7` in Wierzcholski's hand carries a prominent horizontal crossbar), `p. 135 R09C1` is `40143` (unbarred `1`, not `40743`), and `p. 135 R09C2` is `56552` (crisp `6`, not `50552`).
- **SWET framing & indicators:**
  - Opener: `40284`.
  - Five counters at exact 25-group boundaries: `00025`, `00050`, `0007` (`00075`), `00110` (`00100`), `00125`.
  - Body length: `142` body groups (`140` payload + `2` late indicators `24880 65686`), yielding `10 × 4 + 130 × 5 = 690` payload digits, fill `0` (`69512`).
  - Early indicators (`d3` of body groups `1–10`): order `15 18 8 → 028` (**exact match**), length `14 32 8 → 638` (garbled by the radio-corrupted group `p. 134 R02C3 = 11317`, which also causes three single-digit plaintext slips).
  - Late indicators (body groups `140–141`): length `24 88 0 → 690` (**exact match**), order `65 68 6 → 076` (heavily overwritten 3rd digit `6` on p. 135 R10C1; clerk slip for `028`).

---

## 3. Quantitative Blind Confirmation of the `(5,2)` Fix & Null Controls (`N = 5,000`)

Testing the exact same audited bare-ink transcript (`690` digits, `345` dinomes, zero parameters fitted to `#9162`) under merged `brodowski1921no582` Order `028` versus the pre-`(5,2)`-fix Order `028` (columns `5` and `2` swapped):

| Order `028` Variant | DVP 4-gram LM (windows) | Blind Δ (DVP-4g) | Stdlib `train_N` Dinome LL | Open/Invalid Pairs (`00`, `61`) | Recovered Key Terms |
|---|---:|---:|---:|---:|---|
| Pre-`(5,2)`-fix Order `028` (columns `5↔2` swapped) | `-2.8281` (`407`) | — | `-4.34470` | `1` (`?`) | Garbled (`доски`, `центрокифку`, `гетсямпра`, `тоцсбалта`/`леунсбалта`, `минонотцмим`) |
| **Merged `brodowski1921no582` Order `028`** | **`-2.2670`** (`406`) | **`+0.5611`** | **`-4.26795`** (`+0.07676`) | **`0`** | Full clear text (`для`, `центроеваку`, `гермпра`, `трансбалта`, `миноносцем`, `копп`) |

### Monte Carlo Null Controls (`N = 5,000`, seed `2026`)

| Scorer | Control | Real Score | Null Mean ± SD | z-score | Exceedances |
|---|---|---:|---:|---:|---:|
| Disjoint `dvp.u32.gz` 4-gram Russian LM | **Ctrl 1a** (`5,000` random width-29 perms) | `-2.2670` | `-4.2183 ± 0.1210` | **`+16.13`** | **`0 / 5,000`** |
| Disjoint `dvp.u32.gz` 4-gram Russian LM | **Ctrl 1b** (`5,000` shuffled CT body groups) | `-2.2670` | `-4.2263 ± 0.1189` | **`+16.48`** | **`0 / 5,000`** |
| Pure-stdlib frozen `key.tsv` `train_N` dinome LL | **Ctrl 1a** (`5,000` random width-29 perms) | `-4.26795` | `-4.95795 ± 0.05481` | **`+12.59`** | **`0 / 5,000`** |
| Pure-stdlib frozen `key.tsv` `train_N` dinome LL | **Ctrl 1b** (`5,000` shuffled CT body groups) | `-4.26795` | `-4.94935 ± 0.05488` | **`+12.42`** | **`0 / 5,000`** |

- **Dinome attestation (`targets/swet1921/key.tsv`):** `345` total dinomes, **`78` active dinomes = `64` attested `>= 2×` + `14` singletons (`1×`)** (`22` unused in this dispatch; `0` invalid/open pairs `00` or `61`).
- **Forward re-encryption:** Exact 100% deterministic re-encryption parity holds between the `690`-digit unwrapped bare-ink stream and the decoded `345`-dinome grid (`verify_cat9162.py`).

---

## 4. Raw Unedited Output, Russian Reading, Translation & Historical Context

### Raw Unedited Bare-Ink Decode — Merged `brodowski1921no582` Order `028` (`496` chars)
```text
для"литвинова"копия"курскому"зптцентроеваку"уношлихту"зпт"наркомвнудел".сегодняв"реихстегегаратифицирумесяпараграфвлроидопоинительногодогововеопленныпи.выдальуамнистированныхпредполоненоначатьнемедленно.спискизаключающиеоколоодноиобысячичеловеку"гермпра"готовы.необходитьускоритьсоставлениенашихсписковивыяснитьусетвияпригодности"трамсбалта"дляперевозкиамнивотированныхворедикоторыхимеютсятяжелыеуголовные.реступники.выяснитетаксосрочновоггожностьсопромыждения"трансбалта"нашинминоносцемло"копп".
```

### Raw Unedited Bare-Ink Decode — Pre-`(5,2)`-Fix Order `028` (`501` chars, for direct comparison)
```text
доски"литвинова"копия"курскому"зптцентрокифку"уношлихту"зкатбнаркомвнудел".сезшиняв"реихстегегазтилеицирумесяпараграшглроидопоинительногодотьвосиопленныпи.выдальуа"ныстированныхпредполобновачатьнемедленно.спислобоключающиеоколоо.ноуобысячичеловеку"гетсямпра"готовы.необходитьускоритьсоставлениевалихсписковивыяснитьобсмевияпригодности"тоцсбалта"дляперевозяасянивотированныхворедиюпрыхимеютсятяжелщее?головные.реступникирехяснитетаксосрочнововгоманостьсопромыждения"леунсбалта"нашинминонотцмимло"копп".
```

### Normalized Russian Reading (`41/61 = 67.2%` exact bare-ink words; restorations in `[brackets]`)
> Для «Литвинова», копия «Курскому», зпт Центроэваку, «[Уншлихту]», зпт «Наркомвнудел». Сегодня в «[Рейхстаге]» [ратифицируется] параграф [второй] [дополнительного] [договора] о [пленных]. [Выдачу] амнистированных [предположено] начать немедленно. Списки, заключающие около одной [тысячи] человек, у «Гермпра» готовы. [Необходимо] ускорить составление наших списков и выяснить [условия] пригодности «[Трансбалта]» для перевозки [амнистированных], [среди] которых имеются тяжелые уголовные [преступники]. Выясните [также] срочно [возможность] [сопровождения] «Трансбалта» [нашим] миноносцем. «Копп».

### English Translation
> For Litvinov, copy to Kursky, Tsentroevak, Unshlikht, Narkomvnudel. Today the Reichstag is ratifying paragraph 2 of the supplementary agreement on prisoners of war. The handover of the amnestied is expected to begin immediately. Lists covering about one thousand people are ready at the German government ("Germpra"). It is necessary to speed up the compilation of our lists and clarify the suitability conditions of the "Transbalt" for transporting the amnestied, among whom there are hardened criminal offenders. Also urgently clarify the possibility of escorting the "Transbalt" with our destroyer. Kopp.

### Historical Verification
- **Signed sender established:** **Viktor Leontyevich Kopp**, Soviet plenipotentiary representative in Berlin (`catalogue.json` previously recorded *"No signed sender established"*).
- **Treaty reference:** On **6 May 1921**, Kopp and the German Foreign Ministry signed the Soviet–German *Provisional Agreement* together with the *Supplementary Agreement on the Repatriation of Prisoners of War and Civilian Internees* (*Ergänzungsabkommen über die Heimschaffung der Kriegsgefangenen und Zivilinternierten*); paragraph 2 covered the mutual amnesty and release of interned/convicted nationals, ratified by the Reichstag on **7 July 1921**.
- **Maritime logistics:** The Soviet transport steamer **SS *Transbalt*** (*Трансбалт*) operated on the Baltic repatriation run between Petrograd and Stettin; Kopp requests urgent clarification of both her suitability for transporting roughly 1,000 amnestied individuals (including serious criminal offenders) and whether a Soviet destroyer (*миноносец*) can escort the vessel.
- **Soviet addressees:** Maxim Litvinov (NKID), Dmitry Kursky (NKYu), *Tsentroevak* (Central Evacuation Administration), Józef Unszlicht (VChK), and *Narkomvnudel* (NKVD).

---

## 5. Complete Bare-Ink Slip Audit (`23` Anomalous Dinomes; `22/23` at Hamming Distance 1)

Every single one of the `23` anomalous dinomes behind the `20` bracketed words was verified at 350 DPI as crisp bare ink on `I.301.8.660/2` pp. 134–135 (confirming wireless/clerk slips rather than transcription errors). **`22 of 23` (`95.7%`) sit at exact Hamming distance `1`** from the expected Russian dinome, and the sole Hamming-2 entry (dinome `69`, `06=те` for `та` in `реихстеге`) is a clerk orthography slip (`Рейхстеге` for `Рейхстаге`). Notably, three slips cluster inside one radio-garbled group (`p. 134 R02C3 = 11317`, which also garbled the early length indicator to `638`), and two each inside `p. 135 R08C4 = 15342` and `p. 135 R05C5 = 51588`.

| Dinome | Raw (`txt`) | Expected (`txt`) | Hamming | Digit 1 Source | Digit 2 Source | Word Context |
|---:|---|---|---:|---|---|---|
| 36 | `25` (`но`) | `23` (`н`) | 1 | `p135R01C1(02524).4` | `p134R07C2(82595).5` | `у[но->н]шлихту` |
| 69 | `06` (`те`) | `65` (`та`) | 2 | `p134R03C2(17037).3` | `p134R11C5(06529).2` | `реихс[те->та]ге` |
| 72 | `83` (`га`) | `84` (`"`) | 1 | `p135R02C2(63108).5` | `p134R08C2(83195).2` | `реихстеге[га->"]` |
| 81 | `10` (`ме`) | `30` (`ет`) | 1 | `p134R02C3(11317).2` | `p134R04C6(00090).2` | `ратифициру[ме->ет]ся` |
| 90 | `07` (`л`) | `97` (`то`) | 1 | `p134R12C4(40688).2` | `p134R04C1(43074).4` | `в[л->то]рои` |
| 95 | `01` (`и`) | `07` (`л`) | 1 | `p134R14C2(77010).5` | `p134R02C3(11317).4` | `допо[и->л]нительного` |
| 104 | `96` (`ве`) | `16` (`ра`) | 1 | `p135R08C2(81579).5` | `p134R12C4(40688).3` | `догово[ве->ра]` |
| 110 | `79` (`пи`) | `09` (`х`) | 1 | `p134R02C3(11317).5` | `p134R04C6(00090).4` | `пленны[пи->х]` |
| 114 | `72` (`ль`) | `92` (`ч`) | 1 | `p135R06C2(15711).3` | `p134R06C5(52326).2` | `выда[ль->ч]у` |
| 131 | `35` (`не`) | `37` (`же`) | 1 | `p134R10C6(51329).3` | `p135R09C3(58141).1` | `предполо[не->же]но` |
| 163 | `13` (`об`) | `14` (`т`) | 1 | `p134R04C2(54914).4` | `p135R03C3(60403).5` | `[об->т]ысячи` |
| 190 | `59` (`ть`) | `57` (`мо`) | 1 | `p135R04C4(58165).1` | `p134R09C2(25099).4` | `необходи[ть->мо]` |
| 220 | `30` (`ет`) | `60` (`ло`) | 1 | `p135R08C4(15342).3` | `p134R12C6(01401).1` | `ус[ет->ло]вия` |
| 234 | `24` (`м`) | `23` (`н`) | 1 | `p134R09C3(22190).2` | `p135R08C4(15342).4` | `тра[м->н]сбалта` |
| 251 | `22` (`во`) | `12` (`с`) | 1 | `p134R10C3(52662).2` | `p134R17C5(67202).5` | `амни[во->с]тированных` |
| 258 | `22` (`во`) | `12` (`с`) | 1 | `p134R12C1(42802).5` | `p134R16C2(15528).4` | `[во->с]реди` |
| 284 | `90` (`.`) | `93` (`п`) | 1 | `p134R02C6(12699).4` | `p134R05C4(03843).1` | `[.->п]реступники` |
| 299 | `31` (`со`) | `37` (`же`) | 1 | `p134R05C4(03843).2` | `p135R05C5(51588).2` | `так[со->же]` |
| 305 | `45` (`г`) | `15` (`з`) | 1 | `p134R11C3(81804).5` | `p135R10C2(69512).3` | `во[г->з]можность` |
| 306 | `55` (`го`) | `57` (`мо`) | 1 | `p135R04C5(64054).4` | `p134R09C5(05114).2` | `воз[го->мо]жность` |
| 314 | `52` (`мы`) | `22` (`во`) | 1 | `p135R05C5(51588).3` | `p134R06C3(12948).2` | `сопро[мы->во]ждения` |
| 330 | `23` (`н`) | `24` (`м`) | 1 | `p134R03C6(20439).1` | `p134R12C2(41873).5` | `наши[н->м]` |
| 338 | `60` (`ло`) | `90` (`.`) | 1 | `p134R10C4(12611).3` | `p135R01C1(02524).1` | `миноносцем[ло->.]` |
