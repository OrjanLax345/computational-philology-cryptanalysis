# STAGED ARCHIVE-ONLY — Catalogue #11499 Partial Break Draft (Do Not Post Upstream Automatically)

> **STAGED ARCHIVE-ONLY:** Prepared strictly for local MIT archival preservation. No external issue or pull request has been opened.

**License:** MIT License (see `LICENSE`).
**Target:** Unsolved Catalogue no. `11499`
**Title:** Abraham Plata, Morelia, to the Secretary of War, short telegram in letters, numbers and code words, 13 February 1879
**Method:** `key from adjacent plaintext`
**Extent:** Partial (`17/26 = 65.4%` cipher elements decoded; `16/16 = 100.0%` of all numeric- and letter-layer tokens solved + `cimbra = Coronel` from 2 witnesses; `9/26` codebook entries left open pending codebook).
**Previously published?** No decipherment listed in `docs/solve/11499.html` or `exp. 11959` slips for p. 21.

## Source Files & SHA-256 Verification
| File | Bytes | SHA-256 | Notes |
|---|---|---|---|
| `sedena_11959.pdf` | `30897307` | `d184b602a6804ac62b35de374f165eb12091eb53dc496e2ab98e240921925b48` | AHSEDENA exp. `XI/481.4/11959` (179 pp.), target p. 21; witnesses pp. 53/55, 77/78, 100/101, 124/125, 144 |

## Partial Reading (PDF p. 21 / fol. 19)
- **Cipher text:** *Dignese U decirme* `1706. 1941. 1568. 15 centavos aldama, quintar 150. 160. 144. 139. 152. 139. 147. cimbra 801.` *de hacer* `linage 507. 151.` *que* `ll. ch. y, 147. 150. 150. 139. 147.`
- **Partial decode:** *Dígnese U. decirme* `[1706] [1941] [1568] [15 centavos] [aldama] [quintar]` **`REMITIO Coronel`** `[801]` *de hacer* `[linage] [507]`**`S`** *que* **`RECORRIO`**.

## Key Tables Recovered from Sibling Witnesses (`exp. 11959`)
- **Numeric layer (`132–160`, active in p. 21):** `139=I, 144=M, 147=O, 150=R, 151=S, 152=T, 160=E` (plus 10 additional witness-only entries in `cat11499_witness_key.tsv`).
- **Letter layer (active in p. 21):** `ll=R, ch=E, y=C` (plus 11 additional witness-only entries in `cat11499_witness_key.tsv`).
- **Codeword:** `cimbra = Coronel` (confirmed on p. 100/101 and p. 144).
- **Target attestation split:** `11` active resolved symbols = `3` `>=2×` + `8` singletons (`1×`); `9` unresolved codebook entries.

## Verification
Run `python replay_cat11499.py` and `python verify_cat11499.py` (both MIT, `EXIT 0`). Full provenance in `cat11499_tokens.tsv`, `cat11499_key.tsv`, and `cat11499_witness_key.tsv`.
