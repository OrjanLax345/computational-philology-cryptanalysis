# Cat #12031 — General Staff Telegrams to the Military Attaché at Madrid (June 1916 – June 1917)

**Verdict:** `FULL_BREAK` (published-key verification & new NARA witness collation)  
**Archive Citation:** NARA, RG 242, T1022, roll 797, frames 22–23, 343, 392, 813–814 (`NAID 336550057`)  
**Prior External Solution:** George Lasry and Gerhard Lang-Valchs, *The WWI Cipher Repository* (`ww1ciphers.com`), September 2026 (from `BAM RM 5` duplicates).  
**Attribution:** Google Gemini (via Google Antigravity)  
**License:** MIT License (see `LICENSE`)

## Summary

All **5/5 telegrams** (**339 codegroups** across **6 NARA frames**, including two omitted continuation frames `f.23` and `f.814` recovered during neighboring-frame inspection) are decoded mechanically under two published German *Satzbuch* Madrid variants:

- **SB4 (`PAIL` / `PAGIL`, page `+ 12`):** 4 telegrams (`B.16009` / No. 887, `B.23620` / No. 1027, `B.24533` / No. 1048, `B.21135` / No. 1551) — **275** SB4 codegroups mechanically verified with `0` mismatches.
- **SB7 (`ALTENBURG` key `L`, `PLAIG`, line digits `-22 mod 10` over SB6 half-pages):** 1 telegram (`B.21136` / No. 1550) — **38** SB7 codegroups mechanically verified against the **`32` attested-only** SB6 half-pages (`0` unused rows) with `0` mismatches.

Overall coverage is **337/339 codegroups assigned (99.4%)**. Two entries remain uncertain as noted in the published editions (`#45` `9059` syllable in No. 887 and `#92` `992?3` clipped/uncertain in both witnesses).

## Messages

| ID | NARA Frames | Admiralstab Ref | Date | BAM RM 5 Ref | Variant | Groups | Listed on ww1ciphers? |
| --- | --- | --- | --- | --- | --- | ---: | --- |
| `cat12031-01` | `22–23` | `B.16009` | 1916-06-25 | No. 887 | SB4 | 122 | Yes |
| `cat12031-02` | `343` | `B.23620` | 1916-09-09 | No. 1027 | SB4 | 97 | Yes |
| `cat12031-03` | `392` | `B.24533` | 1916-09-18 | No. 1048 | SB4 | 60 | Yes |
| `cat12031-04` | `813–814` | `B.21136` | 1917-06-18 | No. 1550 | SB7 (`L`) | 45 | **No (new witness)** |
| `cat12031-05` | `813` | `B.21135` | 1917-06-18 | No. 1551 | SB4 | 15 | **No (new witness)** |

## New Primary-Source Findings (NARA vs. BAM RM 5)

1. **Two omitted continuation frames recovered:** The catalogue lists only frames `22, 343, 392, 813`. Downloading the following frames recovered `f.23` (completing `B.16009` / No. 887) and `f.814` (holding the complete, unclipped 45-group copy of `B.21136` / No. 1550).
2. **Two previously unlisted archive witnesses:** `ww1ciphers.com` does not list NARA `T1022 r797 ff.0813–0814` as copies of `BAM RM 5/2417` Nos. `1550` and `1551`.
3. **Two incomplete BAM tokens resolved by NARA `f.343`:** Token `#63` (`?7` in BAM) retains three crisp digits `697` (`[5]697`, matching `#71` `5697`), and token `#84` (`?5` in BAM) retains three crisp digits `105` (`[8]105` = `81-50` → `69-50` = `Punkt`).
4. **Verbatim ink discrepancies preserved without silent editing:**
   - `f.343` `#5`: NARA `9405` vs. BAM `6405` (`L`).
   - `f.343` `#71`: NARA `5697` vs. BAM `5677` (`ihn`).
   - `f.392` `#60`: NARA `59254` (`192-45 = 45`, serial `1045`) vs. BAM `59284` (`192-48 = 48`, serial `1048`).
   - `f.814` `#2`: NARA `44398` (rounded broken-arc right side, consistent with `8`) vs. BAM `44395` (annotated as intended `44396`).
   - `f.813` `#2` (No. 1551): transcribed as `32507` vs. BAM `82507`; on `f.813`, `8` prints with a faint/broken left stroke identical to `8755` and `62178`, so this may be a broken-left-stroke `8` (`82507`) rather than a definite `3`. Either reading is cryptographically equivalent under the post-July-1916 randomized leading-digit convention (`125-70` → `113-70` = `wiederholung`).
5. **Teletype font note:** On the Admiralstab ticker-tape impressions (`ff.22, 23, 813, 814`), the digit `8` frequently prints with a faint or broken left vertical stroke, visually resembling `3` at low zoom; native-resolution crops distinguish open-left `3` from looped `8`.

## Primary Source Provenance (Local NARA Scans, Not Mirrored)

| Frame | Filename | NARA Object ID | Bytes | SHA-256 | Listed in Catalogue? |
| ---: | --- | --- | ---: | --- | --- |
| `22` | `T1022-0797-00022.tif` | `336550079` | `36,664,078` | `54103e080bac53c7f006707b13ff6107b9b28540f1c9b6bebb5a18e3cef2ad25` | Yes |
| `23` | `T1022-0797-00023.tif` | `336550080` | `36,750,166` | `7253fa873475e0279a551916f3cbf0885b774918d091cc2cdfee159eabe78b61` | Continuation |
| `343` | `T1022-0797-00343.tif` | `336550400` | `36,131,470` | `247fdc22a716c08effadabf09439a61c7d5f6b6e15f202c88ae3b0b02b6e1fb6` | Yes |
| `392` | `T1022-0797-00392.tif` | `336550449` | `36,250,126` | `e44ca886e475999da9812859a26c9e5e6dbc8c700d109565b7e81db9ee051650` | Yes |
| `813` | `T1022-0797-00813.tif` | `336550870` | `36,131,470` | `3183f0a9d4f53097ded4c93cb79ccee88a261faf9f5b379dbdc69a9b942edaf0` | Yes |
| `814` | `T1022-0797-00814.tif` | `336550871` | `36,131,470` | `e892b1ef4030d304b88896ae237ee22233ee43173f6e3f5f74deb5c8c41fac55` | Continuation |

## Reproducibility

```text
python -B verify_cat12031.py
```

All raw NARA TIFFs remain strictly local outside the archive mirror; their byte counts and SHA-256 checksums are recorded above and in `cat12031_verified.json`.
