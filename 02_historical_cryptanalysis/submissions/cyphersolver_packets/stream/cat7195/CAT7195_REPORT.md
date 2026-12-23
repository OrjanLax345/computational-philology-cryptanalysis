# Catalogue #7195 — Miss Wooster Coded Postcard (*Barnet Church*, 27 December 1909)

**Verdict:** `TRAFFIC_CARD_ONLY` (cipher class identified as **English word-initialism**, non-substitution and lossy; paleographic transcription & statistical evidence record)  
**License:** MIT License (see `LICENSE`)  
**Source:** Historical Cryptology Portal 1322, `pc_hcp_3` (`https://crypto.hcportal.eu/dashboard/cryptograms/1322`).  
**Addressee:** *Miss Wooster / The Grange / Shenley / Herts*  
**Postmark:** `BARNET / 6:45 PM / DE. 27 / 09` (King Edward VII green Half Penny stamp).  
**Picture Side:** `BARNET CHURCH` (blank).

## 1. Summary & Classification Proof

This 5-line, 52-slot correspondence postcard is **not** a reversible monoalphabetic substitution cipher. It belongs to the *Miss Wooster* **English word-initialism** ("first-letter acrostic") series (companion to HCPortal 1334 / Cat #7199), combining single-letter initials punctuated by stops/dashes/commas with inline plaintext time expression **`15. to 11.`** (`L3`) and a parenthetical note **`(in[?]s)`** (`L2`). Because word-initial truncation is mathematically lossy, no unique plaintext recovery is claimed.

- **Line slots:** `52` total (`48` single-glyph tokens = `46` alpha canonical + `2` digit-ambiguous; `3` plaintext tokens `15. to 11.`; `1` parenthetical annotation)
- **Strict visual glyph inventory:** `24` unmerged glyph forms (separating cursive vs block variants `M_curs`/`M_block`, `A_curs`/`A_block`, `H_curs`/`H_block`, `D_curs`/`D_block`, `E_block`/`E_eps`, and ambiguous loops `b_loop`/`d6_loop`/`O_block` and `f_curs`/`d9_loop`)
- **Index of Coincidence:** `IC_alpha_46 = 0.0879` (`15` canonical letters); `IC_strict_48 = 0.0479` (`24` strict visual variants)
- **Letter profile (`46` alpha canonical tokens):** `E = 2 (4.3%)` vs English running text `12.7%` and English word-initial `2.0%`; `A = 10 (21.7%)`, `M = 6`, `D = 6`, `H = 4`, `T = 3`; vowels `13/46 (28.3%)`
- **Likelihood comparison (unigram, 26 Caesar shifts + Atbash):**
  - `shift=0` is the **#1 shift of all 26** on both models.
  - **`word_initial` (`shift=0`): `-135.04` nats** vs `running_text` (`shift=0`): `-141.87` nats (**`+6.83` nats advantage** for word-initial English over running text, while noting small-sample variance on `N=46`).
  - `Atbash` (`running_text`): `-200.97` nats.

## 2. Line-by-Line Paleographic Transcription

| Line | Canonical Transcription (with inline punctuation) | Key High-Res Pixel Observations (6× Nearest-Neighbor Crops) |
|---|---|---|
| `L1` | `M- b- D A. A. H- A S. D,` | `M_curs` matches `Miss`; **`L1#02` (`b_loop`)** has a straight vertical stem curving into a small closed right loop (`alt: 6/G`); `H_curs` matches `Herts`; trailing comma after `D_block`. |
| `L2` | `A 6. H. T. T. D. M L. A (in[?]s)` | **`L2#02` (`d6_loop`)** has a curved upper arc sweeping into a small closed upper-right loop — **distinct from empty oval `O_block` at `L4#10`** (`alt: b/O/G`). Parenthetical shows a dot over the first minim (`i`), `n/H/u` strokes, gap, vertical/`V`/vertical, and final `s`. |
| `L3` | `A H A. 15. to 11. f. 9. W. N M` | Inline plaintext time **`15. to 11.`** (`10:45`). **`L3#07` (`f_curs`)** has both an upper-right loop and a lower-left loop (`alt: J/S/I/L`); **`L3#08` (`d9_loop`)** has a closed upper-left oval with a straight stem and **no** lower loop (`alt: cursive I/g/q/P/S`). |
| `L4` | `L. D. A. W Y. M M H B O T D` | `L4#09` (`B_block`) has a closed upper bowl and open lower curve (`alt: R`); `L4#10` (`O_block`) is a clean empty oval with no inner loop. |
| `L5` | `F. Y. E- D. A A. C E M C.` | `L5#06` (`A_block`) is retraced; `L5#08` (`E_eps`) is an epsilon-form cursive `E` (distinct from `E_block` at `L5#03`); `L5#09` (`M_curs`) matches `L1#01`, `L2#07`, and `Miss`. |

## 3. Reproduction & Source File Digests

Run `python -B replay_cat7195.py` (read-only by default; pass `--write` to regenerate JSON/TSVs) and `python -B verify_cat7195.py`. Raw postcard scans are not bundled. Note: `api.hcportal.eu/api/v1/cryptograms/1322` returned HTTP 466 and unconverted `.jpg` URLs returned 404; both `1024×674` large conversions downloaded cleanly via Python `urllib.request`.

| Local Source File | Bytes | SHA-256 |
|---|---:|---|
| `pc_hcp_3_adr-large.jpg` | 108356 | `fb88b06e940f5e1c2ed0f62c24e8f43b4864bb7c2302a91123f9f0dad78bdbcb` |
| `pc_hcp_3_pic-large.jpg` | 121923 | `1ebcbef5fae5dadeba426700b002118549ed6c487e55e827a4d08dd5d9895f93` |
