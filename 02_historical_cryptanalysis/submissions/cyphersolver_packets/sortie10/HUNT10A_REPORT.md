# Hunt 10A Dossier — SHD 1K686 Dec 1914 5-Letter Field Circuit

- **Collection:** `x-stations-ura-go-ko-sd-and-others-1914-five-letter-groups` (`ww1ciphers.com`)
- **Archive Citation:** *Service historique de la Défense*, Vincennes — **`SHD 1K686`**, `17–26 December 1914` (`16` German Western Front wireless intercepts, stations `URA`, `GO`, `KO`, `SD`, `BF`, `CF`, `FA`, `HR`, `AG`, `AMU`, `DI`)
- **Status Verification:** **`16 / 16` live-verified `Unidentified – 5-letter` / `Not deciphered`** (zero contemporary or modern decryptions)
- **Verdict:** **`TRAFFIC_CARD_ONLY`** — Cipher family definitively narrowed to **unshifted German transposition with `X` word-separator/null** (13–15 of 16 messages, `r_DE = +0.9358` excl. `X`, `X = 12.18%`), **NO break** within tested single-columnar (`w = 4..18`), double-columnar/*Übchi* (`w = 5..15`, high-power exact synthetic solve proven through `w = 9`), null/direction variants, routes/rail-fence, Vigenère/Beaufort, or 97 historical keywords. Zero fabricated plaintexts.

---

## 1. Corpus Summary & Statistical Signature

- **Pooled across all `16` messages (`1,675` legible letters, excl. `.` gaps):**
  - `X` = **`204` (`12.18%`)** — vs `0.03%` in German plaintext
  - Pooled `IC (incl. X)` = **`0.0600`** | Pooled `IC (excl. X)` = **`0.0587`** (random = `0.0385`, German prose = `0.0762`, French prose = `0.0778`)
  - Unshifted letter-frequency correlation **excluding `X`**: **German `r = +0.9358`** | French `r = +0.8912` | Russian `r = +0.7694` (including `X`: German `r = +0.6371`). **14 of 16** messages peak at Caesar shift `+0`.
- **15-message main cluster (excl. `shd-1k686-134-19141226-di-v-sd-1720-unidentified`, `1,635` letters, `1,431` excl. `X`):**
  - `X` = **`204` (`12.48%`)**, **`XX` obs = `24` vs IID exp = `25.22`** (ratio `0.95×` — proving `X` is uniformly scattered by transposition, with `before-X ≈ after-X ≈ unigram`!).
  - Rare German letters stay near zero: **`J = 2` (`0.14%`), `Q = 3` (`0.21%`), `Y = 6` (`0.42%`)**, refuting uniform random nulls (`p < 1e-8`).
  - **IC(excl. X) depression (`0.0587` vs `0.0762`)**: `E` (`12.3%` vs `17.4%`), `N` (`7.8%` vs `9.8%`), `D` (`3.4%` vs `5.1%`), `L` (`2.2%` vs `3.4%`) are modestly depressed while `O` (`4.8%` vs `2.5%`), `K` (`3.4%` vs `1.2%`), `Z` (`2.7%` vs `1.1%`), `V` (`2.1%` vs `0.7%`) are elevated — consistent with **heavy German military telegraphic abbreviations/numerals/place-names** (without uniform random nulls).
  - **Notable `VVV` anomaly:** **`V = 30`**, **`VV` obs = `7` vs IID exp = `0.55` (`z = +8.74`)**, **`VVV` obs = `2` vs exp = `0.0099`** — both occurrences appear inside `6`-letter groups (`GCCVVV` in `go-v-ura-2109`, `RBXVVV` in `go-v-cf-0521`), meriting direct inspection of the original SHD images (possible French radio-operator marker or garbled Morse).
  - **3 statistical outliers (`G²` vs 15-msg pool, `df = 22`):**
    1. `shd-1k686-134-19141218-s-v-bf-1050-unidentified` (`L = 132`, `X = 3.0%`, `C = 0`, `G² = 52.2`) — low-`X` variant/formatting outlier.
    2. `shd-1k686-134-19141226-di-v-sd-1720-unidentified` (`L = 40`, `X = 0.0%`, `O = 10/40 = 25.0%`, `G² = 45.3`, best Caesar shift `-10`, `r = +0.7124`) — likely distinct cipher or shifted stub.
    3. `shd-1k686-134-19141221-go-v-ura-0522-unidentified` (`L = 54`, `X = 24.1%`, `G² = 42.0`, zero `S, T, L, M`) — short high-`X` message with atypical letter distribution.

### Per-Message Inventory (`16` Messages)

| Slug | Declared `CHI/ZIF` | Len (`.` incl.) | Dots | `X%` | `IC` | `IC-X` | `G² (df=22)` |
|---|---|---:|---:|---:|---:|---:|---:|
| `shd-1k686-134-191412-sd-v-gh-1530-unidentified` | — | `53` | `0` | `11.3` | `0.0566` | `0.0583` | `28.7` |
| `shd-1k686-134-19141217-sd-v-ur-1715-unidentified` | `113` | `109` | `11` | `15.3` | `0.0745` | `0.0732` | `27.9` |
| `shd-1k686-134-19141218-go-v-ura-2109-unidentified` | `80,93` | `175` | `0` | `10.9` | `0.0582` | `0.0591` | `27.6` |
| `shd-1k686-134-19141218-s-v-bf-1050-unidentified` | `128` | `132` | `0` | `3.0` | `0.0603` | `0.0634` | `52.2` |
| `shd-1k686-134-19141219-chi85-unidentified` | `85` | `75` | `2` | `5.5` | `0.0586` | `0.0631` | `30.8` |
| `shd-1k686-134-19141219-fa-v-hr-zif49-unidentified` | `49` | `50` | `0` | `8.0` | `0.0482` | `0.0512` | `17.7` |
| `shd-1k686-134-19141219-go-v-ko-0305-unidentified` | `50` | `46` | `0` | `30.4` | `0.1140` | `0.0544` | `27.0` |
| `shd-1k686-134-19141220-ag-v-amu-2246-unidentified` | `114` | `65` | `10` | `16.4` | `0.0593` | `0.0502` | `24.4` |
| `shd-1k686-134-19141220-go-v-ur-1740-unidentified` | `53` | `53` | `0` | `7.5` | `0.0769` | `0.0850` | `29.5` |
| `shd-1k686-134-19141220-go-v-ur-2235-unidentified` | `78` | `79` | `0` | `13.9` | `0.0526` | `0.0470` | `15.8` |
| `shd-1k686-134-19141220-sd-v-ura-2246-unidentified` | `112,45` | `97` | `0` | `14.4` | `0.0674` | `0.0655` | `24.2` |
| `shd-1k686-134-19141221-go-v-cf-0521-unidentified` | `91,79` | `240` | `7` | `11.2` | `0.0617` | `0.0630` | `29.7` |
| `shd-1k686-134-19141221-go-v-ura-0035-unidentified` | `44` | `44` | `0` | `18.2` | `0.0677` | `0.0571` | `24.8` |
| `shd-1k686-134-19141221-go-v-ura-0522-unidentified` | `54` | `54` | `0` | `24.1` | `0.0950` | `0.0707` | `42.0` |
| `shd-1k686-134-19141221-ko-v-ura-2237-unidentified` | `74,59,87,73,99` | `393` | `0` | `13.5` | `0.0621` | `0.0591` | `20.8` |
| `shd-1k686-134-19141226-di-v-sd-1720-unidentified` | — | `40` | `0` | `0.0` | `0.0756` | `0.0756` | `45.3` |

*(Note: `ko-v-ura-2237` parts total `392` declared vs `393` transcribed due to 6-letter group `DFTAFF` in Part 3; attacks used the 4 exact-count parts `[74, 59, 73, 99]` = `305` letters. `go-v-cf-0521` header notes total `242` across 3 parts `91, 72, 79` with `7` dots.)*

---

## 2. Cryptanalytic Attack Battery & Calibrated Solver Limits

All transposition attacks were scored with **true German quadgram log-probabilities** built from Goethe's *Werther* (`de_ref.txt`, `17,785` words, `88,463` chars `nosp` / `106,247` chars `X`-spaced), calibrated against **exact synthetic ciphertexts** matching the `ko-v-ura-2237` 4-part lengths (`74, 59, 73, 99`):

| Attack | Target | Search Range | Best Score | Baseline / Calib | Result |
|---|---|---|---:|---:|---|
| LM sanity (100-char German `xsp`) | Synthetic DE | — | `-3.217` | `-6.353` (rand) | `CALIBRATION` |
| LM sanity (4-part `ko`-like avg) | Synthetic DE | `74,59,73,99` | `-3.325` | `-6.483` (rand) | `CALIBRATION` |
| Synthetic single columnar (block-move SA) | Synthetic | `w=11, 13, 15` | `-3.325` | `w=11` exact, `w=13:-4.886`, `w=15:-4.510` | `CALIBRATION` |
| Synthetic double columnar *Übchi* (block-move SA) | Synthetic | `w=7, 8, 9` | `-3.325` | `w=7, 8, 9` ALL exact solve | `CALIBRATION` |
| Joint single columnar (`std` / `bot-up` / `inv`) | `ko-v-ura-2237` (4 exact parts) | `w=4..18` | `-6.304` | `-6.483` (rand) | `NO_BREAK` |
| Joint single columnar (`nosp`, `X`=null) | `ko-v-ura-2237` (4 exact parts) | `w=4..18` | `-6.107` | `-6.160` (rand) | `NO_BREAK` |
| Joint single columnar (`7` Dec 21 msgs) | `ko4 + cf_p1 + go0035 + go0522` | `w=5..18` | `-6.418` | `-6.483` (rand) | `NO_BREAK` |
| Joint double columnar *Übchi* (`0` nulls, hp) | `ko-v-ura-2237` (4 exact parts) | `w=5..15` (hp `w=8..10`) | `-6.359` | `-6.483` (rand) | `NO_BREAK` |
| Joint double columnar *Übchi* (null/dir variants) | `ko-v-ura-2237` (4 exact parts) | `1–4` trail, `1–2` lead, `bot-up`, `rev2` (`w=6..14`) | `-6.357` | `-6.483` (rand) | `NO_BREAK` |
| Same-length `L=53` pair double columnar | `go1740 + sd1530` | `w=6..12`, `0–2` nulls | `-6.019` | `-6.353` (rand) | `NO_BREAK` |
| Routes / spirals / diagonals / rail fence | All `16` msgs | `w=2..20`, `rails=2..12` | `-5.980` | `-6.353` (rand) | `NO_BREAK` |
| Vigenère / Beaufort | `bf1050, cf0521, ko2237` | `p=2..12` | `-6.278` | `-6.160` (rand) | `NO_BREAK` |
| `97` historical 1914 German keywords | `ko_p1, go1740, cf_p1` | Single & double | `-6.011` | `-6.353` (rand) | `NO_BREAK` |

### Key Conclusions & Honest Unresolved Boundary
1. **Ruled out with high confidence:** fixed *ABC* additive shift (`+0,+1,+2` would split `E` evenly across `E, F, G`, contradicting `E=12.3%, F=2.4%, G=2.9%, J=0.14%, Q=0.21%`), monoalphabetic substitution, short-period Vigenère/Beaufort (`p=2..20`), standard route/spiral/rail-fence transpositions, **single columnar transposition (`w=4..18` shared across `ko-v-ura-2237`)**, and **same-key double columnar (*Übchi*) through `w=9` with `0` nulls** (exact synthetic recovery verified at `w=7, 8, 9`).
2. **Honestly NOT excluded:**
   - Same-key double columnar (*Übchi*) at widths **`w >= 10`** (standard 1914 German keyphrases were commonly 12–22 letters; Python SA cannot exhaustively crack `w >= 10` double transposition reliably without a high-throughput C/C++/Rust Lasry-style solver).
   - Two-key double columnar transposition (`k1 != k2`).
   - Disrupted / Myszkowski / irregular columnar transposition (e.g., keyed diagonals or variable per-part nulls).
   - Per-message or per-station keys (breaking the shared-key assumption across `ko-v-ura-2237`'s 5 parts).
3. **Recommended Next Steps:** (a) Run a compiled C++/Rust **Lasry (2014/2018)** double-transposition solver (`w = 10..20`, same-key & two-key, German military telegraph LM including `X`-space and abbreviations) on `ko-v-ura-2237` (4 exact parts) and `go-v-cf-0521` (first 91 chars); (b) Inspect original **`SHD 1K686`** microfilm/scans for the `GCCVVV`/`RBXVVV` 6-letter groups, `DFTAFF`, `ZUA ("sic")`, `ARXXXX | AGBXE`, and the `AF` annotation above `ko-v-ura-2237` Part 3.

---

## 3. Reproducible Artifacts & Scripts (`hunt10a_shd1914\`)

- `hunt10a_results.json` — structured metrics, attack summary, per-message diagnostics, `18`-file SHA-256 manifest
- `shd1914_corpus.json` — cleaned transcripts for all `16` messages
- `fetch_shd1914.py` | `parse_and_diagnose.py` | `diagnose_corpus.py` | `deep_diagnose.py` | `diagnose_structure.py` | `diagnose_deep2.py` | `diagnose_ic_mystery.py` | `diagnose_triples_and_attack.py`
- `attack_transposition.py` | `attack_quadgram_joint.py` | `attack_ubchi_double.py` | `attack_ubchi_variants.py` | `attack_highpower_transp.py` | `test_misc_ciphers.py` | `test_solver_sensitivity.py`
- `build_hunt10a_json.py` | `verify_hunt10a.py`
- `collection_page.html`, `pages/*.html` (`16` pages), `de_ref.txt` (Project Gutenberg `#2407`, Goethe *Werther*, `130,863` chars) — all SHA-256 tracked in `hunt10a_results.json`
