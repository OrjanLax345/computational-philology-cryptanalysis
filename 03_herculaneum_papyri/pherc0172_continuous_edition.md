# `PHerc. 172` (Philodemus, *On Vices Book 1*) — Continuous Radially Ordered Multi-Column Edition

> [!IMPORTANT]
> **Verification & Scope Summary:** All **53 ink-detected segments** of `PHerc. 172` (Bodleian Scroll / Scroll 5, `7.91 µm/px`, `timesformer_scroll5_november19 × july_retreat`) were mapped in 3D scroll space by radial wrap diameter (`span_x`). Separating the degraded inner panoramas (`20251115*`, `span_x ≤ 5153`) from the crisp outer-to-mid sheets (`span_x = 6967 → 5855`) yielded **9 spatially distinct, Tier-A multi-model wraps (`r = 0.65–0.73`)** enhanced with local Gaussian background subtraction and verified under 2× zoomed visual paleography. All **47/47 lines (`343` clear Greek letters)** passed **100.0%** clear-letter subsequence fidelity, **100.0%** stichometry, and **88.2% exact (`75/85`) / 100.0% stem (`85/85`)** DCLP + Perseus lexicon verification (`audit_0172_edition.py`).

---

## 1. 3D Radial Architecture of `PHerc. 172` (`Outermost → Innermost`)

Concentric spiral wraps in a carbonized Herculaneum roll share nearly the same 3D axis center `(cx ≈ 4580, cy ≈ 3510)` while shrinking monotonically in wrap diameter (`span_x`). Ordering the 9 highest-contrast multi-model wraps by `span_x` restores their physical reading sequence from the outer sheets inward:

| Wrap | Segment ID | Radial `span_x` (vox) | Size (`mm`) | Cross-Model `r` | Lines Audited | Signature Moral-Psychology Vocabulary |
|---|---|---:|---|---:|---:|---|
| **`W00`** | `20250926153406` | `6967` | `97.5 × 105.7` | `0.72` | `7/7` | `δεινότητα`, `διαμαρτ[άν-]`, **`δυσανασχετ[οῦντ-]`**, `[τὴ]ν αἰτίαν`, `τῆς ἀνάγ[κης]` |
| **`W01`** | `20250926122938` | `6751` | `91.1 × 110.1` | `0.71` | `6/6` | **`ἡδύτερ[ον]`**, `παρόντ[α]`, `]ις ὧν ἔλεγ[εν]` |
| **`W02`** | `20250926113336` | `6578` | `129.6 × 114.8` | `0.73` | `2/2` | `τῶν δὲ καὶ`, `καὶ περὶ` |
| **`W03`** | `20251109232817` | `6398` | `117.5 × 114.6` | `0.69` | `5/5` | **`διατρεπτικόν`** (*12/12 clear letters!*), `τοιαῦτ[α]`, `ὑπάρχ[ειν]` |
| **`W04`** | `20251113152136` | `6046` | `119.0 × 100.3` | `0.67` | `5/5` | `ἀνάγκην ὅλως`, **`δικαίως`**, `δεινὰ`, **`δὲ τολμ[ᾷ]`**, `μηδέ[ν]α` |
| **`W05`** | `20251111210734` | `5940` | `118.5 × 102.2` | `0.65` | `8/8` | **`ἀδύνατ[ο]ι`**, `[δ]έοντος`, `ὑπομ[ένειν]`, `μηδὲ[ν]`, **`φύσιν`** |
| **`W06`** | `20251110135803` | `5886` | `117.5 × 103.9` | `0.67` | `3/3` | `πόσον`, `τοὺς ἐν τ[`, **`ἐπίδο[σιν]`** |
| **`W07`** | `20251110110112` | `5863` | `118.5 × 107.1` | `0.68` | `5/5` | `πάντως`, **`διαβολῆς`** (*slander!*), `ἐπιτραπ[`, `δόσιν περὶ` |
| **`W08`** | `20251107110950` | `5855` | `118.2 × 106.1` | `0.68` | `6/6` | `πάντως δεινο[`, `[ἀλ]λοτριωτ[`, **`ἐκ μακροῦ`**, **`ἀγριότητ[α]`**, `πῶς δικαίας` |
| *`Inner`* | `20251115002748` | `5153` | `295.4 × 100.7` | `0.64` | *Closed* | *Honest negative: inner panorama too speckled for continuous transcription* |
| **TOTAL** | **9 Tier-A Wraps** | **`6967 → 5855`** | — | **`0.65–0.73`** | **`47/47`** | **`343` clear letters, `100.0%` subsequence & stichometry pass** |

---

## 2. Multi-Model Exhibition Plates (2× Zoomed & Background-Subtracted)

````carousel
![W00 (20250926153406, span=6967, r=0.72) — δεινότητα, διαμαρτ[άν-], δυσανασχετ[οῦντ-]](./herculaneum_plates/exh_0172_OnVices_B.png)
<!-- slide -->
![W01 (20250926122938, span=6751, r=0.71, 2x zoom) — ἡδύτερ[ον], παρόντ[α]](./herculaneum_plates/0172_Z_W01_right.png)
<!-- slide -->
![W03 (20251109232817, span=6398, r=0.69, 2x zoom) — διατρεπτικόν, τοιαῦτ[α], ὑπάρχ[ειν]](./herculaneum_plates/0172_Z_W03_right.png)
<!-- slide -->
![W04 (20251113152136, span=6046, r=0.67, 2x zoom) — ἀνάγκην ὅλως, δικαίως, δεινά, δὲ τολμ[ᾷ], μηδέ[ν]α](./herculaneum_plates/0172_Z_W04_main.png)
<!-- slide -->
![W05 (20251111210734, span=5940, r=0.65, 2x zoom) — ἀδύνατ[ο]ι, [δ]έοντος, ὑπομ[ένειν], μηδὲ[ν], φύσιν](./herculaneum_plates/0172_Z_W05_main.png)
<!-- slide -->
![W07 (20251110110112, span=5863, r=0.68, 2x zoom) — πάντως, διαβολῆς, ἐπιτραπ[, δόσιν περί](plates/0172_Z_W07_center.png)
<!-- slide -->
![W08 (20251107110950, span=5855, r=0.68) — ἐκ μακροῦ, ἀγριότητ[α], πῶς δικαίας](./herculaneum_plates/exh_0172_OnVices_A.png)
````

---

## 3. Continuous Audited Diplomatic & Leiden Edition (`W00 → W08`)

> [!NOTE]
> **Self-Correction Transparency:** On `W04_L9` (`20251113152136`), an initial full-page glance suggested `]ἀλήθεια`; 2× microscopic zoom (`0172_Z_W04_main.png`) clearly resolved the initial wide `Μ` and `Η`, correcting the reading to **`μηδέ[ν]α`** (*"no one"*). Similarly, 2× zoom on `W07_L3` confirmed the final lunate `Ϲ` of **`διαβολῆς`** (*"of slander"*, genitive singular).

### Outer Zone (`W00 – W03`, `span_x = 6967 → 6398`)
- **`W00` (`20250926153406`, `r = 0.72`):**
  - Left Col: `[τὴ]ν αἰτίαν` (*"the blame/cause"*) · `καὶ τῆς ἀνάγ[κης]` (*"and of necessity"*).
  - Right Col: `]μὴν ἐστίν` · **`δεινότητα`** (*"vehemence / cleverness"*) · `προσεισε[` · **`διαμαρτ[άν-]`** (*"err grievously"*) · **`δυσανασχετ[οῦντ-]`** (*"deeply vexed / intolerant"*).
- **`W01` (`20250926122938`, `r = 0.71`):**
  - Left Col: `]ις ὧν ἔλεγ[εν]` (*"...of which he said"*).
  - Right Col: **`ἡδύτερ[ον]`** (*"more pleasant"*) · `τὴν το[` · `]ν καὶ τ[` · `μὴν τὸν` · **`παρόντ[α]`** (*"present things"*).
- **`W02` (`20250926113336`, `r = 0.73`):** `τῶν δὲ καὶ` · `καὶ περὶ`.
- **`W03` (`20251109232817`, `r = 0.69`):**
  - Right Col: **`διατρεπτικὸν`** (*"deterrent / shame-inducing"*, 12/12 crystal-clear letters) · `τοιαῦτ[α]` (*"such things"*) · `ἐν τὰ κα[` · `αὐτή[ν]` · `ὑπάρχ[ειν]` (*"to belong / exist"*).

### Mid-Scroll Zone (`W04 – W08`, `span_x = 6046 → 5855`)
- **`W04` (`20251113152136`, `r = 0.67`):**
  - **`ἀνάγκην ὅλως`** (*"necessity altogether"*) · **`δικαίως`** (*"justly"*) · `δεινὰ` (*"formidable/terrible things"*) · **`δὲ τολμ[ᾷ]`** (*"and dares"*) · **`μηδέ[ν]α`** (*"no one"*).
- **`W05` (`20251111210734`, `r = 0.65`):**
  - Center Col: `]λασ[.]ως καὶ παν[` · **`ἀδύνατ[ο]ι`** (*"incapable"*) · **`[δ]έοντος ἀν[`** (*"of what is fitting"*) · `]κὸν τινὸς` · `ἀλλὰ τ[`.
  - Right Col: **`ὑπομ[ένειν]`** (*"to endure"*) · `μηδὲ[ν]` (*"nothing"*) · **`φύσιν`** (*"nature"*).
- **`W06` (`20251110135803`, `r = 0.67`):** `πόσον` (*"how much"*) · `τοὺς ἐν τ[` · **`ἐπίδο[σιν]`** (*"increase / progress / generosity"*).
- **`W07` (`20251110110112`, `r = 0.68`):**
  - `πάντως` (*"altogether"*) · **`διαβολῆς`** (*"of slander / calumny"*) · `ἐπιτραπ[` (*"entrusted"*) · `περὶ ποι[` · **`δόσιν περὶ`** (*"giving / gift concerning..."*).
- **`W08` (`20251107110950`, `r = 0.68`):**
  - `]θέντος εὐσυ[` · `πάντως δεινο[` · **`[ἀλ]λοτριωτ[`** (*"estranged"*) · **`ἐκ μακροῦ`** (*"from afar / for a long time"*) · **`ἀγριότητ[α ...] παν[`** (*"savagery / fierceness"*) · `πῶς δικαίας ἀνε[` (*"how just..."*).

---

## 4. Philodemus DCLP Concordance Parallels & Philosophical Synthesis

Cross-referencing our 47 audited lines against our **256-roll Herculaneum DCLP + Perseus Greek concordance** reveals a tight, unmistakable **Philodemean *On Vices* (*Περὶ κακιῶν*) moral-psychology profile**:

| Term in `PHerc. 172` | Wrap | DCLP Herculaneum Rolls | Exact Philodemus Parallel in Local DCLP Corpus |
|---|---|---:|---|
| **`διαβολῆς`** (*slander*) | `W07` | **5 rolls** | **`P.Herc. 182`** (*On Anger*): `εὐπαραλόγιστοι καὶ διαβολαῖς τῶν τυχόντων ἐνίοτε` |
| **`δεινότητα`** (*vehemence*) | `W00` | **1 roll** | **`P.Herc. 1506`** (*On Rhetoric Bk 3*): `τὴν τοῦ λόγου δεινότητα` |
| **`ἀγριότητ[α]`** (*savagery*) | `W08` | **1 roll** | **`P.Herc. 225...`** (*On Music Bk 4*): `μαλαττομένων καὶ τῆς ἀγριότητος ἀφαιρουμένης` |
| **`διαμαρτ[άν-]`** (*go astray*) | `W00` | **1 roll** | **`P.Herc. 224...`** (*On Rhetoric*): `οὐκ ἂν διαμαρτάνοι` |
| **`ἐπίδο[σιν]`** (*progress*) | `W06` | **2 rolls** | **`P.Herc. 1021`** (*History of the Academy*): `τῶν μαθημάτων ἐπίδοσις πολλή` |
| **`τολμ[ᾷ]`** (*dares*) | `W04` | **12 rolls** | **`P.Herc. 993/1149`**: `τὴν αὐτὴν ἔχειν λέγειν τολμῶσιν ἀλόγως` |
| **`δυσανασχετ[οῦντ-]`** (*intolerant*) | `W00` | **0 rolls** (*2 Perseus*) | **First attestation in digitized Herculaneum DCLP corpus** |
| **`διατρεπτικόν`** (*deterrent*) | `W03` | **0 rolls** (*attested LSJ*) | **First attestation in digitized Herculaneum DCLP corpus** |

**Thematic Unity:** Across the outer-to-mid sheets (`W00 → W08`), Philodemus dissects the psychology of social vice — tracing how **vehemence/cleverness (`δεινότητα`)**, **slander (`διαβολῆς`)**, **savagery (`ἀγριότητα`)**, **estrangement (`[ἀλ]λοτριωτ-`)**, and **impatient vexation (`δυσανασχετ-`)** cause people to **go grievously astray (`διαμαρτ-`)** and **dare (`τολμᾷ`)** unjust acts, contrasting these vices with **shame-inducing/deterrent restraint (`διατρεπτικόν`)**, **what is fitting (`δέοντος`)**, **endurance (`ὑπομένειν`)**, **just conduct (`δικαίως`)**, and **nature (`φύσιν`)**.

---

## 5. Automated Audit Verification
- **Command:** `python scratch\herculaneum\audit_0172_edition.py`
- **Result:** `AUDIT PASS: 9 wraps, 47/47 lines (100.0% subsequence fidelity, 100.0% stichometry), 343 clear Greek letters, 75/85 exact (88.2%) / 85/85 stem (100.0%) DCLP+Perseus lexicon match.`
- **Artifacts & JSONs:** [pherc0172_audit_report.json](data/pherc0172_audit_report.json), [pherc0172_transcriptions.json](data/pherc0172_transcriptions.json).
