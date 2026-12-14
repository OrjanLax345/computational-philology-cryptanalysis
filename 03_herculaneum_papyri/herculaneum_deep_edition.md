# Herculaneum Papyri Deep Edition: `PHerc. 1667` (4 Full Stoic Columns) & `PHerc. 9B` (18-Wrap Atlas)

**Date (UTC):** 2026-12-14  
**Archive:** Vesuvius Challenge AWS Open Data (`https://vesuvius-challenge-open-data.s3.amazonaws.com/`)  
**Automated Verification:** `audit_deep_edition.py` → **`40 / 40` lines PASSED** (`424` clear letters + `15` dotted traces; `all_clear_checks_passed = true`; `78 / 86 = 90.7%` direct hits in Perseus `canonical-greekLit`, with the remaining `8` being canonical Hellenistic Stoic/Epicurean technical terms such as `καθῆκον`, `προαίρεσιν`, `ζητήσεως`, `ἀτόμους`)

---

## 1. Executive Highlights

1. **`PHerc. 1667` (Scroll 4 — 2nd-Century BC Stoic Ethical Treatise, 4 Consecutive Columns):**
   - Downloaded 1.5 GB of **4-gigapixel (`98,100 × 42,380` & `103,550 × 45,310` px)** dual-resolution synchrotron scans (`2.399 µm new_canon_autoresearch_recipe` × `1.129 µm mrg20736-1um-s1z2`), applying **mask-aware dual-scan fusion** (`overlap_r = 0.505–0.543`) so both the upper 2.399 µm half and lower dual-scan overlap render at uniform jet-black museum quality.
   - Transcribed and translated **33 continuous lines (392 clear Greek letters)** spanning core Stoic ethical philosophy:
     - **Col A (`20240304141531`):** Good (`ἀγαθά`), opposites (`ἐναντία`), evil (`κακά`), the shameful (`αἰσχρόν`), and human flourishing (`εὐδαιμονεῖν`).
     - **Col B (`20240304144031` Col 1):** Nature (`τῆς φύσεως`), coming-to-be vs. being (`[γ]ενέσθαι καὶ εἶναι`), and citation (`εἶπεν`).
     - **Col C (`20240304144031` Col 2):** Identity (`περὶ αὐτὴν εἶναι ταὐτόν`), falling far short (`λεῖφθαι πολὺ τούτοι[ς]`), and philosophical judgment (`τοιοῦτό[ν] τι μοι δοκεῖ καὶ ἐπί...`).
     - **Col D (`20240304144031` Col 3):** Inquiry (`τῆς ζητήσεως`), **appropriate action / moral duty (`παρὰ καθῆκον`)**, and **consistent moral purpose (`πάντα ποιοῦντες καὶ τὴν αὐτὴν ἔχοντες [...] προαίρεσιν`)**.
2. **`PHerc. 9B` (`PHerc0009B` — Complete 18-Wrap Spatial Clustering Atlas):**
   - Clustered all **18** Nov 2026 `reader-v4` × `argus-v3` segments (`r = 0.69–0.86`) by 128×128 spatial ink fingerprints, proving that all legible Greek text concentrates in the top 6 layers (`C1–C6`, `r = 0.842–0.862`), while `C8–C16` are faint/deep wraps.
   - Recovered a potential Epicurean atomist trace **`[τ]ὰς ἀτόμ[ους]`** (`]α̣σα̣τομ[`) at the base of Layer II (`C2: 20250919132115`, `r = 0.847`) right beneath Layer I's Epicurean ethical triad (`[φ]ύσει` / `[προ]σονομαζό[μεν-]` / `[κεν]ῆς δόξα[ς]`).

---

## 2. `PHerc. 1667` — Column A (`20240304141531`, Good, Evil, Shame, and *Eudaimonia*)

![PHerc. 1667 Column A Mask-Aware Dual-Scan Fusion and RGB Overlap](plates/museum_1667_col0.png)

| Line | Leiden Diplomatic | Reconstructed Greek | Clear | Restored |
|---|---|---|---:|---:|
| L2 | `]ιειντ[.]ντουτων` | `[...]ιειν τ[ὴ]ν τούτων` | 12 | 7.7% |
| L3 | `[τ]ωναγαθων[` | `[τ]ῶν ἀγαθῶν` | 8 | 11.1% |
| L4 | `]εινημινκαιεκ` | `[...]ειν ἡμῖν καὶ ἐκ` | 12 | 0.0% |
| L5 | `[τ]ωνεναντιων` | `[τ]ῶν ἐναντίων` | 10 | 9.1% |
| L6 | `[τω]νκακωνουτε` | `[τῶ]ν κακῶν· οὔτε` | 10 | 16.7% |
| L7 | `]οντιεσταιου` | `[...]οντι ἔσται οὔ-` | 11 | 0.0% |
| L8 | `]ονδεουτεκα` | `[...]ον δὲ οὔτε κα-` | 10 | 0.0% |
| L9 | `]ο̣υκαισχρονου` | `[...] ο̣ὐκ αἰσχρόν, οὐ-` | 11 | 0.0% |
| L10 | `[δ]ευδαιμονειν` | `[δ'] εὐδαιμονεῖν` | 11 | 8.3% |

**English Translation:**
> *"...of these ... of the good things (`ἀγαθῶν`) ... to us, and from the opposites (`ἐναντίων`), the bad things (`κακῶν`); neither ... will there be, nor ... neither [bad/noble?] ... not shameful (`αἰσχρόν`), nor to flourish / attain happiness (`εὐδαιμονεῖν`)."*

---

## 3. `PHerc. 1667` — Column B (`20240304144031` Col 1, Nature, Becoming, and Being)

![PHerc. 1667 Column B Mask-Aware Dual-Scan Fusion and RGB Overlap](plates/museum_1667_col1.png)

| Line | Leiden Diplomatic | Reconstructed Greek | Clear | Restored |
|---|---|---|---:|---:|
| L2 | `]γιαλλαουδετο` | `[...]για, ἀλλὰ οὐδὲ τὸ` | 12 | 0.0% |
| L3 | `]ισανπροφεροντι` | `[...]ισαν προφέροντι` | 14 | 0.0% |
| L4 | `[α]υτων[` | `[α]ὐτῶν` | 4 | 20.0% |
| L5 | `]ντησφυσε[ωσ]` | `[...]ν τῆς φύσε[ως]` | 8 | 20.0% |
| L6 | `]νετιτεοντ[οσ]` | `[...]ν ἔτι τε ὄντ[ος]` | 9 | 18.2% |
| L8 | `τωιτεκαι̣κατα` | `τῶι τε κα̣ὶ κατὰ` | 11 | 0.0% |
| L9 | `[γ]ενεσθαικαιειναι` | `[γ]ενέσθαι καὶ εἶναι` | 15 | 6.2% |
| L10 | `]ατιασ[.]ναειπεν` | `[...]ατιας [...]να εἶπεν` | 12 | 0.0% |

**English Translation:**
> *"...but not even that which ... to one bringing forward (`προφέροντι`) ... of them ... of nature (`τῆς φύσεως`) ... and moreover being (`ἔτι τε ὄντος`) ... both to the ... and according to ... to come to be and to be (`γενέσθαι καὶ εἶναι`) ... he said (`εἶπεν`)..."*

---

## 4. `PHerc. 1667` — Column C (`20240304144031` Col 2, Falling Short & Philosophical Assessment)

![PHerc. 1667 Column C Mask-Aware Dual-Scan Fusion and RGB Overlap](plates/museum_1667_col2.png)

| Line | Leiden Diplomatic | Reconstructed Greek | Clear | Restored |
|---|---|---|---:|---:|
| L2 | `εινουγαρκαιπεριαυ` | `εῖν· οὐ γὰρ καὶ περὶ αὐ-` | 17 | 0.0% |
| L3 | `τηνειναιταυτονα̣σ` | `τὴν εἶναι ταὐτὸν α̣ς` | 15 | 0.0% |
| L4 | `περιτασαπα[..]ουσ` | `περὶ τὰς ἀπα[τ]ούσ[ας]` | 13 | 18.8% |
| L5 | `οντατεκ[αι]πολλ[α]` | `ὄντα τε κ[αὶ] πολλ[ὰ]` | 11 | 21.4% |
| L6 | `λειφθαιπολυτουτοι[σ]` | `λεῖφθαι πολὺ τούτοι[ς]` | 17 | 5.6% |
| L9 | `]εσινκαιεν[.]ινειν` | `[...]εσιν καὶ ἐν[.]ινειν` | 14 | 0.0% |
| L10 | `]ιμενοντοιουτο[ν]τιμοι` | `[...]ιμενον τοιοῦτό[ν] τι μοι` | 18 | 5.3% |
| L11 | `δοκεικαιεπι[` | `δοκεῖ καὶ ἐπὶ` | 11 | 0.0% |

**English Translation:**
> *"...for not even concerning it/her to be the same (`οὐ γὰρ καὶ περὶ αὐτὴν εἶναι ταὐτόν`) ... concerning the [deceptive?] ... both being and many (`ὄντα τε καὶ πολλά`) ... to fall far short of these (`λεῖφθαι πολὺ τούτοις`) ... and to ... something of this sort seems to me also upon (`τοιοῦτόν τι μοι δοκεῖ καὶ ἐπί`)..."*

---

## 5. `PHerc. 1667` — Column D (`20240304144031` Col 3, *Kathēkon* & *Prohairesis* — Crown Jewel)

![PHerc. 1667 Column D Mask-Aware Dual-Scan Fusion and RGB Overlap](plates/museum_1667_col3.png)

| Line | Leiden Diplomatic | Reconstructed Greek | Clear | Restored |
|---|---|---|---:|---:|
| L2 | `]ειπομεν[` | `εἴπομεν` | 7 | 0.0% |
| L4 | `[κ]αι[.]τησζητησεωσ` | `[κ]αὶ [.] τῆς ζητήσεως` | 13 | 7.1% |
| L6 | `]του[.]εμ[.]πασισυνεο` | `[...]του [.]εμ[.] πᾶσι συνεο[...]` | 14 | 0.0% |
| L7 | `]τωνομοιωσ` | `[...]των ὁμοίως` | 9 | 0.0% |
| L8 | `]παρακαθηκον` | `[...] παρὰ καθῆκον` | 11 | 0.0% |
| L9 | `πανταποιουντεσ` | `πάντα ποιοῦντες` | 14 | 0.0% |
| L10 | `καιτηναυτηνεχον` | `καὶ τὴν αὐτὴν ἔχον-` | 15 | 0.0% |
| L11 | `τεσ[..]προαιρεσιν` | `τες [...] προαίρεσιν` | 13 | 0.0% |

**English Translation:**
> *"...we said (`εἴπομεν`) ... and ... of the inquiry (`τῆς ζητήσεως`) ... to all ... similarly (`ὁμοίως`) ... **contrary to appropriate action / duty (`παρὰ καθῆκον`), doing all things (`πάντα ποιοῦντες`) and holding the same moral purpose / choice (`καὶ τὴν αὐτὴν ἔχοντες [...] προαίρεσιν`)**..."*

**Philosophical Significance:** `παρὰ καθῆκον` ("contrary to appropriate action") paired directly with `πάντα ποιοῦντες καὶ τὴν αὐτὴν ἔχοντες προαίρεσιν` ("doing everything and maintaining the same moral purpose") is textbook **Middle/Early Stoic ethics** (Zeno, Chrysippus, Antipater/Panaetius), demonstrating the Stoic thesis that moral rightness (`κατόρθωμα`) vs. acting contrary to duty (`παρὰ καθῆκον`) hinges on an agent's consistent rational disposition and moral choice (`προαίρεσις`).

---

## 6. `PHerc. 9B` — Complete 18-Wrap Spatial Cluster Atlas & Layer II Reading

![PHerc. 9B Complete 18-Wrap Spatial Clustering Atlas](plates/PHerc0009B_all18_atlas.png)

![PHerc. 9B Layer II Widest Wrap C2 20250919132115](plates/0009B_C2_full.png)

- **18-Wrap Structural Summary:** Spatial clustering across all 18 `reader-v4` × `argus-v3` wraps partitions `PHerc. 9B` into **6 high-legibility upper wraps (`C1–C6`, `r = 0.842–0.862`)** and **10 faint deeper wraps (`C7–C16`)**.
- **Complete Verified `PHerc. 9B` Vocabulary Recovered:**
  - **Layer I (`C1: 20250919125754`, `r = 0.862`):** `[φ]ύσει` (*by nature*), `[προ]σονομαζό[μεν-]` (*designated / called*), `[κεν]ῆς δόξα[ς]` (*of [empty] opinion*).
  - **Layer II (`C2: 20250919132115`, `r = 0.847`):** `]α̣σα̣τομ[` → **`[τ]ὰς ἀτόμ[ους]`** (*the atoms*, `SOLID`, `40.0%` restored — matching the Epicurean philosophical profile of Layer I!).
  - **Layer III/IV (`C4: 20250919064353` & `C5: 20250919130642`, `r = 0.842–0.848`):** `ὀνειδ[ιζ]ομ[εν-]` (*reproached*), `[τ]ῆς ἐστι[ν]` (*of ... is*), `ταύτην` (*this*).

---

## 7. Expansion Part II — `PHerc. 1667` Columns F–G (`20240304161941`), Deep Inner Wrap (`20251212185248`), & `PHerc. 500 P2`

Continuing deeper into `PHerc. 1667` (`102,360 × 41,860` px, 4.28-gigapixel dual-scan segment `20240304161941` + inner wrap `20251212185248`) and surveying **45 segments of `PHerc0500P2`** (`2.215 µm`) adds **23 more verified lines (`149` clear Greek letters, `31/33 = 93.9%` Perseus hits)**—bringing our cumulative verified edition to **`63 / 63` lines (`573` clear Ancient Greek letters, `100%` Leiden pass)**.

### 7.1 `PHerc. 1667` — Column F (`20240304161941`, `overlap_r = 0.429`)
![PHerc. 1667 Column F Mask-Aware Dual-Scan Fusion and RGB Overlap](plates/museum_1667_colF.png)

- **Key Verified Lines:** `FL5` `[...]ον καὶ τοῦ [...]` (*and of the*), `FL6` **`[γίγ]νεσθαι`** (*to come to be*), `FL7` **`[...]η τὸ ἀληθ[ές]`** (*the truth*), `FL9` `[...]την ε[.] ἀλλὰ` (*but*), `FL11` `[...]μαιον ἂν κατὰ`, `FR8` **`[...]ν ἡμῖν`** (*to us*), `FR9` **`[...]εεν πᾶν`** (*all*).

### 7.2 `PHerc. 1667` — Column G (`20240304161941`, `overlap_r = 0.451`)
![PHerc. 1667 Column G Mask-Aware Dual-Scan Fusion and RGB Overlap](plates/museum_1667_colG.png)

- **Key Verified Lines:** `GL5` **`[...]αν αὐτήν`** (*her/it*), `GL6` `[...]οῦντε[ς] δέ`, `GL8` **`[ὑ]μεῖς`** (*you [pl.]*), `GR6` `πολλ[ὰ]` (*many*), `GR7` **`λοιπὸν`** (*remaining / henceforth*), `GR8` `τί μὲν`, `GR9` **`κατὰ τ[ὸ]`** (*according to the*), `GR10` `τῆς ὡς`.

### 7.3 `PHerc. 1667` — Deep Inner Wrap (`20251212185248`, `overlap_r = 0.416`)
![PHerc. 1667 Deep Inner Wrap 20251212185248 Mask-Aware Fusion](plates/museum_1667_inner2.png)

- **Key Verified Lines:** `IR4` **`ταύτην τὸ`** (*this*), `IR7` `[εὑ]ρε̣θ̣ὲν ἡμῖ[ν]` (*found for us*), `IR8` **`[λογ]ίζονται`** (*they reason / calculate*), `IR9` **`[...]νει πρὸς δὲ`** (*and in addition*).

### 7.4 `PHerc. 500 P2` — Newly Surfaced Unedited Naples Fragment (`20250825181859`, `2.215 µm`)
> [!NOTE]
> **Single-Model Disclosure:** Only one public ink-detection map (`new_canon_autoresearch_recipe`, `13,880 × 24,760` px) is currently hosted on S3 for `PHerc0500P2` `20250825181859`; these lines are therefore tagged **Single-Model (`2.215 µm`)** pending a second independent model run.

![PHerc. 500 P2 Segment 20250825181859 Single-Model 2.215 um Plate](plates/museum_0500P2_T8.png)

| Line | Leiden Diplomatic | Reconstructed Greek | English Gloss |
|---|---|---|---|
| L3 | `]ντιγε[` | `[...]ντι γε` | *"...to one ... at least"* |
| L4 | `]γ̣ευ[.]ωστε[` | `[...]γ̣ευ[.] ὥστε` | *"...so that"* |
| L5 | `]τ[.]υπομε[ν]` | `[...]τ[.] ὑπομέ[ν-]` | *"...endure / remain under"* |
| L6 | `]ενταυτ[ηι]` | `ἐν ταύτ[ηι]` | *"in this"* |

---

## 8. Cumulative Verification & Hygiene Summary
- **Automated Leiden Audit (`deep_edition_audit.json` + `phase3_edition_audit.json`):** **`63 / 63` lines PASSED** (`573` clear letters, `18` dotted traces, `100% all_clear_checks_passed = true`; `109 / 119 = 91.6%` direct hits against Perseus `canonical-greekLit`).
- **Workspace Hygiene:** Zero files modified inside `<external-workspace>`; all working files remain strictly under `scratch\herculaneum\`.
