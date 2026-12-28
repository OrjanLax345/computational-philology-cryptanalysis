# Technical & Philological Report — Catalogue #13088 (Jan III Sobieski to Marie-Casimire, 1683-1684)

## 1. Archival & Bibliographic Identification

| Field | Value |
|---|---|
| Catalogue ID | `13088` |
| Correspondents | King Jan III Sobieski -> Queen Marie-Casimire |
| Target dates | 19 November 1683 (Rimavska Sobota) and 4 September 1684 (near Zhvanyets on the Dniester) |
| Newly linked sibling | 15 October 1683 (near Esztergom / Strygonium) |
| Languages | Polish prose with French enciphered phrases and French prose insertions |
| Cipher type | 17th-century French/Polish homophonic substitution (`11..90` alphabet range, observed `12..86`) + null band (`91..100`, observed `97, 100`) + personal nomenclator (`>100`, observed `134, 138, 139`) |
| Primary printed witnesses verified visually | Raczynski (1823), pp. 128, 179-180; Helcel (1860), Part III, nos. 159 (pp. 407-409), 166 (p. 422), 172* (pp. 428-429); Kluczycki / *Acta Historica VI* (1883), nos. 276 (p. 479), 318 (pp. 549-551) |
| Prior screening credit | `dbourdeau` with Claude (Opus 5.6), 23 Dec 2026 (`catalogue.json` id `13088`) |

## 2. Visual Collation Across Three Printed Editions

All cipher numbers and surrounding passages were read directly from high-resolution Internet Archive page scans rather than OCR text:

1. **15 October 1683 (newly linked sibling):**
   - Raczynski (1823), p. 128: `Cyfry poslalem przez D'Aleraka, ale teraz czasu nie masz pisac, bo 134 wszystkie rzeczy robi iak za panszczyzne; on ne peut pas s'imaginer une chose semblable, et touiours avec 138 avec 139 et les autres de mesme estoffe.`
   - Helcel (1860), III.159, pp. 408-409: identical codes `134`, `138`, `139`; footnote 2 (p. 409) states *"Cyfry 134, 138, 139, nieodcyfrowane na oryginale, pozostana watpliwemi i dla nas."*
   - Kluczycki / *Acta Historica VI* (1883), no. 276, p. 479: reprints Helcel with identical `134`, `138`, `139` in both Polish text and French translation.
   - Notably, immediately below the cipher passage on p. 409 (Raczynski p. 129), Sobieski remarks *"La mouche dobra barzo do cyfry, bo i sama do niej podobna"* (echoing a later 1684 letter in Helcel p. 439 noting that *la Mouche* could supply a cipher), placing the creation of this key directly in the royal household circle in October 1683.
2. **19 November 1683 (Cat #13088 target 1):**
   - Raczynski (1823), pp. 179-180: `134, 139, 50, 39, 85, 30, 60, 32, 16, 38, 14, 82, 57, 37, 16, 39, 21, 14, [p. 180] 43, 30, 50, 37, du monde` (22 numbers).
   - Helcel (1860), III.166, p. 422: digit-for-digit identical 22 numbers; footnote 3 states *"Cyfry nie zdecyfrowane."*
   - Kluczycki / *Acta Historica VI* (1883), no. 318, pp. 549-551 (explicitly citing Helcel III.166, p. 422): digit-for-digit identical 22 numbers in both Polish text and French translation on p. 551. Visual inspection corrected an Internet Archive OCR defect in the Polish column where token 15 (`16`) had been misread as `10`.
3. **4 September 1684 (Cat #13088 target 2):**
   - Helcel (1860), III.172*, pp. 428-429 (not included in Raczynski 1823 or *Acta Historica VI*, both of which cover 1683 only):
     - Passage A (12 numbers, period-delimited): `85. 14. 82. 44. 86. 14. 29. 74. 97. 100. 44. 43.`
     - Passage B (10 numbers, period-delimited): `16. 38. 44. 86. 12. 72. 69. 19. 21. 34.`
     - Footnote 2 (p. 429): *"Również niezdecyfrowane są listu tego cyfry."*
   - Full-volume scans of Helcel (1860) Part III (1683-1684) and *Acta Historica VI* (1883) confirmed no other letters in either volume use this October 1683 cipher table.

## 3. Structural Explanation of the 4 September 1684 Solution

### 3.1 Passage B (`starostine`)
Context: `„Kochany Nemuteneczku“: c'est la 16. 38. 44. 86. 12. 72. 69. 19. 21. 34., która tak zowie son bien aimé.`
- Ten distinct two-digit numbers (`12..86`) following the feminine French article `c'est la` and relative pronoun `która` ("who", fem.) require a 10-letter feminine French noun or Polish-French court title.
- Assigning `starostine` (wife of a Polish *starosta* — a title Sobieski explicitly uses in French form in Letter III.159, p. 409: *Mme la Starostine de Sandomir*) assigns:
  - `16=s, 38=t, 44=a, 86=r, 12=o, 72=s, 69=t, 19=i, 21=n, 34=e`.
- Notice the homophonic discipline: repeated `s` and `t` inside `starostine` use distinct homophones (`16` vs `72`, `38` vs `69`).
- Cross-passage validation:
  - `44, 86` (`ar`) immediately reappears as an adjacent digram at positions 4-5 of Passage A, with `44` (`a`) repeating at position 11.
  - `16, 38` (`st`) immediately reappears as an adjacent digram at positions 9-10 of 19 Nov 1683, with `16` (`s`) at position 15 and `21` (`n`) at position 17.
- Testing all 151 ten-letter feminine French nouns from the corpus confirmed no alternative 10-letter feminine title yields a coherent masculine title for Passage A.

### 3.2 Passage A (`le marechal` and the `91..100` null band)
Context: `Z tém już był wczora chez la grive, 85. 14. 82. 44. 86. 14. 29. 74. 97. 100. 44. 43. mówiąc imieniem drugich, że to już późno iść do Dunaju;`
- Substituting `44=a, 86=r` from `starostine` gives `_ [14] _ a r [14] [29] [74] [97] [100] a _` (12 tokens), where the subject is a masculine court/military magnate at Zhvanyets arguing against marching to the Danube.
- An exhaustive search over 39,425 words from Helcel (1860) and *Acta Historica VI* (1883) confirms no 12-letter French or Polish masculine title fits `.Y.arY....a.` without nulls.
- Every single confirmed and candidate letter token across 19 Nov 1683 and 4 Sep 1684 (`23` distinct tokens) lies strictly inside **`12..86`** (minimum `12`, maximum `86`; probability of 23 distinct draws from `1..100` falling inside the prior `11..90` block is `0.0027`, and inside the observed `12..86` span is `0.0005` — post-hoc min..max span, illustrative only, not an a priori significance test).
- The **only** two tokens in `91..100` across the entire corpus are **`97` and `100`**, and they appear adjacent to one another in the exact two surplus slots of `le marechal`:
  - `85(l) 14(e) 82(m) 44(a) 86(r) 14(e) 29(c) 74(h) [97=NULL] [100=NULL] 44(a) 43(l)` -> **`le marechal`**.
  - This matches the 41 occurrences of `Marechal` (without `s`) in Sobieski's letters in Helcel (1860).
  - **Explicit singleton caveat:** Because `29`, `74`, `97`, and `100` each occur only `1x`, the 1-null 17th-century spelling variant `le mareschal` (`29=s, 74=c, 97=h, 100=NULL`) cannot be ruled out mechanically and is documented alongside the primary 2-null reading.
- Cross-passage validation into 19 Nov 1683:
  - `14, 82` (`em`) from `le marechal` immediately follows `16, 38` (`st`) from `starostine` to form `s t e m` at positions 9-12 of 19 Nov 1683.
  - `14, 43` (`el`) from `le marechal` immediately follows `16, 39, 21` (`s _ n`) to form `s _ n e l` at positions 15-19 of 19 Nov 1683.

## 4. Adversarial Audit of the 19 November 1683 Passage

### 4.1 Same-key linkage
The 20 alphabet-range tokens of 19 Nov 1683 (`14` distinct values in `14..85`) share **7 distinct tokens** (`14, 16, 21, 38, 43, 82, 85`) with the 16 distinct alphabet tokens of 4 Sep 1684 (hypergeometric `p = 0.0054` on `11..90`, exact `p = 0.0013` [`0.001299`] on `1..100` for `K=16` alphabet tokens excluding the 2 nulls `97, 100`), including two preserved adjacent digrams (`16, 38 = st` and `14, 82 = em`). Together with the 15 Oct 1683 sibling (`134, 139`), this establishes that all three letters use the same October 1683 d'Alerac key.

Applying the 18 active entries from 4 Sep 1684 to 19 Nov 1683 yields the exact unedited partial decode:

```text
pos:   1     2    3   4   5   6   7   8   9  10  11  12  13  14  15  16  17  18  19  20  21  22
code: 134   139  50  39  85  30  60  32  16  38  14  82  57  37  16  39  21  14  43  30  50  37  du monde
dec: [134] [139]  ?   ?   l   ?   ?   ?   s   t   e   m   ?   ?   s   ?   n   e   l   ?   ?   ?  du monde
```

### 4.2 Why the 23 Dec 2026 tentative guess fails deterministic checks
The screening note in `catalogue.json` tentatively proposed `"... honnestement s'en eloin[gner] du monde"` with two unread numbers. Testing that hypothesis mechanically exposes six fatal defects:

1. **Direct conflict on token `85`:** `85 = l` (from `le marechal`) occupies position 5, directly contradicting `h` or `o` in `honnestement`.
2. **Direct conflict on token `39`:** Assigning `39 = e` for `s'en` (position 16) forces position 4 to be `e`, leaving `i e l o ...` before `s t e m`.
3. **Direct conflict on token `30`:** Assigning `30 = o` for `eloin` (position 20) forces position 6 to be `o`, leaving only two slots (`60, 32`) between `o` and `s` (requiring single-`n` `onestemen` without `h`) and still leaving the unexplained prefix `i e l` (`50, 39, 85`).
4. **Missing final `t`:** Only two tokens (`57, 37`) stand between `82 (m)` and `16 (s)`, so `honnestement` (`...ment`) is missing its final `t`.
5. **Four-letter truncation:** `14, 43, 30, 50, 37` gives at most five letters (`eloin`), which is not a French word (the verb *eloigner* / *eloingner* requires 3-5 additional letters; the adverb *loin* leaves `16, 39, 21, 14` = `s e n e` unexplained).
6. **Internal conflict even without the 1684 key:** Aligning `honnestement s'en eloin` directly to the 20 tokens without using 1684 values still violates internal repeats on `39` and `30`.

### 4.3 Exhaustive computational testing
To verify whether an alternative conflict-free reading exists for positions 3-22 (`50, 39, 85, 30, 60, 32, 16, 38, 14, 82, 57, 37, 16, 39, 21, 14, 43, 30, 50, 37`), we ran five independent searches:
1. **Exact brute force of all `24^4 = 331,776` single-letter assignments** to `(50, 39, 30, 37)` (with exact optimal singletons `60, 32, 57`) scored by both 4-gram and 5-gram 17th-century French models (459,847-character corpus from *Acta Historica VI* and Helcel) and a Polish 4-gram model (528,907-character corpus): zero coherent phrases found.
2. **Word-segmentation search** (clean French vocabulary up to 6 words, plus combined French/Polish/Latin vocabulary up to 5 words, with no forced split at position 14|15): zero coherent phrases found.
3. **Null-subset search:** Dropping every 1-token, 2-token, and 3-token subset of `(30, 32, 37, 39, 50, 57, 60)` as nulls: zero coherent phrases found.
4. **Single-error and key-relaxation search:** Relaxing each of `(14, 16, 21, 38, 43, 82, 85)` individually, and replacing every individual position 3..22 with an unconstrained wildcard (modeling any single Bandtkie/typesetter digit misread): zero coherent phrases found.
5. **Syllable-expansion search:** Allowing `(30, 39, 50, 37)` to expand to 1-3 character French syllables on all `el...` verbs/nouns: zero coherent phrases found.

Accordingly, under strict philological standards, the 19 Nov 1683 passage is classified honestly as **decoded in part, not read** (`9/22` tokens decoded = `40.9%`; `7` alphabet codes across `11` positions and `2` nomenclator codes unread). Resolving the remaining 13 positions will require either inspecting the original 1683 autograph (to check for multiple Bandtkie copyist digit slips) or locating additional 1683-1684 letters in the same October 1683 d'Alerac key.

## 5. Key Hygiene & Reproducibility

- **Key table:** `18` active entries = `9` attested `>= 2x` + `9` singletons (`1x`); `0` zero-occurrence entries; `0` conflicting mappings.
- **Unmodified received whole-word totals:**
  - `1684-09-04`: `3/3` enciphered whole words read (`le`, `marechal` [alt `mareschal`], `starostine`).
  - `1683-11-19`: `0` complete enciphered whole words read (`9/22` tokens decoded).
  - `1683-10-15`: `0/3` nomenclator codes read (`134`, `138`, `139`).
- **Verification:** `verify_cat13088.py` (pure Python stdlib, read-only) deterministically reproduces every count, hypergeometric calculation, key-hygiene assertion, refutation check, and byte-for-byte parity between `key.tsv`/`tokens.tsv` and the inline `<details>` blocks in `ISSUE_DRAFT_cat13088.md`.
