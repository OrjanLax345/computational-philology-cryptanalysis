> **STAGED ARCHIVE-ONLY** — Prepared solely for the internal archive mirror; not submitted upstream.

# Solution: Catalogue #11654 (HCPortal 1499, `pc_hcp_180`) — 1908 Marion–Appleton Number-and-Sign Postcard

**Verdict:** `FULL_BREAK`
**License:** MIT License (`LICENSE`).

## Summary

The 1908 postcard addressed to Guinevere Laubenstein (702. Durky. St. [Durkee St.], Appleton, Wis.; postmarked Marion, Wis., 14 November 1908) bears a 10-line, 40-token, 138-cipher-glyph English monoalphabetic substitution cipher on its correspondence side. The key maps `A`–`I` sequentially to digits `1`–`9` except `E` (`o-`, circle with upper-right bar, masking `5`) and assigns punctuation/signs to the remaining attested letters, keeping one-bar `T` (`tt`, 8×) cleanly distinct from two-bar `U` (`#`, 9×).

- **Strict decoded glyphs:** `138/138` (`100.0%`)
- **Strict words matching editorial reading:** `38/40` (`95.0%`)
- **Key entries:** `22` active (`18` attested >=2×, `4` singletons `1×`: `B`, `C`, `F`, `K`; unattested: `J, Q, X, Z`)
- **Forward re-encryption:** exact match on strict transcription (`True`)
- **Index of Coincidence (138 cipher glyphs):** `0.0572`
- **Ciphertext-only with respect to key material:** clear-text address/postmark metadata was used only to cross-check `L1W2` `GUIN` against addressee `Guinevere`.

## Source Checksums (No Raw Images Included)

- `pc_hcp_180_adr-large.jpg` (`adr_large.jpg`, 1024×674, 115140 bytes): `385317ea96169b6157f078541268713759bd0730c0ffebb9bc2ad2e06a4207c5`
- `pc_hcp_180_pic-large.jpg` (`pic_large.jpg`, 1024×674, 110619 bytes): `bd1987e1d1023099b5dbc63690a074b67828aec27885c24cae93e9cf2b46a44c`

## Strict Raw Unedited Decode

```
L01: DEAR GUIN
L02: I SOPPOSE THAT
L03: YOU WERE RATHER
L04: SURPRISED TO HAVE
L05: ME CALL YOU UP.
L06: WAN AW FULLY SORRY I DID
L07: NT SEE YOU BUT NEVER
L08: M IND I WILL SOME TIME.
L09: I HOPE YOU WILL ANS
L10: THIS "KIDDO" GED
```

**Editorial notes:** `L2W2` `SOPPOSE` (writer encoded `;`=`O` for `SUPPOSE`), `L6W1` `WAN` (plain `-` over printed `O`/`R` of `CORRESPONDENCE`, darker overlap on `R` consistent with an omitted or occluded sub-dot for `WAS`), `L6W2–W3` `AW FULLY` (`AWFULLY`), `L6W6–L7W1` `DID / NT` (`DIDN'T`), `L8W1–W2` `M IND` (`MIND`), `L8W6` `TIME.` (baseline period beneath `O_BAR` bar), `L9W5` `ANS` (1908 abbreviation for `answer`), `L10W3` `GED` (initials/nickname sharing `7`=`G` with `GUIN`).

## Verification Files

See `cat11654_key.tsv`, `cat11654_words.tsv`, `verified_cat11654.json`, `replay_cat11654.py`, and standalone `verify_cat11654.py`.
