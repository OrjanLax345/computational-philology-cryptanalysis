# `targets/piasecki1771`: Apply 38-cell 4x paleographic audit to `#4681` (follow-up to #4074)

Follow-up PR invited in [#4074](https://github.com/dbourdeau/cyphersolver/issues/4074) applying the 38 audited bare-ink cells (`20` on Page 1, `18` on Page 2) to `targets/piasecki1771/transcription_4681.txt` and updating all derived outputs, counts, notes, replay tables, and checksums.

## Summary of Changes (Strictly Within `targets/piasecki1771/`)

1. **Updated grid & cell-change tables:**
   - Updated `transcription_4681.txt` with all 38 audited bare-ink cells (`129` cells now differ from `transcription_4681_blind.txt`, vs. `93` prior: `+37` new edits minus `1` restoration of blind `4681_p1_R13C04 szy`).
   - Added `targets/piasecki1771/cell_changes_4681_audit.tsv` (formatted in the style of `cell_changes_v26d_to_v27.tsv`) listing all 38 cells (`cell_id`, `pass`, `prior`, `audited`, `blind`, `status`, `word_context`, `evidence`).
   - Synced `wessel_changes.tsv` (removed reverted `4681_p1_R13C04 bszy -> szy`, added the 37 cells differing from `transcription_4681_blind.txt`).
2. **Explicit disclosures (per review requirements):**
   - **37 of the 38 cells** differ from `transcription_4681_blind.txt`; `4681_p1_R13C04` (`bszy -> szy`) restores the blind transcription `szy`.
   - **The sense was known when re-inspecting the scans at 4x magnification** (post-projection paleographic collation, not a blind reading).
   - **Three unclear Page 1 cells are explicitly marked doubtful** across `cell_changes_4681_audit.tsv`, `wessel_changes.tsv`, `NOTES.md`, `reading_4681.md`, `translation_4681.md`, and `profile.json`:
     - `4681_p1_R05C20`: `mow -> pier` (`[?pierwy]`)
     - `4681_p1_R08C04`: `iża -> sta` (`[?starać]`)
     - `4681_p1_R13C02`: `sła -> stra` (`[?straszy]`)
   - The 18 Page 2 cells have not yet been independently checked on the scan.
   - Document classification remains **`decoded, not read`** (`"read": "not read"` in `profile.json`).
3. **Regenerated outputs, counts, replay, and checksums:**
   - `decode_4681_c4.txt`, `reading_4681.md`, `translation_4681.md`, `wessel_gaps.tsv`
   - `replay.json`, `replay.tsv` (`1,614/1,928` exact words = `83.7%`, `3,061/4,062` exact units = `75.4%`, `0` unmarked, `0` dropped, `0` added)
   - `#4681` counts in `NOTES.md` and `profile.json`:
     - Strict words: `170 -> 187` (first-pass unflagged), `235 -> 278` (collated)
     - Minimum holes: `71 -> 78` (`cipher_words`: `306 -> 356`, including the 3 doubtful words and bracketed spelling/omission proposals)
     - Unparsed runs: `37 -> 36` (unparsed chars `825 -> 563`)
     - Alphabetic cells masked / replayed: `378/800 -> 304/800` (Page 2 masked cells `248 -> 208`)
     - Distinct code groups in `transcription_4681.txt`: `446 -> 440` (`800` tokens)
   - `SHA256SUMS.txt` updated (`63` tracked entries, including `cell_changes_4681_audit.tsv`).

## Verification

All repository and folder scripts pass with exit code `0`:

- `python -B targets/piasecki1771/check_wessel.py` — `0` (`4681 strict 187 -> 278 holes 78`)
- `python -B docs/_replay.py piasecki1771 --check` — `0` (`reproduces (every difference marked)`, `0` unmarked, `0` dropped)
- `python -B targets/piasecki1771/verify_4980.py` — `0` (`OK: verified 63 files in SHA256SUMS.txt, 12 replay segments, 0 bytecode/image artifacts.`)
- `python -B targets/piasecki1771/verify_grille.py` — `0` (`strict_C4_CCW=True`, `0/300` orbit perturbations)
- `python -B targets/piasecki1771/test_wessel_grille.py` — `0` (`0/10000` ties/wins across all 6 blind runs)
- `python -B docs/_check_profile.py piasecki1771` — `0` (`valid, 4 unknown field(s)`)

## Attribution & Licence

Paleographic audit and verification by Vincent Johansson with **Google Gemini (via Google Antigravity)**, contributed under the repository's MIT licence.
