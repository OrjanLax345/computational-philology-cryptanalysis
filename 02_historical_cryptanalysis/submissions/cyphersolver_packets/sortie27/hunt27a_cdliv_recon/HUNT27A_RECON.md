# Sortie 27 / Track 27A — Remaining *Fondo CDLIV* Archival Triage

**Date:** 2026-12-21  
**#1 Nomination:** **Cluster A — `Cat #10820–#10825, #10828–#10829`** (`8` *Copiadores* outgoing telegrams, Aug 1893 & Nov 1895; `0` raw / `0` exact `gh api` hits across all 16 queries!)  
**#2 Bonus Target:** **Cluster C — `Cat #10826–#10827`** (`2` Hugo Scherer Jr. 1905 Marienbad/Paris drafts + **all 3 downloaded pages of key sheet `CEHM 232610` / `CDLIV.2a.1906.8.149`**; `0` raw / `0` exact `gh api` hits!)

## 1. Gate-1 Live `gh api` Summary (29 Space-Encoded Queries)

| Cluster | Cat IDs | Queries | Raw hits | Exact hits |
| --- | --- | ---: | ---: | ---: |
| **A (*Copiadores*, 1893–1895)** | `10820–10825, 10828–10829` | 16 | **0** | **0** |
| **C (*Scherer*, 1905)** | `10826, 10827` (+ `232610`, `KOPFPUTZ`) | 5 | **0** | **0** |
| **D (*Paris/Córdoba*, 1910–1913)** | `10756, 10758, 10776` (`#10757` EXCLUDED: open PR `#2782`) | 8 | 1 (`#10776` → closed `#2445` catalogue note) | **0** |

## 2. Why Cluster A (`#10820–#10825, #10828–#10829`) Wins Track 27A

Cluster A splits cleanly into **three immediately actionable sub-clusters**, all visually verified from downloaded `HTTP 200` `visor.cehm.org.mx` scans (`_ia/c10820_p1.jpg` .. `c10829_p1.jpg`):

1. **Sub-cluster A1 — Hacienda Spanish (`#10820, #10823, #10824, #10825`, 1893–1895):**
   - **5 exact matches** in `clave_hacienda_1899_1900.tsv` (`#2942`) + `nunez1899`: `abrego=Ud.` (2×, `#10820`), `desvario=conducto` (`#10823`), `consulto=asunto` (`#10823`), `impulsar=hacer` (`#10823`), `baba=a` (`#10825`).
   - **3 stem matches:** `cocen~cocer=aludir` (`#10823`), `emaneme~emanarle` (`#10823`, attested `9922`), `divaga~divagaria` (`#10823`, attested `9922`).
   - **Cross-telegram links:** `ropilla` (`#10823, #10824`), `Crossing` (`#10820, #10823`), and **`harvest`** (`#10825` — also in `#10763` / `#2942`!).
   - **Significance:** Extends the proven lifespan of the Mexican Ministry of Finance private codebook by **6 years backward** (`1893 → 1895 → 1899 → 1900`, 8 years continuous!).
   - *(Honest check: `tornaguia` was absent from local `key_frozen.tsv`/`sources`/`hac`; Desk 3 should check `9922–9930` & neighboring `Libro2` press-copy leaves.)*

2. **Sub-cluster A2 — *Caslob*, London (`#10821, #10822`, 12 & 14 Aug 1893) — `ABC` COMMERCIAL CODEBOOK BREAK CANDIDATE:**
   - ***ABC Universal Commercial Electric Telegraphic Code* (`abcuniversalcom02thuegoog`, 1901):** **`9/15` (`60.0%`)** exact codeword hits (`adventurer, anthem, militated, sunlit, incursion, alecost, lacerating, swingingly, paroxysm`)!
   - ***ABC* 1874 (`abcuniversalcom04thuegoog`):** **`7/15` (`46.7%`)** exact hits (`anthem, tithable, militated, sunlit, alecost, paroxysm, weepingly`).
   - *Action for Desk 3:* Pull exact `archive.org` page scans of `ABC` 4th Ed. (1883) / 5th Ed. (1901) for every codeword in `#10821` and `#10822` to read definitions visually → **high chance of a FULL 2/2 commercial-codebook break!**

3. **Sub-cluster A3 — *Borthwick*, London (`#10828, #10829`, 8 Aug 1893):**
   - `WesternUnionTelegraphicCode` (1901): **`5/11`** (`patchwork, votaries, quandary, unexplored, patented`); `ABC` 1901: **`3/11`** (`patchwork, sibilant, quandary`). Shared token `hackney`; `#10829` repeats `twaddle`.

## 3. Bonus Runner-Up — Cluster C (`#10826–#10827`, Hugo Scherer Jr. 1905)

- **Key sheet recovered (`CEHM 232610` / `CDLIV.2a.1906.8.149`, 27 Nov 1905, misfiled in 1906):** all 3 pages downloaded (`_ia/key_232610_p1..p3.jpg`) and transcribed (**30 code–meaning pairs** — e.g. `alma = Mexican Government`, `kopfputz = Mexican Dollars`, `kneaded = silver`, `stickzeug = loan`, `parleying = 75 millions`, `vorbildung = 5% Bonos Mex. I/IV serie`).
- **Direct hits on `#10826` (Marienbad) & `#10827` (Paris):** `alma` (`#10826, #10827`), `kopfputz` (2×, `#10826`), `kneading~kneaded` (2×, `#10826`) — `#10826` is already largely readable in clear English (*silver refining vs Mexican Dollars, 902 fine, Russian Government*).
- **Codeword origin clue:** `WesternUnionTelegraphicCode` (1901) hits **`8/23` (`34.8%`)** of Scherer's codewords with numbered Berne/WU entries (`137829 Spraak`, `145378 Treibstock`, `156193 Volksspiel`, `136591 Spaltungen`, `156569 Vorblasen`, `77340 Kneaded`).

## 4. Cluster D (`#10756, #10758, #10776`) — Low Immediate Yield

- `#10757` strictly excluded (open PR `#2782`, `ernestomadero1911`).
- `#10758` (1912 Paris cable, `WIPPLANK/VLASBOER`) scored `0` hits across all 5 local codebooks; `#10776` (1911 Córdoba) uses hyphenated 2–3 digit groups (`59-100-82`, `266-266-199`). Primary and neighbor scans saved in `_ia/`.

## 5. Manifest Note

21 primary + key-sheet scans verified by exact byte size and SHA-256 in `hunt27a_candidates.json` (`_ia/c10820..c10829_*.jpg`, `_ia/key_232610_p1..p3.jpg`, `_ia/c10756/10758/10776_*.jpg`). Additional neighbor scans (`n_1905_9_43/45`, `n_1910_*`) and raw `gh api` log (`_ia/gh_gate1_27a.json`) are saved locally in `_ia/`.
