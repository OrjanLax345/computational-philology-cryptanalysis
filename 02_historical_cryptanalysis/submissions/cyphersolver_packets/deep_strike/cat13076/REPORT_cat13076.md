# Paleographic, Cryptanalytic, and Historical Report: Catalogue #13076

**Document:** Maurice of Nassau, Prince of Orange, to Caspar van Vosbergen at Orange (Dutch letter with French cipher enclosure), The Hague, 13 December 1618.
**Shelfmark:** Paris, Bibliotheque nationale de France, *Francais 15955*, ff. 171r-172r; inverted address leaf on f. 174v (ff. 173r and 174r are blank).
**Digital Source:** BnF / Gallica (`ark:/12148/btv1b9061220q`, views `f319`, `f320`, `f321`, `f324`), accessed via BnF's official public IIIF v3 Image API (`openapi.bnf.fr`).
**Attribution:** Vincent Johansson, assisted by Google Gemini (via Google Antigravity).
**Prior Work:** Explicitly credits the 22 December 2026 screening pass by dbourdeau with Claude (Opus 5.6) recorded in `catalogue.json` (*"The key came out while we screened the source; a draft reading exists and has not been written up ... needs a second reader"*). All bare-ink transcriptions, glyph distinctions, key verifications, readings, and historical identifications below were worked out independently from native-resolution BnF scans.

---

## 1. Prior-Work & Archive Sweep

- **Repository check:** Catalogue #13076 is open (`counted: true`, `vetting.verdict: "open"`). No target folder or pull request exists in the repository; the 22 Dec 2026 screening pass created a preliminary draft key and rough reading (`research/hunt_2026-12-22/paging_bnf/readings/` in git history) explicitly flagged as needing a second reader.
- **Prior publication check:** Neither DECODE nor Cryptiana lists this letter, and no published print decipherment of BnF *Francais 15955*, ff. 171-172 was found in web/catalogue searches (Groen van Prinsterer's *Archives*, 2nd series, vol. 2, remains unchecked in print, as already noted in `catalogue.json`).
- **Cryptanalytic framing:** Clear-text Dutch headers, date (`13 Decembris 1618`), signature (`Maurice de Nassau`), address (`Caspar van Vosbergen ... in Orange`), and clear connective phrases appear on the manuscript. The cipher key recovery is therefore **ciphertext-only with respect to key material** (no surviving key sheet is bound in the volume), not blind to historical context.

---

## 2. Scan Inventory & Physical Codicology

| View | Folio | Full/Max Size | Native Max | Bytes | SHA-256 | Physical Notes |
|---|---|---|---|---|---|---|
| `f319` | `f. 171r` | `2473x3507` | `4947x7014` | `912212` | `1ee12b8bf2a29f4d49d380ba8496b3f8868b15e4b51b0c936de3125e0dfacca6` | Clean recto, full margins intact; folio numbered `171` (old number `68`). |
| `f320` | `f. 171v` | `2472x3508` | `4947x7014` | `906368` | `ae9718f874aaa95da09023b4a6993b655d3616591d69f8e7205d1cfe6954bff5` | Tightly bound verso; 1-3 characters at right margin of L1-L13 and L16-L17 disappear into the binding crease. |
| `f321` | `f. 172r` | `2474x3506` | `4947x7014` | `855878` | `c0a4856d71343c8ec6afba9037c20057a6276e69a037377dda4542355df8f343` | Clean recto, full margins intact; numbered `172`. Contains Dutch cover note (L1-L7), heading `Extract` (L8), and French extract (L9-L28). |
| `f324` | `f. 174v` | `2474x3506` | `4947x7014` | `833489` | `0c34e67fbddf7c8aef524016180d2763ff509ab21effa9b4ff81000bb3c8a819` | Inverted address leaf (rotated 180 deg for inspection); left edge slightly caught in binding fold; views `f322` (`f. 173r`) and `f323` (`f. 174r`) are blank. |

---

## 3. Bare-Ink Paleographic Audit (4x Native-Resolution Findings)

Every contested glyph class was inspected on `4947x7014` native IIIF region crops side-by-side with unambiguous characters written by the same clerk:

1. **Open-top cursive numeral `8` (`8`, `18`, `38`) vs. clear-text `d`:**
   - Comparing the clerk's unambiguous clear date **`1618`** (`Decembris 1618.`, `f. 171v`) against standalone `8` (`d`), `18` (`i`), and `38` (`t`) shows an exact stroke-for-stroke match: a cursive open-top loop starting top-left and sweeping upward into a tall right-hand loop.
   - By contrast, the clerk's clear-text `d` (e.g., `dat` on `f. 171v` L15) starts with a compact round bowl and short curved top-left ascender with no upper-right loop.
   - This corrects the screening draft's `d`/`1d`/`3d` notation to `8`/`18`/`38`, revealing an almost monotonic numerical spine across the key (`3/6`=a, `4`=b, `2`=c, `8`=d, `9/12`=e, `13`=f, `15`=g, `16`=h, `18`=i, `17/19`=m, `20/23`=n, `5`=o, `29/30`=r, `14/36`=s, `38`=t, `22/39`=u/v, `40`=x, `42`=y, `51`=z).
2. **Lowercase italic `d` (`b`, 4x) vs. Dutch Secretary `h` (`d`, 4x):**
   - Four occurrences of `b` (`blyven` `f. 171r` L22, `hebben` `f. 171v` L10, `liberalite` `f. 172r` L11, `bien` `f. 172r` L27) share the exact same italic lowercase `d` with slanted top-left ascender. Confirming `f. 171v` L10 `16.m.d.4.9.23` at 4x resolves the screening draft's `hedben` directly into clean Dutch `hebben`.
   - Four occurrences of `d` (`ende` `f. 171r` L7, `misleyden` `f. 171r` L10, `dict` `f. 172r` L25, `de` `f. 172r` L27) share the clerk's Dutch Secretary lowercase `h` (tall top loop sweeping into a lower-right hook).
3. **Barred `f` (`a`) vs. crossbar-less long-`s` `ſ` (`o`) and doubled digraphs (`ff`, `ſſ`, `tt`, `ll`):**
   - Single `f` (with crossbar) = `a` (16x); single long-`s` `ſ` (no crossbar) = `o` (21x).
   - Four ligatured un-dotted double-letter glyphs occur: `ff` = `o` (8x), `ſſ` = `p` (8x), `tt` = `p` (9x), and singleton `ll` = `ff` (`1x`, `ff.ll.29.12.23` = `offren`, `f. 171r` L8 — directly parallel to single `l` = `f` [6x]). Where a doubled consonant uses the same homophone rather than a ligature, the clerk inserts a dot (`2.ff.17.17.m.` = `comme`, `f. 172r` L25).
4. **Two genuine bare-ink polyphones (`9` = `e`/`c` and `p` = `t`/`i`):**
   - **`9` (`76x`: `e` 65x, `c` 11x):** Direct 4x inspection of words containing *both* values in the same word — `instructie` (`18.20.14.p.29.22.9.p.n.9`, `f. 171r` L23), `inclineert` (`p.20.9.x.n.20.9.m.30.38`, `f. 171v` L1), `accepteert` (`3.9.2.9.ſſ.p.9.12.29.p`, `f. 172r` L4), and `encores` (`9.23.9.5.29.m.36`, `f. 172r` L15) — shows that the clerk's open-tail lowercase `g` (compare clear-text `gelaten` immediately beside `instructie` on `f. 171r` L23) and his numeral `9` are visually indistinguishable. On the underlying key sheet, `9` belonged to `e` and `g` to `c` (alongside `2`=`c`), collapsing into one bare-ink glyph in this clerk's hand. In `tokens.tsv`, every occurrence is transcribed strictly as bare-ink `9` without projecting `g` onto identical strokes.
   - **`p` (`56x`: `t` 45x, `i` 11x):** Direct 4x inspection of words containing *both* values in the same word — `inclineert` (`p.20.2.x.18.20.m.12.30.p`, `f. 171r` L21), `niet` (`20.p.9.p.`, `f. 171v` L6), and `instructie` (`18.23.14.p.29.22.9.38.p.12`, `f. 171v` L14) — shows the exact same crossed-`p` (`per`-glyph) pen stroke for both `t` and `i`. Whether this arose from a key-sheet collision or from habitual crossing of two originally distinct `p`/`†` signs, it functions in bare ink as a true vowel/consonant polyphone that disambiguates uniquely in every Dutch and French word.
5. **Singleton `c` (`q`, 1x):**
   - `f. 172r` L27 `c.22.12.o` (continuing L26 `x.m.,,` = `le-quel`) displays an unmistakable lowercase `c` for `q`.

---

## 4. Cipher Key Structure, Attestation Split & Cross-Passage Verification

- **Active inventory:** **47** active signs (**0** zero-occurrence entries):
  - **43** signs attested `>= 2x`
  - **4** singletons (`1x`): `c` (`q`), `ll` (`ff`), `G` (open capital), `Q` (open capital)
- **Deterministic vs. polyphonic split:** **45** strictly deterministic signs + **2** bare-ink polyphones (`9`=`e/c`, `p`=`t/i`). Zero conflicting assignments exist among any of the 45 deterministic signs.
- **Cross-passage Dutch <-> French verification:**
  - Because the single manuscript contains a long Dutch letter (`702` visible tokens) and an independent French enclosure (`340` visible tokens) enciphered in the same system, **41 of 44** letter/digraph signs (**93.2%**) are independently verified across both languages!
  - Furthermore, **both** polyphones exhibit **both** of their values independently in **both** languages:
    - `9`: Dutch `e` (56x) / `c` (7x) (63 total); French `e` (9x) / `c` (4x) (13 total).
    - `p`: Dutch `t` (42x) / `i` (9x) (51 total); French `t` (3x) / `i` (2x) (5 total).
  - Dutch-only signs (`5`): `51` (`z`, 2x), `ll` (`ff`, 1x), `H` (3x), `G` (1x), `Q` (1x).
  - French-only sign (`1`): `c` (`q`, 1x).

---

## 5. Clerk Slips, Interlinear Corrections, and Gutter-Occluded Passages

Keeping bare ink strictly separate from editorial repairs yields exact accountability across all 198 cipher runs:

1. **Clerk omission slip (`1`):** `f. 171r` L9 `22.39.ſ.8.m.23` -> raw bare ink `uuoden` (`woden`, missing `r` for `worden`; compare `f. 171r` L5 `22.39.5.29.8.m.20` = `worden`). Excluded from the unmodified whole-word count.
2. **Interlinear clerk self-correction in cipher (`1`):** `f. 172r` L21 `8.18.^m.39` -> clerk wrote `8.18.39` (`diu`), then inserted `.m.` above with double-comma caret `,,` to form `Dieu`. Counted separately from unmodified words.
3. **Interlinear clear-text insertion (`1`):** `f. 171r` L13 `G. ſ.tt. ,, ^syn l.n.8.9.o.n.p.9.a.p.` -> clear-text `syn` inserted after `ſ.tt.` (`op`), yielding `ons [G] op ^syn fideliteyt`.
4. **Hybrid cipher+clear word (`1`):** `f. 172r` L3 `4.x.a.2=ken` (`blycken`, cipher stem `blyc` joined by `=` to clear Dutch suffix `ken`).
5. **Right-margin binding-gutter occlusions (`f. 171v`):** Nine cipher words on `f. 171v` lose 1-2 terminal signs into the tight binding crease (`L1 vertr[ec]-ken`, `L2 h[em]`, `L4 synd[e]`, `L5 prester[en]`, `L6-L7 ge[re]-solveert`, `L7 t[e]`, `L11 toegeseg[t]`, `L12-L13 s[om]-me`, `L16 land[e]`), plus one gutter-clipped initial `3[...]` (`t[e]`) on `L3`, and five clear-text line ends (`L8 alhi[er]`, `L9 om m[eer]`, `L10 a[ls men]`, `L13 voorscr[even]`, `L17 Hi[er]`). Only completely visible tokens are entered in `tokens.tsv` and `key.tsv`; occluded characters are bracketed strictly in the editorial reading.
6. **Exact unmodified received whole-word totals:** **170** exact unmodified received whole cipher words (**104** Dutch + **66** French). In the undamaged French enclosure (`f. 172r` L8-L28), **66 of 67** cipher words are exact unmodified received whole words (`98.5%`), plus the 1 ink-corrected `Dieu` = `67/67` words resolved with zero holes.

---

## 6. Historical Context & Identification of `H`, `G`, `Q`, and `Hollede`

- **Historical setting (December 1618):** Prince Philip William of Orange died on 20 February 1618, passing the Principality of Orange (and the Brabant barony of Diest) to his half-brother Maurice of Nassau while the political crisis surrounding Johan van Oldenbarnevelt unfolded in the Dutch Republic. Maurice sent his trusted legal advisor and commissioner **Caspar van Vosbergen** (Councillor of the High Council of Holland, Zeeland and West Friesland) to Orange to secure the loyalty — and preferably the quiet departure — of Philip William's Catholic governor there.
- **Identification of `H` = Hugues de Croeser:**
  - Internally, `f. 171r` L15-L21 moves directly from `des H. intentie niet te zijn het Q. te verlaten ... nae sijn humeuren` ("that it is not H.'s intention to leave the Q. ... to his humors") to `Doch soo Croeser inclineert daer te blyven` ("Yet if Croeser inclines to remain there"), naming `H` in cipher as **Croeser**.
  - Externally, the enclosed French extract from `H.`'s letter confirms that Vosbergen offered him the **`seigneurie de Hollede`** plus 8,000 francs (or equivalent perpetual annuity). Archival records of the *Nassause Domeinraad* (Nationaal Archief) and Brabant genealogical records independently attest **Hugues (Huibrecht) de Croeser**, Knight, Governor of Orange, **Lord of Hollede** (modern **Hoeleden**, a lordship under the barony of **Diest** in Brabant — one of Maurice's own domains named in the letter's opening title) and subsequently Drost of Diest (d. 1650). Maurice replaced Croeser in Orange in 1619 with Jan de Hertoghe van Valkenburg.
- **Open nomenclator capitals `G` and `Q`:**
  - `G` (`f. 171r` L13: `de geheele saec van ons G. op ^syn fideliteyt aencompt`) is syntactically a neuter noun (`ons G.`), contextually Maurice's **Gouvernement** or **Principality** of Orange.
  - `Q` (`f. 171r` L16: `des H. intentie niet te zijn het Q. te verlaten`) is syntactically a neuter noun (`het Q.`), contextually the **Castle / Citadel** (*Casteel*) or **Gouvernement** of Orange.
  - Because no key sheet survives to confirm their exact Dutch or French lexical expansions, both `G` and `Q` remain honestly marked `[G]` and `[Q]` in the key and text.

---

## 7. Comparison Against the 22 Dec 2026 Screening Draft

| Item | 22 Dec 2026 Screening Draft | Scan-Verified Result (This Report) |
|---|---|---|
| Open-top numeral `8` | Transcribed as `d`, `1d`, `3d` | Verified as numeral `8`, `18`, `38` against clerk's `1618` date (`f. 171v`) |
| Polyphone `p` (`t`/`i`) | Mapped only to `t` (11 garbled words: `dte`, `mtsstue`, `ntet`, `seauotr`, etc.) | Worked out as bare-ink polyphone `t` (45x) / `i` (11x), verified at 4x in same words |
| Polyphone `9` (`e`/`c`) | Mapped only to `e` (10 garbled words + `en<8>ores`) | Worked out as bare-ink merger of `9` (`e`, 65x) and `g` (`c`, 11x), verified at 4x |
| `f. 171v` L10 `16.m.d.4.9.23` | `hedben` (confused italic `d` with `8`) | `hebben` (italic `d` = `b`, verified at 4x against `blyven`, `liberalite`, `bien`) |
| Unmapped `<ll>`, `<c>`, `<8>` | Left unmapped (`o<ll>ren`, `le<c>uel`, `en<8>ores`) | Resolved: `ll`=`ff` (`offren`), `c`=`q` (`lequel`), `9`=`c` (`encores`) |
| `f. 172r` L20 `et a,` | Cipher `a` -> `[et] y tous les miens` | Clear-text French `et a,` (`et a tous les miens`) |
| `f. 172r` L25 `n'f.a.` | `[n'] ay` | Cipher `n` (`i`/`j`) + apostrophe + `f.a.` (`i'ay` / `j'ay`) |
| `f. 171r` L13 `^syn` | Placed before `op` (`[syn] op fideliteyt`) | Carets `,,` follow `ſ.tt.` (`op`), giving `ons [G] op ^syn fideliteyt` |
| `f. 172r` L21 `8.18.^m.39` | Silent `d.1d.m.39` | Logged as clerk interlinear `.m.` self-correction (`Dieu`) |
| `f. 171v` right gutter | Invisible tokens silently inserted | Separated strictly into visible bare-ink tokens vs. bracketed gutter occlusions |
| Code letter `H` & `Hollede` | `H` tentative ("probably the governor"); `Hollede` unglossed | `H` = Hugues de Croeser (named `Croeser` on `f. 171r` L21); `Hollede` = Hoeleden near Diest |
