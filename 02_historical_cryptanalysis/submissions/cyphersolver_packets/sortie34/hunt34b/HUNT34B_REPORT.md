# Sortie 34B — 1921 Odesa–Vaslui "Engineer Zaharia" 5-Digit Wireless Cluster

> **STAGED ARCHIVE-ONLY (`archive_mirror_only`)** — Honest negative decipherment result with structural proof. No plaintext break is claimed, no upstream issues/PRs are drafted, and no binary scans are redistributed.

## 1. Verdict & Scope

- **Verdict:** `UNSOLVED_NEGATIVE_RESULT_WITH_STRUCTURAL_PROOF` (`plaintext_break_claimed: false`)
- **Targets (all 5 open in live `dbourdeau/cyphersolver`):**
  - Catalogue `#7071` — Odesa wireless No. 350 (22 Feb 1921), `I_301_8_655_5.pdf` pp. 82, **84 (newly linked Hughes tape witness, f. 563)**, 90
  - Catalogue `#7072` — Odesa wireless No. 381 (14 Mar 1921), p. 85 (f. 564)
  - Catalogue `#7073` — PDF pp. 86–87 (ff. 565–566), **two distinct messages**:
    - `7073a_hdr19` (header `---19`, top of p. 86, closing `06405 29077`)
    - `7073b_no372` (Odessa No. 372, bottom of p. 86 through p. 87, closing `06405 29077`)
  - Catalogue `#6345` — Sibling wire No. 97 (27 Feb 1921), p. 88 (f. 567; cross-referenced to `I.301.8.653/4` p. 32)
  - Catalogue `#7074` — Rowne relay 71 (28 Feb–1 Mar 1921), p. 92 (f. 571)
- **Live Gate-1 Check (`dbourdeau/cyphersolver`):** Queries `Zaharia`, `Vaslui`, `7071`, `7072`, `7073`, `7074`, `6345`, and `I_301_8_655_5` returned **0** solution issues or PRs. All five catalogue records remain open.

## 2. Archival Discoveries & Prior-Work Attribution

- **Prior Repo Sweep Credit:** `dbourdeau/cyphersolver` (`research/sweep_2026-12-08_scans1000_wbh655p5_vaslui/README.md` & `candidates.json`) **already** identified PDF p. 88 (`f. 567`) as a witness of open sibling `#6345` (`I.301.8.653/4` p. 32) and **already** noted that p. 86 contains two messages (scoping `#7073` to the second message, Odessa nr 372).
- **New Contributions Here:**
  1. **Third Witness of Catalogue `#7071` (No. 350):** PDF p. 84 (written folio `563`, absent from `candidates.json`) is a Hughes tape-strip copy of No. 350 matching the handwritten copies on pp. 82 (`f. 561`) and 90 (`f. 569`). Variant readings on the tape strip include `24138` (vs. `24178`, confirmed across `#7073a`, `#7073b`, `#7074`), `0156` (vs. `01576`), `21757` (vs. `21858`), and garbled `20 :: 06405 29077`.
  2. **Full Transcription & Cluster Integration of Uncatalogued `7073a_hdr19` (top of p. 86):** Transcribed the entire top transmission (header `---19`, blue crayon `Dyplom`) and integrated it into the 6-message statistical model, proving it closes with the identical cluster-wide formula `06405 29077` and shares the trigram `02804 24014 putem` with `7073b_no372`.
  3. **Polish Archive Classification:** Both p. 86 (`#7073`) and p. 88 (`#6345`) carry blue-crayon `Dyplom` annotations in the Polish Cipher Section files, showing the intercepts were routed as diplomatic/commercial-cover traffic.
  4. **Clear Romanian Text & Transmission Anomalies:** Messages `#7072`, `#7073a`, and `#7073b` interleave unenciphered Romanian words and proper names (`si`, `inceputul`, `este`, `schimbulide`, `cateva`, `zile`, `vetzi`, `vom`, `cunoastem`, `pot`, `obtzine`, `antracit`, `consnicatri`, `putem`, `putea`, `obtine`, `rugan`, `anuntandu`, `o duca`, `intalnit`, `carol`, `kendler`, `cretzulescu`) directly inside the 5-digit stream. Note on `7074_rowne71`: `a 9960` (likely `29960`) is tokenized as clear `"a"` + `"9960"` alongside `99990` (likely `29990`) and `2426. 3.` (merged to `24263`). Ambiguous glyphs verified by micro-crop: `p. 87` `0?421` (overstruck caret/check mark) and `p. 88` `162??` (overwritten, possibly `16277`).

## 3. Structural & Statistical Proof (Direct ~30,000-Entry Codebook)

Analysis across **388** clean 5-digit groups (`< 31000`; **224** unique; excluding outliers `99772`, `99990`, split `a 9960`, and damaged `0?421`, `162??`):

| Metric | Observed | Null Expectation | Interpretation |
|---|---:|---:|---|
| Range (`min` .. `max`) | `00101` .. `30249` | `00000` .. `99999` | Bounded to ~30,000 entries (`pos_0` IC = `0.34517`: `0`=151, `1`=90, `2`=146, `3`=1, `4–9`=0) |
| Count below `00101` | `0` | ~`1.3` | Hard lower bound at `00101` |
| Occurrences of `00101` | `9` | `0.013` | Smallest code is tied #4 most frequent token |
| Groups ending in `00` | `0` | `3.88` | Mild depletion worth tracking (`p ≈ 0.02`) |
| Token Index of Coincidence | `0.00810` | `0.00003` (`1/30000`) | **242.95×** uniform enrichment |
| `diff = 1` adjacent pairs (unique) | **`15`** | `1.665` | **9.01×** enrichment (**Poisson `p = 3.382e-10`**) |
| Unique codes per 1,000-bin (`00–29`) | `χ² = 63.14` (`df = 29`) | `29.0` | Strong non-uniform clustering (`00xxx`=22; `10xxx`=1, `11xxx`=1, `13xxx`=2; `18xxx`=12, `28xxx`=12) |

**Top repeated 5-digit codes:** `25245` (22×), `06573` (11×), `24014` (10×), `06034` (9×), `00101` (9×), `14867` (8×), `07599` (7×), `29077` (7×), `03277` (5×), `06405` (5×), `20282` (5×).

**Formulaic closings & repeated bigrams:**
- `06405 29077` closes **5 of 6** messages (`7071`, `7072`, `7073a`, `7073b`, `7074`); `#6345` closes `00505 29077`.
- `24178` precedes closing on **4 of 6** messages (`7071`, `7073a`, `7073b`, `7074`).
- `02804 24014 putem` repeats identically across `7073a` and `7073b`, followed by adjacent `12559` vs `12558`.

**Conclusion:** The extreme `diff = 1` enrichment (`p = 3.382e-10`), hard lower bound at `00101` (9×), identical `06405 29077` closing formula across 5 messages over 20 days, and non-uniform alphabetical bin profile (`χ² = 63.14`) rule out polyalphabetic, homophonic, transposition, or varying-key superencipherment. The system is an **unsuperenciphered (or at most trivially offset) sequentially numbered ~30,000-entry codebook starting at `00101`**.

### Romanian/French Alphabetical Alignment Hypotheses (Unproven — For Future Codebook Matching)

- `00101` (`0.3%`, 9×, before `putea` in `7073b`): consistent with Romanian infinitive marker `a` (or French `à`).
- `06034` / `06405` / `06573` (`20–22%`, 25× combined): consistent with `C`/`D` (`de`, `din`, `cu`, `cǎ`).
- `12355` (`41.2%`, before `cateva zile vetzi` in `7072`): consistent with Romanian `î`/`în` (`"[in] a few days you will"`).
- `24014` (`80.0%`, 10×, before `cunoastem`, `putem` ×2, `o duca`, `intalnit`): consistent with Romanian `sǎ` / `s'a` / `se`.
- `00225` / `00240`: both occur immediately after `obtine` / `pot obtzine` (`7073b` / `7073a`).

## 4. Negative Elimination of 20 Digitized Commercial Codebooks

Direct lookups (and `-100` offset checks where numbered from `00001`) were run against **20** digitized Archive.org codebooks. Full machine-readable evidence with byte counts and SHA-256 digests is recorded in `codebook_elimination.tsv`. Every major candidate is rejected:

- **Bentley's Complete Phrase Code** (`1918` numbered & `1921` unnumbered): `00101` = *"They (he) accept(s)"*, `24014` = numeric table, `24178` = `£10 5s 0d`, `29077` = *"Works"*.
- **Slater's Telegraphic Code** (`1888`): max entry is `25000` (`< 25245`, `29077`); `06573` = *"Dented"*, `24014` = *"Gabriel"*, `06405` = *"Deluded"*.
- **ABC 1st ed. (`1873`, Thue)**, **ABC 3rd ed. (`1878`, Thue)**, **ABC 4th ed. (`1880` Thue scan & `1881`)**: `07599` = *"Last July"*, `14867` = *"Vernacular"*, `24014` = *"Scartameno"* (4th ed.); 1st & 3rd eds. match only 2/6 key codes.
- **ABC 5th ed.** (`1901`): `25245` = *"The machinery is out of order"*, `06573` = *"Free of brokerage"*.
- **Moreing & Neal** (`1905` & `1888`): `6573` = *"Concentric"*, `6034` = *"Clocktower"*, `29077` = *"Sighing"*.
- **Bedford McNeill** (`1895` & `1908`): `25245` = *"crustar"* / *"Is a mere dropper from the main lode"*.
- **Lieber's Standard** (`1896`): `06573` = *"Are chartering"*, `24014` = *"hauling and milling"*, `29077` = *"Will finish plans"*.
- **Western Union** (`1900`), **Anglo-American** (`1891`), **International Cable Directory** (`1912`), **Modern Economy / Peycke** (`1908`), **Ager's Telegram Code, 3rd ed.** (`1880`), **Unicode Universal** (`1889`), **Private Telegraph Code / Williams, Brown & Co., 1st ed.** (`1891`): rejected (0–2/6 key-code hits or nonsensical mappings).

**Priority next-step leads (not digitized here):** French commercial codes (e.g., *Code Télégraphique Français A-Z*, Kircheisen/Chevillet, Boyveau & Chevillet 1903+), interwar Romanian/Russian commercial or diplomatic codes numbered `00101–30000+`, or parallel Romanian diplomatic/trade ministry archives naming *Engineer Zaharia* (Vaslui), *Kendler*, and *Cretzulescu* (Feb–Mar 1921).

## 5. Primary Source SHA-256 Registry (Inline Verification Only — Zero Images Redistributed)

| Local Excluded Path | Bytes | SHA-256 |
|---|---:|---|
| `_ia/I_301_8_655_5.pdf` | 111,643,685 | `b95b736adb01ee7a68d736ddb3ae73ced40a9ff9b1395ba2ad62951a26527d56` |
| `_ia/grajek_histocrypt.pdf` | 912,196 | `ccdeba8950f11766465940d8cbc56b2edf1ad987b9f6eca22c424e2d790acac6` |
| `renders/p80_95/p081.png` | 28,071,849 | `97ffc51966c8749ff322e77e47962e857fb068f818845c424b94e454ff04d515` |
| `renders/p80_95/p082.png` | 34,864,613 | `5d444d36033d098c6c67c4d10eff54d47ab6deb225126eccb83ee3973bd01d2c` |
| `renders/p80_95/p084.png` | 17,951,025 | `0bcdd3640389eb0794dc353af1370c826cf5bcf52cb3c3b823eab1c0ba7b45fd` |
| `renders/p80_95/p085.png` | 36,107,595 | `cb915baba4979697a741b123c0514fa4a7b22191562ccc31dc60303dde88427a` |
| `renders/p80_95/p086.png` | 44,514,760 | `8400c97facdecc97b5549ed58ac27fedbb8b4b2b618be74aef2f25a7d38fe692` |
| `renders/p80_95/p087.png` | 35,804,762 | `24104c64e496a482826bf4b710cd1b23d9b4d495d3390b08534ecf6137e987ac` |
| `renders/p80_95/p088.png` | 44,918,981 | `11290e31478546e595f7cf853c20f6b9b656d9f4897a2798d627502bcd2cbb67` |
| `renders/p80_95/p090.png` | 41,645,402 | `72f079ef96834a7a2882b81beedbb8026a0f346756a1b1c8925aef0a066db4b6` |
| `renders/p80_95/p092.png` | 31,694,579 | `4d983ecadaff5381f37b35469fca8191d925fc7fdb44d79d5e86ffa2f9b99aae` |
| `renders/sheet_p80_95.png` | 3,406,125 | `af6dab96462742aa1820d15a89f9c2a64015775472404ae462ea8bd796e9be20` |

*License: MIT (see `LICENSE`). All scripts (`replay_zaharia1921.py`, `verify_hunt34b.py`) run deterministically on Python 3 standard library only.*
