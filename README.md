# Computational Philology, Historical Cryptanalysis & Virtual Papyrology — Reproducible Research Bundle

A self-contained, audit-ready collection of six computational humanities investigations pairing primary archival sources with permutation-controlled statistics, multi-model X-ray ink fusion, and historical cryptanalysis.

> **Methodology Standard:** Every positive claim in this repository is backed by explicit null-control permutation testing (`z`-scores), automated verification JSONs, and honest documentation of negative results and self-corrections.

---

## Repository Tracks & Headline Results

| Track | Folder | Primary Sources | Key Verified Findings |
|---|---|---|---|
| **1. Nordic Runology & Skaldic Verse** | [01_nordic_runology_and_skaldic/](01_nordic_runology_and_skaldic/README.md) | RAÄ / K-samsök (Sigtuna 2025), Rök, Eggja, Skaldic Project | Cryptanalytic & philological audits of the 2025 Sigtuna runic twigs, Rök & Eggja cruxes, *Þórsdrápa*, and Egill Skallagrímsson’s *lausavísur*. |
| **2. Historical Cryptanalysis** | [02_historical_cryptanalysis/](02_historical_cryptanalysis/README.md) | `ww1ciphers.com`, DECRYPT, Riksarkivet, PAAA RZ 201, TNA ADM 223, NARA RG 21/59/242 | **WWI Waves 1–4 (`645` intercepts audited):** **`49` full plaintext cracks** (`36/36` 1918 Georgian Republic diplomatic telegrams `C(k)=B+((2k) mod 33)` `z = +7.91σ`, `10` 1914–1915 German Army wireless intercepts recovering **`EISERNES KREUZ`** + `3×15/4×15/5×15` matrices, **Gallipoli U-boat `ID 3328`** [Admiral Souchon → Liman von Sanders announcing *SM UB 14*, `8×5` table `22..61`, `z = +8.18σ`], **Western Union 1901 cracks `ID 3339` & `ID 3321`** [*U.S. v. Franz Bopp* sabotage trial Exhibit 17]) + **`13` Wave 3 superencipherment/layer cracks (`100%` re-encryption)** (**K.u.K. Austro-Hungarian diplomatic superencipherment broken across `24/26` strict derangement tables `K01–K24`**, unmasking `10` cables incl. **"Unidentified" NARA `ID 3209`** + `ID 4041` `×4` stripped + `2` Bulgarian Oct 1918 transpositions `p = 2.94×10⁻³⁹`) + **`35` catalog/forgery/structural breakthroughs** (Aug 4, 1918 bogus human forgery incl. misclassified `ID 2978` `z = +17.45σ`, Ottoman Enver Pasha `ID 4092` `z = +1,404.5σ`, `SHD 1K686` `GH–DH` French-not-German `p = 5.04×10⁻⁹`, Norwegian Moscow 1922 `92.13%` all-5-distinct `z = +23.53σ`, Christiania-Relay `AB−CD=11` `z = +16.47σ`, Vatican `+79.8σ`, Swedish `+41.6σ` & Dutch `+41.2σ`); **3 WWI Persian diplomatic cables** (`PAAA RZ 201`, `100%`); **Willem Lodewijk (1594)**, **Baner (1640)** (`86.1%`), **Rålamb (1657)**, & **Casimir (1618)**. |
| **3. Herculaneum Carbonized Papyri** | [03_herculaneum_papyri/](03_herculaneum_papyri/README.md) | Vesuvius Challenge AWS Open Data, `papyri/idp.data` (DCLP), Perseus | Complete **14-scroll / 311-segment** archive census (`VERIFY PASS`); **18/18 wrap closure on `PHerc. 9B`** uncovering `W12` `]ον ἐ[πι]νοήσεις` + single-scribe `6.01 mm` recto proof; radially ordered critical editions of **`PHerc. 172`** (*Philodemus On Vices Bk 1*, 9 wraps, `47/47` lines), **`PHerc. 139`** (*On Gods Bk 8*, `1.129 µm`, 8 wraps, `21/21` lines), **`PHercParis4`** (`30/30` lines), and **`PHerc. 1667`** (Stoic stylometry independently confirmed by June 2026 scholarship). |
| **4. Constructed & Mystical Languages** | [04_constructed_mystical_languages/](04_constructed_mystical_languages/README.md) | Steinmeyer & Sievers (1895), British Library Sloane MSS 3189 & 3191, *TFR* (1659) | **Hildegard of Bingen’s *Lingua Ignota* (1150 CE):** cracked as bilingual MHG (`+13.05σ`) + Latin (`+10.93σ`) relexification with semantic classifiers (`-buz`, `-ia`, `-ol`, `-libiz`). **John Dee & Edward Kelley’s *Enochian* (1583–1584):** proved the **48 Calls** are `97.5%` English SVO calques (`τ = +0.964, z = +17.23σ`) with chronological decay & scrambled Hebrew/Greek letter names (`14.3%` acrophonic), while ***Liber Loagaeth*** shares **`0` words** (`Jaccard = 0.0000`), hides **zero Renaissance ciphers**, and was written live as **row-by-row horizontal CV/CVC glossolalia** (`Row H2 = 3.05 < Col H2 = 3.69`; horizontal anti-repetition `z = -11.88σ`). |
| **5. Voynich Manuscript Forensics** | [05_voynich_manuscript/](05_voynich_manuscript/README.md) | Yale Beinecke MS 408 (Takahashi `H` EVA), `quires.csv`, Davis 5-Scribe Map, Medieval Latin/Italian/Spanish/English controls | **6-Axis Hypothesis Elimination (`37,900` tokens, `225` folios):** proved Voynich sits in a Paradox Intersection (`H2 = 2.01–2.15`, inverted directional asymmetry `+0.14`, model-free slot rigidity `POR = 0.710–0.752` rising to `0.726` after 13-ligature merge, `81.7%` line-boundary MI collapse `Ratio = 0.183`, para-initial `p/f` `+87.4σ`, line-final `-m` `+57.4σ` simultaneous with within-scribe Topic MI `+30.4σ` Scribe 1 / `+17.8σ` Scribe 2, stratum-controlled conjugate-bifolio continuity `+3.12σ` Herbal / `+6.84σ` Pharma, and label-prose coupling `+1.96σ`), eliminating glossolalia, Hildegard/Enochian conlangs, plain European prose, vanilla Rugg/Timm–Schinner (`9.45×` local spike; `−0.67σ` Topic MI), and vanilla Greshko Naibbe stream ciphers (`+22.2σ → +2.29σ` Topic MI collapse). |
| **6. Minoan Linear A Epigraphy** | [06_minoan_linear_a/](06_minoan_linear_a/README.md) | GORILA / Younger (`mwenge/lineara.xyz`, `1,722` inscriptions), `InsiderPhD/Linear-B-Dataset` (`30,003` running Greek tokens) | **Accounting Algebra, Morphology & 6-Family Sieve:** `9/13` exact whole/recto-verso `KU-RO` totals (catching Bronze Age scribal errors on `HT 94a`, `HT 119`, `HT 9a`) + exact `3:1` olive-to-`*308` taxation on `HT 123+124a` + algebraic/ligature proof of `J = 1/2, E = 1/4, JE = 3/4`; Linear-B-calibrated morphology proving Minoan mixes prefixing (`A- +4.24σ, I- +2.67σ, SI- +2.06σ`) & suffixing (`-ME +9.54σ, -SE +3.87σ`) with inverted `H_init < H_fin`; `39` aligned Peak Sanctuary libation tables (`H = 3.98` variable Slot 2 sanctuary vs. `0.54–1.28` sacred frame; diglossia `z = −7.21σ`); and 6-family CV sieve (Greek `#1` on Linear B positive control, dead last `#6` on Linear A; Minoan `83% AIU + 14% E + 1–3.8% O` carrying a `+9.27σ` Levantine/Semitic commercial *Wanderwörter* layer and `14` exact `≥3`-syllable substrate loans into Linear B `z = +3.73σ`). |

---

## Quick Verification

```bash
pip install -r requirements.txt
python verify_bundle.py
```

`verify_bundle.py` checks that:
1. Zero local machine paths leaked into any Markdown report.
2. Every embedded image and relative Markdown link resolves to a real file inside the repository.
3. All JSON verification ledgers across Herculaneum, Hildegard, and Enochian parse cleanly and match all published pass rates.
4. The standalone **Willem Lodewijk (1594)** cipher verification script passes cleanly.

---

## Publishing to GitHub

This directory is completely self-contained and ready to push as its own repository:

```bash
cd philology-cryptanalysis-bundle
git init
git add .
git commit -m "Initial commit: computational philology, cryptanalysis & virtual papyrology bundle"
```

## Licensing & Attribution
Code is MIT-licensed; original reports and transcriptions are CC BY 4.0. Upstream primary datasets (Vesuvius Challenge Open Data, DCLP / `papyri/idp.data`, Perseus Digital Library, Esoteric Archives / British Library Sloane MSS, DECRYPT, and RAÄ / K-samsök) retain their original licenses and attributions.
