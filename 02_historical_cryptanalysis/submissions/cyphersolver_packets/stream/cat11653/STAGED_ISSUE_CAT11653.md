> **STAGED ARCHIVE-ONLY** — Not for automated submission. Archive mirror copy pending explicit review.

# Solution: catalogue 11653 — 1907 sign-alphabet cipher postcard to Kittie Breen (HCPortal 1515 / `pc_hcp_196`)

**Verdict:** `FULL_BREAK`  
**License:** MIT License (all transcriptions, key tables, and replay scripts are licensed under the MIT License; raw images are not redistributed).  
**Source:** HCPortal collection, `pc_hcp_196` (`https://crypto.hcportal.eu/dashboard/cryptograms/1515`), postmarked Monroe, N.Y., 1 October 1907 (1-cent green Franklin stamp), addressed to Miss Kittie Breen, Monroe, N.Y.

## Strict Programmatic Decode (`107/107 = 100.0%` glyphs; `31/31 = 100.0%` complete words)

```text
CUTE, KID, YOU, ARE,
YES, KID, BUT, WHAT
GOOD, DOES, IT, DO
ME, IFI, WAS,
SITUATED, DIFFER
ENTLY, I, WOULD
HAVE, SAID, SO, LONG,
AGO, NOW, DONT,
LAUGH, YOU, R, PAL.
```

**Contextual English reading:**  
> *"Cute, kid, you are, yes, kid, but what good does it do me, if I was situated differently, I would have said so long ago, now don't laugh, you r pal."*

## Key Recovery & Visual Verification Notes

- **`22` plaintext letters** (`17` attested `>=2x`: `ADEFGHIKLNORSTUWY`; `5` attested `1x`: `BCMPV`) across **`27` visually distinct drawn glyph forms** (all variants kept separate in `cat11653_key.tsv` with zero silent merges).
- **Systematic undotted vs. dotted pairs:** `A/O`, `E/N`, `G/H`, `R/Y`, `C/U`, `D/S`, and `F/P`.
- **`M_eq` vs. `W_bar`/`W_rot`:** `L4W1#1` (`ME`) is a plain empty double horizontal bar (`=`, no center mark), distinct from `W_bar` (`工`, with vertical center bar in `WHAT`, `WOULD`, `NOW`) and `W_rot` (`H`, 90°-rotated `工` in `WAS`).
- **`F_open`/`F_loop` vs. `P_dots`:** `L9W4#1` (`PAL`) carries two distinct pencil dots (left curve + right trough), contrasting with undotted `F` in `IFI` and `DIFFER`.
- **`O_down` / `O_left`:** Same dotted 3-sided square rotated 90 degrees (`L1W3 YOU == L9W2 YOU`).
- **`S_dots` / `S_bar`:** Both X-variants map to `S` (`S_dots` 4× in `YES`, `DOES`, `WAS`, `SO`; `S_bar` 2× in `SITUATED`, `SAID`). `SITUATED` is the unique English match for `^.I.U.TED$`, excluding `P` for `S_bar`.
- **Word-boundary quirks preserved verbatim:** `IFI` (`L4W2`, unspaced), `YOU, R` (`L9W2–L9W3`, split across comma), `DONT` (`L8W3`, no apostrophe).

## Verified Local Source Digests

| Source File | Bytes | SHA-256 |
|---|---:|---|
| `pc_hcp_196_adr-large.jpg` | 122605 | `754fb9893ce3ae4f25a1d2e5af4b4fe9ff44b8317fc445a880538cb2a124b9cc` |
| `pc_hcp_196_pic-large.jpg` | 102948 | `6a3b27ad9bcb08857ae2e40184d07217442790753c8cd3a7699d1ec4ec8f2ad4` |
| `hcportal_1515.html` | 690 | `afbc44d396c91b92624ff561385603e62459fb1a79ba807010463891706b8e15` |

## Reproduction

```text
python -B replay_cat11653.py
python -B verify_cat11653.py
```

`replay_cat11653.py` is read-only by default (pass `--write` to regenerate JSON/TSVs). Licensed under the MIT License.
