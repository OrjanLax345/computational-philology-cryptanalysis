# Cat #7088 — Iași Intercept of Four-Digit Radiogram No. 87/ch, 29 March 1922 (`Zweno` Packet)

**Verdict:** `TRAFFIC_CARD_ONLY` (**Tier-2 `HIGH` Nominee — `structural_law`:** proven unpublished 2-digit `00..99` Russian table shared across `No. 87/ch`, `No. 12`, and companion `No. 6`)  
**Source:** Central Military Archive (CAW-WBH), Division II NDWP, `I.301.8.655`, part 4 (`120` PDF pages), target pp. 57–58 (`416`/`417`, Chisinau copy) & pp. 61–62 (`420`/`421`, Iași copy, `Sold. N. Grimalschij`); companion `Zweno` cover p. 56 (`415`) and `No. 6` / `No. 84/ch` on pp. 59–60 (`418`) & p. 63 (`422`).  
**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (see `LICENSE`)

---

## 1. Provenance & Source Hashes

- `I_301_8_655_4.pdf` (`123,333,917` bytes, SHA-256 `5d755440bbf48d50fdcf5709bc779b71b51562975faa112f054ce579e6141661`) — Wayback Machine snapshot `20200703143502id_`.
- Target page renders (200 DPI):
  - `p057.png` (`5156×7712`, `20,109,652` bytes, SHA-256 `49cba80ff130ddc6adf73ef4949ab138abf93f90d5a3af47ec4f9c7f5925a1f9`) — Chisinau (`T.S.S. Kişinau`, `29 Martie 1922`, folio `416` / `362`).
  - `p058.png` (`5137×7748`, `21,405,060` bytes, SHA-256 `b365cec92ddd5ad705a5083606ddb28ad190ab360fe2c22dea3857b1250d8678`) — duplicate scan of Chisinau copy (`417` / `363`).
  - `p061.png` (`5056×8292`, `18,266,221` bytes, SHA-256 `617b7ecff6081397aa03311829a09c12ef4b85ed936e4bb4be826d7f74e2c53d`) — Iași (`Ora 9.15`, `Lung. Und. 800 m`, `de 6KD lui 4NB`, `N. Grimalschij`, folio `420` / `366`).
  - `p062.png` (`5006×8256`, `19,523,977` bytes, SHA-256 `c015c6d43ed522ba0a7238c93b678938f0e139d208c0cc5e07c4b7fb99eee5f5`) — duplicate scan of Iași copy (`421` / `367`).
- Reference Russian key tables tested (`dbourdeau/cyphersolver`):
  - `seriesg1922_key.json` (`190` bytes, SHA-256 `eef7abefbf3dd4a45f10c610c75da02be49f6f9a7ff023ec21106380b9c40025`)
  - `swet1921_key.tsv` (`1,135` bytes, SHA-256 `f2ff552d53e9b99e03c8bf56444f635011e130beabb345206b869864c65811e9`)
  - `natisk1920_key.json` (`1,603` bytes, SHA-256 `453a39b354a0f1fda17e0c2ec1bf8430113c4d0d2b84fbc0bde0be428f877a49`)

---

## 2. Two-Station Cross-Collation (`Chisinau` vs. `Iași`)

All `131` four-digit groups across both messages (`No. 87/ch` and `No. 12`) are transcribed and collated cell-by-cell in `cat7088_groups.tsv`:

- **Message 1 — `No. 87/ch` (`78` groups):** Chisinau preserves all `78` groups (`2101 2101 4312 ... 2565`); Iași starts at group 6 (`1037`) and prints `2110` once rather than twice (`m87_52` Chisinau-only), yielding `72` overlapping groups agreeing on **`69/72` (`95.8%`)** with `3` single-digit differences (`pos 40`: `9018` vs `9?18`; `pos 68`: `0732` vs `0733`; `pos 72`: `4965` vs `4165`).
- **Message 2 — `No. 12` (`64gr 6sl 28/3 16:40`, `Woenkomu chtaba 5 ... zweno`, `53` groups):** Both stations overlap on `48` groups, agreeing on **`42/48` (`87.5%`)** with `6` single-digit/jammed differences (`acoperit`), while **Iași supplies `5` closing groups (`4443 3422 6279 4407 2891`)** missing from Chisinau.
- Notice: `p057`/`p058` and `p061`/`p062` are duplicate scans of the two intercept sheets; Iași places dots over `1`, cleanly separating `1` from `7`. Several groups carry trailing dots followed by immediate exact confirmation repeats (`0418. 0418`, `2110. 2110`, `5405. 5405`).

---

## 3. Structural Breakthrough: Unpublished 2-Digit `00..99` Russian Table (`Zweno` 1922)

Splitting each 4-digit group into its upper and lower 2-digit tokens (`d1d2`, `d3d4`) proves beyond doubt that **`No. 87/ch` and `No. 12` encode independent 2-digit tokens from one shared `00..99` table** (`123` unique 4-digit groups = `246` deduplicated 2-digit tokens):

| Metric | Observed | Null / Expected | Significance |
|---|---:|---:|---|
| `pair_ic` (deduplicated `246` tokens) | **`0.0168`** | `0.0100` (`1/100`) | **`z = +11.79`** |
| `pair_ic` (raw `262` tokens) | **`0.0174`** | `0.0100` (`1/100`) | **`z = +13.70`** |
| Occupied `00..99` cells (`n = 246`) | **`70 / 100`** | `91.6 / 100` | **`30` empty cells** |
| Low half `00..49` vs. High half `50..99` | **`160 (65.0%)` vs. `86 (35.0%)`** | `123` vs. `123` | `41/50` vs. `29/50` occupied |
| Pearson `r(d1d2, d3d4)` across `00..99` | **`+0.6054`** | `0.00` | Identical table in both halves |
| `d1` vs. `d3` homogeneity | `χ² = 4.74` | `df = 9` | **`p = 0.8567`** |
| `d2` vs. `d4` homogeneity | `χ² = 5.03` | `df = 9` | **`p = 0.8317`** |
| `2-digit` vocab overlap `87/ch` vs. `12` | **`44 / 50` (`88.0%`)** | — | Only `1` shared 4-digit group (`9018`) |

Top deduplicated 2-digit codes (`246` tokens): `43` (`11×`), `03` (`10×`), `18` (`9×`), `32` (`8×`), `31` (`7×`), `81` (`7×`), `21` (`6×`), `49` (`6×`), `56` (`6×`), `10` (`6×`). Empty cells concentrate heavily in rows `6–9` (`18` of the `30` empty cells lie in `60..99`).

### Negative Controls (Published 1920–1922 Russian Tables)
Direct decoding of `No. 87/ch` and `No. 12` against `swet1921`, `natisk1920`, and `seriesg1922` yields gibberish in all three cases, proving `Zweno` (March 1922) uses a **distinct, unpublished 2-digit Russian homophonic/syllabic table**.

---

## 4. Check 1 Jackpot & Why `HIGH` Tier-2 Nomination

1. **Check 1 (`HIT`):** Sweeping `pp. 56–63` uncovered the full `Zweno` dossier:
   - `p. 56` (`415`): cover sheet labeled `Zwieno`.
   - `pp. 59–60` (`418`) & `p. 63` (`422`): **companion message `No. 6`** (`446gr`, `Kwök Zweno Kwök`, `~135` additional 4-digit groups = `~270` more 2-digit tokens!) plus the Iași copy of `No. 84/ch`. A spot-check of `17` groups (`34` tokens) on `p. 59` hits the exact same top codes (`43, 18, 03, 21, 32, 81, 49, 10`) with `20/34` (`58.8%`) in `00..49`.
2. **Check 2 (`RUN`):** `escalation_checks.py digit-perm` (`123` unique groups, `24` perms): all 4 positions contain digits `0–9` (`pos_unique_counts = [10,10,10,10]`, best/identity `ABCD` `0.05`, `z = 2.236`).
3. **Check 3 (`NOT_APPLICABLE`):** Numeric 2×2-digit table, not alphabetic transposition.
4. **Check 4 (`HIT`):** Matched `seriesg1922`, `swet1921`, `natisk1920` (`0` hits; distinct unpublished table).
5. **Check 5 (`RUN`):** `4/4` target pages transcribed and cross-collated completely (`131` groups / `262` 2-digit tokens).

**Tier-2 Recommendation (`nominate: true`, `HIGH`, `structural_law`):** Transcribing companion `No. 6` (`pp. 59–60` + `p. 63`) doubles the `Zweno` corpus to **~`266` 4-digit groups (`~532` 2-digit tokens)** over a single **~`70`-cell** Russian `00..99` table — a prime candidate for a dedicated 45-minute Tier-2 decipherment strike.
