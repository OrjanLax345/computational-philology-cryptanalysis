# Sortie 22 — Hunt 22A: Open `ADFGVX` Clustering, 21 Half-Keys & High-Depth WWI Transposition Recon

- **Desk:** `desk1-yservice` (Desk 1 — Y-Service & Bureau Control Plane)
- **Date:** 2026-12-21
- **Folder:** `sorties\sortie22\hunt22a_wwi_targets\`
- **Manifest:** `HUNT22A_MANIFEST.json` (`0` network rate-limit errors — built 100% from verified local caches!)

## 1. Open 1918 `ADFGVX` Messages & `χ²` Homogeneity Clustering (`open_adfgvx_clusters.json`)

All **`6`** genuinely **`Not deciphered`** Eastern Front `ADFGVX` intercepts (`878` clean symbols, `14` missing `-` hyphens):

| Slug | Date | Raw / Clean / `-` | `A, D, F, G, V, X` | `IC_6` | Closest Solved Key Day (`χ²`, `p`) | Note |
|---|---|---:|---|---:|---|---|
| `childs-ef-p70b-adfgvx` | 6 Oct 1918 | `206 / 199 / 7` | `35,38,27,28,27,44` | `0.1656` | `key-1918-10-04` (`3.23`, `p=0.665`) | Childs attributes to `OCT04`; copy jammed (7 hyphens). |
| `childs-ef-p73a-adfgvx` | 26 Oct 1918 | `178 / 176 / 2` | `16,57,26,28,15,34` | `0.1972` | *(see JSON)* | **Strongly distinct key** (`D=32.4%`, `χ²=14.3–47.7` vs all other open msgs!). |
| `childs-ef-p145a-adfgvx` | 6 Nov 1918 | `192 / 187 / 5` | `43,22,30,18,31,43` | `0.1725` | *(see JSON)* | Homogeneous w/ `p194d` (`χ²=3.83, p=0.574`) & `p70b` (`χ²=7.34, p=0.197`). |
| `childs-ef-p170a-adfgvx` | 9 Nov 1918 | `106 / 106 / 0` | `27, 7, 8,29,22,13` | `0.1928` | *(see JSON)* | **Clean `0`-hyphen**, distinct (`D=6.6%, F=7.5%`). |
| `childs-ef-p194d-adfgvx` | 15 Nov 1918 | `45 / 45 / 0` | `12, 2, 6, 7, 9, 9` | `0.1677` | *(see JSON)* | Clean `0`-hyphen; homogeneous w/ `p198d` (`χ²=8.89, p=0.113`). |
| `childs-ef-p198d-adfgvx` | 15 Nov 1918 | `165 / 165 / 0` | `18,18,35,24,35,35` | `0.1731` | *(see JSON)* | Clean `0`-hyphen; **largest clean open `ADFGVX` msg.** |

### Verified `ADFGVX` Positive Controls & 21 Half-Keys (`known_adfgvx_halfkeys.json`)
- **`21`** complete solved 1918 `ADFGVX` `6×6` Polybius squares + transposition keys (`17` Eastern Front `key-1918-09-19..11-28` + `4` Western Front `1 June 1918`).
- **`2` RT-exact pure German positive controls** (both `w = 22`, `round_trip_exact = true`):
  1. **`key-1918-10-04`** (`childs-ef-p62a-adfgvx`, `L = 124`, `Z_inv = +2.51 σ`): `SOFIAXAUSRINGBAHNVERKEHRAUSGESCHIEDENXXNACHRICHTENCHEF4BX49287`
  2. **`key-1918-09-19`** (`childs-ef-p56a-adfgvx`, `L = 222`): `AKONACH22XZUDORTROEM3NR8S86VERSANDZIELANINACHDRAHTENDIG150AUSGESUCHTETAUBENU...`

## 2. Ranked Open WWI Transposition Clusters (`open_transposition_clusters.json`)

| Cluster ID | Date | Msgs / `N` | `IC` | `DE_r0` | `FR_r0` | Unshifted Transp? | Assessment |
|---|---|---:|---:|---:|---:|---|---|
| **`UBCHI_1915_06_03_PRZEMYSL`** | 3 Jun 1915 | `1 / 106` | **`0.0762`** | **`+0.908`** | `+0.783` | **YES** | **#1 live *Übchi* target!** Clear header literally says **`PRZEMYSL GEFALLEN !`** — prime `ubchi_crib` (`PRZEMYSL`, `GEFALLEN`, `FESTUNG`, `EROBERT`) + `25M`-phrase sweep! |
| **`UBCHI_1915_03_20_SA_SD`** | 20 Mar 1915 | `1 / 67` | **`0.0719`** | **`+0.798`** | `+0.662` | **YES** | Clean short German *Übchi* Belfort intercept (`book_sweep` + `ubchi_v3b`). |
| `UBCHI_1915_03_03_04_PAIR` | 3–4 Mar 1915 | `2 / 163` | `0.0672` | `+0.742` | `+0.731` | Borderline | Back-to-back Belfort *Übchi* intercepts (`IC = 0.0672`). |
| `UBCHI_1915_01_14_CLUSTER` | 14 Jan 1915 | `1 / 124` | `0.0561` | `+0.431` | `+0.502` | Marginal | Check raw 14 Jan multi-part `CHI 72` transcript before heavy sweep. |
| `SHD_1915_03_17_LF_HL_PR_CLUSTER` | 17 Mar 1915 | `2 / 250` | `0.0440` | `+0.063` | `+0.060` | **NO** | Polyalphabetic / codebook / substitution — **do NOT waste transposition GPU cycles.** |
| `SHD_1915_02_07_NO889` | 7 Feb 1915 | `1 / 205` | `0.0442` | `+0.295` | `+0.234` | **NO** | Low `IC = 0.0442` — not unshifted transposition. |
| `SHD_1915_05_12_ZY_ZX_PAIR` | 12 May 1915 | `2 / 200` | `0.0520` | `+0.256` | `+0.402` | **NO** | Low `IC = 0.0520` — not unshifted transposition. |
| `ABC_1915_03_04_HU_HR_PAIR` | 4 Mar 1915 | `2 / 81` | `0.0485` | `+0.334` | `+0.363` | **NO** | Low `IC = 0.0485` (short `abc` — likely polyalphabetic/shifted). |

*(All 10 individual open 1915 *Übchi* messages are also stored in `all_10_open_ubchi_1915` inside `open_transposition_clusters.json`.)*
