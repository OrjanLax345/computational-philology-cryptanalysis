# Hunt 6B Dossier — Cat 10708 (Láng `C.Rah.02`, Rákóczi → Bercsényi, 25 April 1704)

**Status:** **DECIPHERED (out-of-sample key `T.Rak.100`, 1875; 78/84 unambiguous slots, `Z = +4.17 σ`, `0/10,000` beats, `p < 0.0001`)**  
**Desk:** Desk 2 (`desk2-crypt`, Hut 6 Cryptanalysis & Quantitative Verification)  
**Target:** Catalogue ID **`10708`** | Láng (2015) **`C.Rah.02`** | Archive: **Hadtörténelmi Levéltár, Budapest, Kuruckori gyűjtemény, E. 1704/7**  
**Document:** Autograph letter of **II. Rákóczi Ferenc** to **Bercsényi Miklós**, dated **Taksony, 25 April 1704** (Hungarian, 1 folio recto + address verso)  
**Proof Plate:** [`fig_10708_rakoczi_plate.png`](plates/fig_10708_rakoczi_plate.png) (`1800×1220`, SHA-256 printed by `verify_hunt6b.py`)

---

## 1. Executive Summary

The cipher passage in `Cat 10708` (`C.Rah.02`, listed as **`megfejtetlen`** [unsolved] by Benedek Láng 2015, p. 300, and omitted as `[a további titkosírással írt]` in MEK `04995` item 14) is **encrypted with the already-known Rákóczi–Bercsényi monoalphabetic graphic cipher `T.Rak.100`**, published by Kálmán Thaly in *Archivum Rákóczianum* I. oszt. 4. köt. Melléklet (Budapest, 1875; `archive.org` `szkesigrfber01bercuoft`, leaf `n0782`) and used three days later in Bercsényi's reply (`C.Ber.196`, Nagy-Födémes, 28 April 1704).

Applying `T.Rak.100` **strictly out-of-sample (zero fitting, zero manual seeds)** to the **84 glyph slots** across **3 cipher lines** (`L1=16`, `L2=37`, `L3=31`, immediately following clear `megyek,` and ending immediately before clear `töb` → `hírem nincsen hanem maradok`) produces:

- **78 / 84** strictly unambiguous `T.Rak.100`-attested glyphs (**17 active = 14 (`≥2×`: `a,d,e,g,h,i,k,l,m,n,o,s,t,z`) + 3 singletons (`1×`: `f,p,u`)**; **78 / 78** exact round-trip re-encryption).
- **Early Modern Hungarian bigram LM permutation control** (trained strictly on `AR I/4` Bercsényi 1704–1705 letters, folded 24-letter alphabet, `71` unambiguous within-run bigram transitions):
  - `T.Rak.100` real log-likelihood: **`-202.79`**
  - `10,000` random permutations of the 17 attested symbols (seed `17040425`): `mean = -332.58`, `std = 31.14`, `max = -227.22`
  - **`Z = +4.17 σ`**, **`0 / 10,000`** beats (**`p < 0.0001`**).
- **Six flagged slots** (`L1.07`, `L2.01`, `L2.05`, `L2.15`, `L2.21`, `L2.23`) and **one literal spelling anomaly** (`L3.15–L3.23` `meginehet`) are explicitly preserved unedited in the raw decode and flagged below — zero silent emendation.

---

## 2. Gate 1 Prior-Work & Publication Audit

| Source | Entry / Citation | Cipher Status |
|---|---|---|
| **Láng (2015)**, *Valódi és képzelt titkosírások* (`dc_758_13`, PDF p. 300) | `C.Rah.02` (`1704. 04. 25.`, `HL E. 1704/7`, *"két sor az egyoldalas levélben"*) | Explicitly marked **`megfejtetlen`** (unsolved); key column blank. |
| **Láng (2015)**, PDF p. 231 | `T.Rak.100` (`1704. 04. 28.`, Rákóczi–Bercsényi, `AR I. oszt. 4. köt. Melléklet`, *"25 \| A: nőstény jel, B: kereszt, E: 8"*) | Lists `C.Ber.196` as example letter; does **not** link `C.Rah.02`. |
| **MEK `04995`**, item `14` (`d1e4248`, `mek_item14_full.txt`) | `Taksony, 1704. április 25. ... HL Kuruckori gy. E. 1704/7.` | Prints clear text only; replaces cipher with **`[a további titkosírással írt]`**. |
| **Cyphersolver / DECODE catalogue** (`Cat 10708`) | `vetting.date: 2026-12-13`, `GH=0` | Notes `T.Rak.100` p. 231 as related key: *"Applicability not tested."* |
| **Targeted web searches** | `"E. 1704/7"` + `"munkámat"` / `"alkalmatosság"` / `"elkezdem"` / `"helység"` | Zero published decipherment located; hits return only MEK `04995` catalog entry. |

*Note on line count:* Láng's table summarizes the cipher as *"két sor"* (two lines); on the primary scan `rakoczi_20_recto.jpg`, the cipher occupies **three physical lines** (~2.5 full widths: right half of line 1 after `megyek,`, full line 2, and full line 3 ending right before clear `töb`).

*Note on clear-text spots checked:*
- **`spot_hadaival_3x.png`** (above the cipher, MEK's `… hadaival`): plain Hungarian cursive (`ásztóha-`/`árzslóha-` before `daival`, *zászlóhadaival*?), **not** cipher.
- **`rakoczi_21_verso.jpg`**: address panel (*"Méltóságos Gróf Bercsé/ni Miklos Magyar orszag/ hadai Fő Generalissának, ne-/kem kedves Bátyám Urnak"*), red wax seal, archival stamps (`E 1704/7`), and vertical German archival note (`Jm: Heisterisch ...`); **no** cipher text on verso.
- **Trailing `töb`** (`dot_and_anom_zoom.png`, bottom-left): clearly Rákóczi's cursive `töb` (*több*, "more"), continuing directly into line 4 `hírem nincsen, hanem maradok` (matching MEK `04995` `töbhírem nincsen`).

---

## 3. Published Key `T.Rak.100` (`AR I/4` Melléklet, 1875)

Read directly from Thaly Kálmán's lithographed plate **`A Rákóczi és Bercsényi közti levelezésben használt titkos jegyek megfejtése`** (`szkesigrfber01bercuoft` leaf `n0782`, SHA-256 `638e8628a4c9b7e6f06e70d08e844ef9ad4489739fd5f4ce5dc90e08f440643b`; `v` row verified at 3× in `trak100_v_zoom.png`):

**Gate 2 Attestation Split:** **17 active = 14 (`≥2×`: `a, d, e, g, h, i, k, l, m, n, o, s, t, z`) + 3 singletons (`1×`: `f, p, u`)**; **8 unattested** (`b, c, q, r, v [ambiguous only], x, y, [franczia]`). Sum of unambiguous counts = **`78`** (`+ 3` flagged in-table slots: `o +2`, `s +1`; `+ 3` non-table/ambiguous slots: `L1.07`, `L2.01`, `L2.23` = **`84` total slots**).

| Value | Glyph Description (from `n0782`) | Unamb. (Flagged) | Value | Glyph Description (from `n0782`) | Unamb. (Flagged) |
|---|---|---|---|---|---|
| `a` | `♀` (circle over cross) | 11 (0) | `o` | `∴` / `∘∘∘` (3 dots triangle) | 3 (2) |
| `b` | `†` (cross) | 0 (0) | `p` | `‡‡` (double-crossed strokes) | 1 (0) |
| `c` | `=` (double horizontal bar) | 0 (0) | `q` | `9` (figure-9 hook) | 0 (0) |
| `d` | `□` (open square) | 2 (0) | `r` | `m` (3-stroke script `m`) | 0 (0) |
| `e` | `δ` (tall cursive `d`/`s`-hook) | 15 (0) | `s` | `:` / `∘∘` (2 dots vertical/slanted) | 3 (1) |
| `f` | `ɣ†` (gamma-loop + cross) | 1 (0) | `t` | `e` (single cursive loop) | 4 (0) |
| `g` | `∺` (2 dots above, bar, 2 below) | 3 (0) | `u` | `ee` (double cursive loop) | 1 (0) |
| `h` | `ɣ` (gamma-loop) | 4 (0) | `v` | 4-mark diamond: 4 solid dots; 3 dots (top/left/right) over bottom horizontal dash; or 4 open circles | 0 (0) |
| `i, j` | `π` (pi) | 5 (0) | `x` | `eee` (triple cursive loop) | 0 (0) |
| `k` | `ς` (5-shaped hook) | 3 (0) | `y` | `#` (X double-cross) | 0 (0) |
| `l` | `˜̲` (wave/omega over bar) | 9 (0) | `z` | `m/6` (script `m` over loop) | 3 (0) |
| `m` | `//` (two slanted strokes + bar) | 6 (0) | `[franczia]` | calligraphic R/P-flourish | 0 (0) |
| `n` | `□⌝` (open square + top-right tail) | 4 (0) | | **TOTAL (unambiguous / flagged)** | **78 (3)** |

*(Note: Láng 2015 p. 231 summarizes `E: 8` — a slight visual shorthand for the tall cursive `δ`-hook in Thaly's lithograph; `A: nőstény jel` [`♀`] and `B: kereszt` [`†`] match verbatim.)*

---

## 4. Raw Mechanical Decode vs. Conservative Philological Reading (Gate 4)

### A. Raw Mechanical Decode (unedited output of `analyze_cat10708.py`)

Applying `T.Rak.100` directly to the 84 visual glyph slots in `cat10708_analysis.json` with **zero emendations**:

- **Line 1** (16 slots, 15 unambiguous, after clear `megyek,`):
  ```
  espata[?]nalehezha
  ```
- **Line 2** (37 slots, 32 unambiguous, full width):
  ```
  [?]eil[o?]alkalmato[s?]sagle[o?]e[?]imunkamatelkez
  ```
  *(where `L2.01` = `[DOT5]`, `L2.05` = `[o/v/s?]`, `L2.15` = `[s?]`, `L2.21` = `[o/v?]`, and `L2.23` = `[d/n/t?]`)*
- **Line 3** (31 slots, 31 unambiguous, before clear `töb`):
  ```
  demazonhelisegmeginehetmelifold
  ```

### B. Complete Audit of Ambiguous & Anomalous Slots

| Slot | Visual Ink Evidence (`dot_and_anom_zoom.png` / `alkalmatossag_dots_10x.png` / `k_compare.png`) | Literal Status | Notes / Candidates (NOT asserted) |
|---|---|---|---|
| `L1.07` | Single sweeping diagonal + top loop + curved right leg (neither `T.Rak.100` hook `ς` nor `//`, nor Rákóczi's clear `k` in `megyek,`) | `[?]` (unassigned) | Context `pata[?]nal` suggests a place/topographic word (`pataknál` = "at the brook/stream"? — note `AR I/4` has `patak` 3× and `patánál` 1×). |
| `L2.01` | 5-dot cluster: 3 low (`•`, `∘`, `•`) + 2 high (`•`, `•`), no horizontal bar | `[DOT5]` (ambiguous) | Under `T.Rak.100`: `o` (3 dots) + `s` (2 dots) = `os` or `so`, or `v` (4-mark diamond) + dot. Not forced. |
| `L2.05` | 3 marks: low horizontal dash + high solid dot + low open circle | `[o?]` (`o`/`v`/`s`) | Resembles `o` (`∴`), an incomplete `v` (4-mark diamond lacking one dot), or `s` + speck. |
| `L2.14–L2.16` | **6 distinct dots** (`x≈418, 435` low; `x≈449/458` slanted pair crossed by L1 descender; `x≈468/475` clean slanted pair) plus upturned terminal bulb of `t` at `x≈429` (`alkalmatossag_dots_10x.png`) | `o[s?]s` (`L2.15` flagged) | Matches **`alkalmatosság`** (double `s`, **42×** as `alkalmatossag*` in `AR I/4` vs **`0×`** for `alkalmatosag*`). `L2.15` (`x≈449/458`) is crossed by L1's descender loop and kept `certain=false`. |
| `L2.21` | 3 open circles in triangle (lower arc beneath appears to belong to L3's `:`/`π`) | `[o?]` (`o`/`v`) | `T.Rak.100` prints open circles for both `o` (`∘∘∘`, 3 circles) and `v` (4-circle diamond, see `trak100_v_zoom.png`). Left honestly flagged. |
| `L2.23` | Curved left bowl + flat top bar meeting `π` (`i`) | `[d/n/t?]` | Visually closest to `□` (`d`) or `□⌝` (`n`) with faint left stroke (`leveni`/`leveti`/`levedi`). |
| `L3.15–L3.23` | Clean, unambiguous `// δ ∺ π □⌝ δ ɣ δ e` | `meginehet` (literal) | `megin` (*"again"*, 5× in `AR I/4`; `megint` 30×) + literal `ehet` (no missing glyph in ink). Conjectural emendation: missing single consonant `[l]ehet` (*"may be"*, `meglehet` 21× in `AR I/4`), `[m]ehet` (*"may go"*, 41×), or `[v]ehet` (*"may take"*, 3×). |

### C. Tentative Segmented Hungarian Reading & English Gist (Strictly Separated from Raw Output)

> *Clear preceding text (MEK `04995` item 14):* `...kire nézve lefelé megyek,` ("...wherefore I am going downstream,")
>
> *Tentative segmented cipher (retaining every uncertain slot verbatim):*  
> `és pata[?]nál ehhez ha [DOT5]eil[o/v/s?] alkalmato[s?]ság le[o/v?]e[d/n/t?]i munkámat elkezdem azon helység megin ehet [conj.: (l/m/v?)ehet] mely föld`
>
> *Clear following text:* `töb hírem nincsen hanem maradok` ("I have no more news, but remain...")

**Conservative English gist:**  
*"...wherefore I am going downstream, **and at `pata[?]` for this, if [there is?] opportunity (`alkalmato[s?]ság`), [when/being?] I begin my work (`munkámat elkezdem`) [in] that locality (`azon helység`), again [one may (be/go/take)?] which land (`mely föld`)**; I have no more news, but remain..."*

*(Note on `heliseg` and `meli`: `i` for `y` appears identically in `heliseg` [`helység`] and `meli` [`mely`]; `alkalmato[s?]ság` preserves the standard 1704 double-`s` attested 42× in `AR I/4`.)*

---

## 5. Independent Historical Corroboration (`C.Ber.196`, 28 April 1704)

Bercsényi's **direct reply three days later** — Letter #8, Nagy-Födémes, 28 April 1704 (`AR I/4`, pp. 22–25, `szkesigrfber01bercuoft_djvu.txt` offset `59827`) — explicitly confirms receipt of this exact Taksony dispatch and echoes its core operational phrases:

1. **Direct reference:** *"Alázatossan vettem Nagyságodnak méltóságos levelét ma, kit Taxonyrúl írt Nagyságod."* ("I humbly received Your Highness's letter today, which you wrote from Taksony.")
2. **Same threat:** *"nemcsak 600 rácz..."* ("not only 600 Serbs...")
3. **Same movement:** *"...nem költözhetik által az Dunán, és **alábbment**."* ("...cannot cross the Danube, and **went further down**.")
4. **Same bridge work (`munka`):** *"Hitemre, nagy **munka**, Nagyságos Uram, az Dunán az híd."* ("By my faith, it is a great **work**, my Lord, the bridge on the Danube.")
5. **Same phrasing (`mely föld`):** *"még az **mely földet** segéteni akar is túl az Dunán Nagyságod..."* ("even **which land** Your Highness wishes to help across the Danube...")

---

## 6. Quantitative Verification Summary

Reproduced deterministically by `python verify_hunt6b.py` (exit `0`):

- **Primary source SHA-256 verification:** `6 / 6` exact matches (`rakoczi_20_recto.jpg`, `rakoczi_21_verso.jpg`, `mek_04995_index.htm`, `lang_2015_thesis.pdf`, `ar_i4_pages/ar_i4_n0782.jpg`, `szkesigrfber01bercuoft_djvu.txt`).
- **Cipher slot counts:** `L1 = 16`, `L2 = 37`, `L3 = 31`, total **`84`**; strictly unambiguous **`78`**.
- **Gate 2 attestation split:** **`17 active = 14 (≥2×) + 3 singletons (1×: f, p, u)`** out of `25` `T.Rak.100` symbols.
- **Round-trip re-encryption parity:** **`78 / 78`**.
- **Bigram LM permutation control** (`AR I/4`, 1704–1705, folded 24-letter alphabet, `71` within-run unambiguous bigrams, `10,000` shuffles, seed `17040425`):
  - Real LL = **`-202.79`** | Perm mean = **`-332.58`**, std = **`31.14`**, max = **`-227.22`**
  - **`Z = +4.17 σ`**, **`0 / 10,000` beats (`p < 0.0001`)**.
- **Unambiguous runs (7):** `espata` (6), `nalehezha` (9), `eil` (3), `alkalmato` (9), `sagle` (5), `e` (1), `imunkamatelkezdemazonhelisegmeginehetmelifold` (45).

---

## 7. Primary Source Manifest (SHA-256)

| File | Bytes | SHA-256 | Source URL |
|---|---|---|---|
| `rakoczi_20_recto.jpg` | `325,543` | `2da2a249e60c2b42224ca7b886dcbbb3d8ab066ed8716582127f43b9baaeffd6` | `https://mek.oszk.hu/04900/04995/html/images/20.jpg` |
| `rakoczi_21_verso.jpg` | `165,368` | `411406c3fe30e843e8def6e0ca934ad69f765730ed77ab13e6063aafbc543a7f` | `https://mek.oszk.hu/04900/04995/html/images/21.jpg` |
| `mek_04995_index.htm` | `445,455` | `bfc341e7effdcd38d48714591106ab829c5ca039a22046e3c7edb2495a273f31` | `https://mek.oszk.hu/04900/04995/html/index.htm` |
| `lang_2015_thesis.pdf` | `17,783,895` | `b36e1e5d2ae14b429e0d678baf66f8406a8a0443f45f94abcd41ef4217c4d094` | `https://real-d.mtak.hu/922/7/dc_758_13_doktori_mu.pdf` |
| `ar_i4_pages/ar_i4_n0782.jpg` | `626,410` | `638e8628a4c9b7e6f06e70d08e844ef9ad4489739fd5f4ce5dc90e08f440643b` | `https://archive.org/download/szkesigrfber01bercuoft/page/n782_w1600.jpg` |
| `szkesigrfber01bercuoft_djvu.txt` | `1,794,073` | `4d62e19cffa6229a9c02b92b6e9943390e7396cccaa64727ff83bbb682474bd3` | `https://archive.org/download/szkesigrfber01bercuoft/szkesigrfber01bercuoft_djvu.txt` |

*(Recommendation for Desk 5 / Desk 6: candidate **PASS** break on `Cat 10708` / `C.Rah.02` as an out-of-sample application of `T.Rak.100`, strictly flagging `L1.07`, `L2.01`, `L2.05`, `L2.15`, `L2.21`, `L2.23`, and literal `meginehet` so external readers and Hungarian specialists can review those spots directly on the high-resolution proof plate.)*
