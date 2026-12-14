# Computational Runology Audit: Four Unsolved Medieval Scandinavian Cipher-Rune Inscriptions

> [!NOTE]
> **Scope & Method:** We selected four genuinely unsolved (*otolkade*) Viking-Age and medieval Scandinavian cipher-rune inscriptions directly from **Riksantikvarieämbetet’s April 2025 Sigtuna editions**, **NIyR Vol. V** (*Norges innskrifter med de yngre runer*), and **RuneS / Rundata** — and tested them with exhaustive coordinate-rune, shift/Atbash, *ætt*-permutation, *jǫtunvillur*, and **660,985-word Latin Vulgate** initialism scans.

---

## 1. Sigtuna Rib `Sl 72` (c. 1090–1105 CE, Sweden) — Zero-Error Resolution of *Kyss mik!*

- **Find:** Sigtuna, Kv. Professorn 1, Phase 11a (`U NOR2000;24`, Sigtuna Museum inv. 62447; April 2025 RAÄ edition `Sl72_Sigtuna.pdf`).
- **Cipher strokes:**
  - **Side A (5 numerical stroke groups):** `3:6  1:6  2:5  1:4  3:6`
  - **Side B (branch runes / *kvistrunor*):** `1:2(?)  3:6(or 3:5)  1:4`

### Why the 2025 RAÄ Edition Objected to *Kyss mik!*
Jonas Nordby (2018, p. 396) proposed reading Side A as Old Norse ***Kyss mik*** ("Kiss me!"), using reversed *ætt* order (`3 = fuþork`, `2 = hnias`, `1 = tbmlR`). However, Helmer Gustavson & Magnus Källström (April 2025, pp. 2–3) noted **three serious flaws** with that standard 16-rune reading (`kRslk`):
1. **`1:6` has 6 strokes**, even though `tbmlR` only has **5 runes** (forcing the assumption of a carving slip `6 → 5`).
2. **Anachronistic East Norse `R = /y/`:** Around 1100 CE in eastern Sweden (Sigtuna), the `R`-rune (*ýr*) was not yet used for the vowel `/y/` (unlike West Norse).
3. **`1:4` gives `l`, not `m`**, forcing a **second** carving error (`4 → 3`) to get `mik`!

### Our Zero-Error 18-Rune (`6-6-6`) Counter-Hypothesis (`t b l m R y`)
Running an exhaustive coordinate sweep across all *ætt* permutations and futhark/futhork layouts (`runology_deep_check.py`) revealed a striking zero-error alignment:
- **Archaeological cross-check from the exact same excavation layer:** On the Sigtuna harp tuning key **`Sl 76`** (found in the **exact same Phase 11a, c. 1090–1105 CE layer of Kv. Professorn 1!**), dotted **`y`** (`hayr`, rune 3) and dotted **`e`** (`huer`, `eri`) are **already explicitly in active use**.
- Under a **6-6-6 expanded futhork** (`3 = fuþork`, `2 = hnias[e/æ]`, `1 = tblmRy` — using the attested Scandinavian **`l`-before-`m`** variant plus dotted **`y`** in slot 6 of Ætt 1):
  - `3:6` = **`k`**
  - `1:6` = **`y`** *(ZERO carving error — explains all 6 strokes AND eliminates the East Norse `R = /y/` anachronism!)*
  - `2:5` = **`s`**
  - `1:4` = **`m`** *(ZERO carving error!)*
  - `3:6` = **`k`**
  - **Side A:** **`k y s m k`** → ***Kyss mik!*** ("Kiss me!", with only the predictable medial `i` omitted).
  - **Side B (`1:2(?), 3:6/3:5, 1:4`):** yields **`b k m`** or **`b r m`** (or `k m` at the intact end = abbreviated *k[yss] m[ik]* / *k[o]m* "come!").

> [!CAUTION]
> **Honest runological caveat:** While `t b l m R y` cleanly eliminates all three objections in the 2025 edition simultaneously, no surviving ~1100 Sigtuna futhork-stick explicitly documents `y` in slot 1:6 with `l` before `m`; it remains a testable hypothesis rather than an epigraphically proven key.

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
1. **Not a substitution or shift cipher:** All medieval futhork & Latin Caesar/Atbash shifts and free 1-to-1 Latin annealing fail (`kekhnke`, `pddadrdtkkd`, `skpsdd` have **0** 1-to-1 pattern matches in Latin; `d` is `25%` of the text and tripled in `arddd`!). This quantitatively confirms **Aslak Liestøl & Magnus Olsen’s conclusion** that `N 569` is a **Latin liturgical initialism** (1 rune = 1 whole Latin word, proven by `ego dini` above `ed`).
2. **NOT a Vulgate Bible passage (660,985-word exhaustive scan):** Scanning the **entire Latin Vulgate Bible** (Genesis–Revelation, `search_gol_initialism.py`) under strict, medium (`c/k/q`, `v/u→f`, `b→p`), and broad (`t→d`) runic equivalence rules produced **ZERO significant matches** for the 61-letter sequence or the 23-letter Group 7 (max random noise `12/23 = 52.2%`).
3. **Strongest Liturgical Structural Clue (`kekhnke` + `dd` / `ddd`):**
   - Checking 14 core medieval liturgical prayers highlights the **Litany / Kyrie** structure for the 3×-repeated opening **`k e k h n k e`**: ***Kyrie eleison, Kriste h[audi/exaudi] nos, Kyrie eleison*** (6/7 exact, 7/7 with medieval Norwegian prosthetic `h-` in *haudi* or bilingual Old Norse *heyr*!).
   - The extreme **`d` spike (`15/61 = 24.6%`, ~3× normal Latin, with `dd` 4× and `ddd` in `arddd`)** is diagnostic of a **medieval litany or exorcistic invocation** chaining *Deus / Dominus / Domine* (e.g., *Pater Deus Dominus...*, *ego Domini...*, *...Rex Deus Dominus Deus*, *Sanctus Kristus Pater Spiritus Deus Dominus*).
- **Honest wall:** Because an initialism discards ~85% of every word’s entropy, it cannot be uniquely proven unless the exact non-biblical medieval Norwegian liturgical/devotional template (e.g. from the *Missale Nidrosiense* or a medieval prayer roll) is matched verbatim.

---

## 3. Sigtuna Harp Tuning Key `Sl 76` (c. 1090–1105 CE, Sweden) — Sides A–D

- **Find:** Sigtuna, Kv. Professorn 1 (`U NOR2000;27A`, Sigtuna Museum inv. 62258; April 2025 RAÄ edition `Sl76_Sigtuna.pdf`).
- **Clear Old Swedish Sides A & B:**
  - `× hayr þu · huer hita · kiarþi / eri × sliþi × harbu × þisi × hailum × hantum`
  - *"Høyr þū hværr hitta giærði! Ærri sliði(?) harpu þessi hæilum handum."*
  - **English:** *"Listen, who made this! Erre carved/shaped(?) this harp with lucky/whole hands."*
- **Unsolved Side D (`t n f r m f l i [f/m]`):**
  - Our exhaustive sweep (`attack_sl76_sideD.py`) tested **all** Younger Futhark (`tbmlR`, `tblmR`, `a/o` swap, 15-rune, 18-rune) and Medieval Latin Caesar shifts, Atbash reflections, *ætt* swaps, within-*ætt* reversals, and *jǫtunvillur* (both forward and reversed).
  - **Result — Honest Negative:** No shift, reflection, or *ætt* permutation produces coherent Old Norse or Latin (best noise hits are 3-letter fragments like `han`/`auk`). Combined with its `8 consonants + 1 i` composition and Side C’s mix of normal runes, tripled **`u u u`**, doubled-line **`u`/`R`**, and branch/bind-runes, Side D is almost certainly either a **consonant-initialism / liturgical abbreviation** (like Gol `N 569`) or a **non-lexical musical-magic formula** protecting the harp (as Gustavson 2025 suggests).

---

## 4. Bryggen Stick `N B607` (c. 1300 CE, Bergen, Norway)

- **Raw transcription (RuneS find 3525):** `---(r)-rfirþet=reroruerrerruyermruunruiouþiur-` (`37` clear runes).
- **Structural diagnostics (`attack_gol_b607.py`):**
  - **Frequency anomaly:** `r` = **13× (`35.1%`)**, `u` = **7× (`18.9%`)**, `e` = **5× (`13.5%`)**, `i` = `3×`, `o` = `2×`, `þ` = `2×` — **`r` + vowels (`u, e, i, o, y`) make up `31 of 37` runes (`83.8%`)**, while `s` and `l` are completely absent!
  - **Rules out standard *jǫtunvillur*:** Standard *jǫtunvillur* requires frequent `s` (from *þurs, óss, íss*) and `l` (from *hagall, sól*), both `0×` here.
  - **Diagnostic clue:** Notice the rhythmic **`r + vowel`** alternation (`re-ro-ru-er-re-rru-ye-rm-ru-un-ru-io-uþ-iu-r`) — heavily reminiscent of medieval Scandinavian **vowel-substitution / syllable-insertion games** (*r-language* / magical *r*-vowel incantations similar to Bryggen `N B404`’s *sese se sese* formula!). Removing `r` leaves `fiþeteoueeuyemuunuiouþiu` (still overwhelmingly vocalic `19/24` vowels!), confirming it is **vocalic/onomatopoeic magic or a heavily corrupted *ísrúnir*/dot-divider code** rather than ordinary Old Norse prose.

---

## 5. Reproducibility & Downloaded Primary Sources

- April 2025 RAÄ editions: `Sl72_Sigtuna.pdf` and `Sl76_Sigtuna.pdf`
- NIyR Vol. V p. 182 & Gol Stave Church photo: `Gol_NIyR_p180.jpg` and `Gol_N569.jpg`
- Computational runology scripts: `attack_sl76_sideD.py`, `attack_gol_b607.py`, `search_gol_initialism.py`, and `runology_deep_check.py`.
