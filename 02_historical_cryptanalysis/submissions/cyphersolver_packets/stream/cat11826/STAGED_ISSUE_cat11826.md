# STAGED ARCHIVE-ONLY — Catalogue #11826 Solution Draft (Do Not Post Upstream Automatically)

> **STAGED ARCHIVE-ONLY:** Prepared strictly for local MIT archival preservation. No external issue or pull request has been opened.

**License:** MIT License (see `LICENSE`).
**Target:** Unsolved Catalogue no. `11826`
**Title:** A. Martínez, Teloloapan, to Álvaro Obregón and Trinidad Mastache, two near-parallel cipher telegrams, 22 April 1920
**Method:** `ciphertext-only break`
**Extent:** Complete reading of both telegrams (0 unread gaps); strict raw-ink match `178/191 (93.2%)` (`180/191 (94.2%)` counting sentence-stop tokens `36`/`38`).
**Previously published?** No decipherment found in catalogue notes, `docs/solve/11826.html`, or across all 81 pages of UNM item `5842`.

## Source Files & SHA-256 Verification
| File | Bytes | SHA-256 | Notes |
|---|---|---|---|
| `unm_5842.pdf` | `15074616` | `cc9ab9681e083810bb963e0f45c1db0e70f860926844af37206ba584a01a9c10` | UNM Digital Collections FAPECFT item `5842`, PDF pp. 47–48 (fols. 127–128) |

## Cipher System & Key
**3×9 column-major regular-alphabet Polybius substitution (`A=0..Z=25`, excl. `Ñ`):**
`code = str((k % 3) + 1) + str((k // 3) + 1)`.

```text
Row 1: 11=A 12=D 13=G 14=J 15=M 16=P 17=S 18=V 19=Y
Row 2: 21=B 22=E 23=H 24=K 25=N 26=Q 27=T 28=W 29=Z
Row 3: 31=C 32=F 33=I 34=L 35=O 36=R 37=U 38=X
```

Attestation split across 191 raw tokens: `19` active grid entries (`17` attested ≥2× + `2` singletons: `14=J` slip on B L5, `38=X` stop on B L3); `7` algebraic unattested entries (`13=G`, `18=V`, `19=Y`, `23=H`, `24=K`, `28=W`, `29=Z`); `2` out-of-table ink slips on Form A L1 (`41` for `35=O`, `77` for `17=S`).

## Readings (Raw Ink Separated from Normalized Spanish)
### Form A — Fol. 127 (PDF p. 47), Núm. 3, to Gral. Álvaro Obregón (91 tokens)
- **Raw decode:** `TOD[41]DI[77]TRITODEACUERDORTRANQUILIDADINALTERABLEESPERAMOSSUSORDENESPARATODOAQUELLOOUESEOFRESCA`
- **Reading:** *TODO DISTRITO DE ACUERDO. TRANQUILIDAD INALTERABLE. ESPERAMOS SUS ÓRDENES PARA TODO AQUELLO QUE SE OFRESCA [ofrezca].*
- **Translation:** "Whole district in agreement. Unalterable calm. We await your orders for anything that may arise."

### Form B — Fol. 128 (PDF p. 48), Núm. 21, to Lic. Don Trinidad Mastache (100 tokens)
- **Raw decode:** `TODODISTRITODEACUERDOXTRASQUILIDADIMALTERABLEESPERANOJSUSORDEMESPARATODOLOOUESEOFRESCAMOSFALTAPARRUE`
- **Reading:** *TODO DISTRITO DE ACUERDO. TRANQUILIDAD INALTERABLE. ESPERAMOS SUS ÓRDENES PARA TODO LO QUE SE OFRESCA [ofrezca]. NOS FALTA PARQUE.*
- **Translation:** "Whole district in agreement. Unalterable calm. We await your orders for anything that may arise. We lack ammunition."

## Key Forensic Notes
- Both forms share `35-37-22` (`OUE`) for `QUE` (`26-37-22`), showing a common Teloloapan encipherment slip.
- Form B adds the final operational plea **`NOS FALTA PARQUE`** ("we lack ammunition") absent from Form A, and exhibits four `15`/`25` (`M`/`N`) clerk slips (`IMAL`, `ESPERANO`, `ORDEMES`, `MOS`), plus `14` for `17` (`SUS`) and `36` for `26` (`PARQUE`).
- Form A exhibits two out-of-table ink slips on line 1 (`41` for `35`, `77` for `17`) and writes `36` (overwritten) where Form B writes `38` (`X`) as the sentence stop.
- Neighbor sweep (all 81 pages of UNM `5842`) found no decipherment; pp. 76–77 (fols. 155–156) carry a cipher/clear pair of a *different* modulo-20 table (*"Clave Mayor Estrada"*, 23 April 1920).

## Verification
Run `python replay_cat11826.py` and `python verify_cat11826.py` (both MIT, `EXIT 0`). Full token-by-token audit in `cat11826_transcriptions.tsv` and `cat11826_key.tsv`.
