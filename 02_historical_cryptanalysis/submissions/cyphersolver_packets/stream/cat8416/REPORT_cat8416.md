# Le Figaro Personal Notice `B. M. A.` (1890-05-07, Catalogue #8416)

- **Verdict:** `TRAFFIC_CARD_ONLY` (unsolved numeric payload; structural and distributional characterization across the `MIG`/`BMA` series)
- **Source:** *Le Figaro* (Paris), *Correspondances personnelles*, Wednesday, 7 May 1890 (`18900507-BMA.jpg`, 1512 × 96 px, 36,432 bytes, SHA-256 `b40c7ab8a8cdd49eaf88ca93735ffc4ed353709eab8704829ca5b83a99af42f1`)
- **Series:** Final catalogued entry in the 143-notice `MIG`/`BMA` sequence (119 `MIG` notices, 1887-05-29 to 1889-08-07; 24 `BMA` notices, 1889-11-13 to 1890-05-07), documented in Dunin, Müller, & Schmeh (2024), *Proceedings of HistoCrypt 2024*, pp. 68–75 (Fig. 4, p. 71; §5, p. 73).
- **AI Assistance:** Google Gemini (via Google Antigravity)
- **License:** MIT License (Copyright (c) 2026)

## 1. Visual Transcription (3× / 4× Verification)

Raw ink transcription of `18900507-BMA.jpg`:

```text
B. M. A. — 3.1111.99999.111.9999.1111. G.
```

| Token | Raw Ink | Digit | Run Length | Digit Sum | Trailing Punct | Structural Role |
|---:|---|---:|---:|---:|---|---|
| 1 | `B. M. A.` | — | 0 | 0 | `.` | Series identifier (replaces `MIG` from 1889-11-13) |
| 2 | `—` | — | 0 | 0 | — | Slightly broken/split em-dash (`--` / `—`) in letterpress |
| 3 | `3` | 3 | 1 | 3 | `.` | Opening marker (transitions from `Reç. let.` on 1887-07-20) |
| 4 | `1111` | 1 | 4 | 4 | `.` | Opening tier-1 framing run |
| 5 | `99999` | 9 | 5 | 45 | `.` | First tier-3 peak run |
| 6 | `111` | 1 | 3 | 3 | `.` | Medial tier-1 return run |
| 7 | `9999` | 9 | 4 | 36 | `.` | Second tier-3 peak run |
| 8 | `1111` | 1 | 4 | 4 | `.` | Closing tier-1 framing run |
| 9 | `G.` | — | 0 | 0 | `.` | Series signature (replaces `NO.` from 1889-11-13) |

Full token record: `cat8416_groups.tsv`.

## 2. Corpus-Wide Structural Findings (143 Scans Inspected; 94 Transcribed)

All 143 catalogued scans (24 `BMA` + 119 `MIG`) were downloaded and visually inspected via contact sheets, along with the 55 supplementary OCR entries (`MIG-BMA_additional_notices.txt`, 8,918 bytes, SHA-256 `e7261f585f1c5f84e9126e02efffef226ca8c0c45163bd5b1d5794dd0a6ca8e4`), the catalogue indexes (`auteur_BMA.html`, 8,439 bytes, SHA-256 `edb1e6eacefed04c334c30ada2aae2884a5f3f98abc07a169ae3f4ffa1a38550`; `auteur_MIG.html`, 37,906 bytes, SHA-256 `633baa9354946e8d048a42bc893f3187ec2039ab5c48ef86611ded998e29ebc9`), and the reference paper (`HistoCrypt_2024.pdf`, 1,428,317 bytes, SHA-256 `53d889e474ff78be7fa48c72740247afe22304be2d0cf2300bca170cb515b5d1`). Ninety-four notices were transcribed into `replay_cat8416.py` (all 24 `BMA`, all 11 pure-digit `MIG`, and 59 context-rich mixed `MIG` notices; 1,090 digits total).

### 2.1 Alphabet Concentration & Non-Uniformity (`reproduced_in_replay`)
- Digits `0` and `8` **never appear** (`0 / 1,090` digits).
- Core alphabet `{1, 3, 5, 9}` accounts for **1,078 / 1,090 digits (98.9%)**: `1` (683, 62.7%), `5` (224, 20.6%), `9` (120, 11.0%), `3` (51, 4.7%).
- Rare auxiliary digits `{2, 4, 6, 7}` total only **12 digits (1.1%)**: `2` (4), `4` (4), `6` (2), `7` (2).
- Within the 15 pure-digit notices (278 payload digits excluding leading `3`): Shannon entropy = **1.3085 bits/digit** (vs. 1.5850 max for 3 symbols); Index of Coincidence = **0.4695** (vs. 0.3333 uniform random for 3 symbols).

### 2.2 Direct Evidence for Opening Prefix `3`
Between `1887-05-29` and `1887-07-16`, `MIG` notices routinely open with explicit French acknowledgment of a letter (`Reçu lettre`, `Reç. let.`, `Rec. let.`, `Req. let.`). On **`1887-07-20`**, `Reç. let.` disappears and **`3.`** replaces it in the identical initial slot (`MIG. — 31111. 59955. 11111. for ever. NO.`). Thereafter, `3.` opens **23 / 24 `BMA` notices** (counting the clear typesetter slip `S.` for `3.` in `1890-03-26`, `cat8412`).

**Honest caveat:** Two `MIG`/`BMA` contexts deviate from a rigid `reçu lettre` reading: `1888-12-09` (`3.3 avant lecture pour éviter retard.`) and `1889-12-31` (`Avant 3 j'envoie 1 p. nouv. an.`), showing that `3` can also function as the noun *lettre* or a scheduled date/drop slot.

### 2.3 Ascending, Repeatable Three-Tier System (`1 < 5 < 9`)
French plaintext framing inside mixed notices demonstrates that `1`, `5`, and `9` are **countable, repeatable semantic tokens ordered `1 < 5 < 9`**, not digits of a conventional substitution/transposition cipher:
- `1890-02-05` (`cat8406`): `3111155.oui 5 beaucoup 5 et beaucoup 111.` (`5` and `1` are independently countable)
- `1890-02-20` (`cat8407`): `3.111,555 et même 9.55111111.` (`9` enters as an escalation above `1` and `5`: *"and even 9"*)
- `1890-03-05` (`cat8409`): `3.1111. Vraiment 9.551111111` (confirmation/emphasis of `9`)
- `1890-04-02` (`cat8413`): `3.11. 9oui99 Communion 11199111:` (`9 oui 99`)
- `1890-04-30` (`cat8415`): `3.1111. oui 99. 55. 1111. Illusion 1.`
- Earlier `MIG` anchors: `1.9 possible n'est-ce pas?` (`1889-03-02`), `doux esp. 9.` (`1889-03-05`), `Esper 9 malgré tout.` (`1889-03-09`), `âme 11 9 réalité` (`1889-04-27`).

### 2.4 Statistical Wave Grammar & Monte Carlo Test (`reproduced_in_replay`)
Across the 15 pure-digit notices (11 `MIG`, 4 `BMA`):
- **14 / 15** begin and end their `{1, 5, 9}` payload with `1` (seeded 50,000-trial multiset-preserving Monte Carlo, forbidding equal adjacent run labels: **p = 2.0×10⁻⁵**, 0/50,000 random trials matched or exceeded).
- **11 / 15 (73.3%)** are strictly unimodal (`1 → (5) → 9 → (5) → 1`, **p = 2.0×10⁻⁵**, 0/50,000 random trials).
- **11 / 15** are exact **rank palindromes** (including `#8416`: `[1, 3, 1, 3, 1]`), yet **0 / 11** are run-length palindromes (e.g., `#8416`: `[4, 5, 3, 4, 4]`).
- Across all 94 notices, **84 / 94** start their `{1, 5, 9}` payload with `1` and **89 / 94** end with `1`. Run lengths reach `11` for digit `1`, `6` for digit `9`, and `4` for digit `5`.
- Transition counts between contiguous `{1, 5, 9}` runs: `1→5: 39`, `5→1: 36`, `9→1: 18`, `5→9: 10`, `1→9: 9`, `9→5: 5`.

### 2.5 The 1889–1890 `BMA` Escalation Arc
- Weekday cadence across all 24 `BMA` notices: **18 Wednesday, 5 Thursday, 1 Tuesday** (`1889-12-31`, New Year's Eve, announcing `Avant 3 j'envoie 1 p. nouv. an.`, followed two days later on Thursday `1890-01-02`).
- From `1889-11-13` through `1890-02-05` (**14 consecutive notices**), the digit **`9` never appears** (`0` occurrences). It re-enters on `1890-02-20` (*"et même 9"*) and climbs to its maximum count (**9 nines**: `99999` and `9999`) in the final notice **`#8416` (`1890-05-07`)**.

### 2.6 Rare Auxiliary Digits (Printed Glyphs Verified at 2×)
- `2`: sendable dispatch/item (`1889-01-29`, `1889-02-01`, `1889-04-11` *"besoin envoyer 2"*, `1889-07-13` *"Pui je t'envo. 2?"*).
- `32`: postal address/drop code (`1889-04-12` *"32 personnel double envelop."*, `1889-07-14` *"Écris direct. 32 doub. env."*).
- `4`: four occurrences (`1887-05-29` `114511`, `1887-06-02` `11145111`, `1889-03-28` *"4 pas te voir le 5"*, `1889-07-06b` `113499`).
- `6`: two occurrences (`1888-11-30` `16. Brûle tout.`, `1888-12-02` `Espace 2. 6.`).
- `7`: two verified printed serif `7`s (`1889-02-28` `1751`, `1890-01-09` `cat8402` `711551111555111`), plus `Inquiet pour 7` (`1888-11-18` supplementary OCR).

## 3. Cryptanalytic Negative Tests

### 3.1 Deterministic Checks (`reproduced_in_replay`)
Tested directly on `#8416` (`groups = [1111, 99999, 111, 9999, 1111]`, lengths `[4, 5, 3, 4, 4]`, sums `[4, 45, 3, 36, 4]`, total `92`):
- **Morse** (`1=., 9=-` → `H?S?H`; `9=., 1=-` → `??OH?`): invalid.
- **A1Z26** on group lengths → `DECDD`; on group sums mod 26 → `DSCJD`: non-lexical.
- **Base-3** interpretations of the 20-digit core (`11119999911199991111`) across all 6 permutations of `{1,5,9} → {0,1,2}` produce arbitrary integers (`21,438,027` to `3,465,346,373`) with no evident structure.

### 3.2 Additional Exploratory Sweeps (`additional_exploratory_sweeps`)
Run across the 15 pure-digit notices (278 core digits; 67 run lengths) using French unigram χ² ranking:
- **Caesar (26 shifts) on run lengths:** best shift `16`, χ² = `165.0`, sample `URSSVSRUSYUUATUSTTVTXURURSVSYU` (noise).
- **Atbash on run lengths:** χ² = `8422.6`, sample `VYXXUXYVXRVVPWVXWWUWSVYVYXUXRV` (noise).
- **Ternary 3-trit → A–Z/space (18 configs):** best `perm=021, off=0`, χ² = `383.3`, sample `ACWRSAAINOYAAAAENAAAAANMBNAAAI` (noise).
- **Bacon 5-bit binary (60 configs: 3 partitions × 2 polarities × 5 offsets × 24/26-letter):** best `A=5, pol=1, off=2, alpha=24`, score = `308.6`, sample `DDRA?HAAAAAAAAAAAQAADA?APAADUR` (noise).

## 4. Honest Assessment & Limitations

No alphabetic plaintext decryption is claimed for `#8416` (`TRAFFIC_CARD_ONLY`). While the corpus evidence strongly establishes `3` as the structural descendant of `Reç. let.` and `{1, 5, 9}` as a statistically non-random, countable, three-tier ascending private code (`p = 2.0×10⁻⁵`) rather than an alphabetic cipher, the exact French words or phrases corresponding to `1`, `5`, and `9` cannot be uniquely recovered from public newspaper notices alone without a contemporary key or surviving private correspondence.

## 5. Reproducibility

Run `python -B verify_cat8416.py` (standalone; uses only the Python standard library and works with or without `packet_manifest.json` via `STATIC_WHITELIST` fallback). It checks all 6 packet files, validates `cat8416_groups.tsv`, executes `replay_cat8416.run_replay()`, and asserts full numerical parity with `cat8416_verified.json`.
