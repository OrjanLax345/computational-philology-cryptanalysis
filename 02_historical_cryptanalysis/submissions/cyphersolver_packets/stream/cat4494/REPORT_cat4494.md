# Cat #4494 — Valencia to Moscow Radio Telegram 15 (29 January 1937)

- **License:** MIT License (`LICENSE`) — Copyright (c) 2026 Google Gemini (via Google Antigravity)
- **Verdict:** `TRAFFIC_CARD_ONLY` (archive mirror only; `nominate: false`)
- **Shelfmark:** Archivo General Militar de Ávila, intercept sheet numbered `30` (`Página 1`, `Fecha 29.1.37`, `Hora 16`), middle dispatch, header `15`, reproduced as `gce001.jpg` by Museo Camazón (`ugr.es`).
- **Paired Sibling on Same Sheet:** **Cat #4495** (`155 moscou 26 29 19.48 etat / toumanov bilbao`), bottom dispatch on `gce001.jpg`.

## Primary Sources & SHA-256

| File | Bytes | SHA-256 | URL |
| --- | ---: | --- | --- |
| `gce001.jpg` | 131055 | `2b2a8c0118a5567855fc66bd3d780a1224c1e1ce501c3a5713465ac1a279e732` | https://www.ugr.es/~aquiran/cripto/museo/gce/gce001.jpg |
| `gce01.htm` | 7468 | `8b60bb3d49ae593a78c20da4bfe1511d063f5e81a4d13eb7ecffdc9603702213` | https://www.ugr.es/~aquiran/cripto/museo/gce01.htm |

## Verbatim Transcription

### Target — Cat #4494 (`15 valencia 38 29 12.30 etat cde / komavnesch moscou`)

- Plain prefix: `NEMED` (likely Russian *немедл[енно]*, "immediately")
- Overstruck typist group omitted from cipher stream: row 3 pos 10 between `URTTI` and `OPTZP`
- 34 cipher groups (`170` letters, strictly `{A,E,I,O,P,R,T,U,W,Z}`):
  `PIITI OZWUO URAEA PTOET RIUWT UOPEI ITOAI WZZOU ATRET IOPEW IEOIE TOIRA IWUIW EZUUZ ROOUA EOTIT WTWOT ZAPIA OEOWI UITRI PIREZ ARPAA ETEZP WWIZR AAZTP ITZPT UAOPR OUWTZ PPEIA URTTI OPTZP OURPE EEWET UIPZU`
- Numeric suffix: `07329` (ends in `29`, matching 29 Jan 1937)
- Word count check: `2` address words (`komavnesch moscou`) + `36` groups = `38` (matches header `38`).

### Sibling — Cat #4495 (`155 moscou 26 29 19.48 etat / toumanov bilbao`)

- 23 cipher groups (`115` letters, strictly `{A,E,I,O,P,R,T,U,W,Z}`):
  `TOOPR PZZTZ IOOPZ TWRRR RWPPW WUPEP IEUWZ POZUW ZERRA RWEIT PUAIT ZIAOE RUAPU APZWW UWERP POOPR UZEWW IROWU EROEU PZTZU TTTZE ZOPAR IIUUR`
- Numeric suffix: `00229` (ends in `29`, matching 29 Jan 1937)
- Word count check: `2` address words (`toumanov bilbao`) + `24` groups = `26` (matches header `26`).
- Low-resolution scan caveats (591×521 JPEG): `URAEA` (`#4494` pos 3, faint top bar on `E`), `IEUWZ` (`#4495` pos 7, horizontal smudge), `PUAIT` (pos 11, clipped `T`), `ZIAOE` (pos 12, faint `O`), `RUAPU` (pos 13, faint `R` vs `E`), `ZOPAR` (pos 22, clipped `R` vs `E`). Full per-group notes live in `cat4494_groups.tsv`.

## Statistical Diagnostics & Look-Elsewhere Correction

| Stream | Groups | Chars | IC (unif=0.1000) | Entropy (max 3.322) | Unigram χ² (df=9) | Pos χ² (df=45) | Repeated 5-grps |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `#4494` (msg 15) | 34 | 170 | 0.0993 | 3.289 | 7.88 | 37.65 | 0 |
| `#4495` (msg 155) | 23 | 115 | 0.0993 | 3.268 | 8.22 | 45.43 | 0 |
| Combined | 57 | 285 | 0.0981 | 3.312 | 3.74 | 35.18 | 0 |

Monte Carlo look-elsewhere-corrected tests (`3000` trials, seed `20261225`):

- `#4494` max autocorrelation across lags `1..30`: lag `26`, rate `0.1667`, **LEE `p = 0.1510`** (non-significant).
- Combined max autocorrelation across lags `1..30`: lag `26`, rate `0.1429`, **LEE `p = 0.3373`** (non-significant).
- Cross-message depth (`#4494` vs `#4495`, `41` shifts `-20..+20`): best shift `+3`, `17/112` = `0.1518`, **LEE `p = 0.8260`** (no depth).
- Combined offset-0 digraph χ² (`df=99`): `121.38`, **MC `p = 0.0707`**; offset-1 digraph χ²: `79.13`, **MC `p = 0.9453`**.
- Columnar/period widths `2..17` on `#4494`: best mean column IC is `0.1047` at period `13` (flat near `0.100`).

## Assessment & Companion Sweep

`gce01.htm` companion pages `gce002.jpg`–`gce008.jpg` contain unrelated Spanish Civil War intercepts/keys (*Manises*, *Sardinero*, *Victoria*, *Somo*, *Violeta*, *Unión*, *Regidor*, *Clave I*). The top dispatch on `gce001.jpg` (`140 barcelona 10 29 14.30 etat / zamini praha`) is plaintext Czech.

Both `#4494` (`komavnesch` = Soviet Foreign Trade Commissariat, *Komvneshtorg*) and `#4495` (to Soviet representative *Toumanov* in Bilbao) are strictly encoded in the 10-letter alphabet `{A,E,I,O,P,R,T,U,W,Z}` with day-ending numeric indicators (`07329`, `00229`), zero repeated groups, flat unigram/positional/digraph statistics, and zero mutual depth. This matches a **Soviet 5-digit trade/diplomatic codebook superenciphered with a one-time additive pad (`gamma`)** and mapped from digits `0–9` to a 10-letter telegraph alphabet. Without a key sheet or messages in depth, it is recorded cleanly as `TRAFFIC_CARD_ONLY` (`nominate: false`).

## Reproducibility

```bash
python -B verify_cat4494.py
```
