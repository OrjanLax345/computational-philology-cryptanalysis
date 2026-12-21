# `limantour1905` (cat. #1461): 3 unextracted Speyer & Co. 1905 cipher–translation pairs (`96` new exact codewords + `stralinged` witness for `12.31`'s `stralings`)

**Status:** **Full break & key expansion** (`3/3 = 100.0%` read from contemporary translations in the same CEHM file: `CDLIV.2a.1905.12.23 p3 + 12.24 p1`, `12.26 p1–p5`, and `12.76 p1–p2` — **`320` declared words**, **`118` unique codewords**, **`96` strict `NEW`** against `targets/limantour1905/{key_frozen.tsv ∪ key.tsv}` [`147` unique entries], **`16` confirmed with `0` contradictions**!).  
**License:** All JSON, TSV, transcripts, and the replay script accompanying this note are released under the **MIT License**. No CEHM images are attached or redistributed.  
**Credit:** Brice Dudout (`targets/limantour1905/`), Craig Vander Galien (`#2459` for `12.31`'s translation), and Centro de Estudios de Historia de México (`CEHM-Carso`, Fundación Carlos Slim, *Fondo CDLIV*).

## Why This Matters for `targets/limantour1905/`

`targets/limantour1905/NOTES.md` (lines 80–84, 128–130, 165–166) specifically flagged `1905.12.23`, `12.26`, and `12.76` as unextracted glossed Speyer telegrams that could widen the key and empirically test the `7` unchecked code words of `12.31`.

### 1. Contemporary Witness for `12.31`'s `stralings` (`NOTES.md` L31 & L159)

- Note that live `targets/limantour1905/NOTES.md` L31 already mentions `stralings / stralinged` as a morphological example, though neither form is entered in `key_frozen.tsv` or `key.tsv` and `NOTES.md` L159–166 still leaves `stralings` marked `probable` / unchecked.
- **`CDLIV.2a.1905.12.26 p1` line 2:** `stralinged honening highland to outdare`
- **Typed translation (`12.26 p6`):** `(refer to our wires of 26 September 1904 to José Y. Limantour)`
- This gives the explicit contemporary cipher–translation alignment confirming **`stralinged` = `"refer to our wires of"`**. *(Honest caveat: `honening highland` splits `26 September 1904` across two codewords and is conservatively marked `AMBIGUOUS_SPAN` pending a second witness.)*

### 2. Three Complete Cipher–Translation Pairs (`0` Prior Codeword Extraction)

| Record | Date & No. | Words | Witness(es) | Key Notes |
| --- | --- | ---: | --- | --- |
| **`CDLIV.2a.1905.12.23 p3 + 12.24 p1`** | 17 Mar 1905 (`No. 240`) | `55` | `12.24 p2` (handwritten) + `12.24 p3` (typed) | **Double witness.** Paris 4% Gold Bonds quotation / *bleus* / Crédit Lyonnais. Live `key.tsv` L30 (`sarampion = payment to be made`) cleanly resolves `anjammern = 1,750,000` & `rosenlied = frs.` (`2×`). `overpass` appears without leading `m` vs frozen `moverpass`. |
| **`CDLIV.2a.1905.12.26 p1–p5`** | 20 Mar 1905 (`No. 147`) | `189` | `12.26 p6` (typed) | Coahuila & Pacific 1st 5s 1930 purchase via R. J. Hartman / E. N. Brown / Emilio Velasco. Contains `stralinged`, `recognized = we have not`, `pelignusin = have been in` (cf. `key.tsv` L9 `relivesin = interested in`), `sontico = surrender` (`(x)` pencil separator before clear `of`), `outdwell` (`3×`), `stallratte` (`3×`), `rodentia(s)` (`3×`), and clerk slip `rollzunge` (`sollzunge` = Mexico). |
| **`CDLIV.2a.1905.12.76 p1–p2`** | 17 Jul 1905 (`No. 189`) | `76` | `12.76 p3` (typed) | City/State Veracruz 3M 6% paving bonds (`stereotype` = Veracruz `4×`). Catches 2 clerk typos on `p3`: typed `paying` for clear `paving`, and `or (of?)` for telegraph typo `oi`. |

### 3. Breakdown Against Live `targets/limantour1905/{key_frozen.tsv ∪ key.tsv}` (`109 ∪ 41 = 147` entries)

- **`118` unique codewords extracted** (`clave_speyer_1905_new.tsv`):
  - **`96` `NEW`** (strict unambiguous; raises live union `147 → 243`!)
  - **`14` `CONFIRMS_FROZEN`** (`0` contradictions: `plantier`, `ravines`, `schrank`, `perlens`, `rabenfisch`, `medikus`, `luxuriance`, `stosszeug`, `outdare`, `peperinos`, `naschhaft`, `peewit`, `ridgelet`, `poverello`)
  - **`2` `CONFIRMS_KEY_TSV`** (`0` contradictions: `nameplate` = `Mexican Central Railway Co` [`12.86`], `sarampion` = `payment to be made` [`12.106`])
  - **`2` `INFLECTION_VARIANT`** (`outdares`, `relazada`)
  - **`1` `VARIANT_OF_FROZEN`** (`overpass` vs `moverpass`)
  - **`1` `CLERK_SLIP`** (`rollzunge` vs `sollzunge`)
  - **`2` `AMBIGUOUS_SPAN`** (`honening`, `highland` — kept open conservatively)
- **Cross-telegram internal repeats:** `stallratte = we understand` (`4×` across `12.26` & `12.76`), `peperinos/perperinos = bonds` (`3×` across `12.26` & `12.76`), `stereotype = Veracruz` (`4×`), `outdwell = Emilio Velasco` (`3×`), `outlearns = Banque Francaise...` (`2×`), `russavate = opinion` (`2×`), `rosenlied = frs.` (`2×`).

## Source Image SHA-256 Inventory (`visor.cehm.org.mx`, not redistributed)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `cdliv_1905_12_23_p3.jpg` | 1,131,239 | `ddefcb8601b3b8982cc392a78accd3fb30787ab1a1acc6741d2b5ed6d7bebb09` |
| `cdliv_1905_12_24_p1.jpg` | 1,000,481 | `e395bf0fbd97196da35cea39bfdd7d920d029349c9513d6ab37f8f6ec9f06b60` |
| `cdliv_1905_12_24_p2.jpg` | 992,288 | `eebc9aa14cf745c7e124fa26a13a8ff063c83069973891b5682a3613d2705d21` |
| `cdliv_1905_12_24_p3.jpg` | 1,134,593 | `2fecd42a98ee5fcf64e0cf292cbafa7fb3b777cfba148f6e183312d7bde94422` |
| `cdliv_1905_12_26_p1.jpg` | 1,384,107 | `c7326a626e0aa76863b8bc3489e76cce75da49ba8e9eca567a612d8dd1fe7848` |
| `cdliv_1905_12_26_p2.jpg` | 1,170,904 | `c19bbec5b78fcc81b5a4fc2aa414388fdc88712c9ad4184712a7aeae0f9d73b5` |
| `cdliv_1905_12_26_p3.jpg` | 1,166,557 | `e2cda075b478199f7c204c6ee6e70d0fa8df29061e564f6834c18985d3c1cce3` |
| `cdliv_1905_12_26_p4.jpg` | 1,179,592 | `462e7af2333b004fd27888d813bde4afd47afa999066f4badc3b103fb9809ed4` |
| `cdliv_1905_12_26_p5.jpg` | 1,048,104 | `92b4041642e0216146ac1457ff76f977e45589359b194725370700a167b6beaf` |
| `cdliv_1905_12_26_p6.jpg` | 1,456,773 | `fbbb1d169aacb6523eac3ca295815421a4f4dc24bb5389a81cb40f098bda6e43` |
| `cdliv_1905_12_76_p1.jpg` | 1,003,544 | `2d973368a76b0c1b3ed3e5d8d73942c5ffbdf4492cd2bea3738424f304143698` |
| `cdliv_1905_12_76_p2.jpg` | 894,441 | `2e850720084533182f7ef1edaf0ecc6e67a3b0bf2dee9af465f16640bbac58a1` |
| `cdliv_1905_12_76_p3.jpg` | 1,124,975 | `e85d56083046d1e838f899a585baba1732202c13873c5848afd8bfb4a30bb423` |

## Reproduction & Verification

- Standalone **MIT-licensed** replay script: `python replay_speyer1905_triple.py` → **`REPLAY_OK: 0 errors`**.
- Happy to open a PR adding `clave_speyer_1905_new.tsv` and the 3 transcriptions to `targets/limantour1905/` if useful!
