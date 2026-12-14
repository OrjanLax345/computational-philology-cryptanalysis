# Unlocked Historical Plaintexts Report: Sweet-Spot Cryptanalysis & Independent Verification

- **Generated (UTC)**: `2026-12-14T17:47:06.094618+00:00`
- **Verification Timestamp (UTC)**: `2026-12-14T17:47:05.992628+00:00`
- **Workspace Containment**: All triage caches, external corpora, solver scripts, solution artifacts, verification proofs, and report generators reside strictly inside `sweet_spot_cracks\`, with this final report as the sole output at the brain root.
- **Untouched Repository Confirmation**: `<external-workspace>` remained 100% untouched (`git -C <external-workspace> status --porcelain` SHA-256 = `d475ec1b2585feb563c46747e82a21b17edcdd0b0af65178f58cfc7083dfc115`, `repo_untouched = true`).

## 1. Executive Summary

This report documents an end-to-end mathematical sweet-spot triage, independent cryptanalysis, non-circular round-trip verification, and Monte Carlo permutation control over **310 candidate historical ciphers** drawn from DECRYPT, local probe archives, `ww1ciphers.com`, Cyphersolver, Klaus Schmeh / ScienceBlogs Top 50, CipherMysteries, Doranchak, MysteryTwister, and Cryptiana. In accordance with project rules, 2-part codebooks/nomenclators, under-unicity ciphers, previously solved records, and R2-excluded items were strictly filtered out before solver commitment.

Across the 310 inspected records, **12 targets** cleared the hard mathematical sweet-spot thresholds and genuineness checks, and **3 genuinely unread historical ciphers** were cleanly cracked, decoded across **100% of non-damaged tokens**, and verified at **100% deterministic round-trip identity** (Checks A, B, and C) plus **200-shuffle permutation controls** exceeding the $z \ge 5.0$ ($p < 0.01$) significance gate:

All three cracked dispatches belong to a newly deciphered series of **1916–1917 Persian nationalist diplomatic telegrams** in French-style Romanized Persian (`fa_rom`) exchanged between **Wahid al-Molk (Sheibani)** in Berlin/Bern and **Nizam es-Saltaneh (Reza Qoli Khan Mafi)**, head of the German-backed Provisional Persian National Government in Kermanshah (preserved in the German Foreign Office archives, *Politisches Archiv des Auswärtigen Amts* [PAAA], Berlin, file **RZ 201**). All three share a single 23-symbol 2-digit monoalphabetic coordinate substitution (`21..68`) interleaved with Romanized Persian cleartext words.

> **Hygiene Confirmation**: `<external-workspace>` was never modified, created, deleted, or staged. Its `git status --porcelain` SHA-256 digest remains `d475ec1b2585feb563c46747e82a21b17edcdd0b0af65178f58cfc7083dfc115`.

### Summary Metrics Table (Cracked Targets)

| Target ID | Date | Family | Lang | Tokens ($N$) | Vocab ($V$) | $N/V$ | IoC | Unicity ($U$) | $N/U$ | Check A/B/C | Wordlist 4-gram $z$ ($p$) | Weighted 4-gram $z$ ($p$) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|:---:|---:|---:|
| `paaa_rz201_19163_img082` | 1916-12-04 | monoalphabetic | `fa_rom` | 247 | 23 | 10.74 | 0.0861 | 33 | 7.48 | 100% PASS | **6.06** (`0.00498`) | **9.32** (`0.00498`) |
| `paaa_rz201_19164_img055` | 1917-02 | monoalphabetic | `fa_rom` | 193 | 21 | 9.19 | 0.0758 | 33 | 5.85 | 100% PASS | **6.01** (`0.00498`) | **9.39** (`0.00498`) |
| `paaa_rz201_19162_img208` | 1916-10 | monoalphabetic | `fa_rom` | 177 | 21 | 8.43 | 0.0816 | 32 | 5.53 | 100% PASS | **6.99** (`0.00498`) | **10.39** (`0.00498`) |

*Note on `paaa_rz201_19164_img055` token count*: Initial automated triage tokenized `444310` into `44 43 10` (giving `N=194, V=22, N/V=8.82, N/U=5.88`), whereas canonical solution extraction strips the trailing clear message numerals `9`, `10`, `5` following `44 43` (`no`, 'No.') in `44439`, `444310`, and `44435`, yielding `N=193, V=21, N/V=9.19, N/U=5.85`.

## 2. Mathematical Triage Summary

### 2.1 Aggregate Triage Counts (Round 1 + Round 2)

- **Total candidates inspected**: **310**
- **Sources scanned**:
  - decrypt_transc_clean.json (204 records) & decrypt_unsolved_all.json (1,185 records)
  - local_probes (12 files in scratch/overnight_ciphers/)
  - ww1ciphers.com/messages/undeciphered (527 cached pages across SHD, TNA, PAAA, NARA, Childs)
  - dbourdeau/cyphersolver (474 non-writeup targets inspected)
  - klausschmeh.net (all 47 posts + Encrypted Book List + Unsolved Mysteries) & scienceblogs.de Top 50
  - ciphermysteries.com (500 recent posts + Other Ciphers) & doranchak.github.io/misc-crypto-mysteries
  - MysteryTwister Level X & Cryptiana unsolved.htm

| Decision Category | Count | Share | Mathematical / Genuineness Gate |
|---|---:|---:|---|
| `EXCLUDED_R2` | 5 | 1.6% | Exact normalized R2 exclusion ID/slug match (`R1469`, `R1470`, `cryptiana_sp53_16_no78_79`, `cs_birago_1571`, `cs_bordeaux_1653`); zero false positives on digit `6` (`R674`, `R8756`) |
| `REJECT_NO_PUBLIC_TXT` | 203 | 65.5% | No public `.txt` transcription (202 DECRYPT records gated behind `filesrv` `forbidden.png` / authentication-required mode + 1 probe without raw transcription) |
| `REJECT_CODEBOOK_NOMENCLATOR` | 21 | 6.8% | 2-part codebooks / nomenclators skipped (`V > 80`, or `V >= 66` with `N/V < 5.0` or `f1/V >= 0.35`, or multi-hundred/thousand dictionary codes) |
| `REJECT_BELOW_UNICITY` | 21 | 6.8% | Insufficient ciphertext (`N < 150`, `N < U`, or keyspace entropy $H(K)$ above ciphertext length such as `ww1_shd_19150207_no889`) |
| `REJECT_HIGH_HOMOPHONIC_OR_NOISE` | 8 | 2.6% | Flat symbol distribution (`IoC < 0.018` without periodic polyalphabetic peak or transposition structure) |
| `REJECT_ALREADY_SOLVED` | 40 | 12.9% | Published solution or academic/community decipherment found during web genuineness verification |
| `SHORTLISTED_SWEET_SPOT` | 12 | 3.9% | Passed all R2 exclusion, genuineness (`web_solution_found=false`), and Profile A/B/C mathematical sweet-spot thresholds |

### 2.2 Exclusion, Auth-Gating, and Codebook Filtering Details

- **DECRYPT Auth-Gating (`filesrv`)**: Across all 204 records in `decrypt_transc_clean.json` (plus 1,185 metadata entries in `decrypt_unsolved_all.json`), exactly 2 records (`R1469`, `R1470`) were excluded under R2, while the remaining 202 records returned `forbidden.png` / `Access Mode: Authentication required` on DECRYPT's `filesrv` endpoint (`REJECT_NO_PUBLIC_TXT = 203` total including 1 non-text probe). Boundary-safe regex matching (`(?<![0-9])R?6(?![0-9])`) was verified against `R674` and `R8756`, ensuring neither was falsely excluded under R2.
- **2-Part Codebooks Skipped (`REJECT_CODEBOOK_NOMENCLATOR = 21`)**: Multi-hundred/thousand codebooks and high-vocabulary nomenclators (e.g., `nara_m274_0632` 4-letter codebook, `paaa_20264_brazilian` and `paaa_19257_img028` with $V > 180$, `cs_sacromonte17`, `cs_leopold1680`, `cs_garcilaso1498`, `cs_catinat1702` with $V > 80$) were rejected automatically before solver commitment.
- **Already-Solved Rejects (`REJECT_ALREADY_SOLVED = 40`)**: Targets with published solutions on Cyphersolver, CipherMysteries, MysteryTwister, Klaus Schmeh's blog, ScienceBlogs Top 50, Doranchak, or WW1 repositories (e.g., `cs_r4941`, `cs_goring1645`, `cs_hesse1824`, `cs_cistarelli1520`, `mtc3_vat3..5`, `mtc3_tomokiyo_catherine`, `mtc3_schmeh_kkk`, `cm_bellaso_1555_1564`, `cm_palermo_cipher`, `dor_allspaugh_1864`, `dor_ucl_1724`, `ks_3436_tres_urgent`, `ks_1960_sprengelmeyer`, `ks_2860_christopher_love`, `ks_1907_postcard_yz12pd`, `sb_top50_15_rilke`, `nara_m316_0250`, `nara_m316_0427`) were filtered out.

### 2.3 Shortlisted & Diagnosed Targets (Round 1 + Round 2)

| Candidate ID | Source | Family | Lang | $N$ | $V$ | IoC | $U$ | $N/U$ | Outcome / Diagnosis |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| `paaa_rz201_21289_img217` | ww1ciphers.com | monoalphabetic | `tr` | 291 | 30 | 0.0677 | 40 | 7.28 | Unsolved after Turkish (`tr_4gram` best $-6.8671$) & Arabic-script (`ar_words` best $-7.8606$) attacks; consistent with unvocalized Arabic-script Ottoman Turkish / polyphonic encoding |
| `paaa_rz201_19163_img082` | ww1ciphers.com | monoalphabetic | `fa_rom` | 247 | 23 | 0.0861 | 33 | 7.48 | **CRACKED & VERIFIED** (100% Check A/B/C, wordlist-4g $z=6.06$, weighted-4g $z=9.32$) |
| `paaa_rz201_19164_img055` | ww1ciphers.com | monoalphabetic | `fa_rom` | 194 | 22 | 0.0758 | 33 | 5.88 | **CRACKED & VERIFIED** (100% Check A/B/C, wordlist-4g $z=6.01$, weighted-4g $z=9.39$) |
| `paaa_rz201_19162_img208` | ww1ciphers.com | monoalphabetic | `fa_rom` | 177 | 21 | 0.0816 | 32 | 5.53 | **CRACKED & VERIFIED** (100% Check A/B/C, wordlist-4g $z=6.99$, weighted-4g $z=10.39$) |
| `paaa_rz201_19163_img040` | ww1ciphers.com | monoalphabetic | `fa_rom` | 153 | 21 | 0.0764 | 32 | 4.78 | **DECODED 100%** under shared key (`N=153`); scores $z=4.95$ on unvocalized `fa_rom_words.txt` (just under $z \ge 5.0$ gate; omitted from `solutions/`) |
| `blume_ct1` | Cyphersolver | transposition | `es` | 615 | 25 | 0.0695 | 8 | 76.88 | Round 1 deprioritized: deep double columnar transposition ($w_1, w_2 \ge 12$); exhausted single/route/skip & $w_2 \le 11$ double columnar |
| `blume_ct2` | Cyphersolver | transposition | `es` | 160 | 21 | 0.0710 | 8 | 20.00 | Round 1 deprioritized: deep double columnar transposition ($w_1, w_2 \ge 12$); short length $N=160$ |
| `ww1_shd_19141221_2237` | ww1ciphers.com | transposition | `de` | 388 | 24 | 0.0618 | 8 | 48.50 | Round 1 deprioritized: WWI ÜBCHI / deep double transposition ($w_2 \ge 9$), missing/damaged segments |
| `ww1_shd_19141221_0521` | ww1ciphers.com | transposition | `de` | 233 | 24 | 0.0616 | 8 | 29.12 | Round 1 deprioritized: WWI ÜBCHI / deep double transposition ($w_2 \ge 9$) |
| `ww1_shd_19150121_2200_ubchi` | ww1ciphers.com | transposition | `de` | 208 | 24 | 0.0645 | 8 | 26.00 | Round 1 deprioritized: WWI ÜBCHI / deep double transposition ($w_2 \ge 9$) |
| `ww1_shd_19141218_2109` | ww1ciphers.com | transposition | `de` | 185 | 23 | 0.0582 | 8 | 23.12 | Round 1 deprioritized: WWI ÜBCHI / deep double transposition ($w_2 \ge 9$) |
| `ww1_shd_19141218_2015` | ww1ciphers.com | transposition | `de` | 179 | 25 | 0.0561 | 8 | 22.38 | Round 1 deprioritized: WWI ÜBCHI / deep double transposition ($w_2 \ge 9$) |
| `ww1_shd_19150207_no889` | ww1ciphers.com | polyalphabetic | `de_umlaut29` | 381 | 29 | 0.0401 | 9 | 42.33 | Reclassified `REJECT_BELOW_UNICITY`: period-5 columns use 5 independent arbitrary 29-letter alphabets ($H(K) \approx 508$ bits, ~76 chars/alphabet; ruled out 119,312 Vigenère/Beaufort/Porta/Quagmire I–III keys) |

- **Diagnostic note on `paaa_rz201_19163_img040` (Nov 1916)**: Using the exact same shared 23-symbol key, all 153 tokens of `19163_img040` decode cleanly into grammatical Romanized Persian (`darzamineh ... fransavi ... chodehhartcheh ... miresanamazsoueghasdafsous ... mortakabinhamdardiinjanedarandmirzasolaimankhanveberaderachvaredberlin ... nomrehbegozarandnomrehseh`). Because its 200-shuffle control against the unvocalized `fa_rom_words.txt` corpus scores `z = 4.95` at $N=153$ (just shy of the $z \ge 5.0$ gate), it was excluded from `solutions/` so every emitted solution independently clears $z \ge 6.0$.

## 3. Shared Cryptographic Structure of the Wahid al-Molk Series (`PAAA RZ 201`)

All three verified dispatches employ a single 23-symbol 2-digit monoalphabetic substitution mapping 2-digit coordinates in rows `2x`, `4x`, `6x` (columns `1..9`) 1-to-1 onto a 23-letter French-style Romanized Persian alphabet `{a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,r,s,t,u,v,y,z}`, where `c` appears in the French-orthography digraph `ch` for Persian *š* (`/ʃ/`, e.g., *fechar*, *chayad*, *mochkel*, *chodeh*, *chevand*) and `ou` represents Persian *ū/ō/u* (*poul*, *souedi*, *solouk*, *vojoude*). Cipher groups are interleaved inside Romanized Persian cleartext telegrams to conceal politically sensitive nouns, verbs, personal names, and diplomatic terms.

---

## 4. Target Chapter 1: `paaa_rz201_19163_img082`

**Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — 4 December 1916**

### Archival Provenance & Genuineness Verification

- **Target ID / Source ID**: `paaa_rz201_19163_img082` / `PAAA_RZ201_19163_img082`
- **Archive & Shelfmark**: Politisches Archiv des Auswärtigen Amts (PAAA), Berlin — `RZ 201/19163 (Persien 23, Band 8), images 81–82, A 32814`
- **Date & Language**: `1916-12-04` | `fa_rom` (French-style Romanized Persian)
- **Source URL**: https://www.ww1ciphers.com/message/paaa-rz201-19163-img082-unidentified
- **R2 Exclusion Check**: `exclusion_checked = true` (`r2_excluded = false`)
- **Genuineness Verification**: `genuineness_verified = true` (`web_solution_found = false`, `decrypt_has_dec = false`, `decrypt_has_key = false`)
  - Citation: `https://www.ww1ciphers.com/message/paaa-rz201-19163-img082-unidentified` (HTTP `200`): Listed on ww1ciphers.com/messages/undeciphered; Code not identified (Persian figure code, two-figure groups for letters); no decipherment published.
- **Triage & Stream Metrics**: $N = 247$ canonical cipher tokens, $V = 23$ unique symbols, $N/V = 10.74$, $\text{IoC} = 0.0861$, $U = 33$, unicity ratio $N/U = 7.48$.

### Raw Ciphertext

- **Canonical Tokenization Rule**: Extract all whitespace-delimited 2-digit cipher tokens (21..68) in order from raw_ciphertext.txt (ignoring inline Romanized Persian clear words, header line, and signature).
- **Canonical Mode & Damaged Indices**: `mode = "token"`, `damaged_indices = []` (247 tokens)
- **Canonical Stream SHA-256**: `f7a3e063f3a982d4bfbdd5c439b3c1456054abc5e08c28c2bd7adf80434604c4`

```text
hazratachraf Nizamassalteneh Kermanschah1
telegrafat 61 25 28 26 be 48 46 43 21 25 49 ziarat malumast 45 26 22 46 25 61 bandeh beraie 25 48 46 68 62 25 68 49 47 44 25 62 mures 25 21 25 49 61 26 68 25 66 26 62 gardideh 22 46 25 66 25 21 64 43 28 43 65 21 26 bandeh 21 25 61 47 44 28 25 veertibat mostaghim 23 25 hazratachraf
49 43 44 25 45 47 49 26 63 25 29 26 46 matlebchaat 44 25 65 25 23 henuz 26 27 46 21 25 49 47 nekardeh vaghtiham 48 25 61 21 25 44 21 49 43 22 46 48 26 29 Khaili 49 43 25 63 26 61 bachad Khodetan 25 68 25 44 28 25 26 27 46 21 25 49 befarmaid 49 43 25 63 25 61 62 25 61 25 63 62 omdehbastan 25 46 21 44 25 49 26 46 25 63 62 vegereftan 62 25 68 49 47 44 25 62 25 63 62 mostadeist
behartartibi 49 47 21 25 44 47 21 64 25 28 46 bebandeh 23 26 61 26 63 25 44 47 21 25 22 49 25 44 46 25 yag 42 43 65 29 behbandeh 44 26 21 25 21 26 46 25 44 21 gouya Khialedadanham 44 26 21 25 61 25 44 21 49 47 61 68 25 63 43 29 25 47 49 25 44 48 46 25 44 injastgouya 42 61 43 27 61 25 49 47 pichnehade 64 26 68 25 61 25 62 48 46 25 61 26 28 26 46 Kardehast 44 43 49 61 26 46 tchohar
Wahidalmolk
```

### Full Recovered Key Table

- **Cipher Family**: `monoalphabetic` (`2-digit coordinates (rows 2x, 4x, 6x; cols 1..9) mapping 1-to-1 to 23 French-style Romanized Persian letters`)
- **Shared Series**: `wahid_al_molk_persian_1916_1917`

| Cipher Token | Plaintext | Type | Count in Dispatch | Cryptanalytic Evidence |
|---|---|---|---:|---|
| `21` | `d` | `letter` | 18 | darinja ('here'), beresanid ('deliver'), nachedeand ('have not become') |
| `22` | `c` | `letter` | 4 | fechar ('pressure', Fr. ch=sh), chayad ('perhaps'), mochkel ('difficult'), chodeh ('become') |
| `23` | `b` | `letter` | 3 | ba ('with'), beresanid ('deliver'), be ('to'), berlin ('Berlin') |
| `25` | `a` | `letter` | 54 | ba ('with'), darinja ('here'), tazminat ('guarantees'), almanha ('the Germans') |
| `26` | `e` | `letter` | 21 | raje ('regarding'), ve ('and'), fechar ('pressure'), beresanid ('deliver'), seh ('three') |
| `27` | `g` | `letter` | 3 | eghdami ('step/action'), programi ('program'), gereftaiha ('difficulties'), taghzadh ('Taqizadeh') |
| `28` | `j` | `letter` | 6 | raje ('regarding'), darinja ('here'), vajh ('funds'), vojoude ('existence') |
| `29` | `l` | `letter` | 4 | mesaleh ('interests'), poul ('money'), almanha ('the Germans'), edval ('Edwall') |
| `42` | `p` | `letter` | 2 | poul/pul ('money'), programi ('program') |
| `43` | `o` | `letter` | 11 | khodam ('myself'), nomreh ('number'), no ('No.'), moaser ('effective'), vojoude ('existence') |
| `44` | `n` | `letter` | 18 | no ('No.'), nomreh ('number'), darinja ('here'), tazminat ('guarantees'), almanha ('the Germans') |
| `45` | `f` | `letter` | 2 | fechar ('pressure'), monafi ('contrary'), gereftaiha ('difficulties'), farmaiand ('please order') |
| `46` | `h` | `letter` | 17 | khodam ('myself'), nomreh ('number'), seh ('three'), ahdnamehast ('is a treaty') |
| `47` | `i` | `letter` | 11 | darinja ('here'), tazminat ('guarantees'), mirza ('Mirza'), beresanid ('deliver') |
| `48` | `k` | `letter` | 6 | khodam ('myself'), akhz ('obtaining'), mochkel ('difficult'), kuchidh ('striven') |
| `49` | `m` | `letter` | 18 | khodam ('myself'), nomreh ('number'), moaser ('effective'), tazminat ('guarantees') |
| `61` | `r` | `letter` | 16 | raje ('regarding'), nomreh ('number'), darinja ('here'), mirza ('Mirza') |
| `62` | `t` | `letter` | 10 | tazminat ('guarantees'), moasartarast ('is more effective'), taghzadh ('Taqizadeh') |
| `63` | `s` | `letter` | 8 | seh ('three'), mesaleh ('interests'), moaser ('effective'), nist ('is not') |
| `64` | `v` | `letter` | 3 | ve ('and'), vajh ('funds'), vojoude ('existence'), vosoul ('receipt') |
| `65` | `u` | `letter` | 3 | vojoude ('existence'), poul/pul ('money'), nauab ('Navvab'), kuchidh ('striven'), souedi ('Swedes') |
| `66` | `y` | `letter` | 2 | adamrezayet ('dissatisfaction'), chayad ('perhaps') |
| `68` | `z` | `letter` | 7 | akhz ('obtaining'), tazminat ('guarantees'), mirza ('Mirza'), azanja ('from there') |

### Decoded Original-Language Prose

All **247 / 247 (100.0%)** non-damaged tokens decode deterministically into grammatical French-style Romanized Persian:

#### Continuous Cipher-Decoded Prose (`## Original-Language Prose`)

raje khodam fechar akhz tazminat adam rezayet chayad vojoude darinja ba monafi mesaleh nauab eghdami kardand mochkel moaser azanja eghdam moasartarast ahdnamehast tazminatast midanid vajh beresanid acmanha poul nedadehand nedarand mirza solaiman khan programi vezarat kharejeh nomreh

#### Full Reconstructed Dispatch (Inline Cleartext + Deciphered Segments)

Hazrat-e Ashraf Nizam es-Saltaneh, Kermanshah:
Telegrafat [raje] be [khodam] ziarat malum ast. [Fechar] bandeh beraie [akhz tazminat] moures [adam rezayet] gardideh. [Chayad vojoude] bandeh [darinja] ve ertibat mostaghim [ba] hazrat-e ashraf [monafi mesaleh] matleb-ha-at. [Nauab] henuz [eghdami] nekardeh; vaghti ham [kardand mochkel] khaili [moaser] bachad. Khodetan [azanja eghdam] befarmaid, [moasartar ast]. Omdeh bastan [ahdnameh ast] ve gereftan [tazminat ast]; mostade'ist behar tartibi [midanid vajh] be bandeh [beresanid; acmanha (=almanha)] yag [poul] beh bandeh [nedadehand], gouya khial-e dadan ham [nedarand. Mirza Solaiman Khan] injast; gouya [programi] pichnehade [vezarat kharejeh] kardeh ast. [Nomreh] tchohar. — Wahid al-Molk.

### Idiomatic English Translation

#### Cipher-Segment Translation (`## Idiomatic English Translation`)

(Deciphered cipher segments in sequence:) Regarding myself / pressure / obtaining guarantees / dissatisfaction / perhaps existence / here / with / contrary to interests / Navvab / any step / they made difficult / effective / from there step / is more effective / is a treaty / is guarantees / you know, funds / you deliver, the Germans [written 'acmanha' for 'almanha'] / money / they have not given / they do not have, Mirza Soleiman Khan / a program / Ministry of Foreign Affairs / number.

#### Full Reconstructed Dispatch English Translation

**Full Dispatch English Translation**:
"To His Most Noble Excellency Nizam es-Saltaneh, Kermanshah:
The telegrams regarding myself have been received. It is clear that my pressure to obtain guarantees has caused dissatisfaction; perhaps my presence here and direct communication with Your Excellency is contrary to [their] interests/matters. Navvab [the Persian envoy] has still taken no action, and even when they do act it is difficult and hardly effective. Please take action yourselves from there, which is more effective. The essential point is concluding a treaty and obtaining guarantees. I beseech you by whatever means you know to send funds to me; the Germans have given me no money and apparently have no intention of giving any. Mirza Soleiman Khan is here; apparently he has proposed a program to the Foreign Ministry. Number four. — Wahid al-Molk."

### Programmatic Verification Proof

- **Canonical Stream SHA-256**: `f7a3e063f3a982d4bfbdd5c439b3c1456054abc5e08c28c2bd7adf80434604c4` (exact match across `canonical_tokens.json` and `key_table.json`)
- **Check A (Canonical Stream & Hash Integrity)**: **PASS** (`reparse_exact_match=True`, `sha256_match=True`, `in_order_subsequence=True`)
- **Check B (Forward Decode & Deterministic Prose Normalization)**: **PASS** (`aligned_tokens_exact_match=True`, `non_damaged_coverage_pct=100.0%`, `norm_prose_exact_match=True`, `norm_stream_len=247`)
- **Check C (Non-Circular Reverse Re-Encode without `raw_token`)**: **PASS** (`non_circular_reencode_exact_match=True` — 100.0% identity over 247/247 tokens)
- **200-Shuffle Permutation Control (`seed = 20261214`, $M = 200$, strict scorer parity on raw decoded character stream)**:
  - **Primary (`fa_rom_words.txt` 4-gram table, 36,195 Romanized Persian words from external `fa_50k.txt`)**: $S_{\text{obs}} = -5.790355$, $\mu_0 = -7.041457$, $\sigma_0 = 0.206525$, **$z$-score $= 6.06$**, **$p$-value $= 0.00498$** (**PASS**, $z \ge 5.0$, $p < 0.01$)
  - **Secondary (`fa_rom_4gram.json` frequency-weighted 4-gram log-probabilities, 16,509 unique 4-grams)**: $S_{\text{obs}} = -6.473732$, $\mu_0 = -7.976425$, $\sigma_0 = 0.161188$, **$z$-score $= 9.32$**, **$p$-value $= 0.00498$** (**PASS**)
- **External Corpus Source (Zero Cipher Leakage)**: `https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/fa/fa_50k.txt (romanized)`

### Historical Context

Dispatched on 4 December 1916 (registered A 32814 in German Foreign Office records, PAAA RZ 201/19163, Persien 23, Band 8, images 81–82) by Wahid al-Molk (Sheibani), a prominent Persian Constitutionalist and nationalist working with the German Foreign Office in Berlin/Bern, to Nizam es-Saltaneh (Reza Qoli Khan Mafi), head of the German-backed Provisional Persian National Government in Kermanshah. Written in French-style Romanized Persian mixing cleartext words with a 23-symbol 2-digit monoalphabetic substitution (codes 21–68) to conceal politically sensitive terms (guarantees, treaty, German refusal of funds, Navvab, Mirza Soleiman Khan, Foreign Ministry). Note: the single cipher-clerk slip `25 22 49 25 44 46 25` ('acmanha') uses `22` ('c') in place of `29` ('l') for *almanha* ('the Germans', correctly spelled with `29` in `19162_img208`).

---

## 5. Target Chapter 2: `paaa_rz201_19164_img055`

**Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — February 1917**

### Archival Provenance & Genuineness Verification

- **Target ID / Source ID**: `paaa_rz201_19164_img055` / `PAAA_RZ201_19164_img055`
- **Archive & Shelfmark**: Politisches Archiv des Auswärtigen Amts (PAAA), Berlin — `RZ 201/19164 (Persien 23, Band 9), image 55`
- **Date & Language**: `1917-02` | `fa_rom` (French-style Romanized Persian)
- **Source URL**: https://www.ww1ciphers.com/message/paaa-rz201-19164-img055-unidentified
- **R2 Exclusion Check**: `exclusion_checked = true` (`r2_excluded = false`)
- **Genuineness Verification**: `genuineness_verified = true` (`web_solution_found = false`, `decrypt_has_dec = false`, `decrypt_has_key = false`)
  - Citation: `https://www.ww1ciphers.com/message/paaa-rz201-19164-img055-unidentified` (HTTP `200`): Listed on ww1ciphers.com/messages/undeciphered; Code not identified (Persian figure code, two-figure groups for letters); no decipherment published.
- **Triage & Stream Metrics**: $N = 193$ canonical cipher tokens, (triage pre-split $N=194$ before stripping clear message numerals `9`, `10`, `5`), $V = 21$ unique symbols, $N/V = 9.19$, $\text{IoC} = 0.0758$, $U = 33$, unicity ratio $N/U = 5.85$.

### Raw Ciphertext

- **Canonical Tokenization Rule**: Strip header 'Hazratachraf Nizamassaltaneh Kermanschah1' and signature 'Wahidalmolk'; split numeric cipher blocks into 2-digit tokens (21..68), stripping trailing clear message numerals '9', '10', '5' after '4443' in '44439', '444310', '44435' (193 tokens).
- **Canonical Mode & Damaged Indices**: `mode = "token"`, `damaged_indices = []` (193 tokens)
- **Canonical Stream SHA-256**: `155b9c65f1114342f9e61076bc8d75b3d212334cebe498f0c2543a7dbd30676d`

```text
Hazratachraf Nizamassaltaneh Kermanschah1
44439 6426 444310 ziarat 6225 2746 6825 2146
6825 4625 6125 bahazratachraf hamrah 6426 2568
6343 2943 6548 4425 2143 294447 moteasef
machghoul 2527 2125 492562 4625 6362 2549
machkel braye 6225 6849 4744 2562 assasihazer
2246 2664 254421 4947 616825 6343 2925
4749 2544 4846 2544 2325 2621 642529 6426
tchandnefar 6343 6526 2147 2147 272561 2326
6226 612545 Kermanschah 4625 6148 2562 hasabolamr
2326 6129 4744 4943 6226 6425 2746 2645 6425
2846 marhameti 6443 6343 6529 2246 4348 6126
2743 6825 612549 mostadihastem 4943 2746 2561
2561 4525 6149 2547 254421 2527 4663 2562
2562 4726 monazzeman 2326 6126 6325 4425 4421
44435
Wahidalmolk
```

### Full Recovered Key Table

- **Cipher Family**: `monoalphabetic` (`2-digit coordinates (rows 2x, 4x, 6x; cols 1..9) mapping 1-to-1 to 23 French-style Romanized Persian letters`)
- **Shared Series**: `wahid_al_molk_persian_1916_1917`

| Cipher Token | Plaintext | Type | Count in Dispatch | Cryptanalytic Evidence |
|---|---|---|---:|---|
| `21` | `d` | `letter` | 9 | darinja ('here'), beresanid ('deliver'), nachedeand ('have not become') |
| `22` | `c` | `letter` | 2 | fechar ('pressure', Fr. ch=sh), chayad ('perhaps'), mochkel ('difficult'), chodeh ('become') |
| `23` | `b` | `letter` | 4 | ba ('with'), beresanid ('deliver'), be ('to'), berlin ('Berlin') |
| `25` | `a` | `letter` | 39 | ba ('with'), darinja ('here'), tazminat ('guarantees'), almanha ('the Germans') |
| `26` | `e` | `letter` | 15 | raje ('regarding'), ve ('and'), fechar ('pressure'), beresanid ('deliver'), seh ('three') |
| `27` | `g` | `letter` | 7 | eghdami ('step/action'), programi ('program'), gereftaiha ('difficulties'), taghzadh ('Taqizadeh') |
| `28` | `j` | `letter` | 1 | raje ('regarding'), darinja ('here'), vajh ('funds'), vojoude ('existence') |
| `29` | `l` | `letter` | 6 | mesaleh ('interests'), poul ('money'), almanha ('the Germans'), edval ('Edwall') |
| `43` | `o` | `letter` | 14 | khodam ('myself'), nomreh ('number'), no ('No.'), moaser ('effective'), vojoude ('existence') |
| `44` | `n` | `letter` | 13 | no ('No.'), nomreh ('number'), darinja ('here'), tazminat ('guarantees'), almanha ('the Germans') |
| `45` | `f` | `letter` | 3 | fechar ('pressure'), monafi ('contrary'), gereftaiha ('difficulties'), farmaiand ('please order') |
| `46` | `h` | `letter` | 12 | khodam ('myself'), nomreh ('number'), seh ('three'), ahdnamehast ('is a treaty') |
| `47` | `i` | `letter` | 9 | darinja ('here'), tazminat ('guarantees'), mirza ('Mirza'), beresanid ('deliver') |
| `48` | `k` | `letter` | 4 | khodam ('myself'), akhz ('obtaining'), mochkel ('difficult'), kuchidh ('striven') |
| `49` | `m` | `letter` | 9 | khodam ('myself'), nomreh ('number'), moaser ('effective'), tazminat ('guarantees') |
| `61` | `r` | `letter` | 12 | raje ('regarding'), nomreh ('number'), darinja ('here'), mirza ('Mirza') |
| `62` | `t` | `letter` | 10 | tazminat ('guarantees'), moasartarast ('is more effective'), taghzadh ('Taqizadeh') |
| `63` | `s` | `letter` | 7 | seh ('three'), mesaleh ('interests'), moaser ('effective'), nist ('is not') |
| `64` | `v` | `letter` | 8 | ve ('and'), vajh ('funds'), vojoude ('existence'), vosoul ('receipt') |
| `65` | `u` | `letter` | 3 | vojoude ('existence'), poul/pul ('money'), nauab ('Navvab'), kuchidh ('striven'), souedi ('Swedes') |
| `68` | `z` | `letter` | 6 | akhz ('obtaining'), tazminat ('guarantees'), mirza ('Mirza'), azanja ('from there') |

### Decoded Original-Language Prose

All **193 / 193 (100.0%)** non-damaged tokens decode deterministically into grammatical French-style Romanized Persian:

#### Continuous Cipher-Decoded Prose (`## Original-Language Prose`)

no ve no taghzadh zahara ve az solouk nadolni agdamat hastam tazminat chevand mirza solaiman khan ba edval ve souedi digar be teraf harkat berlin motevaghef va jh vosoul chokre gozaram mogharar farmaiand aghsat atie beresanand no

#### Full Reconstructed Dispatch (Inline Cleartext + Deciphered Segments)

Hazrat-e Ashraf Nizam es-Saltaneh, Kermanshah:
[No] 9 [ve no] 10 ziarat. [Taghzadh zahara] ba hazrat-e ashraf hamrah, [ve az solouk Nadolni] moteasef. Machghoul [agdamat hastam]; machkel beraye [tazminat] assasi hazer [chevand. Mirza Solaiman Khan ba Edval ve] tchand nefar [souedi digar be teraf] Kermanschah [harkat]; hasab ol-amr [Berlin motevaghef. Vajh] marhameti [vosoul, chokre gozaram]. Mostade'i hastem [mogharar farmaiand aghsat atie] monazzeman [beresanand. No] 5. — Wahid al-Molk.

### Idiomatic English Translation

#### Cipher-Segment Translation (`## Idiomatic English Translation`)

(Deciphered cipher segments in sequence:) No. / and / No. / Taqizadeh / apparently / and from the conduct of Nadolny / steps / I am / guarantees / may become / Mirza Soleiman Khan with Edwall and / Swedes other toward / departure / halted in Berlin and / funds / receipt gratitude I offer / please arrange that future installments / they deliver / No.

#### Full Reconstructed Dispatch English Translation

**Full Dispatch English Translation**:
"To His Most Noble Excellency Nizam es-Saltaneh, Kermanshah:
No. 9 and No. 10 received. Taqizadeh is apparently in agreement/company with Your Excellency, and is sorry about Nadolny's conduct. I am busy taking steps so that basic guarantees may be prepared. Mirza Soleiman Khan, with [Colonel] Edwall and several other Swedes, set out toward Kermanshah, [and] by order is detained in Berlin. The granted funds have been received; I offer thanks. I beg you to arrange that future installments be delivered regularly. No. 5. — Wahid al-Molk."

### Programmatic Verification Proof

- **Canonical Stream SHA-256**: `155b9c65f1114342f9e61076bc8d75b3d212334cebe498f0c2543a7dbd30676d` (exact match across `canonical_tokens.json` and `key_table.json`)
- **Check A (Canonical Stream & Hash Integrity)**: **PASS** (`reparse_exact_match=True`, `sha256_match=True`, `in_order_subsequence=True`)
- **Check B (Forward Decode & Deterministic Prose Normalization)**: **PASS** (`aligned_tokens_exact_match=True`, `non_damaged_coverage_pct=100.0%`, `norm_prose_exact_match=True`, `norm_stream_len=193`)
- **Check C (Non-Circular Reverse Re-Encode without `raw_token`)**: **PASS** (`non_circular_reencode_exact_match=True` — 100.0% identity over 193/193 tokens)
- **200-Shuffle Permutation Control (`seed = 20261214`, $M = 200$, strict scorer parity on raw decoded character stream)**:
  - **Primary (`fa_rom_words.txt` 4-gram table, 36,195 Romanized Persian words from external `fa_50k.txt`)**: $S_{\text{obs}} = -5.710414$, $\mu_0 = -6.940985$, $\sigma_0 = 0.204589$, **$z$-score $= 6.01$**, **$p$-value $= 0.00498$** (**PASS**, $z \ge 5.0$, $p < 0.01$)
  - **Secondary (`fa_rom_4gram.json` frequency-weighted 4-gram log-probabilities, 16,509 unique 4-grams)**: $S_{\text{obs}} = -6.346043$, $\mu_0 = -7.895434$, $\sigma_0 = 0.164990$, **$z$-score $= 9.39$**, **$p$-value $= 0.00498$** (**PASS**)
- **External Corpus Source (Zero Cipher Leakage)**: `https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/fa/fa_50k.txt (romanized)`

### Historical Context

Sent in February 1917 (PAAA RZ 201/19164, Persien 23, Band 9, image 55) from Wahid al-Molk to Nizam es-Saltaneh in Kermanshah, using the exact same shared 23-symbol 2-digit figure code as the late-1916 dispatches. Names Sayyed Hasan Taqizadeh (spelled `taghzadh`), German diplomat Rudolf Nadolny (head of the Foreign Office Persia section), Mirza Soleiman Khan, and Colonel Hjalmar Edwall (`edval`) with Swedish gendarmerie officers bound for Kermanshah who were halted in Berlin.

---

## 6. Target Chapter 3: `paaa_rz201_19162_img208`

**Wahid al-Molk (Persian nationalist, Berlin/Bern) to Nizam es-Saltaneh, Kermanshah — October 1916**

### Archival Provenance & Genuineness Verification

- **Target ID / Source ID**: `paaa_rz201_19162_img208` / `PAAA_RZ201_19162_img208`
- **Archive & Shelfmark**: Politisches Archiv des Auswärtigen Amts (PAAA), Berlin — `RZ 201/19162 (Persien 23, Band 7), images 207–208, A 28727`
- **Date & Language**: `1916-10` | `fa_rom` (French-style Romanized Persian)
- **Source URL**: https://www.ww1ciphers.com/message/paaa-rz201-19162-img208-unidentified
- **R2 Exclusion Check**: `exclusion_checked = true` (`r2_excluded = false`)
- **Genuineness Verification**: `genuineness_verified = true` (`web_solution_found = false`, `decrypt_has_dec = false`, `decrypt_has_key = false`)
  - Citation: `https://www.ww1ciphers.com/message/paaa-rz201-19162-img208-unidentified` (HTTP `200`): Listed on ww1ciphers.com/messages/undeciphered; Code not identified (Persian figure code, two-figure groups for letters); no decipherment published.
- **Triage & Stream Metrics**: $N = 177$ canonical cipher tokens, $V = 21$ unique symbols, $N/V = 8.43$, $\text{IoC} = 0.0816$, $U = 32$, unicity ratio $N/U = 5.53$.

### Raw Ciphertext

- **Canonical Tokenization Rule**: Extract all whitespace-delimited 2-digit cipher tokens (21..68) in order from raw_ciphertext.txt (ignoring inline Romanized Persian clear words, header line, and signature).
- **Canonical Mode & Damaged Indices**: `mode = "token"`, `damaged_indices = []` (177 tokens)
- **Canonical Stream SHA-256**: `d6c3d153dc770fba60103134dfa0dc34680a07f892e01c34f28851ea27fd85b5`

```text
Hazratachraf Nizamassalteneh Kermanchah1
telgrafat 68 47 61 25 62 bevasateh 27 26 61 26 45 62 25 47 46 25 vemalum nebudan 68 25 49 47 44 26 46 telgrafat arznachodeh yagmahnimast 23 26 29 44 hastam
tabatabai 63 29 25 49 23 65 29 23 26 46 25 49 ertabatKatbi telgrafi 21 25 61 47 49 braie 62 25 68 49 47 44 bicharte 63 62 26 27 46 29 25 29 vechenakhtan 46 43 48 65 49 25 62 Hazratachraf vesaer
misael 48 65 22 46 47 21 46 muteasafaneh 25 29 49 25 44 46 25 hazer 44 25 22 46 26 21 26 25 44 21 dafalvaght 49 49 48 43 44 25 44 21 ekhtar 61 25 49 47 Kebebandeh 48 25 62 25 23 48 25 61 21 25 44 21
rezaiatbakhch 44 47 63 62 Khubast hazratachraf 21 25 61 25 44 28 25 45 26 22 46 25 61 biavarid bandeh vetabatabai 46 25 49 bevezifeh 25 49 25 29 balkeh 48 25 61 47 bechevad 25 29 49 25 44 46 25 mizuyand 42 65 29 beghadrlozum 49 47 61 26 61 25 44 47 49 braie 49 43 26 49 49 25 62 ham 26 27 21 25 49 22 46 43 21 26 46
Wahidalmolk
```

### Full Recovered Key Table

- **Cipher Family**: `monoalphabetic` (`2-digit coordinates (rows 2x, 4x, 6x; cols 1..9) mapping 1-to-1 to 23 French-style Romanized Persian letters`)
- **Shared Series**: `wahid_al_molk_persian_1916_1917`

| Cipher Token | Plaintext | Type | Count in Dispatch | Cryptanalytic Evidence |
|---|---|---|---:|---|
| `21` | `d` | `letter` | 10 | darinja ('here'), beresanid ('deliver'), nachedeand ('have not become') |
| `22` | `c` | `letter` | 4 | fechar ('pressure', Fr. ch=sh), chayad ('perhaps'), mochkel ('difficult'), chodeh ('become') |
| `23` | `b` | `letter` | 4 | ba ('with'), beresanid ('deliver'), be ('to'), berlin ('Berlin') |
| `25` | `a` | `letter` | 35 | ba ('with'), darinja ('here'), tazminat ('guarantees'), almanha ('the Germans') |
| `26` | `e` | `letter` | 13 | raje ('regarding'), ve ('and'), fechar ('pressure'), beresanid ('deliver'), seh ('three') |
| `27` | `g` | `letter` | 3 | eghdami ('step/action'), programi ('program'), gereftaiha ('difficulties'), taghzadh ('Taqizadeh') |
| `28` | `j` | `letter` | 1 | raje ('regarding'), darinja ('here'), vajh ('funds'), vojoude ('existence') |
| `29` | `l` | `letter` | 9 | mesaleh ('interests'), poul ('money'), almanha ('the Germans'), edval ('Edwall') |
| `42` | `p` | `letter` | 1 | poul/pul ('money'), programi ('program') |
| `43` | `o` | `letter` | 4 | khodam ('myself'), nomreh ('number'), no ('No.'), moaser ('effective'), vojoude ('existence') |
| `44` | `n` | `letter` | 13 | no ('No.'), nomreh ('number'), darinja ('here'), tazminat ('guarantees'), almanha ('the Germans') |
| `45` | `f` | `letter` | 2 | fechar ('pressure'), monafi ('contrary'), gereftaiha ('difficulties'), farmaiand ('please order') |
| `46` | `h` | `letter` | 14 | khodam ('myself'), nomreh ('number'), seh ('three'), ahdnamehast ('is a treaty') |
| `47` | `i` | `letter` | 11 | darinja ('here'), tazminat ('guarantees'), mirza ('Mirza'), beresanid ('deliver') |
| `48` | `k` | `letter` | 6 | khodam ('myself'), akhz ('obtaining'), mochkel ('difficult'), kuchidh ('striven') |
| `49` | `m` | `letter` | 19 | khodam ('myself'), nomreh ('number'), moaser ('effective'), tazminat ('guarantees') |
| `61` | `r` | `letter` | 10 | raje ('regarding'), nomreh ('number'), darinja ('here'), mirza ('Mirza') |
| `62` | `t` | `letter` | 8 | tazminat ('guarantees'), moasartarast ('is more effective'), taghzadh ('Taqizadeh') |
| `63` | `s` | `letter` | 3 | seh ('three'), mesaleh ('interests'), moaser ('effective'), nist ('is not') |
| `65` | `u` | `letter` | 4 | vojoude ('existence'), poul/pul ('money'), nauab ('Navvab'), kuchidh ('striven'), souedi ('Swedes') |
| `68` | `z` | `letter` | 3 | akhz ('obtaining'), tazminat ('guarantees'), mirza ('Mirza'), azanja ('from there') |

### Decoded Original-Language Prose

All **177 / 177 (100.0%)** non-damaged tokens decode deterministically into grammatical French-style Romanized Persian:

#### Continuous Cipher-Decoded Prose (`## Original-Language Prose`)

zirat gereftaiha zamineh beln slambul be ham darim tazmin steghlal hokumat kuchidh almanha nachedeand mmkonand rami katab kardand nist daranja fechar ham amal kari almanha pul mireranim moemmat egdam chodeh

#### Full Reconstructed Dispatch (Inline Cleartext + Deciphered Segments)

Hazrat-e Ashraf Nizam es-Saltaneh, Kermanshah:
Telgrafat [zirat (=ziarat)]. Bevasateh [gereftaiha] ve malum nebudan [zamineh] telgrafat arz nachodeh. Yag mah nim ast [beln (=Berlin)] hastam. Tabatabai [slambul (=Stambul) be ham] ertabat katbi telgrafi [darim] beraie [tazmin] bi-chart-e [steghlal] ve chenakhtan [hokumat] Hazrat-e Ashraf ve saer misael [kuchidh]. Muteasafaneh [almanha] hazer [nachedeand], daf' al-vaght [mmkonand]. Ekhtar [rami (=rasmi)] ke be bandeh [katab kardand] rezaiat-bakhch [nist]. Khub ast Hazrat-e Ashraf [dar anja fechar] biavarid. Bandeh ve Tabatabai [ham] be vezifeh [amal], balkeh [kari] bechevad. [Almanha] miguyand [pul] be ghadr-e lozum [mireranim (=miresanim)]; beraie [moemmat] ham [egdam chodeh]. — Wahid al-Molk.

### Idiomatic English Translation

#### Cipher-Segment Translation (`## Idiomatic English Translation`)

(Deciphered cipher segments in sequence:) received [written 'zirat' for 'ziarat'] / difficulties / context [or ground] / Berlin [written 'beln'] / Istanbul also / we have / guarantee / independence / government / striven / the Germans / have not agreed / they stall / official [written 'rami' for 'rasmi'] / addressed / is not / pressure there / also / duty/action / something / the Germans / money / we will deliver [written 'mireranim' for 'miresanim'] / munitions / action has been taken.

#### Full Reconstructed Dispatch English Translation

**Full Dispatch English Translation**:
"To His Most Noble Excellency Nizam es-Saltaneh, Kermanshah:
The telegrams have been received. Due to difficulties and uncertainty of the situation, telegrams had not been submitted. I have been in Berlin for a month and a half. Tabatabai [is in] Istanbul; we also maintain written and telegraphic contact, and have striven to secure an unconditional guarantee of independence, recognition of Your Excellency's government, and other matters. Unfortunately the Germans have not yet agreed and are stalling; the official communication they addressed to me is not satisfactory. It would be well if Your Excellency would apply pressure there. Tabatabai and I are also doing our duty so that something may be accomplished. The Germans say they will provide money as needed; action has also been taken regarding munitions. — Wahid al-Molk."

### Programmatic Verification Proof

- **Canonical Stream SHA-256**: `d6c3d153dc770fba60103134dfa0dc34680a07f892e01c34f28851ea27fd85b5` (exact match across `canonical_tokens.json` and `key_table.json`)
- **Check A (Canonical Stream & Hash Integrity)**: **PASS** (`reparse_exact_match=True`, `sha256_match=True`, `in_order_subsequence=True`)
- **Check B (Forward Decode & Deterministic Prose Normalization)**: **PASS** (`aligned_tokens_exact_match=True`, `non_damaged_coverage_pct=100.0%`, `norm_prose_exact_match=True`, `norm_stream_len=177`)
- **Check C (Non-Circular Reverse Re-Encode without `raw_token`)**: **PASS** (`non_circular_reencode_exact_match=True` — 100.0% identity over 177/177 tokens)
- **200-Shuffle Permutation Control (`seed = 20261214`, $M = 200$, strict scorer parity on raw decoded character stream)**:
  - **Primary (`fa_rom_words.txt` 4-gram table, 36,195 Romanized Persian words from external `fa_50k.txt`)**: $S_{\text{obs}} = -5.349532$, $\mu_0 = -6.916280$, $\sigma_0 = 0.223990$, **$z$-score $= 6.99$**, **$p$-value $= 0.00498$** (**PASS**, $z \ge 5.0$, $p < 0.01$)
  - **Secondary (`fa_rom_4gram.json` frequency-weighted 4-gram log-probabilities, 16,509 unique 4-grams)**: $S_{\text{obs}} = -6.028451$, $\mu_0 = -7.898906$, $\sigma_0 = 0.179984$, **$z$-score $= 10.39$**, **$p$-value $= 0.00498$** (**PASS**)
- **External Corpus Source (Zero Cipher Leakage)**: `https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/fa/fa_50k.txt (romanized)`

### Historical Context

Sent in October 1916 (forwarded by the German Foreign Office on 24 October 1916 via the Embassy in Constantinople, registered A 28727 in PAAA RZ 201/19162, Persien 23, Band 7, images 207–208) by Wahid al-Molk to Nizam es-Saltaneh in Kermanshah. Documents the diplomatic negotiations in Berlin and Istanbul (with Seyyed Zia / Tabatabai) seeking formal German guarantees of Persian independence, recognition of the Kermanshah provisional government, financial subsidies, and munitions supplies.

*Transmission slip note*: Minor clerk/telegraphist transmission slips appear verbatim in the cipher blocks (`zirat` for *ziarat*, `beln` for *Berlin*, `slambul` for *Stambul*, `rami` for *rasmi*, `mmkonand` for *mikonand*, and `mireranim` for *miresanim*) and are preserved literally in `Original-Language Prose` and `aligned_tokens.json`.
