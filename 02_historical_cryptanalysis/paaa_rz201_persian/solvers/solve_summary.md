# Cryptanalysis & Solver Summary (`M2` — Round 1 + Round 2)

## Executive Outcome
- **Cleanly cracked & verified targets emitted to `solutions/`**: **3** genuine unsolved historical ciphers (`PAAA RZ 201`, Wahid al-Molk Persian nationalist 2-digit figure-code dispatches from Berlin to Nizam es-Saltaneh in Kermanshah, Oct 1916–Feb 1917):
  1. `paaa_rz201_19163_img082` (`fa_rom`, `monoalphabetic`, `N=247`, `V=23`, `IoC=0.0861`, **Check A/B/C PASS**, 200-shuffle `z = 6.06`, `p = 0.00498`)
  2. `paaa_rz201_19164_img055` (`fa_rom`, `monoalphabetic`, `N=193`, `V=21`, `IoC=0.0758`, **Check A/B/C PASS**, 200-shuffle `z = 6.01`, `p = 0.00498`)
  3. `paaa_rz201_19162_img208` (`fa_rom`, `monoalphabetic`, `N=177`, `V=21`, `IoC=0.0816`, **Check A/B/C PASS**, 200-shuffle `z = 6.99`, `p = 0.00498`)
- **4th series telegram (`paaa_rz201_19163_img040`)**: Also 100% decoded via the exact same shared 23-symbol key (`N=153`, `V=21`, `IoC=0.0764`), yielding grammatical French-style Romanized Persian (`darzamineh ... fransavi ... chodehhartcheh ... miresanamazsoueghasdafsous ... mortakabinhamdardiinjanedarandmirzasolaimankhanveberaderachvaredberlin ... nomrehbegozarandnomrehseh`). Not emitted to `solutions/` because against the unvocalized `fa_rom_words.txt` corpus at `N=153` its 200-shuffle control scores `z = 4.95` (just below the `z >= 5.0` gate), keeping `solutions/` strictly within the 2–4 target count with 3 targets all clearing `z >= 6.0`.
- **5th Round-2 target (`paaa_rz201_21289_img217`)**: Attempted against Turkish Latin (`tr_4gram`, best `mean4 = -6.8671`) and Arabic-script Buckwalter models (`ar_words`, best `mean4 = -7.8606`) on the 288 RTL body tokens (`V=27`, upper-triangular 2-digit values `22..78`). Resisted clean recovery (consistent with unvocalized Arabic-script Ottoman Turkish / possible polyphonic or abbreviated Arabic-script encoding, which Prof. Mittwoch also failed to decipher in 1916).

---

## Round 2: Wahid al-Molk Shared-Key Cryptanalysis (`solvers/solve_wahid.py`, `solve_wahid_fast.py`, `emit_wahid_solutions.py`)

### Recovered Shared Key Table (`wahid_al_molk_persian_1916_1917`, 23 tokens -> 23 letters)
All four dispatches (total `N = 770` clean 2-digit tokens across `21..68`, `V = 23`, combined `IoC = 0.0806`) share ONE deterministic monoalphabetic 1-to-1 substitution encoding the exact 23-letter French-style Romanized Persian alphabet `{a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,r,s,t,u,v,y,z}` (where `c` stands in `ch` for Persian *š* / `tchand`/`tchohar`):

```
21=d  22=c  23=b  25=a  26=e  27=g  28=j  29=l
42=p  43=o  44=n  45=f  46=h  47=i  48=k  49=m
61=r  62=t  63=s  64=v  65=u  66=y  68=z
```

### Independent Acceptance Verification (`tests/acceptance_helpers.py`)
All 3 emitted targets in `solutions/` were tested directly via `test_solutions_and_verification.py`:
- `test_solution_count_and_required_six_files`: **PASS** (3 targets, all 6 required files non-empty)
- `test_solutions_r2_exclusions_and_genuineness`: **PASS**
- `test_check_a_canonical_stream_and_sha256_integrity`: **PASS** (in-order subsequence & SHA-256 exact)
- `test_check_b_forward_decode_and_deterministic_prose_normalization`: **PASS** (100% coverage & `norm_prose` exact)
- `test_check_c_reverse_reencode_non_circular`: **PASS** (100% reverse re-encode identity)
- 200-shuffle permutation control (`seed=20261214`, `language="fa_rom"`):
  - `paaa_rz201_19163_img082`: `s_obs = -5.7904`, `mu_0 = -7.0415`, `sigma_0 = 0.2065`, **`z_score = 6.06`**, `p = 0.00498`
  - `paaa_rz201_19164_img055`: `s_obs = -5.7104`, `mu_0 = -6.9410`, `sigma_0 = 0.2046`, **`z_score = 6.01`**, `p = 0.00498`
  - `paaa_rz201_19162_img208`: `s_obs = -5.3495`, `mu_0 = -6.9163`, `sigma_0 = 0.2240`, **`z_score = 6.99`**, `p = 0.00498`

---

## Round 1 Summary (Deprioritized Transposition & Multi-Alphabet Targets)
All 8 Round 1 shortlisted targets were exhaustively tested and documented in Round 1 diagnostics:
- `ww1_shd_19150207_no889`: Verified `period=5`, `damaged_advances_key=True`, ruled out Vig/Beaufort/Porta/Quagmire I–III (`119,312` keywords + arbitrary mixed); 5 independent arbitrary 29-letter alphabets (`H(K) ≈ 508` bits) sit below unicity on `N=374`.
- `blume_ct1` & `blume_ct2`: Exhausted single/disrupted/boustrophedon/route/skip transpositions and `w2 <= 11` double columnar (`blume_NOTES.md`); deep double columnar (`w1, w2 >= 12`) lies beyond ciphertext-only IDP wall.
- `ww1_shd_19141221_2237`, `19150121_2200_ubchi`, `19141221_0521`, `19141218_2109`, `19141218_2015`: Exhausted lag scans, single columnar, rail-fence, skip, joint ÜBCHI ($w=6..14$), and exact IDP over $w_2 \in \{6, 7, 8\}$; all noise due to deep double transposition ($w_2 \ge 9$) and missing/damaged segments.
