# Hunt 17A — The Moustier Altar Inscriptions (c. 1840s, Belgium) + `Cat 3896` Gate 1 Closure

**Sortie:** 17 / Hunt 17A (Desk 2 — Hut 6 Cryptanalysis & Quantitative Verification)  
**Verdict:** `TRAFFIC_CARD_ONLY` (**0 breaks** across 24-core WSL2 C++17 multi-language `FR/LA/DE/EN` battery; **2 new forensic/paleographic discoveries**: visual glyph audit of St. Martin R2 reducing `S: 27 → 26` and creating a `3`-gram repeat `RΛL`, plus a `6 / 10,000` within-line `lag-1 = 0` anti-repeat anomaly paired with non-uniform `χ² = 76.01, p = 6.08 × 10⁻⁷` symbol frequencies).  
**Verification Plate:** `plates/moustier_glyph_plate.png` (`1840×1020`, panels A–E).  
**Compliance:** Gate 1 verified (`0` `dbourdeau/cyphersolver` hits; officially unsolved worldwide as of 26 June 2026 on Klaus Schmeh's website). Zero outbound GitHub writes or emails. Zero forbidden path strings.

---

## 0. Prior Target Gate 1 Closure — `Cat 3896` (Petraeus Cryptograms, `SUB Hamburg, Cod. alchim. 651`, c. 1700)

`ALREADY_SOLVED_PUBLICLY` — During Gate 1 audit of Klaus Schmeh's *Cipherbrain* post, we caught **comment #12 posted 6 December 2026 by Richard Bean (University of Newcastle)**:
> *"This is effectively solved with help from Fable 5.2 Extra. Passage 3 begins 'Kirsbraune Korner …' Passage 2 under the numbers is 'Sale Nitri', and so on."*

No full key or plaintext is yet published online. Out of strict priority respect, `BUREAU-8` halted all cryptanalysis on `Cat 3896` (closure note: `../hunt17a_petraeus1700/PETRAEUS_CAT3896_CLOSED.md`) and pivoted Hunt 17A to **The Moustier Altar Inscriptions**.

---

## 1. Provenance & Prior Credit (Moustier, Belgium)

- **Location:** Two carved marble side-altar frontals shaped as the **Tablets of the Ten Commandments** (`5` lines left tablet + `5` lines right tablet = `10` lines per altar) in the **Church of St. Martin, Moustier (Frasnes-lez-Anvaing, Hainaut, Belgium)**, dated **c. 1840s**.
- **Prior Credit:** Declassified NSA *Cryptolog* (1974); **Nick Pelling** (2013 rediscovery & transcription); **George Lasry** (2022 *Ave Maria* cipher hypothesis); **Klaus Schmeh & Elonka Dunin** (*Codebreaking: A Practical Guide*, 2023; `klausschmeh.net`, 26 June 2026).

---

## 2. Paleographic Visual Audit (`plates/moustier_glyph_plate.png`)

Inspecting 2× and 4× crops of both source photographs (`moustier_mary_altar.jpg` `614×496`, `moustier_martin_altar.jpg` `614×560`):

1. **Carved Glyph Inventory (`26` distinct symbols in visual reading):**
   - Standard Latin letters `A` and `O` are **absent (`0/157`)** in the raw carved alphabet (except an ambiguous crossbar `A/Λ` on St. Martin R2).
   - Three non-standard/modified uppercase forms appear repeatedly: **`Λ` (uncrossed `A`, `10×`)**, **`Γ` (barless `F`, `10×`)**, and **`⊏` (square open-right `C/E`, `6×`)** — clearly distinct from barred `E` (`2×`, Marian L1 & R5) and rounded `C` (`3×`, e.g. adjacent `⊏ C` on Marian R2!).
   - **`I` appears `1×`** (St. Martin R4: `L U B Γ P N I D`, panel E).
2. **St. Martin R2 Correction vs. Nick Pelling (2013):**
   - Pelling transcribed **`R A [ G K T D`**. Panel D (4× zoom) shows the 3rd glyph has a bottom horizontal bar only — **`L`**, not `⊏` (`[`) — and the 2nd glyph reads **`Λ` (or faint crossbar `A`)**: **`R A/Λ L G K T D`**.
   - Treating the 2nd glyph as `Λ` and 3rd as `L` reduces the pooled symbol count **`S: 27 → 26`** (`N/S: 5.81 → 6.04×`), raises **Marian-vs-St. Martin homogeneity `χ²`** from `23.39 (p = 0.6112)` to **`20.81 (p = 0.7037)`**, and creates a **second exact 3-gram repeat `RΛL` (`2×`)** alongside `BΓP` (`2×`).
3. **Complete Visual Transcription (`^ = Λ`, `F = Γ`, `[ = ⊏`):**
   - **Marian Altar (81 glyphs, 22 unique, `IC = 0.05494`):**  
     Left: `LFEGKRVQ` / `YPZHNRLBD` / `MF^NVD[` / `N^PVJHM^` / `LFN^[BKP`  
     Right: `NCLXBPDW` / `RN[CHZRP` / `MDXR^PLN` / `HF^LDNXW` / `ENLVND^PN`
   - **St. Martin Altar (76 glyphs, 23 unique*, `IC = 0.04316`):**  
     Left: `JNLKBFPR` / `VMGHWH[` / `QLSBNFHP` / `MG[KHVR` / `^LRNFSXV`  
     Right: `PFVBLPMR` / `R^LGKTD` *(Pelling: `RA[GKTD`)* / `BNDFJVRW` / `LUBFPNID` / `C[TR^QM`

---

## 3. Two Key Statistical Signatures

| Statistic | Observed | Null / Reference | Interpretation |
|---|---|---|---|
| **Pooled `N`, `S`, `IC` (Visual)** | `157`, `26`, **`0.05104`** | Uniform `0.03846`; FR `0.0778`; LA `0.0725` | Strongly non-uniform (`χ²_unif = 76.01, df = 25, p = 6.08 × 10⁻⁷`), yet **too flat** for simple monoalphabetic prose! |
| **Marian vs. St. Martin homogeneity** | `χ² = 20.81, df = 25` | **`p = 0.7037`** (`19` shared symbols) | Fully compatible with ONE shared system/key across both altars |
| **Within-line `lag-1` repeats** | **`0 / 137`** (`M = 0, T = 0`) | `mean_rand = 7.00` (**`6 / 10,000, p = 0.00060`**) | Strong **horizontal** anti-repeat! Only cross-line repeat is `RR` across St. Martin R1→R2 (`boustro` `lag-1 = 0`) |
| **Within-line `lag-2` repeats** | **`1 / 117`** | `mean_rand = 5.97` (**`141 / 10,000, p = 0.01410`**) | Secondary lag-2 suppression; **column-down** order shows normal `lag-1 = 5, lag-2 = 9` |
| **Sorted rank L1 distance** | FR `0.206`, LA `0.237` | Uniform `0.606` | Frequency skew resembles natural language (`10.2%, 8.3%, 7.6%, 7.6%, 6.4%, 6.4%`) more than uniform |

*Physical note:* A horizontal `0/137` `lag-1` (`p = 0.00060`) + `IC = 0.05104` + non-uniform `p = 6.08 × 10⁻⁷` is the classic signature of either (a) a polyalphabetic/homophonic/cycling system, (b) a word-initial / *Ave Maria* / abbreviated code, or (c) a **human-composed pseudo-cipher** whose creator consciously avoided double letters along each carved line.

---

## 4. 24-Core WSL2 C++17 Attack Battery Results (0 Breaks)

Both C++17 engines (`moustier_solver.cpp` and `moustier_poly.cpp`) ran across authentic **French** (`Les Misérables`, 528k chars), **Latin** (`Caesar De Bello Gallico`, 123k chars), **English** (`Bacon + More`, 422k chars), and **German** (`Werther`) quadgram models:

- **Calibration PASS:** Synthetic 157-char French monoalphabetic recovered **100% verbatim** in `<1s` (`qg = -3.7546`: `SONLUIFAITALLYREMENTPORTERETCOMMEILFAUT...`).
- **Monoalphabetic (`0..2` nulls, row / boustro / col-separate / L+R paired / Pelling / Marian / Martin / reversed):**  
  Best scores: **FR `-5.2769`**, **LA `-5.1522`**, **DE `-5.3907`**, **EN `-5.1816`** — ~`1.5` log₁₀ units/quadgram below real French (`-3.75`), pure garbage.
- **Homophonic (`max_null = 3`):** Collapsed noise (`FR -4.0467`, `LA -4.1997`, `DE -4.1588`, `EN -4.2382`, degenerate `E`/`I`/`N` flooding).
- **Vigenère & Beaufort (`p = 2..10`, `AOF` & `AEF`, pooled & Marian):** **FR `-6.2466..-6.6706`**, **LA `-5.8982..-6.1370`** — pure noise.
- **Plaintext & Ciphertext Autokey (`L = 1..8`, `1..12`):** **FR `-6.5099..-6.8927`**, **LA `-6.0656..-6.3348`** — pure noise.
- **Caesar / Atbash / Trithemius linear shifts (`a + b·i` continuous & per-line):** Zero peaks (`IC ≤ 0.0510`, `r ≤ 0.511`).
- **Liturgical running-key difference IC (`CT − Prayer mod 26`):** All 7 prayers flat random noise (`Ave Maria` `0.03822`, `Pater Noster` `0.03756`, `Salve Regina` `0.03648`, `Gloria Patri` `0.03763`, `Magnificat` `0.04143`, `Sub Tuum` `0.04081`, `Je Vous Salue` `0.04183`).

---

## 5. Verification & Next Steps

- Run `verify_hunt17a.py` (deterministic SHA-256 manifest, visual transcription counts, `10,000`-trial MC anti-repeat check, `χ²` uniformity, Petraeus closure check, plate PNG dimensions, zero forbidden paths).
- **Recommended archival lead:** Obtain high-resolution (`≥ 2,000 px`) straight-on photographs of both Moustier altars (plus parish/fabrique records from c. 1840s Moustier/Hainaut diocese) to definitively resolve St. Martin R2 (`A` vs `Λ`, `L` vs `⊏`) and inspect for faint carved marks or chronogram clues.
