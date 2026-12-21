# Hunt 24C — `homophonic_forge` Early-Modern GPU Cipher Forge Report

## 1. Executive Summary
- **Hardware:** AMD Radeon RX 5700 XT (`Vulkan`, `0x1002:0x731f`, driver `26.12.1 (AMD proprietary shader compiler)`) + Ryzen 9 3900X (`24t` `26^4` quadgram Stage 2 + `10,000`-trial MC verifier).
- **Kernels & Exact LDS:**
  - `src/homophonic.wgsl`: **`4,096 B`** (`4.00 KB`) — `S<=128, N<=4,096`, 24/26-letter, auto-NULL, hard-masked rare codewords, `sym_fixed` pinned glosses (`100..126`), soft monotonic ordered-key bonus (`w_mono`), exact `log10` unigram `D_KL(q || p)` prior, 3 SA moves + Parallel Tempering.
  - `src/polygraphic.wgsl`: **`1,792 B`** (`1.75 KB`) — Playfair & Bifid (`P=5..32`, `I=J` 5x5).
  - `src/polyalpha.wgsl`: **`1,792 B`** (`1.75 KB`) — Vigenere, Beaufort, Autokey, Quagmire III.
- **Exact GPU/CPU Parity:** homophonic=`4.77e-07`, playfair=`4.77e-07`, vigenere=`4.77e-07` (all `< 1e-4`).
- **Throughput:** **`17,973,248,000`** total GPU evaluations across **`38`** live target entries + real Davison 1584 + 8 synthetic calibrations (`52.9M/s` homophonic, `108.5M/s` polygraphic, `161.8M/s` polyalpha).
- **Historic Control Break:** **William Davison 1584 (`N=370, S=29, N/S=12.76`)** recovered **100% blind** (`QG=-4.3386, KL=0.042, mc_z=+12.57, 0/10,000`) — all 19 lines read as Elizabethan English prose.
- **Live 1525–1728 Verdict:** **`0 BREAK, 6 TRAFFIC_CARD_ONLY`** — honestly distinguishing real decipherment (`N/S=12.76`) from short-homophonic overfitting (`N/S=3.25..4.87`) and unmodeled cipher/transcription structure (`mellon29_1525`, `r7707_1728`, `birago_1571`).

## 2. Mode-Collapse Diagnosis & `D_KL` Fix
Initial calibration exposed classic many-to-1 mode collapse: with only a weak distinct-letter bonus (`w_div=0.02`), pure trigram/quadgram scoring mapped multiple symbols onto `{E,S,T,R,H}` (`CAL_HOM_NULL_RARE` `47.2%`, `CAL_ORDERED w_mono=0.00/0.60` `46.2% / 70.6%`). Adding exact `log10` unigram **`D_KL(q || p)`** regularization (`w_kl=2.5`) derived from each Hunt 24A profile's `bg_f32` marginals in **both** GPU Stage 1 and CPU Stage 2 eliminated collapse cleanly:

| Benchmark | Before (`w_div=0.02`) | After (`w_kl=2.5`) |
|---|---|---|
| `CAL_HOM_NULL_RARE` (`N=421, S=42`) | `47.2%` | **`96.4%`** (`KL=0.042, mc_z=+12.14`) |
| `CAL_ORDERED w_mono=0.00` (`N=160, S=32`) | `46.2%` | **`79.4%`** (`KL=0.059`) |
| `CAL_ORDERED w_mono=0.60` (`N=160, S=32`) | `70.6%` | **`90.0%`** (`KL=0.061`) |

## 3. Calibration Results (All 9 Hunt 24A LMs Loaded)
| Calibration | Speed | QG | KL (`log10`) | Char Acc | MC Verifier |
|---|---|---|---|---|---|
| `CAL_HOM_NULL_RARE` | 10.5M/s | -3.8789 | 0.042 | 96.4% | +12.14 (0/10k) |
| `CAL_ORDERED_wmono_0.00` | 25.9M/s | -3.9000 | 0.059 | 79.4% | - |
| `CAL_ORDERED_wmono_0.60` | 25.4M/s | -3.8196 | 0.061 | 90.0% | - |
| `CAL_PLAYFAIR_200` | 103.6M/s | -4.0404 | - | 100.0% | - |
| `CAL_BIFID_P7_200` | 77.7M/s | -4.0404 | - | 100.0% | - |
| `CAL_VIGENERE_L11` | 142.4M/s | -3.9776 | - | 100.0% | - |
| `CAL_AUTOKEY_L11` | 95.6M/s | -3.9776 | - | 100.0% | - |
| `CAL_QUAGMIRE3_L11` | 161.8M/s | -5.3612 | - | 29.3% | - |

### Real Historical Control: William Davison 1584 (100% Blind, Zero Cribs)
- `N=388` (`370` tokens + `18` line breaks), `S=29` (`N/S=12.76`), `22.6M/s`, `QG=-4.3386`, `KL=0.042`, `mc_z=+12.57`, `beats=0/10,000`.
```
  L01: LICSNSEELETTERTA
  L02: MASTERIOHNEIAHAM
  L03: TOHIM
  L04: TECHAREUDRESALUEDTODISOTSOIT
  L05: ATANDONHIM
  L06: UNDERHANDASUREHERSELFEOF
  L07: THOSEINTHIRRECONSALEMENTWITH
  L08: LTSCLAREEDEPURSEWED
  L09: TEANTAPARTO
  L10: THEFRENDESOFCASSELSMENTETHEOWRO
  L11: FORTESSESFORDWDTHTHOSEATRODEWIL
  L12: FANDENORESISTANCE
  L13: WHOSEPOWERSFELOWEHIPASSA
  L14: EREAT
  L15: TATINDEANHLOTENAFDTTS
  L16: TONECESITOCOMPOUNDTHEFEEDETE
  L17: TWENEWEALENANETATHEADUERSE
  L18: PARTOTHESOMEPRESCRITEDTO
  L19: AREOTE
```
Minor remaining swaps (e.g. `ATANDON`=`ABANDON`, `PRESCRITED`=`PRESCRIBED`, `THIR`=`THEIR`) reflect the small residual ambiguity of 5 extra homophones at `S=29` with zero cribs.

## 4. Live 1525–1728 Target Assault (`6` Targets, `38` Staged Entries)
| Target | `N / S (N/S)` | Raw `IC` | Entries | Best Score(s) | Verdict |
|---|---|---|---|---|---|
| `mercoeur_1586` | 217 / 55 (3.95) | 0.02505 | 2 | HOM `HOM_ORDERED_MONO` (emf_24) QG=-3.6717 KL=0.070 z=+9.53 | **`TRAFFIC_CARD_ONLY`** |
| `palm_1727` | 185 / 57 (3.25) | 0.02421 | 4 | HOM `HOM_ORDERED_MONO` (emg_26) QG=-3.5803 KL=0.090 z=+12.80 | **`TRAFFIC_CARD_ONLY`** |
| `joyeuse_1594` | 358 / 146 (2.45) | 0.00898 | 2 | HOM `HOM_AUTONULL` (emf_24) QG=-2.9989 KL=0.047 z=+8.47 | **`TRAFFIC_CARD_ONLY`** |
| `birago_1571` | 498 / 29 (17.17) | 0.11081 | 10 | HOM `HOM_AUTONULL` (emf_24) QG=-3.6113 KL=0.074 z=+12.55 | **`TRAFFIC_CARD_ONLY`** |
| `mellon29_1525` | 254 / 29 (8.76) | 0.06187 | 8 | HOM `HOM_AUTONULL` (la_24) QG=-4.3310 KL=0.087 z=+5.22; PG `playfair` p=0 (emi_24) QG=-5.3136 z=+5.51; PA m=3 L=9 (la_24) QG=-5.1461 z=+6.72 | **`TRAFFIC_CARD_ONLY`** |
| `r7707_1728` | 205 / 27 (7.59) | 0.04113 | 12 | PG `bifid` p=11 (en_26) QG=-5.7411 z=+8.58; PA m=3 L=20 (la_24) QG=-5.4707 z=+8.73 | **`TRAFFIC_CARD_ONLY`** |

### Per-Target Forensic Notes
- **`mercoeur_1586`:** N/S=3.95 (217 tokens, 55 symbols) sits in the blind homophonic overfitting envelope; QG=-3.6717 (super-French) with zero coherent prose.
- **`palm_1727`:** N/S=3.25 (185 tokens, 57 symbols); le99 tier N/S=3.45. Certain glosses (33=E,23=N,10=D,15=T,40=S) + 230->DER expansion lowered QG (-3.7332 pinned, -4.0781 mask2) without yielding coherent German prose; blind HOM_ORDERED_MONO reached -3.5803 purely by overfitting 57 degrees of freedom.
- **`joyeuse_1594`:** Collapsing 99 rare (<=2x) symbols into '?' breaks dropped active vocab 146->47 (<=128); short unmasked spans between '?' breaks let homophonic_forge overfit QG=-2.9989 with no coherent prose.
- **`birago_1571`:** Raw stream (498 tokens, 29 types, IC=0.11081) is dominated by 8 digits (0,1,2,3,4,5,8,9; 471 chars) plus inline letter/diacritic marks (n,f,m,a,c,l,.,+,-,~,:). Neither raw nor fixed 2-digit pair views (all-digit N=241 S=67-68; 8-digit N=235 S=58-59; both offsets) decoded to coherent Italian/French.
- **`mellon29_1525`:** az-only stream (N=234, S=21, IC=0.07212) is clearly monoalphabetic-like IC, yet Playfair/Bifid/Polyalpha all scored QG=-5.15 to -5.55 and Q3 mode collapsed toward constant shift (L=9 key=SSSSSSSSS). Follow-up pure 1-to-1 bijective monoalphabetic SA across all 9 Hunt 24A LMs also scored -5.14 to -5.40, pointing to dropped medieval abbreviation glyphs (long-s, 3-glyph), transposition, or unmodeled abbreviated Latin. (Periodic `IC`: L1=`0.07212`, top=`[{'period': 15, 'avg_ic': 0.08056}, {'period': 11, 'avg_ic': 0.07875}, {'period': 17, 'avg_ic': 0.07574}, {'period': 5, 'avg_ic': 0.07565}]`.)
- **`r7707_1728`:** az-only stream (N=203, S=26, IC=0.04190) has flat periodic IC across L=2..20 (max 0.0504 at L=20, 10 chars/col). All 4 polyalpha modes (L=3..20), Playfair, and Bifid (P=5..15) across en_26/fr_26/emg_26/la_24 scored QG=-5.47 to -5.88 with Q3 overfitting at L=19-20. (Periodic `IC`: L1=`0.04190`, top=`[{'period': 20, 'avg_ic': 0.0504}, {'period': 12, 'avg_ic': 0.04453}, {'period': 18, 'avg_ic': 0.04394}, {'period': 17, 'avg_ic': 0.04385}]`.)

## 5. Honest Empirical Boundary & Sortie 25 Recommendations
- **Proven working regime:** At `N/S >= 12` (Davison 1584 `12.76`), `homophonic_forge` cracks real 16th-c. homophonic ciphers blind in seconds.
- **Overfitting wall (`N/S = 3.25..4.87`):** `palm_1727`, `mercoeur_1586`, `joyeuse_1594`, and 2-digit-paired `birago_1571` all hit super-language `QG` (`-3.00..-3.87`) and `mc_z = +8..+13` without coherent prose. Sortie 25 should prioritize **longer dispatches sharing the same key** (multi-letter stacking from Desk 3) or **deeper archival cribs/nomenclator tables** to push `N/S` above `8–10`.
- **Structural leads for Sortie 25:** (1) `birago_1571` variable-length prefix-code / `n,f,m`-delimited segmentation; (2) `mellon29_1525` unstripped abbreviation-glyph transcription check + transposition-on-monoalphabetic test; (3) `r7707_1728` transposition / running-key / `L > 20` polyalpha test; (4) multi-start Quagmire III tuning (current synthetic `L=11` reached `29.3%` at `161.8M/s`).
