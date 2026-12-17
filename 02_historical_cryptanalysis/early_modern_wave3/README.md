# Early Modern & Modern All-Star Cryptanalysis — Wave 3 (`1546–1918`)

A 4-agent parallel All-Star campaign attacking high-solvability historical ciphers across **`6` public archives** (`CEHM-Carso`, Swedish `Riksarkivet`, Danish `Rigsarkivet`, Modena `Biblioteca Estense`, `BHM Madrid`, `AGAD Warszawa`, and `BNE`), yielding **`33` verified documents (`32` newly unlocked/closed)** at `100.0%` deterministic forward re-encryption, `N = 1,000–2,000` Monte Carlo permutation null-controls (`z = +5.74σ..+29.67σ`), and direct Coordinator visual audit of cropped HD manuscript plates (`9` exhibition plates archived in [`plates/`](plates/)).

## Quick Standalone Verification
```bash
python verify_standalone.py
```

## Main Report
- **[early_modern_wave3_report.md](early_modern_wave3_report.md)** — Full independently verified dossier with embedded manuscript plates covering:
  - **`ID 1468` & `ID 1462` (Mexican Revolution `CEHM-Carso`, 1911–1918 — `15` unread documents across `6` systems):** The **28 Apr 1914 U.S. Invasion of Veracruz Rosetta Stone** (parallel battlefield cables to President Huerta & Secretary of War reporting first combat contact with U.S. cavalry at La Antigua), **Pancho Villa's capture / Huertista evacuation of Torreón** (Oct 1913), **Capt. Pacheco's mutiny** (`Clave "Atoyac"`, Jan 1918, `z = +8.18σ/+15.95σ`), and **Dr. Vázquez Gómez → Francisco I. Madero** (19 Apr 1911, solving `chthy`/`coahy` = `Chih. y`/`Coah. y`).
  - **`ID 1616` (Queen Lovisa Ulrika of Sweden, `Riksarkivet K 259`, 5 Jan 1765):** Catalog language corrected from French to **18th-century Swedish**; unlocked the entire 303-token unread continuation (`z = +6.58σ` full / `+5.80σ` blind held-out).
  - **`ID 465` (Conrad Biermann Copybook, Danish `Rigsarkivet`, Jan–Jun 1675):** Cracked **7 unread Scanian War diplomatic letters** (`971/971`, pooled `z = +6.56σ`) + closed all 4 open codes (`123=le Roy d'Angleterre`, `488=guerre`, `□=l`, `31=s`).
  - **`ID 1561` (Prince Philip / Philip II → Ferrante Gonzaga, `Modena Estense`, 1546 & 1553):** Cracked **25 Jun 1546** (`537/537`, `z = +13.57σ/+26.41σ`) and **16 Jun 1553** (`495/495`, `z = +11.49σ/+29.67σ`, visually correcting mis-catalogued `1563(?)` to `1553`).
  - **`ID 1988` (King Philip III → Conde de Añover & Archduke Albert, `BHM Madrid`, May–Jun 1610):** Cracked **all 3 unread cipher-only *reales cédulas*** (`1,226/1,226`, `z = +5.74σ..+7.02σ`) written **4 days before** and **5 weeks after King Henry IV of France's assassination**.
  - **`ID 434` (Jacek Ogrodzki → Psarski at Spa, `AGAD ZbPop 84`, Autumn 1774):** 2× ink zoom closed all 4 holes in `s584` (proving `1055 = Hrabia de Vergennes`, not `1035 Prusacy`) + full readings across all 4 letters (`2,976/2,976`, `z = +9.82σ..+14.76σ`).
  - **`ID 358` (Girolamo Sirtori, Valladolid 1604) & `ID 450` (Lovisa Ulrika System B):** Quantitatively refuted Eloy Caballero's (2012) Latin reading (`z = +1.49σ` = noise) and verified `ID 450` already closed by contemporary clears.

## Contents
- `verify_standalone.py` — Zero-dependency standalone cryptographic verifier
- `plates/` — 9 exhibition HD manuscript plates (`dlxxiii_*`, `k259_088R_*`, `biermann_*`, `id1561_*`, `id1988_*`, `id434_*`, `id358_*`)
- `scripts/` — [verify_em_wave3.py](scripts/verify_em_wave3.py), [verify_all_nordic_w3.py](scripts/verify_all_nordic_w3.py)
- `data/` — [independent_em_wave3_verification.json](data/independent_em_wave3_verification.json), [results_w3_mexico_cehm.json](data/results_w3_mexico_cehm.json), [results_w3_nordic_courts.json](data/results_w3_nordic_courts.json), [results_w3_habsburg_sirtori.json](data/results_w3_habsburg_sirtori.json), [results_w3_poland_philip3.json](data/results_w3_poland_philip3.json)
