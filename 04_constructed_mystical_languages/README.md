# Track 4: Constructed & Mystical Languages (Hildegard of Bingen + John Dee’s Enochian)

Paired permutation-controlled forensic reverse-engineering of the two most famous medieval and Renaissance "revealed" languages — separated by 430 years yet sharing the exact same human cognitive exoticization filter (`e`-suppression + `z`-spamming).

## Reports
- **[Hildegard of Bingen’s *Lingua Ignota* (c. 1150 CE)](lingua_ignota_reverse_engineered.md)** — `713` numbered entries; cracked as bilingual Middle High German (`+13.05σ`) + Latin (`+10.93σ`) relexification with semantic classifiers (`-buz`, `-ia`, `-ol`, `-libiz`).
- **[John Dee & Edward Kelley’s *Enochian* (1583–1584)](enochian_forensics_report.md)** — all **48 Calls** (`+17.23σ` English SVO calque, `+3.02σ` clean English phonetic leakage vs. `-1.03σ` Finnish negative control), **21 scrambled non-acrophonic letter names (`14.3%`)**, and **58 *Liber Loagaeth* tables** (`0` shared words with Calls, `0` Renaissance ciphers vs. `+58σ`/`+30σ` controls, `Row H2 = 3.05 < Col H2 = 3.69` row-by-row horizontal glossolalia).

## Data & Scripts
- `data/` — Parsed corpora (`lingua_ignota_1011.json`, `enochian_corpus.json`) and complete JSON statistical reports.
- `scripts/` — Full runnable forensics, permutation, and cryptanalysis scripts.
