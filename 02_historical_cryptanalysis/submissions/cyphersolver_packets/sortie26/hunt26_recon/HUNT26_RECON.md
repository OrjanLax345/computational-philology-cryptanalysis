# Sortie 26 — Remaining `CEHM-Carso` / `CDLIV` Archival Recon

**Date:** 2026-12-21  
**#1 Nomination:** **Catalogue `#10764, #10773, #10774, #10775`** — *Limantour / Absalon ↔ Édouard Noetzlin (Paris), 4-telegram French code cluster (1900 & 1903)* (`CEHM-Carso, Fondo CDLIV.2a.1900.8.17322` and `CDLIV.2a.1903.11.129–131`)

## 1. Why `#10764 + #10773–#10775` Wins Sortie 26

- **Gate 1 (live space-encoded `gh api`):** **`0` PRs, `0` solutions, `0` issues** on every target ID (`10764, 10773, 10774, 10775`) and shelfmark/unique codeword (`17322, 220704–220706, CDLIV.2a.1903.11, espingole, verdissez, foliaces, agrafez`). Only `noetzlin 1903` returned 2 closed hits: unrelated `#1903` (`lasocki1771`) and `#2749` (`noetzlin1907`, cat. `1457`) — whose own `NOTES.md` explicitly states:
  > *"the 1900-1903 Noetzlin telegrams (catalogue 10764, 10773-10775) use the same code family (magdaleon = vous); not applied, listed as next step."*
- **Instant codebook break (`targets/noetzlin1907/key_1908.tsv`, 2,857 entries from 1908 contemporary decode lists; upstream credit preserved!):**
  - **Cluster total:** **`31/54` EXACT (`57.4%`) + `4` stem matches = `35/54` (`64.8%`)** on first pass *before* applying the 1901 Noetzlin decoder (`CEHM 218504`), the Jan 1903 annotated cable, or `lists_1908_raw.tsv`!
  - Confirms **8-year continuous use** of the same Noetzlin–Limantour French codebook (`1900 → 1903 → 1907 → 1908`).

| Cat ID | Date | Shelfmark | Tokens | Exact hits (`key_1908.tsv`) | Stem | Combined |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| `#10764` | 1900-09-25 | `CDLIV.2a.1900.8.17322` | 17 | **9** (52.9%) | 2 | **11/17** (64.7%) |
| `#10773` | 1903-12-15 | `CDLIV.2a.1903.11.129` | 5 | **2** (40.0%) | 0 | **2/5** (40.0%) |
| `#10774` | 1903-12-17 | `CDLIV.2a.1903.11.130` | 20 | **14** (70.0%) | 1 | **15/20** (75.0%) |
| `#10775` | 1903-12-19 | `CDLIV.2a.1903.11.131` | 12 | **6** (50.0%) | 1 | **7/12** (58.3%) |
| **Total** | **1900–1903** | **4 telegrams** | **54** | **31 (57.4%)** | **4** | **35/54 (64.8%)** |

### First-Pass Decoded Previews (Visually Verified Scans)

- **`#10764` (`1900-09-25`, `cehm_10764_p1.jpg`):**  
  `Foliaces **interessées,** **affaire** dynamite **paraissent** **bien** declorees~(disposera) **pour** **entente**. Boulingrin **vous** debrutiez halali~(Jugeant) **pour** discuter **avec** eux.`
- **`#10773` (`1903-12-15`, `cehm_10773_p1.jpg`):**  
  `**Veuillez** **vous** accoler beable rancidite` *(signed `Absalon`, Hacienda letterhead)*
- **`#10774` (`1903-12-17`, `cehm_10774_p1.jpg`):**  
  `**motif** **opération** elevation **dividende** Clane **limite** **prix** **ne doit depasser que peu** ours **et** **une quantité actions** ovine Tissez~(télégraphier) **si** **décidez** empan.`
- **`#10775` (`1903-12-19`, `cehm_10775_p1.jpg`):**  
  `**Agissez** librement **au sujet de** **prix** **et** **quantités**. Stridais~(supposant) chevaliez intention **donner** carapacon [cf. `caparacon=dividende`] pekin.`

### Visual OCR Corrections
- `#10775`: catalogue OCR read `"Agrafer librement"` → scan writes **`Agrafez librement jonquille`** (`jonquille = au sujet de`!). Also reads **`carapacon`** (likely transposed spelling of `caparacon = dividende`) and **`pekin`**.
- `#10774`: confirmed **`peu`** (not `pue`) and exact text `Clane duram ganelon ne doit depasser que peu ours cerveau gerbage ovine / Tissez si decagez empan`.

## 2. Neighbor Probes & Action for Desk 3

Polite `HTTP 200` HEAD sweep confirmed **67/67** neighbor images reachable across all 4 `CDLIV` clusters. On `CDLIV.2a.1903.11.*`:
- `128`: *Carte pneumatique* to Limantour (Elysée Palace Hotel, Paris).
- `132`: Calling card of J. C. Edouard Noetzlin (43 Avenue d'Iéna), closing the 1903 Noetzlin dossier.
- `133`: Start of next dossier (`Juan González Asúnsolo, 1903`).
- `126, 127`: `HTTP 200` (check these for earlier Noetzlin 1903 telegrams/glosses!).

**Action for Desk 3:** Apply the **1901 Noetzlin decoder (`CEHM 218504`)**, the **Jan 1903 annotated cable**, full `targets/noetzlin1907/lists_1908_raw.tsv` (for alternate/variant glosses of the 19 remaining tokens), check **`126, 127`** + **`1900.8.17318–17321`** (and check `noetzlin1907`'s 1907 alphabetical ordering between neighbors for tight bounds on `Foliaces, dynamite, elevation, Clane, ours, ovine, empan, Stridais, chevaliez, pekin`!), verify `carapacon ↔ caparacon`, and package a rock-solid **4/4** read/update referencing `targets/noetzlin1907/key_1908.tsv` transparently!

## 3. Remaining Open `CDLIV` Backlog (Logged for Sortie 27+)

- **Cluster A (`1893–1895`, `8` telegrams, `0` GH hits):** `#10820–#10825, #10828–#10829` (`Copiadores.Ministro-I/II`; `#10823` hits `desvario=conducto`, `#10824` hits `tornaguia=situacion` in `nunez1899`; `28/28` neighbor HTTP 200).
- **Cluster C (`1905`, `2` telegrams, `0` GH hits):** `#10826–#10827` (`Scherer` Marienbad/Paris drafts; compare `CEHM 232610`; `8/8` neighbor HTTP 200).
- **Cluster D (`1910–1913`, `3` telegrams, `0` GH hits):** `#10756, #10758, #10776` (`#10757` excluded — open PR `#2782`).

**Excluded:** `#10759–#10763` (live `#2942`), `#10757` (open PR `#2782`), `#10747` (closed PR `#2774`), `#1446` (open PR `#2670`), `#1457` (closed PR `#2749`).

## 4. Downloaded Primary Scans (SHA-256)

| Local file | Bytes | SHA-256 |
| --- | ---: | --- |
| `cehm_10764_p1.jpg` | 1,252,096 | `39dc27208415ae0e148077bbfd963666a58ab57d2a85f16779eccf90373b71a2` |
| `cehm_10773_p1.jpg` | 848,378 | `33401848b77bbd942eed6a8c0503ec3ff00d07a99418f23931f39d5018ec5c7b` |
| `cehm_10774_p1.jpg` | 1,045,483 | `cc6cf7d978cc3f9f78b5933f314ee7f455294f2f5d14d620362b1afc6d015423` |
| `cehm_10775_p1.jpg` | 582,363 | `6862f638e3e83fdb70056e85c6d6c4517db72a2af91a10f59efc9bbd84ec0397` |
