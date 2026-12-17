# Track 9: The Indus Valley Script (~2600–1900 BCE)

Full-force computational philology and cryptanalytic courtroom across **5,680 ICIT Indus Valley inscriptions** (`3,678` strict-complete, `2,082` mold-deduplicated unique texts, `1,210` deduplicated square seals `SEAL:S`, and `42` West Asian / Persian Gulf trade seals), resolving Rao (*Science* 2009) vs. Farmer–Sproat–Witzel (*Language* 2014), cracking open the circular Gulf vs. square Indus split in the West Asian foreign seals, and symmetrically auditing **both Yajnadevam's Sanskrit decipherment and Field Cady's Proto-Dravidian decipherment** under a 1,000-random-key negative-control courtroom.

## Quick Standalone Verification
```bash
python verify_standalone.py
```

## Main Report
- **[indus_valley_script_report.md](indus_valley_script_report.md)** — Full independently verified dossier documenting:
  - **2 Critical Corpus-Hygiene Repairs:** Exposed `55.7%–72.1%` mass-produced tablet duplication (`TAB:B/C/I` collapsing `3,315` complete `len ≥ 2` texts to `2,082` unique texts, distorting raw OOS `H2/H1` from `0.777` down to `0.482`), and verified canonical reading order (`Jar '740'` final `928` vs initial `6` = `154.8:1`).
  - **Rao (2009) vs. Sproat (2014) & Carved Animal Iconography:** Non-linguistic Administrative Tag simulator (`Sim B`) matches Indus OOS `H2/H1` (`0.838` vs `0.815`); `4.2×` active anti-repetition (`4.9%` vs `20.6%`, `z = -14.9`, `XX = 0.9%`) and `POR = 0.863 (z = +48.3)` rule out phonetic alphabets/abjads; carved animals (`Unicorn, Zebu, Short-horned Bull, Elephant, Rhino, Tiger`) show **zero coupling to text (`MI z = +0.42, p = 0.337, 0` FDR signs)** while artifact class couples massively (`z = +30.80, 20` FDR signs).
  - **Grammar, Pan-Indus Standardization & West Asian Foreign Seals:** `+2.08` to `+2.38`-bit right-edge terminal funnel surviving Jar-`'740'` removal (`3-slot CV = 79.9% acc, z = +58.06`); Harappa vs Mohenjo-Daro `SEAL:S` is statistically identical (`bigram z = +0.19`) while maritime Gujarat shows a genuine local bigram dialect (`z = +4.05, p = 0.0004`); **Rao's West Asian anomaly (`z = +4.74..+6.79`) is 100% real, driven by common domestic signs in non-Indus order (`62.5%` OOV bigrams, `z = +7.32`), and concentrated entirely in circular Gulf/Dilmun seals (`SEAL:C`, `83.2%` OOV bigrams, `z = +9.12`)** while exported square Indus seals (`SEAL:S`) obey domestic grammar (`z = +0.37`).
  - **Symmetric 1,000-Random-Key Decipherment Courtroom:** **BOTH Yajnadevam (Sanskrit) and Field Cady (Proto-Dravidian) FAIL blind controls.** Yajnadevam's keys require `273–3,424` signs for Shannon unicity (`73×–916×` longer than a 3.74-sign seal) and a completely random homophonic key already parses `88.4%` of seals into fluent 1-or-2-word Monier-Williams Sanskrit; pinning just 3 known positional edge signs collapses **both** camps into noise (Yajnadevam bigram LL `z = +0.51, p = 0.356`; Field Cady internal LL `z = +1.39, p = 0.075`, boundary roots `z = -0.03`, beating `0/4` outgroups).

## Contents
- `verify_standalone.py` — Zero-dependency standalone verification script
- `scripts/` — [build_indus_corpus.py](scripts/build_indus_corpus.py), [specialist1_speech_vs_symbols.py](scripts/specialist1_speech_vs_symbols.py), [specialist2_grammar_geography_westasia.py](scripts/specialist2_grammar_geography_westasia.py), [specialist3_decipherment_audit.py](scripts/specialist3_decipherment_audit.py), [verify_indus.py](scripts/verify_indus.py)
- `data/` — [indus_corpus_clean.json](data/indus_corpus_clean.json), [indus_hygiene_audit.json](data/indus_hygiene_audit.json), [specialist1_speech_vs_symbols.json](data/specialist1_speech_vs_symbols.json), [specialist2_grammar_geography_westasia.json](data/specialist2_grammar_geography_westasia.json), [specialist3_decipherment_audit.json](data/specialist3_decipherment_audit.json), [independent_indus_verification.json](data/independent_indus_verification.json)
