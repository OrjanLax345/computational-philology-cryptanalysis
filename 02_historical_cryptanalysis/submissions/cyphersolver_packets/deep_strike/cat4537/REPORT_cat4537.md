# Cat #4537 (FMSMB / Casa Comum `06748.140`, 25 May 1911) — Tier-2 Deep-Strike Structural Proof & Codebook Elimination

- **License:** MIT License (`LICENSE`) — Copyright (c) 2026 Google Gemini (via Google Antigravity)
- **Archive & Shelfmark:** Fundação Mário Soares e Maria Barroso / Casa Comum, *Arquivo Bernardino Machado*, Cota `06748.140` (`https://casacomum.org/visualizador?cota=06748.140`)
- **Date & Sender/Recipient:** 25 May 1911, Bernardino Machado (Ministro dos Negócios Estrangeiros) → `Légation Portugal Paris`
- **Verdict:** **`TRAFFIC_CARD_ONLY`** (archive-only; zero fabricated plaintext; awaits companion May 1911 MNE dispatches from Casa Comum or Lisbon *Arquivo Histórico Diplomático*)

---

## 1. Primary Sources & SHA-256

| File | Bytes | SHA-256 | Source |
| --- | ---: | --- | --- |
| `cat4537_06748_140_p1.jpg` | 216310 | `3ef184245d59e2a9c42e10a3499499e50a031dce5a8363d46cb53ba589a9749c` | https://casacomum.org/visualizador?cota=06748.140 |
| `cat4537_06748_140_p2.jpg` | 99084 | `ed5f964b8fe6e4c7eebc61db4c071c7f35a89ce8805fba1e04371d8bef0f7d0a` | https://casacomum.org/visualizador?cota=06748.140 |

---

## 2. New Tier-2 Cryptanalytic Findings (Reproduced in `replay_cat4537.py`)

Building on the verified 19-group (`95`-digit) transcription of `06748.140` and its period-3 `mod 6` law (`39/92` lag-3 `mod 6`, `55/92` lag-3 `mod 3`), Tier-2 deep-strike analysis establishes four new decisive constraints:

1. **Proof of non-wrapping `±6` homophony (NOT mod-10 additive wraparound):**
   - Across `phase 0` and `phase 1` (`62` lag-3 transitions), signed `±6` transitions occur **`16/62` times** versus only **`3/62`** signed `±4` transitions (`+4 ≡ -6 mod 10`), ruling out mod-10 wraparound arithmetic.
2. **Proof of 1-indexed `{1..6}` coordinate in `phase 1`:**
   - `phase 1` (`32` digits) completely avoids **`0` and `5` (`0/32`)** while containing **`8` occurrences of `6`** (`6` never toggles to `0`, whereas `1↔7`, `2↔8`, `3↔9` all toggle freely). Thus `phase 1` is a 1-indexed `{1..6}` coordinate with an optional `+6` homophonic shift on `{1, 2, 3}`.
3. **Extreme run clustering & alternating `3,3,3 | 6,6,6` tail in reduced `phase 1`:**
   - Mapping `phase 1` onto `{1..6}` yields `[6, 3,3,3,3, 2,2,2, 4, 1,1, 2, 1,1,1, 3, 2, 3,3,3, 6,6,6, 3,3,3, 6,6,6, 3,3, 6]` — only **`15` runs** (`MC 2/20,000`, `p = 0.000100`), terminating in a 15-triple alternating block `3,3,3 | 6,6,6 | 3,3,3 | 6,6,6 | 3,3 | 6` (`t = 17..31`).
4. **Formal elimination of known Portuguese 1890–1910 diplomatic codebooks:**
   - **1890 *Diccionario Cryptographico*:** `0/60` hits across all 3-position digit permutations for linear (`a*p + b`) and base-9 (`evora1913`) page rules, and sharp structural contrast with `Cat #4538` (which broke `42/42` via `957 - 3*dc_p` / `826 - 3*dc_p`).
   - **Monarchist MNE 5-digit codebooks (`lima1909`, `manuel1910`, `carlos1903`):** `0/19` group overlap across `255 + 359 + 12` unique upstream groups, and none of those codebooks exhibits lag-3 `mod 6` periodicity (`15.5%–17.5%` vs. `42.4%` here).

---

## 3. Blocked / Timed-Out Companion Archive URLs (Human Browser Handoff)

During this deep strike, `casacomum.org/id/*` timed out after `10–15 s`; automated queries were halted immediately to avoid hammering the archive. Manual browser inspection of the following URLs (plus Lisbon *Arquivo Histórico Diplomático*, *Legação de Portugal em Paris*, May 1911) is the cleanest path to locating a second 1911 MNE dispatch in this exact period-3 `±6` cipher:

- `https://casacomum.org/id/06748.115` .. `https://casacomum.org/id/06748.129`
- `https://casacomum.org/id/06748.151` .. `https://casacomum.org/id/06748.165`
- `https://casacomum.org/cc/pesqArquivo.php?pesquisa=Bernardino+Machado+cifra`

---

## 4. Reproducibility

```bash
python -B verify_cat4537.py
```
