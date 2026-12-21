# Sortie 33 / Track 33B — Soviet 1921 Diplomatic Radiograms (`Cat #11193` & `Cat #11195`)

**Verdict:** `TRAFFIC_CARD_ONLY` (two open `0`-hit targets fully collated, pixel-transcribed, and quantitatively fingerprinted; **no unverified plaintext claimed**)
**Archive Source:** Polish *Biuro Szyfrów* intercept dossier `CAW-WBH I.301.8.660 part 1` (Wayback PDF, `140` pages, `138,434,621 B`).

---

## 1. Gate 1 — Live Target Status (`OPEN_NO_SOLUTIONS`)

- **`#11193`** (*Lutovinov → Chicherin, `No. 557`, 22 Jun 1921, `p. 26` & `p. 28`*): **`0`** live `gh api` hits.
- **`#11195`** (*Viktor Kopp → Chicherin / Litvinov, `No. 617`, 7 Jul 1921, `p. 95`, `MARS NOWY`*): **`0`** live `gh api` hits (`mars nowy` = `0`, `Litwinoff` = `0`).
- *(Excluded during Gate-1 triage as already closed upstream: `#8930` → `#2229`, `#1555` → `#497`.)*

---

## 2. Catalogue `#11193` — Lutovinov Dispatch `557` (`SWET` 1921, `pp. 26 & 28`)

### Dual-Witness Collation (`p026` vs `p028`)
- **`p026` (`70` groups)** omits **`11` consecutive groups** surviving on **`p028`**: `10307 14226 06929 09213 47240 61843 00050 94942 41442 23213 23908`.
- **`p028` (`82` groups)** duplicates **`01812`** (Row 2 Col 2 and Row 3 Col 4; appears once on `p026`).
- **Collated stream:** **`81` groups** (`02684` even-digit opener + `80` body groups = `400` digits, `380` after stripping `SWET` indicator digits).

### Quantitative `SWET` Confirmation & Solver Outcome
- **Digit distribution vs `swet1921/key.tsv`:** Pearson **`r = +0.8645`** (collated 81; `r = +0.8637` raw 82), `χ²` vs uniform = **`27.95`** (`df = 9`, collated 81; `30.58` raw 82) — confirms pure `SWET` `key.tsv` syllabary digits.
- **Indicator extraction (`decimal.txt`):** `p028` raw `early` = `50557 80995` → `(817, 085)` (**`085` is absent from the `44`-key `pool.tsv`**); collated `81` `early` = `50557 09954` → `(817, 564)`; `late` = `33314 28867` → `(854, 747)`.
- **Key search (honest negative):** `0/44` matches in `swet1921/pool.tsv`; Python simulated-annealing width scan (`w = 14..30`, exact `swet1921` `score_table()`) stayed unconverged (`best = -0.6860` at `w = 29` vs calibrated known wire `621` true score `+1.4776` / blind SA `-0.5910`). Full decryption requires a heavier GPU/Rust columnar-transposition search on the collated `81`-group stream.

---

## 3. Catalogue `#11195` — Viktor Kopp Dispatch `617` (`MARS NOWY`, `p. 95`)

- **Preamble:** `No. 82 Berlin w 153 8/7 4 20 / Tschitscherin Moskau fuer Litwinoff. funkspruch nr 617 vom 7 Juli 1921 rasschifrowatj nemedlenno litschno mars nowy stop. / Kopp`
- **Groups:** **`134`** pixel-verified 5-digit groups (`79312` opener + **`133`** body groups).
- **Paleographic notes:** `R14C7` carries inline correction **`23153 = 23101`**; `R13C1` transcribed **`23412`** (note cursive slant could also read `23112`). Anomalous outlier groups visually cropped and verified: `30405`, `57225`, `67085`.

### Five Undocumented Mathematical Laws (`10,000`-trial MC, `seed = 617`)

| Law | Observation | Statistic / `p`-value |
|---|---|---|
| **1. `d[2]` restricted to `{1, 2, 3, 5, 8}`** | **`130/133` (`97.7%`)**; `{1:28, 2:27, 3:32, 5:23, 8:20}`; **zero `6/7/9`** | exact binomial **`p = 3.602e-35`**; `χ²(df=4) = 3.30` |
| **2. `d[2]` `lag-2` & `lag-3` anti-repeat** | `lag-2` same = **`8/128`**; `lag-3` same = **`13/127`** | MC **`p = 0.00000`** (`lag-2`), **`p = 0.00210`** (`lag-3`) |
| **3. `d[0:2]` range & clustering** | **`131/133` (`98.5%`)** in `01..38` (missing `10`; outliers `57, 67`); adj `\|Δp\| <= 2` = **`43/130`**; adj exact = **`16/130`** | MC **`p = 0.00000`** (`<=2` & exact) |
| **4. `d[3:5]` decay & autocorrelation** | **`132/133`** in `01..28` (`0` zeros; `01:24, 02:18, 03:17, 04:14, 05:14, 06:12`; outlier `85`); `r_lag1 = +0.1510` | MC **`p = 0.04100`** |
| **5. Coupled local step law** | **`12/16` (`75.0%`)** of consecutive exact-same `d[0:2]` pairs have **`\|Δd[3:5]\| == 1`** (e.g. `23803→23302`, `23815→23314`, `09804→09503`, `05809→05510`) | Distinct 3-field book/grid coordinate structure (non-`SWET`) |

---

## 4. Next Steps & Mirror Policy

- **Next compute/archival step:** Run a heavier Rust/GPU columnar-transposition beam/SA solver (`w = 14..32`, `fill = 0..4`) on `#11193`'s collated `81`-group stream using `swet1921`'s exact `score_table()`; search `I_301_8_660_2..5.pdf` for additional `MARS NOWY` wires to break `#11195` jointly.
- **Mirror whitelist (`3` text/code files only):** `wbh_11193_11195_verified.json`, `HUNT33B_REPORT.md`, `verify_hunt33b.py` (plus `packet_manifest.json` per v2 protocol).
- **Excluded from mirror:** `_ia/`, `renders/`, `build_hunt33b.py`, `solve_swet_11193.py`, `solve_swet_11193_v2.py`, all `.pdf`/`.png`/`.jpg`.
