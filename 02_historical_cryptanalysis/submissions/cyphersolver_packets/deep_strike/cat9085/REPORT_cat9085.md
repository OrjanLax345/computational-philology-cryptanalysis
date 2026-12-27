# Technical Cryptanalysis & Archival Forensic Report — Catalogue #9085 (SWET 1921 Wire 301, 27 April 1921)

**Attribution:** Google Gemini (via Google Antigravity)
**Target:** Catalogue `#9085` — CAW-WBH, NDWP Division II, `I.301.8.660/4`, PDF pp. 57–58 (fols. `VII. 476` – `VIII. 477`, blue pencil `3264`), *Stała Stacja Radiotelegraficzna Toruń*, Berlin relay `406`, Funkspruch `301`, 27 April 1921, Viktor Kopp → Georgy Chicherin.
**Verdict:** **`DECODED_FIRST_BREAK`** (`first_break: true` on Cat `#9085`; zero fitted key parameters using frozen `targets/swet1921/key.tsv` and frozen `targets/swet1921/pool.tsv` Order `045`, indicator family `045/046`; offline Frozen SWET Table `z = +26.44` Ctrl 1a / `+26.71` Ctrl 1b, offline disjoint DVP 4-gram LM `z = +15.78` / `+16.26`, live `verify_cat9085.py` stdlib dinome-LL `real = +0.2661`, `z = +11.67` / `+12.59`, `0 / 5,000` everywhere).

---

## 1. Prior-Art, Openness & Witness Audit

1. **Live `dbourdeau/cyphersolver` check (27 December 2026):**
   - `catalogue.json`: `id: 9085`, `counted: true`, `cls: "C"`, `verdict: "open"`.
   - `SOLVED_CATALOGUE.md`: `0` occurrences of `9085`.
   - `targets/`: `0` entries for `#9085` or wire `301` of 27 April 1921.
   - GitHub Issues & PRs: `0` solution issues/PRs for `#9085` (only unrelated closed issue `#4291` where `9085` is a 4-digit SALAMBO code group; `#9085` was skipped by closed PR `#3097`).
2. **David Oranchak's 21 December 2026 SWET sweep (`cyphersolver-6254-radiogram/#swetopen`):**
   - Listed as **`[no] not read`** (`pool 045`, `edit: D83`, `lm = -2.8622`, empty `note`, `reading`, and `en`).
   - Oranchak's sweep did correctly read sibling indicator-`046` wires `#9084` (wire `300`, 27 Apr 1921, `046/936`, `pool 045`, `-2.0021`), `#9050` (wire `578`, 29 Jun 1921, `046/910`, `pool 045` Latin table), and `#9155` (wire `559`, 23 Jun 2021, `pool 045`), which we credit explicitly.
3. **Published editions & second-witness sweep:**
   - Absent from *Documents of Soviet Foreign Policy* IV (docs. 60–66) and *Soviet–German Relations* II (docs. 185–186).
   - Swept all `8,122` `catalogue.json` records and neighboring pages `I.301.8.660/4` pp. 55–60 (`p. 55–57` upper = `#9084` wire `300`; `p. 59` = `#9086` wire `292` of 25 April): no second intercept witness of wire `301` exists.

---

## 2. Indicator System & Why Order `046` Maps to Frozen `pool 045`

- From the first 10 body groups (`L01g2..L02g2`, 3rd digits): `early = 3744611458` → `046/788` via frozen `targets/swet1921/decimal.txt`.
- From the penultimate two body groups (`L20g1..L20g2`): `late = 6899885736` → `788/046`.
- Early and late indicators match identically: **`046/788 · 788/046`**.
- In `targets/swet1921/indicators.tsv`, indicator `046` maps directly to frozen 26-column **`pool 045`** (`18 25 3 2 15 12 19 24 8 6 9 14 16 21 23 5 13 20 1 17 22 0 10 11 7 4`, source `P6334`, width `26`), exactly as established by merged wire `546` (`046/494 -> pool 045`) and `brodowski1921no578` (`#9050`, `046/910 -> pool 045`).
- Sweeping all `260` merged and bank SWET orders on `#9085` placed `RU:045` uniquely at `#1 / 260` (`+1.007489` vs `#2` `-1.428131`, margin `+2.4356`). Exhaustive 2-column swap testing (`325` pairs) found **`0` improving swaps**, confirming `#9085` uses unmodified frozen `pool 045` with zero fitted key parameters.

---

## 3. Exact Counter-Block Framing Proof (Why Automated `D83` Failed)

Counting the `165` handwritten tokens across the observed 25-group SWET check counters (`00050`, `00075`, `00100`, `00125`, `00150`):

| Segment | Observed Body Groups | Expected Body Groups | Diagnosis |
|---|---:|---:|---|
| Opener (`80426`) → `00050` | `45` (incl. `2372.` + `.....`) | `49` (`24` + missing `00025` + `25`) | **Missing 4 extra groups** (`5` lost groups total at `L03` dotted fadeout + 5th digit of `2372.`) |
| `00050` → `00075` | `25` | `25` | Exact |
| `00075` → `00100` | **`26`** | `25` | **1 extra spurious group**: `p58 L10g5 = 35067` (blend of `L10g4 = 30367` & `L10g6 = 35853`) |
| `00100` → `00125` | `25` | `25` | Exact |
| `00125` → `00150` | `25` | `25` | Exact |
| `00150` → end (`97800`) | `13` | `13` | Exact (`fill = 2` from trailing `00` in `97800`) |
| **Total aligned body** | **`162`** | **`162`** | `162×5 - 10 (early) - 10 (late) - 2 (fill) = 788` exact |

- **Column localization of the `L03` fadeout:** In a 788-digit stream of width 26 (`8` columns of height 31, `18` columns of height 30), `rank 3 = col 2` occupies `stream[91:122]`. The `L03` fadeout (`2372?` + `5×?????`) occupies `stream[94:120]`, lying **100% inside column 2**. Hence `25` of `26` columns are completely intact!
- **Uniqueness of dropping `L10g5 = 35067`:** Sweeping all `26` candidate drops in block `00075 → 00100` uniquely selects `drop_i = 9` (`L10g5 = 35067`), locking all `30` rows of column 21 (`R07..R11` from `L10g4 = 30367` → `поль[п]ра`, `боле[е]`, `дооко[н]чате`, `ения[ве]рси`, `неже[ла]я`; immediately followed by `R12..R16` from `L10g6 = 35853` → `кове[н]ско`, `зста[но]вить`, `лигу[на]ци`, `ан[г]лии`, `око[н]чате`).

---

## 4. Bare-Ink Visual Audit (`I.301.8.660/4` pp. 57–58)

Native-resolution JPEG objects extracted directly from the archived WBH scan (`I_301_8_660_4.pdf`):
- **PDF p. 57 (`114 0 obj`)**: `2573×4084` px, `946,669` bytes, SHA-256 `85bbe4345dbe741b3b09b822fb1bd3f7294de253322870170c2e5ddf45396d64`.
- **PDF p. 58 (`116 0 obj`)**: `2572×4081` px, `905,504` bytes, SHA-256 `31d76ff71d951d892597070d8d161829557a4ff2d3fbab5d45be74741711b671`.

All four visual corrections vs prior drafts (`L02g3 = 68691`, `L07g6 = 40343`, `L17g7 = 10381`, `L20g3 = 97800`) were verified on `3×` crops side-by-side against unambiguous same-line digits. Two genuinely obscured spots (`L11g9 = 6755?` margin overwrite, `L19g6 = 31?19` solid ink blot) remain masked as `?`, and all `12` crisp ink telegraph/encipherer slips (including two clean adjacent-digit transpositions: `L14g1 = 32282` [`32↔23`] and `L16g6–g7 = 41304 10905` [`41↔14`]) are preserved verbatim without silent repair.

---

## 5. Full 31-Row Mechanical Decode Grid (Strict Bare-Ink)

```text
R00: кароднмртринульн           | 98 38 91 23 24 03 14 03 01 23 11 72 23
R01: уль.ветомотношении         | 11 72 90 47 40 97 24 66 25 74 40 08 01
R02: миноделполучилоизри        | 20 25 77 07 33 07 11 92 01 60 18 03 01
R03: г?толькоголословноеу       | 45 ?1 97 72 36 55 60 12 60 47 25 40 11
R04: ве?ниечторижскоеп          | 96 ?0 08 40 92 97 03 01 73 12 36 40 93
R05: ра?всегдабылонеитраль      | 16 ?4 47 87 45 99 88 60 35 01 14 16 72
R06: р?впо"тспоре.ввиле         | 03 ?4 47 33 84 14 12 33 50 90 47 49 64
R07: во?комвопросепольпране     | 22 ?2 36 24 22 93 38 87 33 72 93 16 35
R08: с?лаетникакогоболеесер     | 12 ?7 17 30 08 98 36 55 28 64 40 87 03
R09: ь?знагошагадоокончате      | 78 ?0 15 48 55 41 83 39 46 36 23 44 06
R10: ль?горазрешенияверси       | 72 ?5 55 16 15 50 74 40 08 82 96 03 56
R11: ле??говопросанежелаяна     | 64 ?2 3? 55 22 93 38 19 35 37 17 82 48
R12: ча?емпротивоковенско       | 44 ?9 40 24 93 38 29 22 36 96 23 12 36
R13: и?кциивозстановить         | 01 ?1 69 21 01 01 22 15 12 65 25 49 59
R14: п?тивсебялигунаци          | 93 ?8 29 47 87 34 82 94 45 11 48 21 01
R15: и?преждевсегоанглии        | 01 ?1 93 50 73 77 47 87 55 67 45 94 01
R16: .?днакопслеокончате        | 90 ?6 91 48 36 93 12 64 46 36 23 44 06
R17: ль?горазрешенияверси       | 72 ?5 55 16 15 50 74 40 08 82 96 03 56
R18: ле?коговопросапольпраб     | 64 ?2 36 55 22 93 38 19 33 72 93 16 34
R19: у?тиметьсвободныер         | 11 ?7 14 01 10 59 12 22 28 91 02 40 03
R20: у??дляокончательно         | 11 ?0 ?1 91 07 82 46 36 23 44 06 72 25
R21: го?зрешениявилеосско       | 55 ?6 15 50 74 40 08 82 49 64 27 12 36
R22: го?просаемуприьтся         | 55 ?2 93 38 19 40 62 93 03 01 78 14 04
R23: п?ибетанутьксамосто        | 93 ?3 01 43 65 23 11 59 69 19 57 85 46
R24: во?льнымимужественным      | 22 ?6 72 02 24 01 62 37 85 96 23 02 24
R25: ша?мневзираянатобуде       | 41 ?3 24 35 47 15 01 16 82 48 97 71 77
R26: т?етоодобреновлондо        | 14 ?4 30 46 46 39 34 50 25 47 60 23 39
R27: не?женевеилириме.нает      | 35 ?4 37 35 96 01 94 03 01 10 90 48 30
R28: и?точкезрениястои          | 01 ?7 97 92 69 40 15 50 08 82 85 46 01
R29: чабельведеривитос.рае      | 44 43 72 96 77 03 01 49 97 12 90 16 40
R30: ласкии                     | 17 12 80 01
```

---

## 6. Statistical Controls (`N = 5,000`) & Sensitivity Analysis

| Metric | Strict Bare-Ink (`6755?`, `31?19` masked) | All 6 Contested Masked | Secondary (`L11g9 = 67556`) |
|---|---:|---:|---:|
| Offline Frozen SWET Table (`real`) | `+1.007489` | `+0.985839` | `+1.014079` |
| Offline Frozen SWET Table — Ctrl 1a (`5,000` random width-26 perms) | `z = +26.44` (`0/5000`, max `-1.3206`) | `z = +26.00` (`0/5000`) | `z = +26.52` (`0/5000`) |
| Offline Frozen SWET Table — Ctrl 1b (`5,000` shuffled CT, fixed mask) | `z = +26.71` (`0/5000`, max `-1.3606`) | `z = +26.80` (`0/5000`) | `z = +27.16` (`0/5000`) |
| Offline Pair+Contact (`real`) | `+0.515043` | `+0.501993` | `+0.518223` |
| Offline Pair+Contact (`Ctrl 1a` / `Ctrl 1b`) | `z = +20.03` / `+21.37` (`0/5000`) | `z = +19.68` / `+21.21` (`0/5000`) | `z = +20.09` / `+21.53` (`0/5000`) |
| Offline Disjoint DVP 4-gram LM (`real`, `win`) | `-2.204584` (`459`) | `-2.207057` (`444`) | `-2.199148` (`461`) |
| Offline Disjoint DVP 4-gram LM (`Ctrl 1a` / `Ctrl 1b`) | `z = +15.78` / `+16.26` (`0/5000`) | `z = +15.52` / `+16.16` (`0/5000`) | `z = +15.82` / `+16.42` (`0/5000`) |
| **Live `verify_cat9085.py` Stdlib Dinome-LL (`real`)** | **`+0.2661`** (`+0.266144`) | — *(strict bare-ink run live)* | — *(strict bare-ink run live)* |
| **Live `verify_cat9085.py` Stdlib Dinome-LL (`Ctrl 1a` / `Ctrl 1b`)** | **`z = +11.67` / `+12.59` (`0/5000`, max `-0.1628` / `-0.2022`)** | — | — |

- **Live standalone verifier stdout (`python -B verify_cat9085.py`):** `Live stdlib dinome-LL MC (N=5000): real=+0.2661 | Ctrl 1a z=+11.67 (0/5000) | Ctrl 1b z=+12.59 (0/5000)` (pure-stdlib dinome log-likelihood vs independent-digit null using frozen `train_N`, `seed=9085045`/`9085046`; clearly distinguished from the offline `Frozen SWET Table`, `Pair+Contact`, and `Disjoint DVP 4-gram LM` research-suite metrics above).

- **Dinome attestation (strict bare-ink):** `366/394` known dinomes (`28` masked); **`76` active frozen dinomes = `63` attested `>= 2×` + `13` singletons (`1×`)**; `24` frozen `targets/swet1921/key.tsv` entries absent from `#9085` omitted from `key.tsv` (`0` unused entries exported).
- **Word counts:** `65 / 98` (`66.3%`) verbatim exact overall; `65 / 72` (`90.3%`) verbatim exact across all `72` words outside the column-2 radio fadeout and `2` ink spots.

---

## 7. Cleaned Reading, Translation & Historical Notes

**Russian (editorial restorations in `[brackets]`):**
> [П]род[.] нмр три нуль нуль. В этом отношении Минодел получило из Риг[и] только голословное уве[ре]ние, что рижское пра[вительство] всегда было нейтраль[ным] в по[лли]тспоре. В виле[нс]ком вопросе польпра не с[де]лает никакого более серь[е]знаго шага до окончатель[но]го разрешения вер[хне]силе[зско]го вопроса, не желая нача[ти]ем противоковенской [а]кции возстановить п[ро]тив себя Лигу Наций [и] прежде всего Англии. [О]днако п[о]сле окончатель[но]го разрешения вер[хне]силе[зс]кого вопроса польпра бу[де]т иметь свободные ру[ки] [?] для окончательного [ра]зрешения виле[н]ского [во]проса; ему при[де]тся п[р]ибе[г]нуть к самосто[яте]льным и мужественным ша[га]м, невзирая на то, будет [ли] это одобрено в Лондоне[,] Женеве или Риме. На эт[ой] [же] точке зрения стои[т] Бельведер и Витос. Рае[в]ский.

**English:**
> Continuation of No. 300. In this respect the [Polish] Foreign Ministry received from Riga only an unsubstantiated assurance that the Riga government has always been neutral in the Polish-Lithuanian dispute. In the Vilna question the Polish government will not take any more serious step before the final settlement of the Upper Silesian question, not wishing by initiating an anti-Kovno action to turn the League of Nations and above all England against itself. However, after the final settlement of the Upper Silesian question the Polish government will have a free hand [?] for the final settlement of the Vilna question; it will have to resort to independent and courageous steps, regardless of whether this is approved in London, Geneva, or Rome. Belweder [Piłsudski] and Witos stand on this [same] point of view. Raevsky.

**Historical corroboration:**
1. **Direct sequel to Wire `300` (`#9084`, 27 April 1921):** Wire `300` ended with Poland seeking Latvian neutrality in the event of an acute conflict between Poland and Kovno following any breakdown of the Brussels Polish–Lithuanian talks (*«…чтобы в случае острого конфликта между Польшей и Ковной Латвия соблюдала нейтралитет. Прод. след.»*). Wire `301` immediately resumes (*«Прод. нмр три нуль нуль. В этом отношении Минодел получило из Риги только голословное уверение…»*).
2. **Upper Silesian & Vilna linkage (April 1921):** Following the 20 March 1921 Upper Silesia plebiscite and just days before the Third Silesian Uprising (2–3 May 1921), Warsaw (both the Belweder Palace under Chief of State Józef Piłsudski and Prime Minister Wincenty Witos) refrained from provoking the League of Nations and Britain over Vilna until Upper Silesia was settled, reserving freedom of unilateral action thereafter.
3. **Correspondent Raevsky (*Раевский*):** Independently attested signing Kopp's Berlin→Moscow wire `316` two days later (`#9200`, 29 April 1921, raw `раевсще.`), likewise reporting Polish Ministry intelligence.
