# STAGED ARCHIVE-ONLY — Partial Solution / Script ID: catalogue 11860 (Kassel 4° Ms. chem. 60[9,2)

> **STAGED ARCHIVE-ONLY.** This draft is archived locally for verification and has **not** been posted upstream. No raw archival scan images are committed or embedded.

**License:** MIT License  
**Target:** catalogue 11860 — *Full page of recipes in cipher and a two-line cipher note, Kassel alchemical miscellany, c. 1600*  
**Shelfmark:** Kassel, Universitätsbibliothek, 4° Ms. chem. 60[9,2, ff. 46r and 52v (also checked ff. 46v and 52r)  
**Verdict:** `PARTIAL_BREAK` (`f. 52v` resolved as Hebrew-script German, not a cipher; `f. 46r` remains UNSOLVED)  

## Source Material & SHA-256 Digests

- ORKA `f. 46r` (`img 91`): `https://orka.bibliothek.uni-kassel.de/viewer/image/1549892393676/91/`
- ORKA `f. 52v` (`img 104`): `https://orka.bibliothek.uni-kassel.de/viewer/image/1549892393676/104/`
- Handschriftenportal: `https://resolver.staatsbibliothek-berlin.de/HSP0003C06200000000`

| Archive file | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `ms60_9_2_46r_091.jpg` | 718604 | `df5dad90c9b94594acd9d78ef28c8d9ea117c4efedfed6d3fe72c6afeca2641c` | 4° Ms. chem. 60[9,2 f. 46r (img 091) — Full page of planetary/invented-sign cipher recipes (UNSOLVED) |
| `ms60_9_2_46v_092.jpg` | 550854 | `d74314c4cbd3cf4084d8ad64bf8f2e65e1c3e04d15c4746e386df44af00a06f0` | 4° Ms. chem. 60[9,2 f. 46v (img 092) — Clear German continuation + devotional mottos (0 cipher runs) |
| `ms60_9_2_52r_103.jpg` | 670721 | `dcbc68550a5f1ad95dc6ce6d5688d998f3937fbd9656fe342e2ce5816748050d` | 4° Ms. chem. 60[9,2 f. 52r (img 103) — Clear Italian alchemical text (0 cipher runs) |
| `ms60_9_2_52v_104.jpg` | 604622 | `131cfde0a18e79e232ed2920ef4ece7b5f7d541bb01eeb96455e2de17f65b8e4` | 4° Ms. chem. 60[9,2 f. 52v (img 104) — Italian text followed by Ashkenazi Hebrew-script Early New High German (NOT a cipher) |

## Summary of Findings

- **`f. 52v` (Ashkenazi Hebrew-script Early New High German, NOT a substitution cipher):**
- **`52v.H1`** (heading line 1 (RTL)): `או[?] זילבר אינס פפונ' [אליר?] [עאלת?] איין` → *[...] silber eins pfun[d] [?] [?] ein*
- **`52v.H2`** (heading line 2 (RTL)): `האלבן אונץ גולדן דראן ברינגן` → *halben untz golden dran bringen*
- **`52v.R4`** (recipe L4 (RTL)): `[Kurrent: gantz] א[...]` → *gantz [deferred RTL Hebrew word]*
- **`52v.R9`** (recipe L9 (RTL)): `פליסן` → *fließen[?]*
- **`52v.Rx`** (recipe L1-L10): `other Hebrew-script words` → *[deferred]*
- **`f. 46r` (UNSOLVED planetary/invented-sign cipher):** 18 spans, 500 tokens (109 words), `19` raw / `16` merged glyph families, `IC_raw = 0.0817` / `IC_merged = 0.0839`. German quadgram SA stalled at `-5.727/quad` (vs. `-4.268` control). Different symbol inventory from Kassel `4° Ms. chem. 60[8` (cat. 11859).
- **Neighbors `f. 46v` & `f. 52r`:** Confirmed clear text (German and Italian respectively; `0` cipher runs).
- **Prior art:** Existing project note in docs/solve/11860.html (dated 2026-12-21) confirmed cipher signs on f. 46r (with 'a b c' above the heading and clear phrases such as 'Nota ich hab auss dem') and 'small Hebrew-like signs' on f. 52v, with no reading on either page. This pass resolves the f. 52v script as right-to-left Ashkenazi Hebrew cursive Early New High German (e.g., 'halben untz golden dran bringen') and provides a draft 18-span transcription, IC analysis, and negative SA benchmark for f. 46r.

## Rejected Attacks (`f. 46r`)

- German quadgram SA on f. 46r (1st pass, 458 chars, 18 symbols, 30 restarts x 14,000 steps): best avg=-5.832/quad vs German control -4.268 (no readable text).
- German quadgram SA on f. 46r (symbol-merge sweeps: W==E 17 sym avg=-5.817; u==n & v==r 16 sym avg=-5.754; raw_18 avg=-5.809): no readable text.
- German quadgram SA on f. 46r (2nd pass incl. Contra Caducum, 500 chars, 16 merged sym, 35 restarts x 15,000 steps): best avg=-5.727/quad (no readable text).
- Anchor pair sweep for 3-letter words Erb (5x) & gVb (5x) over 20 common German words: produced no simultaneous readable pattern on m+nEh (4x), 4Og (4x end), and Ebg (5x end).

## Open Items

- f. 46r remains UNSOLVED. High IC (0.0817 raw, 0.0839 merged) strongly indicates a monoalphabetic substitution cipher (not random), so failure to lock onto German quadgrams (-5.727 vs -4.268 control) points to either (a) conflated fine-stroke glyphs (↑ vs † vs ♁, 6 vs b vs δ, 9 vs g — e.g., contested 'bnbnbnr' in b2L3 zoomed to δn6n≈δnr) or (b) non-German/Latin/Italian plaintext or homophonic/null elements.
- f. 46r cipher differs in symbol inventory from Kassel 4° Ms. chem. 60[8,1 & [8,2 (Alexander Bülbeck) — the key from catalogue 11859 does not apply directly.
- f. 52v embedded Hebrew-script recipe words after 'Rp.' (lines 1-10) are only sampled ('פליסן' on L9; L4 post-Kurrent-'gantz' RTL word beginning with 'א' left deferred); full word-by-word Hebrew-paleography transcription remains deferred.
- Neighboring folios 46v (clear German + mottos) and 52r (clear Italian) hold zero cipher runs.

## Verification

Included files: `LICENSE`, `REPORT_cat11860.md`, `STAGED_ISSUE_cat11860.md`, `cat11860_verified.json`, `cat11860_f52v.tsv`, `cat11860_f46r_draft.tsv`, `replay_cat11860.py`, `verify_cat11860.py`.
