# Sortie 01 Gate-3 Ink Audit — `wessel1771` & `ogrodzki1774`

**Scope:** Two-way Gate-3 visual ink resolution requested in `targets/wessel1771/NOTES.md` (lines 57–63), plus a 1-line native-scan digit confirmation on `targets/ogrodzki1774/` (`s584` L13). All token counts are verified programmatically by `verify_wessel_sortie01.py` (exit `0`) against live copies of `dbourdeau/cyphersolver` `main` (`targets/wessel1771/transcriptions/consensus_decrypt.txt` and `targets/wessel1771/key.tsv`, byte-for-byte matched).

## 1. Explicit Non-Replacement Statement & Self-Correction (`wessel1771`)

We **do NOT pitch** our earlier 1,356-token draft `transcription_johansson_lines.tsv` as a replacement for Cyphersolver's 1,379-token `consensus_decrypt.txt`. Our earlier draft had two genuine defects:
1. It **missed `D** = f`** (`0` occurrences vs. `4` in `consensus_decrypt.txt` across `3` lines: `s27-g05` `diffidencye` [2×], `s27-g07` `konfederat` [1×], `s27-g14` `potrafiemy` [1×]).
2. Its earliest script **over-emitted `U2` on 9 lines** before ink inspection (subsequently corrected in `transcription_johansson_lines.tsv` to `7× n**`, `2× J**`, and `1× U**` on `s29-g11`).

Cyphersolver's 75-line, 1,379-token `consensus_decrypt.txt` remains the stronger baseline transcription.

## 2. Two-Way Gate-3 Visual Resolution (`wessel1771`)

Reference plates (verified SHA-256 parity):
- **`fig_wessel1771_ink_proof.png`** (1424×2508, SHA-256 `b8f6612406fea1a2...`, 3-panel native-resolution plate in artifact dir and `wessel1771/`):
  - **Panel A:** AP Łódź scan 26, right column (10 April glossed *Ad 1mum*): dotted `r*` (`TL1`) clearly written for `p` in *przez*, *pisana*, *spodziewam*.
  - **Panel B:** AP Łódź scan 26, left column (24 March *1mo*): bare `r` (`TL0`, zero interior dot) consistently written for `p` in *w pierszym*, *sprawdziło*, *proszę*.
  - **Panel C:** AP Łódź scan 29, left column (24 March *6to* L1–L4): side-by-side comparison of unambiguous `n**` in L1 *proszę* (`s29-g10`; also visible in Panel B *pierszym* `s26-g02` and *sprawdziło* `s26-g07`) versus flipped **`U**`** in L2 (`s29-g11`, far left) spelling ***proiektami***. Note: L4 *ktone* (`s29-g13`, `{które}` probable) writes 1-dot **`n*`**, NOT `n**`.
- **`crop_s28_g03.jpg`** (scan 28, *4to* L01–L02, `s28-g02`–`s28-g03`).
- **`crop_s27_3tio.jpg`** (scan 27, *3tio* L01–L05, showing pencil gloss `h iey` over `s27-g10` *chiey*).
- **`crop_s29_6to.jpg`** (scan 29, *6to* L01–L04, full native crop of `s29-g10`–`s29-g13`).

### (a) CONCEDED: `bare r (TL0) = p` on the 24 March Left Column

We **concede** that the 24 March left column writes **bare `r` (`TL0`, no dot)** for `p`, contrasting with dotted `r*` (`TL1`) on the 10 April right column (`fig_wessel1771_ink_proof.png`, Panels A vs. B).
- In `consensus_decrypt.txt` (`1,379` tokens): **`42` bare `r` + `1` dotted `r*`** (solely on **`s28-g03`**: `C U* D L 7** O O** L 7 r* D L* O C* O* D* O* 7* U* n O*`, `wszelkiegpzokładacsta`).
- On `crop_s28_g03.jpg` (line 2), glyph 9 is `7` (`g`, `TR0`) and glyph 10 is `r` (Gamma, `TL0`) with a small visible speck/dot above its top bar — accounting for why `s28-g03` alone was transcribed `r*`. Per live `targets/wessel1771/reading.md` (`wszelkiegp → wszelkiego`), glyph 10 is lexically **`o` (`L*`)** in *wszelkiego*, **NOT a `p` at all**. Thus **`42 / 42` actual `p` positions** in `consensus_decrypt.txt` are bare `r`.
- Our earlier reading of 23 dotted `r*` positions on the left column projected the 10 April right-column form onto bare left-column ink and is withdrawn.

### (b) CONFIRMED ON SCAN 29: `s29-g11` `U**` = Flipped `n**` (`r`, *proiektami*), and Factual Contradiction in `NOTES.md`

- Across all **1,379 tokens** of `consensus_decrypt.txt`, **`U**` occurs EXACTLY ONCE (`1×`)**, on **`s29-g11`**:
  - Glyphs: `r U** L* O** L O n O* J O** D O** O* D D* O* J O**`
  - Under current `key.tsv` (`U** = h`): `phoiektamiziazdami` (non-word *phoiektami*).
  - Treating `U**` as a **single-token vertical flip of `n** = r`** (open at top rather than bottom, with two interior dots clearly visible in `fig_wessel1771_ink_proof.png` Panel C / `crop_s29_6to.jpg` far left of L2): **`proiektamiziazdami`** (exact Polish ***proiektami***, matching `reading.md`).
- **Factual contradiction flagged in `targets/wessel1771/NOTES.md`:** Lines **19, 57, and 63** state **`"U** = h (in ch)"`** (and line 47 lists `U** = h` outside the frozen key). In fact, in `consensus_decrypt.txt`:
  - **`0 / 10`** `"ch"` digraphs use `U**`.
  - **`10 / 10`** lexical `"ch"` digraphs use **`J**`** (out of **`12`** total `J**` occurrences):
    - `8` raw `7* J**`: `s27-g10` (raw `chiey`, pencil gloss `h iey`, reading `{chciey}`), `s28-g05`, `s28-g09`, `s28-g10`, `s28-g16`, `s28-g17`, `s28-g19`, `s29-g03`;
    - `1` raw `? J**`: `s27-g08` (raw `_hwacic`, reading `[chwalić]`);
    - `1` raw `7 J**`: `s28-g02` (raw `ghiey`, missing dot on `7* = c` and second `c`, reading `{Chciey}`);
    - plus **`2` standalone `h`**: `s27-g12` (raw `bohmsz`, `{Bohusz}`) and `s29-g19` (raw `zhonorb`, `{honorem}`).
    - *(Note: Dan Bourdeau's PR `#2697` comment `#7846083853` to `@bdudout` compressed this summary to `"all 12 'ch' are J**"`; precisely, 10 of 12 `J**` are in lexical `"ch"` and 2 are standalone `h`, while 0 `"ch"` use `U**`.)*
  - Once `s29-g11` is read as a vertically flipped `n** = r`, **`key.tsv` line 29 (`U**\th`) has `0` remaining attestations** in `consensus_decrypt.txt`.

Suggested factual update to `targets/wessel1771/`: remove `"U** = h (in ch)"` from `NOTES.md` lines 19/57/63 (and line 47 / `key.tsv` line 29), recording `s29-g11` as a single-token vertical flip of `n** = r` (*proiektami*). No change to `bare r = p` or `D** = f`.

## 3. Native-Scan Confirmation — `ogrodzki1774` (`s584` L13)

On **`ogrodzki1774/crop_s584_L11_L16.jpg`** (1260×481, native crop of AGAD ZbPop 84 scan 584 lower half, line 13 after `660a`), the ink unmistakably reads **`1019.`** (`1019 = Moskwa` in `targets/ogrodzki1774/key/key_spa_v5.tsv`, confirming Malcolm McBratney's / Dan's ink check; expected `1009 = Francuski` for the French envoy de Paulmy, alongside `109 gu` vs. `108 go`, as documented in `dudout/READING_s584_dudout.md`).

## 4. Exact Token Comparison Table (`verify_wessel_sortie01.py`)

| Metric | Cyphersolver `consensus_decrypt.txt` | Our earlier draft `transcription_johansson_lines.tsv` (NOT replacement) |
|---|---|---|
| Lines | 75 | 75 |
| Tokens | 1,379 | 1,356 |
| Bare `r` (`TL0`) | 42 | 45 |
| Dotted `r*` (`TL1`) | 1 (`s28-g03`) | 0 |
| `r**` (`TL2`) | 9 | 9 |
| `U**` | 1 (`s29-g11`, *proiektami*) | 1 (`s29-g11`, *proiektami*; earlier script had 9) |
| `J**` | 12 (`10` in `ch`, `2` standalone `h`) | 11 |
| `D**` (`f`) | 4 (`s27-g05` ×2, `s27-g07`, `s27-g14`) | 0 (missed) |
| `ch` using `U**` | 0 | 0 |

## 5. Reproduction & Files

- `wessel1771/verify_wessel_sortie01.py` (exit `0`)
- `wessel1771/wessel_sortie01_stats.json`
- `wessel1771/fig_wessel1771_ink_proof.png` (identical SHA-256 to artifact dir copy)
- `wessel1771/crop_s28_g03.jpg`, `wessel1771/crop_s27_3tio.jpg`, `wessel1771/crop_s29_6to.jpg`
- `ogrodzki1774/crop_s584_L11_L16.jpg`
