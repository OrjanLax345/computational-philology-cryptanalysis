> **STAGED ARCHIVE-ONLY** — Prepared solely for the archive mirror; NOT posted or authorized for upstream submission.

# Cat #11842 — Decoded Postscript of Beverningk & Nieupoort to Johan de Witt (18 July 1653)

**License:** MIT License

## Reading

All 29/29 cipher groups in the BVGO 1856 unread postscript decoded via the published De Witt 1653 homophonic key (28/29 = 96.6% strict exact match; 29/29 = 100.0% with single slip 57 [u/v] -> 52 [t]).

- **Dutch postscript:** Mijnheer gelieve naer sijne wijsheijt te overleggen, oft geraden vinden sal, gelijck wij meenen, dat dese aan de Heeren van [secrete correspondentien] worde voorgedragen, immers aen [eenige].
- **English:** Sir, please consider in your wisdom whether you shall find it advisable, as we think, that this be laid before the Gentlemen of [the secret correspondence], at least before [some of them].

| Segment | Tokens | Cipher Groups | Strict | Editorial |
|---|---:|---|---|---|
| S1 | 23 | `50 15 12 49 16 52 17 11 40 48 48 18 50 44 41 37 13 19 38 57 27 18 38` | `secretecorrespondenuien` | `secrete correspondentien` |
| S2 | 6 | `15 19 37 26 22 18` | `eenige` | `eenige` |

## Key & Prior Art

Key published by R. Fruin in Brieven van Johan de Witt, vol. 1 (Amsterdam, 1906), p. 72 (also noted by Kernkamp, p. 92 n. 2; Japikse 1919 p. 80 n. 5 mistakenly cites 'blz. 67'). Reading 'de secrete correspondentiën ... eenige' published by Fruin & Japikse in Brieven aan Johan de Witt, vol. 1 (1919), p. 83 n. 1 ('Deze laatste woorden heb ik uit het cijfer opgelost'). BVGO 1856 (p. 294 footnote *) left the postscript unread and erroneously guessed the numbers represented names of members of the States General / States of Holland and West Friesland. dbourdeau/cyphersolver Cat #11842 had 0 hits.

- **Index of Coincidence:** cipher `0.0222` vs plaintext `0.1232` (strict `0.1207`)
- **Single anomaly:** S1#20 prints `57` (`u/v`) where `correspondentien` requires `t` (`52`/`53`).
- **Homophone stepping (`e`):** `15 -> 16 -> 17 -> 18 -> 19 -> 18 -> 15 -> 19 -> 18`.

## Source Checksums (SHA-256)

- `bvgo_01_10_293.jpg`: `507fd04b79b40d55eec15be61c3b0d39d700c5e9f04af7747574fb113ab795f9` (Primary source: BVGO 1st series vol. 10 (1856), p. 293 (letter close & postscript start))
- `bvgo_01_10_294.jpg`: `bd213f66e9d60da1518b3ba0429e96a63572233a461676bf682158711a4de23b` (Primary source: BVGO 1st series vol. 10 (1856), p. 294 (cipher postscript & footnote *))
- `vandewitt_01_p72.jpg`: `e92e35985d1dd679bf295516cd39940fe9b365fc75b33722217ef459f43ba2a6` (Published key verification: Brieven van Johan de Witt I (1906), p. 72)
- `aandewitt_01_p80.jpg`: `deace8babc4bb3bfa90568937b12bc9c3134b3a4dccfcd402bc06cb32f965b64` (Archive shelfmark citation: Brieven aan Johan de Witt I (1919), p. 80 (R.A. Holland voor 1795, nr. 2667))
- `aandewitt_01_p83.jpg`: `f702116c75298c0ed8585d61c06e2223aeab78b29511e002864121a4e1563a03` (Prior-art reading verification: Brieven aan Johan de Witt I (1919), p. 83 & footnote 1)
