# Cyphersolver Submission Packet — Count Willem Lodewijk of Nassau-Dillenburg (5 April 1594)

- **Target / Related Catalogue Entry:** `KHA A23-311`, scan `027` (benchmark alias `casimir1618`; directly related to Cyphersolver Most Wanted [`solve/566.html`](https://cyphersolver.com/solve/566.html), Willem Lodewijk of Nassau-Dillenburg correspondence)
- **Author & Date:** Count Willem Lodewijk of Nassau-Dillenburg (Stadtholder of Friesland), Leeuwarden, 5 April 1594
- **Archive & Shelfmark:** Koninklijk Huisarchief (KHA), The Hague, `A23-311`, scan `027` (shared nomenclator word signs with scan `028`)
- **Contributor / Solver:** Vincent Johansson
- **Method:** From ciphertext alone (statistical null-divider isolation + homophonic/monoalphabetic solver + 1586–1642 Dutch Revolt 4-gram/5-gram LM verification; `z = +11.49σ` bundled 4-gram / `+13.43σ` DBNL 5-gram)
- **Prior Publication:** Standalone interactive audit repo at `https://github.com/OrjanLax345/willem-lodewijk-1594-cipher` and bundled verification at [`../../willem_lodewijk_1594/verify.py`](../../willem_lodewijk_1594/verify.py).

## Historical Summary
Written from Leeuwarden on 5 April 1594 — six weeks before the Siege of Groningen — Count Willem Lodewijk instructs his correspondent to stretch existing resources until the last day of June (*"den lezten iunii u behelpen kont"*), warning that wet weather (*"vochtigen we[d]ers halven"*) prevents taking the field early and that the States' army (*"Staten kriegsvolck"*) will not be ready before May. On the requested reinforcement of soldiers (*"versterckung van soldaten"*), he declines to risk moving troops yet (*"nit wagen derven"*) and postpones the decision until his correspondent explains how and by what route (*"woe ende wes weges"*) it can safely be carried out.

## Key Structure & Complete Key Table
- **Key breakthrough:** 7 of the 29 non-word signs (`S04, S08, S11, S17, S25, S26, S27` — 37/37 = `100.0%` at word edges) act strictly as **word-boundary nulls/dividers**. Stripping them yields a strict 1-to-1 20-letter substitution (`u = v`) plus 2 nomenclator word signs shared with scan `028` (`S28 = Staten`, `S32 = soldaat`, doubled `S32 S32 = soldaten`).
- Full machine-readable key table and stacked glyph-by-glyph verification output are reproduced by running `python verify.py` in [`../../willem_lodewijk_1594/`](../../willem_lodewijk_1594/README.md) (exact sign inventory in [`../../willem_lodewijk_1594/data/signs_027.md`](../../willem_lodewijk_1594/data/signs_027.md)).

## Coherent Original Plaintext (1594 Dutch / Low-German) & English Translation
1. **Original (coherent reading across all 9 cipher runs):** *"den lezten iunii u behelpen kont ... vochtigen we[d]ers halven ... Staten kriegsvolck voor maio nit ... versterckung van soldaten ... swaerlick solden weten abur te brengen ... nit wagen derven ... wtgestelt bis gi ons ... woe ende wes weges..."* (Complete 9-run reading and paleographic audit notes in [`../../willem_lodewijk_1594/data/recheck_027.md`](../../willem_lodewijk_1594/data/recheck_027.md).)
2. **English Translation:** *"[that you] can make do until the last day of June ... on account of the wet weather ... the States' troops will not [be ready] before May ... reinforcement of soldiers ... would scarcely know how to bring across ... dare not risk [it] ... postponed until you [inform] us ... how and by what means..."*

## Complete Ciphertext Transcription (9 Runs, `cipher_027_v2.txt`)
```text
[dat ghij bis] S01 S02 S03 S04 S05 S02 S06 S07 S02 S03 S08 S09 S10 S03 S09 S09 | S11 S10 S12 S02 S13 S02 S05 S14 S02 S03 S04 S15 S16 S03 S07 S17 [welcken ons]
[dicwiel mes det] S10 S16 S18 S13 S07 S09 S19 S02 S03 S04 S20 S02 S21 S02 S22 S23 S08 S13 S21 S05 S10 S02 S03 S04 S04 S01 S21 S07 S25 S10 S02 S05 S07 | S04 S04 S03 S09 S07 S11 | S23 S16 S04 | S23 S02 S02 S22 S11 | S10 S22 S16 S02 S26 | S23 S21 S05 S08 S15 S16 S03 S03 S02 S03 S27 S19 S02 S12 S22 S10 S09 S15 S02 S03 S26 [ock der heeren]
[ock der heeren] S28 S15 S22 S09 S02 S19 S23 S10 S16 S05 S18 S15 S04 S04 | S10 S16 S16 S16 S22 S26 | S29 S21 S09 S16 S11 | S03 S09 S07 S04 [verdick is]
[mij dat] S01 S02 S23 S02 S22 S32 | S16 S03 S23 S04 S12 S02 S22 S09 S18 S13 S07 [als soldt]
[ghij etobaal] S10 S02 S22 S23 S07 S02 S22 S18 S15 S10 S03 S19 S11 S10 S21 S03 | S32 S32 [begeeren daervan]
[welcke wij seer] S23 S20 S21 S02 S22 S05 S09 S18 S15 S04 | S23 S16 S05 S01 S02 S03 | S11 S20 S02 S07 S02 S03 S21 S12 S10 S22 S07 S02 S12 S22 S02 S03 S19 S02 S03 S27 [ende hebben]
[ditmael thelue] S03 S09 S07 | S11 S20 S21 S19 S02 S03 S01 S02 S22 S10 S02 S03 [sonder]
[sonder] S20 S07 S19 S02 S23 S07 S02 S05 S07 S17 S12 S09 S23 S19 S09 S04 S04 | S16 S03 S23 [beter antwoording]
[geeft] S20 S16 S02 S04 S02 S03 S01 S02 S04 S04 | S20 S02 S23 S04 | S20 S02 S19 S02 S23 [dat ons andtwoordt]
```
