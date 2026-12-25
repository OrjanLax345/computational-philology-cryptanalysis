# Catalogue #1567 - Paleographic & Structural Audit Report

**Classification:** `PARTIAL_BREAK` (verified incremental paleographic, structural, statistical, and historical advance extending `upstream/main:targets/testi1630` on the open Ottonelli 1642/1647 and Forni 1634 slices)
**Date:** 2026-12-25
**Attribution:** Google Gemini (via Google Antigravity)
**Archival Shelfmark:** Biblioteca Estense Universitaria, Modena, Autografoteca Campori, *Lettera F, Francesco I, duca di Modena*, cc. 4r-4v (25 Oct 1642, Ottonelli), cc. 5r-6v (25 May 1647, Ottonelli), c. 53r (22 Jul 1634, Forni), c. 54r (25 Jul 1634, Forni); sibling *Lettera T, Testi, Fulvio*, cc. 7-24 (1630, Bolognesi) and *Lettera F*, cc. 72-74 (1636).
**Correspondents:** Francesco I d'Este, Duke of Modena (countersigned by Fulvio Testi in 1630; Girolamo Graziani in 1647) to Ottavio Bolognesi, Paolo Francesco Forni (Modenese resident in Florence), and **Francesco Ottonelli** (Modenese resident agent in **Naples**, 1642-1647).

---

## 1. Prior-Work & Upstream Baseline

We treat this explicitly as an **incremental verification and extension of an existing repository target** (`upstream/main:targets/testi1630`, commit `0cc5285876`, 19 Dec 2026), not a first solution:
- **Bolognesi (1630 cc. 7-24, 1636 cc. 73-74):** 8 letters read with `key.tsv` (credits: WAINUT, M. Parenti 1842-43, M. L. Doglio 1967, Brice Dudout). Untouched here.
- **Forni (1634 c. 53r, c. 54r; 1636 c. 72r):** Homophonic key `dudout/forni/key_forni.tsv` frozen before held-out validation on c. 53r (CAR 0.884 vs best control 0.422, margin +0.462, VALIDATED; credit: Brice Dudout). Left open on 19 Dec 2026: c. 54r `[dimorato]` (clear header verb marked illegible), c. 54r `[qurequi]`/`Curequi` identity, c. 53r `diuete`, and c. 53r final sign `H`. **We leave the frozen preregistered `key_forni.tsv` (SHA-256 `844b6343893db14505d86aa90027862dab75416d7fbd523199cd181ea12491fc`) and `MEASURE.txt` completely intact** and provide our native-resolution resolutions strictly as post-measure paleographic addenda.
- **Ottonelli (1642 c. 4r-4v; 1647 c. 5r-6v):** Separate two-digit numeric key `ottonelli/key.tsv` (credit: minimumnz). Upstream left `f4` (1642) at **19/35 (54.3%)** (`decoded, not read`) and `f5` (1647) at **9/14 (64.3%)** (`read in part`), with 14 opaque groups (`[3u]`x2, `[40]`x3, `[4u]`x2, `[39]`x1, `[51]`x1, `[37]`x3, `[176]`x1, `[600]`x1), a tentative singleton `1u = e` in A3 `che`, and open questions on the slashed open oval (`u`), framing signs, clerk slips, and plain text.

Every count table and p-value below is verified programmatically by `verify_cat1567.py` against `cat1567_key.tsv` and `cat1567_verified.json`.

---

## 2. Archival Image Verification (EDL IIIF, CC BY-NC-SA)

No source scans are redistributed in any upstream draft or archive mirror. All six `pct:25` overview scans were fetched directly from `edl-jarvis.cultura.gov.it` and SHA-256 verified by `replay_cat1567.py`:

| Folio | Date | Native Dims | `pct:25` Bytes | SHA-256 (`pct:25`) |
| --- | --- | ---: | ---: | --- |
| Ottonelli c. 4r | 25 Oct 1642 | 5144 x 7656 | 568,791 | `b3c19e49392c62d33af34d728a23361181d0aa398b8a5e508e34da42c53735d2` |
| Ottonelli c. 4v | 25 Oct 1642 | 5087 x 7619 | 458,875 | `8f62797af368102e5423ac4ac60c81883bde167241f83ca131dce0d988b12f0d` |
| Ottonelli c. 5r | 25 May 1647 | 5120 x 7579 | 615,540 | `302763c6d0d93bb393bd6fc9ee41a20c7fee9e7167a1c0cfc8d3bed9d54b08ab` |
| Ottonelli c. 6v | 25 May 1647 | 5200 x 7683 | 392,582 | `07e18d728c061bf7fb2abac823ffe53d5c0ac96423b9bece5d73d416c3bbb741` |
| Forni c. 54r | 25 Jul 1634 | 4951 x 7051 | 761,650 | `5ff4cfd1f1ec9c809051230e021d93f01aefcd1c58091171a42427fd5065e561` |
| Forni c. 53r | 22 Jul 1634 | 5249 x 7595 | 685,424 | `0d7f4b3972c4fefdee38fbc61c0503bbcc71abc61c46c6b76991d1d114cfe013` |

---

## 3. Verified Findings on Ottonelli (1642 c. 4r-4v & 1647 c. 5r-6v)

### A. Visual & Structural Proof: `u` Is the 17th-Century Open-Top Cursive Digit `8`, and `A3 ?1u` Is `10`
A 12-panel native-resolution comparison across every `u` and adjacent `0` on both `c. 4r` (1642) and `c. 5r` (1647) establishes two separate facts:
1. **All 10 true `u` tokens (`2u` x6, `3u` x2, `4u` x2) share a uniform 3-stroke S-curved open-top Italian cursive `8` ductus across both hands** (left concave down-curve, bottom turn rising diagonally up-right, right convex arch descending down-left). Across all **176 two-digit tokens**, standard closed `8` occurs **0/176 times** (`p = 8.845e-09` under uniform 10-digit units), while open-top `8` (`u`) occurs **10/176 times strictly in the units slot** (`0/176` in tens):
   - Audited units counts (sum = 176): `{0: 26, 1: 23, 2: 15, 3: 15, 4: 22, 5: 27, 6: 6, 7: 16, 8: 0, 9: 16, u: 10}`.
   - Tens counts (sum = 176): `{1: 69, 2: 85, 3: 16, 4: 5, 5: 1}` (`u: 0`).
   - (Under upstream's unedited `A3 ?1u`, counts are `0: 25, u: 11`, with the same `8: 0/176`, `p = 8.845e-09`.)
2. **Elimination of spurious singleton `1u` (`A3` pos 10):** Side-by-side at native full resolution, `A3` pos 10 (`23 31 [10] 25` = `che i`) is a **single-loop oval `0`** slightly unclosed at top-left, with **no diagonal cross-stroke and no second right arch** - matching the width and single-stroke geometry of `0` in `A3 10`, `A1 40`, `A6 40`, and `A7 40`, and contrasting sharply with all 10 true S-curved `u` (`8`) glyphs. Reading `A3` pos 10 as `10` (`e`, attested 15x across both letters):
   - **Drops the tentative singleton `1u = e`** from the key table.
   - **Promotes `A3 che` (`23 31 10`) from `trial` to `read` (secure).**
   - Leaves **22 active letter signs** in `cat1567_key.tsv` = **19 attested `>= 2x`** + **3 singletons (`1x`)** (`30=g, 32=t, 33=i`, all in `1647 B1 ?negotio`), with **0 zero-occurrence entries** and **17/22 cross-confirmed across both 1642 and 1647**.

### B. High-Band Framing Nulls (`{37, 38, 39, 40, 48}` + Candidate `51`)
Once `u` is recognized as the digit-8 slot, the alphabetic table occupies **`10-35`** and the framing signs form a **contiguous high-band block `37, 38, 39, 40`** plus **`48`** (and candidate **`51`**) immediately above the alphabet:
- **Run 1 (1642 A1-A4):** opens with `38 40` (`3u 40`), closes with `51` (un-underlined; candidate closing null/stop, nomenclator alternative preserved).
- **Run 2 (1642 A5-A6):** closes with `40 48` (`40 4u`), followed by an ink period before `Col Sig.r`.
- **Run 3 (1642 A7-A8):** opens with `38 40` (`3u 40`), closes with `39 48` (`39 4u`), followed by an ink period before `per la rimessa`.
- **Run 4 (1647 B1):** no framing nulls; ends with boldly underlined nomenclator `176`.
- **Run 5 (1647 B2-B3):** opens with `37`, inserts `37` at word boundary (`per [37] espresa`), closes with `37` (**zero grammatical gap**, proving null/delimiter function).

Exact hypergeometric sensitivity suite (`verify_cat1567.py`, **0/12 word-internal**):

| Null Set Tested | Scope | In 2-Slot Edge Zones | Exact `p` (Edge Zone) | Strict Run Endpoints | Exact `p` (Endpoints) |
| --- | --- | ---: | ---: | ---: | ---: |
| Strict `{37, 38, 39, 40, 48}` (no `51`) | Pooled (5 runs, 178 pos) | **10/11** in 20/178 | `2.826e-10` | **6/10** | `2.160e-06` |
| Extended `{37, 38, 39, 40, 48, 51}` (with `51`) | Pooled (5 runs, 178 pos) | **11/12** in 20/178 | `1.844e-11` | **7/10** | `8.817e-08` |
| Strict `{38, 39, 40, 48}` (no `51`) | 1642 only (3 runs, 123 pos) | **8/8 (100%)** in 12/123 | `4.806e-10` | **4/6** | `1.095e-04` |
| Extended `{38, 39, 40, 48, 51}` (with `51`) | 1642 only (3 runs, 123 pos) | **9/9 (100%)** in 12/123 | `1.672e-11` | **5/6** | `3.400e-06` |
| `37` alone | 1647 only (2 runs, 55 pos) | 2/3 in 8/55 | `5.230e-02` | **2/4** (2/3 tokens) | `1.182e-02` |

### C. Coverage Summary (Conservative, Strict Null-Excluded, Extended Null-Excluded)

| Letter | Mode | Tokens | Conservative Secure | Excl. Strict Nulls (no `51`) | Excl. Ext. Nulls (w/ `51`) | +Trial (Excl. Ext. Nulls) | Opaque Non-Null |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1642 `f4` | Upstream (`?1u`) | 123 | 19/35 (54.3%) | 19/27 (70.4%) | 19/26 (73.1%) | 25/26 (96.2%) | `[600]` (plain quantity proposal) |
| **1642 `f4`** | **Audited (`A3 10`)** | **123** | **20/35 (57.1%)** | **20/27 (74.1%)** | **20/26 (76.9%)** | **25/26 (96.2%)** | `[600]` (plain quantity proposal) |
| **1647 `f5`** | **Audited / Upstream** | **55** | **9/14 (64.3%)** | **9/11 (81.8%)** | **9/11 (81.8%)** | **10/11 (90.9%)** | `[176]` (underlined nomenclator) |

### D. Raw Literal Decryptions vs. Cleaned Readings & Native-Crop Scribal-Slip Log
Raw unedited outputs (`replay_cat1567.py`) are preserved verbatim without normalizing confirmed ink slips:
- **1642 literal:**
  - `A1 [3u][40]`
  - `A2 lelapocosinceritaconchecr`
  - `A3 edeuamocheipretiueniseroalac`
  - `A4 omodoconparma[51]`
  - `A5 stap`
  - `A6 erdiifarii[40][4u]`
  - `A7 [3u][40]perlosolecitoineami`
  - `A8 namentodei[600]fani[39][4u]`
- **1647 literal:**
  - `B1 nelnegotiocol[176]`
  - `B2 [37]mandateciascunadiloro`
  - `B3 per[37]espresapersona[37]`

Native-resolution ink log for every slip and plain-text fix:
1. **`c. 4r A2` pos 1 (`?24` -> `le` for `de`):** Native crop shows literal overwriting of `4` and open-top `8` (`u`), visually proving a scribal self-correction between `24` (`l`) and `28` (`d`). Kept honestly as `trial` (`?de`).
2. **`c. 4r A2` pos 7-8 (`?23 35` -> `poco` for `poca`):** Heavily overwritten `2/3` before `3` (`23`) followed by unambiguous `35` (`o` in 4 other places across 1642 and 1647), indicating either a dittographic slip (`35` for `15`) or a draft revision (*poco* -> *poca*) without key conflict. Kept as `trial` (`?poca`).
3. **`c. 4r A6` (`diifarii` for `disfarsi`):** Positions 4, 5, 9, and 10 are all sharp curved `25` (`i`), clearly distinct from straight-stemmed `21` (`s`) elsewhere on the same page - confirming a genuine clerk encipherment slip (`25` twice for `21`). Kept as `trial` (`?disfarsi`).
4. **`c. 4r A7` pos 18 (`?20` -> `ineami` for `incami`):** Overwritten `2` followed by an oval `0` with a sharp top-right finial; does not justify forcing `23` on the ink. Kept as `trial` (`?incaminamento`).
5. **`c. 4r A8` (`[600] ?fani`):** `600` is **un-underlined** (unlike boldly underlined `176` in 1647 B1) and has odd digit length (3 digits inside a 35-digit line), forcing a 3-digit token between secure `de i` and `?fani` (`13=f` attested 2x in 1642; missing `26=t`). Kept honestly as `[600]` plain-quantity proposal + `?fani` `trial`.
6. **Plain-text corrections on `c. 4r` and `c. 5r`:**
   - `c. 4r` before A7: **`Fate ogn'opera`** ("make every effort"), correcting upstream `reading-1642.md`'s *ogn'offerta* (no `t` on the page).
   - `c. 4r` plain body line 9: **`al Sig. Vicere`** (*Vicere, come vedrete*), i.e., **Ramiro Nunez de Guzman, Duke of Medina de las Torres**, Spanish Viceroy of Naples.
   - `c. 5r` plain text immediately after underlined `176`: manuscript writes **`habbiamo`** (without `v'`).

### E. Historical Setting (Naples Station, 1642-1647)
External archival records (ASMo *Cancelleria Estense, Ambasciatori Napoli*, b. 24; Treccani / DBI on **Francesco Boccapianola**, Duke of Ripacandida) confirm that **Francesco Ottonelli** was Modena's resident agent in **Naples** throughout 1642-1647. In August-October 1642 (First War of Castro), Medina de las Torres sent Boccapianola to Florence and Modena to align Italian-Spanish support for Parma and Modena against the Barberini; hence `c. 4r`'s *"al Sig. Vicere"*, *"Col Sig. Boccapianola"*, *"di costa"* (Naples), and the `20,000 scudi` remittance + proposed `600 fanti` fit the Naples-Modena subsidy channel precisely.

---

## 4. Verified Post-Measure Paleographic Addendum on Forni (`c. 54r` & `c. 53r`, July 1634)

**Preregistration integrity:** Brice Dudout's `dudout/forni/key_forni.tsv` (SHA-256 `844b6343...`) was frozen prior to the held-out `c. 53r` test (`MEASURE.txt`). We **do not** propose mutating that frozen table; all findings below are documented strictly as post-measure native-resolution paleographic resolutions for `NOTES.md` and the reading files:

1. **`c. 54r` `[dimorato]` RESOLVED -> `di Cifratto` / `dicifrato` ("deciphered"):**
   - Native crop of `c. 54r` period clear header line 3 (previously marked illegible in `reading_c54r_1634-07-25.md` and `NOTES.md`) reads clearly: **`ed'io stesso ho di Cifratto [dicifrato] la sua lettera`** (*"and I myself have deciphered his [Your Highness's] letter"* - referring to the Duke's 22 July cipher `c. 53r`, cf. header `Risposta data alla Cifra adi 22. lug.o 1634`).
   - Native crop of cipher line `54r-03` directly below shows that the 3rd sign of `dimorato` is **not** slashed-circle `F` (`m`, seen in `54r-01 stimo`, `54r-02 mesia/molta/premura`, `54r-04 me`), but the **curled-arm tau `U` (`f/z`)**, pixel-identical to `U:` directly above it on `54r-02` (`altez:a`).
   - Native crops of all five places where upstream transcribed crossed-slash `f` (`f = o, weak; may be a null`) show that:
     - `54r-06a` (`espress[o] ordine`) is visually plain **`l` (`o`)** with no crossbar;
     - `54r-06b` (`stimando che [per] servirla`) is the standard 17th-century clear-text **crossed-`p` abbreviation for `per`** (identical to clear `per l'avvenire` on `54r-08`), not a cipher sign;
     - The **only three genuine occurrences of crossed-slash `f`** in `c. 54r` are `54r-05` (`z 4 T r f` = **`sarei`**), `54r-07` (`A 2 z d l D z: f` = **`discorssi`**), and `54r-03` (`A 2 U f D m # l` = **`dizirato`**, i.e., `dizi[f]rato` with single-`U` haplography because `U` encodes both `z` and `f`). Thus crossed-slash `f` functions cleanly as an **`i` homophone** across all three real instances.
2. **`c. 54r` `[qurequi]` / `Curequi` IDENTIFIED:** Native crop of period clear header line 4 unambiguously reads **`fra Curequi, e me`**, matching cipher `qurequi`. This is the standard 17th-century Italian phonetic spelling of **Charles I de Blanchefort, duc de Crequy** (Marshal of France and French ambassador extraordinary to Rome, June 1633 - July 1634), who departed Rome in **July 1634** traveling north via Florence/Venice - matching Forni's 25 July 1634 Florence dispatch to the exact month.
3. **`c. 54r` clear line 5 correction:** Native crop reads **`e si puo assicurare che`** (correcting upstream's *e si puo animare che*).
4. **`c. 53r` line 10 (`diuete`):** Native crop shows the 2nd sign carries the long diagonal up-right stroke of `l` (`o`) with an ink blot at its foot, visually supporting **`dovete`** (*dovete replicare*).
5. **`c. 53r` line 17 (`del H`):** Native crop comparing `53r-17` against barred block `H` (`q`) in `53r-13` (`quando`) proves the final sign after `del` has **no cipher overbar**, has a distinct calligraphic initial ductus, and is followed by a **period (`.`)** - showing it is a plain-script/nomenclator abbreviation rather than cipher letter `q` (exact referent left open).

---

## 5. Honest Open Items (Why `PARTIAL_BREAK`, Not `FULL_BREAK`)

1. **`1647 B1 [176]`:** Single-occurrence boldly underlined 3-digit nomenclator code in Naples (25 May 1647). Unconfirmed without a second attestation or external Este-Naples nomenclator table.
2. **`1642 A4 [51]`:** Un-underlined terminal sign of Run 1 after `con Parma`. Classified as a candidate closing null/stop alongside `{37, 38, 39, 40, 48}`, with an unresolved nomenclator reading explicitly preserved.
3. **`1642 A2/A6/A7/A8` confirmed scribal slips and `[600]`:** Retained strictly as `trial`/`open` (`?de`, `?poca`, `?disfarsi`, `?incaminamento`, `[600] ?fani`) rather than inflated into secure words.
4. **`1634 c. 53r` final un-barred initial after `del`:** Confirmed non-cipher abbreviation; exact referent not forced.

---

## 6. Upstream Integration Plan (`targets/testi1630`)

- **Extend `targets/testi1630/ottonelli/`** cleanly: update `transcription-1642.txt` (`A3` pos 10 `?1u -> 10`), `key.tsv` (drop `1u`, document `num_slot` `u = 8` and framing-null band `37-40, 48` [+ candidate `51`]), `words.txt` (`A3 ?che -> che`), `reading-1642.md` (`Fate ogn'opera`, `al Sig. Vicere`, Naples/Boccapianola context), `reading-1647.md` (`habbiamo`), `README.md`, and `replay.py` (adding the digit-8 and hypergeometric boundary-null checks).
- **Preserve `targets/testi1630/dudout/forni/key_forni.tsv` & `MEASURE.txt` frozen;** record the `c. 54r` (`dicifrato`, `Curequi` = duc de Crequy, `assicurare`, `U`/`f`/`l`/`per` crops) and `c. 53r` (`dovete`, un-barred final initial) resolutions as post-measure addenda in `NOTES.md`, `reading_c54r_1634-07-25.md`, and `reading_c53r_1634-07-22.md`.

---

## 7. Reproduction

Stdlib-only Python 3.12 (read-only by default; pass `--write` to regenerate `cat1567_verified.json`; zero control chars verified across all packet files):

```text
python replay_cat1567.py
python verify_cat1567.py
```

License: scoped MIT (`LICENSE`, Google Gemini (via Google Antigravity)).
