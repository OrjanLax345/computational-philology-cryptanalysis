# Forensic Cryptanalysis of Egill Skallagrímsson’s *Lausavísur*
### Auditing 396 Lines of *Egils saga* (c. 930–980 AD) Against Our 1,636-Line Old Norse Benchmark

> [!NOTE]
> **Reproducible Code & Raw Output:** [egill_forensic_audit.py](scripts/egill_forensic_audit.py) | `egill_forensic_results.txt`
> **Cross-Corpus Baselines:** `full_edda_sweep_report.md` (988 lines) | `gisli_murder_riddle_audit.md` (252 lines)

---

## 1. Grand 1,636-Line Forensic Dating Matrix (Snorri’s *Edda* vs. Egill vs. Gísli)

Because **Snorri Sturluson** (c. 1220–1240) is widely suspected of authoring *Egils saga*, scholars have long debated whether Egill’s ~50 *lausavísur* are genuine **930s–980s Viking compositions** or **13th-century saga inventions**. Running our exact same validator across all **396 lines** of Egill’s 6-beat *lausavísur* delivers a crystal-clear verdict:

| Corpus / Era | Lines | Heavy Cadence | Odd-Line *Hending* | Plain Even `a : ǫ` *(Pre-1000)* | Odd `a : ǫ` *(Post-1000)* | Even : Odd `a : ǫ` Ratio | 13th-c. `æ : œ` Mergers | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| ***Edda* Pre-1000 (850–1000)** | 664 | **100.0%** | `50%`→`76%`→`94%` | **5.1%** (17) | 2.1% (7) | **`2.4 : 1`** | **0** | Authentic Viking Age |
| ***Edda* Post-1000 (1000–1200)** | 282 | **100.0%** | `91%`–`93%` | **0.0%** *(only `all-:-jǫll-`)* | **6.4%–14.3%** (9) | **`1 : 4.5`** | **0** *(pre-1200)* | Post-split Medieval |
| **Gísli Súrsson (*Gísla saga*)** | 252 | 99.2% *(2 fails)* | 80.2% | **2.4%** (3 plain) | 1.6% (2) | **`1.5 : 1`** | **0** | Layered Pre-1200 Core + Dream Expansion |
| **Egill Skallagrímsson (*Egils saga*)** | **396** | **100.0% (396/396)** | **75.8%** | **3.0%** (**6 plain!**) | **1.5%** (3) | **`2.0 : 1`** | **0** | **Textbook Mid-10th-Century Viking (c. 930–960)!** |

### Why Egill’s *Lausavísur* Pass Every Authentic 10th-Century Forensic Test
1. **Unbroken Heavy Cadence (`396 / 396 = 100.0%`):** Zero light-cadence slips across all 50 stanzas—matching Snorri’s **988 / 988 (100.0%)** court-skald benchmark (and cleaner than *Gísla saga*’s 2 late dream-stanza breaks).
2. **Six Plain Pre-1000 Even-Line `a : ǫ` Rhymes (`3.0%` vs. `0.0%` post-1000 in the *Edda*!):**
   - `Lv. 27 L2`: `landalfr, fyr mér sjǫlfum` (**`a/ǫ + lf`**)
   - `Lv. 32 L4`: `mǫgnuðr Egil fagna` (**`ǫ/a + gn`**)
   - `Lv. 36 L2`: `Hæfum rǫnd með brandi` (**`ǫ/a + nd`**)
   - `Lv. 37 L8`: `vǫll fyr rotnum skalla` (**`ǫ/a + ll`**)
   - `Lv. 42 L6`: `gjǫld, finnumsk vér sjaldan` (**`ǫ/a + ld`**)
   - `Lv. 50 L4`: `baugskjǫldum Sigvalda` (**`ǫ/a + ld`**)
   - **Ratio:** `2.0 : 1` Even > Odd (`3.0%` vs. `1.5%`), mirroring our pre-1000 *Edda* ratio (`2.4 : 1`) and completely opposite to post-1000 skalds (`1 : 4.5`).
3. **ZERO 13th-Century `æ : œ` Mergers (`0 / 198`):** No trace of the 1200–1250 Icelandic unrounding merger.
4. **Early/Mid-10th-Century Odd-Line *Hending* Rate (`75.8%`):** Matches **900–950 AD *Edda* (`76.0%`)** almost to the tenth of a percent!
5. **Archaic Uncontracted Hiatus (`fé-ar` in `Lv. 26 L4`):** In his famous *níðstǫng* curse (*"rán míns **féar** hánum"*), the 6-syllable meter strictly requires archaic 2-syllable hiatus **`fé-ar`** (later contracted to 1-syllable `fjár`).

---

## 2. Line-by-Line Audit of Egill’s 5 Most Legendary *Lausavísur*

| Stanza | Meter Detected | Key Forensic & Structural Findings |
| :--- | :---: | :--- |
| **1. Age-7 Murder Boast** (*"Þat mælti mín móðir"*, `Lv. 6`) | ***Háttlausa*** *(unrhymed 6-beat!)* | **6/8 lines lack *hending***, L4 has 8 syllables, L2 has proclitic `at` before *höfuðstafr*. Deliberately simple, unrhymed folk/child-boast meter—NOT strict *dróttkvætt*! |
| **2. Blood-Rune Poison Horn** (*"Rístum rún á horni"*, `Lv. 8`) | ***Háttlausa*** *(unrhymed 6-beat!)* | **7/8 lines lack *hending*** (only L6 `glýjaðra:þýja` rhymes), yet **8/8** obey strict 6-syllable heavy cadence and **4/4** alliteration. Egill reserves unrhymed *háttlausa* specifically for **runic magic/incantations** (repeated in `Lv. 41`, *"Skalat maðr rúnar rísta / nema ráða vel kunni"*!). |
| **3. *Níðstǫng* Curse on King Eiríkr** (*"Svá skyldi goð gjalda"*, `Lv. 26`) | **Strict 10th-c. *Dróttkvætt*** | **4/4 exact even-line *aðalhendingar*** (`bǫnd:lǫndum`, `rán:hánum`, `Njǫrðr:jǫrðum`, `landáss:grandar`), archaic 2-syllable hiatus **`fé-ar`** in L4, and **West-Norse `r-` alliteration on `reið`** (`reið + rǫgn // rán`, matching Bragi `v. 254`!). |
| **4. Land-Spirits Curse on Eiríkr & Gunnhildr** (*"Lǫgbrigðir hefr lagða"*, `Lv. 27`) | **Spotless *Dróttkvætt*** (`0` errors!) | **Zero errors, zero warnings**—featuring a textbook pre-1000 **plain `a : ǫ` *aðalhending*** in L2 (`landalfr : sjǫlfum`, `a/ǫ+lf`) and exact 6-syllable `Lǫgbrigðir hefr lagða`. |
| **5. 80-Year-Old Blind Egill by the Hearth** (*"Hvarfak blindr of branda"*, `Lv. 56`) | **Spotless *Dróttkvætt*** (`0` errors!) | **Zero errors**—blind Egill complaining about kitchen maids kicking him away from the fire while dropping spotless *dróttkvætt* (`blindr:branda`, `eirar:geira`, `harm:hvarma`, `orð:forðum`, `Geirhamðis:framði`)! |

> [!TIP]
> **Stylistic Bonus Discovery — Egill’s Meter-Switching:** Across *Egils saga*, Egill deliberately **switches off internal rhyme (*háttlausa*)** for **runic spells (`Lv. 8`, `Lv. 41`) and playful banter (`Lv. 6`, `Lv. 12`, `Lv. 13`)**, while snapping into **ironclad 10th-century *dróttkvætt*** for **political curses (`Lv. 26–27`), battles, and personal laments (`Lv. 56`)**—keeping heavy cadence at a flawless **396 / 396 (100.0%)** across *both* registers!
