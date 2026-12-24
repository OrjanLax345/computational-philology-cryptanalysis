# Catalogue #11827 — Partial Break: Col. Gerónimo G. Álvarez (Iguala) to Tte. Cor. Lic. Trinidad Mastache, Cipher Telegram No. 4 (22 April 1920)

**License:** MIT License (see `LICENSE`).
**Verdict:** `PARTIAL_BREAK` (ciphertext-only structural break linking `#11827` directly to sibling `targets/martinez1920` / `#11826`, using its exact Mastache-variant `15=N, 25=M` swap and 25-letter Spanish no-`W` grid `18=V, 28=X, 38=Y, 19=Z`, with a strongly non-random `d ∈ {0, 2}` row-shift burst structure; row-shift trigger and 10 token spans remain unresolved).
**AI Credit:** Google Gemini (via Google Antigravity).
**Source:** FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inv. 66 (2), fol. 129; UNM Digital Collections item `5842`, PDF p. 49 (`unm_5842.pdf`, `15,074,616` bytes, 81 pp., SHA-256 `cc9ab9681e083810bb963e0f45c1db0e70f860926844af37206ba584a01a9c10`).
- Download URL: `https://econtent.unm.edu/digital/api/collection/fapecft/id/5842/download`
- Item URL: `https://econtent.unm.edu/digital/api/collection/fapecft/id/5842`

## 1. Prior-Work Check & Archival Context
- No prior decipherment of `#11827` exists in the project catalogue or anywhere in the 81-page UNM item `5842` PDF (embedded PDF text layer contains only the `FAPECFT` watermark on p. 49).
- Sibling catalogue `#11826` (same volume, fols. 127–128, PDF pp. 47–48) is published on `dbourdeau/cyphersolver` as [`targets/martinez1920`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/martinez1920) (PR `#3164`, William L. L. Williams V, 22 Dec 2026). Its `NOTES.md` noted that the Mastache copy of `#11826` swaps `15=n, 25=m` relative to the Obregón copy (`15=m, 25=n`), attested `38=y` in `key.tsv`, and dismissed `#11827` as *"11827 on PDF 49 uses another system."* This packet refutes that note and links `#11827` directly to the Mastache-variant key.
- **Direct historical link to `targets/martinez1920` (`#11826`):** Both telegrams are dated **22 April 1920** and addressed to the **same recipient** (*Tte. Cor. Lic. Trinidad Mastache*) in **Ciudad Bravos, Gro.** (Chilpancingo), arriving 30 minutes apart (`H.R. 11.14` for `#11826` Form B from Teloloapan vs. `H.R. 11.44` for `#11827` from Iguala). Moreover, `#11827` itself names **Teloloapan** (`L5_W1` + `L5_W2` slip candidate).

### Clear Header & Signature Transcription (400 DPI)
- **Header (p. 49 / fol. 129):** `Núm. 4` · `De Yguala` · `el 22 de Abril de 1920` · `Recibido en Ciudad Bravos, Gro.` · `H.D. 10.0` (with trailing flourish/stroke) · `H.R. 11.44` · `T. = YG` · `R. = OS` (or `SS`) · `Sr. Tte Cor Lic Trinidad Mastache -` (circular stamp reading `53/2-1...` overlaps the header).
- **Signature (p. 49 / fol. 129):** `= Coronel - Geronimo G. Alvarez y Alvarez` · lower-left routing note: `Pase / Gral R Figueroa` (Gen. Rómulo Figueroa).
- **Adjacent clear reply (PDF p. 50 / fol. 130):** Typewritten telegram `Número: 39.-`, `De Chilpancingo a Iguala, el 22 de abril de 1920.`, `C. Coronel Gerónimo G. Alvarez.`, reading: *"Puede Ud. esperarme esa Ciudad."*

## 2. Raw-Ink Transcription (350–400 DPI Inspection)
Every dash-delimited numeric word on p. 49 is recorded verbatim in `cat11827_groups.tsv`, strictly separated from editorial readings:

- **Body tokens:** `22` tokens totaling **`114` clean 2-digit pairs** + **`2` right-edge clipped pairs** (`L2_W3` final `1[?]` and `L3_W3` wrapped vertical `3[5?]`) = **`116` body pairs**.
- **Cancelled draft repeat (excluded from body counts):** `L1_CANCEL` = faint `11173715` at the right margin of line 1, matching the opening 8 digits of `L2_W1` (`111737152725`).
- **Right-margin vertical wraps:** `L3_W3` wraps `27 3[5?]` downward along the right edge; `L6_W3` wraps `17` cleanly along the right edge.
- **Line 0 superscript token:** `L0_W1` = `31253515.` (with trailing period) written top-right above line 1.
- **Clean-pair marginals (`N=114`):** rows `1:32, 2:41, 3:41`; cols `1:15, 2:15, 3:4, 4:4, 5:42, 6:11, 7:21, 8:2, 9:0`; `22` distinct clean 2-digit codes.

## 3. Recovered Cipher Structure & Link to `targets/martinez1920` (`#11826`)
Catalogue `#11827` uses the **exact same `3 × 9` column-major 25-letter Spanish Polybius grid** (`A–Z`, omitting `W` and `Ñ` — directly confirmed by `38 = y` attested in `targets/martinez1920/key.tsv` — row digit `1–3` first, column digit `1–9` second) with the **Mastache-variant `M↔N` swap in column 5 (`15=N, 25=M, 35=O`)** and a strongly asymmetric row-digit shift `d = (cipher_row - plain_row) mod 3 ∈ {0, 2}`:

| Row \ Col | 1 | 2 | 3 | 4 | 5 *(Mastache `M↔N`)* | 6 | 7 | 8 *(no `W`)* | 9 |
|---|---|---|---|---|---|---|---|---|---|
| **1** | `11=A` | `12=D` | `13=G` | `14=J` | **`15=N`** *(Obregón: M)* | `16=P` | `17=S` | `18=V` | `19=Z` |
| **2** | `21=B` | `22=E` | `23=H` | `24=K` | **`25=M`** *(Obregón: N)* | `26=Q` | `27=T` | **`28=X`** | — |
| **3** | `31=C` | `32=F` | `33=I` | `34=L` | `35=O` | `36=R` | `37=U` | **`38=Y`** *(in `martinez1920`)* | — |

### Key Attestation Split (`cat11827_key.tsv`, 25 bijective cells)
- **Raw clean body pairs (`114` pairs, `22` distinct codes seen):** `17` codes attested `≥2×` (`11, 12, 15, 16, 17, 21, 22, 25, 26, 27, 31, 32, 33, 34, 35, 36, 37`) + `5` singletons (`13, 14, 18, 24, 28`) + `3` algebraic unattested (`19=Z, 23=H, 38=Y` — with `38=Y` attested in sibling `targets/martinez1920/key.tsv`).
- **Core crib plaintext letters (`N=72`, L1–L7):** `12` attested `≥2×` (`A:7, B:2, D:2, E:9, L:3, M:6, N:7, O:11, R:4, S:8, T:5, U:2`) + `6` singletons (`C:1, G:1, H:1, I:1, P:1, X:1`) + `7` unattested (`F, J, K, Q, V, Y, Z`).

### Quantitative Proof of the Family Break (`reproduced_in_replay`)
1. **Column-coordinate match (`100.0%`):** Across all `13` core crib words/spans in `L1–L7` (`N=72` characters: `EN, MEXICO, PUSE, ASUNTO, MANOS, ALTA, OBREGON, TELOL, ESTAN, ORDENS, MOMENTOS, HOMBRES, ARMADOS`), the column digit (`d2`) matches `martinez1920` on **`72/72` (`100.0%`)** positions (plus **`4/4`** in `L0_W1` `COMO`, total `76/76`). Using Spanish letter frequencies renormalized over the 25-letter grid, the single-character column coincidence rate is **`0.1572`**, giving `0.1572^72 = 1.40e-58`.
2. **Proof of the Mastache `M↔N` swap (`15=N, 25=M, 35=O`) in column 5:**
   - Under the Obregón copy's unswapped col-5 (`15=M, 25=N, 35=O`), `d=(cr-rr) mod 3` on the `24` col-5 core crib chars is **perfectly flat**: `{0: 8, 1: 8, 2: 8}` (`χ² = 0.00`, `df=2`), whereas non-col-5 (`48` chars) is strongly skewed `{0: 33, 1: 1, 2: 14}`.
   - Under the Mastache `M↔N` swap (`15=N, 25=M, 35=O`), col-5 collapses to **`{0: 16, 1: 0, 2: 8}`** (`χ² = 16.00`, `df=2`; exact two-sided binomial `d=2` vs `d=1`: `p = 7.812e-03`) — matching non-col-5's `68.8% / 2.1% / 29.2%` split almost identically (`66.7% / 0.0% / 33.3%`).
3. **Combined row-shift `d` asymmetry (`L1–L7`, `N=72`):**
   - `d=0` (`cr = rr`): **`49/72 (68.1%)`** — notably `L1_W2` `MEXICO` (`252228333135`) is an exact **`d = 000000`** match under `28 = X`.
   - `d=2` (`cr = rr - 1 mod 3`, i.e., `1→3, 2→1, 3→2`): **`22/72 (30.6%)`**
   - `d=1` (`cr = rr + 1 mod 3`, i.e., `1→2, 2→3, 3→1`): **`1/72 (1.4%)`** — *only* `L3_W2` `ALTA` pos 4 (`21` for `11=A`).
   - Exact two-sided binomial test of `d=2` vs `d=1` (`22 vs 1`): **`p = 5.722e-06`** (non-col-5 alone `14 vs 1`: `p = 9.766e-04`; including `L0_W1` `COMO` where `N=76`, `{0: 50, 1: 3, 2: 23}`, `23 vs 3`: **`p = 8.798e-05`**).
   - Transition matrix (`rr → cr`, `M↔N` swap, `N=72`):
     - `rr=1 → cr1:15, cr2:1, cr3:10`
     - `rr=2 → cr1:5,  cr2:19, cr3:0`
     - `rr=3 → cr1:0,  cr2:7,  cr3:15`
   - Thus **`71/72 (98.6%)`** of `L1–L7` core crib characters lie strictly in `{rr, (rr - 1) mod 3}`.
4. **Burst structure of `d=2`:** Wald–Wolfowitz runs test on the `N=71` `d ∈ {0, 2}` core crib sequence yields **`22` observed runs vs. `31.37` expected (`z = -2.62`)**, with word-internal same-`d` persistence **`42/58 (72.4%)`** — visible in contiguous bursts such as `MEXICO` (`000000`), `PUSE` (`0000`), `MANOS` (`00222`), `OBREGON` (`0022200`), `ESTAN` (`02222`), `MOMENTOS` (`00000000`), and `HOMBRES` (`2220000`).

## 4. Token-by-Token Table (Raw Ink vs. Recovered Words vs. Unresolved Spans)

| Token | Raw Ink | `d=0` (Mastache) | `d=2` (Mastache) | Cols | Crib / Reading | Scope | `d` (`M↔N`) |
|---|---|---|---|---|---|---|---|
| `L0_W1` | `31253515.` | `CMON` | `AONM` | `1555` | `COMO` | `crib_L0_separate` | `0211` |
| `L1_W1` | `2235` | `EO` | `FN` | `25` | `EN` | `crib_core` | `02` |
| `L1_W2` | `252228333135` | `MEXICO` | `OFYGAN` | `528315` | `MEXICO` | `crib_core` | `000000` |
| `L1_W3` | `16371722` | `PUSE` | `QSTF` | `6772` | `PUSE` | `crib_core` | `0000` |
| `L1_CANCEL` | `11173715` | `ASUN` | `BTSM` | `1775` | *(cancelled repeat of `L2_W1`)* | `cancelled_repeat` | — |
| `L2_W1` | `111737152725` | `ASUNTM` | `BTSMUO` | `177575` | `ASUNTO` | `crib_core` | `000002` |
| `L2_W2` | `2511352537` | `MAOMU` | `OBNOS` | `51557` | `MANOS` | `crib_core` | `00222` |
| `L2_W3` | `3526123725321[?]` | `OQDUMF?` | `NRESOD?` | `562752?` | *(unresolved; 1 col from `ORDENES`)* | `unresolved` | — |
| `L3_W1` | `351722` | `OSE` | `NTF` | `572` | *(unresolved: `OSE`/`OTE`?)* | `unresolved` | — |
| `L3_W2` | `31342721` | `CLTB` | `AJUC` | `1471` | `ALTA` | `crib_core` | `2001` |
| `L3_W3` | `352126123335152537273[5?]` | `OBQDIONMUT?` | `NCREGNMOSU?` | `5162355577?` | `OBREGON` + *(unresolved tail)* | `crib_core_prefix` | `0022200` |
| `L4_W1` | `251136272515` | `MARTMN` | `OBPUOM` | `516755` | *(unresolved: `MARTON`?)* | `unresolved` | — |
| `L4_W2` | `3625153125` | `RMNCM` | `POMAO` | `65515` | *(unresolved: `RONCO`/`ROMAN`?)* | `unresolved` | — |
| `L5_W1` | `2712342524` | `TDLMK` | `UEJOL` | `72454` | `TELOL` | `crib_core` | `02022` |
| `L5_W2` | `3314163115` | `IJPCN` | `GKQAM` | `34615` | *(slip cand.: `OAPAN` → `TELOLOAPAN`)* | `candidate_slip` | — |
| `L5_W3` | `2237173135` | `EUSCO` | `FSTAN` | `27715` | `ESTAN` | `crib_core` | `02222` |
| `L6_W1` | `352612221517` | `OQDENS` | `NREFMT` | `562257` | `ORDENS` | `crib_core` | `020000` |
| `L6_W2` | `1832` | `VF` | `XD` | `82` | *(unresolved: `VF`/`VE`?)* | `unresolved` | — |
| `L6_W3` | `26372535252215273517` | `QUMOMENTOS` | `RSONOFMUNT` | `6755525757` | *(unresolved `2637`)* + `MOMENTOS` | `crib_core_suffix` | `00000000` |
| `L7_W1` | `13251521362217` | `GMNBRES` | `HOMCPFT` | `3551627` | `HOMBRES` | `crib_core` | `2220000` |
| `L7_W2` | `11362531123537` | `ARMCDOU` | `BPOAENS` | `1651257` | `ARMADOS` | `crib_core` | `0002002` |
| `L8_W1` | `25` | `M` | `O` | `5` | *(unresolved: `M`/`O`)* | `unresolved` | — |
| `L8_W2` | `2635151135` | `QONAO` | `RNMBN` | `65515` | *(unresolved: `RONCO`/`ROMAN`?)* | `unresolved` | — |

### Recovered Plaintext Gist (Strictly Marking Gaps)
> **`[COMO?]`** **`EN`** **`MEXICO`** **`PUSE`** **`ASUNTO`** **`MANOS`** `[...]` **`ALTA`** **`OBREGON`** `[...]` **`TELOL[OAPAN?]`** **`ESTAN`** **`ORDEN[E]S`** `[...]` **`MOMENTOS`** **`HOMBRES`** **`ARMADOS`** `[...]` *= Coronel Gerónimo G. Álvarez y Álvarez.*

## 5. Why `PARTIAL_BREAK` (Not `FULL_BREAK`)
Two concrete criteria are not yet met:
1. **Unresolved `d=2` trigger:** Reproducible sweeps in `replay_cat11827.py` find no short periodic key (`periods 1–24`, best `period=23` at `56/72 = 77.8%`, overfit for 23 buckets on 72 chars) and no match against 20 historical Guerrero/1920 keywords (`mod 2`/`mod 3` across all shifts, best `TELOLOAPAN` `mod3_02` shift `4` at `51/72 = 70.8%` vs. trivial constant-`0` baseline `49/72 = 68.1%`). Thus we cannot claim 100% deterministic forward re-encryption.
2. **Unresolved token spans (`10` spans):** `L2_W3` (clipped right edge), `L3_W1`, `L3_W3` tail (partially clipped), `L4_W1`, `L4_W2`, `L5_W2` (2 column-digit discrepancies vs. `OAPAN`), `L6_W2`, `L6_W3` prefix (`2637`), `L8_W1`, and `L8_W2` are left explicitly unresolved rather than guessed. Note also `L0_W1` (`31253515.`, `COMO`), which under the `M↔N` swap gives `d=0211` (accounting for 2 of the 3 total `d=1` characters across all 76 crib positions).

## 6. Reproducible vs. Exploratory Sweeps
- **Reproduced in `replay_cat11827.py` (stdlib only):** raw pair counts (`114` clean + `2` clipped + `1` cancelled repeat), row/col marginals and cell attestation, `72/72` column match and `0.1572^72 = 1.40e-58` coincidence bound, `d` shift distributions under Obregón vs. Mastache `M↔N` swap, exact binomial two-sided p-values, col-5 uniformity `χ²` (`0.00` vs. `16.00`), Wald–Wolfowitz runs test (`z = -2.62`) and word-internal persistence (`42/58`), periodicity sweep (`1–24`), and 20-keyword sweep.
- **Additional exploratory sweeps (not bundled in stdlib replay):** initial monoalphabetic A1Z26 / linear `3×9` grid / shifted `#11826` table sweeps (negative), `es_corpus.txt` column-signature and `{d=0, d=2}` trigram candidate ranking for unresolved words, and autokey/previous-letter `mod 2`/`mod 3` row-shift trigger checks (best `38/59 = 64.4%`, negative).

## 7. Verification
- `python replay_cat11827.py` — independently reproduces all statistics directly from `cat11827_groups.tsv` and `cat11827_key.tsv`.
- `python verify_cat11827.py` — validates manifest completeness (with `STATIC_WHITELIST` fallback), bijectivity of the 25-cell key table, full metric parity between `cat11827_verified.json` and `replay_cat11827.py`, and local `unm_5842.pdf` SHA-256 parity when `_ia/` is present.
