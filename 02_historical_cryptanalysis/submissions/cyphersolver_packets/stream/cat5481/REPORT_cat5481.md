# Cat #5481 — Slovak Diplomatic Cipher Telegram `1/3 T /1944` (HCPortal 371)

**Verdict:** `TRAFFIC_CARD_ONLY` (2 prior transcription errors corrected from original `4032×3024` photograph; exact `R / XQ` 3-stage transposition family identified via box 42 siblings; 0 key-reuse hits on all 4 published `polyak` keys)  
**Source:** Slovenský národný archív, Bratislava, Ministerstvo zahraničných vecí, box 42, telegram `1/3 T /1944`; HCPortal `371`.  
**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (see `LICENSE`)

---

## 1. Provenance & Source Hashes

- `hcp371_orig.jpg` (`4032×3024`, `1,190,187` bytes, SHA-256 `5a0de13199731380f7e46187f3a282ab4cca7b0de9722d116ecf689d262e8c44`) — un-resized original upload from `https://api.hcportal.eu/media/1030/86971655400469.jpg`.
- `hcp371_large.jpg` (`1024×768`, `171,574` bytes, SHA-256 `f53ee4463e9ae82b3c04f366774fd3bbfad22858d1eeeb48c035003689378cad`).
- `hcp371_work_trans.txt` (`249` bytes, SHA-256 `b706ed68dc6c6e52317787135cebdb6709a666cd163c3a9b24f0e97f24817416`) — prior `JOPPA5/hcsolve` transcription.
- `hcp371_solution.md` (`1,799` bytes, SHA-256 `361d9a399ef9acd0c6b7c522adc16193d505cd28e7f2412e189ff2e33b62cc0c`).
- Sibling Slovak MZV box 42 key files (`dbourdeau/cyphersolver`):
  - `polyak80263_key.tsv` (`688` bytes, SHA-256 `0c52e9e7713dfc8fa07b4c1c59ca5b4a0674ef2f60b8cb2b359f2297c47b79e5`)
  - `polyak80264_key.tsv` (`963` bytes, SHA-256 `bc6ce611bf08df5d5f15766f892cb62f8ad8232f579d3cc748300b3ad8f9ac90`)
  - `polyak80267_key.tsv` (`679` bytes, SHA-256 `bcbe695cc87988ddbe01a5e56a900959cf5f5959da9fc4bf3260be10c9d42229`)
  - `polyak80268_key.tsv` (`679` bytes, SHA-256 `a6b40800dd162d91257e45d4102e22017f68cd7d973352edb57b81c0072c4a0f`)

Note: HCPortal's web/API frontend (`crypto.hcportal.eu` / `api.hcportal.eu/api/cryptograms/371`) returned HTTP `466`, while the direct media URLs served cleanly.

---

## 2. Original-Resolution Transcription & 2 Corrections vs. `hcsolve`

Header & routing: `GUT 50/49 W GUT +`, `2065/-`, `= NINISTERSTVO ZAHRANICIA MRACNA BRATISLAVA =`, `POSTL AUS BLN =`, `1213 RADENSLEBEN KR RUPPIN 50 5 1815 =`, received `7/V 44` (`146`). Signature: `= PETRO 1/3 T +`.

Numeric prefix: **`4207`** (cf. `polyak*` 4-digit headers `1440`, `3370`, `3100`, `6460`, `7285`).

| Line | Literal Cipher Groups (`4032×3024` Original) | Chars |
|---|---|---:|
| 1 | `BVSSR HAAUV AOAVZ RJLOT MIVAB RCAHO IHUVE ISANK UOENE ORUSL` | 50 |
| 2 | `MUKEN JOVPE CVVKI YAUTE AOEHN RJZBR VOTHU UAMLA HZAON SHEED OOKRS` | 55 |
| 3 | `ONONJ CTOOA MADRA SZERPR OSXKU JORMCO HMIA IHESA NOESO OZAVI` | 51 |
| 4 | `SSDUE EUNOB VTUUJ NISNI SOENF ZLCES IVEML EKTAI SKNYT LI` | 47 |
| **Total** | **41 groups** | **203** |

### Two Corrections vs. `JOPPA5/hcsolve` (from `4032×3024` original)
1. **Group 25 (Line 3, Col 4):** **`SZEPRR` → `SZERPR`** (clearly `R-P-R` on the original photograph; the clerk underlined `PR` in pencil).
2. **Group 28 (Line 3, Col 7):** **`HMLA` → `HMIA`** (clearly `I` with no lower horizontal foot bar; compare `IVEML`, `IHESA`, and `LI`).

Pencil underlines made by the archival code clerk appear beneath `RCAHO`, `AOEHN`, `PR` (in `SZERPR`), `NISNI`, `SOENF`, and `ZLCES`. Full group-level data is recorded in `cat5481_groups.tsv`.

---

## 3. Statistics & Sibling Key Family Analysis

- **Corrected 203-letter body:** `IoC = 0.058772` (prior `hcsolve`: `0.058528`); vowels `AEIOUY = 87/203 (42.86%)` (`AEIOU = 85/203 = 41.87%`); `23` unique letters.
- **Cipher family (Check 4 — HIT):** Offline sibling lookup matched **4 solved 1944 Slovak MZV box 42 dossiers** (`polyak80263`, `polyak80264` + `80226`, `polyak80267`, `polyak80268`). All four use the **Slovak `R / XQ` three-stage irregular columnar transposition** (widths `17–21` per stage, cyclic `start_rank` rotation, 1 indicator group removed first, 4-digit numeric header; Antal, Zajac & Grošek, *HistoCrypt 2020*). Notably, `hcp-374` in the same archive used a **programmable Kryha machine** (`KIDAH`), proving box 42 employed at least two distinct systems in 1944.
- **Exhaustive `polyak*` key-reuse sweep:** Tested all 4 unique `polyak` triple-transposition key families across all `41` single-group removals + none × all cyclic `start_rank` rotations + all `6` stage permutations on the corrected `203`-letter body: **0 hits** (maximum Slovak trigram score `47` vs. random baseline mean `13.8`, max `46`). This rules out direct reuse of the Bratislava→Bern/Stockholm `polyak` keys.
- **Check 3 route/columnar sweeps:** Tested `escalation_checks.py route-transposition` on `203` (`7×29`), `201` (without `LI`), and `198` (dropping group 9 `UOENE`, best `spiral_cw_in` `11×2` score `0.4990` vs. input `0.3731`, incoherent), plus explicit `7×29` and `29×7` column/boustrophedon readouts (incoherent). Prior `hcsolve` work already ruled out single ordinary columnar widths `2–24` and Myszkowski widths `2–8`.

---

## 4. Five-Check Summary & Why Not Nominated for Tier-2

1. **Check 1 (`RUN`):** Checked sibling `hcsolve` folders `hcp-363, 364, 367, 369, 374, 393, 395, 396, 399`; no `2/3 T` or `3/3 T` continuation from `PETRO`/`RADENSLEBEN KR RUPPIN` found online.
2. **Check 2 (`NOT_APPLICABLE`):** Alphabetic transposition-like ciphertext, not a 5-digit numeric codebook.
3. **Check 3 (`RUN`):** Route-transposition sweeps executed (`203`, `201`, `198` chars) with no coherent plaintext.
4. **Check 4 (`HIT`):** Matched `polyak80263/80264/80267/80268` box 42 dossiers; tested all 4 unique `R / XQ` keys (`0` hits).
5. **Check 5 (`NOT_APPLICABLE`):** `1/1` pages transcribed completely (`41/41` groups, `203/203` chars); numeric free-homophony table test not applicable.

**Conclusion:** Marked `TRAFFIC_CARD_ONLY` and **not nominated** for Tier-2 Deep Strike. All four solved `polyak` box 42 telegrams required an external archival plaintext draft to recover their three-stage `17–21`-column transposition keys; a single `203`-letter sheet marked *"Nerozlúštiteľný telegram - opakovať"* with no online `2/3 T` / `3/3 T` companion or draft is information-theoretically underdetermined.
