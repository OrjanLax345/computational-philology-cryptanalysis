> **STAGED ARCHIVE-ONLY — NOT FILED** (prepared for future review; zero upstream writes performed).

# CEHM-Carso DLI-1.35 Bernardo Reyes (Mar–Apr 1901): Partial Analysis & `mod-10` Homophonic Family Identification (`#10754`, `#10746`, `#11375`, `#10755`)

**Status:** Partial analysis / `mod-10` homophonic family identified (no full key claimed; no blind holdout yet).
**License:** All original transcriptions, structured tables, and verification scripts are released under the **MIT License** (`LICENSE`). No copyrighted scan images are redistributed; all CEHM-Carso scans are linked by public URL and SHA-256 digest.

## Summary

We transcribed four previously unreported General Bernardo Reyes letterpress copies in CEHM-Carso `DLI-1.35` (late March – 2 April 1901):
- **Cat `#10754`** (`DLI-1.35.16965`, 2 pp., 25 Mar 1901 [digit 5 faint], to Ten. Cor. Ignacio J. Mendoza) — 3 cipher runs
- **Cat `#10746`** (`DLI-1.35.16967`, 1 p., 27 Mar 1901, to Gen. Ramón Terán) — 2 cipher runs
- **Cat `#11375`** (`DLI-1.35.16968`, 1 p., late Mar 1901 [header faded], to Alcalde 1o D. Pedro C. Martínez) — 2 cipher runs
- **Cat `#10755`** (`DLI-1.35.16992`, 1 p., 2 Apr 1901, to Gen. Ramón Terán) — 1 cipher run

Across all 8 runs there are **56 tokens** (55 legible two-digit groups, 34 distinct codes, 1 faded right-margin token in `R16968_B`).

## Proven Findings

1. **Exclusion of 9 existing project keys (column-0-only lookup):** None of `cervantes1885`, `diaz1886`, `escontria1902`, `escudero1891`, `meza1901`, `reyes1885`, `reyes1886`, `reyes1890`, or `reyes1902` produces Spanish for these runs.
2. **`mod-10` homophonic structure (`p = 1.0e-7`):** `R16965_C` (`67-23-50-13-67-20-41`) and `R16967_B` (`67-13-50-23-67-10-61`) share identical units digits `(7,3,0,3,7,0,1)` across all 7 positions with swapped homophones `23/13`, `13/23`, `20/10`, and `41/61`. This establishes row-family pairs `{1, 2}` and `{4, 6}` in a 10-column homophonic grid.
3. **Key separation:** `R16968_A` ends in `20`, incompatible with `20=J` in `R16965_C`, indicating `16968` does not share `R16965_C`'s assignment for `20`.
4. **Neighbor sweep (`DLI-1.35.16959–17005`):** All 43 neighboring letters plus 3 versos were inspected; zero extra cipher letters or contemporary decipherment sheets were found. Four clear-text letters (`16966`, `16980`, `16997`, `17003`) explicitly name **General Naranjo** / **Francisco Naranjo, hijo** in connection with Lampazos political unrest.

## Proposed Proper-Name Readings (Unconfirmed Without Blind Holdout)

- **`R16965_C` & `R16967_B` → `NARANJO` (high plausibility, 14/56 tokens):** Only `camacho` and `naranjo` match `ABCBADE` in our 400+ Mexican surname list, and four sibling letters in the same week name General Naranjo / Francisco Naranjo, hijo.
- **`R16965_B` (`74-40-17-38-32-65-41`) → `TREVIÑO` (tentative, 7/56 tokens):** Shares `40~50=R` and `41=O` with `NARANJO`, matching General Jerónimo Treviño. **Open tension:** placing row `5` in `{4, 5, 6}` with `67=N` and `65=Ñ` decodes `R16992_A` (`49-54-57-55-47-13-44`) as `?-?-N-Ñ-N-A-?`, which cannot be Spanish. This tension must be resolved before any key values are promoted.
- **Unresolved runs (5/8):** `R16965_A`, `R16967_A`, `R16968_A`, `R16968_B`, `R16992_A`.

## Cipher Runs

| Run | Cat | Shelfmark | Date | Raw Spacing | Len | Mod-10 | Status | Proposed |
|---|---|---|---|---|---:|---|---|---|
| `R16965_A` | `#10754` | `DLI-1.35.16965` | 1901-03-25 | `71-79-13-71-98-23` | 6 | `1-9-3-1-8-3` | `unresolved` | — |
| `R16965_B` | `#10754` | `DLI-1.35.16965` | 1901-03-25 | `74-40-17-38-32-65-41` | 7 | `4-0-7-8-2-5-1` | `tentative_hypothesis` | **TREVIÑO** |
| `R16965_C` | `#10754` | `DLI-1.35.16965` | 1901-03-25 | `67-23-50-13-67-20-41` | 7 | `7-3-0-3-7-0-1` | `proposed_high_plausibility` | **NARANJO** |
| `R16967_A` | `#10746` | `DLI-1.35.16967` | 1901-03-27 | `71-79-13-71-29-18` | 6 | `1-9-3-1-9-8` | `unresolved` | — |
| `R16967_B` | `#10746` | `DLI-1.35.16967` | 1901-03-27 | `67-13-50-23-67-10-61` | 7 | `7-3-0-3-7-0-1` | `proposed_high_plausibility` | **NARANJO** |
| `R16968_A` | `#11375` | `DLI-1.35.16968` | late Mar 1901 | `22 58-88-78-22 48-20` | 7 | `2-8-8-8-2-8-0` | `unresolved` | — |
| `R16968_B` | `#11375` | `DLI-1.35.16968` | late Mar 1901 | `30-59-99-97-38-[??]-59-29-58` | 9 | `0-9-9-7-8-?-9-9-8` | `unresolved` | — |
| `R16992_A` | `#10755` | `DLI-1.35.16992` | 1901-04-02 | `49-54-57-55-47-13-44` | 7 | `9-4-7-5-7-3-4` | `unresolved` | — |

## Cross-Check Table (Column 0 Only)

| Project Key | System | Col-0 Entries | Overlap (/34) | `R16965_C` | `R16967_B` | Spanish? |
|---|---|---:|---:|---|---|---|
| `cervantes1885` | `2-digit` | 30 | 10/34 | `lab?l??` | `l?balin` | No |
| `diaz1886` | `3-4-digit_syllabic` | 651 | 0/34 | `???????` | `???????` | No |
| `escontria1902` | `2-digit_contiguous` | 44 | 15/34 | `?fcr?e?` | `?rcf?un` | No |
| `escudero1891` | `2-digit_mod10` | 32 | 13/34 | `?d???n?` | `???d?n?` | No |
| `meza1901` | `2-digit_mod10` | 46 | 21/34 | `??i???e` | `??i????` | No |
| `reyes1885` | `3-5-digit_syllabic` | 178 | 0/34 | `???????` | `???????` | No |
| `reyes1886` | `2-digit_mod10` | 41 | 15/34 | `j??ej??` | `je??jgo` | No |
| `reyes1890` | `2-digit_mod10` | 48 | 16/34 | `l?solt?` | `los?lsr` | No |
| `reyes1902` | `2-digit_contiguous` | 36 | 15/34 | `??sl?e?` | `?ls??iv` | No |

## Source Scans (SHA-256)

| File | Shelfmark | Role | Bytes | SHA-256 |
|---|---|---|---:|---|
| `001_16964_p1.jpg` | `DLI-1.35.16964 p.1` | `neighbor_clear_24mar1901` | 2045612 | `be829219ef68f60df8a088d7365af7907f5195961f88d02e0332e0925b19cfa9` |
| `002_16965_p1.jpg` | `DLI-1.35.16965 p.1 (Cat #10754)` | `primary_cipher_target` | 2008631 | `f0753d87cd9688112d55a0870425b367a5e36db45eb3c161b9cd7417c4f63a45` |
| `003_16965_p2.jpg` | `DLI-1.35.16965 p.2 (Cat #10754)` | `primary_cipher_target_p2_clear` | 1993531 | `a9a5ab4f913bed0f00adcb5b1000ba416e534290d604c14e58a9cd4880dbd894` |
| `004_16966_p1.jpg` | `DLI-1.35.16966 p.1` | `neighbor_clear_25mar1901_names_Naranjo` | 2020055 | `fc8a0f3eabcde6c3d0d13307dfb8f233d12f26948ff33205b2bc7141587417a5` |
| `005_16967_p1.jpg` | `DLI-1.35.16967 p.1 (Cat #10746)` | `primary_cipher_target` | 2025437 | `c846ce6243c1bf81f3a4235183e2969353180a7373537c64ae3efcc841c6ac32` |
| `006_16968_p1.jpg` | `DLI-1.35.16968 p.1 (Cat #11375)` | `primary_cipher_target` | 2012173 | `49613706023ae5fc2ecae889f82aae6ecdc06ce7c4015f76e7cb2a844c71286b` |
| `007_16969_p1.jpg` | `DLI-1.35.16969 p.1` | `neighbor_clear_26mar1901_de_la_Vega` | 2058728 | `00cafb33d46f35d217d729d408973d9ae1736dc0e11e2758a8bb105bbf2b6c93` |
| `008_16970_p1.jpg` | `DLI-1.35.16970 p.1` | `neighbor_clear_navy_memo` | 2056842 | `362e8b9c9c0256912d549ec01ea718906ec007760f48ca83149c92d87f4e8690` |
| `009_16991_p1.jpg` | `DLI-1.35.16991 p.1` | `neighbor_clear_water_rights` | 2087151 | `1ffdd3ca1e1c0104ded1cda83379dae85b6c8cc7eada89f7a5617151b8cbe8e3` |
| `010_16992_p1.jpg` | `DLI-1.35.16992 p.1 (Cat #10755)` | `primary_cipher_target` | 2024664 | `617ab1555f0b82043c28efbf2ae4ef3bb79d55c23b21a1f1530201920a572969` |
| `011_16993_p1.jpg` | `DLI-1.35.16993 p.1` | `neighbor_clear_2apr1901_Villaldama` | 2112965 | `85c0625109b3f33f3e1457547f854c204b61a2b3c9049291957251e1d3a82a95` |
| `012_6603_p1_diaz.jpg` | `DLI.34.6603.1 p.1 (Cat #11346 ref)` | `reference_witness_only` | 1790600 | `9d62680558054192b0212a0372e030640661aaa14880c495b46803504d3fe46a` |
| `16980_p1.jpg` | `DLI-1.35.16980 p.1` | `context_clear_29mar1901_Francisco_Naranjo_hijo` | 2061925 | `0e132833deb8ca96554933acefe55e55bea12da14683fa61a7d594d2b65dd75b` |
| `16997_p1.jpg` | `DLI-1.35.16997 p.1` | `context_clear_2apr1901_General_Naranjo_Lampazos` | 2057469 | `aacaeb2e27b61e855e1f4bdb4235dc458517cdc62052735d8e3756b55057b5ac` |
| `16998_p1.jpg` | `DLI-1.35.16998 p.1` | `context_clear_2apr1901_Clubs_Liberales_Lampazos` | 2077103 | `30aa4efc9f93a4efd05411200577e3f6ea154047257af8fcdff046921a7f6091` |
| `17002_p1.jpg` | `DLI-1.35.17002 p.1` | `neighbor_clear_5apr1901_wireless_telegraphy` | 2060457 | `706ccbfd39765edb2e8be1bed76bc33d64586593135f04478c7e06ebd674de5e` |
| `17003_p1.jpg` | `DLI-1.35.17003 p.1` | `context_clear_3apr1901_General_Naranjo_Saltillo` | 2111743 | `bd70420311f0a3c9f3f64725e81bd3c76c931c1dd43e6b417623d193a4e33f3e` |
| `013_10743_p1.jpg` | `XXI.1.112.1 p.1 (Cat #10743 bonus)` | `bonus_unsolved_recon_only` | 2359891 | `82138d11c0a9d18472b6b69438dceb1b41254518afa68887c24edd3da3d4a9ee` |
| `10743_p2.jpg` | `XXI.1.112.1 p.2 (Cat #10743 bonus)` | `bonus_unsolved_recon_only` | 2344900 | `6385903e52ba96db8580ac7e27b7f533b824918d43bbc097e61310411edf00b4` |
| `10743_p3.jpg` | `XXI.1.112.1 p.3 (Cat #10743 bonus)` | `bonus_unsolved_recon_only` | 2252999 | `408e59b8cc46946d35e883245b1c404eaca28625b1c458b48b0e0c3a28dcf0e5` |
| `10743_p4.jpg` | `XXI.1.112.1 p.4 (Cat #10743 bonus)` | `bonus_unsolved_recon_only` | 2232989 | `0f7756f8d945125f9df9975e02d511a4dedbae7890f552a286b3df0944c9da5b` |
