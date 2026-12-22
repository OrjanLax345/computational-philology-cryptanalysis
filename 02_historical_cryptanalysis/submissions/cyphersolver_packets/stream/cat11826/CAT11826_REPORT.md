# Catalogue #11826 — Full Break: A. Martínez (Teloloapan) Cipher Telegrams to Obregón and Mastache (22 April 1920)

**License:** MIT License (see `LICENSE`).
**Verdict:** `FULL_BREAK` (method: **ciphertext-only break**).
**Source:** FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inv. 66 (2), fols. 127–128; UNM Digital Collections item `5842`, PDF pp. 47–48 (`unm_5842.pdf`, `15,074,616` bytes, SHA-256 `cc9ab9681e083810bb963e0f45c1db0e70f860926844af37206ba584a01a9c10`).

## 1. Prior-Work & Scope Check
- Project page: `https://cyphersolver.com/solve/11826.html` (open, no decipherment listed).
- Prior scout note: `research/hunt_2026-12-21/latam_spain2/ready.json` confirmed two near-parallel forms of 7 and 8+ lines (~190 groups over ~21 values), tested against the Maycotte–Obregón table (negative) and flagged as open.
- Disambiguation: closed catalogue entry `#5842` is an unrelated 1879 *Le Figaro* personal notice; UNM item `5842` is the archival PDF volume holding catalogue `#11826` (PDF pp. 47–48) and `#11827` (PDF p. 49).
- No contemporary decipherment of `#11826` appears on either form or anywhere in the 81-page UNM item `5842` PDF.

## 2. Archival Neighbor Sweep (UNM Item 5842, PDF pp. 1–81)
Contact sheets were built for all 81 pages (pp. 1–40, 41–55, 56–81), with high-resolution checks of pp. 47, 48, 54, 76, and 77:
- **PDF p. 49 (fol. 129):** Separate cipher telegram from Col. Gerónimo G. Álvarez to Mastache (catalogue `#11827`); uses a different numeric cipher.
- **PDF p. 50 (fol. 130):** Clear reply to Álvarez (*"Puede Ud. esperarme esa Ciudad"*).
- **PDF p. 54 (fol. 134):** *Servicio de Escala* slip by Mayor M. Bourges (*"No tengo clave aquí voy a descifrarlo y en seguida mandaré la contestación o regresaré yo="*).
- **PDF pp. 76–77 (fols. 155–156):** *Servicio de Escala* pair dated 23 April 1920 (*"Clave Mayor Estrada"*, Benito Ramírez to Gen. Maycotte) — a cipher-plus-clear pair in a distinct modulo-20 homophonic table (e.g., `25-97-21-58-11-56-39` = *cuantos*), confirming that multiple keys circulated concurrently in Guerrero in April 1920.

## 3. Recovered Cipher System & Key Table
The cipher is a **3×9 column-major regular-alphabet Polybius substitution** over the 26-letter alphabet (`A–Z`, excluding `Ñ`), with row digit (`1–3`) first and column digit (`1–9`) second:

```text
code = str((k % 3) + 1) + str((k // 3) + 1)    for k = 0..25 (A=0..Z=25)
```

| Row \ Col | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| **1** | `11=A` | `12=D` | `13=G` | `14=J` | `15=M` | `16=P` | `17=S` | `18=V` | `19=Y` |
| **2** | `21=B` | `22=E` | `23=H` | `24=K` | `25=N` | `26=Q` | `27=T` | `28=W` | `29=Z` |
| **3** | `31=C` | `32=F` | `33=I` | `34=L` | `35=O` | `36=R` | `37=U` | `38=X` | — |

**Attestation split (computed programmatically across 191 raw tokens):**
- **19 active grid entries seen** = **17 attested ≥2×** + **2 singletons (`14=J`, `38=X`)**
  - `14=J` (1×): raw ink clerk slip on Form B L5 for `17=S` (*SUS*).
  - `38=X` (1×): telegraph full-stop separator on Form B L3 (*ACUERDO X TRANQUILIDAD*).
- **7 algebraic unattested entries**: `13=G`, `18=V`, `19=Y`, `23=H`, `24=K`, `28=W`, `29=Z`.
- **2 out-of-table raw ink slips** on Form A L1: `41` (for `35=O`) and `77` (for `17=S`).

*(Index of coincidence: Form A = `0.0713`, Form B = `0.0739`, combined = `0.0770`, matching Spanish `~0.0775`.)*

## 4. Strict Raw-Ink Decode vs. Editorial Reading

### Form A — Fol. 127 (PDF p. 47), Tel. Núm. 3, to Gral. Álvaro Obregón
- **Header:** `Teloloapan`, `22 de Abril de 1920`, `H.D. 9.45`, `H.R. 12.10`, `Ciudad Bravos, Gro.`, passed by `El Cap. 1o. E. Corella`, signed `A. Martínez`.
- **Tokens:** `91`
- **Strict raw-ink decode:**
  `TOD[41]DI[77]TRITODEACUERDORTRANQUILIDADINALTERABLEESPERAMOSSUSORDENESPARATODOAQUELLOOUESEOFRESCA`
- **Editorial Spanish reading (with clerk slips annotated, 0 gaps):**
  > *TODO DISTRITO DE ACUERDO. TRANQUILIDAD INALTERABLE. ESPERAMOS SUS ÓRDENES PARA TODO AQUELLO QUE SE OFRESCA [ofrezca].*
- **English translation:**
  > "Whole district in agreement. Unalterable calm. We await your orders for anything that may arise."
- **Strict raw-ink match:** `87/91 (95.6%)` excluding stop-marker `36`; `88/91 (96.7%)` counting `36` as stop separator.

### Form B — Fol. 128 (PDF p. 48), Tel. Núm. 21, to Lic. Don Trinidad Mastache
- **Header:** `Teloloapan`, `22 de Abril de 1920`, `H.D. 9.45`, `H.R. 11.14`, `Ciudad Bravos, Gro.`, passed by `El Cap. 1o. E. Corella`, signed `A. Martínez`.
- **Tokens:** `100`
- **Strict raw-ink decode:**
  `TODODISTRITODEACUERDOXTRASQUILIDADIMALTERABLEESPERANOJSUSORDEMESPARATODOLOOUESEOFRESCAMOSFALTAPARRUE`
- **Editorial Spanish reading (with clerk slips annotated, 0 gaps):**
  > *TODO DISTRITO DE ACUERDO. TRANQUILIDAD INALTERABLE. ESPERAMOS SUS ÓRDENES PARA TODO LO QUE SE OFRESCA [ofrezca]. NOS FALTA PARQUE.*
- **English translation:**
  > "Whole district in agreement. Unalterable calm. We await your orders for anything that may arise. We lack ammunition."
- **Strict raw-ink match:** `91/100 (91.0%)` excluding stop-marker `38`; `92/100 (92.0%)` counting `38` (`X`) as stop separator.

### Notable Differences Between the Two Forms
1. **Substantive wording:** Form A omits the final 14-letter sentence **`NOS FALTA PARQUE`** ("we lack ammunition") present on Mastache's copy (received 56 minutes earlier, 11:14 vs. 12:10), and writes **`TODO AQUELLO`** where Form B writes **`TODO LO`**.
2. **Shared encipherer slip:** Both forms encode **`QUE`** as **`35-37-22` (`OUE`)** instead of `26-37-22` (`QUE`), proving both copies descend from a common Teloloapan encipherment slip (`O`/`Q` confusion).
3. **Orthography:** Both forms spell *ofrezca* as **`OFRESCA`**, standard Mexican Spanish *seseo* orthography.
4. **Clerk / transmission slips:** Logged verbatim in `cat11826_transcriptions.tsv` and audited at 4× zoom (see §5).

## 5. Blind 4× Ink Audit of Every Slip
| Form | Line:Tok | Raw Ink | Raw Val | Expected | Expected Val | Category | Ink Verification |
|---|---|---|---|---|---|---|---|
| A | L1:4 | `41` | `?` | `35` | `O` | `out_of_table_slip` | p.47 L1: clear ink '41' (out of 1-3 x 1-9 grid) for '35' (O in 'todo'); compare p.48 L1 '35' |
| A | L1:7 | `77` | `?` | `17` | `S` | `out_of_table_slip` | p.47 L1: clear ink '77' (crossed 7s, out of grid) for '17' (S in DISTRITO); compare p.48 L2 '17' |
| A | L2:11 | `36` | `R` | `36` | `R` | `stop_marker` | p.47 L2 end: '36' (R, overwritten in pencil over earlier digit) acting as sentence-stop separator before TRANQUILIDAD; parallel to Form B '38' (X) |
| A | L6:13 | `35` | `O` | `26` | `Q` | `shared_enc_slip` | p.47 L6: '35' (O) for '26' (Q in QUE); shared identically with Form B L7 ('35-37-22' = 'OUE' for 'QUE') — likely original Teloloapan encipherment slip |
| B | L3:4 | `38` | `X` | `38` | `X` | `stop_marker` | p.48 L3: '38' (X) as standard telegraph full-stop separator between sentences (ACUERDO X TRANQUILIDAD) |
| B | L3:8 | `17` | `S` | `25` | `N` | `clerk_slip` | p.48 L3: clear ink '17' (S) for '25' (N in TRANQUILIDAD); compare p.47 L3 '25' |
| B | L4:5 | `15` | `M` | `25` | `N` | `clerk_slip` | p.48 L4: clear ink '15' (M) for '25' (N in INALTERABLE); compare p.47 L3 '25' |
| B | L5:7 | `25` | `N` | `15` | `M` | `clerk_slip` | p.48 L5: clear ink '25' (N) for '15' (M in ESPERAMOS); compare p.47 L4 '15' |
| B | L5:9 | `14` | `J` | `17` | `S` | `clerk_slip` | p.48 L5: clear ink '14' (J) for '17' (S in SUS); compare p.47 L5 '17' |
| B | L6:3 | `15` | `M` | `25` | `N` | `clerk_slip` | p.48 L6: clear ink '15' (M) for '25' (N in ORDENES); compare p.47 L5 '25' |
| B | L7:2 | `35` | `O` | `26` | `Q` | `shared_enc_slip` | p.48 L7: '35' (O) for '26' (Q in QUE); shared identically with Form A L6 |
| B | L8:2 | `15` | `M` | `25` | `N` | `clerk_slip` | p.48 L8: clear ink '15' (M) for '25' (N in NOS); M/N confusion (4th 15/25 swap in Form B) |
| B | L8:12 | `36` | `R` | `26` | `Q` | `clerk_slip` | p.48 L8: clear ink '36' (R) for '26' (Q in PARQUE = ammunition); single-digit row slip 2->3 |

**Honest strict-bar summary:** Both forms are **100% completely readable** (zero open gaps, deterministic 3×9 column-major A–Z rule recovered blind from ciphertext alone). Because telegraph transmission introduced out-of-table (`41, 77`) and `M`/`N` (`15`/`25`) slips, raw unedited ink agrees strictly with intended Spanish letters on **178/191 (93.2%)** tokens (**180/191 (94.2%)** counting stop separators `36`/`38`). Raw ink is preserved unmodified in `cat11826_transcriptions.tsv` and `cat11826_verified.json`.

## 6. Reproduction
- `python replay_cat11826.py` — independently checks the algebraic 3×9 key, strict decode parity on both forms, frequency/IC statistics, and Spanish scoring (`EXIT 0`).
- `python verify_cat11826.py` — validates SHA-256 parity, TSV/JSON/Markdown consistency, key bijectivity, and hygiene (`EXIT 0`).
