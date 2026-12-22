# Cat #11831 Traffic Card & `CLAVE RELACIONES` System Report

- **Verdict:** `TRAFFIC_CARD_ONLY` (target telegram `p.21` / `SPA-1027` remains **unsolved** with `0` decoded plaintext words)
- **Catalog ID:** `11831`
- **Upstream action:** `archive_mirror_only`
- **License:** MIT (`LICENSE`)
- **Primary Source:** UNM Digital Repository, FAPECFT, Archivo Fernando Torreblanca, item `7084`, `unm_fapecft_7084.pdf` (`66` pages, `13,385,763` bytes, SHA-256 `6a8c511165e97d61962549dcb48e6fd3bda5d8a445333c6157d48c2becdbc754`)

## 1. Target Telegram Summary (`p.21`, Stamped `11732`, `MINUTA`)

- **Date / Ref:** `ENERO 29 1927` — `SPA-1027`
- **Route:** President Plutarco Elías Calles → Arturo M. Elías, Consul General, New York (`CONSULMEX`)
- **Cipher label / indicator:** `CLAVE RELACIONES` — `TOKAXI TOKAXI`
- **Ciphertext:** `25` five-letter groups (`121` cipher letters + `XXXX` trailing padding), verified on a 300 DPI crop:
  ```
  MTPWT PHAMT MLSJK YEFLG KCHRW VFHZW PSSJT LGEKD
  DFUAA PGFWE GLSRF GFTHO TFIHJ XENHJ VENQX RLWML PZAIL YJAZY
  WFRYR NEQRW YEJWS DEJKX HCDWL YQHJR PXXXX
  ```
- **Statistical Signature (reproduced by `replay_11831.py`):**
  - Raw IC (`p=1`): `0.0420`
  - **`p=5` IC: `0.0655`** (`[0.0667, 0.1087, 0.0435, 0.0652, 0.0435]`), **Monte Carlo `p = 0.00000`** (`0/2,000` random uniform 121-char trials reached `0.0655`; random max `0.0637`).
  - `p=10` IC: `0.0597`; `p=15` IC: `0.0651`.
  - Kasiski bigram repeats: **`8/16` at `dist % 5 == 0`** (expected `3.2`): `SJ@20, LS@40, HJ@5, EN@5, RW@75, YE@85, EJ@5, LY@30`.
  - Column 2 (`THLECFSGFGLFFEELZJFEEECQ`) hits `CRT` shift **`k = 2`** (`(dr,dc)=(0,2)`, matching `p.36 c2` and `p.37 c2`!) with Spanish **`chi² = 24.7`** (`17/24` vowels, `LBOAUEHCECOEEAAOIFEAAAUS`, Monte Carlo `p = 0.00200`).
- **Why `TRAFFIC_CARD_ONLY`:** Despite strong statistical proof that `p.21` is a period-5 `CLAVE RELACIONES` cipher, columns 1, 3, 4, and 5 fail every tested `Z/26` CRT, affine, Beaufort, Quagmire I–III, transposition, and key-variant attack. Zero plaintext words of `p.21` are claimed.

## 2. Major Sibling Discovery: `CLAVE RELACIONES` `Z/2 × Z/13 ≅ Z/26` CRT System

Sweeping all 66 pages of `unm_fapecft_7084.pdf` located **four paired `CLAVE RELACIONES` cipher/clear telegrams** from the immediately following days (31 Jan – 2 Feb 1927), providing **`330` exact PT↔CT pairs** (see `transcription_11831.txt`):

| Sibling Pair | Indicator | Date | Route | Shift `ks` (`CRT[k]`) | `(dr, dc)` | Exact CRT Fit | Exceptions | `p=5` IC |
|---|---|---|---|---|---|---|---|---|
| `p.34 ↔ p.35` | `LIROKE` | 1927-01-31 | Elías → Calles | `[21, 24, 14, 22, 12]` (`VXUYM`) | `(1,8),(0,11),(0,1),(0,9),(0,12)` | **`80 / 81` (98.8%)** | `1` (`pos=54 N→P`) | `0.0671` |
| `p.36 ↔ p.42` | `RALITO` | 1927-02-01 | Elías → Calles | `[25, 2, 23, 22, 16]` (`LEOYC`) | `(1,12),(0,2),(1,10),(0,9),(0,3)` | **`82 / 89` (92.1%)** | `7` (all in `c4`: `E→R, O→H, L→Q`) | `0.0665` |
| `p.37 ↔ p.38` | `RELOXI` | 1927-02-01 | Calles → Elías | `[14, 2, 16, 4, 23]` (`UECFO`) | `(0,1),(0,2),(0,3),(0,4),(1,10)` | **`69 / 70` (98.6%)** | `1` (`pos=11 A→H`) | `0.0681` |
| `p.43 ↔ p.44` | `ARLETO` | 1927-02-02 | Elías → Calles | `[1, 3, 15, 23, 17]` (`TBKOD`) | `(1,1),(1,3),(1,2),(1,10),(1,4)` | **`71 / 90` (78.9%)** | `19` (12 `F↔D,P↔S`; 6 `c4 E↔U,O↔I`; 1 `pos=16 F→L`) | `0.0588` |

**Total across all 4 sibling witnesses:** **`302 / 330` (`91.5%`) exact match** to a single 2×13 table (`clave_relaciones_table.tsv`):

- **`ROW0` (`r=0`):** `A U E C F G J P W Y R X M`
- **`ROW1` (`r=1`):** `Z T K B D H N S V Q O I L`
- **CRT `Z/26` ring (`k = 0..25`, `r = k mod 2`, `c = k mod 13`):** `ATEBFHJSWQRIMZUKCDGNPVYOXL`
- **Padding / group notes:** On `p.34 ↔ p.35`, the 6th letter `O` of the final group `VDIMDO` is **not** a typo — it validly encrypts `p.35` pos=`80` (`E`, `CRT[2]`) at `col=0` (`mode_k=21`) to `CRT[23] = O` (exact `81/81` alignment). On `p.36 ↔ p.42`, the 90th CT letter `U` (`CRT[14]`) at `col=4` (`mode_k=16`) decrypts to `CRT[24] = X`, a standard trailing `X` pad filling the 18th five-letter group (`82/89` natural plaintext pairs).

Note that `p.43` (`ARLETO`) was actually decrypted *blind* prior to locating its clear copy on `p.44`, matching `DIJE SENOR FRUEAUFF HOSPEDARASE HOTEL ST FRANCIS Y COMUNICARASE GENERAL OBREGON CONDUCTO CONSUL GENERAL` verbatim modulo the structured `F↔D / P↔S` and `c4 E↔U / O↔I` swaps.

### Classification of the 28 Sibling Exceptions (`clave_relaciones_anomalies.tsv`)
- **`row_swap_FDPS` (`12`):** All in `p.43` (`c1,c2,c3,c5`): `F,D,P,S` consistently flip `Δdr = 1, Δdc = 0` (`±13 mod 26`). At `pos=33, 53` (`S→F`), both plaintext and ciphertext swap, cancelling back to `dr = 1`.
- **`col4_shift_EOL` (`7`):** All in `p.36 c4` (`mode_k = 22`): `E→R (3×, Δdc=-1)`, `O→H (3×, Δdc=-1)`, `L→Q (1×, Δdc=+1)`. By contrast, `p.34 c4` (also `mode_k = 22`!) maps `E→X` and `O→N` with `Δ = 0`.
- **`col4_swap_EUOI` (`6`):** All in `p.43 c4` (`mode_k = 23`): `E→I (2×, Δdc=-1)`, `I→P (1×, Δdc=-1)`, `O→W (2×, Δdc=+1)`, `U→L (1×, Δdc=+1)`.
- **`isolated_slip_or_unexplained` (`3`):** `p.34 pos=54 (N→P)`, `p.37 pos=11 (A→H)`, `p.43 pos=16 (F→L)`.

These structured differences show that `CLAVE RELACIONES` was **not** a single static shift of `CRT_ALPHA` across all messages: either individual 2×13 strips/wheels or column-4 vowel assignments changed per message or date. That directly explains why `p.21` (`29 Jan 1927`) resists a pure `CRT_ALPHA` solve from `121` characters alone even while exhibiting strong `p=5` IC and a `c2` `k=2` match.

## 3. Negative-Result Audit on Target `p.21` (`TOKAXI`)

All attacks used Spanish quadgrams trained on *Don Quixote* (benchmark: clear `p.34 = -4.649/q`, clear `p.36 = -4.389/q`, raw CRT `p.43 = -5.636/q`):

- Exhaustive top-`10^5` `CRT` `sub` beam: `-6.856/q` (rejected)
- Exhaustive top-`10^5` `CRT` `beau` beam: `-7.085/q` (rejected)
- `CRT` + `p.43` swap variants (`FDPS`, `EUOI`, `BOTH`, `c4-mix`): `-6.905/q` to `-7.213/q` (rejected)
- All `12` odd affine multipliers `a` (`CRT` and `A–Z`): `-6.932/q` / `-6.951/q` (rejected)
- All `32` mixed `sub`/`beau` column masks on `CRT`: `-6.777/q` (rejected)
- All `13` relative `ROW1` rotations: `-6.919/q` (rejected)
- All `120` width-5 column permutations on `CRT`: `-6.694/q` (rejected)
- Boustrophedon, full reverse, row reverse, adjacent-group swap, `alt_13`, progressive group/letter keys: `-6.921/q` to `-7.325/q` (rejected)
- Quagmire I / II (`A–Z ↔ CRT`, `sub`/`beau`): `-7.047/q` to `-7.280/q` (rejected)
- Period-10 `CRT` beam: `-6.576/q` (overfitted; `p=10` IC `0.0597` < `p=5` IC `0.0655`)
- Exhaustive top-`10^5` `A–Z` Vig/Beau: `-7.149/q` / `-7.264/q` (rejected)
- 1-letter drop/insert IC scan (`pos 5..115`, shifts `1..4`): max `0.0682` vs unshifted `0.0655`
- English unigram/chi² (`CRT` and `A–Z`), 72-word diplomatic Spanish crib-drag, and indicator keywords (`TOKAXI`, `RELACIONES`, `CALLES`, `ELIAS`, etc.): `0` hits

## 4. Prior Art & Next Step

- **Prior art:** Upstream vetting notes record `0` matching issues/PRs/DECODE hits and note that `TOKAXI` was previously tested under plain Vig/Beau/Var with no hit.
- **Historical context:** Based on `p.35` (`"Tu atento cifrado antier. Frueauff sale manana martes..."`), `p.21` (29 Jan 1927) is likely the antecedent message regarding lawyer Charles A. Frueauff's trip to San Francisco to meet General Obregón.
- **Blocker:** `p.21` requires either its matching clear copy (absent from `unm_fapecft_7084.pdf`), the 1927 Mexican *Clave Relaciones* manual, or a larger multi-message sample explaining the per-message `F↔D / P↔S` and column-4 `E/O/I/U/L` permutations.
