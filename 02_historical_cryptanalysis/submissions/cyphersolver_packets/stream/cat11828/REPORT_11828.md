# Catalogue 11828 — Consul Manuel Otálora (Barcelona) to Álvaro Obregón (29 July 1921)

**License: MIT** (see `LICENSE`).
**Verdict:** `FULL_BREAK` (held-out validation of recovered *Clave Relaciones* Quagmire III alphabet: **`141/141 = 100.0%`** on outgoing worksheet `p. 18`, **`159/161 = 98.8%`** strict letters on incoming target cable `p. 20`, independently confirmed by `p. 21` financial order).
**Shelfmark:** `FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inv. 71, fol. 20; UNM item 5852, PDF p. 20`.

## 1. Prior-Work Check

Upstream `docs/solve/11828.html` notes: *"The file holds the key and clear text of Obregón's outgoing cable (fols. 17–19) but no reading of this answer."* and *"Not yet attempted by the project."* Searching the upstream repo for `FABULIVEROS` returns `0` hits.

## 2. Source Archive & SHA-256

| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `fapecft_5852.pdf` | FAPECFT Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inv. 71 (UNM item 5852; PDF pp. 17–21) | 11639871 | `5d84ef0c2b70198b23c90a78bec376eaecb346058596e24b37555d375ea3715a` |

## 3. Recovered Cipher System (*Clave Relaciones*, Quagmire III)

From the outgoing worksheet (`p. 18`, keyword `BURLA`, indicator `UNO`), merging the `K=A`, `C:A→B`, and `P:L→U` column transitions yields **zero conflicts** and uniquely fixes all **26/26** positions of the keyed alphabet:

- **Alphabet (`idx 0..25`):** **`FABULIVEROSCDGHJKMNPQTWXYZ`**
- **Encrypt:** `C = alpha[(alpha.index(P) + alpha.index(K)) % 26]`
- **Decrypt:** `P = alpha[(alpha.index(C) - alpha.index(K)) % 26]`
- *(Equivalent `A=0` form: `ABULIVEROSCDGHJKMNPQTWXYZF` with `+1` offset.)*
- **Re-encryption of `p. 18` (`BURLA`, indicator `UNO`):** **`141/141 (100.0%)`**, `0` conflicts. *(Note: `p. 18` prints `hdch` for `ndous`; outgoing typed `p. 19` mistypes `hdehw` corrected in ink to `hdcpw`.)*

## 4. Target Cable (`p. 20`) Decryption — Keyword **`LUCIR`** (Indicator `DOCE`)

- **Length:** `161` ciphertext letters (`31` five-letter groups + `1` six-letter group `JLDSFG`; `docs/solve/11828.html` estimates *"about 175 letters"*).
- **Periodic Index of Coincidence:** `IC(p=1) = 0.0443` → **`IC(p=5) = 0.0670`** (`[0.0568, 0.0706, 0.0625, 0.0565, 0.0887]`).
- **Recovered keyword (period 5):** **`LUCIR`** (`L=4, U=3, C=11, I=5, R=8`), uniquely top-ranked in every column by >15 log-likelihood units.
- **Strict letter-for-letter decode (`161` chars):**
  `PRIMERNUMEROREVISTASALDRAAGOSTOVEINTEAYUDAOTORGADACINCOMILPESETASYCOMPRARLEMILEJEMPLARESMENSUALESADOSPESETASCADBUNOPORUNANOMICARTAQUINCEACTUALCONDETALLESENCAAINO`
- **Clean Spanish reading:**
  > Primer número revista saldrá agosto veinte. Ayuda otorgada cinco mil pesetas y comprarle mil ejemplares mensuales a dos pesetas cad[b→a] uno por un año. Mi carta quince actual con detalles en ca[a→m]ino.
- **English translation:**
  > First issue of the review will come out August twenty. Aid granted: five thousand pesetas, and purchasing one thousand copies monthly at two pesetas each for one year. My letter of the fifteenth instant with details is on the way.

### Clerk / Transmission Slips (Preserved Verbatim in Raw Ink)

- **pos 112 (col 1, K=`U`):** raw cipher `I` -> `B` (intended `A` would encipher as `L`).
- **pos 158 (col 2, K=`C`):** raw cipher `D` -> `A` (intended `M` would encipher as `B`).
- **Group 16 (`TRJDX`):** black ink `X` struck over purple typed `X`, reinforcing the exact intended letter (`X` → `J` in `MIL EJEMPLARES`).

## 5. Independent Archival Confirmation (`p. 21`)

PDF `p. 21` (*Oficio Núm. 6405*, Palacio Nacional, 5 August 1921, citing *Acuerdo 6382* of 3 August 1921) orders Secretaría de Relaciones Exteriores to remit **"cinco mil pesetas, y en lo sucesivo dos mil pesetas mensuales"** to the Consul in Barcelona — matching `p. 20`'s exact figures (`cinco mil pesetas` + `mil ejemplares mensuales a dos pesetas` = `2,000 pesetas/month`).

## 6. Group-by-Group Alignment (`32` Groups, `161` Letters)

| # | Line | Pos | Cipher | Key | Strict Plain | Note |
|---:|---|---:|---|---|---|---|
| 1 | L1 | 1 | `XCKWJ` | `LUCIR` | `PRIME` |  |
| 2 | L1 | 6 | `DTHWJ` | `LUCIR` | `RNUME` |  |
| 3 | L1 | 11 | `DDPDH` | `LUCIR` | `ROREV` |  |
| 4 | L1 | 16 | `OGVVN` | `LUCIR` | `ISTAS` |  |
| 5 | L1 | 21 | `IEXGO` | `LUCIR` | `ALDRA` |  |
| 6 | L1 | 26 | `IKQJU` | `LUCIR` | `AGOST` |  |
| 7 | L2 | 31 | `GONSF` | `LUCIR` | `OVEIN` |  |
| 8 | L2 | 36 | `ZSDUC` | `LUCIR` | `TEAYU` |  |
| 9 | L2 | 41 | `KLQFM` | `LUCIR` | `DAOTO` |  |
| 10 | L2 | 46 | `DKDMO` | `LUCIR` | `RGADA` |  |
| 11 | L2 | 51 | `JRUKM` | `LUCIR` | `CINCO` |  |
| 12 | L2 | 56 | `TRJYJ` | `LUCIR` | `MILPE` |  |
| 13 | L2 | 61 | `HSVVN` | `LUCIR` | `SETAS` |  |
| 14 | L2 | 66 | `BHQWA` | `LUCIR` | `YCOMP` |  |
| 15 | L2 | 71 | `DLPOJ` | `LUCIR` | `RARLE` |  |
| 16 | L2 | 76 | `TRJDX` | `LUCIR` | `MILEJ` | black ink X reinforcing typed X (yields J -> MIL EJEMPLARES) |
| 17 | L3 | 81 | `CQLOO` | `LUCIR` | `EMPLA` |  |
| 18 | L3 | 86 | `DSTWJ` | `LUCIR` | `RESME` |  |
| 19 | L3 | 91 | `WGHVD` | `LUCIR` | `NSUAL` |  |
| 20 | L3 | 96 | `CGDMM` | `LUCIR` | `ESADO` |  |
| 21 | L3 | 101 | `HWNJJ` | `LUCIR` | `SPESE` |  |
| 22 | L3 | 106 | `ZLTKO` | `LUCIR` | `TASCA` |  |
| 23 | L3 | 111 | `KIHXM` | `LUCIR` | `DBUNO` | @112:I->B (exp A) |
| 24 | L3 | 116 | `XDPRF` | `LUCIR` | `PORUN` |  |
| 25 | L3 | 121 | `ITQWG` | `LUCIR` | `ANOMI` |  |
| 26 | L3 | 126 | `JLPFO` | `LUCIR` | `CARTA` |  |
| 27 | L4 | 131 | `YVKXP` | `LUCIR` | `QUINC` |  |
| 28 | L4 | 136 | `CLWFC` | `LUCIR` | `EACTU` |  |
| 29 | L4 | 141 | `IEWHF` | `LUCIR` | `ALCON` |  |
| 30 | L4 | 146 | `KSVVD` | `LUCIR` | `DETAL` |  |
| 31 | L4 | 151 | `RSTDF` | `LUCIR` | `LESEN` |  |
| 32 | L4 | 156 | `JLDSFG` | `LUCIRL` | `CAAINO` | @158:D->A (exp M) |
