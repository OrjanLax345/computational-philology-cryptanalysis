# Sortie 08 — Hunt 8B Report: Cat 7075 (Ursula Wesley → Charles Wesley, 23 April 1740)

- **Verdict:** **`TRAFFIC_CARD_ONLY`** (uncracked to English plaintext; zero forced readings; major shorthand-family & Gate 1 archival corrections documented)
- **Archival item:** Pitts Theology Library, Emory University, Charles Wesley Family Papers, `MSS 159`, box 1, folder 1, `P_MSS159_B001_F001_I001` (legacy `292535`), IIIF manifest `12773`:
  - **Image 1 (`12774`):** Charles Wesley → `"Dear Sister"` (Ursula Wesley), `"The Foundry on Windmill-hill near Moorfields London"`, `[Apr.] 16` [1740] (clear longhand)
  - **Image 2 (`12775`, verso):** 4 main lines of shorthand/cipher (`V1–V4`) + faint `"Com"` / `"Co"` below
  - **Image 3 (`12776`, recto):** `"Dear Bro"` / `"Ap: 23. 174[0]"` (torn after `174`), 4 main lines (`R1–R4`), plus 9 truncated lines on the left margin (`F1–F9`)
- **Related witness:** Methodist Archives and Research Centre (John Rylands Library, Manchester), **`MARC DDWF 27/1`** (not digitized here)
- **Evidence plate:** [`fig_7075_wesley_weston_plate.png`](plates/fig_7075_wesley_weston_plate.png) (`1800×1340`, SHA-256 `805c7c2c3c8759a6880ea64c9c153e5f141f10fa38d69988509978942fec7afd`)
- **Machine-readable inventory:** `cat7075_inventory.json` | **Verifier:** `verify_hunt8b.py`

---

## 1. Primary Scans & Reference Plates Verified (SHA-256)

Full-resolution (`full/max` IIIF level 2) scans archived in `scans/`:

| File | Bytes | Dimensions | SHA-256 |
|---|---:|---:|---|
| `emory_12774_c1_cw_apr16.jpg` | 2,883,345 | 4172×5993 | `01e1858545f85f8211024394447de7921bb4acbfe32e9bd51a678fc04f7bc722` |
| `emory_12775_c2_verso.jpg` | 4,531,855 | 5874×6471 | `8fbaad82df5a2ba4111c493f67fb1654cecb2f842e670f44a767276ea403d69c` |
| `emory_12776_c3_recto.jpg` | 2,842,826 | 5975×4072 | `ef0ff1cda3693af623fa5d7cfbc00c544bb98ee164c75c99c09487258315938d` |
| `CW_In-letters_1736-40.pdf` | 2,854,855 | 163 pp. | `acbdd0f905dd3ce797a343a74732cc4adce0d4dd13317c67b2e3598794a197f7` |
| `Smith_2015_WMS_7_1.pdf` | 11,124,485 | 194 pp. | `a9ee5b0cf67f12b70cead5499cd09040ebc543977c3194f54da31f0d9e448c42` |
| `manifest_12773.json` | 18,044 | IIIF v3 | `a03799c10b841e47ded7398cf5b97fb3c2f36971edd666ec0e6b1cc7c0af5c92` |

Reference shorthand plates archived in `refs/` (Wikimedia Commons):
- `weston_1727_alpha.jpg` — James Weston, *Stenography Compleated* (1727), Plate 1 (`158,501 B`)
- `shelton_alpha.png` — Thomas Shelton, *Tachygraphy* (1641) alphabet (`15,346 B`)
- `byrom_cons.png` — John Byrom, *Universal English Short-Hand* (1767) consonants (`28,086 B`)
- `gurney_mason_alpha.png` — Gurney/Mason Genesis specimen (`479,210 B`; specimen only, not scored as a labeled alphabet plate)

---

## 2. Gate 1 — Prior Work & Bibliographic Corrections

- **No published reading exists** (checked Duke Divinity edition, *Wesley and Methodist Studies* 7/1, Emory Pitts record, GitHub `cyphersolver`: `0` hits for `catalogue 7075`).
- **Two exact bibliographic/editorial errors caught in the sources:**
  1. **Duke Divinity PDF (`CW_In-letters_1736-40.pdf`, p. 120 [PDF p. 122]):** prints *"it is NOT Byrom, **Westin**, or Coles; have still not deciphered."* **`"Westin"` is a misspelling of James Weston** (*Stenography Compleated*, 1727). Our stroke-level comparison agrees Byrom is excluded, but **Weston cannot be excluded** (see §4).
  2. **`catalogue.json` author attribution:** cites the 2015 PDF via filename `"Thomas W. Smith"`, whereas the shorthand article on pp. 28–32 is authored by **Timothy Underhill**, *"John Byrom and the Contexts of Charles Wesley's Shorthand"*, *Wesley and Methodist Studies* 7/1 (2015). Crucially, Underhill p. 30 notes (a) **both Wesley brothers learned James Weston's shorthand (Metcalfe 1645 lineage) before switching to Byrom**, and (b) **n. 11** records that sibling witness `MARC DDWF 27/1` *"resembles Weston's system"* and its longhand words *"do not appear to be in either brother's hand."*

---

## 3. Clear-Text Anchors & Line Inventory (Raw Observation)

- **Canvas 1 (`12774`, CW → Ursula, 16 Apr 1740):** Mentions *"dear Phil"* (Philadelphia Wesley), *"Mrs Berry"* (Ursula's mother), *"Mr M."*, *"Sº: Benham, now removed to Cambridge"*, and *"our Mother, blessed be GOD, is settled to her satisfaction"*. Signed *"Ch. Wesley. [Apr.] 16."*
- **Canvas 3 (`12776`, recto, 4 main lines + 9 truncated left-margin lines):**
  - Header: **`Dear Bro`** | **`Ap: 23. 174[0]`** (torn right edge after `174`)
  - `R1` (~17 outlines): starts indented `L ḣ`, includes `7^w`, `7 1 6`, `/.`
  - `R2` (~17 outlines): includes `/. mʳ Fitzs...` (clear surname beginning `Fitz...` with superscript `u`/`n`)
  - `R3` (~17 outlines): includes `7^m`, `2 9/10`, `L̇ L°`, `/.`, `o° / 2`
  - `R4` (~12+ outlines): starts `mʳ J.`, includes `29·11`, lower edge torn
  - Left truncated fragment `F1–F9`: `F5` = **`0:10° Bro,`**; `F7` = **`Mrs A[...]`**; `F8` has blot/strikethrough
- **Canvas 2 (`12775`, verso of CW's 16 Apr letter, 4 main lines):**
  - `V1` (~18 outlines): clear **`mʳ kelſele`** (long-`ſ`; possibly `Kelsell`/`Kelsall` — **unverified**)
  - `V2` (~17 outlines): clear **`mʳ J. H.`** (*conjectural candidate*: **James Hutton**, 1715–1795, Moravian bookseller & CW ally in April 1740; **NOT proven**) + `1 2 3`
  - `V3` (~21 outlines): ends `| / | 0`
  - `V4` (~11 outlines): shorter closing line; faint `"Com"` / `"Co"` below

---

## 4. Unbiased Stroke-Shape Presence Comparison (3 Labeled Plates)

Testing **pure shape presence** (regardless of phonetic assignment) of `13` frequent, unambiguous stroke shapes observed in `12775`/`12776`:

| Stroke Observed | Example Locs | **Weston (1727)** | **Shelton (1641)** | **Byrom (1767)** |
|---|---|---|---|---|
| `7` (top bar + stem) | `R1#3, R1#4, R2#1, R3#3, V2#10, V4#2` | `w` (1) | `f` (1) | — (0) |
| `4` (descender hook) | `R2#8, R2#10, R3#12, V1#2, V3#13` | `g` (1) | `g` (1) | — (0) |
| `L` (stem + flat foot) | `R1#1, R1#10, V3#1, V4#6` | `f` (1) | `i/j` (1) | — (0) |
| `h` (cursive `h`) | `R1#2, R1#8, R2#5, R2#9, V3#2, V3#9` | `h` (1) | `<` (0) | — (0) |
| `/` (forward slant) | `R1#5, R2#12, R3#1, R3#5, V2#15` | `t` (1) | `t` (1) | `r` (1) |
| `—` (horizontal dash) | `R2#3, R3#2, R3#11, V1#1, V3#3` | `n` (1) | `n` (1) | `s/z` (1) |
| `\` (back slant) | `R2#9, V2#6, V3#4` | `m` (1) | `m` (1) | `f/v` (1) |
| `U` (cup, often dotted) | `R2#5, R2#6, R3#8, R3#9, V2#1` | `l` (1) | `l` (1) | `n` (1) |
| `)` (right-facing curve) | `R3#15, V1#11, V2#8, V3#15` | `d` (1) | `d` (1) | `p` (1) |
| `ρ`/`σ` (loop + bar) | `R1#6, R3#1, R3#7, V2#3, V3#6` | `p`/`s` (1) | `p`/`s` (1) | `l` (1) |
| `y` (forked descender) | `R1#11, R3#2, V1#14, V3#8, V4#10` | `y` (1) | `y` (1) | — (0) |
| `|`/`1` (short vertical) | `R1#5, R2#12, R3#4, V1#3, V3#7` | `i`/`s` (1) | `b` (1) | `t` (1) |
| `V`/`u` (open v-hook) | `R1#3, V1#5, V2#2` | `u`/`v` (1) | `u`/`v` (1) | — (0) |
| **Total Shape Presence** | | **`13 / 13`** | **`12 / 13`** | **`7 / 13`** |

**Methodological caveat (Gate 3/5):** This is an **alphabet shape-presence test only**, NOT a statistical decipherment.
- **Byrom (1723/1767) is definitively excluded**: `6/13` diagnostic shapes (`7`, `4`, `L`, `h`, `y`, `V`) are absent from Byrom's consonant alphabet.
- **Shelton (1641)** lacks cursive `h` (uses `<`).
- **Weston (1727) / Metcalfe (1645) lineage retains all `13/13` shapes** AND naturally parses the repeated **`/.` (`t` + lower-right `o`-dot = `"to"`)** immediately before clear-text surnames (`/. mʳ Fitzs...` in `R2`, `/. mʳ J. H.` in `V2`).
- **Not scored here:** Mason/Gurney (`gurney_mason_alpha.png` is a Genesis specimen, not a labeled alphabet plate) and Elisha Coles (1674, plate not downloaded).

---

## 5. Why Not Claimed as Deciphered (`TRAFFIC_CARD_ONLY`)

No connected English plaintext is claimed. Weston's full *Stenography Compleated* (1727) uses `27` letters + `32` initial clusters + `64` final clusters + `5` vowel dot positions + hundreds of arbitrary *Prepositions, Terminations, and Shortened Words*, plus the fragment mixes shorthand with apparent figures/abbreviations (`7 1 6`, `2 9/10`, `29·11`, `0:10°`, `1/10`, `1 2 3`) and suffers heavy physical loss on `12776`.

**Next step to break:** Obtain high-resolution plates of James Weston's *Dictionary / Shortened Words* (1727, `archive.org` / HathiTrust) and Theophilus Metcalfe's *Radio-Stenography* alongside imaging of **`MARC DDWF 27/1`**.
