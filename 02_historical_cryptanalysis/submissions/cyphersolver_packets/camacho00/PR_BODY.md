Follow-up PR for **#2942** and **#2976** (following #3038).

Adds **`targets/nunez1899/camacho1900/`** with the exact **185-entry** `clave_hacienda_1899_1900.tsv` table from #2942 so the `imprimen`, `impulsar`, and `harvest colonial` matches referenced in `targets/nunez1899/copiadores1893/README.md` can be reproduced directly in the repository.

**License:** All added files are released under the **MIT License**. **No CEHM images are included or embedded**; all 17 source scans are referenced by CEHM-Carso shelfmark and SHA-256 digest in `targets/nunez1899/camacho1900/README.md`.

## Files Added (4)

- `targets/nunez1899/camacho1900/clave_hacienda_1899_1900.tsv` — exact 185-entry table from #2942 (`SHA-256: 28ac16b2aa3c80c12a8cf10402e4566538caefaa63c9be1a032aa610e6896b78`, `8,250` bytes), including `imprimen = hablan` (`#10761`), `impulsar = hacer` (`#10763`), and `harvest colonial = 5% anual` (`#10763`).
- `targets/nunez1899/camacho1900/replay.py` — standalone zero-dependency verification script (`REPLAY_OK: 0 errors`), including read-only cross-checks against `../key_frozen.tsv`, `../key.tsv`, and `../copiadores1893/telegrams.tsv`.
- `targets/nunez1899/camacho1900/README.md` — provenance summary (dual-tier basis counts), `copiadores1893` cross-check table, and 17-scan SHA-256 manifest.
- `targets/nunez1899/camacho1900/LICENSE` — MIT License.

`targets/nunez1899/{key_frozen.tsv, key.tsv, NOTES.md}` and `targets/nunez1899/copiadores1893/*` are left completely untouched.

## Verification

- `python targets/nunez1899/camacho1900/replay.py` → `REPLAY_OK: 0 errors` (exit `0`), with `0` duplicates and `0` contradictions against `../key_frozen.tsv` and `../key.tsv` (minor documented differences: `limadura?`/`redigamo?` trailing `?` omitted, accented `préstamo`/`depósitos` vs unaccented `key.tsv`, and `ovejuno` following `key_frozen.tsv` `nuevo` vs `key.tsv` `nuevos`).
- Verified `imprima` (`#10820`), `imprimale` & `impulsar` (`#10823`), and `harvest` (`#10825`) against `../copiadores1893/telegrams.tsv`.
