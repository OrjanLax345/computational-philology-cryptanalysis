# Le Figaro Personal Advertisement `B4` (1890-09-28, Catalogue #5960)

- **Verdict:** `TRAFFIC_CARD_ONLY` (two-layer private shorthand/codebook characterized across all 52 catalogued `B4` notices; no unproven lexical guesses claimed)
- **Source:** *Le Figaro* (Paris), *Correspondances personnelles*, Sunday, 28 September 1890 (`18900928-B4.jpg`, 873 × 91 px, 27,430 bytes, SHA-256 `53bb9b2f0d50e22fac0ac14a0c935c6bbeb5133f63807cef1e95789088ed1bf6`)
- **Catalogue Erratum:** The catalogue entry describes `#5960` as a *"unique B4 notice"*. Didier Müller's catalogue index (`auteur_B4.html`, 16,964 bytes, SHA-256 `cbef125a8951ac57266a4c00b2bfe0d911c92eb8974570a73a976952ea1ea72e`) actually contains **52 `B4` notices** (`1888`: 36; `1889`: 2; `1890`: 11; `1892`: 3). `#5960` is notice #39 of 52 and opens the near-daily 11-notice run from `1890-09-28` to `1890-10-09`.
- **AI Assistance:** Google Gemini (via Google Antigravity)
- **License:** MIT License (Copyright (c) 2026)

## 1. Visual Transcription (3× / 4× Verification)

```text
B4 g2, g3 depuis ton dép., à toi avec D tout est
sous ta gar. mer col lor n8, lux M1.
```

Verified ink details (logged in `cat5960_groups.tsv`):
- Drop-cap **`B`** spans lines 1–2.
- Solid ink blot fills the counter of **`o`** in `sous`.
- **`M1.`** ends with a flat-serif digit **`1`** (not lowercase `l`, contrasting cleanly with `col`, `lor`, and `lux`).

## 2. Two-Layer Private Code Architecture (52 Scans Inspected; 16 Transcribed in Full)

All 52 catalogued `B4` scans (`1888-05-02` to `1892-06-14`) were downloaded and visually inspected via contact sheets; all 16 notices from `1889–1892` are transcribed verbatim in `replay_cat5960.py`.

### 2.1 Layer 1: Letter + Digit Vocabulary (`1888–1892`)
Present throughout all 52 notices (`b/c/d/g/m/n` + digits `2–9`, `02–05` / `02 et 1/2` countdowns in 1888, plus `B2/B4`, `M1/M2`):
- **`D`** = **`Dieu`** (directly corroborated by verbatim parallel `1888-11-17`: *"où Dieu n. prot"* vs. `1888-12-06`: *"D. est av. n."*).
- **`g2`** = opening vocative/salutation (`8/16` in `1889–1892`, dominant across `1888`).
- **`g3`** = distress/absence expression (`#5960`: *"g3 depuis ton dép."*; `1888-10-13`: *"pas encore reçu ta dép., g3"*; `1888-06-24`: *"g3 ne pouv. écr."*; `1890-10-04`: *"g3 ldt, af. c. q. j'end."*).
- **`n8`** = recurring positive noun/milestone approaching in time (`1888-12-01`: *"n8 qui parait se rap. de j. en j."*; `8/16` in `1889–1892`).
- **`M1`** = closing signature token (`15/16` in `1889–1892`; contrasts with `M2` in `1890-09-30`).

### 2.2 Layer 2: CVC-Dominant 3-Letter Code Tokens (Introduced October 1889)
Absent from the 36 notices of 1888, a new class of 3-letter tokens appears starting in October 1889 in the closing slot before `n8 / n6 / lux / M1`:
- Frequencies across the 16 `1889–1892` notices (`15` distinct tokens): `mer` (`9`), `lor` (`7`), `var` (`3`), `mil` (`3`), `mar` (`2`), and singletons `col` (`#5960`), `los`, `stg`, `ldt`, `sim`, `suc`, `sol`, `sic`, `far`, `moc`.
- **13 / 15** follow a strict consonant–vowel–consonant (`CVC`) template (exceptions: `stg`, `ldt`).
- **Key refutation (`mer ≠ merci`):** Notice `1890-10-02` contains **both** cleartext `merci` and coded `mer` in the same message (*"r. let. de médail. merci car suis si tris. ... lor mer n8 n6 M1."*).

Key archived sibling scans referenced above:
- `18891024-B4.jpg` (46,647 B, SHA-256 `d3cec98f9d8438ec54c4aa8f8f71d324be7ea1f5ad26bd858c71c1b81dd393c1`) — earliest `lor` and `mer` (`m8 lor car oui mer`).
- `18900930-B4.jpg` (31,114 B, SHA-256 `a1eb53ec044a85d99574b824c23918d17929ca0598050e8cb4183da69bf09529`) — `M2` contrast + `lor mer mil n6 M 1.`.
- `18901002-B4.jpg` (32,220 B, SHA-256 `3cdd6188f34628a76eb8b19f34a4b7eae3658fa2bded49a44bbf5905dbe2f471`) — `merci` + `mer` co-occurrence.
- `18901006-B4.jpg` (32,235 B, SHA-256 `5e0dd9ae6223740e9298c6d5514d52c1a5e5a97fa356c6d8250a861af0e88247`) — four consecutive trigrams (`mar, lor, sim, mil, Lux M1`).
- `18901009-B4.jpg` (32,356 B, SHA-256 `ae80357cacb30d1e1309c0e9fc6755c5f5693a858c0ca49b3c5a6c7e77d99e85`) — final notice of the 1890 daily run (`sic lor mer, g9, n8 n8 n6 far Lux M1.`).

## 3. Negative Cipher Sweeps (`reproduced_in_replay`)

- **Caesar shifts (`26`-letter & `25`-letter without `W`):** `0` shifts across all 15 Layer-2 trigrams produce ≥3 French 3-letter words.
- **Atbash (`mer→nvi`, `col→xlo`, `lor→oli`) & Reverse (`mer→rem`, `col→loc`, `lor→rol`):** non-lexical.
- **`MERCOLLOR` Caesar checks:** ROT-1 `NFSDPMMPS`, ROT-13 `ZREPBYYBE` (no French plaintext at any shift).

## 4. Honest Verdict & Reproducibility

Verdict: **`TRAFFIC_CARD_ONLY`**. The French framing of `#5960` is fully legible (*"[salutation], [distressed] since your departure, yours with God everything is under your protection [mer col lor n8], lux M1"*), but the private lexical values of `g2`, `g3`, `n8`, `M1`, `mer`, `col`, and `lor` cannot be uniquely recovered without the correspondents' private key.

Run `python -B verify_cat5960.py` (standalone stdlib-only, `STATIC_WHITELIST` fallback) to validate all 6 packet files, `cat5960_groups.tsv`, and exact parity with `replay_cat5960.run_replay()`.
