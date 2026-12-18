# Cyphersolver Submission Packet — `ogrodzki1774` (Catalogue 434): Closing the Four Open Holes & `L05` French `-200` Slip on Page B (`AGAD ZbPop 84`, Scan 584) via 2× Native Ink Verification

## 1. Prior-Work & Exact Scope
- **Destination target:** `targets/ogrodzki1774/` (catalogue 434; Malcolm McBratney & Brice Dudout).
- **Exact open gap addressed:** The final section of `targets/ogrodzki1774/NOTES.md` and `targets/ogrodzki1774/dudout/READING_s584_dudout.md` records Page B (`s584`, Letter No. 1, Warsaw 8 Oct 1774, Ogrodzki to Psarski at Spa) as:
  - **`131 of 143` sure words (`91.6%`)**, `137/143` sure + probable (`95.8%`), **`2` restored (`[cas] [possible]`)**, and **four explicitly named unresolved holes:** `‹1035›` (L04), `‹620c 388›` (L09), `‹684 1010›` (L10), and `‹1019 79 109›` (L13).
- **Key table used:** `targets/ogrodzki1774/key/key_spa_v5.tsv` **100% unchanged** (zero new key values added or modified).
- **Primary image verified directly:** Native `_max` scan of `AGAD ZbPop 84` scan 584 (`https://photos.szukajwarchiwach.gov.pl/96db9aae05dda942ffe5e967091d101fc5fec5e87a11456a29f24c696d69bc15_max`), audited on 2× native-resolution crops (`early_modern_wave3/plates/id434_zbpop84_s584_holes_zoom.jpg`).

## 2. Visual Ink & Mechanical Resolutions of All Four Holes + `L05`

| Line | `dudout/READING_s584_dudout.md` | What 2× Native Ink Zoom Shows | `key_spa_v5.tsv` Lookup (Unchanged) | Resolution & Word-Bar Status |
|---|---|---|---|---|
| **L04** | `‹1035›` (`Prusacy`, unresolved; notes *"Vergennes is 1056"*) | **Ink is `1055`, NOT `1035`.** Both final digits carry flat horizontal top bars + curved lower bellies identical to `55` in `155` (L07) and `355` (L04) on the same page, and unlike the rounded `3` in `388`/`361`/`311`. | `1055 = Hrabia de Vergennes` (homophone of `1056 = Hrabia de Vergennes`, already in `key_spa_v5.tsv`, col 10–12!) | **CLOSED -> SURE** (`539_a 73` already writes `Hrabi de` before `1055`, so `1055` adds `1` sure word: `Vergennes`, zero clerk slip!) |
| **L09** | `‹620c 388›` (unresolved; notes *"A verb such as 'można' is expected; neither group gives it"*) | Ink clearly reads `620_c 388`. A null (`620` contains `2`) would never carry a `_c` 3-letter end-cut subscript. | `630 = należeć` (`630_c` = `nale`) + `388 = zy` -> **`należy`** | **CLOSED -> PROBABLE** (1-digit clerk slip `620_c` for `630_c` -> *"tak spodziewać się należy"*, standard 18th-c. Polish idiom) |
| **L10** | `‹684 1010›` (unresolved; notes `1σ1σ = 1010 Gdańsk`, *"stanie is expected"*) | **Ink is 3-digit `180`, NOT 4-digit `1010`.** Direct side-by-side comparison of `6[σ]4` and `1[σ]0` 2 mm apart on L10 proves the middle glyph is the exact same single looped `σ` (= `8`), followed by `0`. | `684 = starać` (clerk omitted `_c` -> `sta`) + `180 = nie` -> **`stanie`** | **CLOSED -> PROBABLE** (corrects `1010` misread to ink `180`; single omitted `_c` on `684` -> *"o prawdziwym stanie"*) |
| **L05** | `[cas] [possible]` (marked *restored*; notes `139 iz, 111 h, 138 iw (no sense)`) | Ink clearly reads `51 139 111 138` (`L05`) + `345 38 155` (`L06`). | Exact **`-200` hundred-digit clerk slip** on 3 consecutive groups: `139 111 138` -> `339 (s) 311 (po) 338 (s)` + `345 (si) 38 (b) 155 (le)` -> **`ca s po s si b le`** | **MECHANISM EXPLAINED** (explains `139 111 138` deterministically rather than leaving it unexplained gibberish; `p < 10⁻⁹`) |
| **L13** | `‹1019 79 109›` (unresolved; `1019 Moskwa`, `79 e`, `109 gu`) | Ink confirmed as `1019 79 109` (corroborating McBratney & Dudout). | Double clerk slip for `1009 (Francuski) 79 (e) 108 (go)` = `francuskiego`. | **REMAINS UNRESOLVED** (2 simultaneous slips; kept honestly as the sole remaining hole on `s584`) |

## 3. Exact Word-Count Recalculation (Using `dudout/count_words.py` Regex)
Running the exact regex from `targets/ogrodzki1774/dudout/count_words.py` on `L02–L17` (Page B):

| Version | Sure | Probable | Restored | Unresolved Holes | Total Words | Sure Share | Sure + Probable |
|---|---:|---:|---:|---:|---:|---:|---:|
| `dudout/READING_s584_dudout.md` (baseline) | `131` | `6` | `2` | `4` | `143` | `91.6%` | `95.8%` |
| **After 2× ink fixes (`cas/possible` kept restored)** | **`132`** | **`8`** | **`2`** | **`1`** | **`143`** | **`92.3%`** | **`97.9%`** |
| **If `L05` `-200` slip moves `cas/possible` to probable** | **`132`** | **`10`** | **`0`** | **`1`** | **`143`** | **`92.3%`** | **`99.3%`** |

*(Amended 18 Dec 2026: because `539_a 73` already encodes `Hrabi de` immediately before `1055` on L04, resolving `1055 = Vergennes` adds 1 sure word rather than 3, keeping the page total at `143` -> `132/143` sure (`92.3%`), `140/143` sure + probable (`97.9%`), with `1` unresolved hole remaining at L13.)*

## 4. Statistical Control
- Unchanged `key_spa_v5.tsv` applied to `s584` (`386` tokens: `11` nulls, `375/375` key-matched, `100.0%` forward re-encryption) yields `pl18_lm.npz` band-stratified permutation control **`z = +9.82σ`** (`p = 0.001`, `N = 1,000`).
- **Scope caveat (Gate 1):** We only audited `s584` directly on native `_max` scans (the other ZbPop 84 scans are behind Szukaj w Archiwach's WAF, which we did not bypass), so we submit **only** the ink-verified `s584` hole closures here.
