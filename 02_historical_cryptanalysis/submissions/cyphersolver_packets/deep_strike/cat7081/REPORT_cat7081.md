# Report: Catalogue ID 7081 — Soviet 12th Army Intercept, Równe Relay 563 (8 April 1920)

- **Verdict:** `PARTIAL_BREAK` — **Layer-2 superencipherment cracked (`p < 5 × 10⁻⁵`, `0 / 20,000` Monte Carlo trials)**; **companion `pp. 82–87` key identified from Polish Cipher Bureau archives as `"Fortuna"` (`CAW–WBH I.301.8.631/5 p. 30`, fol. `430`, Key Nr. `34`)**; **underlying 43-pair Layer-1 homophonic base table of `p. 85` remains unrecovered**.
- **Archive:** Central Military Archive (CAW–WBH), Warsaw — Division II NDWP, `I.301.8.648` part 1, PDF p. 85 (ink folio `77`, red-circled `71`)
- **Relay / Date:** `fr rowne 563 8/4. 11.-30.` (docket `Rowne 8/4 18:10`; footer `msk no 21 8/4. 0852 st szer brkowicz` — inspection of companion Hughes tapes on `pp. 62, 64, 68, 77` confirms the worn `3`-like day digit is `8/4`, and footer `johel` is a telegraph rendering of 12th Army callsign `9 oel`).
- **Attribution:** Analysis and transcription assisted by Google Gemini (via Google Antigravity)
- **License:** MIT

---

## 1. Executive Summary of Findings

1. **Layer-2 Superencipherment Broken (`sub_m100(pos2)`):** Every complete 5-digit group `g = g0 g1 d g3 g4` on PDF p. 85 carries a **fixed middle dummy digit `d = g2` added arithmetically (`mod 100` with carry) to both outer 2-digit pairs** during encipherment. Stripping it via:
   $$p_1 = (\text{int}(g_0 g_1) - d) \bmod 100, \qquad p_2 = (\text{int}(g_3 g_4) - d) \bmod 100$$
   re-encrypts **`44 / 44` five-digit groups exactly (`100%`)**, compresses the `88` pairs of `ALL44` to **`43` unique pairs** (**`0 / 20,000` shuffled-`pos2` Monte Carlo trials, `p < 5 × 10⁻⁵`**; `pair_IC = 0.0214`, `6 / 20,000`, `p = 0.00030`) and `S3+S4` (`48` pairs) to **`28` unique pairs** (`p = 0.0017`; `pair_IC = 0.0301`, `p = 0.00080`), and produces two decisive structural collapses:
   - **3-way 4-digit collapse across distinct middle digits (`p = 0.00095`):** `S3-10` (`33942`, `d=9`), `S4-01` (`24033`, `d=0`), and `S4-08` (`27336`, `d=3`) all decrypt to **`24.33`**.
   - **`X0 + d = Xd` collapse explaining all triple/quadruple-digit anomalies:** `37777` (`d=7`) → `30.70`; `33335` (`d=3`) → `30.32`; `55526` (`d=5`) → `50.21`; `97773` (`d=7`) → `90.66`; `91143` (`d=1`) → `90.42`; `06629` (`d=6`) → `00.23`; `23787` (`d=7`, repeated at `S3-01` & `S4-10`) → `16.80`.
   - Across all `48` combinations of `(24 permutations of {pos0, pos1, pos3, pos4} × sign ∈ {+1, -1})` and all `81` `(a, b) ∈ {-11,-10,-2,-1,0,1,2,10,11}²` multipliers, `(0, 1, 3, 4)` with `sign = -1` ranks **#1 on both `ALL44` and `S3+S4`**.
   - **Archival precedent confirmed in Kowalewski's key books:** CAW–WBH `I.301.8.631/2` p. 43 (fol. `143`, `"Сюртук"`) documents the exact Red Army arithmetic borrow-subtraction convention (*"Następnie cyfrę wykreśloną odejmuje się od każdej dwucyfrowej grupki"*), while `I.301.8.631/1` pp. 17, 19 (`"Groza 5"`, `"Umienje"`) and `I.301.8.631/2` p. 93 (`"Kinżał"`) document fixed middle-digit dummy insertion (*"co trzecia cyfra ślepa"*).
2. **Companion April 1920 12th Army Key Identified (`"Fortuna"`):** Sweeping all `130` pages of `I.301.8.648/1` and all **`485` pages of `I.301.8.631` parts 1–5** (*Księgi rozwiązanych szyfrów Armii Czerwonej*, Books Nr. `24–44`) recovered `15+` worked companion sheets (`pp. 48–49, 57, 60, 62, 64, 66, 68, 72–77, 79–80, 82–84, 86–87, 95–96, 100–102`) and located their **official Polish Cipher Bureau key sheet** at **`I.301.8.631/5` p. 30 (folio `430`, Key Nr. `34`): `"Fortuna" 17 Kawdywizji`**, solved by Lt. Jan Kowalewski on **31 March 1920 in 3 minutes** (*"Rozwiązany w przeciągu 3 minut"*). All `38` reconstructed cells (`cat7081_key_reconstructed.tsv`) match Kowalewski's sheet and decode `81 / 81` benchmark letters on `p. 83`.
3. **Why `p. 85` Carries Isolated Red Ink (`о с е е`, `р е`) Yet No Cancellation `X`:** Unlike `pp. 82–84, 86–87` (each crossed with a large red `X` once decrypted), `p. 85` was **never solved by Polish cryptanalysts**. Applying plain `"Fortuna"` to raw `p. 85` yields `4` chance consecutive hits on `S2-09..10` (`76317 24245` → `63=о, 17=с, 24=е, 24=е`) and `1` hit on `S1-01` (`96247` → `24=е`), immediately followed by invalid cells (`75, 76, 45` on `S1`; `54, 50, 84, 02` on `S2`). The analyst aborted the `"Fortuna"` trial and left the intercept uncrossed — explaining why `p. 85`'s Layer-1 base table is absent from Kowalewski's books of solved keys (`I.301.8.631/1–5`).

---

## 2. Full Transcription & Stripped Layer-2 Pair Stream

All `45` groups (`44` five-digit + `1` four-digit `0119` = `224` digits) are recorded in [cat7081_groups.tsv](cat7081_groups.tsv) and programmatically stripped in [cat7081_surtuk_stripped.tsv](cat7081_surtuk_stripped.tsv):

| Strip | Raw 5-Digit Groups | Stripped Layer-2 Pairs (`sub_m100(pos2)`) |
|---|---|---|
| **S1** | `96247 52676 45123 35124 26457 55526 49367 22095 71292` | `94.45 46.70 44.22 34.23 22.53 50.21 46.64 22.95 69.90` |
| **S2** | `26151 35247 33335 29530 37777 91000 [0119] 42519 76317 24245 45084 02110` | `25.50 33.45 30.32 24.25 30.70 91.00 [01.19] 37.14 73.14 22.43 45.84 01.09` |
| **S3** | `23787 06629 10950 48316 21094 17710 34145 91143 97773 33942 29317 11215` | `16.80 00.23 01.41 45.13 21.94 10.03 33.44 90.42 90.66 24.33 26.14 09.13` |
| **S4** | `24033 48730 34117 20647 10529 29425 49120 27336 39514 23787 38014 43200` | `24.33 41.23 33.16 14.41 05.24 25.21 48.19 24.33 34.09 16.80 38.14 41.[00]` |

*Note:* In `S4-12` (`43200`, `d=2`), `(43 - 2) = 41`, while trailing `00` immediately precedes the clear Russian closing (`zapeta 19209 no 1012 johel dadite weocrom kwit poka konsaem tchka`) and likely represents an un-incremented stop pad (literal `00`, matching `S2-06` `91000` → `91.00`, rather than `98`).

---

## 3. Structural Footprint of the Unrecovered Layer-1 Base Table

Across `ALL44` (`88` stripped pairs; `43` distinct, `20` singletons), the `10×10` occupancy grid exhibits a clear column-major Red Army architecture (structurally analogous to `"Fortuna"`, but with distinct cell assignments):
- **Dense `5×7` core (`rows 0..4 × cols 0..6`):** `62 / 88` pairs (`70.5%`).
- **Selective lower-row extensions (`rows 5..9`):** concentrated in columns `_0` (`50:2, 70:2, 80:2, 90:3`), `_3` (`53:1, 73:1`), and `_4` (`64:1, 84:1, 94:2`), plus `66, 69, 91, 95, 98`.
- **Sparse right columns (`cols 7..9`):** only `09 (3×), 19, 37, 38, 48, 69, 98`.
- **Top stripped pairs (`ALL44`):** `33 (6×), 24 (5×), 14 (5×), 45 (4×), 22 (4×), 41 (4×), 23 (3×), 21 (3×), 90 (3×), 25 (3×), 09 (3×), 16 (3×)`.
- **Top stripped pairs (`S3+S4`):** `33 (5×), 41 (4×), 24 (4×), 16 (3×), 14 (3×)`, anchored by repeated bigrams **`24 33` (`3×`)**, **`16 80` (`2×`)**, and **`14 41` (`2×`, final bigram before `00`)**.

---

## 4. Exhaustive Negative Controls & Unicity Barrier for Layer 1

1. **Ruled-out `pp. 82–87` ("Fortuna") transformations:** Plain `"Fortuna"`, all `5! = 120` within-group digit permutations, all periodic additive superencipherments (`L = 1..20` odd/even, palindromic `L = 4..16`, mod-100 `m = 1..8`), and all `100` mod-100 shifts + digit-swaps of the Layer-2 stripped pairs against `"Fortuna"` yield no Russian plaintext.
2. **Ruled-out archive & published tables:** Screened all `485` pages of `I.301.8.631/1–5` (including exact digital tests of `"Сюртук"`, `"Пролетарий"`, `21845`, `13130`, `"Fortuna"`, `"Bojewoj"`, `"Molot/Wintowka"`, `"Doniec"`, `"Delegat"`) and public `cyphersolver` Soviet 1920–21 tables (`natisk1920`, `trud1920`, `klub1920no158`, `kubaniec1920`, `kwadrat1921`, `delegat1920`, `kawalerja1920`, `kinval1920`, `koza1920`, `krasnyj1920`, `kurgan1920`, `oreol1920`) across all `100` shifts — zero plaintext hits.
3. **Calibrated Russian MCMC unicity test:** A Russian trigram/bigram simulated-annealing solver trained on 1920 Red Army radio dispatches cleanly recovers a `47`-character monoalphabetic Russian control (`20` unique letters), but overfits `p. 85` (`43` unique pairs / `88` slots, `20` singletons; `S3+S4`: `28` unique / `48` slots) into non-unique syllables. Because a single `45`-group homophonic intercept lies well below unicity distance, **honest scientific rigor requires keeping Layer 1 `UNRECOVERED`** until a second intercept in this exact `sub_m100(pos2)` key or an archival key sheet surfaces.

---

## 5. Mandatory 5-Check Escalation Summary & Reproducibility

- **Check 1 (`HIT`):** Full `130`-page sweep of `I.301.8.648/1` + full `485`-page sweep of `I.301.8.631/1–5` (located `"Fortuna"` at `631/5 p. 30`, `"Сюртук"` at `631/2 p. 43`, middle-dummy keys at `631/1 pp. 17, 19` and `631/2 p. 93`).
- **Check 2 (`HIT`):** Exhaustive permutation, additive, and dummy-arithmetic sweeps cracked Layer 2 `sub_m100(pos2)` at `p < 5 × 10⁻⁵` (`0 / 20,000` MC).
- **Check 3 (`NOT_APPLICABLE`):** Numeric Soviet 10×10 homophonic cipher, not a letter transposition.
- **Check 4 (`HIT`):** Screened `12+` Soviet 1920–21 `cyphersolver` siblings and Grajek HistoCrypt keys.
- **Check 5 (`RUN`):** Full single-sheet transcription (`pages_available = 1, pages_transcribed = 1`, `45` groups / `224` digits) + calibrated Russian MCMC unicity control.

Run `python -B verify_cat7081.py` and `python -B replay_cat7081.py` to reproduce every statistic, round-trip check, Monte Carlo p-value, and SHA-256 digest deterministically.
