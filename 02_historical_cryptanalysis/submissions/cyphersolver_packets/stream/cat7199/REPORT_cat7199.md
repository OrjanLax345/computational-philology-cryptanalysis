# Catalogue #7199 — HCPortal 1334 (`pc_hcp_15`): Miss Wooster Coded Postcard (1910-01-31)

**License:** MIT License (see `LICENSE`).
**Verdict:** `TRAFFIC_CARD_ONLY` (cipher class identified as **English word-initialism**, non-substitution and lossy; full 45-letter bare-ink transcription & variant log — archive mirror only, no upstream issue staged).

## Metadata & Provenance
- **Catalogue ID:** 7199 (Historical Cryptology Portal 1334, `pc_hcp_15`)
- **Card:** *A Sylvan Scene.* (`Julius Bendix, London E. C. The Charterhouse Series No. 902. Printed in Saxony.`); no handwriting on picture side
- **Postmark:** `BARN[ET] / 9AM / JA 31 / 10` over a green King Edward VII *HALF PENNY* stamp
- **Address side (plain English cursive):** `Miss Wooster. / The Grange / Shenley / Herts`
- **Primary scans inspected (not redistributed; unconverted originals returned 404):**
  - Address + message side (`1024x674`, 131,078 bytes, SHA-256 `0b50a8637cb495a55276e55d0f4b1c6f439042918b69c88eaad1851ef0058160`)
  - Picture side *A Sylvan Scene.* (`1024x674`, 142,153 bytes, SHA-256 `aacd7d15685083b8634fdc6949863c8d253a8a947b640a47a102069afd57d2db`)

## Bare-Ink Transcription (6 Lines, 45 Letters, 18 Distinct Letters)
| Line | Letters | Count | Punctuated Bare-Ink Reading |
|---|---|---:|---|
| L1 | `MODAAHQ` | 7 | `M O: D A. A. H. Q` |
| L2 | `SDAOLWTDD` | 9 | `S. D. A O. L. W. T. D. D` |
| L3 | `DEMWYDHYW` | 9 | `D. E. M. W. Y. D. H. Y. W.` |
| L4 | `GOADWELTA` | 9 | `G. O. A. D. W. E L. T. A.` |
| L5 | `FKFYEDC` | 7 | `F. K - F Y. E D. C.` |
| FOOT | `BLTN` | 4 | `B. L. T. N.` |

- **Metrics (programmatic):** `45` letters, `18` distinct, `IC = 0.0626`, `E = 3 (6.7%)`, vowels `11/45 (24.4%)`.
- **Paleographic details observed directly on 4× zoomed crops:**
  - Punctuation nuances: `O:` (`L1#2`) shows a colon-like double dot; no stop is visible after `L2#3 A`, `L4#6 E`, `L5#3 F`, or `L5#5 E`; a short dash `-` follows `L5#2 K`.
  - Cursive vs. block variants logged separately (not merged silently): `M` (cursive `L1#1` vs block `L3#3`), `A` (heavy block `L1#4`, cursive `L1#5`, plain block `L2#3`/`L4#3`/`L4#9`), `H` (cursive `L1#6` vs block `L3#7`), `E` (looped cursive `L3#2` vs block `L4#6`/`L5#5`), `D` (plain 8× vs retraced/blotted `L2#9`), `G` (looped descending cursive `L4#1`), `W` (hooked right-up tail across `L2#6`, `L3#4`, `L3#9`, `L4#5`; `L3#4` is narrower with a minor `N` caveat, contrasting with straight three-stroke `N` at `FOOT#4`).
  - Full inventory: see `cat7199_key.tsv` and `cat7199_lines.tsv`.

## Cipher Class: English Word-Initialism (Not Substitution)
An earlier public note (`JOPPA5/hcsolve`, `hcp-1334`, 2026-10-30) also leaves the card unexpanded as partial work, identifying the 7-card Wooster series (`1322`, `1334`–`1339`, cited strictly from public notes — not directly pixel-audited here) as word-initial shorthand. Key evidence:

1. **Individual punctuation after capitals** (no word grouping).
2. **Repeated series frame (sister cards cited from public notes):** cards `1322`, `1335`–`1339` share the opening `M O D A A H Q S D` (or `M G D A A H ...`), the middle variation `H Y W G O A D` / `H Y A G O A D`, and closely related closings (`W E L T A F K / F Y E D C` vs `W F L A K / F Y D C`).
3. **Clear insertion on sister card `1322` (cited from public note):** contains `15 to 11` inline among capitals.
4. **Statistical check (single-card caveat):** `cat7199` shows low vowel share (`24.4%` vs `~38%` in running English) and low `E` share (`6.7%` vs `~12.7%`). On a single 45-letter sample, shift-0 log-likelihood is `-144.72` (running-text model, best shift `0`) vs `-146.43` (word-initial model, best shift `11` at `-145.47`), confirming that the repeated 7-card frame and inline clear text carry the classification rather than single-card likelihood alone.

## Non-Unique Conjectural Frame (Not Claimed as Plaintext)
Because initialism discards every non-initial letter, no unique decryption exists without personal context or a plain parallel card. Common plausible expansions cited for the fixed frame are:
- `M O D A ...` — *My Own Dear/Darling A[...]*
- `H Y W G O A D` — *Hope You Will Get On Alright, Dear/Darling* (cf. `H Y A G O A D` on sisters `1337`/`1338`)
- `W E L T A F K F Y E D C` — *With Every/Everlasting Love To All, Fond Kisses From Your Ever Devoted C.* *(unconfirmed; compare `W F L A K F Y D C`)*
- `B L T N` — set apart at foot (e.g. *Best Love Till Next*, unconfirmed)

## Verification
- `python -B replay_cat7199.py` — read-only deterministic check against `cat7199_key.tsv`, `cat7199_lines.tsv`, and `cat7199_verified.json`.
- `python -B verify_cat7199.py` — standalone structural, count, and IC verifier (works inside the mirror without `packet_manifest.json`).
