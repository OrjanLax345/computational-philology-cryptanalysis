Closes #2985, #2998, #3001.

**License:** All added tables, transcriptions, documentation, and verification code are released under the **MIT License**. **No CEHM images are included or embedded**; all 72 deduplicated source scans are referenced by CEHM-Carso shelfmark and SHA-256 digest in `targets/limantour1905/speyer1905_06/README.md`.

## What This PR Adds

Adds **`targets/limantour1905/speyer1905_06/`** only. **`targets/limantour1905/key_frozen.tsv`, `key.tsv`, `pairs.tsv`, and `NOTES.md` are left completely untouched.**

1. **`key.tsv`** — one merged table (`code_word`, `value`, `telegram`, `decode_image`, `status`, `notes`) with **558** unique codewords (**557** from `#2985/#2998/#3001` + `salzhecht` cross-witness from `1904.11.61`), zero duplicate keys, zero unexplained contradictions.
2. **`transcriptions.tsv`** — full verbatim ciphertexts and contemporary decodes for all **18** telegrams (`#2985`: 3, `#2998`: 10, `#3001`: 5).
3. **`supplement_lists.tsv`** — all **7 typed supplement lists** (**222** new entries: Mar 1905 [21], No. 6 [7], No. 7 [16], No. 9 [47], No. 10 [28], No. 11 [46], No. 12 [57]) plus **3** typed amendments (List No. 12) and **7** page-level notes/alterations (No. 7 pp. 43/67/75/602, No. 10 p. 621, No. 11 pp. 622–623).
4. **`replay.py`** — standalone zero-dependency verification script (`REPLAY_OK: 0 errors`), including read-only cross-checks against `../key_frozen.tsv`, `../key.tsv`, and `../speyer1904/table_1904.tsv`.
5. **`README.md` & `LICENSE`** — documentation, `12.31` accounting, full deduplicated SHA-256 manifest, and MIT License.

## Review Notes Addressed

- **`schrank` & `ravines` (`#2985`):** Marked **`CORRECTS_FROZEN`** (`schrank = quotation`, `ravines = French Government`; `key_frozen.tsv` unchanged).
- **`subtenses` & `suedpoles` (`#2998`):** Marked **`CORRECTS_FROZEN`** (`subtenses = we have written`, `suedpoles = you`; `key_frozen.tsv` unchanged).
- **`poemones` (`#3001`):** Corrected to **`correspondents'`** (`9.59 p. 3` decode reads `"their and european correspondents' offices"`, matching `table_1904.tsv` — no difference to report).
- **`12.31` accounting (`#2985`, `#3001`):** **2** words attested as written (`rogueship = meeting`, `salzhecht = Paris`, noting the code also has `outlast` for Paris), **1** supported through another ending (`stralings` via `stralinged`), and **4** remaining candidates (reading share unchanged).
- **`1906.9.13 p. 7` overtypes (`#2998`):** `"section 6"` and `"II & J"` are marked **unclear / typed over on the image** rather than as clerk errors.
- **Supplement sheet terminology (`#2998`, `#3001`):** All 7 supplement sheets are called **typed lists / typed sheets**.

## Verification

- `python targets/limantour1905/speyer1905_06/replay.py` → `REPLAY_OK: 0 errors` (exit `0`).
- Read-only cross-check against live `targets/limantour1905/key_frozen.tsv`, `key.tsv`, and `speyer1904/table_1904.tsv`: **0** unexplained contradictions (all 4 frozen-key corrections explicitly tagged `CORRECTS_FROZEN`).
