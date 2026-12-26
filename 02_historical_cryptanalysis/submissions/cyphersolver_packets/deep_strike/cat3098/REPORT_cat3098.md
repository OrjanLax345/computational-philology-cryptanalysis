# Research Report: SHD 1K686, 4–6 March 1915 (`HU v HR`) — Catalogue #3098, #3097, and Linked Sibling #3311

**Attribution:** Google Gemini (via Google Antigravity)
**Disposition:** Reproducible negative & structural research note (answering `dbourdeau/cyphersolver` issue #915). **Not a decipherment.** All three messages (43, 38, and 39 letters) fall far below the 300-letter measurable floor, and transposition-independent distributional tests decisively reject standard German `ABC(0,1,2)` against both textbook German and empirical SHD 1K686 ABC sibling corpora.

---

## 1. Catalogue Status, Issue #915 Context & Archival Sweep

- **Catalogue entries #3098 and #3097 (`dbourdeau/cyphersolver` `CATALOGUE.md` / `catalogue.json`):**
  - **#3098** (`1915-03-04`, `HU v HR 1045`, 43 letters in 9 groups, intercepted at Verdun) and **#3097** (`1915-03-04`, `HU v HR 1040`, 38 letters in 8 groups, intercepted at Toul) remain open (`◇`).
  - Closed issue **#915** (23 Nov 2026; review round 30 Nov 2026) reported a negative 16-variant test of the March 4 18-column day key against 200 random keys, with no script or variant specification committed to the repository.
  - Both catalogue entries record the explicit open item: *"Which 16 variants were run is not on record."* The maintainer closing note on #915 requested a short reproducible `research/` note placing the pre-registration, script, and 16 variants on record.
- **Status on The WWI Cipher Repository (`ww1ciphers.com`):**
  - Out of 91 messages filed under `ABC field cipher`, 89 are deciphered; **#3097** and **#3098** are the only two undeciphered entries. Neither page attaches an archival scan (`no-image`).
  - Note 1 on #3098 records that a contemporary French worksheet writes out the letters with the ABC shifts undone and tests grids under the 18-column day key `3 8 2 4 9 14 13 7 10 6 15 1 16 17 11 5 18 12` (`MAR04_18`).
- **Cross-catalogue archival discovery — Linked sibling #3311 (`1915-03-06`, `HU v HR 0940`):**
  - A full sitemap sweep of `ww1ciphers.com` identified a third contemporaneous `HR -> HU` (`HU v HR`) letter intercept from the exact same archival dossier (`SHD 1K686`): **Catalogue #3311** (`shd-1k686-134-19150306-hu-v-hr-0940-unidentified`, 6 March 1915, 09:10, `HU v HR 0940 CHI 39`, intercepted at the Eiffel Tower `FL`, 39 letters).
  - Although filed under *Unidentified German Codes* rather than *ABC field cipher*, #3311 matches #3097 and #3098 in station direction (`HR -> HU`), morning dispatch window (`0940` vs `1040`/`1045`), message length (`39` vs `38`/`43` letters), complete absence of `J`, `S`, and `T` (`J=0, S=0, T=0`), and elevated `X+Y+Z` rate (`5/39 = 12.8%`).
  - Furthermore, #3311 has high unigram cosine similarity with #3097 (`cos = 0.775`, compared with `0.575` for `#3097` vs `#3098` and `0.600` for `#3098` vs `#3311`), shares five bigrams (`AZ`, `BX`, `LE`, `XA`, `ZM`), and shares the trigram `AZM` (`UMXAZM` in #3097; `BAZML` in #3311).
  - Because the three `HU v HR` intercepts were captured independently by **three different French receiving stations** (Toul, Verdun, and the Eiffel Tower) across two days (4 and 6 March 1915), the shared `J=0, S=0, T=0` and `XYZ = 13.3%` anomaly is intrinsic to the `HR -> HU` encipherment rather than a local reception artifact or clerk transcription error.

---

## 2. Verbatim Transcripts & Contemporaneous Mechanics

All ciphertexts below are extracted programmatically from the WWI Cipher Repository pages and asserted verbatim in `verify_cat3098.py`:

- **Cat #3098** (`shd-1k686-134-19150304-hu-v-hr-1045-abc`, 43 letters, intercepted at Verdun):
  - Header: `4 MARS ( de VERDUN ) 9 h 45 HU v HR I045 CHI 43:`
  - Text: `AXNNB GLOLN XXLNU EGYHN IRKAN VZYZD QENEW OILLR PPU`
  - Missing letters (26-letter alphabet): `C, F, J, M, S, T` (`IC = 0.0509`, `XYZ = 7/43 = 16.3%`, `S+T = 0`)
- **Cat #3097** (`shd-1k686-134-19150304-hu-v-hr-1040-abc`, 38 letters, intercepted at Toul):
  - Header: `4 MARS ( de TOUL ) 9 h 53 HU v HR I040 CHI 38:`
  - Text: `RLABX FOELE KZPAU FUAMR LMAFF UMXAZ MWUCE KWN`
  - Missing letters (26-letter alphabet): `D, G, H, I, J, Q, S, T, V, Y` (`IC = 0.0555`, `XYZ = 4/38 = 10.5%`, `S+T = 0`)
- **Cat #3311** (`shd-1k686-134-19150306-hu-v-hr-0940-unidentified`, 39 letters, intercepted at Eiffel Tower `FL`):
  - Header: `du 6 MARS , le 6 MARS ( FL ) 9 h IO HU v HR 0940 CHI 39:`
  - Text: `ARXMB XXAYM LEQRD MBRFL BAZML FAEEE VOREN ODAR`
  - Missing letters (26-letter alphabet): `C, G, H, I, J, K, P, S, T, U, W` (`IC = 0.0648`, `XYZ = 5/39 = 12.8%`, `S+T = 0`)

### Contemporaneous SHD 1K686 Keys & Controls
- **`MAR04_18`** = `[3, 8, 2, 4, 9, 14, 13, 7, 10, 6, 15, 1, 16, 17, 11, 5, 18, 12]` (18 columns): verified active across solved SHD 1K686 ABC traffic from 21 February through 16 March 1915, including both **single columnar transposition + ABC** (`DO v BF 1615`, 4 March) and **double columnar transposition + 3 intermediate nulls `XYZ` + ABC** (`BF v DO 1035`, 6 March).
- **`MAR04_10_ZB`** = `[10, 1, 7, 4, 6, 5, 2, 9, 3, 8]` (10 columns): used on 4 March 1915 for plain Übchi (`ZB v BF 1745`).
- **`MAR20_19`** = `[8, 16, 1, 10, 9, 4, 11, 14, 2, 18, 12, 3, 5, 15, 17, 13, 6, 19, 7]` (19 columns): replaced `MAR04_18` by 20 March 1915.

---

## 3. Positive Controls & Pre-Registered 16-Variant Negative Test

Scoring uses a self-contained deterministic German 25-letter (`I=J`) trigram log-probability model built from the top 2,500 trigrams (`98.3%` probability mass) of `dbourdeau/cyphersolver` `lang/lexicons/de.json.gz` (floor `-22.027`).

### Positive Controls (Exact Recovery on `MAR04_18`)
| Control Message | Date | Len | Variant | Trigram Score | `chi2` (`GER_ABC`) | `chi2` (`EMP_558`) | Recovered Plaintext Prefix |
|---|---|---:|---|---:|---:|---:|---|
| `DO v BF 1615` (`19150304-do-v-bf-1615-abc`) | 4 Mar 1915 | 134 | `V01` (`1T std down row`) | **-9.862** | 32.9 | 57.5 | `RAPPORTFEBRUARUNDANGABEUEBEREISENBAHNFAHRTUND` |
| `BF v DO 1035` (`19150306-bf-v-do-0941-double-transposition`) | 6 Mar 1915 | 64 | `V09` (`2T std down row ne3`) | **-10.227** | 30.4 | 20.3 | `BITTEMITTEILULGVONERGEBNISDERHEUTIGENORTSBEST` (pass-1 suffix `XYZ`) |

### Pre-Registered 16-Variant Grid (`V01`–`V16`)
Each variant applies columnar transposition decryption with key `MAR04_18` (2 pass modes: `1T` with `0` nulls or `2T` with `3` intermediate end-nulls × 2 key interpretations: `std` rank-sorted columns or `inv_perm` direct 1-based column indices × 2 column fill directions: `down` or `up` × 2 row read orders: `row` left-to-right or `row_rl` right-to-left), followed by standard `-ABC(0,1,2)` unshifting in the 25-letter alphabet (`I=J`).

| ID | Pass | Key Order | Col Dir | Row Read | Nulls | #3098 (`1045`) | #3097 (`1040`) | #3311 (`0940`) |
|---|---|---|---|---|---:|---:|---:|---:|
| `V01` | 1T | `std` | `down` | `row` | 0 | -20.778 | -20.567 | -19.463 |
| `V02` | 1T | `std` | `down` | `row_rl` | 0 | -18.915 | -19.564 | -19.600 |
| `V03` | 1T | `std` | `up` | `row` | 0 | -20.181 | -21.328 | -19.463 |
| `V04` | 1T | `std` | `up` | `row_rl` | 0 | -19.907 | -20.313 | -19.280 |
| `V05` | 1T | `inv_perm` | `down` | `row` | 0 | -20.480 | **-18.293** | -20.556 |
| `V06` | 1T | `inv_perm` | `down` | `row_rl` | 0 | -19.810 | -19.854 | -19.163 |
| `V07` | 1T | `inv_perm` | `up` | `row` | 0 | -20.475 | -18.831 | -20.556 |
| `V08` | 1T | `inv_perm` | `up` | `row_rl` | 0 | -19.187 | -19.746 | -19.880 |
| `V09` | 2T | `std` | `down` | `row` | 3 | -18.597 | -20.527 | -21.343 |
| `V10` | 2T | `std` | `down` | `row_rl` | 3 | -19.997 | -20.510 | -19.357 |
| `V11` | 2T | `std` | `up` | `row` | 3 | -19.321 | -20.003 | -20.888 |
| `V12` | 2T | `std` | `up` | `row_rl` | 3 | -18.530 | -21.241 | **-18.121** |
| `V13` | 2T | `inv_perm` | `down` | `row` | 3 | -21.722 | -20.446 | -20.826 |
| `V14` | 2T | `inv_perm` | `down` | `row_rl` | 3 | -21.383 | -19.188 | -19.556 |
| `V15` | 2T | `inv_perm` | `up` | `row` | 3 | -19.803 | -21.271 | -20.522 |
| `V16` | 2T | `inv_perm` | `up` | `row_rl` | 3 | **-18.196** | -18.887 | -20.892 |

### Summary vs. 200 Random 18-Column Keys (Seed `20261226`)
| Message | Len | `MAR04_18` Best (Variant) | 200-Random Best | 200-Random Median | Empirical Rank `p` | Result |
|---|---:|---|---:|---:|---:|---|
| **#3098 (`1045`)** | 43 | `-18.196` (`V16`) | `-16.117` | `-18.282` | `0.425` | **NEGATIVE** (~8.0 nats worse than German) |
| **#3097 (`1040`)** | 38 | `-18.293` (`V05`) | `-14.691` | `-17.988` | `0.670` | **NEGATIVE** (~8.1 nats worse than German) |
| **#3311 (`0940`)** | 39 | `-18.121` (`V12`) | `-16.990` | `-18.922` | `0.135` | **NEGATIVE** (~7.9 nats worse than German) |

---

## 4. Transposition-Independent Unigram Rejection (Textbook + Empirical SHD 1K686 Controls)

Because columnar transposition (single, double, or arbitrary) never alters letter multiplicities, any ciphertext produced from standard German plaintext under `ABC(0,1,2)` (25-letter alphabet without `J`) must match the shifted unigram distribution regardless of the transposition key.

To rule out artifacts of textbook prose frequencies (e.g., German military telegrams using `X` as a word separator), we test against **four** null models via 10,000 Monte Carlo trials each (`seed = 42`, reproducible in `verify_cat3098.py`):
1. **`GER_ABC`:** Textbook German 25-letter unigrams convolved with `(0,1,2)` (`E[S+T] = 11.60%`, `E[XYZ] = 2.03%`).
2. **`EMP_558`:** Empirical unigram distribution of **7 contemporaneous solved SHD 1K686 Feb–Mar 1915 ABC messages** (`558` letters total: `19150221-tl-v-bf-1100-abc`, `19150228-zn-v-pm-1645-abc`, `19150306-bf-v-do-1050-abc`, `19150307-do-v-bf-1715-abc`, `19150315-do-v-bf-1645-abc`, `19150316-bf-v-do-1136-abc`, `19150320-hr-v-cu-1030-abc`). Real military `X` word-separators raise empirical `XYZ` from `2.03%` to **`6.27%`** (`35/558`), while `S+T` remains **`11.83%`** (`66/558`).
3. **`EMP_756`:** Extended 9-sibling SHD 1K686 ABC corpus adding the two March 4/6 positive controls `DO v BF 1615` and `BF v DO 1035` (`756` letters: `E[S+T] = 11.77%`, `E[XYZ] = 5.82%`).
4. **`UNIF_25`:** Uniform 25-letter alphabet without `J` (`E[S+T] = 8.00%`, `E[XYZ] = 12.00%`).

| Null Model | Target Slice | `n` | IC | `chi2` (`p_MC`) | `cos` (`p_MC`) | `XYZ` (`p_MC`) | `S+T` (`p_exact`) |
|---|---|---:|---:|---:|---:|---:|---:|
| **`GER_ABC`** | `#3098` (`1045`) | 43 | 0.0509 | `75.5` (`0.0000`) | `0.662` (`0.0003`) | `7/43 = 16.3%` (`0.0000`) | `0` (`4.98e-03`) |
| (`S+T=11.60%`, | `#3097` (`1040`) | 38 | 0.0555 | `76.3` (`0.0001`) | `0.650` (`0.0003`) | `4/38 = 10.5%` (`0.0068`) | `0` (`9.23e-03`) |
| `XYZ=2.03%`) | **Pooled Mar 4 (`81L`)** | **81** | **0.0485** | **`112.5` (`0.0000`)** | **`0.739` (`0.0000`)** | **`11/81 = 13.6%` (`0.0000`)** | **`0` (`4.60e-05`)** |
| | `#3311` (`0940`, 6 Mar) | 39 | 0.0648 | `93.2` (`0.0000`) | `0.554` (`0.0000`) | `5/39 = 12.8%` (`0.0011`) | `0` (`8.16e-03`) |
| | **Pooled All 3 (`120L`)** | **120** | **0.0536** | **`176.1` (`0.0000`)** | **`0.710` (`0.0000`)** | **`16/120 = 13.3%` (`0.0000`)** | **`0` (`3.75e-07`)** |
| **`EMP_558`** | `#3098` (`1045`) | 43 | 0.0509 | `61.1` (`0.0008`) | `0.637` (`0.0001`) | `7/43 = 16.3%` (`0.0158`) | `0` (`4.46e-03`) |
| (`S+T=11.83%`, | `#3097` (`1040`) | 38 | 0.0555 | `89.8` (`0.0000`) | `0.594` (`0.0000`) | `4/38 = 10.5%` (`0.2049`) | `0` (`8.37e-03`) |
| `XYZ=6.27%`) | **Pooled Mar 4 (`81L`)** | **81** | **0.0485** | **`103.0` (`0.0000`)** | **`0.695` (`0.0000`)** | **`11/81 = 13.6%` (`0.0111`)** | **`0` (`3.73e-05`)** |
| | `#3311` (`0940`, 6 Mar) | 39 | 0.0648 | `120.5` (`0.0000`) | `0.508` (`0.0000`) | `5/39 = 12.8%` (`0.0971`) | `0` (`7.38e-03`) |
| | **Pooled All 3 (`120L`)** | **120** | **0.0536** | **`190.2` (`0.0000`)** | **`0.662` (`0.0000`)** | **`16/120 = 13.3%` (`0.0034`)** | **`0` (`2.75e-07`)** |
| **`EMP_756`** | **Pooled Mar 4 (`81L`)** | **81** | **0.0485** | **`102.7` (`0.0000`)** | **`0.691` (`0.0000`)** | **`11/81 = 13.6%` (`0.0069`)** | **`0` (`3.93e-05`)** |
| (`S+T=11.77%`, `XYZ=5.82%`) | **Pooled All 3 (`120L`)** | **120** | **0.0536** | **`185.1` (`0.0000`)** | **`0.661` (`0.0000`)** | **`16/120 = 13.3%` (`0.0020`)** | **`0` (`2.97e-07`)** |
| **`UNIF_25`** | **Pooled Mar 4 (`81L`)** | **81** | **0.0485** | `40.9` (`0.0170`) | `0.815` (`0.0170`) | `11/81 = 13.6%` (`0.3806`) | `0` (`1.17e-03`) |
| (`S+T=8.00%`, `XYZ=12.00%`) | **Pooled All 3 (`120L`)** | **120** | **0.0536** | **`64.6` (`0.0000`)** | **`0.806` (`0.0000`)** | `16/120 = 13.3%` (`0.3636`) | **`0` (`4.51e-05`)** |

**Key takeaway:** Even against the empirical 558-letter and 756-letter SHD 1K686 ABC sibling distributions (which already incorporate real German military `X` word-separators), the March 4 pair (`81L`) and March 4–6 triad (`120L`) decisively reject standard German `ABC(0,1,2)` across full-alphabet chi-square (`p < 0.0001`), cosine (`p < 0.0001`), `XYZ` excess (`p = 0.0111` / `0.0034`), and complete absence of `S` and `T` (`p = 3.73e-05` / `2.75e-07`). The triad even rejects uniform 25-letter randomness (`chi2 = 64.6, p < 0.0001`; `S+T = 0`, `p = 4.51e-05`).

---

## 5. Extended Negative Sweeps, Language Tests & Cipher-Class Exclusions

In addition to the 16-variant core test, the following deterministic sweeps and structural checks were run (all negative):
1. **Extended `MAR04_18` & contemporary key sweeps (reproducible in `verify_cat3098.py`):**
   - All 18 cyclic rotations of `MAR04_18` × `1T`/`2T(ne3)` × ABC offsets `0,1,2`: best `-17.276` (#3098), `-17.864` (#3097), `-18.174` (#3311).
   - All shifted & reversed ABC triples `(k, k±1, k±2)` (`k=0..24`, offsets `0..2`) on raw, `1T`, and `2T(ne3)`: best `-16.087` (#3098), `-15.933` (#3097), `-15.426` (#3311).
   - Contemporary alternate SHD 1K686 keys `MAR04_10_ZB` (10-col) and `MAR20_19` (19-col) under `1T`/`2T(ne3)` × ABC/plain: best `-17.463` (#3098), `-17.961` (#3097), `-17.647` (#3311).
   - Direct Caesar, Atbash, and full Affine transforms (mod 25 & mod 26) on raw, reversed, `1T`, and `2T(ne3)`: best `-15.110` (#3098), `-14.116` (#3097), `-13.198` (#3311; gibberish `NDERCMRRELIEUNDCITRNVAHIDLICITARDSCX`).
   - 1-character Autokey (plaintext & ciphertext feedback, mod 25): best `-17.004` (#3098), `-16.618` (#3097), `-16.356` (#3311).
2. **Additional exploratory checks (all negative):**
   - Multi-language evaluation on `MAR04_18` 16 variants (+ plain) using `de`, `fr`, `en`, `it`, `la`, `pl` lexicons from `dbourdeau/cyphersolver`: zero plausible readings in any language. Moreover, `S+T` plaintext frequencies across European languages (`German 13.4%`, `French 15.2%`, `English 15.4%`, `Italian 11.2%`, `Latin 15.4%`, `Polish 8.3%`, `Russian translit. 11.8%`) yield `P(S+T=0)` from `1.9e-09` to `3.1e-05` on 120L (`1.3e-06` to `9.0e-04` on 81L), ruling out any language swap under pure transposition or `ABC(0,1,2)`.
   - Vigenère/Beaufort (`p = 2..9`) and exhaustive 3-letter Vigenère (`15,625` keys) raw and post-`MAR04_18`, plus joint monoalphabetic simulated annealing across all 120 letters raw and post-`MAR04_18`: all noise (`IC = 0.0536` on 120L is also well below European monoalphabetic IC `0.065–0.078`).
   - **Playfair & 2-letter `Befehlstafel`:** Excluded by odd message lengths (`43` and `39` letters) and even-index doubled digrams in #3098 (`NN` at 2–3, `XX` at 10–11, `PP` at 40–41).
   - **ADFGX / ADFGVX / Polybius fractionation:** Excluded by the 23-letter active alphabet (`A–Z` minus `J, S, T`).
   - **ABCD (1916):** Anachronistic for March 1915 and rejected across all 25 shifts and reflections (`best chi2 = 67.5` on 120L, `46.2` on 81L).
   - **4-letter / 5-letter fixed codebook:** Lengths (`38, 43, 39`) are not multiples of 4 or 5, and no 4- or 5-letter group repeats.

---

## 6. Conclusions & Verification

1. **Direct answer to issue #915:** The 16 standard transposition variants (`V01`–`V16`) under `MAR04_18` are now explicitly defined, verified on two contemporary positive controls (`DO v BF 1615` and `BF v DO 1035`), and reproducibly confirmed negative on #3098, #3097, and #3311.
2. **Why `MAR04_18` fails:** The failure is not caused by a missing transposition variant, a different key length, or a 1–2 letter copy slip. Independent of transposition, #3097, #3098, and #3311 violate both textbook German `ABC(0,1,2)` and the empirical 558-letter SHD 1K686 ABC sibling distribution (`p < 0.0001`), driven by complete absence of `J`, `S`, and `T` across 120 letters (`p = 2.75e-07` vs empirical ABC; `p = 4.51e-05` vs uniform 25-letter random) and `13.3%` `X+Y+Z` across three independent French intercept stations.
3. **Recommended catalogue update:** Record the 16-variant negative test and cross-link **#3097**, **#3098**, and **#3311** as a single 3-message `HR -> HU` (4–6 March 1915) non-ABC or modified-substitution cluster that cannot be solved without archival key material (such as the unattached SHD 1K686 worksheet scan or further `HR–HU` traffic).

### Reproducibility
Run standalone (Python 3 standard library only, zero external files or network access):
```bash
python verify_cat3098.py
```
Exits `0`, checks all assertions, verifies exact parity with `cat3098_verified.json`, and prints all positive-control, 16-variant, and Monte Carlo results.
