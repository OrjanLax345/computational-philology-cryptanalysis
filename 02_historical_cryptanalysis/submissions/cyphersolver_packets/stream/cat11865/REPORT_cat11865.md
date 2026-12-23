# Cat #11865 — Five-Line Cipher from the Mainz Charterhouse (Hs I 229, f. 75v, 15th c.)

**License:** MIT License (see `LICENSE`)  
**Verdict:** `TRAFFIC_CARD_ONLY` (unbroken 15th-century manuscript cipher; no fabricated plaintext)  
**Analysis:** Google Gemini (via Google Antigravity)

## Provenance & Source Scans

- **Shelfmark:** Mainz, Wissenschaftliche Stadtbibliothek, `Hs I 229, f. 75v` (mid-15th century volume; note undated)
- **Context:** Blank verso immediately preceding a formal Latin sermon (*De Sacra Eucharistia*) on `f. 76r`, written in a distinct, more cursive hand with a brief marginal header at upper right reading `Scoth` (or `Scotk` / `Scoch`).
- **Access Note:** The Heidelberg viewer HTML page returned an automated bot-challenge page; the officially published IIIF Presentation API manifest (`manifest.json`) and direct `diglitData/image/` JPEG resources served `HTTP 200 image/jpeg` openly without restriction.
- **Target Folio `f. 75v` SHA-256 (`mzstb_hs_i_229_075v.jpg`, 343,498 bytes, 1452×2203):**  
  `cd1ab2474beb418c4482b580e66adbca364abcf71c9206bba697610fbb3a03b2`
- **Adjacent Context Folio `f. 76r` SHA-256 (`mzstb_hs_i_229_076r.jpg`, 478,364 bytes, 1452×2203):**  
  `a17cf8e59510fd0abf2e915fff2eb00f62f40cef1f7ad84543808cbaa4f91dff`

## High-Resolution Visual Transcription

Inspected via 2× full-block and 3×–4× line/glyph crops. Word-by-word tokens, punctuation, and superscripts are cataloged in `cat11865_groups.tsv`:

| Line | Raw Transcription (with Ink Marks) | Clean Words | Letters |
|---|---|---|---|
| L1 | `megb meff.b hy b eqor t ah hohna` | 8 | 24 |
| L2 | `An fqopm byaqk hfab fdozn meqp bkecgfeq` | 7 | 33 |
| L3 | `finebt 'bbid. 'kk wzo gdsa` | 5 | 19 |
| L4 | `Cmeff kbamb gozfl doczy hmcny kafm da` | 7 | 31 |
| L5 | `oxyb mefi da bmefb dbago` | 5 | 20 |
| **Total** | **32 space-separated tokens** | **32** | **127** |

### Paleographic Marks Preserved Separately from Clean Tokens
- `W02` (`meff.b`): raised internal dot between `ff` and `b`.
- `W08` (`hohna`): small superscript curl above penultimate glyph.
- `W17` (`'bbid.`) and `W18` (`'kk`): leading apostrophe/tick marks; trailing period on `W17`.
- `W21` (`Cmeff`): capital `C` and sub-dot beneath `e`.
- `W25` (`hmcny`): dot above `h` and superscript `e`/`æ` mark above `c`/`o` (possible German umlaut/diphthong).

## Statistical & Structural Findings

All values are verified deterministically by `python -B replay_cat11865.py`:

- **Alphabet:** **23 distinct letters** across **127 tokens**, omitting `j`, `u`, and `v` (`w` occurs once in `W19 wzo`)—matching a medieval 23-letter alphabet.
- **Frequency Concentration:** Top-5 share = **`46.46%`**, top-6 share = **`53.54%`** (`b:15, f:13, a:11, m:10, e:10, o:9`), closely matching natural-language concentration (Latin/German ≈ 52–58%).
- **Index of Coincidence (IC):** Combined **`0.0590`** (per-line: `L1=0.0580`, `L2=0.0492`, `L3=0.0351`, `L4=0.0516`, `L5=0.0632`)—well above random (`0.0385`), slightly below pure uninflected German (`≈0.076`) or Latin (`≈0.072`).
- **Repeating Stems & Words:**
  - `mef` occurs **4 times** across 3 lines (`W02 meffb`, `W21 cmeff`, `W29 mefi`, `W31 bmefb`).
  - `meff` repeats verbatim in `W02` and `W21`.
  - `da` repeats verbatim at `W27` (`L4` end) and `W30` (`L5:3`).
- **Anomalous Tokens:** Word-initial double `bb` (`'bbid.`), standalone double `kk` (`'kk`), singletons `b` (`W04`) and `t` (`W06`), and internal dot `meff.b` (`W02`) resist simple prose Latin/German monoalphabetic word matching and may reflect embedded numerals, scribal abbreviations, or a non-standard encipherment convention.

## Negative-Result Cryptanalysis Battery

### Reproduced Deterministically by `replay_cat11865.py`
Calibrated against 127-char reference passages (German = `225.14`, Latin = `207.18` log-bigram points):
- Caesar (26 shifts, DE and LA) and Atbash+Caesar (26 shifts, DE).
- Affine mod 26 (312 coprime pairs, forward and reversed words, DE and LA).
- Classic medieval vowel-to-following-consonant substitution (`b=a, f=e, k=i, p=o, x=u`).
- Trithemius progressive shifts (`start=0..25`, `step=±1`, DE).
- Exhaustive `p=2` Vigenère (676 keys, DE) and 1-char primer autokey (`vig_pt`, `vig_ct`, `beau_pt`, `var_pt`, DE).
- Deterministic 20-restart German bigram-log simulated annealing (seed `42`).  
**Result:** Zero coherent Latin or German plaintext.

### Additional Exploratory Sweeps (Outside `replay_cat11865.py`)
- 120-restart trigram+word-bonus German and Latin SA (forward and reversed words).
- All 120 permutations of `{b,f,k,p,c5} -> {a,e,i,o,u}`, 23/24-letter Latin Caesar & Atbash, consonant-only/vowel-only shifts, adjacent pair swaps, in-word 2-char swaps, per-line Caesar, half-alphabet swaps.
- Hill-climb Vigenère & Beaufort `p=2..5` (DE and LA), rail fence `2..8` + Caesar, null-drop IC checks.
- 12 pinned German `meff`-stem SA runs (`HERR`, `DASS`, `BESS`, `MESS`, `LASS`, `MANN`, `SINN`, `GOTT`, `MITT`, `BITT`, `WELL`, `KENN`).  
**Result:** Zero coherent multi-line prose; no fabricated reading claimed.

## Conclusion & Verdict

**`TRAFFIC_CARD_ONLY`.** The Mainz Charterhouse note (`Hs I 229, f. 75v`) is an authentic, high-clarity 15th-century 127-character cipher with clear natural-language concentration (`top-6 = 53.5%`, `mef` ×4, `da` ×2) but resists standard monoalphabetic, vowel-substitution, polyalphabetic, and transposition attacks. Its flattened IC (`0.0590`) and anomalous diacritics/tokens (`'bbid.`, `'kk`, `meff.b`, `hmcny` superscript, singletons `b`/`t`) warrant further specialist paleographic study rather than speculative decoding.
