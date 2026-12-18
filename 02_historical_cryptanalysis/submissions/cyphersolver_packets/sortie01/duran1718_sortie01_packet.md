# `duran1718` (ACA DECODE R10181; Cat. 355) — Sortie 01 Packet

**Scope & Withdrawals:**
- This packet submits **(1)** native-scan date verification resolving `targets/duran1718/NOTES.md` line 155 (unblocking the held DECODE R10181 entry) and **(2)** an honest negative result from our genuinely zero-seed (`seed={}`) 1-to-1 monotonic held-out solver (`test_bijective_zeroseed.py`).
- **Explicitly withheld (NOT submitted):**
  - `run_heldout_test.py` Protocol 1 (`SEED_SKELETON`, `55` pre-seeded entries drawn from prior key work — **not** a leak-free held-out test).
  - `heldout_results.json` Protocol 2 (`protocol2_noncontext_111_split`, misnamed non-zero-seed split using `91–102` frozen keys derived with prior knowledge).

---

## 1. Native-Scan Date Proof: `"El Pardo 1o. de Nov.e 1718"` (NOT `30 Nov 1718`)

- **Target record:** `targets/duran1718/NOTES.md` (lines 1, 13, 15, 64, 67, and **155**: *"The date: the contributor reads 'El Pardo 1o. de Nov.e 1718' (1 November) on P1 and P3; the review of 17 Dec read 30 November - blocker: workable; recheck on the DECODE images before the DECODE entry is sent"*).
- **Evidence plate:** `fig_duran1718_date_proof.png`
  - **SHA-256:** `0DD17854FF60967FC61445F0A4B69E4413D856B78DA5B0F443A20B905196471D`
  - **Source images:** `R10181_P1.jpg` and `crop_R10181_P3_mid.jpg` (native DECODE scans, zero redraws).
- **Same-hand, same-page ink observations:**
  1. **P1 Cover (Panel A & Panel C.1):** Reads **`El Pardo 1o. de Nov.e 1718`**. The day numeral is a single straight slanted stroke **`1`** (matching both `1` strokes in `1718` on the exact same line), followed immediately by a small raised oval Spanish ordinal **`o.`** and abbreviation dot. *(Note: Panel A crops the date and signature lines; the cover notation `"en Zifra"` / `"es Zifra"` lies outside Panel A's crop box.)*
  2. **P3 Closing (Panel B & Panel C.2–C.3):** Reads **`Dios g.de / a V.S. mu.os an.os como deseo, El Pardo 1o. de / Nov.e 1718`**. Identical straight single-stroke **`1`** + raised **`o`** ordinal (in the same raised-superscript convention used immediately to its left in `mu.os`, `an.os`, and `Nov.e`), and the exact same straight slanted **`1`** twice in `1718`.
  3. **Disputed-digit control — same hand, cipher line directly above (Panel B & Panel C.4):** Line `433. 163. 369. 216. 424. 378. 309. 524.` sits immediately above `"Dios g.de ... El Pardo 1o. de"`. Every **`3`** (`433`, `163`, `369`, `378`, `309`, plus `376` and `223` on the line above) is an unmistakable curved two-loop glyph, completely distinct from the straight single-stroke `1` in `1o.`, `163`, `216`, `167`, `105`, and `1718`.
- **Conclusion:** Both P1 and P3 read **1 November 1718 (`1o. de Nov.e 1718`)**, **not** 30 November 1718. Requesting Dan's image check to update `NOTES.md` (lines 1, 13, 15, 64, 67, 155) and release the held DECODE R10181 submission (`decode_updates/queue.json`).

---

## 2. Honest Zero-Seed Held-Out Solver Result (`test_bijective_zeroseed.py`)

Using strictly Cyphersolver's `targets/duran1718/ciphertext.tsv` (`cyphersolver_ciphertext.tsv`, `520` groups, SHA-256 `5CD465C3C9EAE8CC4E5902896E088D232969F1275D5620C474DC4B22AB03A970`), a general Spanish 1-part syllabary (`SPANISH_SYLLABARY`), and the 1605 *Don Quijote* 4-gram LM (`es16_lm.npz`), with **strictly `seed = {}`** (zero hand-coded code numbers, zero R10181 priors, zero Sicily/1718 lexicon), we trained strictly on 2 pages and evaluated blind on the held-out 3rd page against `N = 1,000` random key permutations:

| Held-out folio | Training folios | Learned keys | Coverage | `n4g` | Real LM | Perm null (`mean ± sd`) | `z` | Beats / 1,000 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`f2v`** | `P4+f2r` | `78` | `64.5%` | `63` | `-2.793` | `-2.982 ± 0.397` | **`+0.48`** | `642/1000` |
| **`f2r`** | `P4+f2v` | `65` | `58.4%` | `107` | `-2.822` | `-2.905 ± 0.335` | **`+0.25`** | `563/1000` |
| **`P4`** | `f2r+f2v` | `58` | `57.8%` | `105` | `-2.602` | `-3.034 ± 0.434` | **`+1.00`** | `833/1000` |

**Result & Implication:**
- **Does NOT converge.** All three folds sit well inside permutation noise (`z = +0.25` to `+1.00`, beating `563–833/1000`).
- With only ~311–413 ciphertext tokens on 2 training pages, a genuinely zero-seed 1-to-1 monotonic solver cannot break this homophonic/syllabic code cleanly enough to generalize blind onto the 3rd page.
- **What is needed for a legitimate held-out test:** either **(a)** a second dispatch in the same cipher from ACA Cajón 1, leg. 22 (not currently on DECODE), or **(b)** a blind human/agent run never shown folio 3.

---

## 3. Verification Artifacts

- Plate: `fig_duran1718_date_proof.png` (`SHA-256: 0DD17854FF60967FC61445F0A4B69E4413D856B78DA5B0F443A20B905196471D`)
- Ciphertext copy: `cyphersolver_ciphertext.tsv` (`SHA-256: 5CD465C3C9EAE8CC4E5902896E088D232969F1275D5620C474DC4B22AB03A970`)
- Zero-seed script: `test_bijective_zeroseed.py`
- Deterministic verifier: `verify_duran_sortie01.py`
