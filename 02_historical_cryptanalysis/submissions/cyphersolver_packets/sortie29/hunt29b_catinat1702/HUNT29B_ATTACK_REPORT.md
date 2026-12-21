# Hunt 29B — `catinat1702` (`Cat #354`, Marshal Catinat, 15 Sept 1702) Key Audit & Structural Analysis

**Date:** `2026-12-21`  
**Target:** Unsolved Catalogue `#354` (`Cryptoole XX1702-1`) — Marshal Nicolas de Catinat, camp of "Ingleshem" (probably Lingolsheim), 15 Sept 1702 (`Aargau Kantonsbibliothek, Acta Helvetica`, `Dup.ta Nr. 93, f. 238`)  
**Gate-1 Status:** **`OPEN_NO_SOLUTIONS`** (`0` open PRs, `0` solutions)  
**Verdict:** **`TRAFFIC_CARD_ONLY`** — **NO `BREAK`** (all `13` probed Louis XIV keys + `5` full `k=-100..+100` shift sweeps negative; `Vault II` holds no clear 14–16 Sept copy; targeted RX 5700 XT tier tests confirm `<= 99` is **not** a standalone letter alphabet; **5 new context-anchored homophone links + no-self-doubles rule discovered**!)

---

## 1. Inventory & Two-Tier Structural Audit (`N = 591, S = 185, 3..464`)

- **Overall:** `N = 591`, `S = 185`, `N/S = 3.195`, `IC = 0.00867`.
- **Tier breakdown:**
  - `<= 50`: `N = 165` (`27.9%`), `S = 24`, `N/S = 6.88`, `IC = 0.05876`
  - `<= 99`: `N = 252` (`42.6%`), `S = 49`, `N/S = 5.14`, `IC = 0.03086`
  - `> 99`: `N = 339` (`57.4%`), `S = 136`
- **Free mixing across the `99` boundary:** `LO -> LO` `44.2%`, `LO -> HI` `55.8%`; `HI -> LO` `41.6%`, `HI -> HI` `58.4%`. Confirmed/candidate homophone pairs cross `99` (`10/17 <-> 291`, `22 <-> 277`, `97 <-> 101/350`, `30 <-> 326`), confirming a **mixed homophonic nomenclator/syllabary** rather than a strict `<=99`-only letter bank.
- **Type-level parity hygiene:** Token-level `m10 = 71.6` skew in `<=99` is driven by frequent round numbers (`50:18, 30:12, 20:7, 10:7`), **not** a type-level grid law (`unique <=99`: `26E / 23O`, mod-10 counts `{3..8}`).

---

## 2. Two New Structural Findings (Beyond `NOTES.md`)

### Finding A — Five New Context-Anchored Homophone Links (`IC` `+33.3%`: `0.00867 -> 0.01155`)
Permutation test (`2,000` random shuffles): `CTX_2_2 = 1` (`p < 0.0005`), `L2R1 = 5` (`p < 0.0005`).
- **Prior known (`NOTES.md`):** `10 = 17`, `22 = 277`, `101 = 350`.
- **New context-anchored links:**
  1. **`24 = 84`** (**exact 5-token `2-left, 2-right` match**): `1.18.09: 200 33 [84] 3 8` vs `2.12.12: 200 33 [24] 3 8`. **Bonus paleographic resolution:** confirms fold-cut token **`2.12.13 = 3`** (not `9`).
  2. **`97 = 101 = 350`** (`3`-way extension): `1.09.09: 20 78 [97] 110 327` vs `2.03.13: 20 78 [350] 110 50 327` (**also flags `50` as a possible null or optional vowel!**).
  3. **`10 = 17 = 291`** (`3`-way candidate): `1.01.08: 41 269 [291] 10`, `1.23.12/2.23.02: 41 269 [17] 10`, `1.11.12/2.09.09: 41 269 [10/17] 66`, `2.16.05: 291 17`.
  4. **`20 = 85`:** `1.16.06: 22 [20] 50 84` vs `1.07.01: 22 [85] 50 84`.
  5. **`30 = 326`:** `2.15.02: 82 [30] 13 101` vs `1.12.07/2.10.04: 82 [326] 13 101/350`.

### Finding B — Zero Exact Self-Doubles Rule (`0` vs `5.11`, Poisson `p = 0.0060`)
- Zero adjacent identical tokens (`x x`) appear anywhere in `591` groups (expected `5.11`, **`p = 0.0060`**).
- Yet **`4` adjacent pairs occur strictly *within* `{10, 17, 291}`** (`1.01.08: 291 10`, `1.23.12: 17 10`, `2.16.05: 291 17`, `2.23.02: 17 10`), matching the classic 1702 French clerk rule of alternating homophones to disguise double letters (e.g., `ee`, `ll`, `ss`).

---

## 3. Louis XIV / War of the Spanish Succession Key Cross-Test (`13` Probed, `8` Numeric Tables + `5` Shift Sweeps)

| Key File | Entries (Range) | Coverage | `emf_24` QG | Null Mean | `z` vs Relabel |
|---|---:|---:|---:|---:|---:|
| `targets/luxembourg1710/key.tsv` | 196 (`1..493`) | 227/591 (38.4%) | -4.893 | -4.815 | -0.57 |
| `targets/chateauneuf1691/key.tsv` | 185 (`3..364`) | 299/591 (50.6%) | -5.049 | -4.738 | -2.21 |
| `targets/baluze1709/key.tsv` | 40 (`2..97`) | 105/591 (17.8%) | -5.490 | -5.273 | -0.62 |
| `targets/geertruidenberg/key_torcy.tsv` | 281 (`1..823`) | 249/591 (42.1%) | -4.434 | -4.611 | +0.94 |
| `targets/feuquieres/key_petit_chiffre_1690.tsv` | 163 (`2..366`) | 242/591 (40.9%) | -5.388 | -5.169 | -0.91 |
| `targets/feuquieres/grand_chiffre_1691.tsv` | 479 (`1..587`) | 482/591 (81.6%) | -4.770 | -4.816 | +0.43 |
| `targets/feuquieres/herleville_key.txt` | 45 (`2..362`) | 44/591 (7.4%) | -4.056 | -4.696 | +1.62 |
| `targets/botti1710/key-and-read/key.tsv` | 29 (`0..145`) | 81/591 (13.7%) | -5.006 | -5.408 | +0.82 |

- All `5` full shift sweeps (`k = -100..+100`) are negative: `luxembourg1710 k=+47` is a single-nomenclator-word spike (`M. le maréchal de Villars` followed by gibberish); `chateauneuf1691 k=+54` and `key_torcy k=-64` are gibberish.
- **Archive.org `mmoiresmilitai02vauluoft` (*Vault II*, `2,060,239` chars):** `0` hits for `14/15/16 septembre`, `Lingolsheim`, `Ingleshem`, or `lettres chiffr*` (`Zurlauben`: `16` hits, all referring to Italy/Mantua).

---

## 4. Targeted RX 5700 XT Structural Test (`1,916,928,000` Evals, `max_chunk = 160.5 ms`, `parity = 4.77e-7`)

| View (`emf_24`, `HOM_STRICT`) | Real QG | Shuf Mean ± SD | ΔQG | `z` vs Shuf | KL |
|---|---:|---:|---:|---:|---:|
| `CAT_LE50` (`N_kept=165, S=24`) | -2.7457 | -2.9010 ± 0.1041 | +0.1553 | +1.49 | 0.042 |
| `CAT_LE99` (`N_kept=252, S=49`) | -3.1072 | -3.1448 ± 0.0630 | +0.0376 | +0.60 | 0.022 |
| `CAT_COLL_F2` (`N_kept=528, S=114`) | -3.7315 | -3.8171 ± 0.0035 | +0.0856 | +24.46 | 0.054 |

- `CAT_LE50` and `CAT_LE99` fail to clear random shuffles (`z = +1.49, +0.60`).
- `CAT_COLL_F2` beats shuffles (`+0.0856`) from genuine multi-token nomenclator/phrase repeats (`41 269 17 10 14 84 101 22`, `409 50 28 428 82 326 13`, `62 282 260 198 393 28`), **but yields zero coherent 1702 French prose** — confirming `TRAFFIC_CARD_ONLY` (not a break).

## 5. Best Unlock Path
1. Transcribe the Aargau `AH 52/93` sibling scans already noted in `NOTES.md` (29 Oct 2026) — our `5` new homophone links (`24=84`, `97=101=350`, `10=17=291`, `20=85`, `30=326`) and `2.12.13 = 3` resolution feed directly into that alignment.
2. User optional check on Google Books `BUT_hUwNO3UC` (*Mémoires de Catinat* 1819, t. III, 14–16 Sept 1702) for a printed clear copy/minute.
