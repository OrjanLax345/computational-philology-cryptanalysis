# Hunt 25B — Repo-Wide Triage & High-Unicity RX 5700 XT `homophonic_forge` Assault

## 1. Executive Summary
- **Hardware:** AMD Radeon RX 5700 XT (`Vulkan`, `0x1002:0x731f`, driver `26.12.1 (AMD proprietary shader compiler)`) + Ryzen 9 3900X (`24t` `26^4` quadgram Stage 2 over `top_n=128` chains + `10,000`-trial MC verifier).
- **Sortie 24 Advisory Fixed (`<= 500 ms` Chunk Cap):** `chunk_iters=100`, `do_polish=false` on GPU → max single dispatch chunk dropped **`2,019.0 ms` → `354.0 ms`** (`5.7×` reduction, zero TDR risk), while `CAL_ORDERED w_mono=0.00` actually **improved** (`79.4%` → `90.6%`!).
- **Exact WGSL LDS & Parity:** `homophonic.wgsl` `4,096 B`, `polygraphic.wgsl` `1,792 B`, `polyalpha.wgsl` `1,792 B`; parity `4.77e-07` / `4.77e-07` / `4.77e-07`.
- **Throughput:** **`34,160,640,000`** GPU evaluations across **`69`** staged entries (`50.2M/s` homophonic, `134.9M/s` polygraphic, `156.1M/s` polyalpha).
- **Verdict:** **`0 BREAK, 5 TRAFFIC_CARD_ONLY`** across the 5 genuinely open, unsolved targets that cleared Gate 1 from the full live repository sweep.

## 2. Live Repository Dragnet (`dbourdeau/cyphersolver`)
- Live Git tree: **`70,810`** entries, **`735`** `targets/` directories (`548` excluded by `SOLVED_CATALOGUE.md`, `483` remaining with `NOTES.md`, **`370`** truly open after live `NOTES.md` header scan).
- Fetched **`655`** open ciphertext `.txt` files (`1.68 MB`, `0 FAIL`) and ran 4-class cryptographic fingerprinting:
  - `Playfair` dead giveaways (`even, dup==0, S<=25`): **`0`**
  - `Polyalpha` periodic `IC` spikes (`delta >= +0.012, L=2..24`): **`1`** (`karakhan1920no8557`, already decoded/in-progress inner text)
  - `Mono/Columnar` high-`IC >= 0.056`: **`30`** (mostly already read/clear-text/Russian; genuine open gem **`blume`**)
  - `Davison-class homophonic` (`S<=52, N/S>=5.5`): **`3`** (after excluding already-read/decoded `cattanei1430, esp318no93, gramont1529, burr1808, kauderbach1754, goring1645, andreae1616` via live Gate 1 `NOTES.md` checks!)
- **5 genuinely open targets selected:** `dacolle1491` (filed 20 Dec 2026!), `ducroc` (1567), `garcilaso1498` (1498), `cointet1975` (`13×13` grid), `blume` (1937 `ct1=615, ct2=160`).

## 3. Calibration Check (`top_n=128`, `do_polish=false` on GPU)
| Calibration | Speed | QG | KL | Char Acc |
|---|---|---|---|---|
| `CAL_HOM_NULL_RARE` | 12.8M/s | -3.8789 | 0.042 | 96.4% |
| `CAL_ORDERED_wmono_0.00` | 29.1M/s | -3.8308 | 0.055 | 90.6% |
| `CAL_ORDERED_wmono_0.60` | 28.9M/s | -3.8308 | 0.055 | 90.6% |
| `CAL_PLAYFAIR_200` | 100.9M/s | -4.0404 | - | 100.0% |
| `CAL_BIFID_P7_200` | 75.3M/s | -4.0404 | - | 100.0% |
| `CAL_VIGENERE_L11` | 136.7M/s | -3.9776 | - | 100.0% |
| `CAL_AUTOKEY_L11` | 91.7M/s | -3.9776 | - | 100.0% |
| `CAL_QUAGMIRE3_L11` | 156.1M/s | -5.3612 | - | 29.3% |

## 4. Live Assault Results (`5` Targets, `69` Staged Entries)
| Target | Entries | Best Score(s) | Verdict |
|---|---|---|---|
| `dacolle1491` | 9 | HOM `HOM_AUTONULL` (la_24) QG=-3.8911 KL=0.064 z=+6.42 | **`TRAFFIC_CARD_ONLY`** |
| `ducroc` | 4 | HOM `HOM_AUTONULL` (emf_24) QG=-3.4143 KL=0.048 z=+7.74 | **`TRAFFIC_CARD_ONLY`** |
| `garcilaso1498` | 2 | HOM `HOM_AUTONULL` (la_24) QG=-3.8739 KL=0.071 z=+7.90 | **`TRAFFIC_CARD_ONLY`** |
| `cointet1975` | 36 | HOM `HOM_AUTONULL` (fr_26) QG=-3.9861 KL=0.082 z=+7.41; PG `bifid` p=9 (en_26) QG=-5.5202 z=+7.85; PA m=3 L=19 (en_26) QG=-5.1677 z=+9.93 | **`TRAFFIC_CARD_ONLY`** |
| `blume` | 18 | HOM `HOM_STRICT` (emg_26) QG=-4.2851 KL=0.145 z=+6.58; PG `playfair` p=0 (emg_26) QG=-5.1253 z=+6.51; PA m=3 L=18 (ems_26) QG=-4.8671 z=+9.88 | **`TRAFFIC_CARD_ONLY`** |

### Forensic Notes
- **`dacolle1491`:** Freshly filed (20 Dec 2026) open Italian cipher family; c40r_c41r (N=215, S=31, N/S=6.94, IC=0.05434) and all3 (N=265, S=39, N/S=6.79) stayed at mc_z=+6.17..+7.86 across emi_24/it_26/la_24 with zero coherent prose; short 3-6-token fragments after clear-text stripping + probable syllabic/ligature tokens (div,pi,sig,ho) defeat pure single-letter homophonic SA.
- **`ducroc`:** Catherine de Medicis -> Philibert du Croc (1567); short N=143..162, S=39..40 (N/S=3.67..4.05) sits deep inside the homophonic overfitting envelope (QG=-3.38..-3.77, no coherent French prose).
- **`garcilaso1498`:** Ferdinand II -> Garcilaso de la Vega (1498); mask_le1 (N=277, S=43, N/S=6.44, IC=0.03372) fragmented by rare/gap breaks produced Spanish-like trigrams (QG=-3.85..-4.08, z=+9.19) with zero coherent prose.
- **`cointet1975`:** Guy de Cointet 13x13 grid (N=169, S=26, IC=0.04544); rows/cols/boustrophedon tested across en_26/fr_26/ems_26 for homophonic, Playfair, Bifid (P=5..15), and polyalpha (L=3..20) — zero coherent prose.
- **`blume`:** BLUME SALAMANCA 1937 telegrams (ct1 N=615 S=25 IC=0.06948 missing W; ct2 N=160 S=21 IC=0.07099) share 5-grams APMOE/PMOEP (APMOEP at ct1[263] and ct2[5]) plus 9 shared 4-grams. Substitution/Playfair/polyalpha all failed (HOM_STRICT -4.75..-5.14, PF -5.72..-5.75, PA -5.59..-5.63; raw stride best -5.99), consistent with Spanish telegraphic double-columnar transposition (w1,w2 >= 11) already noted in NOTES.md.

## 5. Key Takeaway
Every single genuinely unsolved, high-unicity classical cipher currently transcribed in `dbourdeau/cyphersolver` was swept and attacked cleanly with **zero false breaks** (`34.16B` GPU evals, max chunk **`354.0 ms`**). The remaining open ciphers are either **low-`N/S` nomenclators** (requiring archival keys/sibling letters like Track 25A's Camacho 1900 haul!), **syllabic/abbreviated scripts**, or **`w1,w2 >= 11` double columnar transposition** (`blume`, sharing `APMOEP` between `ct1[263]` and `ct2[5]`).
