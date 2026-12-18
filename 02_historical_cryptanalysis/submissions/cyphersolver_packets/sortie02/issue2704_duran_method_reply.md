Thank you for checking the images and confirming 1 November 1718 — glad R10181 can go ahead.

Direct answer to your question (both parts checked directly against our scripts):

**1. What the 55-entry `SEED_SKELETON` was built from.**
It was extracted on 18 Dec 2026 in `run_heldout_test.py` (`SEED_SKELETON`, L213–L229) from our already-recovered 16 Dec key — **not** from an unseeded run or a blind Stage 1 pass. Specifically:
- `SEED_SKELETON` (55 entries: 3 zero-ending nulls `10, 40, 80` + 52 core 1-part Spanish syllables `a`–`y`, with `b/f/g` values, proper names, and multi-syllable words stripped) is a **55/55 exact subset** of `duran_monotonic_solver.py` `KEY` (75 entries, L16–L57) and `verify_duran_1718.py` `VERIFIED_KEY` (113 entries, L61–L106).
- It matches only **47/55** of the earliest draft `solve_duran_stage1.py` `KEY` (72 entries, L15–L51); the 8 entries that differ (`102 ci`, `103 co`, `104 cu`, `426 ni`, `494 pa`, `495 pe`, `498 pu`, `649 ta`) were corrected interactively while reading all three pages on 16 Dec. That is why we flagged Protocol 1 as leaked and withheld it.

**2. Did the 122-entry key of `#2537` come out of a seeded run?**
**Yes — and more specifically, an iterative, human/LLM-seeded interactive reconstruction over all three pages (`P4`, `P2`, `P3`), not an unseeded automated solve.** The exact 16 Dec sequence (all timestamps 01:46–01:58 local, scripts in `02_historical_cryptanalysis/early_modern_wave1/scripts/` and our working directory) was:
1. `solve_duran_stage1.py` (`KEY`, 72 entries, L15–L51): no search loop; hand/LLM-assigned initial 1-part alphabetical syllable skeleton + 0-ending nulls (`10, 40, 60, 80`), printed over all 3 pages (`DURAN_LINES`).
2. `duran_monotonic_solver.py` (`KEY`, 75 entries, L16–L57; after intermediate scratch passes `solve_duran_syllables.py` [42-entry `ANCHORS`, L59–L75] and `duran_stage2_contexts.py` [63-entry `KEY`, L12–L49]): seeded with those 75 confirmed/revised entries and scored remaining `freq >= 2` tokens with a boundary-weighted *Don Quijote* 4-gram LM over alphabetical brackets using a candidate list (`DIPLO_WORDS`, L66–L91) that included 1718 War of the Quadruple Alliance / Sicily / Messina vocabulary.
3. `verify_duran_1718.py` (`VERIFIED_KEY`, 113 entries, L61–L106; after `duran_boundary_only.py` [84-entry `KEY`, L14–L37]) and `polish_duran_1718.py` (`CAND_ADD`, 9 context-checked additions: `56, 189, 205, 231, 275, 387, 529, 533, 659`, L16–L38) -> **`FINAL_KEY` = 122 entries** (later trimmed to 120 active entries after dropping `60` and `663`).

So the honest method description for `NOTES.md` and DECODE R10181 is: **ciphertext-only with respect to key material (no contemporary key or deciphered register used), recovered iteratively by interactive human/LLM-assisted cryptanalysis seeded with a 1-part Spanish alphabetical syllable skeleton and a 4-gram LM candidate ranker (with historical 1718 Sicily/Messina context used in stages 2–3), not by an unseeded automated solver and not yet validated on a held-out dispatch.**
