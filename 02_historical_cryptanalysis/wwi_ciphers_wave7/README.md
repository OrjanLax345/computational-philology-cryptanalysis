# WWI Ciphers Wave 7 — `PAAA RZ 202/22358` (16 Newly Added Intercepts, Cyphersolver IDs `10799–10814`)

Complete cryptanalytic and archival audit of all 16 newly uploaded `PAAA RZ 202/22358` intercepts from `ww1ciphers.com`.

## Verify Offline (Zero Dependencies)
```bash
python verify_standalone.py
```

## Summary of Verified Results
- **Track A — Italian Ambassador Andrea Carlotti (`IDs 10803–10813`, 11 Petrograd → Rome wires, May–June 1917):**
  - **2 exact published parallel texts** in *I Documenti Diplomatici Italiani* (DDI), Quinta Serie, Vol. VIII:
    - `ID 10804` (`0197`, `T. 417`, 229 groups) = **DDI Vol. VIII, Doc. 90** (p. 64, Tereshchenko profile) → unlocks **61 verified entries (`0` unused)** of **Codebook 1 (`CB1`, `0..31,999`)**.
    - `ID 10813` (`0213`, `T. GAB. RR. 1366/218`, 1,055 groups) = **DDI Vol. VIII, Doc. 95** (pp. 67–69, Vandervelde French report on Russia) → solves its **3-codebook mixed architecture** (`CB4` Cabinet cover note → `CB2` French Para 1 [`33` verified entries] → indicator `2515` → `CB3` French Paras 2–9 [`37` verified entries]), identifying Radio Metz's red-underlined `22540` (`15×`) as French `de`.
  - **Mid-message codebook switch in unpublished `ID 10807` (`0205`, `T. 431`):** `pos 1..148` is `CB1` (`34/148` shared tokens incl. `Russia` 2×, `Governo`, `rubli` 3×); `pos 149..198` (`30909 ...`) has `0/50` overlap (`p = 1.67 × 10⁻⁵`) and reaches `40,118`.
  - All three codebooks (`CB1`, `CB2`, `CB3`) are proven two-part randomized; 9 unpublished Carlotti wires hit a two-part codebook wall (`8%–17%` lexical skeleton decoded).
- **Track B — Russian Petrograd → Carnarvon (`IDs 10800–10802`, Sept–Oct 1916):**
  - `ID 10800` (`0189`) & `ID 10802` (`0194`) proven to be **unsuperenciphered 4-digit Imperial Russian MFA codebook groups repacked 4-in-5 at `phase = 0` after `55555`** (`20` shared types, `39` cross-pairs = `45.8×` random, `p < 10⁻⁴⁰`), explaining the German analyst's red vertical cuts; deleting the 2-group garbled radio repeat `40946 14346` in `0194` recovers shared terminal group `1124`; internal syntax locks `*37* -> 0027..0078` (`14/15`, `p = 5.43 × 10⁻¹⁹`) and `*38* -> 01/02xx` (`5/5`, `p = 3.41 × 10⁻⁹`).
- **Track C — Ottoman / Turkish (`IDs 10799 & 10814`):**
  - `ID 10799` (`0089`, 12 Dec 1916) proven to be the **exact same 5-digit Ottoman General Staff codebook as Enver Pasha's Jul 1918 telegram `ID 4092`** (`11/33` overlapping tokens, `p = 1.68 × 10⁻¹⁸`; `19/19` split-parity law; `14/14` `{34,35,37}` suffix law; 19-month lifespan).
  - `ID 10814` (`0510`, 9 Nov 1918) proven **4-in-5 repacked at `phase = 0`** (`15` groups, back-to-back `6310 6310`, MC `p = 0.00129`).

## Data Files
- [`data/wave7_ciphertexts.json`](data/wave7_ciphertexts.json)
- [`data/results_w7_trackA_italian.json`](data/results_w7_trackA_italian.json)
- [`data/results_w7_trackB_russian.json`](data/results_w7_trackB_russian.json)
- [`data/results_w7_trackC_ottoman.json`](data/results_w7_trackC_ottoman.json)
- [`data/independent_wave7_verification.json`](data/independent_wave7_verification.json)
