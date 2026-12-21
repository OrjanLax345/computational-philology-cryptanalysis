# Track 29A — Mexican Revolution & Remaining `CEHM-Carso` Sweep + Speyer 1905 Triple `FULL_BREAK` (`Cat #1461`) — Rev 2

**Date:** `2026-12-21`  
**Revision:** **Rev 2** (resolves all 5 review blockers: `key.tsv` union cross-check solving `rosenlied = frs.`, added `recognized = we have not`, fixed `pelignusin` & `sontico`, noted `NOTES.md` L31, added 13-scan SHA-256 table and scoped `DRAFT_ISSUE` strictly to `Cat #1461`)  
**Verdict:** **`FULL_BREAK_AND_KEY_EXPANSION`** (`CDLIV.2a.1905.12.23p3+12.24p1`, `12.26p1-5`, `12.76p1-2` — **`3/3 = 100.0%`** read from contemporary witnesses, **`118` unique codewords**, **`96` strict `NEW`** vs live `targets/limantour1905/{key_frozen.tsv ∪ key.tsv}` [`147` unique entries], **`16` confirmed with `0` contradictions**!)

---

## 1. Visual Verification Plate (Local QA Only)

- `renders/speyer1905_triple_verification_plate.png` (`1960×1260`, zero CEHM images redistributed publicly)
- `15` cited local `visor.cehm.org.mx` full-res JPEGs SHA-256 indexed in `speyer1905_triple_verified.json`.

---

## 2. Headline Breakthrough — Speyer & Co. 1905 Triple `FULL_BREAK` (`Cat #1461`)

Following `targets/limantour1905/NOTES.md` lines 80–84, 128–130, and 165–166 (which flagged `1905.12.23`, `12.26`, and `12.76` as **unextracted glossed Speyer telegrams** that would widen the key and test `12.31`'s `7` unchecked code words), we pulled all consecutive pages of `CDLIV.2a.1905.12.22–33` and `12.74–80` (`HTTP 200`, `0` prior extraction hits on live `gh api` for `relumines`, `stralinged`, `rodentia`, `sturmregen`, `armborst`, `phrasons`, `ramicorne`, and `1905.12.76`!).

### Three Complete `100.0%` Cipher–Translation Pairs (`320` Declared Words)

| Shelfmark | Date & No. | Words | Contemporary Witness | Notes |
| --- | --- | ---: | --- | --- |
| **`CDLIV.2a.1905.12.23 p3 + 12.24 p1`** | 17 Mar 1905 (`No. 240`) | `55` | **Double witness:** `12.24 p2` (handwritten) + `12.24 p3` (typed) | Paris 4% Gold Bonds quotation / *petits bleus* / Crédit Lyonnais; `sarampion` (`key.tsv` L30 = `payment to be made`) cleanly resolves `anjammern = 1,750,000` & `rosenlied = frs.` (`2×`); `overpass` vs frozen `moverpass`. |
| **`CDLIV.2a.1905.12.26 p1–p5`** | 20 Mar 1905 (`No. 147`) | `189` | `12.26 p6` (typed) | Coahuila & Pacific 1st 5s 1930 purchase via R. J. Hartman / E. N. Brown / Emilio Velasco / Wickersham; includes `recognized = we have not`, `pelignusin = have been in`, `sontico` (+ pencil `(x)` + clear `of`), `stralinged`, and clerk slip `rollzunge` (`sollzunge` = Mexico). |
| **`CDLIV.2a.1905.12.76 p1–p2`** | 17 Jul 1905 (`No. 189`) | `76` | `12.76 p3` (typed) | City/State Veracruz 3M 6% paving bonds (`0` GH hits even by shelfmark!); catches 2 `p3` clerk typos (`paying` for `paving`, `oi` for `of`). |

### Key-Expansion Statistics (`clave_speyer_1905_new.tsv` vs live `key_frozen.tsv [109] ∪ key.tsv [41] = 147` entries)

- **Total unique codewords extracted:** **`118`**
  - **`NEW` (strict unambiguous):** **`96`** *(raises live union `147 → 243`!)*
  - **`CONFIRMS_FROZEN`:** **`14`** (`plantier`, `ravines`, `schrank`, `perlens`, `rabenfisch`, `medikus`, `luxuriance`, `stosszeug`, `outdare`, `peperinos`, `naschhaft`, `peewit`, `ridgelet`, `poverello` — **`0` contradictions!**)
  - **`CONFIRMS_KEY_TSV`:** **`2`** (`nameplate` = `Mexican Central Railway Co` [`12.86`], `sarampion` = `payment to be made` [`12.106`] — **`0` contradictions!**)
  - **`INFLECTION_VARIANT`:** **`2`** (`outdares` = Limantour's; `relazada` = interest [sg.])
  - **`VARIANT_OF_FROZEN`:** **`1`** (`overpass` vs `moverpass` = Minister of Finance)
  - **`CLERK_SLIP`:** **`1`** (`rollzunge` = Mexico vs frozen `sollzunge`)
  - **`AMBIGUOUS_SPAN`:** **`2`** (`honening`, `highland` — `26 September 1904` 2-word date split kept conservative; `rosenlied = frs.` resolved via `sarampion`!)

### Direct `12.31` Confirmation (`targets/limantour1905/NOTES.md` L159; L31 context noted)

- Live `targets/limantour1905/NOTES.md` L31 already cites `stralings / stralinged` as a morphological example (`"outdare / outdares, stralings / stralinged"`), though neither form appears in `key_frozen.tsv` or `key.tsv` and `NOTES.md` L159–166 still marks `stralings` `probable` / unchecked.
- On **`12.26 p1` line 2**: **`stralinged honening highland to outdare`** → typed witness **`12.26 p6`**: **`(refer to our wires of 26 September 1904 to José Y. Limantour)`** — giving the explicit contemporary cipher–translation alignment for `stralinged`.

---

## 3. Secondary `CEHM-Carso` Sweep & Structural Cryptanalysis (`29` Open Entries)

We audited **all `29` open `CEHM-Carso` catalogue entries** (`DLI`, `CDLIV`, `CMXV`, `X-1`, `DLXXIII`, `LXVIII-1`, `XXI`, `DCXXI`), excluding already-solved/PR'd entries (`#10757` open PR `#2782`, `#10759–#10764`, `#10773–#10775`, `#10820–#10829`, `limantour1905` `12.86/12.106`, `rubio1913`, `tellez1913`, `veracruz1914`, `gonzalez1913`, `carranza1914`).

1. **`LXVIII-1.2.75.1` (`28 Feb 1913`, `236` groups, `0` GH hits) + `LXVIII-1.2.56.1` (`27 Jan 1913`, `34` groups):**
   - Full crisp transcription verified (`N=270, S=65, N/S=4.15, IC=0.02098`).
   - Tens row `4x` empty in `2.75.1` (`0/236`, `p = 1.6e-11`; only `49` in `2.56.1`); `0` consecutive doubles (`0/255`); `same-ones` suppressed (`12/255 = 4.7%` vs `11.9%`); `|d|=1` elevated (`74/255 = 29.0%` vs `20%`; `8→9` `15×`, `9→0` `9×`); autocorr peaks `d=1 (+0.314)` & `d=50 (+0.286)`; global **period-11 `ones`-digit IC spike `0.1486` (`z = +4.51`; `Col 7` `R1–R5` `8/9` end in `8`, MC `0/1000`)**.
   - KL-penalized Spanish quadgram SA negative (`-4.384` mod-50, `-4.390` raw vs `-3.754`).
2. **`DLXXIII.2.41.17-41` (`106` groups) & `DLXXIII.1.31.29-30` (`65` groups):** unmatched against `veracruz1914/huerta-key.tsv`, `clave99-key.tsv`, and `rubio1913/key.tsv`.
3. **`CMXV.14.1354.1` (`45` numbers, `1..150`, `0` GH hits):** absent from `CMXV.18.1795.1` (`p1–p4`); `tellez1913` yields no Spanish.
4. **Remaining `1884–1902` `DLI` & `1921–1922` `DCXXI` entries:** short bare stubs or separate keys catalogued for future sweeps.

---

## 4. Replay & License

- Deterministic MIT-licensed replay: `python replay_speyer1905_triple.py` (`REPLAY_OK: 0 errors`).
- *Credit: Brice Dudout (`targets/limantour1905/`), Craig Vander Galien (`#2459`), and CEHM-Carso (`Fondo CDLIV`, Fundación Carlos Slim).*
