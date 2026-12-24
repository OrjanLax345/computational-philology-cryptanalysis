# Cat #11282 — QY and B3, Apparent ADFGVX Traffic in the Minsk Log (21 Nov [1919?])

**Verdict:** `TRAFFIC_CARD_ONLY` (single-message ADFGVX-family intercept; 0 hits on 25 published 1918 keys; companion archive parts 2–4 remain live on Wayback Machine)  
**Source:** Central Military Archive (CAW-WBH), NDWP Division II, `I.301.8.665`, part 1 (`140` PDF pages; cover p. 1 records `489` total pages/scans), PDF pp. 97–98 (pencil folios `96`–`97`, crossed-out blue serial `45`).  
**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (see `LICENSE`)

---

## 1. Provenance & Archival Context

- **Source PDF:** `I_301_8_665_1.pdf` (`137,177,515` bytes, SHA-256 `1a5716a58375c0caf4affcdcf9cd2338f7b1a047c5d8b38ae01c7682195d4afb`), fetched from Wayback Machine snapshot `20200704022234id_`.
- **Reference Corpus Hashes:** `source_editions.json` (`2,039,650` bytes, SHA-256 `beb96e9b65eafc7925eae15354a07765e100623237b9fa2a74e3cbc71e274e57`) and `ice_keys.json` (`54,316` bytes, SHA-256 `8902ab53ea0005370f5578a36e74cb8ef04d667cf5f714f93acfa7cd535e0dc1`), fetched from `icekylinx/adfgvx-cipher`.
- **Target Pages (rendered at 220 DPI):**
  - PDF p. 97 / pencil folio `96` (`6069x4837`, SHA-256 `603dc2c7124f46237328ee6a6227c4910138a02642d5257bf0a7808266978dcf`): `DEPESZA` form stamped `Szef Radiotelegrafii W.P.` / `Naczelne Dowództwo W.P. Oddział III^A`, addressed `warszawa nacz dow oddz rzm 3 a sekcja radjo`, forwarded `z minska bez nr 22/11.`, top-left purple note `[Wilno?] 22/11 18.45`, crossed-out bottom-right `84`.
  - PDF p. 98 / pencil folio `97` (`6075x4837`, SHA-256 `3f38c5e7c33332f3eb677e26a6a99ba4fcf8e1b817624e1b969a443d42eb90c4`): continuation tape strips with 3 final cipher groups, subsequent chatter, and operator correction notes signed `szer b pierzchala` (`no 1. step 21/11`).
- **Red-ink Polish Intelligence Annotations:**
  - `zw` → `Toruń` (Thorn)
  - `qy` → `Frankfurt n/O.` (Frankfurt an der Oder)
  - `b 3` → `Królewiec` (Königsberg)
  - `d5` → `= danke schön`, `ve` → `= verstanden`
- **Historical Context:** Night of 21 November (between `22:35` and `23:45`), adjacent to 12–14 December 1919 Soviet intercepts (`p094`, `p099`, `p101`). German station `zw` explicitly corrects its callsign in plain German (`nr vir heisen "rf" nicht "fr" horen sie`), and Polish reception quality drops (`slychac zle`) immediately prior to `qy` transmitting the cipher dispatch on `1900 m` wavelength.

---

## 2. Complete Literal Transcription (33 Groups, 163 Raw Characters)

Header immediately preceding line 1: `godz 23/30 " qy " [red: Frankfurt n/O.] v " b 3" [red: Królewiec] ve "1900 m 194 g n 194`

| Line | Folio | Literal Cipher Groups | Chars |
|---|---|---|---:|
| 1 | 96 (p. 97) | `fagav avvgg gufax xxdad ddav avvxg vagav vdavv avfax aduav` | 49 |
| 2 | 96 (p. 97) | `aggga dagad avaff avgva fggua dadag dgfav lvdad uavxf gvgva` | 50 |
| 3 | 96 (p. 97) | `avaag vadaf aafgg afxxa xafvf ixvud axdof axax ava3vv xaavx` | 50 |
| 4 | 97 (p. 98) | `adupw gaagf vvgx` | 14 |
| **Total** | | **33 groups** | **163** |

Full group-level annotations are recorded in `cat11282_groups.tsv`, and all 12 logged radio-chatter events are recorded in `cat11282_chatter.tsv`.

### Key Ink & Morse Observations
1. **Strict alphabet dominance:** `151/163` (`92.6%`) raw characters lie in `{A, D, F, G, V, X}` — unmistakably ADFGVX-family traffic.
2. **12 non-ADFGVX characters (Morse & typewriter-glyph anomalies):**
   - `6× U` (`..-`, 1 dot short of `V` `...-` or final dot dropped from `F` `..-.`): `gufax`, `aduav`, `fggua`, `uavxf`, `ixvud`, `adupw`.
   - `1× L` (`lvdad`) and `1× I` (`ixvud`): likely weak/broken left bowl on the typewriter's `d` key (compare `dagad`, whose initial `d` is faint, and the operator's own note `dxwad lub dxvwi` for group 26).
   - `1× O` (`axdof`): Morse `---` vs `G` `--.` (1 dot heard as dash).
   - `1× 3` (`ava3vv`): Morse `...--` vs `V` `...-` (1 extra dash; visually also close to a chipped reversed `a`/`e` glyph).
   - `1× P` and `1× W` (`adupw`): garbled ending near the start of folio 97 (`P = .--.`, `W = .--`).
3. **Operator's own correction notes on folio 97:** `uwaga gr adwav lub advav [stain: ?r] fggua lub fggva gr dxwad lub dxvwi`.
4. **Length discrepancy vs. header (`194` vs. `163`):** Group 28 (`axax`, 4) + Group 29 (`ava3vv`, 6) sum to `10` (word-boundary slip). Group 5 (`ddav`, 4) is 1 letter short of 5; restoring 1 missing letter yields `164` characters, which satisfies `164 ≡ 194 (mod 5)` and aligns with the final 4-letter group `vvgx` — leaving either a `30`-character (`6`-group) mid-transmission drop or a `6`→`9` digit slip in the `194` header.

---

## 3. Cryptanalytic & Statistical Analysis

Using exploratory Morse/glyph normalization (`L, I → D`, `U, 3, W → V`, `O → G`; testing both `P → G` [`norm_163`] and dropping `P` [`norm_162`]):

| Dataset | `n` | `A` | `D` | `F` | `G` | `V` | `X` | `χ²` vs. Uniform `1/6` | `p`-value |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `raw_151` | 151 | 49 | 17 | 15 | 23 | 31 | 16 | 34.21 | `2.17e-6` |
| `norm_163` (`P→G`) | 163 | 49 | 19 | 15 | 25 | 39 | 16 | 35.37 | `1.27e-6` |
| `norm_162` (drop `P`) | 162 | 49 | 19 | 15 | 24 | 39 | 16 | 35.78 | `1.05e-6` |

- **Extreme `A`/`V` skew:** `A` (`30.2%`) and `V` (`24.1%`) together account for `54.3%` of all normalized characters (`IC = 0.1985`), strongly inconsistent with uniform random sampling over 6 symbols (`p = 1.05e-6`).
- **Even vs. odd positional check (`norm_162`):** `even = [24, 12, 4, 17, 17, 7]` vs. `odd = [25, 7, 11, 7, 22, 9]` (`χ² = 9.66`, `p = 0.0854`, suggestive but not decisive alone).
- **Digraph IC (`norm_162`):** offset-0 = `0.0454` (MC-2000 null mean `0.0392`, `p ≈ 0.05`); offset-1 = `0.0370`. Both are far below untransposed German ADFGVX digraph IC (`~0.07+`), consistent with columnar transposition being present.
- **Repeated n-grams (`norm_163`):** 3 repeated 5-grams (`AVAVV` at `[3, 22, 138]`, `ADVAV` at `[44, 87]`, `GVADA` at `[71, 103]`) and 18 repeated 4-grams.
- **Published 1918 ADFGVX key sweep:** Tested all **25** audited keys from `icekylinx/adfgvx-cipher/data/keys.json` (plus confirmed 0 hits for `I.301.8.665` / Minsk 1919 across all **307** documents in `source_editions.json`). Zero readable German plaintexts emerged (best bigram count `12` from `Aug20` yielded gibberish `DR1?GKP?B?CRSC?ARNE?...`).
- **Columnar & route-transposition sweeps:** Straight-readout columnar widths `w = 2..30` peaked at `digraph_IC = 0.0500` (`w = 19`, `norm_162`). `escalation_checks.py route-transposition` (`--lang de`) scored `0.0606` best (`row_boustro_rl` 9×18) vs. `0.0093` input — still non-plaintext fractionated symbols.

---

## 4. Five-Check Escalation Summary & Concrete Next Steps

1. **Check 1 — Companion Folder Sweep (`HIT`):** Swept all `140/140` pages of `I_301_8_665_1.pdf` via contact sheets plus full-res inspection of pp. 94–101; zero other ADFGVX intercepts appear in part 1 (adjacent pp. 94–95 and 99–101 are Soviet `ptg → oxe/eln/cln` 5-letter traffic). Cover p. 1 confirms `489` total pages in `I.301.8.665`; **parts 2, 3, and 4 all returned HTTP 200 HEAD on Wayback Machine** (`349` un-downloaded companion pages):
   - Part 2: `https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf`
   - Part 3: `https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf`
   - Part 4: `https://web.archive.org/web/20200703133211id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_4.pdf`
2. **Check 2 — Digit Permutation (`NOT_APPLICABLE`):** 6-symbol letter ADFGVX traffic, not a 5-digit numeric codebook.
3. **Check 3 — Block Route Transposition (`RUN`):** Executed via `escalation_checks.py route-transposition` plus columnar width sweep `w = 2..30` and stride pair-IC `k = 1..40`.
4. **Check 4 — Sibling Target Lookup (`RUN`):** Executed offline lookup across 984 indexed catalogue rows and 1919 target directories (only Soviet `CAW-WBH` radiograms matched); checked `icekylinx/adfgvx-cipher` (`307` editions, `25` keys).
5. **Check 5 — Full Corpus (`NOT_APPLICABLE`):** Both target pages (`2/2`) completely transcribed (`33/33` groups, `163/163` raw chars, `12/12` chatter rows). Numeric dual-row free-homophony table test does not apply.

### Why `TRAFFIC_CARD_ONLY` / Not Nominated for Tier-2
A single `163`-character ADFGVX-family intercept (~`81` plaintext characters) with an unknown November 1919 6×6 square, unknown columnar transposition key, `12` Morse/glyph anomalies, and an apparent `30`-character shortfall relative to its `194` header cannot be uniquely broken without same-key companion traffic. Checking `I.301.8.665` parts 2–4 (and related CAW-WBH German intercepts) for additional `qy`/`b3`/`c3` traffic is the concrete prerequisite for any future cryptanalytic attack.
