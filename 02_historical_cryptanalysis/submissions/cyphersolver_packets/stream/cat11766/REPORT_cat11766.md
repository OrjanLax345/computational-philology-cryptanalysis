# Traffic & Cryptologic Assessment Card: Sidónio Pais Telegram No. 30 (`PT/MPR/ASP/CX025/087`, Catalogue #11766)

**Verdict:** `TRAFFIC_CARD_ONLY` (cipher family identified; distinct codebook edition / last-digit-transformed variant proven; zero plaintext claimed)  
**License:** MIT License (see `LICENSE`)  
**AI Attribution:** Google Gemini (via Google Antigravity)

---

## 1. Document Metadata & Date Note

- **Repository:** Museu da Presidência da República (*Arquivo Sidónio Pais*), `PT/MPR/ASP/CX025/087` (`id=133027`, representation `32138`, file `204165`).
- **Source URLs:**
  - Viewer: `https://www.arquivo.museu.presidencia.pt/viewer?id=133027&recordType=Description`
  - Details: `https://www.arquivo.museu.presidencia.pt/details?id=133027`
- **Handwritten header:** `Reg. 9. Março. 1915. / Nº. 30, / Pr. S.`
- **Date discrepancy noted:** Both the handwritten ink and the museum catalogue metadata (`Datas de produção`) read **`1915-03-09`**. The secondary catalogue title reads *"9 March (1916?)"* (presumably reflecting neighboring folder records `CX025/082–088` dated February–March 1916). This card preserves both facts without silent normalization.
- **Address line:** `Consul Portugal` *(typed)* `em Hamburgo e Consul de Portugal em` *(handwritten)* `Bremen` *(typed)*
- **Signature line:** `Ministre Portugal` *(typed)*
- **SHA-256 checksums of inspected local downloads (raw scans excluded from this packet):**
  - Primary target scan `mpr_apsp_cx025_doc087_001_storage_diss.jpg` (490,275 bytes, 2048×3150 px, from `mpr_apsp_cx025_doc087_001.tif`): `93564460f14dae4041f70e5f8eb44bcbfa38f35150e264bb75e7515de891b978`
  - Sibling control scan `ref_133026_berna.jpg` (488,175 bytes, `PT/MPR/ASP/CX025/086` Berna): `d436731aeac6423fbb2444ea1c41541ee1ff8cb87598812d86704f73ccc88e9a`

---

## 2. Full Raw Ink Transcription (47 Numeric Groups)

Visually transcribed from the full scan and zoomed line-by-line crops (2× and 4×). Every digit in `cat11766_groups.tsv` matches verbatim:

```text
Line 1 (9):  49042 - 36260 - 39848 - 26594 - 58215 - 77558 - 46951 - 30182 - 91518 -
Line 2 (9):  85358 - 47374 - 78558 - 88320 - 19495 - 93001 - 49388 - 58984 - 25647 -
Line 3 (9):  90381 - 21282 - 93434 - 35315 - 06 - 97588 - 46668 - 91518 - 11458 -
Line 4 (10): 77558 - 06 - 94458 - 38710 - 42382 - 10 - 32547 - 79004 - 62480 - 22247-
Line 5 (9):  98027 - 14854 - 06 - 24612 - 36612 - 79230 - 33094 - 98558 - 33057 -
Line 6 (1):  29730 - Ministre Portugal
```

**Counts:** `47` total numeric groups = **`43` five-digit groups** (`41` unique; `77558` ×2, `91518` ×2) + **`4` two-digit control/punctuation groups** (`06` ×3, `10` ×1).

**Overstrike / glyph log (inspected at 4×):**
- Group `#5` (Line 1, col 5): `58215` — overstrike on first digit (`5` typed over `3` or `8`).
- Group `#15` (Line 2, col 6): `93001` — overstrike on first digit (`9` typed over `8` or `6`).
- Group `#42` (Line 5, col 5): `36612` — 5th-digit typewriter overstrike (`2`/`8`: flat `2` base + closed right lower loop of `8`; alt reading `36618`), verified on unclipped 4× crop (`zoom_41_42_unclipped.png`). Under alt `36618`, `pos 4` still has **5 crisp `2`s**, identical missing set **`{3, 6, 9}`**, and identical **`32/43` even count**, while `PPP=612` would not repeat (and `pos 4 = 8` rises from `13` to `14`).
- Groups `#1` (`49042`) and `#32` (`42382`) were additionally zoomed at 4× and confirmed crisp.

---

## 3. Core Cryptologic Finding: Distinct from the Berlin–Legations MNE Codebook

Prior work in `dbourdeau/cyphersolver` issue `#3320` recovered `816` verified codes (`808` five-digit + `8` two-digit punctuation codes) of the 1914–1916 Portuguese First Republic MNE `RR PPP` codebook used by Sidónio Pais in Berlin (`PT/MPR/ASP`). We independently confirmed that sibling cable **`PT/MPR/ASP/CX025/086` (Berna, `id=133026`, addressed to *Ministre Portugal*)** uses that exact unenciphered codebook (**`15/37 = 40.5%`** exact verbatim hits, opening with `45888` *"Rogo a V. Ex.ª o favor de"* → `65435` *"comunicar ao Governo"* → `09627` *"No."* → `29` → `34244` *"Governo alemão"*).

By contrast, **`cat11766` (`CX025/087`, addressed to *Consul Portugal*) is definitively NOT enciphered with that plain 1914–1916 diplomatic codebook:**

| Last digit (`pos 4`) | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` | Total | Missing |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`cat11766` (`133027`, Consuls)** | 6 | 3 | **6** | **0** | 7 | 3 | **0** | 5 | **13** | **0** | 43 | **`{3, 6, 9}`** (`p = 2.18×10^-7`, χ² = `34.44`) |
| **Sibling `133026` (Berna, Legation)** | 1 | 6 | **0** | 8 | 3 | 4 | **0** | 9 | 2 | 1 | 34 | **`{2, 6}`** |
| **MNE `#3320` (`808` 5-digit codes)** | 56 | 127 | **0** | 119 | 92 | 142 | **0** | 121 | 90 | 61 | 808 | **`{2, 6}`** (`p = 4.97×10^-79`, χ² = `287.50`) |

Key structural observations:
1. **Six groups in `cat11766` end in `2`** (`49042`, `30182`, `21282`, `42382`, `24612`, `36612`) — a digit completely absent across all `808` MNE diplomatic codes and all `34` five-digit groups in sibling `133026` (Berna).
2. **`cat11766` exhibits zero occurrences of `{3, 6, 9}`** in `pos 4`, strong even-digit bias (`32/43 = 74.4%`), `pos 4 = 8` dominance (`13/43 = 30.2%`), and a sharp `last2 = 58` cluster (`7/43 = 16.3%`: `77558`×2, `85358`, `78558`, `11458`, `94458`, `98558`).
3. **Shared `RR PPP` page-row architecture:** Multiple groups share identical 3-digit `PPP` suffixes (`558` ×4: `77558`×2, `78558`, `98558`; `458` ×2: `11458`, `94458`; `518` ×2: `91518`×2; and `612` ×2: `24612`, `36612` under the primary reading of overstruck `#42` — not repeating under alt `36618`), and the shared 2-digit punctuation code `06` (`.`, ×3) confirms MNE lineage — alongside unattested `10` (×1).
4. **Direct collisions rejected:** Only `3/43` groups match `#3320` literally (`77558`×2, `29730`×1; random expected `0.35`). Critically, `77558` (`"atravez"`) occurs directly before `06` (`.`) at `#28`, which is syntactically impossible in Portuguese (*"através."*). All three matches are therefore treated as false collisions rather than plaintext.
5. **Exploratory alignment note:** Shifting `pos 4` by `+3 (mod 10)` maps all `43/43` groups into `{0, 1, 3, 4, 5, 7, 8, 9}` (with `{3,6,9} → {6,9,2}`), keeping open the hypothesis of a superenciphered last-digit transformation; however, exhaustive shift sweeps recovered no coherent Portuguese plaintext.

---

## 4. Verification & Reproducibility

### Reproduced in `replay_cat11766.py` (stdlib-only)
- Exact 47-group transcription parity with `cat11766_groups.tsv` and `cat11766_verified.json`.
- `pos 4` digit histogram, missing set `{3, 6, 9}`, `p = 2.18×10^-7`, χ² = `34.44`, `32/43` even, `7/43` ending in `58`.
- Exact repeats (`77558`×2, `91518`×2) and shared `PPP` suffixes (`558`×4, `458`×2, `518`×2, `612`×2).
- Sibling `133026` (Berna) `pos 4` missing set `{2, 6}` and `+3 mod 10` mapping check (`43/43` into `{0,1,3,4,5,7,8,9}`).

### Additional Exploratory Sweeps (external `#3320` 808-code table; not bundled)
- Direct check against `#3320` (`808` 5-digit codes): `3/43` hits (`77558`×2, `29730`), rejected semantically; sibling `133026` (Berna) verified at `15/37 = 40.5%`.
- All `100,000` full additive shifts `(g + s) mod 100000`: max `6/43` hits (`s = 03197`, incoherent).
- All `100,000` non-carrying digit-wise shifts `(g_i + s_i) mod 10`: max `7/43` hits (`(6,1,0,4,7)`, incoherent — e.g., `Dröste` at `#4`).
- All `1,000` `PPP` additive shifts `mod 1000`: `0` shifts with `≥4` exact 5-digit hits.
- All `120` (`5!`) digit-position permutations, reversals, `9`/`10`-complements, and `RR↔PPP` swap: max `3/43` hits.

### Concrete Next Step
Because `CX025/087` is addressed to the Portuguese *Consuls* in Hamburg and Bremen rather than a Legation, recovery requires harvesting glossed **consular** cipher telegrams in `PT/MPR/ASP` or `AHD-MNE` sharing the `{0,1,2,4,5,7,8}` last-digit signature.
