# Hunt 30A — `Cat #352` Sir Edward Hyde → "Good Mr. Mills" (1 Nov 1659, *Thurloe VII* pp. 775–776)

**Date:** `2026-12-21`  
**Target:** Unsolved Catalogue `#352` (`Cryptoole XX1659-1`, `BL Add MS 4166, ff. 92–93`, *Thurloe State Papers* Vol. VII, pp. 775–776)  
**Gate-1 Status:** **`OPEN_NO_SOLUTIONS`** (`0` open PRs, `0` solutions, `0` exact hits on `XX1659-1`, `hyde1659`, `R4886`, `honest Tom`)  
**Verdict:** **`TRAFFIC_CARD_ONLY`** — **NO `BREAK`** (all live 1645–1660 key tables ruled out; **133 tokens / 103 unique across only 39 entries** cannot be cracked ciphertext-only — **but joint archival + mathematical analysis delivers a major recipient correction, the `Thomas Stead` lead, 4 identified cover-names, and a `p < 0.0001` `pos1` clustering law**!)

---

## 1. Pixel-Verified Transcription Summary (`hyde1659_verified.json`)

- **Local BHO screenshots (SHA-256 verified, not copied or redistributed):**
  - `Skärmbild (1365).png` (`239,703 B`): `f57ab4b2306e6b08897dd9e920bc7a971698774d7f5a378a3f37a8f8a1bcec3b`
  - `Skärmbild (1366).png` (`167,313 B`): `490dd1ae021e570f68580b840a49568c2b6418cde6cca8801010bfec5443e925`
  - `Skärmbild (1367).png` (`197,837 B`): `6b5a89b8f451511c8f4fb5db8221c297d6d9deff3e32f8bef5f0049c9fb21622`
- **Inventory:** `2` intro cipher lines (`35` tokens) + **`39` cover-name directory entries** (`31` with `Mr.`, `8` bare, `98` tokens) = **`N = 133` total tokens**, **`S = 103` unique codes**, range **`5..966`**.
- **Bands:** `0..99`: `N = 23, U = 17` (`5, 8, 9, 10, 12, 14, 15, 16, 18, 19, 20, 23, 25, 36, 37, 47, 60` — single-letter bank); `100..499`: `N = 62, U = 50`; `500..999`: `N = 48, U = 36`.
- **Entry length breakdown:** `2`-code (`28` entries: `21` `Mr.`, `7` bare), `3`-code (`6` entries), `4`-code (`3` entries), `6`-code (`2` entries: `Mr. Perkins`, `Mr. Holt`).
- **Key repeats:** `101 (6×)`, `670 (6×)`, `25 (4×)`, `12 (3×)`, `772 (3×)`, `5 (2×)`, `772 25 (3×)`, `101 953 (2×)`. **`Mr. Frith`** appears **twice** with distinct code strings (`#37: 867 863 598`, `#38: 101 953 740`).

---

## 2. Archival Breakthroughs (*Nicholas Papers Vol. IV* & *Clarendon Calendar Vol. IV*)

1. **Recipient correction (`Mr. Milles` ≠ Hyde):** Contrary to *Cryptiana* and `catalogue.json`, *Nicholas Papers Vol. IV* (Preface pp. xiv–xv, pp. 88–179) proves `"Mr. Milles"` / `"Mr. Miles"` is **Sir Edward Nicholas's London Royalist correspondent** (recipient of `#352`), using the identical *"business in Chancery"* cover story (p. 88, 11 Apr 1659).
2. **Prime lead for `"your countryman"` / `"honest Tom. S."`:** **`Thomas Stead`** — *Nicholas IV* p. 154 calls him **`"my countrey-man Thomas Stead"`** immediately above `"Mr. Milles to me by Mr. Thomas"` (June 1659).
3. **Four identified cover-names:**
   - `Mr. Perkins` (`220 101 25 12 741 8`) = **Robert Phillips** (*alias Richard Perkins*, *Clarendon IV*, 20 Apr 1660)
   - `Mr. Cauton` (`175 336`) = **Rev. Thomas Cauton** (English minister at Rotterdam, mail drop)
   - `Mr. Bray` (`325 337`) = **Philip Honeywood** (*Clarendon IV*, `12` hits)
   - `Barton` (`384 641`) = **Miles Barton** (*Clarendon IV*, `3` deciphered letters to Hyde, Mar–Apr 1660)
4. **`670` honorific clue:** *Nicholas IV* p. 76 footnote explicitly notes `"'Mr.' is prefixed to this and several other numerical ciphers not representing proper names"` — matching `670` (`6×` total: `5×` opening `Mr. X` entries + `"as 670"` in Intro Line 2).

---

## 3. Mathematical Structure: Disjoint `pos1` Clustering Law (`0/10,000` MC)

Among the **`28` two-code entries** (`pos0`, `pos1`), `pos1` exhibits extreme clustering (10,000-trial MC):
- **Exact `pos1` collisions:** **`4`** (`332, 451, 467, 491`) — `p = 0.00090` vs `100..966`, **`p = 0.00350` vs narrowed `182..671`**.
- **Near-pairs (`|a - b| <= 2`):** **`13`** — **`0/10,000` (`p < 0.0001`)** vs `100..966`, **`p = 0.00040`** vs `182..671`.
- **Near-pairs (`|a - b| <= 5`):** **`20`** — **`0/10,000` (`p < 0.0001`)** vs `100..966`.
- **Five tight `pos1` bands capture `16/28` (`57.1%`) of all two-code entries:**
  - `332..337` (`5×`): `141 332 Flamton`, `194 332 Mr. Bring`, `224 333 Mr. Bright`, `175 336 Mr. Cauton`, `325 337 Mr. Bray`
  - `406..409` (`3×`): `237 406 Mr. Popple`, `207 407 Cotton`, `156 409 Bobley`
  - `450..451` (`3×`): `193 450 Mr. Brave`, `239 451 Mr. Clun`, `369 451 Mr. Payne`
  - `467` (`2×`): `394 467 Mr. Switon`, `544 467 Mr. Day`
  - `491..492` (`3×`): `264 491 Mr. Knots`, `280 491 Mr. Suson`, `526 492 Bosrey`
- **Ordering asymmetry:** `pos0 < pos1` in **`20/28`** entries (1-sided binomial **`p = 0.0178`**), and **`16/16` (`100.0%`)** of entries with `pos0` in `106..281` have `pos1 > pos0`.
- **Column-period check (`mod 40..79` on `U=86` high codes):** no sharp `61–63` column period detected (`mod 63 z = +0.92`, `mod 62 z = +0.36`; top `mod 53 z = +2.06` unremarkable after 40 trials).

---

## 4. Key Cross-Tests (All Exact Keys Ruled Out)

| Key Source | Coverage / Test | Result |
|---|---|---|
| `targets/hyde/barwick_key.py` (1659, `1..688`) | `31/133` (`23.3%`, `24` unique) **exceed `688`** (`691..966`); Intro L2 `QG = -4.9497` vs null `-5.0281` (`z = +0.36`); shifts `k = -350..+350` fail | **RULED OUT as exact key** *(intriguing band-preserving residual on 2-code entries: per-entry `z = +2.43`, all-133 `z = +2.14` — same Hyde 1659 family layout!)* |
| `targets/charlesi/key.py` (1648) | `24/103` unique tokens | **RULED OUT** |
| `targets/rupert/key118.tsv` (1645) | `17/103` unique tokens | **RULED OUT** |
| `targets/maynard1657/key.tsv` (1657) | `1/103` unique tokens | **RULED OUT** |
| *Nicholas IV* `NNN(gloss)` pairs | `344, 420, 463, 824, 828, 852, 866, 872, 884, 904` — `0` matches (`467` alone inconclusive) | **RULED OUT** |
| *Mordaunt 1945* `NNN(gloss)` pairs | `133, 213, 372, 500, 986` — `0` matches | **RULED OUT** |

*(Note: `targets/hyde/barwick_key.py` shifts and `pos1` band comparisons show `#352` follows the classic 1659 Hyde multi-column design — `~1..63` letters, `~100..500` syllables/words, `~500..999` proper names/places — simply drawn from a larger ~999-entry sheet.)*

---

## 5. Next Physical-Archive Leads
1. **`BL Egerton MS 2550, f. 24`** (cited in *Nicholas IV* p. 89 as the physical key for Nicholas's 1659 cipher correspondence).
2. **`BL Add MS 4166, ff. 92–93`** (original ms. of `#352` to check `Mr. Frith` `#37/#38` and `12 419 14 16 47` against Thurloe's 1742 print).
