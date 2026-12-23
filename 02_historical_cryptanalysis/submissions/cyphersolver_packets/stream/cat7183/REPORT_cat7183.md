# Catalogue #7183 — Shorthand Postcard to Mrs. Jasbell (Wiesbaden, 1903-09-16)

**Verdict:** `TRAFFIC_CARD_ONLY` (identified as **Pitman-family geometric phonetic shorthand**, unbroken; full 3468x2298 paleographic & geometric audit record)  
**License:** MIT License (see `LICENSE`)  
**Source:** Tobias Schrödel collection, HCPortal 1072 (`cpc_1903-09-16_JP__DE_Wiesbaden_`).  
**Attribution:** Analysis prepared with assistance from Google Gemini (via Google Antigravity).

## 1. Summary

High-resolution inspection of the unconverted `3468x2298` original scans establishes that the 5-line message on this Japanese picture postcard (*Shinkyo at Nikko*) is **not** a letter-substitution cipher. It is written in **Pitman-family geometric phonetic shorthand**, rotated 90 degrees clockwise relative to the printed picture, followed by an English longhand date (`September 15 . 1903`). Because the card is unruled, several outlines are idiosyncratic or heavily vocalized, and ink-nib pressure confounds thick/thin shading, no reliable deterministic plaintext is claimed.

- **Total TSV rows:** `37` (`36` shorthand + punctuation tokens across `L1`–`L5`, plus `1` plaintext date row `L6-01`)
- **Outlines + sign-off tokens:** `33` (`L1`: 10, `L2`: 7, `L3`: 9, `L4`: 5, `L5`: 2)
- **Punctuation tokens:** `3` (`L1-10` full-stop cross, `L2-08` loop+caret clause mark, `L3-10` full-stop cross)
- **Distinct strict shape classes (`L1`–`L5`):** `32` (`28` singletons; repeated classes: `circle_o` x2, `cross_stop` x2, `stem_arch_dots_cap` x2, `vert_full` x2)
- **Index of Coincidence:** `0.0063` (all `36` tokens), `0.0057` (`33` outlines + sign-off only)
- **Vertical-stroke slant cluster:** `102.26 deg +/- 0.90 deg` across 5 strokes (`L1-05`, `L1-08`, `L3-01`, `L3-02`, `L3-08`), indicating a consistent `+12.3 deg` counterclockwise freehand slant relative to vertical.

## 2. Postal Metadata (Verified on Unconverted `3468x2298` Scans)

- **Card type:** Japanese 1-sen printed postcard depicting *Shinkyo at Nikko* (sacred bridge).
- **Written date (`L6-01`):** `September 15 . 1903` (English longhand).
- **Postmark:** `WIESBADEN 16 9 03 8-9V`, stamped with a German *Deutsches Reich* 5-pfennig stamp placed over the Japanese 1-sen imprint (posted locally in Wiesbaden the morning after writing).
- **Addressee (archive label):** `Mrs. Jasbell` (diplomatic visual reading also admits `Mrs. Gasbett` / `Garbett`: cursive initial `G`/`J`, medial `s`/`r`, and a long diagonal crossbar spanning the final two ascenders).
- **Street:** Handwritten as `Nerotal 55` (historical spelling *Nerothal*; medial letters hasty), `Wiesbaden.`

## 3. Diagnostic Evidence for Pitman-Family Shorthand (and Falsification of Monoalphabetic Substitution)

1. **Sentence-boundary crosses:** Slanted `X` crosses appear at the ends of `L1` (`L1-10`, `101.7 deg`) and `L3` (`L3-10`), matching classic Isaac Pitman full-stop punctuation.
2. **Initial-capitalization double ticks:** Both identical centered sign-off outlines (`L5-01`, `L5-02`) carry two short curved parallel ticks underneath, matching Pitman's proper-noun initial-capital mark.
3. **Standalone diphthong `I` candidate:** Immediately after `L1-10`, token `L1-11` is a small upward-opening sharp `v` (`110.2 deg`), matching the Pitman first-place pronoun `I`.
4. **Standalone `s`-circle grammalogues:** Small closed ovals appear at `L2-04` and `L3-03` (plus nib-cleft variant `L4-02`, kept strictly unmerged), consistent with Pitman standalone `is`/`his`/`as`/`has`.
5. **Contrasted vocalized `TH+S` outlines:** `L1-08` (`103.3 deg`, heavy dot at upper right) and `L3-08` (`102.4 deg`, short horizontal dash at upper right) share the identical left-bowed vertical curve closing into a bottom-right loop (classic Pitman `TH+S` demonstrative class with distinct vowel marks).
6. **Monoalphabetic rejection:** Among `36` shorthand+punctuation tokens there are `32` strict distinct shape classes (`28` singletons, `IoC = 0.0063`), incompatible with a short single-letter substitution cipher.

## 4. Why No Plaintext Break Is Claimed

Native-resolution crops reveal concrete obstacles that prevent an honest, deterministically verifiable transcription:

- **Unruled stock:** Without ruled baselines, Pitman positional distinctions (above / on / through the line) cannot be measured objectively for grammalogues and halving/position words.
- **Nib shading ambiguity:** Fountain-pen pressure thickens curved downstrokes across non-voiced elements as well as voiced candidates, preventing clean separation of Pitman light/heavy pairs.
- **Idiosyncratic / non-textbook marks:** `L2-06` is a compact 3-arch wavy squiggle (`80.5 px` span at `177.6 deg`, total width of one normal stroke); `L1-07` places a wide arch over a tiny `n`/`h`-like mark; `L3-09` places a small `n`-like mark inside a deep cup; `L1-04` crosses a full vertical stroke near its base with a horizontal wave; `L2-08` pairs a narrow loop with a supra-caret.
- **Complex multi-stroke ligatures:** `L1-02`, `L2-03`, `L2-07`, and `L3-06` combine multiple hooks, peaks, and detached ticks/dots with no unambiguous textbook mapping.
- **Ambiguous repeated sign-off (`L5-01`, `L5-02`):** Both outlines show a steep stem joining a thick horizontal arch with upper-right and lower dots plus double capital ticks underneath, admitting multiple phonographic readings (e.g. `CH/J+M` vs upward-ray `R+M`) without external corroboration.

## 5. Line-by-Line Raw Inventory Summary

Full per-token rows, diacritics, PCA stroke angles, and paleographic notes are recorded in `cat7183_groups.tsv` (zero silent merges).

| Line | Count | Shape Classes (in sequence) |
|---|---:|---|
| `L1` | 11 | `arch_hook_tick vert_rise_arch_dash dot_hook_cup_dot vert_crossed_wave vert_full arch_small arch_over_n curve_L_loop_dot cup_curl cross_stop diphthong_V` |
| `L2` | 8 | `arch_dot loop_rise_tick_dot dot_horiz_peak_dot_tick circle_o vee_big_tick_dot wave_3arch multi_B_ray_cup loop_caret_punct` |
| `L3` | 10 | `vert_halved vert_full circle_o tick_tiny loop_diag_dot multi_loop_K_tick_c_ray bowl_shallow curve_L_loop_dash cup_n_inside cross_stop` |
| `L4` | 5 | `arch_loop_end circle_o_cleft dash_cup cup_plain dot_loop_cup_curl` |
| `L5` | 2 | `stem_arch_dots_cap stem_arch_dots_cap` |
| `L6` | 1 | `plaintext_date` (`September 15 . 1903`) |

## 6. Reproduction & Source File Digests

Run `python -B replay_cat7183.py` and `python -B verify_cat7183.py`. Raw postcard scans are excluded from the archive mirror and verified locally against the SHA-256 digests below.

| Local Source File | Bytes | Dimensions | SHA-256 |
|---|---:|---:|---|
| `pic-orig.jpg` | 881587 | 3468x2298 | `201e40d3764e06c75263e6b08500884a152acfc89edb0124285d20466693dfff` |
| `adr-orig.jpg` | 966001 | 3468x2298 | `fa5f806b136fc384eec08e49fd0ae1801e0bfaa0a1f6f1d9f0bc55a0a8767e52` |
| `pic-large.jpg` | 125737 | 1024x679 | `f476360fb1d3db037f0dd15284e2276f418a41a8e9ff752400356da5659ddf51` |
| `adr-large.jpg` | 134729 | 1024x679 | `5cacb8fd8cef3eb3bf26f9aa55a9c85907d4c44f303cd77ea7179b8d41336474` |
