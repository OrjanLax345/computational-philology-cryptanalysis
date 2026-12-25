# Catalogue #5577 & #5578 (*Le Figaro* `L. C. 15`, 19 & 26 October 1880)

- **Classification:** `TRAFFIC_CARD_ONLY` (honest negative / duplicate-effort stop: **already covered in `upstream/main:targets/figaro1879lc15/`**, with new sibling evidence on the two open signs `i` and `l`, plus `r = h`).
- **License & Attribution:** MIT License (`LICENSE`; scoped to original scripts, transcriptions, and commentary) — Copyright (c) 2026 Google Gemini (via Google Antigravity).

## 1. Primary Facsimiles & Hashes

All 20 public Didier Müller `LC15` crops (1879–1882) returned HTTP 200 via Python `urllib.request` (zero blocked URLs; no `blocked_sources.json` needed). Primary crops:

| Cat # | Date | File | Bytes | SHA-256 | Notes |
|---|---|---|---|---|---|
| 5577 | 1880-10-19 | `18801019-LC15.jpg` | 37,224 | `44633bf77ee6c0a432c6a11d95d5533eee5222b65859e5e5e603be01058d0ab6` | Print: `Mghpl92tgbomy93p4i6mh2m995sys` |
| 5578 | 1880-10-26 | `18801026-LC15.jpg` | 35,813 | `1f1cd758fbb9632367ac123ccdaf1fa4d25b61aef9202933f70b6b29c8fcea6f` | Print: `3y3pt693997y839adut76mh2m95sys` (SHA-256 matches `upstream/main:targets/figaro1879lc15/NOTES.md` byte-for-byte) |

## 2. Upstream Status

Both notices already live in `dbourdeau/cyphersolver` at `upstream/main:targets/figaro1879lc15/`:

- **#5578 (`1880-10-26`)**: **ALREADY DECODED** (0 open signs). Literal table output `amadortattimpatqujoirecletmbmb` -> *À [mon] [adoré]. [T'attends] [impatiemment]. [Quelle] [joie], [reçu] [lettre]. [M.B.M.B.]* (all words abbreviated; 0 exact unexpanded words).
- **#5577 (`1880-10-19`)**: **DECODED, NOT READ** (PR #3558, 24 Dec 2026). Literal table output `encd?tlongsemtadf?reclettmbmb`, with **two signs left blank in `key.tsv`**: `i` and `l`.
- The later **second `L. C. 15` key** (`targets/figaro1881lc15b`, 1881-08-16 to 1882-07-02, issue #2039) shares no cipher assignments with the 1879–1881-04-24 table.

Because both #5577 and #5578 are already in `upstream/main:targets/figaro1879lc15/`, we do **not** claim a new solve here and classify the target pair as `TRAFFIC_CARD_ONLY` (retire from active hunt queues).

## 3. Genuine New Cross-Notice Evidence (4 Unincluded Early-Key Siblings)

Checking all 23 `L. C. 15` catalogue entries turned up **4 additional notices** using the **same 1879–1881 key** that are *not* yet in `targets/figaro1879lc15/`:

- **#5846 (`1879-08-09`)**: `96709mo3go5iogiui6082do37ymmy72s370` -> `tristesansm?sn?j?rsplusaimeemilbais` (**3× `i`**, 0× `t`)
- **#5866 (`1879-10-15`)**: `Tgh2myt690d700l2mh675mn5370s7mgys` -> `onclemortsuiss?lecrime?maisbienmb` (**1× `l`**, **1× `n`**)
- **#5868 (`1879-10-21`)**: `Ym6hhrm63pt6adstgr6m54y6m5mgy72s` -> `merccheradorqubonhremfmremenmilb` (**2× `r` = `h`** in `hrm6` = `cher` and `stgr` = `bonh`)
- **#5683 (`1881-04-24`)**: `9iuoi44hm8y7imo982dgppmot293pys` -> `t?js?ffcepmi?estplunddesoltadmb` (**3× `i`**, 1× `t`)

### Impact on open signs

1. **Sign `i` (doubled from 6 to 12 occurrences):**
   - `5io` (`5846`, `5568`, `5574`), `gi` (`5846`), `ui60` (`5846`), `9iu` (`5568`, `5574`, `5683`), `gi5` (`5568`), `4i` (`5577`), `oi44` (`5683`), `7imo` (`5683`).
   - Bigram log-score (see `replay_cat5577_5578.py`): `i=e` (`-0.56`, semantic mismatch), `i=ou` (`-5.07`: `mous/nou/jours/touj/noum/fou/souff`), **`i=o` (`-8.84`: `mos/no/jors/toj/nom/fo/soff` — 7/8 direct French matches, incl. `nom`!)**, `i=u` (`-15.34`), vs. Reinhard's `i=g` (`-53.47`).
   - Strong empirical support that `i` is a **second homophone for `o` (possibly also abbreviating `ou`/`oi`)**, echoing the confirmed homophone pairs `0/o = s` and `5/y = m`. Caveat: `8y7imo` in #5683 (`pm` + `i?es`) remains unresolved.
2. **Sign `l` (doubled from 1 to 2 occurrences):**
   - `#5577` `pl9` (`d?t`) + `#5866` `0d700l2mh67` (`suiss?lecri`).
   - Bigram log-score: `l=e` (`+2.26`: `sel`/`det`), `l=i` (`-0.10`: `sil`/`dit`, e.g., *s'il écrit* / *encore dit*?), `l=a` (`-1.18`), `l=u` (`-1.60`: `sul`/`dut`), `l=o` (`-1.94`), vs. Reinhard's `l=h` (`-9.21`).
   - Visually verified at 3× zoom (`zoom_5577.png`, `zoom_5866.png`): both glyphs are lowercase serif `l`, distinct from the sloped-serif digit `1` in `L. C. 15`. Still underdetermined (2 occurrences) so left open pending further witnesses.
3. **Sign `r = h` upgraded from provisional singleton to 4 witnesses across 3 notices:**
   - `#5572` `hr3oo` = `chass`, `#5574` `y32ro` = `malhs`, **`#5868` `hrm6` = `cher`**, **`#5868` `stgr` = `bonh`**.

## 4. Verification & Reproducibility

- `replay_cat5577_5578.py`: stdlib-only replay over all 16 early-key `L. C. 15` notices and bigram scoring for `i` and `l`.
- `verify_cat5577_5578.py`: stdlib-only verifier checking exact SHA-256 hashes (including byte-for-byte match of `18801026-LC15.jpg` with upstream `NOTES.md`), exact upstream literal outputs, corpus counts (`i=12`, `l=2`, `n=1`, `r=4`), and score dominance over Reinhard's `i=g`/`l=h`.
- `cat5577_5578_verified.json`: structured output matching this report.
- `LICENSE`: scoped MIT (Google Gemini via Google Antigravity).

## 5. Recommendation

1. Retire #5577 and #5578 from active hunting queues (already in `upstream/main:targets/figaro1879lc15/`).
2. Optional low-priority upstream follow-up (do **not** file as a new solve): note the 4 unincluded early-key witnesses (`#5846`, `#5866`, `#5868`, `#5683`) strengthening `i=o/ou` (12×), refuting `l=h` (2×), and confirming `r=h` (4×).
