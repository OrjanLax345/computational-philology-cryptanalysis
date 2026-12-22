# Cryptanalysis Report: Catalogue No. 11660 (Casa Comum `04504.004.030`)

**License:** MIT License (Copyright (c) 2026 Philology & Historical Cryptanalysis Research Archive).  
**Verdict:** `FULL_BREAK` (cipher system completely solved; core message and all three agenda items decoded cleanly; faint violet date/time tokens carry explicit paleographic caveats — not claimed as a noise-free complete reading).

## 1. Document Identification & Prior-Work Check

- **Repository:** Fundação Mário Soares e Maria Barroso, Casa Comum — Fundo Jaime Carvalhão Duarte, `07. Maçonaria`, `1913`
- **Shelfmark / Cota:** `04504.004.030` (`http://hdl.handle.net/11002/fms_dc_147363`)
- **Title:** *Aviso do Grupo Beneficente Solidariedade* (Lisbon)
- **Archive date:** `c. junho de 1913`
- **Physical medium:** One printed meeting-notice circular whose filled blanks (session type, date/time, agenda, and closing date) are stamped in faded violet rubber-stamp ink; portions of agenda lines 1 and 3 were partially retraced in black ink.
- **Prior-work sweep:**
  - `docs/solve/11660.html` records catalogue no. 11660 as open and unattempted, noting that the usual Portuguese masonic alphabet should be tested first.
  - `research/hunt_2026-12-21/iberia_latam/README.md` lists `04504.004.030` as an open lead.
  - Zero open or closed issues or pull requests reference `04504.004.030`.
  - This analysis is **ciphertext-only with respect to key material** (clear-text printed headers, archive dating, and unenciphered neighbor notices in the same 1913 folder supply institutional and template context).

## 2. Cipher System & Attestation Summary

The document uses the classic **2-letter-per-cell Portuguese Masonic Pigpen Cipher** (with `J = I`, `K/W/Y` omitted, and explicit Portuguese diacritics: `Ç` = `C` with cedilla dot below, `Ã` = `A` with tilde bar above):

- **Tic-tac-toe grid:** `A=┘`, `B=┘·`, `C=⊔` (`Ç=⊔¸`), `D=⊔·`, `E=└`, `F=└·` (unattested), `G=⊐`, `H=⊐·`, `I/J=□`, `L=□·`, `M=⊏` (unattested), `N=⊏·`, `O=┐`, `P=┐·`, `Q=⊓`, `R=⊓·`, `S=┌`, `T=┌·`.
- **X-grid:** `U=∨`, `V=∧`, `X=>` (unattested), `Z=<` (unattested).
- **Attestation split (computed programmatically by `replay_cat11660.py` from `transcription_cat11660.tsv`):**
  - **`20` active key entries = `17` attested `>= 2×` + `3` singletons (`1×`: `P`, `Q`, `V`)**
  - **`0` zero-occurrence entries** in `key_cat11660.tsv` (standard unattested slots `F=└·`, `M=⊏`, `X=>`, `Z=<` are excluded from the active table).
  - **`96` total transcribed tokens** across 7 ciphered lines.
  - **Zero symbol-to-letter conflicts.**

## 3. Neighbor Folder Sweep (`07. Maçonaria`, `1913`)

Forty-seven items (`04504.004.001`–`04504.004.044` plus related 1913 prints) reside in the same Casa Comum folder. Two clear-text *Grupo Beneficente Solidariedade* circulars bracketing `04504.004.030` confirm both the printed form and the regular meeting wording:

- **`04504.004.026` (1 June 1913):** Printed form identical to `04504.004.030`; filled in clear as `4 de JUNHO pelas 21 H`, with *Ordem dos Trabalhos* beginning with `Triangulação`, followed by a communication from Velhinho Correia and a religious matter.
- **`04504.004.033` (6 July 1913):** Printed form identical to `04504.004.030`; filled in clear as `sessão ordinária`, `9 do corrente pelas 21 horas`, with *Ordem dos Trabalhos* listing `Questão Alfredo de Magalhães`, `Assunto que onera o cofre`, and `Manifestação de 9 Agosto`.

## 4. Programmatic `strict_decoded` vs. Contextual Reading

All `strict_decoded` strings below are emitted directly by `replay_cat11660.py` with zero manual edits. Ambiguous or illegible faded-ink tokens remain `?` in strict output.

| Line | Printed context | `strict_decoded` | Contextual reading | English gloss | Paleographic status |
|------|-----------------|------------------|--------------------|---------------|---------------------|
| 1 | `á sessão ___ que se` | `ORDINARIA` | `ORDINARIA` | ordinary [session] | Clear (`D` center dot faint) |
| 2 | `realisa em ___` | `DE??IT? CORRENTE` | `DEZOITO CORRENTE` | [18th?] of the current [month] | `CORRENTE` clear/faint; day word very faint violet |
| 3 | *(continuation line)* | `?INTE ? HORAS` | `VINTE ? HORAS` | twenty [?] hours [i.e. 21:00?] | Very faint violet; middle slot illegible (not fabricated) |
| 4 | `ORDEM DOS TRABALHOS` (1) | `TRIANGULAÇÃO` | `TRIANGULAÇÃO` | Triangulation | Unambiguous (violet + partial black retrace; `Ç` dot and `Ã` bar visible) |
| 5 | `ORDEM DOS TRABALHOS` (2) | `QUESTÃO RELIGIOSA` | `QUESTÃO RELIGIOSA` | Religious question | Unambiguous (pure violet; tail verified at 6× zoom) |
| 6 | `ORDEM DOS TRABALHOS` (3) | `A SEGURANÇA DA REPUBLICA` | `A SEGURANÇA DA REPUBLICA` | The security of the Republic | Unambiguous (violet + partial black retrace) |
| 7 | `Lx.ª, ___ 1913` | `?VBSEIS IUNHO` | `?VBSEIS JUNHO` | [unresolved prefix + `SEIS`] June 1913 | `JUNHO` (`J=I=□`) and `SEIS` clear; 3-glyph prefix (`x=265–378`) unresolved in bare ink |

## 5. Honest Paleographic Caveats

1. **Line 7 prefix (`?VBSEIS`):** The trailing four glyphs (`┌ └ □ ┌`) unambiguously read `SEIS` ("six") and the month (`□ ∨ ⊏· ⊐· ┐`) unambiguously reads `JUNHO` ("June"). The first three positions (`x=265–378`) show a slanted bottom stroke, an unambiguous upward-pointing `∧` (`V`), and a `┘·` (`B`-shaped corner with blob). No Portuguese numeral or date word matches `?VBSEIS`; we therefore leave those three tokens unresolved in `strict_decoded` rather than forcing a conjectured reading such as `16` (`DEZASSEIS`/`DEZESSEIS`).
2. **Lines 2–3 (meeting date and hour):** `CORRENTE` and `HORAS` are faint but recoverable; `DEZOITO` ("18th", matching the lodge's Wednesday meeting cadence: 4, 11, **18**, 25 June 1913) and `VINTE [?]` ("twenty [?]", matching `21 horas` on neighbors `04504.004.026` and `04504.004.033`) are labeled strictly as contextual readings.
3. **Black ink retracing:** On lines 4 and 6, a clerk or later reader partially retraced faded violet rubber-stamp edges in black ink. Every retraced segment aligns with the underlying violet stamp (e.g., `N` on line 4 shows its bottom edge in violet and left+top+dot in black). A small stray black dot appears upper-right of `R` on line 4 and is logged in `transcription_cat11660.tsv`.
4. **Line 5 final glyph (`RELIGIOSA`):** Verified on a 6× raw/green-channel crop: the final glyph shows clear bottom + right edges (`┘` = `A`), confirming `QUESTÃO RELIGIOSA`.

## 6. Source Scan Integrity (SHA-256)

Raw archival scans are **not** bundled or embedded here; checksums record the exact images inspected:

| Local filename | Cota | Role | Bytes | SHA-256 |
|----------------|------|------|-------|---------|
| `04504.004.030_p1.jpg` | `04504.004.030` | Primary cipher notice | 154001 | `706ee8002dbcb93483ac7a6ade03be6b66aec8755263d24ff8b5049577cbf11b` |
| `neighbor_04504.004.026_p1.jpg` | `04504.004.026` | Clear neighbor (1 June 1913) | 160073 | `6860cd19ee027d0ca3cc3ef64901f7e9f8dadee3cac07ed163d137dddb1ed143` |
| `neighbor_04504.004.033_p1.jpg` | `04504.004.033` | Clear neighbor (6 July 1913) | 160760 | `35524389ccc7a8c26a23106b848cae7333f31aa4e5242b84831205accdd17df3` |

## 7. Reproduction

```bash
python replay_cat11660.py
python verify_cat11660.py
```
