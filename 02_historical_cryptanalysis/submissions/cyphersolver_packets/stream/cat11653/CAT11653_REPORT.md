# Catalogue #11653 — Sign-Alphabet Cipher Postcard to Kittie Breen (Monroe, NY, 1907)

**Verdict:** `FULL_BREAK`  
**License:** MIT License (see `LICENSE`)  
**Source:** HCPortal collection, HCPortal 1515, `pc_hcp_196` (`https://crypto.hcportal.eu/dashboard/cryptograms/1515`).  
**Addressee:** Miss Kittie Breen, Monroe, N.Y.  
**Postmark:** `MONROE / OCT 1 / 1907 / N.Y.` (1-cent green Franklin stamp).  
**Printer Credit:** W. P. Doremus, Photographer, Monroe, N.Y. and Eustis, Fla.

## 1. Result Summary

This 9-line, 31-word (`107`-glyph) geometric sign-alphabet postcard is completely decoded into idiomatic 1907 American English.

- **Strict programmatic decode:** **`107/107` (`100.0%`)** glyphs, **`31/31` (`100.0%`)** complete words.
- **Alphabet recovered:** **`22` plaintext letters** (`17` attested `>=2x`: `ADEFGHIKLNORSTUWY`; `5` attested `1x`: `BCMPV`) across **`27` visually distinct drawn glyph forms** (all orientation/stroke variants kept separate in `cat11653_key.tsv` with zero silent merges).

### Line-by-Line Strict Decode vs. Editorial Gloss

| Line | Strict Programmatic Decode | Editorial Gloss |
|---:|---|---|
| 1 | `CUTE, KID, YOU, ARE,` | `CUTE, KID, YOU, ARE,` |
| 2 | `YES, KID, BUT, WHAT` | `YES, KID, BUT, WHAT` |
| 3 | `GOOD, DOES, IT, DO` | `GOOD, DOES, IT, DO` |
| 4 | `ME, IFI, WAS,` | `ME, if I, WAS,` |
| 5 | `SITUATED, DIFFER` | `SITUATED, DIFFER` |
| 6 | `ENTLY, I, WOULD` | `ENTLY, I, WOULD` |
| 7 | `HAVE, SAID, SO, LONG,` | `HAVE, SAID, SO, LONG,` |
| 8 | `AGO, NOW, DONT,` | `AGO, NOW, DONT,` |
| 9 | `LAUGH, YOU, R, PAL.` | `LAUGH, YOU, R, PAL.` |

**Continuous English reading:**  
> *"Cute, kid, you are, yes, kid, but what good does it do me, if I was situated differently, I would have said so long ago, now don't laugh, you r pal."*

## 2. Key Architecture & Visual Variant Notes

1. **Systematic undotted vs. dotted pair architecture:** `A/O` (`⊓`/`⊓̇,⊐̇`), `E/N` (`⊔`/`⊔̇`), `G/H` (`□`/`▣`), `R/Y` (`◁`/`◁̇`), `C/U` (`|`/`·|·`), `D/S` (`×`/`×̇`), and `F/P` (`~`/`~:`).
2. **`M_eq` vs. `W_bar` / `W_rot`:** `M_eq` (`=`, plain empty double horizontal bar, zero center mark, 1× `L4W1#1 ME`) is cleanly distinct from `W_bar` (`工`, double horizontal bar with vertical center bar, 3×: `L2W4#1 WHAT`, `L6W3#1 WOULD`, `L8W2#3 NOW`) and `W_rot` (`H`, 90°-rotated `工`, 1×: `L4W3#1 WAS`).
3. **`F_open` / `F_loop` vs. `P_dots`:** `F_open` (`L4W2#2 IFI`, `L5W2#3 DIFFER`) and `F_loop` (`L5W2#4 DIFFER`, closed left curl) are undotted horizontal S-curves; `P_dots` (`L9W4#1 PAL`) carries two prominent pencil dots (inside the left curve and right trough), pairing directly with `F`.
4. **`O_down` vs. `O_left`:** Same dotted 3-sided square rotated 90 degrees (`O_down` in lines 1–3, 5×; `O_left` in lines 6–9, 7×). Confirmed identically by `L1W3` (`YOU`) and `L9W2` (`YOU`).
5. **`S_dots` vs. `S_bar`:** Both visually distinct X-variants decode to `S` (`S_dots` 4× in `YES`, `DOES`, `WAS`, `SO`; `S_bar` 2× in `SITUATED`, `SAID`). `SITUATED` is the unique English match for `^.I.U.TED$`, ruling out `P` for `S_bar`.
6. **Minor handwriting/punctuation quirks preserved verbatim:** `L4W2` runs `IFI` together without a space; `L9W2–L9W3` splits `YOUR` across a comma (`YOU, R`); `L8W3` omits the apostrophe in `DONT`; `L6W2` (`I_arch`) has a faint/missing dot under the watermark line; `L5W1#5` (`A_sq` in `SITUATED`) and `L8W1#2` (`G_box` in `AGO`) are slightly slanted.

## 3. Reproduction & Source File Digests

Run `python -B replay_cat11653.py` (read-only by default; pass `--write` to regenerate JSON/TSVs) and `python -B verify_cat11653.py`. Raw postcard scans are not bundled.

| Local Source File | Bytes | SHA-256 |
|---|---:|---|
| `pc_hcp_196_adr-large.jpg` | 122605 | `754fb9893ce3ae4f25a1d2e5af4b4fe9ff44b8317fc445a880538cb2a124b9cc` |
| `pc_hcp_196_pic-large.jpg` | 102948 | `6a3b27ad9bcb08857ae2e40184d07217442790753c8cd3a7699d1ec4ec8f2ad4` |
| `hcportal_1515.html` | 690 | `afbc44d396c91b92624ff561385603e62459fb1a79ba807010463891706b8e15` |
