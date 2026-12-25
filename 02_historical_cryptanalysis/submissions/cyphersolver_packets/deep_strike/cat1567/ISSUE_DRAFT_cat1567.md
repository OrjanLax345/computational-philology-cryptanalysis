# Catalogue 1567 (`targets/testi1630`): Native-Resolution Paleographic & Structural Update for Ottonelli (1642/1647) and Forni (1634)

## Summary

This note proposes an incremental, reproducible update to `targets/testi1630` covering two open slices left partially read after the 19 December 2026 review (`0cc5285876`):
1. **Ottonelli (`targets/testi1630/ottonelli/`, 1642 c. 4r-4v and 1647 c. 5r-6v):** Native-resolution visual inspection of all 178 tokens establishes that (a) the 10 true open-oval `u` glyphs are the **17th-century Italian cursive open-top digit `8`** (`0/176` closed `8`s, uniform-10 `p = 8.845e-09`), (b) `A3` pos 10 (`?1u`) is actually a single-loop unclosed-top `0` (`10 = e`), eliminating the tentative singleton `1u` and promoting `A3 che` from `trial` to `read`, (c) the high-band signs `{37, 38, 39, 40, 48}` (and candidate `51`) form a contiguous framing-null band above the `10-35` alphabet (`10/11` in 2-token run edge zones without `51`, exact hypergeometric `p = 2.826e-10`; `11/12` with `51`, `p = 1.844e-11`), and (d) surrounding plain text corrects `Fate ogn'offerta` to **`Fate ogn'opera`**, reads **`al Sig. Vicere`** (Duke of Medina de las Torres, Naples), and notes `habbiamo` (no `v'`) in 1647 B1.
2. **Forni (`targets/testi1630/dudout/forni/`, 1634 c. 54r and c. 53r - post-measure addendum only):** Preserving Brice Dudout's frozen preregistered `key_forni.tsv` (SHA-256 `844b6343893db14505d86aa90027862dab75416d7fbd523199cd181ea12491fc`) and `MEASURE.txt` completely untouched, native-resolution crops of `c. 54r` read the previously illegible clear-header verb as **`ed'io stesso ho di Cifratto [dicifrato] la sua lettera`**, resolve `[dimorato]` on `54r-03` (`U` = `f/z`, not `F` = `m`, plus crossed-slash `f = i` across `54r-03`, `54r-05 sarei`, `54r-07 discorssi`), correct clear `54r-05` to **`assicurare`** (not `animare`), identify **`Curequi` / `qurequi`** as **Charles I de Blanchefort, duc de Crequy** (departing his Rome embassy north via Florence in July 1634), and document `c. 53r` `53r-10` (blotted `l` supporting `dovete`) and `53r-17` (un-barred calligraphic initial + period, not cipher `H` = `q`).

All prior work in `targets/testi1630` (WAINUT, Brice Dudout, minimumnz, Parenti 1842-43, Doglio 1967) is preserved and credited. No Biblioteca Estense / Lodovico CC BY-NC-SA images are included or redistributed; only official IIIF URLs and SHA-256 digests are cited.

---

## 1. Ottonelli (`targets/testi1630/ottonelli/`)

### 1.1 `u` = 17th-Century Open-Top `8`, and Correction of `A3` pos 10 (`?1u` -> `10`)
- Across the 176 two-digit groups of 1642 and 1647, closed digit `8` appears **0/176 times** (`p = 8.845e-09` under uniform 10-digit units), while the S-curved open-top glyph transcribed as `u` appears **10/176 times strictly in the units slot** (`2u` x6, `3u` x2, `4u` x2; `0/176` in tens) across both the 1642 and 1647 hands.
- Side-by-side native-resolution crops (`5144x7656`, `d109f298-c783-4b6d-9776-afc7bfddf626`) show that `A3` pos 10 (`23 31 [?1u] 25`) lacks both the internal diagonal stroke and the right arch present in all 10 true `u` (`8`) glyphs; it is a single-loop oval `0` slightly unclosed at top-left, i.e., **`10` (`e`)**.
- Eliminating spurious `1u` reduces the active letter table (`cat1567_key.tsv`) to **22 entries = 19 attested `>= 2x` + 3 singletons (`1x`: `30=g, 32=t, 33=i` in `1647 B1 ?negotio`)**, with **0 zero-occurrence entries** and **17/22 cross-confirmed across both 1642 and 1647**.
- Promoting `A3 che` (`23 31 10`) lifts `1642` (`f4`) conservative secure count from **19/35 (54.3%) to 20/35 (57.1%)**.

### 1.2 Contiguous High-Band Framing Nulls (`{37, 38, 39, 40, 48}` + Candidate `51`)
With `u = 8`, plaintext letters occupy `10-35`, and the boundary markers form a contiguous high-band block **`37, 38, 39, 40`** plus **`48`** (and candidate **`51`**) immediately above `35`:
- **0/12 occurrences are word-internal.**
- **Strict set `{37, 38, 39, 40, 48}` (excluding `51`):**
  - Pooled (5 runs, 178 positions): **10/11** in 2-slot run edge zones (`20/178` slots, exact hypergeometric `p = 2.826e-10`); **6/10** strict run endpoints occupied (`p = 2.160e-06`).
  - 1642 alone (3 runs, 123 positions): **8/8 (100%)** in 2-slot edge zones (`12/123` slots, `p = 4.806e-10`); **4/6** strict endpoints (`p = 1.095e-04`).
- **Extended set `{37, 38, 39, 40, 48, 51}` (including `51`):**
  - Pooled: **11/12** in 2-slot edge zones (`p = 1.844e-11`); **7/10** strict endpoints (`p = 8.817e-08`).
  - 1642 alone: **9/9 (100%)** in 2-slot edge zones (`p = 1.672e-11`); **5/6** strict endpoints (`p = 3.400e-06`).
- **1647 `37` alone (2 runs, 55 positions):** **2/3** in 2-slot edge zones (`8/55` slots, `p = 5.230e-02`), **2/3** at strict endpoints (`4/55` slots, `p = 1.182e-02`), and **zero semantic gap** (*mandate ciascuna di loro per [37] espresa persona [37]*).

Null-excluded coverage (keeping all clerk slips strictly as `trial` and `[600]`/`[176]` as `open`):
- **1642 `f4` (audited):** `20/35` (57.1%) conservative; **`20/27` (74.1%)** excl. strict nulls (no `51`); **`20/26` (76.9%)** excl. extended nulls (with `51`), `25/26` (96.2%) +trial.
- **1647 `f5`:** `9/14` (64.3%) conservative; **`9/11` (81.8%)** excl. framing nulls (`37` x3), `10/11` (90.9%) +trial.

### 1.3 Native-Crop Slip Verification & Plain-Text Corrections
- **Confirmed slips retained as `trial` (not promoted to secure):**
  - `A2` pos 1 (`?24`): native crop shows `4` and open-top `8` (`u`) literally overwritten on each other (scribal self-correction `24/28` for `le/de la`).
  - `A2` pos 7-8 (`?23 35`): overwritten `2/3` followed by `3` and unambiguous `35` (`o`), explaining `poco` vs `poca` without key conflict.
  - `A6` (`diifarii`): all four `25`s are sharp curved `25` (`i`), distinct from straight-stemmed `21` (`s`), confirming a genuine clerk encipherment slip.
  - `A7` pos 18 (`?20`): overwritten `2` + oval `0`, retained as clerk slip for `23` (`incaminamento`).
  - `A8` (`[600] ?fani`): `600` is un-underlined (unlike boldly underlined `176` in 1647 B1) and odd-length (3 digits in a 35-digit line), remaining a contextual plain-quantity proposal (`600` infantrymen, with omitted `26=t`).
- **Plain-text readings on native crops:**
  - `c. 4r` before A7: **`Fate ogn'opera`** (not *ogn'offerta*).
  - `c. 4r` body line 9: **`al Sig. Vicere`** (Duke of Medina de las Torres, Spanish Viceroy of Naples; Francesco Boccapianola was his 1642 envoy to Florence and Modena; Francesco Ottonelli was Modena's resident agent in Naples, 1642-1647).
  - `c. 5r` after underlined `176`: manuscript writes **`habbiamo`** (without `v'`).

### 1.4 Honest Remaining Open Items (Ottonelli)
- **`1647 B1 [176]`:** Boldly underlined 3-digit singleton nomenclator code; unresolved without a second attestation or external key.
- **`1642 A4 [51]`:** Un-underlined terminal sign of Run 1 after `con Parma`; flagged as candidate closing null/stop alongside an unresolved nomenclator alternative.

---

## 2. Forni (`targets/testi1630/dudout/forni/` - Post-Measure Addendum Only)

No change is proposed to frozen `key_forni.tsv` or `MEASURE.txt`. Native-resolution crops of `c. 54r` (`00706b64-4842-44b4-b21d-c983091d6080`, `4951x7051`, `pct:25` SHA-256 `5ff4cfd1f1ec9c809051230e021d93f01aefcd1c58091171a42427fd5065e561`) and `c. 53r` (`9ff9cd89-8cb2-4330-9679-8ae82021cb39`, `5249x7595`, `pct:25` SHA-256 `0d7f4b3972c4fefdee38fbc61c0503bbcc71abc61c46c6b76991d1d114cfe013`) show:

1. **`c. 54r` `[dimorato]` -> `dicifrato` (`di Cifratto`):**
   - Period clear header line 3 (previously marked illegible) reads **`ed'io stesso ho di Cifratto [dicifrato] la sua lettera`** (i.e. Forni personally deciphered the Duke's 22 July cipher `c. 53r` without a secretary).
   - In cipher line `54r-03`, the 3rd sign is the curled-arm tau **`U` (`f/z`)**, identical to `U:` directly above it in `54r-02` (`altez:a`), not slashed-circle `F` (`m`).
   - Across the five places where upstream transcribed crossed-slash `f`: `54r-06a` (`espress[o] ordine`) is visually plain **`l` (`o`)** with no crossbar; `54r-06b` (`stimando che [per] servirla`) is the plain-text crossed-`p` abbreviation **`per`** (identical to `per` on `54r-08`); and the three genuine occurrences of crossed-slash `f` all read **`i`**: `54r-05` `sarei`, `54r-07` `discorssi`, and `54r-03` `dizirato` (single-`U` haplography for `dizifrato` / `dicifrato`).
2. **`c. 54r` `Curequi` / `qurequi`:** Clear header line 4 reads **`fra Curequi, e me`**, matching cipher `qurequi` - the contemporary Italian phonetic spelling of **Charles I de Blanchefort, duc de Crequy**, French ambassador extraordinary to Rome (June 1633 - July 1634), who left Rome in July 1634 northward via Florence/Venice.
3. **`c. 54r` clear line 5:** Reads **`e si puo assicurare che`** (not *animare*).
4. **`c. 53r` line 10 (`diuete`):** The 2nd sign carries the diagonal up-right stem of `l` (`o`) with a heavy ink blot at its base, supporting **`dovete`**.
5. **`c. 53r` line 17 (`del H`):** Lacks any cipher overbar, differs in shape from barred block `H` (`q`) in `53r-13` (`quando`), and is followed by a period (`.`) - a plain-script/nomenclator abbreviation rather than cipher letter `q` (exact referent remains open).

---

## 3. Proposed Minimal PR Scope & Verification

- Update `targets/testi1630/ottonelli/` (`key.tsv`, `transcription-1642.txt`, `words.txt`, `reading-1642.md`, `reading-1647.md`, `README.md`, `replay.py`) and `targets/testi1630/profile.json` (`f4` read share).
- Append a dated post-measure note to `targets/testi1630/NOTES.md`, `dudout/forni/reading_c54r_1634-07-25.md`, and `dudout/forni/reading_c53r_1634-07-22.md` without modifying frozen `key_forni.tsv` or `MEASURE.txt`.
- Attached packet (`replay_cat1567.py`, `verify_cat1567.py`, `cat1567_key.tsv`, `cat1567_verified.json`, `REPORT_cat1567.md`, `LICENSE`) reproduces every count, digit stream, literal output, and hypergeometric p-value using Python 3.12 stdlib only (read-only by default).

---

*Attribution & License: Prepared by Google Gemini (via Google Antigravity). Original code, transcriptions, statistical analyses, and documentation are released under a scoped MIT License (`LICENSE`). Source manuscript images are held by the Biblioteca Estense Universitaria, Modena (Lodovico / EDL, CC BY-NC-SA) and are not redistributed.*
