# Hunt 26B — Commercial Telegraphic Codebook Dragnet (Zero GPU)

## 1. Executive Summary
- **Scope:** Pure-CPU dragnet across **`370`** truly open `dbourdeau/cyphersolver` targets (`655` cached `.txt` files), **`188`** codewords from our newly expanded `clave_hacienda_1899_1900.tsv` (`#2942`), **`211`** `catalogue.json` 1850–1940 codebook/telegram entries, and **`36` newly screened Archive.org commercial/banking/railway/cable codebooks** (`59` cumulative with prior `23` on `sinclair1923`).
- **Verdict:** **`TRAFFIC_CARD_ONLY` (`0` full codebook breaks)** — cleanly ruling out 36 additional open Archive.org codebooks on `sinclair1923`, confirming `0` unfiled Hacienda `1899–1900` reuse across the 655 open `.txt` files, and surfacing **one crisp new quantitative structural finding** on **`Cat #356` (`XX1911-1`, British Consul Lüderitzbucht, 9 Nov 1911, `0` GitHub issues/PRs)**.

## 2. Open Repository Sweep (`370` Open Targets / `655` `.txt` Files)
- **Hacienda 1899–1900 (`188` codewords from `#2942`):** **`0`** open `.txt` files hit `>= 3` words.
- **5-digit commercial codebook `.txt` files:** **`0`**.
- **5-letter `.txt` files:** **`3`** (`adfgvx`, `chicherin1920no278`, `chicherin1920no360` — all Russian/WW1 non-commercial).
- **Word-code candidates (`stop < 6%`, `avg_len >= 4.5`):** **`6`** (clear-text/Russian/notes/short `hesse1824`).
- **Gate 1 Exclusions (checked live via `gh api`):**
  - `Cat #4556` (*Carrasco i Formiguera → Closas*): open `#2490` (`Solution: catalogue 4556`).
  - `Cat #4663` (*Thun-Hohenstein 1904*): closed `#2528` (`thun1904`).
  - `Cat #720` (*Horstmar 1918*): closed as NOT a cipher (Fisher 1917 vocabulary list, `#2203`).
  - `Cat #5470` (*Bunker Hill 1899*): closed `#1695/#1696` (`McNeill 1895`, `48/59 = 81.4%`).
  - `Cat #1437` (*Sinclair Oil 1922–24*): closed `#592/#1778` (previously screened against 23 codebooks).

## 3. Extended Archive.org Screening — `36` New Codebooks (`59` Total on `sinclair1923`)
Top 12 hits (full 36-book table in `hunt26b_results.json`):

| Archive.org Identifier | Year | `sinclair` 1923–24 | `sinclair` 1922 | Hacienda (188) | OCR Size |
|---|---|---|---|---|---|
| `privatetelegraph00irvi` | 1919 | 4 | 1 | 14 | 7,901 KB |
| `liebersstandard01liebgoog` | 1896 | 4 | 1 | 9 | 3,259 KB |
| `liebersstandard02liebgoog` | 1898 | 4 | 1 | 7 | 3,286 KB |
| `telegraphiccodet00slatuoft` | 1888 | 2 | 8 | 16 | 670 KB |
| `commercialteleg01meyegoog` | 1880 | 2 | 2 | 9 | 441 KB |
| `angloamericante00yorkgoog` | - | 1 | 6 | 13 | 1,313 KB |
| `ciphercodeofwor00shea` | 1892 | 1 | 5 | 9 | 247 KB |
| `newgeneralmining00morerich` | 1891 | 1 | 5 | 7 | 1,803 KB |
| `privatetelegraph00willrich` | 1891 | 1 | 3 | 8 | 246 KB |
| `internationalcab1912inte` | 1912 | 1 | 2 | 17 | 6,835 KB |
| `internationalcab1911inte` | 1911 | 1 | 2 | 13 | 5,482 KB |
| `cihm_32853` | 1895 | 1 | 1 | 6 | 104 KB |

- **Best 1923–24 match:** `4/55` core words (*Irving National Bank 1919*, *Lieber's 1896/1898*) — far below the `>= 90%` identification bar (Berne 1901 vocabulary remains un-digitized in open OCR).
- **Best 1922 match:** `8/12` forms in ***Slater's Telegraphic Code* (1888)** (`ARBITRATE, ARROGANCE, CONQUER, DEMAGOGUE, PAVILION, RECOMMIT, RESEMBLE, STONING`), verified to **lack** `BLAMEFUL`, `GLADSOMELY`, `HYGIENIC`, and `SUZERAIN` (only fuzzy stems `Blamefully`, `Gladsome`, `Hygieine`). `Western Union 1901` also checked and confirmed incompatible (`BLAMEFUL` = *"if it is appropriated"*, `GLADSOMELY` = *"By next post"*).

## 4. New Structural Discovery — `Cat #356` (`XX1911-1`, Lüderitzbucht → `Prodrome London`, 9 Nov 1911)
- **Gate 1 (`gh api`):** **`0` issues, `0` PRs** on `XX1911-1` and `luderitzbucht`.
- **Direct visual transcription (`43` five-figure groups, primary Reichstelegraphie form):**
```
68195 71235 37455 79752 50442 69500 99569 04638
56144 32255 24885 76989 62569 79309 15755 31685
29408 21951 75802 61155 00152 08903 65655 84035
77429 03173 90569 00915 75534 86201 54269 55049
25780 99251 56367 60154 49014 63858 29039 33951
63227 42068 42341
```
- **Positional Digit Distribution (`χ²`, `df=9`):**
  - `pos 0`: `χ² = 9.79` (uniform; **`43/43`** unique 3-digit prefixes `g[0:3]`)
  - `pos 1`: `χ² = 6.53` (uniform)
  - `pos 2`: `χ² = 3.28` (uniform)
  - **`pos 3`:** **`χ² = 22.81`** (`5` occurs **`12/43`** times!)
  - **`pos 4`:** **`χ² = 23.74`** (`5` occurs **`11/43`**, `9` occurs **`9/43`**, `6` occurs **`0/43`**; MC **`p = 0.00492`**!)
- **Low-Order 2-Digit Suffix (`g[3:5]`) Clustering:** **`31/43`** distinct endings with **`55` (`5×`: `37455, 32255, 15755, 61155, 65655`), `69` (`4×`: `99569, 62569, 90569, 54269`), and `51` (`3×`: `21951, 99251, 33951`)**. Exact 50,000-trial MC probability of `(max>=5 & second>=4)` among 43 uniform `00..99` endings: **`p = 0.00032`** (`max>=5`: `p = 0.00670`).
- **Commercial Codebook Check:** Not plain `ABC 4th/5th`, `Lieber's 1896`, or `Western Union 1901` (direct or reversed). Strong evidence that the 1911 British Foreign Office/consular cipher (`Prodrome London`) uses a **non-uniformly encoded low-order suffix / reversed-table / section-indexed 5-figure scheme**, NOT a flat random superencipherment.
