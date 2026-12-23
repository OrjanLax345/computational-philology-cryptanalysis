# Catalogue #11654 — Number-and-Sign Cipher Postcard (Marion to Appleton, Wis., 1908)

**Verdict:** `FULL_BREAK`
**Licence:** MIT License (see `LICENSE`).
**Archive-mirror-only record.** No raw scans are embedded or committed.

## 1. Source Metadata & Checksums

- **Catalogue ID:** 11654
- **HCPortal ID / code:** 1499 / `pc_hcp_180`
- **Shelfmark:** HCPortal collection, HCPortal 1499, `pc_hcp_180`
- **Postmark:** `MARION / NOV 14 / 8PM / 1908 / WIS.` (portal records 13 November)
- **Addressee (clear text):** Guinevere Laubenstein, 702. Durky. St. [Durkee St.], Appleton, Wis.
- **Picture side caption:** `GARFIELD AVE. MARION, WIS. No. 1`
- **Picture side plaintext:** "Does this look familiar to you? Hope you'll be down for the dance (ahem) Yes I really do. I've been having a grand time this vacation I can tell you."
- **Source scans (SHA-256 verified against local archival downloads):**
  - `pc_hcp_180_adr-large.jpg` (`adr_large.jpg`, 1024×674, 115140 bytes): `385317ea96169b6157f078541268713759bd0730c0ffebb9bc2ad2e06a4207c5`
  - `pc_hcp_180_pic-large.jpg` (`pic_large.jpg`, 1024×674, 110619 bytes): `bd1987e1d1023099b5dbc63690a074b67828aec27885c24cae93e9cf2b46a44c`
- **Note on prior context:** This break is ciphertext-only with respect to key material. Clear-text envelope details (`Guinevere`, Marion/Appleton, 1908) are present on the card and were consulted only after recovery to confirm `L1W2` `GUIN` and `L10W3` `GED`.

## 2. Cipher System & Key Structure

The correspondence side (rotated 90° clockwise relative to the printed header) carries a **10-line, 40-token, 138-cipher-glyph English monoalphabetic substitution cipher** using digits and punctuation/signs.

- **Regular numeric stem (`A`–`I`):** `A=1, B=2, C=3, D=4, F=6, G=7, H=8, I=9`, with **`E`** masked by `o-` (small circle with upper-right horizontal bar) instead of `5`.
- **Distinct visual pairs verified at 6×–8× native zoom (zero silent merges):**
  - `T` (`tt`, **1** horizontal crossbar across 2 slanted verticals, 8×) vs. `U` (`#`, **2** horizontal crossbars across 2 slanted verticals, 9×) — 17/17 cleanly separated across the card; `L7W4` (`BUT`) places both forms side by side.
  - `E` (`o-`, circle + upper-right dash, 16×) vs. `P` (`o`, plain circle, 5×).
  - `S` (`-.`, dash with sub-dot, 9×) vs. `N` (`-`, plain dash, 6×).
  - `A` (`1`, straight slanted stroke, 8×) vs. `L` (`/`, curved upward-right stroke, 8×).
  - `M` (`*`, three-stroke asterisk, 4×) vs. `K` (`+`, two-stroke cross, 1×).
- **Bijectivity & attestation split:** **22 active key entries = 18 attested >=2× + 4 singletons (1×: `B`, `C`, `F`, `K`)**. Unattested letters: `J, Q, X, Z`. Zero 0-occurrence entries; 100% bijective.

## 3. Metrics Summary

- **Strict decoded glyphs:** `138/138` (`100.0%`)
- **Strict words matching editorial reading:** `38/40` (`95.0%`)
- **Forward re-encryption of strict transcription:** exact (`True`)
- **Key entries:** `22` (`18` >=2×, `4` singletons `1×`)
- **Index of Coincidence (138 cipher glyphs):** `0.0572`

## 4. Strict Raw Decode vs. Editorial Reading

```
L01: DEAR GUIN                | DEAR GUIN
L02: I SOPPOSE THAT           | I SUPPOSE THAT
L03: YOU WERE RATHER          | YOU WERE RATHER
L04: SURPRISED TO HAVE        | SURPRISED TO HAVE
L05: ME CALL YOU UP.          | ME CALL YOU UP.
L06: WAN AW FULLY SORRY I DID | WAS AW FULLY SORRY I DID
L07: NT SEE YOU BUT NEVER     | NT SEE YOU BUT NEVER
L08: M IND I WILL SOME TIME.  | M IND I WILL SOME TIME.
L09: I HOPE YOU WILL ANS      | I HOPE YOU WILL ANS
L10: THIS "KIDDO" GED         | THIS "KIDDO" GED
```

**Editorial flowing text:** "Dear Guin, I suppose that you were rather surprised to have me call you up. Was awfully sorry I didn't see you, but never mind, I will some time. I hope you will ans[wer] this, 'Kiddo.' — Ged"

## 5. Paleographic Notes & Raw-Ink Anomalies (Not Silently Normalized)

1. **`L2W2` `SOPPOSE` (for `SUPPOSE`):** Both semicolon tokens (`;`) are identical dot-over-hook forms at 6× zoom; the writer encoded `O` rather than `U` (`#`).
2. **`L6W1` `WAN` (for `WAS`):** The final plain dash (`-`) sits directly above the dark pre-printed `O`/`R` of `CORRESPONDENCE`; darker ink overlap on printed `R` is consistent with an omitted or visually occluded sub-dot distinguishing `S` (`-.`) from `N` (`-`).
3. **`L6W2–L6W3` `AW FULLY`:** Clear word gap splits `AWFULLY`.
4. **`L6W6–L7W1` `DID / NT`:** Contraction `DIDN'T` breaks across lines with no hyphen or apostrophe.
5. **`L8W1–L8W2` `M IND`:** Slight handwriting gap separates `M` (`*`) from `IND`.
6. **`L8W6` `TIME.`:** Plain baseline period `.` sits beneath the floating upper-right bar belonging to `O_BAR` (`E`).
7. **`L9W5` `ANS`:** Period 1908 postcard abbreviation for `answer`.
8. **`L4W2` `TO`:** Wide single one-bar `T` glyph (`49×36 px` at rotated native crop) followed by `;` (`O`); pixel-grid inspection confirms two slanted legs and one crossbar rather than doubled `TT`.
9. **`L10W1` `THIS`:** `H` (`8`) and `I` (`9`) are crossed by the `MARION` postmark arc; `T` (`tt`) and `S` (`-.`) sit in clear margin.
10. **`L10W3` `GED`:** Uses `D7` (`7`), matching `L1W2` `GUIN` (not `N`, which is `-`); likely sender initials (`G.E.D.`) or nickname.

## 6. Reproducible Verification

- `replay_cat11654.py`: read-only by default; `--write` regenerates `verified_cat11654.json`, `cat11654_key.tsv`, and `cat11654_words.tsv`.
- `verify_cat11654.py`: standalone verifier confirming whitelist presence, key bijectivity and non-zero attestation, word-by-word decode parity, report/draft SHA-256 and metric parity, and read-only replay invariance.
