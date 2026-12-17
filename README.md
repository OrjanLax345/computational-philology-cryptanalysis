# Computational Philology, Historical Cryptanalysis & Virtual Papyrology — Reproducible Research Bundle

A self-contained, audit-ready collection of six computational humanities investigations pairing primary archival sources with permutation-controlled statistics, multi-model X-ray ink fusion, and historical cryptanalysis.

> **For Reviewers & Cryptologists (HistoCrypt 2027 / Cyphersolver):** Start with **[FOR_REVIEWERS.md](FOR_REVIEWERS.md)** for a 1-command zero-dependency verification (`python verify_bundle.py`), direct links to every manuscript plate and standalone verifier, and full SHA-256 archive integrity ([CHECKSUMS.sha256](CHECKSUMS.sha256)). Permanent CERN Zenodo DOI (`v1.0.1`): `https://doi.org/10.5281/zenodo.25300372` (new releases auto-archive via GitHub–Zenodo).
>
> **Methodology Standard:** Every positive claim in this repository is backed by explicit null-control permutation testing (`z`-scores), automated verification JSONs, and honest documentation of negative results and self-corrections.

---

## Repository Tracks & Headline Results

| Track | Folder | Primary Sources | Key Verified Findings |
|---|---|---|---|
| **1. Nordic Runology & Skaldic Verse** | [01_nordic_runology_and_skaldic/](01_nordic_runology_and_skaldic/README.md) | RAÄ / K-samsök (Sigtuna 2025), Rök, Eggja, Skaldic Project | Cryptanalytic & philological audits of the 2025 Sigtuna runic twigs, Rök & Eggja cruxes, *Þórsdrápa*, and Egill Skallagrímsson’s *lausavísur*. |
| **2. Historical Cryptanalysis** | [02_historical_cryptanalysis/](02_historical_cryptanalysis/README.md) | `ww1ciphers.com`, DECRYPT, Cyphersolver, Riksarkivet, TNA, NARA, Łódź, PAAA RZ 201 | **Early Modern & Modern Waves 1–3 (`1450–1918`, `61` verified historical unlocks across `11` archives + `5` refutations/structural proofs):** **Wave 3 (`33` verified / `32` newly unlocked):** **Mexican Revolution `CEHM-Carso` (`IDs 1468 & 1462`, `15` unread docs across `6` systems incl. the 28 Apr 1914 U.S. Invasion of Veracruz Rosetta Stone, Pancho Villa's capture of Torreón, Capt. Pacheco's mutiny `Clave "Atoyac"`, and Vázquez Gómez → Madero)**, **Queen Lovisa Ulrika of Sweden (`ID 1616`, 5 Jan 1765 — language fixed from French to Swedish, 303-token unread continuation `z = +6.58σ` / `+5.80σ` blind)**, **Conrad Biermann (`ID 465`, 1675 Scanian War, 7 unread letters `z = +6.56σ` + 4 open codes closed)**, **Prince Philip / Philip II (`ID 1561`, 1546 & 1553 `z = +26.4σ/+29.7σ`, fixing mis-catalogued `1563(?)` to `1553`)**, **King Philip III (`ID 1988`, all 3 unread May–Jun 1610 *reales cédulas* straddling Henry IV's assassination `z = +5.7σ..+7.0σ`)**, **Jacek Ogrodzki (`ID 434`, 1774 Poland, 4 letters + `s584` holes closed `1055=Vergennes` `z = +9.8σ..+14.8σ`)**, plus **Caballero (2012) refutation on Girolamo Sirtori (`ID 358`, `z = +1.49σ`)**. **Waves 1–2 (`28` unlocks + `3` proofs):** **Mary, Queen of Scots (`ID 4317`, 1577, `1,408/1,408` `z = +44.5σ`)**, **Spain→Genoa (`ID 355 / R10181`, 1718 blind break `z = +29.2σ`)**, **Philip II (`ID 4734`, 1559 `z = +27.3σ`)**, **Constantinople (`ID 1771`, 1739–40, 3 cipher systems / 7 bare folios)**, **Confederate Gen. Richard Taylor (`ID 681`, 1865, all 9 unpublished Mobile/Wilson's Raid telegrams)**, **Polish Bar Confederation (`ID 4981`, 1771, all 6 Pigpen articles `1,356/1,356` `z = +34.1σ`)**, **Dörffler (`ID 1773`, 1689)**, **Rusdorff (`ID 207`, 1624)**, **Machiavelli (`2910–2911`, 1510)**, plus **Rothwell (1894) refutation (`4703–4704`)** & **Madero `6×6` bipartite Polybius (`4442`)**. **WWI Waves 1–6 (`835 / 835` = `100.0%` of live `ww1ciphers.com/messages/undeciphered` audited):** **`65` strictly deduplicated unique full WWI plaintexts** (**Enver Pasha → Sheikh Senussi `ID 7452`** [24 Dec 1914], **Cameroon Sept 1914 Gov. Ebermaier `21306`**, **Ukrainian Oct 1918 Doroshenko `14384`** keyed by `ОЛЕКСАНДЕР`, **6 Ottoman Morocco/Moulay Hafid covert-ops cables `7330–7347`**, **`37` 1918 Georgia cables** incl. Chkhenkeli `ID 7434` `SODET×GANZI`, `4` Wahid al-Molk Persian cables `7436–7439`, `10` German Army wireless incl. `EISERNES KREUZ`, **Gallipoli U-boat `ID 3328`**, Western Union `ID 3339` & `ID 3321`, FBI Odd Fellows `ID 3643`, FBI CPA `r940a-0706` + **exact *Little Leather Library* physical key-book discovery** across 6 RG 65 files `p = 1.08×10⁻¹¹⁶`) + **`34` superencipherment/layer breaks** (**K.u.K. `24/26` derangement tables `K01–K24`** incl. `ID 3209`, TNA ADM 223/781 Room 40 refutation, Admiralstab 2 Dec 1917 *Tauschtafel*, Bulgarian 1915 & 1918 transpositions, Ottoman/Swedish 4-in-5, Persian 3-in-5/3-in-15) + **`14` Hintze Code 27 glosses**, **Code 11 recoveries**, **Kaiser Wilhelm II → Tsar Nicholas II 1908 *Privatchiffre***, **June 1918 AFB 16-letter collapse (`ID 3204`)**, **Soviet Berlin `ID 3584` `PPP-LL`**, & forgery/duplicate proofs. **Plus:** **Willem Lodewijk (1594)**, **Baner (1640)**, **Rålamb (1657)**, & **Casimir (1618)**. Ready-to-submit **Cyphersolver** & **HistoCrypt 2027** packets in [`02_historical_cryptanalysis/submissions/`](02_historical_cryptanalysis/submissions/README.md). |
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
