# Catalogue #11502 — Transcription, Neighbor Sweep & Homophonic Assessment (`TRAFFIC_CARD_ONLY`)

**License:** MIT License (see `LICENSE`).
**Verdict:** `TRAFFIC_CARD_ONLY` (method: **`not solved`** — honestly unbreakable from 72 ciphertext tokens without a surviving key sheet or parallel clear copy).
**Source:** AHSEDENA, Fondo Operaciones Militares, exp. `XI/481.4/9924`, PDF p. 107 (fol. 96), dated Monterrey 11 June 1879 (received Palacio 24 June 1879, 7:25 pm, headed *Rectificación*, signed *G. Treviño*).

## Source Scans & SHA-256
| File | Bytes | SHA-256 | Role |
|---|---|---|---|
| `sedena_9924.pdf` | `112332630` | `88f2048ee661bea4c6bea81cfb93ce88a74060d4f383a50a3b4a8568e5cbb2c5` | Primary PDF (282 pp.), target on PDF p. 107 (fol. 96) |
| `sedena_9920.pdf` | `10073020` | `51c94668f51116acd7c3755711539f36231de2c03974db8091e4fe6757ad6cfc` | Sender cross-check (Treviño, 10 June 1878, pp. 50–51; cat `#11481`) |

## 1. Exact Verbatim Transcription (72 Two-Digit Tokens)
Ambiguous cursive digits (`5` vs `8`, `7` vs `9`) are flagged honestly in `cat11502_tokens.tsv` (`5` flagged tokens).

- **L1:** *Por correo de* `32.98[95?].31.24.38[35?].93.81.27.88[85?].`
- **L2:** `36.33.16.77.` *en que se* `86.21.92.37[39?].44.98.77.` *nota*
- **L3:** *dirijida á* `37.24.12.28.47.24.39.41.47.` *dé U.* `99.82.`
- **L4:** `98.29.24.21.16.71.17.53.41.77.32.33.47.21.98.31.41.`
- **L5:** `36.19.27.20.47.24.13.77.24.74.81.47.70.24.47.91.29.`
- **L6:** `77.59[89?].32.27.98.24.12.` *en sentido reformado*

Clear Spanish segments frame four cipher runs (`c1=13`, `c2=7`, `c3=9`, `c4=43`; total `72` tokens).

## 2. Statistical Structure (Homophonic Diagnosis)
- **Tokens:** `72` | **Distinct two-digit codes:** `36` | **Range:** `12–99`
- **Index of coincidence (raw):** `0.0325` (Spanish monoalphabetic `~0.0775`; random 26-letter `~0.0385`).
- **Complete non-repetition in headers:** `c1` is `13/13` distinct tokens; `c2` is `7/7` distinct tokens — impossible for a simple monoalphabetic substitution in Spanish.
- **Missing decade:** `6x` (`60–69`) is **completely absent** (`0` occurrences).
- **Most frequent codes:** `24` (`8×`), `47` (`6×`), `98` (`5×`), `77` (`5×`).

## 3. Exhaustive Archival Neighbor Sweep
- **All 282 PDF pages** of `exp. 9924` inspected via contact sheets (pp. 1–59, 60–94, 95–119, 120–154, 155–219, 220–282) plus a 36-folio sender/signature crop sheet across all cipher leaves: **no other Treviño/Monterrey cipher telegram** and **no decipherment slip** for p. 107 survive in the expediente.
- **Contemporary cipher/clear pairs identified in `exp. 9924` (all distinct keys):**
  - PDF pp. 89–90 (10 Jun 1879) & pp. 113–114 (25 Jun 1879): Luis Mier y Terán, Veracruz (`84=E, 30/50/80=A, 20/70/90=S`).
  - PDF pp. 108–109 (20 Jun 1879): Francisco Cañedo, Culiacán (`16=E, 24=O, 18=C`).
  - PDF pp. 146 & 148 (30 Jun 1879): Luis Mier y Terán, Veracruz, labeled *"Clave del Gral. Terán"* (`61/71/81=E, 62/72=A, 66/76=I`).
  - PDF p. 104 (10 Jun 1879): R. Cravioto, Pachuca (unrelated numeric note).
- **Sender cross-check (`exp. 9920`, pp. 50–51, cat `#11481`):** Treviño's 10 June 1878 telegram uses 1- and 2-digit numbers `1–86`, distinct from p. 107's `12–99` range.

## 4. Negative Tests Recorded (Zero Speculative Overfitting)
- **Simple monoalphabetic substitution:** Ruled out (`36 > 26` distinct symbols; `IC = 0.0325`).
- **Modulo folding (`m = 20..26`) + Spanish quadgram annealing:** Noise (`-4.602` to `-5.289/quad`).
- **Raw periodicity (`k = 1..10`):** Flat (`IC = 0.0278–0.0500`).
- **Cross-key checks (`p.89/113`, `p.108`, `p.146`, `exp. 9920`):** None match p. 107's code range or missing `6x` decade.

## 5. Next Lead for Future Solvers
Locate Treviño's **May–June 1879 Monterrey cipher key sheet** or another *Rectificación* / companion dispatch from *G. Treviño* in **AHSEDENA `exp. XI/481.4/9923` or `9925`**, or the incoming Monterrey copy of the *"nota dirijida á ... de U."* dated May/June 1879.

## 6. Reproduction
- `python replay_cat11502.py` (`EXIT 0`)
- `python verify_cat11502.py` (`EXIT 0`)
