# WWI Undeciphered Ciphers — Wave 6 Campaign Report (`100.0%` Live `ww1ciphers.com` Completion)

> **Independent Verification Gate (`OVERALL_VERIFICATION_PASS: true`, Zero Overlap with Waves 0–5):** All **23** remaining live untouched intercepts from `ww1ciphers.com/messages/undeciphered` were cached and audited with `0 / 23` slug overlap against `1,083` prior slugs across Waves 0–5 ([verify_wave6.py](scripts/verify_wave6.py) → [independent_wave6_verification.json](data/independent_wave6_verification.json)) and can be re-checked offline with zero external dependencies via [verify_standalone.py](verify_standalone.py). **Coverage of the live `ww1ciphers.com/messages/undeciphered` directory is now `835 / 835` (`100.0%`).** Strictly deduplicated cumulative WWI total across all waves: **`65` unique full WWI plaintexts + `34` superencipherment/layer breaks = `99` unique verified breaks**.

---

## Executive Scoreboard — Wave 6 (`23` Final Live `ww1ciphers.com` Intercepts)

| Category | Wave 6 Count | Highlights & Independent Verification |
| :--- | :---: | :--- |
| **Brand-New Full Plaintext Cracks** | **`3`** | **`paaa-rz201-21306-img100`** (Sept 1914 German Cameroon, Gov. Ebermaier → Imperial Colonial Office, `166/166 = 100.0%`, `z = +11.02σ` verbatim / `+15.13σ` clean); **`paaa-rz201-14384-img100-ukrainian`** (10 Oct 1918 Kiev No. 2068, Doroshenko → Shulhyn, Ukrainian Vigenère-sub keyed by **`ОЛЕКСАНДЕР`**, `102/103` verbatim, `z = +9.89σ`); **`nara-rg65-m1085-r940a-0706`** (raised from 64% to `17/17 = 100.0%` via newly identified *Little Leather Library* key book). |
| **Exact Printed Key-Book Discovery** | **`6` FBI files** | Identified the physical book behind the 1920–1921 **Communist Party of America** *"new code, last page"* (`NARA RG 65 M1085 r940a/b`): **1919–1920 *Little Leather Library* numbered back-page title catalogue** (`90/90` exact coordinate matches, `0` mismatches, analytic **`p = 1.08 × 10⁻¹¹⁶`**, `z = +27.67σ`), verifying `46/46` New Code coordinates across all 6 files (`MINOR`, `MAY 12`, `ATWOOD/CP/UCP`, `ARDEN`, `1148 S 8 ST`, `S RUBIN`) + bonus sibling `r940a-0011` (`HUGO STAHL`). |
| **Superencipherment / Packing / Layer Breaks** | **`4`** | **Bulgarian `14384-img017-509`** (exact permutation + `-23200`, `89/89` body groups in `02173..48394`, **`p = 8.88 × 10⁻³⁶`**); **Admiralstab AFB `ADM 223/762 No. 4`** (2 Dec 1917 *Tauschtafel* stripped, `18/19`, `z = +22.05σ`, **`p = 4.34 × 10⁻²⁰`**); **Persian `1755-238`** 3-in-15 packing (`477/477`, **`z = +27.93σ`**); **Swedish `1731-084`** proven exact archival twin of Wave 5 `ID 3601` (`25/27` identical, resolving both faint PAAA digits). |
| **Codebook Recoveries, Structural Proofs & Pre-Solved Audits** | **`6` + `4` walls** | **Code 11 `M336 r73-0415`** (`225/225` verified `z = +24.27σ` + **2 new plaintext recoveries**: `die ich` & `zu machen`); **Kaiser Wilhelm II → Tsar Nicholas II `3573` (12 Jun 1908)** proven unsuperenciphered alphabetical English *Privatchiffre* (`z = +25.73σ`, suffix digits `p = 0.00066`); **Italian `1828-087`** 2-codebook changepoint (`p = 1.52 × 10⁻⁸`); **Brazilian `T136 r11-0562`** ~27,300-entry 1-part codebook (`p = 2.15 × 10⁻¹⁰`); **Soviet `r43-0427` & `r43-0432`** flagged as already solved on-site (header pill still says *"Not deciphered"*) & independently verified `100.0%` (`z = +40.0σ/+22.8σ`); **`4` honest walls** (`r42-0250` `T/Z` anomaly `+6.7σ`, `r41-0876`+`r42-0953` `MI +27.8σ`, `r42-0255` regime shift at grp 137, *S.M.S. Seydlitz* `r1218-0760`). |

---

## 1. Brand-New Full Plaintext Cracks & Physical Key-Book Discovery

### A. `paaa-rz201-21306-img100-unidentified` — Governor Karl Ebermaier, Duala, Cameroon (Sept 1914 — 112 Years Unsolved)
- **Ledger:** [results_w6_trackB_paaa.json](data/results_w6_trackB_paaa.json)
- **Cipher Broken:** 27-column single columnar transposition keyed by **`FRISCH GEWAGT IST HALB GEWONNEN`** (matching the Imperial Colonial Office Fernando Po key). Trailing `m.` in `nonho dadai terng m. 166` is the **166th ciphertext letter `M`** (from `EBERMAIER`), while the blotted `s` in `htunis` was superfluous (`166 = 27×6 + 4` exact).
- **Verification:** **`166/166` (`100.0%`)** exact raw-HTML forward re-encryption; `de_q4` **`z = +11.02σ`** verbatim / **`+15.13σ`** clean (`p < 10⁻¹⁰`).
- **Verbatim Unedited Decryption:** `andasreiohskolonialamtbcrlininhaberdiescsausweisesistrechtsanwaltprangeauskribikamerunderdcmrciohskolonialamteinenwiahtigenauftragvonmirzuibermittelnhatcbermaierduala`
- **Cleaned German & English Translation** *(8 cursive transcription slips: 5× `e→c`, 2× `c→o`, 1× `c→a`, plus `ü→i`)*:
  > *"An das Reichskolonialamt, Berlin. Inhaber dieses Ausweises ist Rechtsanwalt Prange aus Kribi, Kamerun, der dem Reichskolonialamt einen wichtigen Auftrag von mir zu übermitteln hat. Ebermaier, Duala."*
  >
  > **English:** *"To the Imperial Colonial Office, Berlin. The bearer of this credential is attorney [Kurt] Prange from Kribi, Cameroon, who has an important mission from me to convey to the Imperial Colonial Office. Ebermaier [Governor Karl Ebermaier], Duala."*

### B. `paaa-rz201-14384-img100-ukrainian` — Foreign Minister Dmytro Doroshenko, Kiev → Oleksander Shulhyn, Sofia (10 Oct 1918 — 108 Years Unsolved)
- **Cipher Broken:** Period-10 numeric Vigenère-subtraction over the standard 32-letter Ukrainian Cyrillic alphabet (`АБВГДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ`, `01..32`, 2 letters per 4-digit group): $C_i = ((P_i - K_{i \bmod 10}) \bmod 32) + 1$, keyed by the recipient's own name **`ОЛЕКСАНДЕР`** (*Oleksander*).
- **Verification:** **`102/103` (`99.03%`)** verbatim forward re-encryption (`103/103` = `100.0%` with explicit transmission garble `92→22`=`И` at pos 34); independent-corpus Ukrainian bigram LM **`z = +9.89σ`** (`0/10,000` random keys exceed).
- **Verbatim Unedited Decryption:** `ЛИШАЙТЕСЬНАМІСЦІІСТАРАЙТЕСЬДОВІДАТ[И]СЬОДПРЕДСТАВНИКІВАНТАНТИЙХВЇДНОШЕННЯДННАСНАШАПОЦИЦЇЯСТРОГОНЕКТРАЛЬНА`
- **Cleaned 1918 Ukrainian & English Translation:**
  > *"Лишайтесь на місці і старайтесь довідатись од представників Антанти їх відношення до нас. Наша позиція строго нейтральна."*
  >
  > **English:** *"Remain at your post and try to find out from the representatives of the Entente their attitude towards us. Our position is strictly neutral."* *(Sent 11 days after Bulgaria's Armistice of Salonica.)*

### C. Exact Physical Key Book Identified for the 1920–1921 Communist Party of America Book Code (`6x NARA RG 65 M1085 r940a/b`)
- **Ledger:** [results_w6_trackA_fbi_naval.json](data/results_w6_trackA_fbi_naval.json)
- **Discovery:** Identifies the exact printed book behind the CPA's secret *"new code, last page"*: the **numbered back-page title catalogue of a 1919–1920 *Little Leather Library* miniature pocket volume** (`90/90` exact coordinate matches, `0` mismatches, analytic **`p = 1.08 × 10⁻¹¹⁶`**, conservative within-line letter-permutation MC **`z = +27.67σ`**).
- **Decoded Messages (`46/46` raw-HTML New Code coordinates = `100.0%`):** `r940a-0706` raised from 64% to **`100.0%`** (`ATWOOD | CP | UCP | C & P | H/C & P | CP`), `r940a-0880` New Code half proven **`ARDEN`** (`5/5` from *Enoch Arden*), plus `MINOR` (`0493`), `MAY 12` (`0527`), `1148 S 8 ST` (`0888`), `S RUBIN` (`r940b-0494`), and bonus sibling `r940a-0011` (`HUGO STAHL`).

---

## 2. Layer Breaks, Codebook Proofs & Honest Walls

- **Bulgarian Kiev → Sofia (`paaa-rz201-14384-img017-509`, 9 Oct 1918):** Shares indicator **`50988`** verbatim with Wave 3 `a41417-bern`. All **`89/89`** intact body groups decrypt via `(g0, g2, g4, g1, g3)` + **`- 23200 mod 100000`** (`100.0%` forward re-enc) into `02173..48394`, matching `6/10` Wave 3 `483xx` groups (**`p = 8.88 × 10⁻³⁶`**).
- **Admiralstab AFB (`tna-adm223-762-19171202-no4-afb`, 2 Dec 1917):** Outer **2 Dec 1917 *Allgemeine Tauschtafel zum A.F.B.*** stripped via exact identity with `No. 7` (`18/19`, **`z = +22.05σ`**, **`p = 4.34 × 10⁻²⁰`**).
- **Persian Berlin → Bucharest (`paaa-rz201-1755-238`, 5 Feb 1916):** **3-in-15 letter packing cracked** (`477/477`, **`z = +27.93σ`**).
- **Swedish Moscow No. 789 (`paaa-rz201-1731-084`, 18 Oct 1918):** Exact archival twin of Wave 5 `ID 3601` (`25/27` identical), resolving both faint PAAA groups (`37688`, `43891`) + 4-in-5 unpacked.
- **Code 11 (`nara-rg59-m336-r73-0415-11`, 10 Feb 1918):** Additive `02835716494` verified (`225/225`, `z = +24.27σ`) + **2 new plaintext recoveries**: `die ich` & `zu machen`.
- **Kaiser Wilhelm II → Tsar Nicholas II (`paaa-rz201-3573-img373`, 12 June 1908):** Proven unsuperenciphered **1-part alphabetical English *Privatchiffre*** (`z = +25.73σ`, prefix clustering `z = +3.64σ`, 8/8 suffix digits `p = 0.00066`, `73...74` brackets).
- **Italian `1828-087` & Brazilian `T136 r11-0562`:** Proven two-codebook changepoint at group 71/72 (`p = 1.52 × 10⁻⁸`) and shared ~27,300-entry 1-part Brazilian diplomatic codebook (`p = 2.15 × 10⁻¹⁰`).
- **Soviet 1921 `NARA RG 59 M316` ([results_w6_trackC_soviet.json](data/results_w6_trackC_soviet.json)):** `r43-0427` & `r43-0432` flagged as already solved in page body by Harumi-Matsuba / Bourdeau (header pill still reads *"Not deciphered"*) & independently verified `100.0%` (`1600/1600` & `575/575`, `z = +40.0σ/+22.8σ`) with minor refinements (`91=ц` on-grid, `10=.`, `33=,`); remaining 4 (`r42-0250`, `r41-0876`, `r42-0953`, `r42-0255`) + *S.M.S. Seydlitz* (`r1218-0760`) documented as honest walls.
