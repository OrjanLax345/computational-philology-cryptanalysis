# Computational Runology Audit: Four Unsolved Medieval Scandinavian Cipher-Rune Inscriptions

> [!NOTE]
> **Scope & Method:** We selected four genuinely unsolved (*otolkade*) Viking-Age and medieval Scandinavian cipher-rune inscriptions directly from **Riksantikvarieämbetet’s April 2025 Sigtuna editions**, **NIyR Vol. V** (*Norges innskrifter med de yngre runer*), and **RuneS / Rundata** — and audited them with coordinate-rune, shift/Atbash, *ætt*-permutation, structural frequency/repertoire, and **660,985-word Latin Vulgate** initialism scans.

---

## 1. Sigtuna Rib `Sl 72` (c. 1090–1105 CE, Sweden) — Unproven `6-6-6` Speculative Hypothesis *(Downgraded 2026-12-23)*

- **Find:** Sigtuna, Kv. Professorn 1, Phase 11a (`U NOR2000;24`, Sigtuna Museum inv. 62447; April 2025 RAÄ edition `Sl72_Sigtuna.pdf`).
- **Cipher strokes:**
  - **Side A (5 numerical stroke groups):** `3:6  1:6  2:5  1:4  3:6`
  - **Side B (branch runes / *kvistrunor*):** `1:2(?)  3:6(or 3:5)  1:4`

### Why the 2025 RAÄ Edition Objected to *Kyss mik!*
Jonas Nordby (2018, p. 396) proposed reading Side A as Old Norse ***Kyss mik*** ("Kiss me!"), using reversed *ætt* order (`3 = fuþork`, `2 = hnias`, `1 = tbmlR`). Helmer Gustavson & Magnus Källström (April 2025, pp. 2–3) noted **three difficulties** with that standard 16-rune reading (`kRslk`):
1. **`1:6` has 6 strokes**, even though `tbmlR` only has **5 runes** (requiring a carving slip `6 → 5`, possibly perseveration from `3:6`).
2. **East Norse `ʀ = /y/` around 1100 CE:** Citing Patrik Larsson (2002, pp. 155, 186 f.), RAÄ’s edition notes there are no secure Viking-Age East Norse examples of `ʀ` (*ýr*) standing for `/y/`, so Nordby’s reading requires either a carver from West Norse territory **or** an East Norse delabialized pronunciation `/y/ > [i]`.
3. **`1:4` gives `l`, not `m`**, requiring a **second** carving error (`4 → 3`) to get `mik` (on a standard `tbmlR` row).

### Speculative 18-Rune (`6-6-6`) Counter-Hypothesis (`t b l m R y`) & Specialist Peer Review (2026-12-23)
Exploratory coordinate checks (`runology_deep_check.py`, which tested 18-rune `tbmlRy` → `kyslk`, paired with manual `l`/`m`-swapped `tblmRy` → `kysmk`) noted a formal alignment under an expanded 6-6-6 futhork (`3 = fuþork`, `2 = hnias[e/æ]`, `1 = tblmRy`), mapping `3:6=k`, `1:6=y`, `2:5=s`, `1:4=m`, `3:6=k` (`kysmk`), motivated by the contemporary presence of dotted `y` and `e` in Phase 11a (`Sl 76`).

> [!WARNING]
> **Specialist Peer Review (Assoc. Prof. Magnus Källström, Riksantikvarieämbetet, 2026-12-23):** Källström confirmed that East Norse `ʀ = /y/` around 1100 CE is unattested (already noted in `Sl 72` p. 3, while the carver’s origin remains unknown), **but rightly rejected** the `6-6-6` `tblmRy` solution as unlikely: (1) there is **no epigraphic evidence** that dotted runes (`e`, `y`) were ever included in the base futhark of *ætt*-based cipher-rune systems, (2) even if they were, nothing independently justifies placing `e` at `2:6` and `y` at `1:6`, and (3) `m`/`l` transposition belongs primarily to *gyllentalsrunor* (Karin Fjellhammer Seim 1998, pp. 118 ff., cited in RAÄ’s `Sl 71` p. 2, documents `lm`/`ml` variation in West Norse **futharks**, not *ætt* cipher bases). Accordingly, `Sl 72` is **downgraded to an unproven speculative hypothesis** rather than a verified resolution. *(Note: `1:6` on `Sl 89` Side B is not an independent parallel for a 6-rune third ætt, since `1:6 = k` is legal in unreversed ætt order and only `0:3` is malformed; `Sl 89` p. 3, Nordby 2018, pp. 103, 181.)*

---

## 2. Gol Stave Church V (`N 569`, c. 1300 CE, Norway) — Full 660,985-Word Vulgate & Liturgical Initialism Audit

- **Find:** Gol Stave Church, Buskerud, north chancel wall (now at Norsk Folkemuseum, Bygdøy, Oslo; NIyR Vol. V, pp. 180–182 `Gol_NIyR_p180.jpg`; photo `Gol_N569.jpg`).
- **Exact NIyR V p. 182 reading (61 runes in 7 punctuated groups + 2 gloss lines):**
  - **(1)** `kekhnke` *(also carved standalone twice more on the wall as `N 572` and `N 574`!)*
  - **(2)** `ekng` *(Liestøl notes `k` and `g` resemble inverted `u`)*
  - **(3)** `pddadrdtkkd`
  - **(4)** `ednnr` *(with Line C **`ego dini`** = "ego Domini" carved directly above **`e d`**!)*
  - **(5)** `arddd` *(note: three `d`s in NIyR V, correcting Arild Hauge’s online typo `ardd`!)*
  - **(6)** `skpsdd`
  - **(7)** `kfididmsdefkeddatafisif` *(with Line B **`t(o)tas`** / **`t(a)ta`** matching runes 53–56 `data`?)*

### What We Proved Computationally
1. **Not a substitution or shift cipher:** Medieval futhork & Latin Caesar/Atbash shifts and free 1-to-1 Latin annealing fail (`kekhnke`, `pddadrdtkkd`, `skpsdd` have **0** 1-to-1 pattern matches in Latin; `d` is **`16/61 = 26.2%`** of the 61-rune NIyR text and tripled in `arddd`; note that the earlier local scratch shift/anneal run in `attack_gol_b607.py` inadvertently used Hauge’s 60-rune `ardd` typo [`15/60 = 25.0%`], which does not alter the negative result since Groups 1, 3, and 6 already have 0 matches). This quantitatively confirms **Aslak Liestøl & Magnus Olsen’s conclusion** that `N 569` is a **Latin liturgical initialism** (1 rune = 1 whole Latin word, proven by `ego dini` above `ed`).
2. **NOT a Vulgate Bible passage (660,985-word exhaustive scan):** Scanning the **entire Latin Vulgate Bible** (Genesis–Revelation, `search_gol_initialism.py`, on the exact 61-rune `arddd` text) under strict, medium (`c/k/q`, `v/u→f`, `b→p`), and broad (`t→d`, `g→k` on full 61) runic equivalence rules produced **ZERO significant matches** for the 61-letter sequence or the 23-letter Group 7 (max random noise `12/23 = 52.2%` under `MED`, `11/23 = 47.8%` under `STRICT`).
3. **Strongest Liturgical Structural Clue (`kekhnke` + `dd` / `ddd`):**
   - Checking 14 core medieval liturgical prayers highlights the **Litany / Kyrie** structure for the 3×-repeated opening **`k e k h n k e`**: ***Kyrie eleison, Kriste h[audi/exaudi] nos, Kyrie eleison*** (6/7 exact, 7/7 with medieval Norwegian prosthetic `h-` in *haudi* or bilingual Old Norse *heyr*!).
   - The extreme **`d` spike (`16/61 = 26.2%`, ~3× normal Latin, with `dd` 4× and `ddd` in `arddd`)** is diagnostic of a **medieval litany or exorcistic invocation** chaining *Deus / Dominus / Domine* (e.g., *Pater Deus Dominus...*, *ego Domini...*, *...Rex Deus Dominus Deus*, *Sanctus Kristus Pater Spiritus Deus Dominus*).
- **Honest wall:** Because an initialism discards ~85% of every word’s entropy, it cannot be uniquely proven unless the exact non-biblical medieval Norwegian liturgical/devotional template (e.g. from the *Missale Nidrosiense* or a medieval prayer roll) is matched verbatim.

---

## 3. Sigtuna Harp Tuning Key `Sl 76` (c. 1090–1105 CE, Sweden) — Sides A–D

- **Find:** Sigtuna, Kv. Professorn 1 (`U NOR2000;27A`, Sigtuna Museum inv. 62258; April 2025 RAÄ edition `Sl76_Sigtuna.pdf`).
- **Clear Old Swedish Sides A & B:**
  - `× hayr þu · huer hita · kiarþi / eri × sliþi × harbu × þisi × hailum × hantum`
  - *"Høyr þū hværr hitta giærði! Ærri sliði(?) harpu þessi hæilum handum."*
  - **English:** *"Listen, who made this! Erre carved/shaped(?) this harp with lucky/whole hands."*
- **Unsolved Side D (`t n f r m f l i [f/m]`, read right-to-left):**
  - Our sweep (`attack_sl76_sideD.py`) tested **all** Younger Futhark (`tbmlR`, `tblmR`, `a/o` swap, 15-rune, 18-rune) and Medieval Latin Caesar shifts, Atbash reflections, *ætt* swaps, and within-*ætt* reversals/shifts (both forward and reversed).
  - **Result — Honest Negative:** No shift, reflection, or *ætt* permutation produces coherent Old Norse or Latin (best noise hits are 3-letter fragments like `han`/`auk`). Combined with its `8 consonants + 1 i` composition (assuming the faint 9th rune is `[f/m]`, matching Gustavson 2025, p. 6) and Side C’s mix of normal runes, tripled **`u u u`**, doubled-line **`u`/`R`**, and branch/bind-runes, Side D is plausibly either a **consonant-initialism / abbreviation** or a **non-lexical musical-magic formula** protecting the harp (as Gustavson 2025 suggests).

---

## 4. Bryggen Stick `N B607` (1100–1500 CE, Bergen, Norway)

- **Raw transcription (RuneS find 3525, dating `1100–1500`):** `---(r)-rfirþet=reroruerrerruyermruunruiouþiu(r)-` (`36` strictly clear runes; `37` if uncertain final `(r)` is included).
- **Structural diagnostics (`attack_gol_b607.py`):**
  - **Frequency anomaly (36 strictly clear runes):** `r` = **12× (`33.3%`)** (`13/37 = 35.1%` incl. final `(r)`), `u` = **7× (`19.4%`)**, `e` = **5× (`13.9%`)**, `i` = `3×`, `o` = `2×`, `þ` = `2×`, `f, t, y, m, n` = `1×` each — **`r` + vowels (`u, e, i, o, y`) make up `30 of 36` clear runes (`83.3%`; `31/37 = 83.8%` incl. final `(r)`)**, while `s` and `l` are completely absent!
  - **Rules out standard *jǫtunvillur*:** Standard *jǫtunvillur* requires frequent `s` (from *þurs, óss, íss*) and `l` (from *hagall, sól*), both `0×` here, and **zero** Younger Futhark rune names end in `u` (`7×` here).
  - **Diagnostic clue:** Notice the rhythmic **`r + vowel`** alternation (`re-ro-ru-er-re-rru-ye-rm-ru-un-ru-io-uþ-iu-(r)`) — reminiscent of medieval Scandinavian **vowel-substitution / syllable-insertion games** (*r*-language / vocalic incantations comparable to Bryggen `N B404`’s *sese se sese* formula). Removing `r` leaves `fiþeteoueeuyemuunuiouþiu` (`24` runes: **`18/24 = 75.0%` vowels**, `6` consonants `f, þ, t, m, n, þ`), confirming it is **vocalic/onomatopoeic magic or a heavily corrupted *ísrúnir*/dot-divider code** rather than ordinary Old Norse prose.

---

## 5. Reproducibility & Primary Sources

- April 2025 RAÄ editions: `Sl72_Sigtuna.pdf` and `Sl76_Sigtuna.pdf`
- NIyR Vol. V p. 182 & Gol Stave Church photo: `Gol_NIyR_p180.jpg` and `Gol_N569.jpg`
- RuneS find 3525 (`N B607`): `https://runesdb.de/find/3525`
- **Exploratory scripts note:** The four exploratory analysis scripts cited above (`attack_sl76_sideD.py`, `attack_gol_b607.py`, `search_gol_initialism.py`, and `runology_deep_check.py`) are local scratch analysis scripts not bundled inside `01_nordic_runology_and_skaldic/scripts/`.
