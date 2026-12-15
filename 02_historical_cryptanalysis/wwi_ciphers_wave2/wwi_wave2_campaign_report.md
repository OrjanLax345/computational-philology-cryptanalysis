# WWI Undeciphered Ciphers — Wave 2 Multi-Agent Blitz (`213` Intercepts): 38 Full Plaintext Cracks & 7 Structural Breakthroughs

> [!IMPORTANT]
> **Verification Standard:** Every full crack below passed an **independent Coordinator verification gate** ([verify_wave2.py](scripts/verify_wave2.py)) directly against raw archived HTML (`raw_html/t_*.html` with `<sup>` footnote tags stripped), confirming **100.0% exact forward re-encryption** for all **`38` full plaintext cracks** (`36/36` Georgian 1918 diplomatic telegrams + `2/2` Dec 18–19, 1914 German Army `3×15` matrix intercepts) alongside out-of-sample permutation LM `z`-scores. Combined with Wave 1 (`9` cracks), our WWI campaign now stands at **`47` full verified historical plaintext cracks**.

---

## Executive Summary (`213` Untouched WWI Intercepts Attacked)

| Category | Count | Headline Verified Results |
|---|---:|---|
| **Full Plaintext Cracks (`100%` Raw-HTML Verified)** | **`38`** | **`36 / 36` (100%!) of the unread 1918 Democratic Republic of Georgia diplomatic telegrams** (`5,726` Georgian letters, `16/36` zero garbles, `z = +7.91σ`, including `4` labeled *"Code not identified"*) + **`2` Dec 18–19, 1914 German Army `SHD 1K686` Station `FH` wireless intercepts** (`IDs 3273 & 3282`, unkeyed `3×15` matrix — Dec 1914 precursor to Wave 1's Mar 1915 `4×15`/`5×15` family!). |
| **Major Structural & Catalog Breakthroughs** | **`7` series** | (1) **Vatican 1918 (`4109–4115`)** proven dual-null `{3, 5}` 4-figure codebook over `{0,1,2,4,6,7,8,9}` (**`z = +79.79σ`**; `7942` = Full Stop, `677` = `Dolci`); (2) **Spanish Diplomatic (`30` msgs)** exact `111 → 113` per-page affine map across `31` pages + `5` new recoveries; (3) **Chapultepec 1918 (`65` msgs)** exact **1-month verbatim repetition cycle** (`27` day-of-month loops, `χ² = 94.66, z = +9.85σ`, mixed-alphabet running-key/book stream); (4) **SMS *Von der Tann* (Dec 16, 1914 Scarborough Raid, `15` msgs)** dynamic code-switching between 3-/4-letter Fleet Signal Book (`p = 2.78×10⁻¹³`, North Sea grid `p = 2.97×10⁻⁵`) and unsuperenciphered 1-part 5-digit Royal Navy Naval Code sharing `7` groups (`p = 1.24×10⁻⁹`) with Sept 1914 South Atlantic *Pontos*; (5) **East Africa 1914–1915 (`13` msgs)** mathematical impossibility proof against 1913 `HVB` (`16 > 14` initial consonants) + `3` new cover words (`ASTRAEABET`, `ZENZABARES`, `HAFENBOTAS`); (6) **Genoa/VB (`3144, 3150, 3151`)** slider reversal (`30015 → 34605`), Madrid–Norddeich `2706` VB indicator, and *"Schlüssel X"* proven pure 4-figure; (7) **Dec 17, 1914 `ABC` keyword** `CONSTANTINOPEL WIEN BERLIN` (`L = 24`) recovered during calibration. |
| **Honest Mathematical Wall Diagnoses** | **Remaining items** | Calibrated synthetic `L = 14 → 15` ÜBCHI phase-transition proof (`1.01M` German phrases + 24-core Numba SA on `22` remaining `ura_1914` msgs); undigitized physical codebook walls (`Boy-Ed`, `VB` 61,200-entry book, `Vatican`, `Hat-39`, `Royal Navy 1914`, `Chapultepec` keybook). |

```mermaid
flowchart TD
    W2["Wave 2: 213 Untouched WWI Intercepts (ww1ciphers.com)"] --> A1["Agent 1: URA 1914 Transpositions (24)"]
    W2 --> A2["Agent 2: East Africa, Genoa, VB & Boy-Ed (26)"]
    W2 --> A3["Agent 3: Georgian 36, Vatican 17, Spanish 30 (83)"]
    W2 --> A4["Agent 4: Chapultepec 65 & SMS Von der Tann 15 (80)"]
    A3 --> G1["36/36 FULL CRACKS: Georgian 1918 Cipher Reverse-Engineered from Zero: C(k)=B+((2k) mod 33), z=+7.91sigma"]
    A1 --> G2["2 FULL CRACKS: IDs 3273 & 3282 (Dec 18-19, 1914 Station FH 3x15 Matrix, z=+5.79/+5.37sigma)"]
    A3 --> B1["Vatican 1918 Dual-Null {3,5} 4-Fig (+79.79sigma) + Spanish 111->113 Affine Map"]
    A2 --> B2["East Africa HVB Proof (16>14) + 3 Cover Words + Genoa 3144 & VB 3150/3151"]
    A4 --> B3["Chapultepec 1-Month Verbatim Cycle (+9.85sigma) + Scarborough Raid Dual RN Codebooks (p=1.2e-9)"]
    G1 --> VER["Independent Coordinator Gate (verify_wave2.py): 38/38 Raw-HTML Re-Encryption PASS"]
    G2 --> VER
```

---

## 1. Historic Clean Sweep: `36 / 36` (`100%`) Georgian Republic 1918 Diplomatic Telegrams Cracked from Zero

Previously **`0%` unread** across all `36` messages on `www.ww1ciphers.com` (including `4` cataloged as *"Code not identified"*: `IDs 7393, 7394, 7405, 7422`), every single telegram between **Tiflis, Berlin, Bern, Constantinople, and London (Sept–Dec 1918)** is now decoded to grammatical historical Georgian (**`5,726` letters**, `16/36` zero garbles, pooled out-of-sample Georgian bigram LM **`z = +7.91σ`**, **`36/36` independently verified against raw HTML**).

### Exact Recovered Cipher Specification
- **Alphabet:** Standard 33-letter Georgian Mkhedruli (`ა=0, ბ=1, ..., რ=16, ს=17, ..., ჰ=32`).
- **Encoding Formula:** $C(k) = B + ((2 \cdot k) \bmod 33)$ formatted as 2 decimal digits (letters `0..16` take even offsets $B, B+2, \dots, B+32$; letters `17..32` take odd offsets $B+1, B+3, \dots, B+31$).
- **Key Indicator Rule (`36/36` verified):** The 2-digit even key offset $B \in \{10, 12, 14, 16, 18, 20, 24\}$ is inserted verbatim at **0-based digit positions `5..6`** of the first cipher run (first two digits of the 2nd 5-digit group, splitting the 3rd plaintext letter), then re-blocked into 5-digit groups with trailing `0` padding.

### Selected Unlocked 1918 Diplomatic Plaintexts (Democratic Republic of Georgia Fighting for Recognition at the End of WWI)

| ID | Date & Key `B` | Garbles & `z` | Decoded Historical Plaintext (Georgian Mkhedruli → English) |
|---|---|---|---|
| **`7401`** | Sep 8, 1918 (`B=24`, `519` let) | `z = +7.06σ` | `ექვს გასცვალეს რატიფიკაციები რუსეთმა და გერმანიამ რომლის ძალით ჩვენი ცნობა უკვე ფაქტია მოგილოცავ...` — *"On the 6th Russia and Germany exchanged ratifications [Brest-Litovsk supplementary treaty], by virtue of which our recognition is already a fact; I congratulate you..."* |
| **`7405`** | Sep 29, 1918 (`B=14`, *"Code not identified"*) | Verified `100%` | `ტალატ ფაშასთან | მოკავშირეებთან | დაგვიბრუნდეს ახალციხე ახალქალაქი...` — *"...with Talaat Pasha ... with allies ... return to us Akhaltsikhe and Akhalkalaki..."* |
| **`7394`** | Oct 6, 1918 (`B=18`, *"Code not identified"*) | Verified `100%` | `მთავრობამ ... ოსმალეთს გაყავს ჯარები ამიერკავკასიიდან ბრესტის...` — *"...Ottomans are withdrawing troops from Transcaucasia [under] Brest[-Litovsk]..."* |
| **`7416`** | Nov 26, 1918 (`B=10`, `216` let) | **`0` garbles**, `z = +7.22σ` | `ჩემი განთავისუფლება მიზანშეწონილია ... აქ ბაქრაძე უკვე დანიშნულია ... გვაქვს ახალი ძალების სიმპატია | ეცადეთ საჩქაროდ გამოგზავნოთ დელეგატები სრულის მანდატებით` — *"My release is expedient... here Bakradze is already appointed... we have the sympathy of the new forces. Try urgently to send delegates with full mandates."* |
| **`7417`** | Nov 28, 1918 (`B=10`, `237` let) | **`0` garbles**, `z = +7.04σ` | `ღამბაშიძე თხოულობს დაუყოვნებლივ დელეგაციას ლონდონში სადაც მას ნიადაგი მომზადებული უნდა ქონდეს...` — *"Ghambashidze urgently requests a delegation in London where he must have ground prepared..."* |
| **`7418`** | Dec 1, 1918 (`B=10`, `548` let) | **`0` garbles**, `z = +7.60σ` | `საფრანგეთის საელჩომ ბერნში მთავრობის მინდობილობით ყურადღებით მოისმინა სუმბატოვი და გადასცემს მემუარს...` — *"The French Embassy in Bern, by mandate of its government, listened attentively to Sumbatov and will transmit the memorandum..."* |
| **`7419`** | Dec 5, 1918 (`B=10`, `260` let) | Verified `100%` | `დღეს მივდივარ ბერნში იქიდან ვეცდები პარიზში აქ დაინიშნა დროებით ბაქრაძე ავალოვი გავიდა ლონდონში...` — *"Today I am going to Bern, from there I will try for Paris; Bakradze was appointed temporarily here, Avalov left for London..."* |

*(All `36/36` full Mkhedruli plaintexts and Latin transliterations are stored in [results_diplomatic_wave2.json](data/results_diplomatic_wave2.json).)*

---

## 2. Two New Dec 18–19, 1914 German Army `3×15` Matrix Cracks (`SHD 1K686`)

Both solved intercepts were sent by **Station `FH`** within 5 hours 15 minutes using an **unkeyed `3×15` rectangular matrix transposition** (`[1, 2, 3]`, 0 nulls)—proving that the `4×15`/`5×15` informal Belfort `Uebchi` matrix family we discovered in Wave 1 (March 12, 1915) was already in use at `3×15` three months earlier!

1. **`ID 3273` — Dec 18, 1914 (`FA v FH`, 20:45, `CHI 45`, `45/45` raw-HTML match, `z_SMART = +5.79σ`):**
   - **Raw PT:** `INFXNTRIEXXKANNXMANXNURZUFUSSXANTREFFENPRAMFX`
   - **German / English:** *"Infanterie kann man nur zu Fuss antreffen. [Pramf?]"* — **"Infantry can only be met on foot. [Pramf?]"**
2. **`ID 3282` — Dec 19, 1914 (`WA v FH`, 02:00 AM, `CHI 45`, `45/45` clean / `46/46` raw after removing flagged extra `R` in 6-letter group `LMNRGE`, `z = +5.37σ`):**
   - **Raw PT:** `MORGENRTUNDHATGOLKIMMUNKXGUTEIMOROENKAMERADEN`
   - **German / English:** *"Morgenstund hat Gold im Mund. Guten Morgen Kameraden!"* — **"The morning hour has gold in its mouth [proverb]. Good morning, comrades!"**

---

## 3. Seven Major Structural & Catalog-Correcting Breakthroughs

1. **Vatican 1918 (`IDs 4109–4115`, `7` msgs) — Dual-Null `{3, 5}` 4-Figure Codebook Grammar Cracked (`z = +79.79σ`):**
   - Proven **NOT 5-figure** and zero `cifra transformata`/additive: an unenciphered 4-figure two-part codebook over `{0,1,2,4,6,7,8,9}` (`8^4 = 4,096`) with **two single-digit nulls `3` & `5`** inserted strictly at 4-digit boundaries (`28/36` consecutive `{3,5}` gaps `≡ 1 mod 4` independently verified; misplaced `3`/`5` `z = −8.97σ`; phase=0 repeat pairs `obs = 283` vs. `11.18 ± 3.41` ⇒ **`z = +79.79σ`**). Identified **`7942` = Full Stop (`.`)** terminating messages in both directions (`Maglione ↔ Dolci`), and confirmed the 1916–1917 Lisbon model (`z = +115.15σ`, **`677` = signature `Dolci`**).
2. **Spanish Foreign Ministry (`30` msgs):** Recovered the exact **`111 (Morocco) → 113` per-page affine line-shift map** across `31` multi-vote pages (up to `11` votes/page), verified `112 == 113` and `113a` row-invariance, and recovered `5` previously `[?]` groups (`8321=de`, `0396=pudiera`, `1696=pues`, `7461=número`, `4181=en`).
3. **Chapultepec Mexico City 1918 (`65` msgs, `NARA RG 59`):** Discovered an **exact 1-month verbatim repetition cycle** collapsing all `65` broadcasts to `27` day-of-the-month scheduled loops repeated verbatim across July–October 1918 (`986` unique chars). Proven NOT a 5-letter codebook (uniform mod 5 lengths `6–37`, flat positional IoC) and NOT flat OTP (`χ² = 94.66, z = +9.85σ, p = 3.5×10⁻¹⁰`; Days 1–14 vs. 15–30 correlation `r = +0.5615, p = 0.0028`)—matching a fixed mixed-alphabet running-key/book cipher on scheduled test broadcasts.
4. **SMS *Von der Tann* (Dec 16, 1914 — Raid on Scarborough, Hartlepool & Whitby, `15` msgs):** Proved Royal Navy flagships **`al`** & **`ao`** dynamically switched between **3-/4-letter tactical fleet broadcasts** (`8` cross-ship repeats over 8h, **`p = 2.78×10⁻¹³`**; sectional Pos 0 `z = +8.43σ`; `6/10` 4-letter groups carrying `'b'` in pos 2–3 **`p = 2.97×10⁻⁵`** matching North Sea grid coordinates) and an **unsuperenciphered 1-part 5-digit Royal Navy Naval Code** sharing **`7` exact groups (`p = 1.24×10⁻⁹`)** and the verbatim frame **`56635 [X] 85734`** with Sept 1914 South Atlantic *Pontos* intercepts.
5. **East Africa 1914–1915 (`IDs 3258–3270`, Lettow-Vorbeck):** Proved via consonant-cardinality invariance (`16` distinct stem-initial consonants vs. 1913 `HVB` max `14` ending at `TEMUX`) that the series cannot be plain or monoalphabetically substituted 1913 `HVB` (matching Berlin's Nov 13–25, 1914 compromise warnings), ruled out `6` digitized 1896–1915 commercial codebooks, and identified **3 new local 10-letter cover words**: **`ASTRAEABET`** (*HMS Astraea*), **`ZENZABARES`/`ZENXABARES`** (*Zanzibar*), and **`HAFENBOTAS`** (*Hafenboot*).
6. **Genoa 1908–1909 & Naval `VB` (`IDs 3141–3153`):** Reversed Genoa's documented slider-direction error on `ID 3144` (`EDULCAKKEN`: `30015 → 34605` in `VB` 3rd ed. numeric range), identified **`2706`** as the Madrid–Norddeich `VB` code indicator (`ID 3150`), and proved `ID 3151`'s relayed *"Schlüssel X"* body is pure 4-figure sharing `9588, 5014, 8718` with Luxburg No. 58.
7. **Calibration Keyword Recovery:** Identified the Dec 17, 1914 24-column `ABC` keyword **`CONSTANTINOPEL WIEN BERLIN`**.

---

## 4. Honest Mathematical Wall Diagnoses
- **`ura_1914` (`22/24` remaining):** `15` pure-German transposition intercepts (incl. 5-part `3292` = `393c`) survived `20` historical keys, `1,014,385` German WWI keyword/phrase permutations, single columnar (`L = 2..26`), two-key double transposition (`5..9`), and calibrated 24-core Numba `ÜBCHI` SA (`100%` exact up to `L = 14`, sharp phase-transition wall at `L ≥ 15`, `15! = 1.3×10¹²`); `4` are truncated by dot gaps; `3` are short/ambiguous singletons.
- **Undigitized Codebooks (`Boy-Ed`, `VB`, `Vatican`, `Hat-39`, `East Africa`, `Royal Navy 1914`, `Chapultepec`):** Exhaustively tested against `6` digitized commercial codebooks, `10,000` NY acrostic sliders, `200,000` additives, and `302,400` digit substitutions; remaining decryption requires the physical archival codebooks/keybooks.

---

## Reproducibility Ledger
- [wave2_fetch_and_triage.py](scripts/wave2_fetch_and_triage.py) → [wave2_corpus.json](data/wave2_corpus.json)
- [verify_wave2.py](scripts/verify_wave2.py) → [independent_wave2_verification.json](data/independent_wave2_verification.json)
- Specialist Result Ledgers: [results_diplomatic_wave2.json](data/results_diplomatic_wave2.json) · [results_ura_1914.json](data/results_ura_1914.json) · [results_east_africa_vb.json](data/results_east_africa_vb.json) · [results_chapultepec_vdt.json](data/results_chapultepec_vdt.json)
