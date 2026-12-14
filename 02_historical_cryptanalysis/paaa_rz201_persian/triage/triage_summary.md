# Cryptanalytic Triage Summary (Round 1 + Round 2)

Generated (UTC): `2026-12-14T17:32:32.545345+00:00`

## 1. Summary Counts
- **Total candidates inspected**: **310**
- `EXCLUDED_R2`: **5**
- `REJECT_NO_PUBLIC_TXT`: **203**
- `REJECT_CODEBOOK_NOMENCLATOR`: **21**
- `REJECT_BELOW_UNICITY`: **21**
- `REJECT_HIGH_HOMOPHONIC_OR_NOISE`: **8**
- `REJECT_ALREADY_SOLVED`: **40**
- `SHORTLISTED_SWEET_SPOT`: **12**

## 2. Tier 1 — Round 2 Primary Shortlisted Targets (Pure Monoalphabetic, Crackable)

Five genuinely unsolved pure monoalphabetic 2-digit substitution ciphers discovered across `ww1ciphers.com` (`PAAA RZ 201`), all satisfying Profile A (`20 <= V <= 35`, `IoC >= 0.045`, `N >= max(150, 6*V)`). Note: the 4 Wahid al-Molk telegrams (`19163_img082`, `19164_img055`, `19162_img208`, `19163_img040`) share ONE 2-digit key (`21..69`, combined `N=771`) with inline Romanized Persian clear words!

| Rank | Candidate ID | Source | Family | Lang | Mode | N | V | IoC | U | N/U | Cached Transcription |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | `paaa_rz201_21289_img217` | ww1ciphers.com | monoalphabetic | `tr` | token | 291 | 30 | 0.0677 | 40 | 7.28 | `paaa_rz201_21289_img217.txt` |
| 2 | `paaa_rz201_19163_img082` | ww1ciphers.com | monoalphabetic | `fa_rom` | token | 247 | 23 | 0.0861 | 33 | 7.48 | `paaa_rz201_19163_img082.txt` |
| 3 | `paaa_rz201_19164_img055` | ww1ciphers.com | monoalphabetic | `fa_rom` | token | 194 | 22 | 0.0758 | 33 | 5.88 | `paaa_rz201_19164_img055.txt` |
| 4 | `paaa_rz201_19162_img208` | ww1ciphers.com | monoalphabetic | `fa_rom` | token | 177 | 21 | 0.0816 | 32 | 5.53 | `paaa_rz201_19162_img208.txt` |
| 5 | `paaa_rz201_19163_img040` | ww1ciphers.com | monoalphabetic | `fa_rom` | token | 153 | 21 | 0.0764 | 32 | 4.78 | `paaa_rz201_19163_img040.txt` |

- **Combined Persian Figure Code Series (4 telegrams, shared key)**: `paaa_wahid_persian_combined.txt` (`N=771`, `V=23`, `IoC=0.0806`).

### 2.1 `paaa_rz201_21289_img217` — Not named to Nihad Effendi, with the Senussi Sheikh — 8 April 1916 (copy)
- **URL**: https://www.ww1ciphers.com/message/paaa-rz201-21289-img217-unidentified
- **Cached File**: `paaa_rz201_21289_img217.txt`
- **Canonical Rule**: 288 body 2-digit tokens read right-to-left per row + 3 date tokens (30 10 11)
- **Metrics**: `N=291`, `V=30`, `N/V=9.70`, `f1=10`, `IoC=0.0677`, `H1=4.13 bits`, `U=40`, `N/U=7.28`
- **Verdict**: Profile A (mono/low-homophonic): N=291, V=30, IoC=0.0677, U=40, N/U=7.28 (body alone: N=288, V=27, IoC=0.0725); genuinely unsolved

### 2.2 `paaa_rz201_19163_img082` — Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — 4 December 1916
- **URL**: https://www.ww1ciphers.com/message/paaa-rz201-19163-img082-unidentified
- **Cached File**: `paaa_rz201_19163_img082.txt`
- **Canonical Rule**: Space-delimited 2-digit tokens (21..69) extracted in order, preserving line-by-line Romanized Persian cleartext context in comments.
- **Metrics**: `N=247`, `V=23`, `N/V=10.74`, `f1=0`, `IoC=0.0861`, `H1=3.95 bits`, `U=33`, `N/U=7.48`
- **Verdict**: Profile A (mono/low-homophonic): N=247, V=23, IoC=0.0861, U=33, N/U=7.48; shared-key series total N=771 across 4 messages with clear Romanized Persian context

### 2.3 `paaa_rz201_19164_img055` — Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — February 1917
- **URL**: https://www.ww1ciphers.com/message/paaa-rz201-19164-img055-unidentified
- **Cached File**: `paaa_rz201_19164_img055.txt`
- **Canonical Rule**: Concatenated even-length digit blocks split into 2-digit tokens (21..69), stripping trailing clear numerals in 44439/444310/44435 after 44 43.
- **Metrics**: `N=194`, `V=22`, `N/V=8.82`, `f1=2`, `IoC=0.0758`, `H1=4.03 bits`, `U=33`, `N/U=5.88`
- **Verdict**: Profile A (mono/low-homophonic): N=194, V=22, IoC=0.0758, U=33, N/U=5.88; shared-key series total N=771 across 4 messages with clear Romanized Persian context

### 2.4 `paaa_rz201_19162_img208` — Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — October 1916
- **URL**: https://www.ww1ciphers.com/message/paaa-rz201-19162-img208-unidentified
- **Cached File**: `paaa_rz201_19162_img208.txt`
- **Canonical Rule**: Space-delimited 2-digit tokens (21..69) extracted in order, preserving Romanized Persian cleartext context.
- **Metrics**: `N=177`, `V=21`, `N/V=8.43`, `f1=2`, `IoC=0.0816`, `H1=3.91 bits`, `U=32`, `N/U=5.53`
- **Verdict**: Profile A (mono/low-homophonic): N=177, V=21, IoC=0.0816, U=32, N/U=5.53; shared-key series total N=771 across 4 messages with clear Romanized Persian context

### 2.5 `paaa_rz201_19163_img040` — Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — November 1916
- **URL**: https://www.ww1ciphers.com/message/paaa-rz201-19163-img040-unidentified
- **Cached File**: `paaa_rz201_19163_img040.txt`
- **Canonical Rule**: Space-delimited 2-digit tokens (21..69) extracted in order, preserving Romanized Persian cleartext context.
- **Metrics**: `N=153`, `V=21`, `N/V=7.29`, `f1=1`, `IoC=0.0764`, `H1=3.91 bits`, `U=32`, `N/U=4.78`
- **Verdict**: Profile A (mono/low-homophonic): N=153, V=21, IoC=0.0764, U=32, N/U=4.78; shared-key series total N=771 across 4 messages with clear Romanized Persian context

## 3. Tier 2 — Round 1 Transposition Targets (Explicitly Deprioritized)

Per Round 2 audit, the 7 Round-1 transposition targets below are likely deep double-columnar transpositions (WWI ÜBCHI / BLUME with `w1, w2 >= 9`) and are kept solely for completeness; M2 should prioritize Tier 1 above. Additionally, `ww1_shd_19150207_no889` was reclassified to `REJECT_BELOW_UNICITY` after confirming its 5 columns use 5 independent arbitrary 29-letter alphabets (`H(K) ≈ 508 bits`) rather than cyclic shifts.

| Candidate ID | Source | Family | Lang | N | V | IoC | Note |
|---|---|---|---|---:|---:|---:|---|
| `blume_ct1` | Cyphersolver | transposition | `es` | 615 | 25 | 0.0695 | Deprioritized (suspected deep double transposition) |
| `ww1_shd_19141221_2237` | ww1ciphers.com | transposition | `de` | 388 | 24 | 0.0618 | Deprioritized (suspected deep double transposition) |
| `ww1_shd_19141221_0521` | ww1ciphers.com | transposition | `de` | 233 | 24 | 0.0616 | Deprioritized (suspected deep double transposition) |
| `ww1_shd_19150121_2200_ubchi` | ww1ciphers.com | transposition | `de` | 208 | 24 | 0.0645 | Deprioritized (suspected deep double transposition) |
| `ww1_shd_19141218_2109` | ww1ciphers.com | transposition | `de` | 185 | 23 | 0.0582 | Deprioritized (suspected deep double transposition) |
| `ww1_shd_19141218_2015` | ww1ciphers.com | transposition | `de` | 179 | 25 | 0.0561 | Deprioritized (suspected deep double transposition) |
| `blume_ct2` | Cyphersolver | transposition | `es` | 160 | 21 | 0.0710 | Deprioritized (suspected deep double transposition) |

## 4. Notable Excluded / Rejected Candidates Across All Sources
- **DECRYPT (`decrypt_transc_clean.json` & `decrypt_unsolved_all.json`)**: 2 exact R2 exclusions (`R1469`, `R1470`); remaining 202 gated via `forbidden.png` / `Access Mode: Authentication required`; 0 extra public `.txt` or inline ciphertexts in `decrypt_unsolved_all.json` (1,185 records). Non-exclusion verified on `R674`, `R8756`.
- **klausschmeh.net (47 posts) & ScienceBlogs Top 50**: `ks_3436_tres_urgent`, `ks_1960_sprengelmeyer`, `ks_2860_christopher_love`, `ks_1907_postcard_yz12pd`, `sb_top50_15_rilke` solved/explained; `ks_3181_ss_qwertz` & `ks_3562_stevens_county` non-linguistic keyboard-mash/random; `ks_2014_french_soe_dct` deep SOE DCT; `ks_3452_gun_wa`, `ks_2714_madsen`, `sb_top50_18_moustier`, `sb_top50_22_powers`, `sb_top50_30_harry_caroline` below `N=150`.
- **Cyphersolver (474 non-writeup dirs) & MysteryTwister & CipherMysteries & Doranchak**: `cs_r4941`, `cs_goring1645`, `cs_hesse1824`, `cs_cistarelli1520`, `mtc3_vat3..5`, `mtc3_tomokiyo_catherine`, `mtc3_schmeh_kkk`, `cm_bellaso_1555_1564`, `cm_palermo_cipher`, `dor_allspaugh_1864`, `dor_ucl_1724` already solved; `cs_utah1858` confirmed non-cipher drill; `cs_sacromonte17`, `cs_leopold1680`, `cs_garcilaso1498`, `cs_catinat1702` V > 80; `cs_r7707` flat IoC=0.0411 (`N=205`).
- **WW1 Repository (527 cached pages)**: `nara_m274_0632` (4-letter codebook), `nara_m316_0250` & `0427` (solved), `nara_m316_0108_1/2` (flat IoC=0.044), `paaa_20264_brazilian` & `19257_img028` (V > 180 codebooks), `tna_no28_god` & `nara_r1173_0177` (below Profile B threshold).

## 5. Zero-Leakage External Corpora
- Manifest: `corpora_manifest.json`
- Languages: `en`, `fr`, `de`, `de_umlaut29`, `it`, `es`, `la`, `nl`, **`tr`** (50k wordlist + 3g/4g), **`fa_rom`** (36k Romanized Persian wordlist + 3g/4g), **`fa`** (50k), **`ar`** (50k), `pt`, `sv` (zero cipher leakage).
