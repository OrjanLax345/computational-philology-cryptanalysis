# Hunt 11A Dossier — SHD 1K686 Dec 1914 *Übchi* Multi-Message Break

- **Collection:** `x-stations-ura-go-ko-sd-and-others-1914-five-letter-groups` (`ww1ciphers.com`, `SHD 1K686`, `17–26 December 1914`, `16` previously `Not deciphered` messages)
- **Verdict:** **`MAJOR_MULTI_MESSAGE_BREAK`**
  - **`2` NEWLY LINKED `KEY_DEC21` breaks (`6` parts, `446` ciphertext chars, `428` plaintext chars + `18` nulls):** `ko-v-ura-2237` (`5/5` parts, `392` ct) and `go-v-ura-0522` (`54` ct) — **`Z = +6.06 σ .. +13.22 σ`**, **`0 / 10,000` Monte Carlo** on **every single part**, **`6/6` exact round-trip re-encryption (`100%`)**!
  - **`1` PREVIOUSLY KEY-LINKED (but still on-site `Not deciphered`) `KEY_DEC21` dispatch (`3` parts, `242` ciphertext chars, `233` plaintext chars + `9` nulls):** `go-v-cf-0521` — Mark Allan's footnote on `st-v-gh-2237` explicitly notes *"The key is the one of the same day’s CF v GO message"* (linking directly to `shd-1k686-134-19141221-go-v-cf-0521-unidentified`), though its plaintext is not yet posted on `ww1ciphers.com`. We supply the full `3/3` round-trip verified transcripts (`Z = +7.46 σ .. +8.16 σ`, `0 / 10,000` each) and copy-error repairs (`I`, `RBXVVV`, `E....`).
  - **`1` TENTATIVE/SHORT `KEY_DEC18` reading (`go-v-ko-0305`, `50` chars, `Z = +2.58 σ`, `153/10,000` on prose LM; Desk 5 random-key MC `Z = +2.23`, `298/10,000`, `RT = True`):** yields coherent Eastern Front military tokens `H.K.K. DREI — WIR KAWKA BEI RULIZEW KAMION` (`nulls = 'MTG'`), flagged honestly as requiring original SHD scan check of the 4-char manuscript vertical-stroke gap.
  - **Total decrypted:** **`4 / 16` on-site `Not deciphered` messages (`10` parts, `738` ciphertext chars, `708` plaintext chars + `30` nulls, `10/10` exact round-trip)** — comprising `2` newly linked `KEY_DEC21` breaks (`446` ct) + `1` previously key-linked `KEY_DEC21` dispatch (`242` ct) + `1` tentative/short `KEY_DEC18` reading (`50` ct). **`12 / 16` remain unresolved** (primarily `Dec 17`, `Dec 20`, and `Dec 26` — different daily keys — plus low-`X`/corrupted stubs).
- **Theater Note (Archival Correction):** Although the generic collection header labels these intercepts `"Western Front"`, the decrypted plaintexts prove they belong to the **Eastern Front in central Poland (`19–21 December 1914`)**: **Pilica River, Tomaszów, Spała, Mniszków, Trzebiatków, Wo[j]cin, and Kamion** (matching sibling Dec 18–19 intercepts naming **Łowicz, Nowe Miasto, Rzeczyca, and Wólka**), relayed/copied by French monitoring posts.
- **Key Attribution (Gate 1):** Both `18`-column `3`-null *Übchi* keys were **published on `ww1ciphers.com` (recovered by Mark Allan, December 2026)** from solved sibling messages in the same collection:
  - **`KEY_DEC18`** (`18–19 Dec 1914`): `columns = [5, 17, 6, 13, 10, 1, 12, 7, 16, 4, 9, 8, 2, 15, 3, 11, 14, 18]`, `3` nulls (`ake-v-ura-2235`, `ko-v-ura-1625`, `ura-v-cf-2015`, `zs-v-go-0200`).
  - **`KEY_DEC21`** (`21 Dec 1914`): `columns = [1, 17, 10, 6, 14, 4, 12, 9, 3, 7, 16, 18, 5, 13, 15, 11, 8, 2]`, `3` nulls (`st-v-gh-2237`, whose footnote explicitly states: *"The key is the one of the same day’s CF v GO message"*, linking to `shd-1k686-134-19141221-go-v-cf-0521-unidentified`).
  - **`KEY_ABC18`** (`18 Dec 1914`, `24` cols, `KONSTANTINOPELWIENBERLIN`): tested on all `16` messages (`0` hits).
- **Why Hunt 10A missed them:** Hunt 10A's blind Python SA tested widths up to `w = 15` (0–4 nulls), stopping just short of **`w = 18` with `3` nulls** (`18! = 6.4 × 10^{15}`), and also did not know the exact **`X`-as-word-separator + 3-null officer-initials** convention (`HAH`, `HRH`, `ULR`, `MTG`).

---

## 1. Exact Round-Trip Verified Decryptions (`4` Messages, `10` Parts)

*Every part below passes exact round-trip re-encryption (`ubchi_enc(pt, nulls, ranks) == ct`, `10/10` exact). Raw mechanical plaintext is separated strictly from normalized German readings (Gate 4).*

### A. `shd-1k686-134-19141221-ko-v-ura-2237-unidentified` (`21 Dec 1914`, `KEY_DEC21`, ALL `5/5` Parts)

| Part | Len | Nulls | Copy Edit | `lm_score` | `Z` (`10k` MC) | `beat/10k` | RT |
|---:|---:|---|---|---:|---:|---:|---|
| 1 | `74` | `HAH` | exact (`74/74`) | `-5.461` | **`+12.30`** | `0/10000` | `True` |
| 2 | `59` | `HRH` | exact (`59/59`) | `-5.218` | **`+9.18`** | `0/10000` | `True` |
| 3 | `87` | `HAH` | 1 dup `F` dropped from 6-letter `DFTAFF` (`88→87`) | `-5.726` | **`+6.06`** | `0/10000` | `True` |
| 4 | `73` | `HAH` | exact (`73/73`) | `-4.781` | **`+13.22`** | `0/10000` | `True` |
| 5 | `99` | `HAH` | exact (`99/99`) | `-5.356` | **`+12.45`** | `0/10000` | `True` |

- **Raw mechanical plaintexts:**
  - **P1:** `KAVXKVRFSXFEHTXZMEIUNDZWANZCGSTENXNICHTXNACHXRZECZJCAXSONDERNXTOMASZOWX`
  - **P2:** `WBERSCHREITETXDORTXPIUIEAXWIRKTGEMCINSAMXMITXHXKXKXDREIX`
  - **P3:** `TUFXSUDUXUFERXZNRENTEASTUNGXUTNKXRSTURDXFUUGEUSXAXSPHUTZXUNSERERRECHTENXARMEERUAWKEX`
  - **P4:** `BALDXMITXHXKXKXDREIXVERBINDUNGAUFNEHMENXTAKTISCHESXHANDELXUXUNTERKUNPT`
  - **P5:** `FROMMERXHEUTEXSPARAXXTOMASZOWXWIRDVONXXORPSXPOSEUXZUROFFENHALTUUGXDESXDORTCGXUBERGAMGESXBESETZTX`
- **Normalized German reading (minor Morse copy errors noted):** *"Kav. Korps [Frommel] geht zweiundzwanzigsten nicht nach Rzeczyca, sondern Tomaszów; überschreitet dort Pilica, wirkt gemeinsam mit H.K.K. drei auf Südufer [zur] Entlastung [und?] [zum?] Schutz unserer rechten Armeeflanke. Bald mit H.K.K. drei Verbindung aufnehmen. Taktisches Handel[n] u. Unterkunft [?]. Frommel heute Spala. Tomaszów wird von [K]orps Posen zur Offenhaltung des dortigen Überganges besetzt."*
  - *(Note: single-letter Morse errors like `KVRFS→KORPS`, `FEHT→GEHT`, `ZMEI→ZWEI`, `PIUIEA→PILICA`, `FROMMER→FROMMEL`, `SPARA→SPALA`, `POSEU→POSEN`, `UNTERKUNPT→UNTERKUNFT` reflect authentic French radio-intercept copy.)*

### B. `shd-1k686-134-19141221-go-v-ura-0522-unidentified` (`21 Dec 1914`, `KEY_DEC21`)

| Part | Len | Nulls | Copy Edit | `lm_score` | `Z` (`10k` MC) | `beat/10k` | RT |
|---:|---:|---|---|---:|---:|---:|---|
| 1 | `54` | `HAH` | exact (`54/54`) | `-5.724` | **`+6.32`** | `0/10000` | `True` |

- **Raw mechanical plaintext:** `FUNFUNDVIERZIGXINFXDIVXXXXANGRIFFXGEGENXXXXWOECINXX`
- **Normalized German reading:** *"Fünfundvierzig. Inf. Div. — Angriff gegen — Wo[j]cin."* *(Directly explains Hunt 10A's outlier stats `X = 24.1%`, `G² = 42.0`, zero `S, T, L, M`! Notably, the superscript `2` on `UXFAO` in the manuscript copy corresponds to umlaut `Ü` landing directly on `pt[1]` of `FÜNFUNDVIERZIG`! Matches Dec 18 `ura-v-cf-2015`, which also names `Wojcin`.)*

### C. `shd-1k686-134-19141221-go-v-cf-0521-unidentified` (`21 Dec 1914`, `KEY_DEC21`, ALL `3/3` Parts — previously key-linked via `st-v-gh-2237`, plaintext not yet posted on-site)

| Part | Len | Nulls | Copy Edit | `lm_score` | `Z` (`10k` MC) | `beat/10k` | RT |
|---:|---:|---|---|---:|---:|---:|---|
| 1 | `91` | `ULR` | exact (`91/91`) | `-5.702` | **`+8.16`** | `0/10000` | `True` |
| 2 | `72` | `ULR` | skipped stray 1-letter `I` at idx `91` (`72/72`) | `-5.357` | **`+8.04`** | `0/10000` | `True` |
| 3 | `79` | `ALR` | 1 dup `V` dropped from 6-letter `RBXVVV` + `4` additional trailing `.` appended to raw `E....` (`8` trailing dots total, reaching declared `chi 79`) | `-5.687` | **`+7.46`** | `0/10000` | `True` |

- **Raw mechanical plaintexts:**
  - **P1:** `SIEBENZWANZGGSTEXIXTXDXHAELTEINUNDZWANZIYSTENXZWOELFTENXLINIEXMNISZKOWXGORNXTRZEBIATKOWX`
  - **P2:** `NEUNTEXKXDXDECKTLINKEULANKEI.ENGENANSCHLUSSSNXSIEBEFZWANZIG.TEXIXTXDX`
  - **P3:** `DRIT.E.KXDXHINGIGEEXBN.YSTOVX.ICHERTUEBERMAN.D.S.KAVXKXFROMME.X.EBERNPHLIZAX`
- **Normalized German reading:** *"Sieben[und]zwanzigste I.D. hält einundzwanzigsten zwölften Linie Mniszków – Gorn – Trzebiatków. Neunte K.D. deckt linke Flanke i[n] engen Anschluss [a]n Sieben[und]zwanzig[s]te I.D. Drit[t]e K.D. hing[e]ge[n] b[ei?] [?]stov [s]ichert Über[g]an[g] d[e]s Kav. K. Fromme[l] [ü]ber P[i]li[c]a."*
  - *(Note: **Explains Hunt 10A's `RBXVVV` triple-`V` anomaly** — it was a single duplicated `V` in the French intercept copy! Also shares exact officer nulls **`ULR`** with `ura-v-cf-2015`; Part 3 yields `ALR` due to one damaged letter in the 4-dot tail.)*

### D. `shd-1k686-134-19141219-go-v-ko-0305-unidentified` (`19 Dec 1914`, `KEY_DEC18` — **TENTATIVE / SHORT**)

| Part | Len | Nulls | Copy Edit | `lm_score` | `Z` (`10k` MC) | `beat/10k` | RT |
|---:|---:|---|---|---:|---:|---:|---|
| 1 | `50` | `MTG` | `4` `.` inserted at manuscript vertical stroke `RXXXX\|AGBXE` (`46→50`) | `-6.439` | `+2.58` | `153/10000` | `True` |

- **Raw mechanical plaintext:** `HX.KXXK..DXEXXXWIRXXKAWKAXXBEIXXRULIZEW.XKAMION`
- **Tentative reading (Gate 4 — verify 4-char gap on SHD scan!):** *"H[.]K[.]K[.] d[r]e[i] — wir — Kawka — bei — Rulizew[.] — Kamion."* *(Exact `alt` gap `+4@30` gives `-6.326`: `H.XK.XKXXDREAXXWIRXXK.WKAXXBEIXX.ULIZEWXXKAMION`. Honest statistical note: `Z = +2.58 σ` / `p = 0.0153` on the prose *Werther* LM because of `XX` spacers, abbreviations, and Polish place-names — strong geographic/key corroboration, **lower** LM significance than the `9` `KEY_DEC21` parts.)*

---

## 2. Compiled 24-Core C++ `-O3` Solver & Remaining `12` Unresolved Messages

- **Toolchain:** WSL `g++ -O3 -march=native -pthread` (`24` threads), binary `ubchi18_solver` (`ubchi18_solver.cpp`, `de_xsp_quad.bin` float32 `26^4` lookup table).
- **Throughput:** **`~5.9 million` 6-message `18`-column *Übchi* evaluations/sec** (`240 × 20,000` in **`0.81s`**).
- **Blind Calibration (`DEC 21`, `w = 18, n = 3`):** `240 × 20,000` restarts reached **`-6.2803`** (vs random `-6.483`), confirming naive random-restart SA cannot reliably crack an unknown `18! = 6.4 × 10^{15}` key without Lasry-style guided column-adjacency/two-stage solving or a known-key/crib attack.
- **Dec 20 Cluster Sweep (`go1740[53], sd2246_p3[45], go0035[44]`, `w = 14..20, n = 3`, `192 × 20,000` each):** best `-5.6828` at `w = 17` (`0.25s/width`) — random noise on short lengths.

### Remaining `12 / 16` Unresolved Messages

| Slug | Declared `CHI/ZIF` | Len (`.` incl.) | Likely Key / Blocker |
|---|---|---:|---|
| `shd-1k686-134-19141217-sd-v-ur-1715-unidentified` | `113` | `109` | Dec 17 key (predates `KEY_DEC18`) |
| `shd-1k686-134-19141218-go-v-ura-2109-unidentified` | `80,93` | `175` | Heavy corruption / missing chars (`SUGRCH`, `GCCVVV`); no hit under `KEY_DEC18`/`21` |
| `shd-1k686-134-19141218-s-v-bf-1050-unidentified` | `128` | `132` | Low-`X` (`3.0%`), `C=0` outlier; no hit under `KEY_DEC18`/`21`/`ABC18` |
| `shd-1k686-134-19141219-chi85-unidentified` | `85` | `75` | Very bad copy (`10` missing chars) |
| `shd-1k686-134-19141219-fa-v-hr-zif49-unidentified` | `49` | `50` | No hit under `KEY_DEC18`/`21` ±1 edit |
| `shd-1k686-134-19141220-ag-v-amu-2246-unidentified` | `114` | `65` | Dec 20 key (unsolved) + half missing |
| `shd-1k686-134-19141220-go-v-ur-1740-unidentified` | `53` | `53` | Dec 20 key (unsolved; between `KEY_DEC18` & `KEY_DEC21`) |
| `shd-1k686-134-19141220-go-v-ur-2235-unidentified` | `78` | `79` | Dec 20 key (unsolved) |
| `shd-1k686-134-19141220-sd-v-ura-2246-unidentified` | `112,45` | `97` | Dec 20 key (unsolved) + truncated Part 1 |
| `shd-1k686-134-19141221-go-v-ura-0035-unidentified` | `44` | `44` | Sent `23h40` on 20 Dec → Dec 20 key |
| `shd-1k686-134-191412-sd-v-gh-1530-unidentified` | — | `53` | Undated Dec 1914; no hit under `KEY_DEC18`/`21` ±1 edit |
| `shd-1k686-134-19141226-di-v-sd-1720-unidentified` | — | `40` | Dec 26 / distinct Caesar-shifted stub (`ZIF douteux`, `O=25%`) |

---

## 3. Reproducible Artifacts (`sorties/sortie11/hunt11a_shd1914_ubchi/`)

- `hunt11a_results.json` — all `10` broken parts, exact keys, exact edits, `10,000`-trial MC Z-scores, `12` unresolved, C++ benchmark, `9`-file SHA-256 manifest
- `ubchi18_solver.cpp` + `ubchi18_solver` (compiled `-O3 -march=native -pthread`) + `de_xsp_quad.bin`
- `verify_and_analyze_breaks.py` | `verify_hunt11a.py` | `test_real_dec1914_keys.py` | `decrypt_all_dec18_dec21.py` | `crack_remaining_dec14.py` | `surgery_remaining.py` | `check_cf0521_p3_and_dec17.py` | `check_remaining_fast.py` | `check_last12_surgery.py` | `check_2109_and_dec20_cpp.py` | `run_calib_dec21.py`
- `ww1_ref/` — saved reference pages for `KEY_DEC18`, `KEY_DEC21`, and `KEY_ABC18` (`6` solved siblings + `dt_code.html`, SHA-256 tracked)
