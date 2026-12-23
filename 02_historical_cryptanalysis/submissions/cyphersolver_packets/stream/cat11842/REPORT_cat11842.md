# Cat #11842 — Beverningk & Nieupoort to Johan de Witt (18 July 1653)

**Verdict:** `FULL_BREAK` (archive-mirror-only; prior scholarly key & reading cited)
**License:** MIT License

## Summary

All 29/29 cipher groups in the BVGO 1856 unread postscript decoded via the published De Witt 1653 homophonic key (28/29 = 96.6% strict exact match; 29/29 = 100.0% with single slip 57 [u/v] -> 52 [t]).

- **Dutch postscript:** Mijnheer gelieve naer sijne wijsheijt te overleggen, oft geraden vinden sal, gelijck wij meenen, dat dese aan de Heeren van [secrete correspondentien] worde voorgedragen, immers aen [eenige].
- **English translation:** Sir, please consider in your wisdom whether you shall find it advisable, as we think, that this be laid before the Gentlemen of [the secret correspondence], at least before [some of them].
- **Cipher family:** Homophonic substitution (numbers 1-66, alphabetical order, 2-8 homophones per letter)
- **Prior art:** Key published by R. Fruin in Brieven van Johan de Witt, vol. 1 (Amsterdam, 1906), p. 72 (also noted by Kernkamp, p. 92 n. 2; Japikse 1919 p. 80 n. 5 mistakenly cites 'blz. 67'). Reading 'de secrete correspondentiën ... eenige' published by Fruin & Japikse in Brieven aan Johan de Witt, vol. 1 (1919), p. 83 n. 1 ('Deze laatste woorden heb ik uit het cijfer opgelost'). BVGO 1856 (p. 294 footnote *) left the postscript unread and erroneously guessed the numbers represented names of members of the States General / States of Holland and West Friesland. dbourdeau/cyphersolver Cat #11842 had 0 hits.

## Decoded Segments (Verified Against BVGO 1856, pp. 293–294)

| Segment | Tokens | Cipher Groups | Strict Decode | Editorial | Match |
|---|---:|---|---|---|---:|
| S1 | 23 | `50 15 12 49 16 52 17 11 40 48 48 18 50 44 41 37 13 19 38 57 27 18 38` | `secretecorrespondenuien` | `secrete correspondentien` | 22/23 (95.7%) |
| S2 | 6 | `15 19 37 26 22 18` | `eenige` | `eenige` | 6/6 (100.0%) |

## Statistics & Homophonic Flattening

- **Total groups:** `29` (`23 + 6`)
- **Distinct cipher codes used:** `21`
- **Strict exact match:** `28/29` (`96.6%`)
- **Editorial match (1 slip fixed):** `29/29` (`100.0%`)
- **Index of Coincidence (ciphertext):** `0.0222`
- **Index of Coincidence (plaintext, editorial):** `0.1232` (strict: `0.1207`)
- **Homophone rotation on `e` (`15–19`):** `15 -> 16 -> 17 -> 18 -> 19 -> 18 -> 15 -> 19 -> 18`

## Key Mapping Used (21 Attested Codes, De Witt 1653 Table)

| Code | Value | Count | Pct | Range | Note |
|---:|---|---:|---:|---|---|
| `11` | `c` | 1 | 3.45% | `11-12` | Published De Witt 1653 key range 11-12. |
| `12` | `c` | 1 | 3.45% | `11-12` | Published De Witt 1653 key range 11-12. |
| `13` | `d` | 1 | 3.45% | `13-14` | Published De Witt 1653 key range 13-14. |
| `15` | `e` | 2 | 6.90% | `15-19` | Published De Witt 1653 key range 15-19. |
| `16` | `e` | 1 | 3.45% | `15-19` | Published De Witt 1653 key range 15-19. |
| `17` | `e` | 1 | 3.45% | `15-19` | Published De Witt 1653 key range 15-19. |
| `18` | `e` | 3 | 10.34% | `15-19` | Published De Witt 1653 key range 15-19. |
| `19` | `e` | 2 | 6.90% | `15-19` | Published De Witt 1653 key range 15-19. |
| `22` | `g` | 1 | 3.45% | `22-23` | Published De Witt 1653 key range 22-23. |
| `26` | `i` | 1 | 3.45% | `26-30` | Published De Witt 1653 key range 26-30. |
| `27` | `i` | 1 | 3.45% | `26-30` | Published De Witt 1653 key range 26-30. |
| `37` | `n` | 2 | 6.90% | `37-38` | Published De Witt 1653 key range 37-38. |
| `38` | `n` | 2 | 6.90% | `37-38` | Published De Witt 1653 key range 37-38. |
| `40` | `o` | 1 | 3.45% | `39-43` | Published De Witt 1653 key range 39-43. |
| `41` | `o` | 1 | 3.45% | `39-43` | Published De Witt 1653 key range 39-43. |
| `44` | `p` | 1 | 3.45% | `44-45` | Published De Witt 1653 key range 44-45. |
| `48` | `r` | 2 | 6.90% | `48-49` | Published De Witt 1653 key range 48-49. |
| `49` | `r` | 1 | 3.45% | `48-49` | Published De Witt 1653 key range 48-49. |
| `50` | `s` | 2 | 6.90% | `50-51` | Published De Witt 1653 key range 50-51. |
| `52` | `t` | 1 | 3.45% | `52-53` | Published De Witt 1653 key range 52-53. |
| `57` | `u/v` | 1 | 3.45% | `54-58` | Published De Witt 1653 key range 54-58. S1#20 prints 57 (u/v) where Dutch 'correspondentien' requires t (52/53). |

## Notes & Scholarly Corrections

- Published key verified directly on Huygens scan VAN_DEWITT_01_072.jpg (Brieven van Johan de Witt I, 1906, p. 72).
- Sequential homophone rotation visible in 'e' (range 15-19): 15 -> 16 -> 17 -> 18 -> 19 -> 18 -> 15 -> 19 -> 18.
- BVGO 1856 p. 294 prints 23 groups for S1 ('secrete correspondentien', omitting article 'de' present in 1919 p. 83) and 6 groups for S2 ('eenige').
- Refutes BVGO 1856 footnote (*): the cipher encodes the standing committee ('secrete correspondentien') and 'eenige', not individual delegate names.
- Minor citation correction: Brieven aan Johan de Witt I (1919), p. 80 n. 5 references key at 'blz. 67'; actual printed key table is on p. 72.

## Archive Provenance (No Raw Scans Embedded)

| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `bvgo_01_10_293.jpg` | Primary source: BVGO 1st series vol. 10 (1856), p. 293 (letter close & postscript start) | 134767 | `507fd04b79b40d55eec15be61c3b0d39d700c5e9f04af7747574fb113ab795f9` |
| `bvgo_01_10_294.jpg` | Primary source: BVGO 1st series vol. 10 (1856), p. 294 (cipher postscript & footnote *) | 139655 | `bd213f66e9d60da1518b3ba0429e96a63572233a461676bf682158711a4de23b` |
| `vandewitt_01_p72.jpg` | Published key verification: Brieven van Johan de Witt I (1906), p. 72 | 111467 | `e92e35985d1dd679bf295516cd39940fe9b365fc75b33722217ef459f43ba2a6` |
| `aandewitt_01_p80.jpg` | Archive shelfmark citation: Brieven aan Johan de Witt I (1919), p. 80 (R.A. Holland voor 1795, nr. 2667) | 95882 | `deace8babc4bb3bfa90568937b12bc9c3134b3a4dccfcd402bc06cb32f965b64` |
| `aandewitt_01_p83.jpg` | Prior-art reading verification: Brieven aan Johan de Witt I (1919), p. 83 & footnote 1 | 116248 | `f702116c75298c0ed8585d61c06e2223aeab78b29511e002864121a4e1563a03` |
