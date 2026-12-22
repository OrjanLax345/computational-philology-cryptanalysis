# STAGED ARCHIVE-ONLY — Solution: catalogue 11828 (UNM FAPECFT item 5852, PDF p. 20)

> **STAGED ARCHIVE-ONLY.** Prepared for local archive mirroring only (`archive_mirror_only`). Do NOT post upstream without explicit authorization.

**License: MIT** (see `LICENSE`).
**Target:** catalogue 11828 — Consul Manuel Otálora (Barcelona) to Álvaro Obregón, 29 July 1921 (`FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inv. 71, fol. 20`).
**Verdict:** `FULL_BREAK` (**`159/161 = 98.8%`** strict letters on `p. 20`; **`141/141 = 100.0%`** exact re-encryption on `p. 18`).

## Documents & SHA-256 Checksums

No raw archive scan images are embedded or committed.

| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `fapecft_5852.pdf` | FAPECFT Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inv. 71 (UNM item 5852; PDF pp. 17–21) | 11639871 | `5d84ef0c2b70198b23c90a78bec376eaecb346058596e24b37555d375ea3715a` |

## Prior-Work Disclosure

Upstream `docs/solve/11828.html` notes that fols. 17–19 hold Obregón's outgoing cable and key sheet but *"no reading of this answer"*, and marks the item not yet attempted. Searching the upstream repository for `FABULIVEROS` returns `0` hits.

## Recovered Key & Method (Quagmire III — *Clave Relaciones*)

- **Method:** Ciphertext-only keyword recovery on `p. 20` (**`LUCIR`**, period `5`, indicator `DOCE`) using the `26`-letter keyed polyalphabetic alphabet uniquely reconstructed from outgoing worksheet `p. 18` (**`BURLA`**, indicator `UNO`, **`141/141 = 100.0%`** exact).
- **Alphabet (`0..25`):** **`FABULIVEROSCDGHJKMNPQTWXYZ`** (`C = alpha[(idx(P)+idx(K))%26]`; equivalent `A=0` form `ABULIVEROSCDGHJKMNPQTWXYZF` with `+1`).
- **Period-5 IC:** `p=1: 0.0443` → **`p=5: 0.0670`** (`[0.0568, 0.0706, 0.0625, 0.0565, 0.0887]`).

## Strict Decode vs. Reading (`161` Letters, `32` Groups)

- **Raw ciphertext (`p. 20`):** `XCKWJDTHWJDDPDHOGVVNIEXGOIKQJUGONSFZSDUCKLQFMDKDMOJRUKMTRJYJHSVVNBHQWADLPOJTRJDXCQLOODSTWJWGHVDCGDMMHWNJJZLTKOKIHXMXDPRFITQWGJLPFOYVKXPCLWFCIEWHFKSVVDRSTDFJLDSFG`
- **Strict decode (`LUCIR`):** `PRIMERNUMEROREVISTASALDRAAGOSTOVEINTEAYUDAOTORGADACINCOMILPESETASYCOMPRARLEMILEJEMPLARESMENSUALESADOSPESETASCADBUNOPORUNANOMICARTAQUINCEACTUALCONDETALLESENCAAINO`
- **Spanish reading:** Primer número revista saldrá agosto veinte. Ayuda otorgada cinco mil pesetas y comprarle mil ejemplares mensuales a dos pesetas cad[b→a] uno por un año. Mi carta quince actual con detalles en ca[a→m]ino.
- **English:** First issue of the review will come out August twenty. Aid granted: five thousand pesetas, and purchasing one thousand copies monthly at two pesetas each for one year. My letter of the fifteenth instant with details is on the way.
- **Slips (`2`):**
- **pos 112 (col 1, K=`U`):** raw cipher `I` -> `B` (intended `A` would encipher as `L`).
- **pos 158 (col 2, K=`C`):** raw cipher `D` -> `A` (intended `M` would encipher as `B`).
- **Independent archival confirmation (`p. 21`, 5 Aug 1921, Acuerdo 6382):** Orders *5,000 pesetas* + *2,000 pesetas/month* (`= 1,000 × 2`).

## Reproducibility

- `replay_11828.py` (`EXIT 0`) verifies `141/141` on `p. 18` and `159/161` on `p. 20`.
- `verify_11828.py` (`EXIT 0`) validates TSV/JSON/draft parity and disk SHA-256.
