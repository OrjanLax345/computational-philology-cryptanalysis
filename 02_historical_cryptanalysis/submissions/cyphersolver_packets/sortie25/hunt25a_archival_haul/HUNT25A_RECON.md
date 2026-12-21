# Sortie 25 / Track 25A — Archival Key-Match Haul

**Date:** 2026-12-21  
**Primary Pick (#1):** **Catalogue `#10763`** (*lead*) + sister cluster **`#10759–#10762`** — *Camacho (London) → Ministro de Hacienda (Mexico), Oct–Dec 1900* (`CEHM-Carso, Fondo CDLIV.2a.1900.8.*`)  
**Backup (#2):** **Catalogue `#352`** — *Sir Edward Hyde → "Mr Milles", 1 Nov 1659* (`BL Add MS 4166 ff. 92–93`, *Thurloe State Papers* Vol. VII pp. 775–776, `DECODE R4886`)

## 1. Why `#10763` (+ `#10759–#10762`) Wins Track 25A

- **Gate 1 (live space-encoded `gh api` on upstream `cyphersolver`):** **`0` PRs, `0` solutions, `0` issues** on every target ID (`10759–10763`) and shelfmark (`17324, 17326, 17334, 17343`). Only unrelated numeric collisions appeared (`17337` -> closed `#2492` Romanian target; `CDLIV.2a.1900` -> closed PR `#2749` `noetzlin1907`; `camacho` -> closed PRs `#464` `nunez1899` and `#1564` `limantour1905`).
- **Open, `HTTP 200`, visually verified primary scans:** All 8 pages of the 5-telegram cluster downloaded cleanly from `visor.cehm.org.mx` (plus `#10764` p. 1).
- **Verified key-match overlap (`targets/nunez1899`, 130 unique Hacienda codes from independent 1899 translated siblings `9922/9929/9930` + `9928`):**
  - **Lead `#10763` (`14 Dec 1900`, No. 67, `100` word tokens):** **`5` exact unique types (`10` occurrences)** + **`2` stem/spelling matches** (`varie` ~ `vario`; `cochado` ~ `corchado`) = **`12/100` tokens already unlocked!**
  - **Whole cluster (`#10759–#10763`):** **`9` exact unique types (`16` occurrences)** + **`4` stem/spelling matches** = **`13` distinct matched Hacienda codewords**!

### Verified `nunez1899` Token Overlaps Across `#10759–#10763`

| Observed token | Match type | `nunez1899` key | Plain value | Key source | Seen in |
| --- | --- | --- | --- | --- | --- |
| `abrego` | exact | `abrego` | `Ud.` | `key_frozen.tsv` (9930) | `#10763` (2×) |
| `cotorro` | exact | `cotorro` | `Banco` | `key_frozen.tsv` (9922, 9929) | `#10763` (2×: *"Banco Central"*) |
| `emulsion` | exact | `emulsion` | `deposito` | `key_frozen.tsv` (9929) | `#10759` (1×), `#10762` (2×) |
| `emulsiones` | exact | `emulsiones` | `depositos` | `key.tsv` (frozen-stem) | `#10763` (3×) |
| `final` | exact | `final` | `emprestito` | `key_frozen.tsv` (9922) | `#10760` (1×) |
| `igualo` | exact | `igualo` | `Gobierno` | `key_frozen.tsv` (9922, 9930) | `#10763` (2×) |
| `indice` | exact | `indice` | `Hoy` | `key_frozen.tsv` (9930) | `#10759` (1×) |
| `remero` | exact | `remero` | `Presidente` | `key_frozen.tsv` (9922, 9929) | `#10761` (1×: *"Señor Presidente"*) |
| `remocion` | exact | `remocion` | `prestamo` | `key.tsv` (9928) | `#10763` (1×: *"mediándose préstamo"*) |
| `varie` | stem | `vario` | `telegrafio` (*telegrafíe*) | `key_frozen.tsv` (9930) | `#10763` (1×: *"telegrafíe Ud."*) |
| `czarinas` | stem | `czarina` | `Casa` (*Casas*) | `key_frozen.tsv` (9922, 9929, 9930) | `#10761` (1×: *"otras Casas italianas"*) |
| `excusar` | stem | `excuse` | `disponga` (*disponer*) | `key.tsv` (9928) | `#10759` (1×: *"sírvase disponer"*) |
| `cochado` | spelling? | `corchado` | `autorizado` | `key_frozen.tsv` (9930) | `#10763` (1×; omitted `r` — verify zoom) |

### Visually Verified Inline Preview — `#10763` (`CDLIV.2a.1900.8.17343`)

> `credential hemlock impulsar cardo [120000] a banco central mexicano por terceto necios harvest colonial pero enojan saquee [Ud.] que a acechos [depositos] trasferiran dosel contra [Banco] central a [Gobierno] capitoline sus requiebros deduciendo toda sustento para credencial y mediandose [prestamo] y lirios centurion carillon que insuden [depositos] para confio embojo requierese repizco [telegrafie~] [Ud.] eliquetero a credencial imponerme [autorizado?] con libretes para henchir experto conjurando [depositos] como hullera cardo hasta acechos febrero feorico que [Banco] central corchee deutsche bank su cebador coponente para segregar eter collusory cuenta y pisar dobladura experto que eligira tinglar cabinet orden para zanjarse despues a [Gobierno]`

### Visual Corrections Caught vs Catalogue Notes
- `#10759`, `#10762`, `#10763`: manuscript writes English **`Credential`** (not `credencial`) in the opening lines; `#10763` later uses `credencial` twice.
- `#10759` p. 1: **`Verdea`** (not `Verden`) and **`Rebuko`**; p. 2 adds `Necios Harpoon Line Harto o Terceto Necios Hassh Servase Excusar cuanto antes`.
- `#10763` p. 1: `No. 67`, London, `DIC 14 1900`, `107 words`, `4:10 PM`, Mexican Telegraph Company *Via Galveston*; faint pencil glosses visible (e.g., beneath `dosel` — check at higher crop zoom).
- `#10763` p. 2: manuscript writes **`cochado`** (likely omitted `r` for `corchado = autorizado`) and **`varie`** (verb-ending inflection of `vario = telegrafio`).

### Secondary Codebook Probe (Honest Null / Lead for Desk 3)
English-form tokens (`hemlock, harvest, colonial, capitoline, centurion, carillon, collusory, cabinet, dismember, helmeted, circus, harness, excursion, blotted`) were checked against three open Archive.org codebooks:
- `WesternUnionTelegraphicCode` (1901): **5/21** line-start hits (`hemlock, harvest, colonial, cabinet, harness`) + inline hits (`Credential*`, `carillon`, `dismember`, `circus`, `excursion`, `helmeted`, `dynamite`, `boulingrin`).
- `abcuniversalcom02thuegoog` (1901): **4/30** (`hemlock, harvest, colonial, harpoon`).
- `liebersstandard01liebgoog` (1896): **3/15** (`harvest, colonial, dynamite`).
- `abcuniversalcom04thuegoog` (1874): **3/30** (`harvest, colonial, harness`).

**Action for Desk 3:** Cross-match `#10759–#10763` against (a) **neighboring translated `CDLIV.1a/2a` telegrams** in the same Limantour collection on `visor.cehm.org.mx`, (b) any **unlinked Hacienda/Banxico Spanish codebook** or *Slater / Watkins / Moreing & Neal* English edition, and (c) zoomed crops of `#10763` p. 1's faint pencil glosses.

## 2. Verified Backup (#2) — Catalogue `#352` (Hyde → "Mr Milles", 1 Nov 1659)

- **Gate 1:** `0` PRs, `0` solutions (`4886` -> `0`; `352 hyde` -> `1` unrelated McClellan `#352`; `milles` -> `1` unrelated `#86`).
- **Open scans downloaded:** thur07_n782_w1600.jpg (p. 775) and thur07_n783_w1600.jpg (p. 776) from `collectionofstat07thur`.
- **Visual OCR correction:** `369 45:` -> **`369 451 Mr. Payne.`**; `you may y;,` -> **`you may use`**; `a;` -> **`as`**.
- **Key gap (honest negative):** `targets/hyde/barwick_key.py` (`max 688` vs `#352 max 966`) does **not** match (`670=Portsmouth`, `601=Mazarine Cardinal`), and a bigram scan of *Thurloe* Vols. 1–7, *Clarendon* 1/4, *Nicholas* 1–4, *Stuart* 1–3, and *HMC* returned `0` sibling occurrences. `Clarendon IV` corroborates cover names `Edmundson = Charles II` and `Hancock = Brodrick`. The `BL Add MS 4166` key sheets (`R4887–R4913`) require login (not bypassed).

## 3. Downloaded Primary Files (Relative Paths & SHA-256)

| Local file | Bytes | SHA-256 |
| --- | ---: | --- |
| cehm_10759_p1.jpg | 1,175,539 | `15a025e0f8322cbde80e780b738f6eea16644740a5339ce16531f70dc98d439e` |
| cehm_10759_p2.jpg | 1,133,369 | `2d6a63c644ff64df3cc351730eca42e76a18cf7328a45e5d280632d64d48bec6` |
| cehm_10760_p1.jpg | 1,228,407 | `fedd0690d7f6f53a3eee050bb91e22631d94244687ebafd8293adf5d3f93f46b` |
| cehm_10761_p1.jpg | 1,199,279 | `c422c178bbda50a57b7f498850a806068d49357b9bfeefb8d606aada0b18e917` |
| cehm_10761_p2.jpg | 985,576 | `359e7857b0547152f7166d209deecdb54dd893398d52c88d9c8c203fae97b31d` |
| cehm_10762_p1.jpg | 1,220,672 | `e7d02f93d08ceb351c1899d7376416e96e9d2ae58ba123fa75bec97b4cdf5de3` |
| cehm_10763_p1.jpg | 1,635,108 | `269c3cae0bf0cdc9f7baf7ca728abb5ab977b07fa9f1ad8f87e67d4f6942744d` |
| cehm_10763_p2.jpg | 1,734,665 | `d0c134f82c3b7a450218fa1d7d6ca94a1034d9218be27b93a02661e2b524c2b3` |
| cehm_10764_p1.jpg | 1,252,096 | `39dc27208415ae0e148077bbfd963666a58ab57d2a85f16779eccf90373b71a2` |
| thur07_n782_w1600.jpg | 1,601,629 | `c8328e268e0ca934a9d852f751d09cb5b0269a32b849522c54d797799126ea5c` |
| thur07_n783_w1600.jpg | 1,470,927 | `48e123e6e174701e8c7c986829de988e553020d25ea923492bf9f13a56d1e4dc` |

## 4. Screened & Excluded Candidates (Summary)

24 previously audited, solved, open-PR, or access-blocked targets were screened and recorded in [hunt25a_candidates.json](hunt25a_candidates.json) (`ralamb1657`, `1563`, `1338`, `Mazzini 11036/11051–11057`, `ercole1547`, `3770`, `kronauer1784`, `barlow1807`, `840`, `841`, `onate1648`, `10747`, `1446`, `2838/2839`, `717`, `1270`, `duben1764`, `8703`, `4703/4704`, `testi1630/wessel1771/machiavelli1510`, `MNL OL G 15` archive-only, `PARES #749` SSL error, `Casa Comum` JS-shell viewer).
