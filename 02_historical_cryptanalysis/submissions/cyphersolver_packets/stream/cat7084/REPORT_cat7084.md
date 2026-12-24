# Catalogue #7084 — REG to RAT Radiogram No. 100 for Chafunov (`Żemczug`, 2 Dec 1920)

**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (`LICENSE`)  
**Archive:** Central Military Archive (CAW), Division II NDWP, `I.301.8.655`, part 3 p. 110 (f. 349) & part 4 p. 16 (f. 375), `L.dz. 1489`  
**Verdict:** `TRAFFIC_CARD_ONLY` (Tier-2 Nomination: **NONE**, `nominate: false`)

---

## 1. Executive Summary

Both archival witnesses of `L.dz. 1489` (`rat de reg nr 100`, 2 Dec 1920, 18:40, for `tow. Chafunov`, signed `radio invener Bogdanow, komissar Poluchin`, forwarded by 3rd Army `Nr. 500`, 6 Dec 1920, 18:20) were downloaded in full, rendered at 200 DPI, and cross-verified **25/25 groups identically**:

```text
08640 30791 57408 81821 60728 14962
97581 14423 02294 37132 02385 11031
96599 84613 68745 56850 08303 38692
71736 74338 95378 40621 26653 29326 08680
```

- **Cipher family identified:** Both witnesses carry handwritten Polish analyst labels naming the **5-digit Soviet `Żemczug` (*Zhemchug* / Pearl) cipher** (`Nov–Dec 1920`). The garbled call-markers `verug` (`p3_110`), `remoug` (`p3_109, p3_111`), and `vemoug` (`p3_112`) are Morse corruptions of *Żemczug*.
- **No key/plaintext recovered:** Uniform digit counts (`0:14, 1:13, 2:13, 3:16, 4:10, 5:9, 6:14, 7:10, 8:16, 9:10`), no periodic mod-10 subtractor or Polybius 6-window signature, and zero matches against the neighboring `Żena` (`245013/310542`, `p4_018`) or `Słonim` (`164320/023461`, `p5_045`) subtractors.

---

## 2. Check 1 — Complete `Żemczug` Folder Sweep (`I.301.8.655`)

Full inventory recorded in `cat7084_zemczug_folder.tsv` (`14` items: `p3_108`–`p3_120` + `p4_016`):
- `p3_108` (f. 347): Cover sheet — `„Żemczug” 5-cio cyfr. Listopad i Grudzień 1920 r.`
- `p3_109` (f. 348, `L.dz. 1282`, 22 Nov 1920): `remoug`, 36 groups (`35` 5-digit + `1723`), internal repeat `93007`×2, Bogdanow. Duplicate witnesses on **`p3_115`** and **`p3_116`**.
- `p3_110` (f. 349, `L.dz. 1489`, 2 Dec 1920): **`cat7084`** primary witness (25/25 match with handwritten **`p4_016`**, f. 375).
- `p3_111` (f. 350, `L.dz. 1446`, 1 Dec 1920): `remoug`, 16 visible 5-digit groups, internal repeat `21933`×2, Poluchin.
- `p3_112`–`p3_113` (ff. 351–352, 30 Dec 1920): `vemoug`, 31 visible 5-digit groups + continuation with short embedded plain radio notes (`tok ... przeszkoda`).
- `p3_114` (f. 353, 30 Jan 1921): `msk de sew nr 49`, ~24 groups.
- `p3_117`–`p3_120` (ff. 356–359, June 1921): *Żemczug-pervoe* sub-folder (`p3_119` marked `pierwszy`).

*(Pooling `107` clean 5-digit groups across `p3_109, p3_110, p3_111, p3_112` yielded zero cross-message exact repeats and only two Hamming-distance-1 pairs: `08640`/`08680` within `cat7084`, and `31042`/`32042` between `p3_109` and `p3_112`.)*

---

## 3. Checks 2–5 Summary

- **Check 2 (`digit-perm`):** `pos_unique_counts=[10,9,10,10,9]`, `restricted_positions=[]`, `identity_score=5.05`, best `9.0` (`BEACD`, `z=1.731`, noise on `N=25`). Periodic mod-10 tens-window sweep (`P=2..14`), dummy-digit removal, and Polybius 6-window coverage (`67.2%–82.4%`) all negative.
- **Check 3 (`route-transposition`):** Not applicable (5-digit numeric cipher).
- **Check 4 (`sibling_target_lookup.py`):** Matched `swet1921`, `klub1920no158`, `kwadrat1921`, `burja1921`. Consulted Grajek HistoCrypt 2018 (`histocrypt_158.pdf`).
- **Check 5:** `pages_available=2`, `pages_transcribed=2` (`25/25` exact cross-witness agreement).

---

## 4. Reproducibility & Source Provenance (SHA-256)

Run `python -B verify_cat7084.py` to check file completeness, deliverable SHA-256 hashes, and replay assertions (`replay_cat7084.py`).

| File | Bytes | SHA-256 |
|---|---:|---|
| `I_301_8_655_3.pdf` | 170692213 | `8db2ada8c7809dd86f1f95ca2844d44fc7a11cc55a025900488361676ddc40d7` |
| `I_301_8_655_4.pdf` | 123333917 | `5d755440bbf48d50fdcf5709bc779b71b51562975faa112f054ce579e6141661` |
| `histocrypt_158.pdf` | 912196 | `ccdeba8950f11766465940d8cbc56b2edf1ad987b9f6eca22c424e2d790acac6` |
