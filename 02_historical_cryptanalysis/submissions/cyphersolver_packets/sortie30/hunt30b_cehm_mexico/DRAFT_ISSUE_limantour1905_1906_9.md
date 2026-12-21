# limantour1905 (catalogue 1461): ten unextracted Speyer & Co. cipher telegrams (CDLIV.2a.1906.9 & 1905.12.74/76p5) plus official Supplement Lists No. 9 & No. 10 (+175 net code entries)

License: MIT (text, transcriptions, codebook TSV, and replay script). **No archival images are embedded or redistributed**; source scans are referenced by CEHM-Carso shelfmark and SHA-256 digest only.

## Summary

Following the baseline established in `targets/limantour1905/` (Brice Dudout: `key_frozen.tsv` [109] union `key.tsv` [41] = 147 unique entries; Craig Vander Galien `#2459` for the 12.31 translation; `speyer1904/` data PR `#2762`) and our earlier 1905 extension (issue `#2985`, 118 unique codes / 96 strict `NEW`), this contribution documents:

1. **Ten previously unextracted Speyer & Co. cipher–translation pairs (283 declared words)** from CEHM-Carso Fondo CDLIV — **8** from file `CDLIV.2a.1906.9` (March 1906, 264 declared words) and **2** from `CDLIV.2a.1905.12` (July 1905, 19 declared words) — each backed by contemporary double or triple witnesses (telegraph form + typed translation and/or signed Speyer & Co. confirmation letter on 24 & 26 Pine Street letterhead).
2. **Two official printed Speyer & Co. codebook supplement lists** in `CDLIV.2a.1906.9`:
   - **List No. 9** (`CDLIV.2a.1906.9.2`, page 2; cover letter 12 Jan 1906, effective 1 Feb 1906): **47 entries** with codebook page numbers (pp. 39–555).
   - **List No. 10** (`CDLIV.2a.1906.9.18`, page 2; cover letter 12 Apr 1906, effective 1 May 1906): **28 entries** with codebook page numbers (pp. 45–489), plus a page 621 routing instruction (`Use page for transactions in Missouri, Kansas & Texas 4 1/2's.`).
3. **Key-boundary refinement (independently matching `speyer1904/table_1904.tsv`):** Cross-reading `1905.12.53 p2` (`Subtenses suedpoles ... revincing helmless`), `1905.12.74 p2` (`Subtenses you hidebound ... revincing heroical`), `1905.12.76 p5` (`obliged suedsonne for`), and `1906.9.15 p1` (`proposed by suedpoles`) establishes:
   - `subtenses` = `we have written` (refines `key_frozen.tsv` line 93 `we have`)
   - `suedpoles` = `you` (refines `key_frozen.tsv` line 94 `written you`; matches `table_1904.tsv` Grade A)
   - `suedsonne` = `to you` (refines `#2985` `you`, leaving `repinserit` = `leave it`; matches `table_1904.tsv` Grade A)
   - `revincing` = `letter` (attested twice in `12.53 p2` and `12.74 p2`, omitted from `key_frozen.tsv`; matches `table_1904.tsv` Grade B)
4. **Cross-witness note on `salzhecht` (`12.31`, already listed as unreviewed `S1` in PR `#2762`):** Not claimed as a new break here. Direct inspection of `CDLIV.2a.1904.11.61 p1` line 10 confirms `spaetkost stecken steps salzhecht but` aligned against `p3` `taken urgent steps Paris, but` — corroborating the `salzhecht = Paris` candidate in `targets/limantour1905/NOTES.md` line 156 and informing `speyer1904/CONFLICTS_suite.md` (`outlast` / `salzhecht`). On `1904.11.61 p3`, the word matching `renatavit` is visibly overtyped (`needed`/`issued`), whereas `renativit`/`renatavit` = `issued` is independently verified three times in `1905.12.76 p1`, `1906.9.12 p9`, and `1906.9.13 p6`.

## Counts and Cross-Check

Cross-checked against the combined union of `key_frozen.tsv` (`109`), `key.tsv` (`41`; union `147`), and issue `#2985` (`118` rows; combined union `249` distinct keys):

| Category | Count |
|---|---:|
| Total unique codes in `clave_speyer_1906_extension.tsv` | **208** |
| Strict `NEW` (from 10 telegrams) | **100** |
| `SUPPLEMENT_OFFICIAL` (Lists No. 9 [47] + No. 10 [28]) | **75** |
| `CONFIRMS_FROZEN` | 8 |
| `CONFIRMS_KEY_TSV` | 4 |
| `CONFIRMS_2985` | 7 |
| `INFLECTION_OF_FROZEN` | 3 |
| `VARIANT_OF_2985` | 4 |
| `REFINES_FROZEN_BOUNDARY` | 2 |
| `REFINES_2985_BOUNDARY` | 1 |
| `AMBIGUOUS_SPAN` (`utoerungto`, `antappen`, `alpentrift`, `armlaenge`) | 4 |
| Unexplained contradictions vs. live keys | **0** |
| Projected union (`249` + `100 NEW` + `75 OFFICIAL`) | **424** |

**Cross-check vs `speyer1904/table_1904.tsv` (reference data, PR `#2762`, not merged as key):** Of the `100` `NEW` entries relative to the 1905 union (`249`), **`11`** (`phaedimus`, `peetlap`, `schlagwerk`, `runcario`, `oberschiff`, `pappilho`, `schuttbett`, `rejetable`, `ruheposten`, `regagado`, `revincing`) independently match live `targets/limantour1905/speyer1904/table_1904.tsv` (**`25/25`** total overlaps across all `208` rows agree with **`0` contradictions**, supporting 1904→1905→1906 single-book continuity and leaving `89` telegram + `75` official = **`+164`** strictly new even against `1904 ∪ 1905`).

### Date-Section Monotonicity (`8/8` strictly ordered)

`hawbuck` (23 Feb) < `hawfinch` (24 Feb) < `headful` (16 Mar) < `heliolatry` (20 Apr) < `helmles` (24 Apr) < `hemigale` (6 May) < `heroical` (10 Jun) < `hidebound` (30 Jun)

## Ten Verified Cipher–Translation Pairs

| Record ID | Date | No. | Declared Words | Witnesses & Notes |
|---|---|---|---:|---|
| `CDLIV.2a.1906.9.12p2` | 1906-03-01 | 252 | 15 | Double witness: telegraph form (p2) + typed translation (p3). |
| `CDLIV.2a.1906.9.12p6` | 1906-03-05 | 199 | 3 | Triple witness: telegraph form (p6) + typed translation (p7) + signed Speyer & Co. letter (p12). Word count 3 excludes signature 'medikus'. |
| `CDLIV.2a.1906.9.12p8_p10` | 1906-03-05 | 215 | 90 | Triple witness: telegraph form (p8-p10) + typed translation (p11, clerk wrote 'stock exchange?' in ink) + signed Speyer & Co. letter (p12, confirms 'first class Stock Exchange collateral 5 1/2%; one year's money scarcely offered.' and 'bonds' after '$3,000,000.'). Red-pencil underline on p10 marks 'soplenlos pintado'. |
| `CDLIV.2a.1906.9.13p1_p2` | 1906-03-06 | 201 | 54 | Triple witness: telegraph form (p1-p2) + typed translation (p3, clerk crossed out line-skip 'expect difficulties will be averted' and inserted 'préstamos') + signed Speyer & Co. letter (p4, headed 'MEXICAN BANK OF COMMERCE.', handwritten PS naming Dr. Bergmann). |
| `CDLIV.2a.1906.9.13p6` | 1906-03-07 | 107 | 30 | Triple witness: telegraph form (p6) + typed translation (p7, clerk misread clear letter 'c' as '6' in 'section 6' and 'J & J' as 'II & J') + signed Speyer & Co. letter (p9). Clear pencil '+' mark above 'section c'. |
| `CDLIV.2a.1906.9.13p11` | 1906-03-08 | 292 | 17 | Double witness: telegraph form (p11, circled 'no sig') + typed translation (p12). |
| `CDLIV.2a.1906.9.13p14` | 1906-03-09 | 71 | 32 | Double witness: telegraph form (p14, 'no sig.') + typed translation (p15, 'iquals' typo for 'equals'). |
| `CDLIV.2a.1906.9.15p1` | 1906-03-23 | 257 | 23 | Triple witness: telegraph form (p1) + typed translation (p2, typo 'wekk') + signed Speyer & Co. letter (p3, confirms 'next week.'). |
| `CDLIV.2a.1905.12.74p2` | 1905-07-07 | 92 | 9 | Double witness: handwritten verso decode (p3) + signed Speyer & Co. confirmation letter (p4). Proves subtenses = 'we have written' (refining key_frozen.tsv L93 'we have'!). |
| `CDLIV.2a.1905.12.76p5` | 1905-07-20 | 80 | 10 | Double witness: pencil decode on telegram form (p5) + typed translation (p6). Confirms stereotype = 'Veracruz' and suedsonne = 'to you'. |

Note on declared word counts: 8 of 10 match token count exactly. `1906.9.12p6` (`3` declared, `4` tokens) excludes signature `medikus` from billing; `1906.9.13p14` (`32` declared, `36` tokens) reflects the clerk header `32 w 4 g` (32 words + 4 decimal/figure groups: `107`, `103.83`, `102.98`, `102.48`).

Note on `armlaenge` (`9.12p9`, `3,000,000`, printed `$3,000,000.` in `p12`) vs `#2985` `anleitung` (`12.76p1`, `3,000,000`): flagged as `AMBIGUOUS_SPAN` pending determination whether they encode different currency units (USD vs MXN) or serve as synonyms.

## Verification

- `replay_speyer1906.py` (standalone MIT script): decodes all 10 telegrams from `clave_speyer_1906_extension.tsv`, checks TSV/JSON exact parity, verifies `8/8` `h*` date monotonicity, and validates all 35 SHA-256 hex digests -> `REPLAY_OK: 0 errors`.
- `1906.9.13 p6` clerk slip note: typed translation `p7` misreads clear `section c` as `section 6` and `J & J` as `II & J`.
- `1906.9.12 p8` clerk slip note: `rougeurs` written once for `rongeurs` (`money`, spelled `rongeurs` 3x on `p10`).
- `1906.9.15 p2` clerk typo: `next wekk` confirmed as `next week.` by signed letter `p3`.
- `1906.9.12 p11` margin note: clerk's `stock exchange?` confirmed as `Stock Exchange collateral` by signed letter `p12` (red-pencil underline on `p10` marks `soplenlos pintado`).

## Prior Art & Credits

- Baseline repository target: `targets/limantour1905/` (Brice Dudout; `key_frozen.tsv`, `key.tsv`, `speyer1904/` PR `#2762`).
- `12.31` contemporary translation: Craig Vander Galien (issue `#2459`).
- Prior 1905 extension: issue `#2985` (`12.23p3+24p1`, `12.26p1-5`, `12.76p1-2`).
- Archival source: CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), public viewer JPEGs (not redistributed).

## Source Image SHA-256 Table (35 CEHM-Carso Scans)

| CEHM Filename | Bytes | SHA-256 | Role |
|---|---:|---|---|
| `CDLIV.2a.1906.9.2.0001.jpg` | 1,108,661 | `9f42d1fe67eecf6f248d9f827705026e3e7699074f0ab3f90c716fce6c27b28b` | Cover letter, Supplement List No. 9 (12 Jan 1906) |
| `CDLIV.2a.1906.9.2.0002.jpg` | 2,314,032 | `a118271853777df62ecf9fa3c688c3260c551c7d26f9836b33f64a5c5879aafe` | Supplement List No. 9 (eff. 1 Feb 1906, 47 entries) |
| `CDLIV.2a.1906.9.12.0002.jpg` | 1,489,537 | `12e34e32202ecbadc337be94156fc3d99d7dc2276c406c7fcce7861ce994a7c7` | Cipher telegram No. 252 (1 Mar 1906, 15w) |
| `CDLIV.2a.1906.9.12.0003.jpg` | 1,551,194 | `75a1f86984b7890241cad9a9a56592e4a9cde48c91542ec5540099458a9641fc` | Typed translation of No. 252 |
| `CDLIV.2a.1906.9.12.0006.jpg` | 1,444,496 | `2085be7b217f36068f77455bcee2b5e50af304d3c79e38491c08bad5820055e8` | Cipher telegram No. 199 (5 Mar 1906, 3w) |
| `CDLIV.2a.1906.9.12.0007.jpg` | 1,403,348 | `fca99858a4da9d1a5d73ced115b872905663e6baac4286f8c8be8ab14b9ff686` | Typed translation of No. 199 |
| `CDLIV.2a.1906.9.12.0008.jpg` | 1,620,528 | `9fe50c91083c25a3e549cb98505873b96199e874ef32110895b2e72ef4cec7ad` | Cipher telegram No. 215 p1 (5 Mar 1906, 90w) |
| `CDLIV.2a.1906.9.12.0009.jpg` | 1,645,906 | `da683724addcb9ae1172c7cc01738157debc4446e0dfb7760896898e05baa030` | Cipher telegram No. 215 p2 |
| `CDLIV.2a.1906.9.12.0010.jpg` | 1,467,650 | `0c500eeb808e3aeba0631ffab3267897d626fc24bbfefd51cad35d39edbec569` | Cipher telegram No. 215 p3 |
| `CDLIV.2a.1906.9.12.0011.jpg` | 1,689,672 | `96e350dbb0b04cb602d49470657e7a7a3fdd331e6601fd5d2f571162f7df4a90` | Typed translation of No. 215 |
| `CDLIV.2a.1906.9.12.0012.jpg` | 1,508,733 | `11dce98f042b8f36e13833f3ce17fb9ef37c9715fb0bb329d4e937b145c5934e` | Speyer & Co. confirmation letter (5 Mar 1906) |
| `CDLIV.2a.1906.9.13.0001.jpg` | 1,549,136 | `bb7e9ed31514dcf561cd2f51d51a6022c3abe3cf6fde326fc2d4697691125e4c` | Cipher telegram No. 201 p1 (6 Mar 1906, 54w) |
| `CDLIV.2a.1906.9.13.0002.jpg` | 1,452,202 | `1af44bf7e316070bbe688fbfdb94ec91f0fcab43d21e8d4da46f77e68cdd31af` | Cipher telegram No. 201 p2 |
| `CDLIV.2a.1906.9.13.0003.jpg` | 1,600,252 | `bb4998ec83a8d18a6a7c415c4a9d06a3a9556807d9196fd3472a72c00790ea32` | Typed translation of No. 201 |
| `CDLIV.2a.1906.9.13.0004.jpg` | 1,294,627 | `0b594d785d497201b58f24a27f34ff8a67c52266cadf3d368de0736f5dc25222` | Speyer & Co. confirmation letter (6 Mar 1906) |
| `CDLIV.2a.1906.9.13.0006.jpg` | 1,572,777 | `119b3d9ec1e15e0159089a20a6d67e99121f42dffe5c727ed321de8e32d8a1b0` | Cipher telegram No. 107 (7 Mar 1906, 30w) |
| `CDLIV.2a.1906.9.13.0007.jpg` | 1,590,922 | `de73159329fbbfc3bbb58b26ff4abab6f140837e2cd25b6ec58fe9713d392f5f` | Typed translation of No. 107 |
| `CDLIV.2a.1906.9.13.0009.jpg` | 1,495,155 | `2a25b5fc3965edc22b846e09fb36fcc21a6775e98298f8b5dfca01b283c5f75f` | Speyer & Co. confirmation letter (7 Mar 1906) |
| `CDLIV.2a.1906.9.13.0011.jpg` | 1,433,161 | `31cabeae722f90bea98cc364455f988e0998dd16dfee3e815370a57cedc9dd9e` | Cipher telegram No. 292 (8 Mar 1906, 17w) |
| `CDLIV.2a.1906.9.13.0012.jpg` | 1,589,894 | `cfd2dc4fb5895b1dc5fe6ca0cdc9ee499f9123c8907e98ba4582501a14d72d7a` | Typed translation of No. 292 |
| `CDLIV.2a.1906.9.13.0014.jpg` | 1,640,413 | `efd5bfe8094eac18d1aa82331c2656c06e4b50de2dec46f1b69b4d023d5a5137` | Cipher telegram No. 71 (9 Mar 1906, 32w) |
| `CDLIV.2a.1906.9.13.0015.jpg` | 1,189,610 | `24f8441ee4febda48a070085a3384afbda37706222686ccafae1fbe3c1a4fe7e` | Typed translation of No. 71 |
| `CDLIV.2a.1906.9.15.0001.jpg` | 1,501,946 | `eae24a2d670591fbceb49d8fdb33257d159735ebb7efaf74f7b833fee838048d` | Cipher telegram No. 257 (23 Mar 1906, 23w) |
| `CDLIV.2a.1906.9.15.0002.jpg` | 1,189,696 | `6c63e359c27eb8c47fa94b1a1d3e129a664223e0ead4f420717685d580f62dcd` | Typed translation of No. 257 |
| `CDLIV.2a.1906.9.15.0003.jpg` | 566,658 | `4c7a9e1164168e1cb1ca08f46422aacb51cffbbf61cf5bda59a6fca929901218` | Speyer & Co. confirmation letter (23 Mar 1906) |
| `CDLIV.2a.1906.9.18.0001.jpg` | 1,120,552 | `15b039812c3a63ba580df245b45870099309ed73a0383729bfd3c0e43b57f7e0` | Cover letter, Supplement List No. 10 (12 Apr 1906) |
| `CDLIV.2a.1906.9.18.0002.jpg` | 1,954,251 | `f5a5092b5a49135fcaa18ef8c3f1ba9b675f3789bbda592fca01d2faca231c55` | Supplement List No. 10 (eff. 1 May 1906, 28 entries + p. 621 note) |
| `CDLIV.2a.1905.12.74.0002.jpg` | 900,632 | `17c473a6a76b671d977295fcc9b51acb8adab24dab24c7e0b3d9c2bcdcd85944` | Cipher telegram No. 92 (7 Jul 1905, 9w) |
| `CDLIV.2a.1905.12.74.0003.jpg` | 711,543 | `d31b319b1844d3a626a1331e10805e941e09624fa0de3696f9c89e91386c7b10` | Handwritten verso decode of No. 92 |
| `CDLIV.2a.1905.12.74.0004.jpg` | 810,809 | `2f65f8cacf489975872a3c64348c4a90385c1e83c82c944cdf416b064524b5e0` | Speyer & Co. confirmation letter (7 Jul 1905) |
| `CDLIV.2a.1905.12.76.0005.jpg` | 943,629 | `003d6483f2f6a6057d3ab0b6eb81d16aa1248e7e06235671e92a946841b52389` | Cipher telegram No. 80 + pencil decode (20 Jul 1905, 10w) |
| `CDLIV.2a.1905.12.76.0006.jpg` | 960,697 | `fbeded73cba274c0ec0bd32e8babfee27dbf6c1e7d18dbd7f56bd6e388e5df30` | Typed translation of No. 80 |
| `CDLIV.2a.1905.12.53.0002.jpg` | 1,001,276 | `8e9b355edfece49a393184e45b96b814b0b8654a1acd1d6923f4924090ab0339` | Cross-witness: VX 19 (12 May 1905, boundary check) |
| `CDLIV.2a.1904.11.61.0001.jpg` | 1,423,955 | `470f5cb3a4158e00ec74c531c19c5b64b0fee527c2c6b726a65f0a01532b5b8f` | Cross-witness: 1904.11.61 p1 (salzhecht=Paris, PR #2762 S1) |
| `CDLIV.2a.1904.11.61.0003.jpg` | 1,301,986 | `4c3655853e7ae13eb088bc6c26f277da11facb9c6700d2fab15b8d1b09b9a80b` | Cross-witness: 1904.11.61 p3 typed translation (S1) |
