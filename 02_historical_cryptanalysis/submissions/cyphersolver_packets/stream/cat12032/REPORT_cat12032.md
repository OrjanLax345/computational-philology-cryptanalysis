# Catalogue 12032: Traffic Card — General Staff Code Telegrams to Madrid (Nos. 1077, 1083, 1084; 4–9 Nov 1916)

## Summary

**Verdict: `TRAFFIC_CARD_ONLY`** — No codebook, key, or clear-text draft was found on `NARA RG 242, T1022, roll 797` (`1,175` content frames swept via OCR, plus full-resolution ink checks on `ff. 701, 717, 721`). This packet verifies all **`177` tokens** verbatim (separating occluded `[?]5997`), documents the open-left typewriter `8` glyph on `f.717` against crisp closed-loop matches on `f.701`/`f.721`, establishes a strong **`d0` range concentration (`P = 4.768e-26`)**, and confirms that the `0101 0888` / `0101 0999` closing markers are **cross-code 1916–1917 Madrid service suffixes**.

## Prior Art

- Initial record `gst_madrid_nov16` (`nara242-att-12`, `att-13`, `att-23`) originates in `dbourdeau/cyphersolver` (`research/hunt_2026-12-22/nara_242/`). No codebook or decipherment was located.

## Primary NARA Scans Inspected (SHA-256)

| File | Frame | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `T1022-0797-00701.tif` | Roll 797 f. 701 (1916-11-04) | `35110470` | `33f0ed88890adc4aaa49a7cdb786cff1406f25d0fa505e3d1ed5b68fb80fa5e7` |
| `T1022-0797-00717.tif` | Roll 797 f. 717 (1916-11-08) | `37154006` | `129d9d26bdcec642113a71588ad6a078d795a4321cb478b70b9dcc27f43ed76f` |
| `T1022-0797-00721.tif` | Roll 797 f. 721 (1916-11-09) | `37436694` | `93e39611ef02a736595f42700e9163f71f3b91f84a39266a0d1459f57d5ddedf` |

## Token & Paleographic Audit

- **Total tokens:** **`177`** (`159` clear 5-digit + `1` occluded `[?]5997` + `17` 4-digit header/service tokens; `No. 1077` = `24`, `No. 1083` = `98`, `No. 1084` = `55`).
- **`f.721` line 6 left margin:** `[?]5997` has its first digit clipped off by the left binding/edge fold; excluded from all `d0` statistics.
- **`f.717` (`No. 1083`) typewriter `8` vs `3`:** The `8` glyph prints with a faint/open left side, resembling a rounded `3` (e.g., `58314`, `45843`, `0888`, `1083`). Crisp closed-loop `8`s on `f.701` (`58314`, `45843`, `0888`) and `f.721` (`58314`, `68025`, `0888`) independently confirm the reading.

## Structural & Statistical Diagnostics (`159` clear-`d0` 5-digit groups)

- **`d0` distribution:** `0:0`, `1:3`, `2:30`, `3:13`, `4:42`, `5:33`, `6:24`, `7:10`, `8:1`, `9:3`.
  - `d0 = 0`: **`0/159`** (exact `P = 5.303e-08`).
  - `d0 in 2..6` (`20000–69999`): **`142/159` (89.3%)**, exact binomial **`P = 4.768e-26`**.
  - `d0 in 2..7` (`20000–79999`): **`152/159` (95.6%)**, exact binomial **`P = 1.490e-25`**.
- **Per-column IC:** `[0.1775, 0.1005, 0.099, 0.0988, 0.1029]` (`d1..d4` nearly flat ~`0.100`, `d0 = 0.1775`).
- **Repeats & parallels:** `9` repeated types (`{'24249': 2, '30220': 2, '45843': 2, '58314': 3, '65637': 2, '66357': 2, '68025': 2, '69319': 2, '71673': 2}`); shared 4-group run **`58314 66357 30220 24249`** (`1083` & `1084`); positional parallels: `pos 4` = `91555` (`1077`) vs `91539` (`1084`), `pos 5` = `45843` (`1077` & `1083`), `58314` across all three messages.
- **Hamming-1 pairs:** `15` (by column: `{'0': 3, '1': 5, '2': 1, '3': 5, '4': 1}`).
- **Roll 797 OCR sweep (`1,175` content frames):** Zero other frames share `>= 3` 5-digit groups with `cat12032` (excluding index/summary `f.1176`). `0101 0888` / `0101 0999` appear on `25+` later May–Dec 1917 frames (`f.0777–f.1167`), proving they are channel-level service markers shared across Madrid code settings.

## Next Archival Lead

The flat `d1..d4` IC with sharp `d0 in {2..6}` concentration points to a `50,000`-entry range (or `d0`-shifted one-part) German General Staff attaché codebook active in early November 1916 (predating the May–Sep 1917 `33333` *Satzbuch* sheets on `roll 797`). Check **PA AA (R 20xxx / RM 5/2415)** and published/forthcoming *Satzbuch* 1915–1917 reconstructions for November 1916 Madrid traffic (`Nos. 1077, 1083, 1084`).

## License

MIT License — Copyright (c) 2026. Free to use, modify, and distribute with attribution.
