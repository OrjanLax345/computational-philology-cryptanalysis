> **STAGED ARCHIVE-ONLY** — Prepared strictly for the archival research mirror; **not** filed upstream.

# Solution: Catalogue No. 11660 — Grupo Beneficente Solidariedade, Lisbon (`04504.004.030`, June 1913)

**License:** MIT License (Copyright (c) 2026).

## Summary

- **Catalogue ID:** 11660 (`docs/solve/11660.html` — currently open and unattempted; `research/hunt_2026-12-21/iberia_latam/README.md` notes it as an open lead; zero open or closed issues reference `04504.004.030`)
- **Archive:** Fundação Mário Soares e Maria Barroso, Casa Comum — Fundo Jaime Carvalhão Duarte (`07. Maçonaria`, `1913`), cota `04504.004.030` (`http://hdl.handle.net/11002/fms_dc_147363`)
- **Cipher system:** Classic 2-letter-per-cell Portuguese Masonic Pigpen (`J = I`, `K/W/Y` omitted; diacritics `Ç` = `⊔¸` with cedilla dot below, `Ã` = `┘̃` with tilde bar above)
- **Key attestation:** `20` active entries = `17` attested `>= 2×` + `3` singletons (`1×`: `P`, `Q`, `V`), `0` zero-occurrence entries, `96` total tokens, `0` conflicts (unattested standard slots `F=└·`, `M=⊏`, `X=>`, `Z=<` excluded from active key)
- **Methodology:** Ciphertext-only with respect to key material (clear-text printed header and unenciphered neighbor notices `04504.004.026` and `04504.004.033` provide template context).

## Decoded Text (`strict_decoded` vs. Contextual)

- **Line 1** (`á sessão ___ que se`): `ORDINARIA` (*ordinary [session]*)
- **Line 2** (`realisa em ___`): `DE??IT? CORRENTE` — contextual: `DEZOITO CORRENTE` (*[18th?] of the current month*; faint violet)
- **Line 3** (continuation): `?INTE ? HORAS` — contextual: `VINTE ? HORAS` (*twenty [?] hours [21:00?]*; very faint violet, middle slot illegible and not fabricated)
- **Line 4** (*Ordem dos Trabalhos*, 1): `TRIANGULAÇÃO` (*Triangulation*)
- **Line 5** (*Ordem dos Trabalhos*, 2): `QUESTÃO RELIGIOSA` (*Religious question*)
- **Line 6** (*Ordem dos Trabalhos*, 3): `A SEGURANÇA DA REPUBLICA` (*The security of the Republic*)
- **Line 7** (`Lx.ª, ___ 1913`): `?VBSEIS IUNHO` — contextual: `?VBSEIS JUNHO` (*[unresolved 3-glyph prefix + `SEIS`] June 1913*)

## Honest Caveats

The cipher system, session type, all three agenda items, and the month (`JUNHO`) are solidly broken. Faint violet date tokens on lines 2–3 and the anomalous 3-glyph prefix preceding `SEIS` on line 7 are flagged explicitly as uncertain/unresolved rather than over-claimed as a noise-free complete reading. Partially retraced black ink on lines 4 and 6 follows the underlying violet stamp impressions and is logged token by token in `transcription_cat11660.tsv`.

## Source Scan Checksums (SHA-256)

No archival images are embedded or committed.

| Filename | Cota | Bytes | SHA-256 |
|----------|------|-------|---------|
| `04504.004.030_p1.jpg` | `04504.004.030` | 154001 | `706ee8002dbcb93483ac7a6ade03be6b66aec8755263d24ff8b5049577cbf11b` |
| `neighbor_04504.004.026_p1.jpg` | `04504.004.026` | 160073 | `6860cd19ee027d0ca3cc3ef64901f7e9f8dadee3cac07ed163d137dddb1ed143` |
| `neighbor_04504.004.033_p1.jpg` | `04504.004.033` | 160760 | `35524389ccc7a8c26a23106b848cae7333f31aa4e5242b84831205accdd17df3` |

## Verification Files

- `key_cat11660.tsv` — active attested cipher table (`20` entries)
- `transcription_cat11660.tsv` — token-by-token raw glyph & ink-layer log (`96` tokens)
- `verified_cat11660.json` — machine-readable summary & scan SHA-256 manifest
- `replay_cat11660.py` — reproducible decoder (`EXIT 0`)
- `verify_cat11660.py` — independent verifier (`EXIT 0`)
