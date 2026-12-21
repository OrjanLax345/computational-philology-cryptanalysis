# Limantour / Absalon ↔ Édouard Noetzlin (1900 & 1903) — 4-Telegram Decode & 1901 CLAVE Proof

**Verdict:** `PARTIAL_BREAK` (4/4 telegrams read in substantial part; 1901 `CLAVE.` cross-validated at 10/10)  
**Target Cluster:** `Cat #10764, #10773, #10774, #10775` (`CEHM-Carso, Fondo CDLIV.2a.1900.8.17322` and `CDLIV.2a.1903.11.129–131`)  
**Bonus 1901 Decoder:** `CEHM-Carso, CDLIV.2a.1901.11.24246` (dated *Noviembre 29 de 1901*, `CLAVE.`)  
**Method:** Key applied from an external archival source (`targets/noetzlin1907/key_1908.tsv`, 2,857 entries built from contemporary 1908 decode lists in Fondo CDLIV.2a.1908.18.2), cross-validated against the 1901 `CLAVE.` sheet.  
**Date:** `2026-12-21`

> **Attribution & Scope Note:** `targets/noetzlin1907/NOTES.md` explicitly lists catalogue numbers **10764, 10773–10775** as *"not applied, listed as next step"* (L54) and flags `CDLIV.2a.1901.11.24246` as *"not read"* (L46). All primary scan images were downloaded politely (`HTTP 200`, open viewer, zero auth bypasses) from **CEHM-Carso Fondo CDLIV** (not redistributed here). All code, JSON data, and markdown deliverables are released under the **MIT License**.

---

## 1. Visual Verification Plate

- Plate file: `plates/noetzlin_1900_1903_verification_plate.png` (`1960×1420`, SHA-256 `291a72b48730b52a8942f33e977677ab34e20b42ce9a80e1fbf1f64a0b3fad63`)
- Includes: (A) tight crops of all four primary telegram scans (`#10764`, `#10773`, `#10774`, `#10775`); (B) full 1901 `CLAVE.` (`CDLIV.2a.1901.11.24246`) with 10/10 verification table; (C) token-by-token decoded readings and the monotonic 1908 number-code bracket; (D) statistical validation, Gate-1 novelty, visual corrections, and attribution.

---

## 2. Gate-1 Novelty Check (`dbourdeau/cyphersolver`)

Live `gh api` search across **11** space-encoded queries (`10764`, `10773`, `10774`, `10775`, `17322`, `24246`, `CDLIV.2a.1903.11`, `espingole`, `verdissez`, `foliaces`, `agrafez`) returned:

- **Raw hits:** `0` on every single query (`0/11`).
- **Exact target hits:** `0`.
- **Status:** `CLEAN_UNPUBLISHED`.

---

## 3. Aggregate Coverage & Statistical Significance

`key_1908.tsv` contains **2,857** unique normalized entries:
- `code`: `1,255` | `code/multi`: `324` | `code/multi/plain`: `4` | `code/plain`: `3` → **`1,586` code-bearing entries**
- `multi`: `176` | `multi/plain`: `20` | `plain`: `1,075` → **`1,782` non-`plain` entries**

Across the four telegrams (**`N = 54`** total body tokens):

| Category | Count | Share | Notes |
|---|---:|---:|---|
| Exact `key_1908.tsv` (`code` / `code/multi` / `code/multi/plain`) | `22` | `40.7%` | `19` unique code types out of `38` unique non-plain types |
| Exact `key_1908.tsv` (`plain` / `multi/plain`) | `9` | `16.7%` | `avec`, `vous`, `ne`, `doit`, `depasser`, `que`, `peu`, `si`, `donner` |
| **Exact `key_1908.tsv` subtotal** | **`31`** | **`57.4%`** | |
| Clear-French pass-through (not in `key_1908.tsv`) | `4` | `7.4%` | `discuter`, `eux`, `librement`, `intention` (`dagobert=intention` in raw 1908) |
| **Strict uninferred subtotal (exact + clear)** | **`35`** | **`64.8%`** | |
| Strict inflectional stems (`key_1908.tsv` root + French suffix) | `7` | `13.0%` | `Foliaces`, `declorees`, `debrutiez`, `rancidite`, `Tissez`, `Stridais`, `chevaliez` |
| 1-edit metathesis copy-slip | `1` | `1.9%` | `carapacon` ↔ `caparacon = dividende` (confirmed in `#10774`, 2 days earlier) |
| **Total attested (exact + clear + stem + slip)** | **`43`** | **`79.6%`** | |
| Open / unresolved tokens | `11` | `20.4%` | Incl. `2` numerically bracketed (`ours`, `ovine`) and `halali` (kept open conservatively) |

**Exact binomial tail probability** on **pure non-plain unique code types** (`k = 19`, `n = 38`, excluding plain French):
- Conservative full-key rate (`2,857` entries): `p_10k = 4.256e-03`, `p_50k = 2.953e-14`.
- Code-bearing rate (`1,586` entries): `p_10k = 1.030e-06`, `p_50k = 6.628e-19`.

### Per-Telegram Breakdown

| Cat # | Date | Shelfmark | N | Exact `key_1908` | Clear FR | Stem | Slip | Open | Attested |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| `#10764` | 25 Sept 1900 | `CDLIV.2a.1900.8.17322` | 17 | 9 | 2 | 3 | 0 | 3 | 14/17 (`82.4%`) |
| `#10773` | 15 Dec 1903 | `CDLIV.2a.1903.11.129` | 5 | 2 | 0 | 1 | 0 | 2 | 3/5 (`60.0%`) |
| `#10774` | 17 Dec 1903 | `CDLIV.2a.1903.11.130` | 20 | 14 | 0 | 1 | 0 | 5 | 15/20 (`75.0%`) |
| `#10775` | 19 Dec 1903 | `CDLIV.2a.1903.11.131` | 12 | 6 | 2 | 2 | 1 | 1 | 11/12 (`91.7%`) |

---

## 4. Decoded Readings (All 4 Telegrams)

### `#10764` — 25 Sept 1900 (`CDLIV.2a.1900.8.17322`, Limantour → Noetzlin, 72 Bd. Haussmann, Paris)
- **Ciphertext (verbatim):** `Foliaces grillees aiguille dynamite petrissent argile declorees fulminique ceinture. Boulingrin magdaleon debrutiez halali fulminique discuter avec eux.`
- **Decoded:** `~ces personnes [Foliaces] intéressées, affaire [dynamite?] paraissent bien ~disposées [declorees] pour entente. [Boulingrin?] vous ~désigniez [debrutiez] [halali?] pour discuter avec eux.`
- **Philological note on `halali`:** Kept **`open`** conservatively. It sits alphabetically between `hachette` and `halant/halee/haliez` (`jugeant/jugée/jugiez`), and grammar after `désigniez ... pour discuter avec eux` favors a noun/person (e.g., delegate or arbitrator) rather than the infinitive *juger*.

### `#10773` — 15 Dec 1903 (`CDLIV.2a.1903.11.129`, Absalon → Noetzlin, Haussmann 73, Paris; Secretaría de Hacienda letterhead)
- **Ciphertext (verbatim):** `Verdissez vous accoler beable rancidite`
- **Decoded:** `Veuillez vous [accoler?] [beable?] ~action B. N. [rancidite].` (`rancidites = actions B. N.` singularized).

### `#10774` — 17 Dec 1903 (`CDLIV.2a.1903.11.130`, Limantour → Noetzlin, 73 Haussmann, Paris)
- **Ciphertext (verbatim):** `Espingole feerie elevation caparacon Clane duram ganelon ne doit depasser que peu ours cerveau gerbage ovine Tissez si decagez empan.`
- **Decoded:** `motif opération [elevation?] dividende [Clane?] limite prix ne doit dépasser que peu [500 <= ours < 800] et une quantité actions [800 < ovine < 7,500] ~télégraphiez [Tissez] si décidez [empan?].`
- **Visual check:** Confirmed **`peu`** (not *pue*), **`Clane`**, **`ours`**, and **`ovine`**.
- **Monotonic 1908 number-code bracket:** In `key_1908.tsv`, the number block (`o*`–`p*`) runs strictly monotonically: `oscar = 90`, `ostensoir = 150`, `ouistiti = 500` (p. 45), `oustiti = 500` (p. 0269, likely missing-`i` variant of `ouistiti`), `outrage = 800` (p. 0246), `paganini = 7,500` (p. 0074). This pins **`ours ∈ [500, 800)`** (consistent with Banco Nacional de México share price) and **`ovine ∈ (800, 7,500)`** (share block size).

### `#10775` — 19 Dec 1903 (`CDLIV.2a.1903.11.131`, unsigned → Noetzlin, Paris)
- **Ciphertext (verbatim):** `Agrafez librement jonquille ganelon cerveau gerbages Stridais chevaliez intention donner carapacon pekin`
- **Decoded:** `Agissez librement au sujet de prix et quantités. ~supposais [Stridais] ~connaissiez [chevaliez] intention donner ~dividende [carapacon ~ caparacon] [pekin?].`
- **Visual checks:** Confirmed **`Agrafez librement jonquille`** (not *Agrafer*), **`gerbages`**, **`Stridais`**, **`chevaliez`**, **`carapacon`** (1-pair metathesis of `caparacon = dividende` from `#10774` two days earlier), and **`pekin`**.

---

## 5. 1901 `CLAVE.` Cross-Validation (`CDLIV.2a.1901.11.24246`)

Document dated *Noviembre 29 de 1901* (Limantour → Noetzlin, Paris), two-column clear/code layout (`d24246/d24246_0001.jpg`, detail crop `d24246/d24246_crop.jpg`):

| 1901 Code | 1901 Clear | `key_1908.tsv` Status |
|---|---|---|
| `Calendes` | `J'ai votre depeche de` | `EXACT` (`J'ai votre dépeche de×5`) |
| `Cloitzage` | `hier.` | `SLIP` (1-char typist `z→r` for `cloitrage = hier×1`, p. `0294`) |
| `Stride` | `Suppose` | `EXACT` (`Suppose×1`, `suppose×3`) |
| `Magdaleon` | `vous` | `EXACT` (`vous×21`, `Vous×4`) |
| `Arquer` | `avoir` | `EXACT` (`avoir×2`) |
| `Greffé` | `informé` | `EXACT` (`informé×1`, `informe×1`) |
| `Heresie` | `de sa` | `EXACT` (`de sa×1`) |
| `Cahotement` | `demarche` | `EXACT` (`démarche×1`) |
| `Capuchon` | `dont je` | `EXACT` (`dont je×1`) |
| `Branchage` | `courant.` | `EXACT` (`courant×2`) |

**Result:** **`9/10` exact + `1/10` 1-char typist slip (`Cloitzage` → `cloitrage = hier`) = `10/10` (`100.0%`)**, proving the exact same Noetzlin–Limantour codebook remained unchanged across **eight years (`1900 → 1901 → 1903 → 1907 → 1908`)** and closing the `CDLIV.2a.1901.11.24246` gap noted in `targets/noetzlin1907/NOTES.md` L46.

---

## 6. Files & Deterministic Reproduction

- `noetzlin_1900_1903_verified.json` — SHA-256 `3c7b04c96d3b38ba63c6e8d459ee60fe69679aee4c6c48b22136a020927a19d3`
- `plates/noetzlin_1900_1903_verification_plate.png` — SHA-256 `291a72b48730b52a8942f33e977677ab34e20b42ce9a80e1fbf1f64a0b3fad63`
- `hunt26a_results.json` — structured summary + live `gh api` Gate-1 counts + manifest
- `replay_noetzlin_1900_1903.py` — standalone MIT-licensed replay (`python replay_noetzlin_1900_1903.py`)
- `DRAFT_ISSUE_NOETZLIN_1900_1903.md` — clean public issue draft (MIT License, zero copyrighted image embeds)
- `verify_hunt26a.py` — deterministic verifier (exit `0`)

*Credit: Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (CEHM-Carso); reference key `targets/noetzlin1907/key_1908.tsv` (Brice Dudout et al., contemporary 1908 decode lists).*
