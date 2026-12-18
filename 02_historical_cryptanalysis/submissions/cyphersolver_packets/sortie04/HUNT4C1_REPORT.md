# Sortie 04 Hunt 4C-1 — Medieval & Renaissance Manuscript Ciphers (`Cat 3802` & `Cat 3760`)

**Verdict: `TRAFFIC_CARD_ONLY` (`0` forced plaintexts claimed).** Both `0`-GitHub-hit `dbourdeau/cyphersolver` targets were fetched at full IIIF resolution, visually inspected at 2×–4× zoom, audited against primary literature (Gate 1), and structurally analyzed. Each yields a **genuine paleographic/codicological finding** while remaining honestly uncrackable from the isolated short clip/suffix alone.

---

## 1. Cat `3802` — BSB Munich `Clm 3131`, f. 162r Upper Margin (c. 1450, Andechs)

- **Catalogue record:** *Cropped cipher annotation in the Andechs grammatical miscellany* (`bsb00051576`, scan 331; `cls=B`, `difficulty=4`).
- **Gate 1 Prior-Work Sweep:**
  - Confirmed live in Bernhard Bischoff, *Übersicht über die nichtdiplomatischen Geheimschriften des Mittelalters* (1954), no. 62 (PDF fetched: `scans/bischoff_b023446.pdf`, `3,716,813` B, image-only scan without embedded text layer) and *Habent sua fata libelli*, p. 172 n. 807.
  - Neither Bischoff nor the Schedel study supplies a decipherment of `f. 162r` (the Schedel study describes it explicitly as clipped and illegible; `f. 169v` carries the separate *alph. iudaicum scriptum in Erfordia* heading).
- **Direct Visual & Structural Findings (`fig_3802_clm3131_plate.png`, `1416×1294`):**
  1. **Target `f. 162r` (Panel A, scan 331):** One horizontal line of **`~14` signs in 3 groups** (`[4]` `[6]` `[~4]`), with the upper ~20–25% of ascenders cropped away by the trimmed paper edge and zero clear gloss. Group 2 (`6` signs) ends in the exact triad **`-ZSØZ`**.
  2. **Same-manuscript morphological link proven (`f. 169v`, Panel B, scan 348 rotated `90° CW`):** Contains **`4` cipher words (`34` signs)** separated by vertical pen dividers:
     - **`4 / 4`** words end in **`Z`**;
     - **`3 / 4`** words end in **`-ØZ`**;
     - **`2 / 4`** words (Word 1: `ZAXVZdtSØZ`; Word 3: `lalXSØZ`) end in **`-SØZ`** — **matching `f. 162r` Group 2 (`WAZSØZ`) directly.**
  3. **Cognate alphabet row (`f. 170r`, Panel C, scan 349 rotated `90° CW`):** Full ~23-sign cipher alphabet sharing core glyphs (`α`, `≠`, `5`, `A`, `S`, `Ø`, `Z`, squiggly `z`) with the published 1428 *Alphabetum Kaldeorum* (LMU Munich `Cod. 4° 810, f. 41v`, Panel D: `scans/wiki_alphabetum_kaldeorum.jpg`).
  4. **Key-table divergence tested:** Direct substitution of the published `Cod. 4° 810` values (`Z=m, A=l, S=s, Ø=q, V=p`) into `f. 169v` Word 1 yields non-Latin `ml?pmatsqm`, showing `Clm 3131` uses a distinct permutation or variant (not plain `Cod. 4° 810` substitution).
- **Exact Blocker (Gate 4):** Too short (`~14` signs, top ~25% cropped) to uniquely identify the permutation: at least **11 common Latin/German suffixes** (`-ste`, `-ine`, `-rum`, `-tum`, `-sum`, `-bus`, `-nis`, `-tia`, `-ria`, `-men`, `-ter`) satisfy both `f. 169v` Word 1 (`Z...Z..SØZ`) and `f. 162r` Group 2 (`..ZSØZ`). Next workable step: inspect the cognate key page in **`Clm 641`, f. 38r** (cited by Bischoff no. 62).

---

## 2. Cat `3760` — BL `Egerton MS 88`, f. 28r Lower Margin (`O'Grady 28(c)`, c. 1550–1564)

- **Catalogue record:** *Cipher ending to Manus O'Davoren's note about the son of Clanrickarde* (ISOS canvas `065.tif`, `cls=B`, `difficulty=4`).
- **Gate 1 Prior-Work Sweep:**
  - Confirmed live on Irish Script on Screen (`BL_Egerton_MS_88.html`, saved verbatim as `isos_eg88_text.txt`, `129,562` chars).
  - Standish Hayes O'Grady's *Catalogue of Irish Manuscripts in the British Museum*, Vol. I, entry **28(c)** translates the opening (*"To try my implements [i.e. pen and ink]. The Lord of Clanrickarde's son is coming to this place to-night..."*) and explicitly leaves the suffix unread: ***"The remainder of the entry is in cipher too complicated for reproduction in type."*** Underneath sits a defaced later curse line: *"Mallacht ort a thr2hic [leg. a thSaordhálaigh]"* (*"Curse on thee, Justin"*).
- **Direct Visual Audit (`fig_3760_egerton88_plate.png`, `1416×1497`):**
  1. **Pixel-vs-O'Grady discrepancy in the opening (Panel B):** O'Grady prints **`"Dus máirlise (?) est filius arddraigh cuirc ricaird ag techt don dú so an ox"`**. Direct 2× inspection of the actual ink on `f. 28r` clearly shows **`mānūs filius qoopais erpepicqo ag d[t?] on dú so an ox.`** — the first word unmistakably begins with a 3-minim **`m`** and macron (**`manus`**, Manus O'Davoren's own Latin name), NOT `Dus máirlise`. The bilingual pun `an ox.` represents Irish *anocht* ("tonight").
  2. **Nature of the unread suffix (Panel C):** Immediately after `an ox.`, the **~35-stroke ending** consists of **standard 16th-century Irish/Latin scribal abbreviation marks** (macrons, suspension bars, superscript `h`, crossed `q`, barred `p`, dotted `3`-contractions, periods `.3.ō.h.`) — NOT an invented geometric cipher alphabet. O'Grady likely deferred it due to typographic limitations of 19th-century metal type plus intentional O'Davoren wordplay/obfuscation.
- **Exact Blocker (Gate 4):** Short (~35-stroke), heavily abbreviated, possibly anagrammed/punning Early Modern Irish legal-school note; no reliable plaintext recovery without specialist collation against O'Davoren's other partially enciphered marginalia in Egerton 88 (O'Grady nos. 1, 13, 21, 29).

---

## 3. Verified Local Evidence & Checksums (`verify_hunt4c1.py`, exit `0`)

| File | Size (B) | SHA-256 (prefix) | Purpose |
|---|---|---|---|
| `scans/clm3131_f162r_331.jpg` | 716,340 | `c81e5c8cfc476712...` | BSB IIIF `bsb00051576_00331` (`Cat 3802` target) |
| `scans/clm3131_f169v_348.jpg` | 517,982 | `167d7b75aa13d0ec...` | BSB IIIF `bsb00051576_00348` (`f. 169v` 4-word comparison) |
| `scans/clm3131_f170r_349.jpg` | 520,178 | `2c0d1254764953f6...` | BSB IIIF `bsb00051576_00349` (`f. 170r` ~23-sign key row) |
| `scans/egerton88_f28r_065.jpg` | 1,463,083 | `4ca859d061f638b0...` | ISOS IIIF `BL_Egerton_MS_88/065.tif` (`Cat 3760` target) |
| `scans/wiki_alphabetum_kaldeorum.jpg` | 58,160 | `cd6e5ca5d385cc2f...` | LMU Munich `Cod. 4° 810 f. 41v` comparative key |
| `scans/bischoff_b023446.pdf` | 3,716,813 | `dd6c6df9085613e8...` | Bischoff 1954 *Übersicht* PDF (no text layer) |
| `isos_eg88_text.txt` | 129,562 chars | verified | Full O'Grady catalogue text from `isos.dias.ie` |
| `fig_3802_clm3131_plate.png` | 704,140 | `d81b8e2734a82384...` | 4-panel proof plate (`Cat 3802`) |
| `fig_3760_egerton88_plate.png` | 2,228,521 | `0609faeeca412a3e...` | 3-panel 2× native proof plate (`Cat 3760`) |
