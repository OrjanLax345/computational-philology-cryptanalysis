# Track 5: Voynich Manuscript (Beinecke MS 408) — 6-Axis Computational Forensics & Hypothesis Elimination

A permutation-controlled, multi-corpus forensic investigation of Yale Beinecke MS 408 (`37,900` Takahashi `H` EVA tokens across `225` folios, aligned with Currier A/B, quire/bifolio sheets, and Lisa Fagin Davis's 5 scribes) against **7 empirical medieval & constructed controls** and **4 calibrated generative simulators** across **6 simultaneous structural diagnostics**.

## Main Report
- **[voynich_forensics_report.md](voynich_forensics_report.md)** — Full 7-way comparative benchmark, model-free character positional rigidity (`POR`), line-as-functional-unit permutation tests (`N = 1,000`), within-scribe Montemurro–Zanette Topic MI (`N = 500` folio shuffles), Simpson's-paradox-controlled conjugate bifolio codicology, and the 6-axis generative simulator showdown (Timm–Schinner self-citation, `100%` lossless Greshko Naibbe verbose cipher on Medieval Latin, Word-Homophone nomenclator, and Rugg Cardan Grille).

## Headline Findings
- **Eliminated Hypotheses (fail 3–5 of 6 simultaneous diagnostics):** Glossolalia (*Liber Loagaeth*), Hildegard/Enochian relexified conlangs, plain unencoded European languages (even after merging 13 multi-character EVA ligatures), vanilla Rugg Cardan Grille, vanilla Timm–Schinner self-citation (`9.45×` local spike vs. `1.06×–1.72×`; `−0.67σ` Topic MI), and vanilla Greshko Naibbe continuous bigram ciphers (destroys 90% of Medieval Latin Topic MI `+22.21σ → +2.29σ` and fails line breaks).
- **Physical Production Proof:** Strictly inside **Herbal Scribe 1** (`95` folios across `9` quires, zero section/scribe confound), conjugate halves of the same unfolded parchment bifolium share significantly more vocabulary than non-conjugate leaves in the exact same quire (`z = +3.12σ`; `+6.84σ` in Pharma Scribe 1), independently corroborating bifolium-by-bifolium production before binding.
- **Only Two Narrowly Constrained Survivors:** (1) a word/morpheme-level structured encoding or tabular shorthand with explicit line-scoped framing, or (2) a multi-codebook, section-seeded, line-structured procedural workshop hoax.

## Contents
- `scripts/` — [voynich_corpus.py](scripts/voynich_corpus.py), [voynich_benchmark.py](scripts/voynich_benchmark.py), [voynich_lines_and_slots.py](scripts/voynich_lines_and_slots.py), [voynich_topics_and_scribes.py](scripts/voynich_topics_and_scribes.py), [voynich_codicology_check.py](scripts/voynich_codicology_check.py), [voynich_simulators.py](scripts/voynich_simulators.py)
- `data/` — [voynich_corpus_summary.json](data/voynich_corpus_summary.json), [voynich_benchmark.json](data/voynich_benchmark.json), [voynich_lines_slots.json](data/voynich_lines_slots.json), [voynich_topics_scribes.json](data/voynich_topics_scribes.json), [voynich_codicology_check.json](data/voynich_codicology_check.json), [voynich_simulators.json](data/voynich_simulators.json)
