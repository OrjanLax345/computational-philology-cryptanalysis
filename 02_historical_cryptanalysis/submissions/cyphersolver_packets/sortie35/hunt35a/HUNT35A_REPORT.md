# Sortie 35A Report — `VANGLO` `Cat #10758` `FULL_BREAK` & `ANGLOVAL` `1910.27.136` (`+25` Codewords → `127` Union)

- **Verdict:** `FULL_BREAK_CAT10758_AND_ANGLOVAL_1910_27_136` (**STAGED ARCHIVE-ONLY** — zero outbound upstream writes).
- **License:** MIT License. Zero copyrighted scan images redistributed; 11 CEHM-Carso SHA-256 digests recorded in `vanglo_sortie35a_verified.json` and `STAGED_ISSUE_vanglo_cat10758_full_break.md`.
- **Gate-1 (`dbourdeau/cyphersolver`):** `0` hits for `VANGLO`, `WIPPLANK`, `VLASBOER`, `10758`, `1910.18`, `1910.27`, and `1906.8`. (`Scherer 1906` returned `#2975` [1905 channel], `#3001` [Speyer supplements], and unrelated closed `#1906`.)
- **59-Page Neighbor Sweep (all HTTP 200):**
  - `CDLIV.2a.1910.18` (`90–120` excl. `104, 105, 107, 108`): **27** `p1` pages (plus `p2` checks on `99`, `118` — clear Spanish negative controls).
  - `CDLIV.2a.1910.27` (`130–158` excl. `143, 145, 147, 149`): **25** `p1` pages — **JACKPOT**:
    1. **`1910.27.150 p1`** = **COMPLETE contemporary handwritten decode of `Cat #10758` (`1910.27.145 p1`)**, upgrading `#10758` from `PARTIAL_BREAK` (`23/47`) to **`FULL_BREAK` (`45/45` space-separated tape tokens; `47` declared cable words)**, adding **`21` new unique codewords** (`gennade` 2×, `pelamide`/`pelamides` base+plural pair), confirming `mellaceil`, `wipplank` (2×), `vlasboer` (4×), `glutinar`, `risogni`, and conservatively flagging `trowsers` as `MULTI_WITNESS_DIVERGENT` (`war` on `150p1` vs `warships` on `147p2`).
    2. **`1910.27.136 p1`** (`Biarritz, 14 Sep 1912`, `MEXICO 169 9 = VIA ANGLOVAL`) = **`FULL_BREAK` (`5/5` body tokens)**, adding **`4` new codewords** (`misellae`, `sicelia`, `tamuge`, `sitemos` — flagged `NEW_AMBIGUOUS_SPAN`).
    3. **Date Correction (`1910.27.145 p2` + `1910.27.148 p1`):** Clear envelope stamp `PARIS 75 / R. LA PEROUSE 8:35 [1]8 du 10 12` + `JUEVES` = sent **Thursday 17 Oct 1912**, received Paris **Friday 18 Oct 1912, 08:35**, corroborated by Hugo Scherer Jr. (`"Hugonior"`, `2ª Capuchinas 44, México`) letter of `Octubre 18 de 1912`.
    4. `1910.27.151 p1` & `1910.27.155 p1`: clear English `Hugonior` (Hugo Scherer Jr.) items (no cipher sheets attached).
  - `CDLIV.2a.1906.8` (`148, 151–156`): **7** `p1` pages — all clear English/French correspondence (Speyer Brothers, Edgar Speyer, Limantour); zero new Scherer cipher/key sheets.
- **Col-0 Cross-Check (10 Prior TSVs):** `0` collisions across all 9 non-`VANGLO` project TSVs (`clave_scherer_1905.tsv`, `nunez1899` key & frozen, `clave_hacienda_1899_1900.tsv`, `limantour1905` key & frozen, `clave_speyer_1904_1907_1908.tsv`, `noetzlin1907/key_1908.tsv`, `bunkerhill1899/key.tsv`); `6` exact/stem/divergent overlaps with prior 102-word `clave_docena_vanglo_1912_1913.tsv` (**union = `127` unique codewords**).
- **Whitelisted Mirror Deliverables (`7`, `mirror_subdir: "sortie35/hunt35a"`):**
  - `LICENSE`
  - `HUNT35A_REPORT.md`
  - `STAGED_ISSUE_vanglo_cat10758_full_break.md`
  - `vanglo_sortie35a_verified.json`
  - `clave_docena_vanglo_sortie35a.tsv`
  - `replay_vanglo_35a.py`
  - `verify_hunt35a.py`
