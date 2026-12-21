# Track 30B Report — CEHM-Carso `CDLIV.2a.1906.9` + `1905.12.74/76p5` (`Cat #1461`)

- **Verdict:** `FULL_BREAK_AND_OFFICIAL_SUPPLEMENTS`
- **Gate 1 (GitHub API, 2026-12-21):** `0` hits for `1906.9.12`, `1906.9.13`, `1906.9.15`, `regagado`; `1904.11.61` already listed as unreviewed `S1` in `PR #2762` (credited honestly as cross-witness only, NOT claimed as new break). `1906.9.2` and `1906.9.18` noted in `NOTES.md` L33 as unused supplements.
- **Scale:** **10** unextracted telegrams (**283** declared words; `8/10` exact token parity, `2/10` explained by billing header / excluded signature) + **2** official printed supplement lists (**No. 9**: `47` entries, **No. 10**: `28` entries + p.621 note) = **208** unique codes (**100** strict `NEW` + **75** `SUPPLEMENT_OFFICIAL` = **+175 net additions**, projecting live union `249` -> **`424`**).
- **Contradictions against live keys:** **0** (`key_frozen.tsv` [109] + `key.tsv` [41] + `#2985` [118] = `249` union).
- **Boundary refinements:** `subtenses` = `we have written`, `suedpoles` = `you`, `suedsonne` = `to you`, `revincing` = `letter` (independently matching `speyer1904/table_1904.tsv`).
- **12.31 cross-witness:** `CDLIV.2a.1904.11.61 p1` line 10 confirms `spaetkost stecken steps salzhecht but` -> `salzhecht` = `Paris` (informing `NOTES.md` L156 and `CONFLICTS_suite.md`).
- **Date monotonicity:** `8/8` strictly ordered: `hawbuck` (23 Feb) < `hawfinch` (24 Feb) < `headful` (16 Mar) < `heliolatry` (20 Apr) < `helmles` (24 Apr) < `hemigale` (6 May) < `heroical` (10 Jun) < `hidebound` (30 Jun).
- **Replay:** `replay_speyer1906.py` -> `REPLAY_OK: 0 errors`.
- **Negative / deferred sweeps:** `CDLIV.2a.1903.7.{68,71,95,97}` sampled and confirmed to belong to the **pre-July-1904** older book (distinct from 1905–1906 book; excluded from this expansion). `CDLIV.2a.1905.12` untouched multi-page packets (`12.7, 12, 42, 49, 54, 64, 65, 66, 72, 99, 105, 109`) and `1906.8.*` Scherer neighbors catalogued for future sorties.
- **Files for archive mirror (EXCLUDE `_ia/`, `crops/`, `renders/`, `cache/`, probe/build helper scripts):**
  - `clave_speyer_1906_extension.tsv`
  - `speyer1906_verified.json`
  - `replay_speyer1906.py`
  - `DRAFT_ISSUE_limantour1905_1906_9.md`
  - `HUNT30B_REPORT.md`
  - `verify_hunt30b.py`
