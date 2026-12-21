# Sortie 31 / Track 31B — NARA RG 242 `T1022` German Imperial Navy *Verkehrsbuch (VB)*

**Verdict:** `TRAFFIC_CARD_ONLY` (archival, transcription, and statistical superencipherment analysis complete; **no codebook match claimed**)
**Physical Blocker:** No online public-domain copy of the 1908 German Imperial Navy *Verkehrsbuch* (`TNA ADM 137/4374`) or its supplement (`TNA ADM 137/4314`) is available locally or in `HTTP 200` public archives (Archive.org and `dbourdeau/cyphersolver` contain `0` *VB* codebook tables).

---

## 1. Gate 1 — Live Target Status (`OPEN_NO_SOLUTIONS`)

All three NARA RG 242 `T1022` targets are open (`0` hits in `live_targets_dirs.json` and `0` hits in `SOLVED_CATALOGUE.md` for `3149`, `3152`, `3153`, `eisenkreuz`, `00444`, `00916`, `00287`, `54795`, `55844`). Unrelated solved `T1022` entries in `SOLVED_CATALOGUE.md` are `#3145`, `#3146`, and `#3147`.

| Cat # | Date | Sender / Recipient | Archival Ref | Active Groups | Unique | Status |
|---|---|---|---|---:|---:|---|
| `#3149` | 1915-09-13 | *Chef des Admiralstabes der Marine* (Berlin) to GHQ / *Hochseestreitkraefte* / *Ostseestreitkraefte* (*Eisenkreuz*) | NARA RG 242, `T1022`, roll `1109`, frame `0444` (`NAID 336860325`) | `27` (+ `1` struck) | `25` | Open (`TRAFFIC_CARD_ONLY`) |
| `#3152` | 1916-06-28 | *Buelow* (GHQ) to *Admiralstab der Marine* (Berlin) | NARA RG 242, `T1022`, roll `1109`, frame `0916` | `6` | `4` | Open (`TRAFFIC_CARD_ONLY`) |
| `#3153` | 1918-08-12 (+ 1918-08-16 repeat) | *Aus dem Felde* (`K.Z. 54795` / `K.Z. 55844`) to *Admiral Berlin* / Constantinople | NARA RG 242, `T1022`, roll `0708`, frames `0287` & `0289` | `32` | `32` | Open (`TRAFFIC_CARD_ONLY`) |

---

## 2. Pixel-Verified Transcriptions & Corrections

### Cat `#3149` (`T1022-1109-00444`, *Ganz geheim*, 13 Sept 1915)
- **Count correction:** Exact active count is **`27`** (`5 + 7 + 5 + 3 + 7`), **`25`** unique, plus **`1`** struck group (`09541` on L4). Prior intake count of `26` missed one group.
- **Pixel ambiguity resolved:** `01332` and `01336` clearly display a flat-topped **`3`** (matching `53320`, `53326`, `38791`, `90341`, `40345`, `06838`), **not** `5`.
- **Marginal note:** `14.3.16 - ohne Rufnummer - an C. / Boy-Ed 15/3`, signed `I. A. [v.] Buelow`.

```text
L1 (5): Eisenkreuz. 78260 38791 - 59720 ist 07714 53320
L2 (7): 07713 01332 90341 01336 28205 die 09056 28173 .
L3 (5): Sie wird auf dem 53326 09541 02095 des 09084 28406
L4 (3): [struck: 09541] 29528 . Sodann werden mit diesem 09541 02095 die
L5 (7): 40345 79654 28450 09552 76857 06507 06838.
```

### Cat `#3152` (`T1022-1109-00916`, 28 June 1916)
- **Indicator:** Margin bears **`Wex`** (clipped slightly at the left edge fold, `ex` crystal clear) — the exact *Wechselschluessel* marker ordered by `T1022-1109-00442` nine months earlier.
- **Groups (`6` active, `4` unique):** `97223 71797 87036 53537 87036 53537`.
- **Marginal note:** Handwritten endorsement notes verbal resolution with *Chef d. Mar. Kab.* by *Exc. v. Holtzendorff*; signed `Buelow`.

```text
Wex Chef des Marinekabinetts bittet um Auskunft, wie im Falle der
97223 des 71797 87036 - 53537 Zensur gehandhabt worden ist Punkt
Sie hat die Zensur passiert laut Mitteilung von 87036 - 53537 . Buelow.
```

### Cat `#3153` (`T1022-0708-00287` + repeat `00289`, 12 & 16 Aug 1918)
- **Combined `32/32` unclipped groups** across two microfilm witnesses (`0287` clips `23663`, `24436`, `31213`, `12944`; `0289` clips `67423`).

```text
L1 (9):  88763 23467 28791 96869 51324 28529 23663 43580 81732
L2 (10): 71521 47810 24436 82211 13123 68769 32512 19466 86583 51613
L3 (8):  45180 80331 21122 23678 83023 67423 92532 31213
L4 (5):  12944 99213 94429 88277 41030
```

---

## 3. Adjacent NARA `T1022` Frame Audit (Archival Findings)

Nine adjacent microfilm frames were inspected directly to test for plaintexts, keys, or circulars:

1. **`T1022-1109-00442` (`Berlin, den 22. September 1915`, `C 3668/15`, *Ganz geheim*, penciled `26.9.`, signed *In Vertretung*):**
   - **Official *Wechselschluessel* circular** citing `C 3081 Ch. vom 25.XI.1914` and `C.2007 Ch. vom 12.VI.1915`.
   - Orders that the *Wechselschluessel* be used **only** for partially enciphered (*"teilweise chiffrierte"*) telegrams and only with the **20 listed commands** (including all three recipients of `#3149`).
   - Introduces **`Kennwort »Wex«`** at the beginning of the text — dated **9 days after** `#3149`, and **present on `#3152`** (`T1022-1109-00916`).
2. **`T1022-1109-00443` (*Ganz geheim! Abschrift!*, pencil `18/19`, `gez. Grancy, Mirbach`):**
   - **WARNING — NOT the decrypt of `00444`.** This is a separate clear sheet containing Telegram `No. 6` (Athens, 14 Aug 1915, arr. 15 Aug) and `No. 58` (Athens, 16 Sep 1915, arr. 17 Sep, citing *"Telegramm 6 vom 8. August"*) concerning Queen Sophia of Greece providing naval-attache intelligence (*"aus sicherer Quelle"*).
   - The date *"Berlin, den 13. September 1915"* and the `Eisenkreuz` cipher lines visible across `00443` are **bleed-through** from `00444` directly behind it on the thin onion-skin paper (`00443` itself also bleeds through onto `00442`!).
3. **`T1022-1109-00445`–`00447`:** Enclosed *Schiffsneubauten* list (1 July 1915, `Eingeg. 26/7 15`, `M. V. Bl. 1914 Seite 205`) — ship construction/launch/completion data, **not** a cipher key.
4. **`T1022-1109-00915` & `00917`:** Administrative transmittal notes dated 28 June 1916 — no decrypt of `#3152`.
5. **`T1022-0708-00285`, `00286`, `00288`:** Clear inquiry/garble/page-2 continuation sheets — no decrypt of `#3153`'s *VB* codegroups.

---

## 4. Statistical Proof of Superencipherment Regime (`#3149` vs `#3153`)

### Out-of-Range Proof That `#3149` Is Superenciphered (Not Raw 1908 *VB*)
Per `ww1_code_vb.html`, raw 1908 *Verkehrsbuch* (`TNA ADM 137/4374`) codegroups span **`10,000–72,000`**. On `#3149`:
- **`13/27` (`48.1%`; `11/25` unique) fall below `10,000`** (`01332`–`09552`).
- **`4/27` (`14.8%`; `4/25` unique) exceed `72,000`** (`76857`, `78260`, `79654`, `90341`).
- Total outside `10,000–72,000`: **`17/27` (`63.0%`; `15/25` unique = `60.0%`)**.

### Proximity Clustering & Digit Chi-Square (`10,000`-trial MC vs Uniform `0..99999`, `seed=3149`)

| Metric | `#3149` (`U = 25`, 13 Sep 1915) | `#3153` (`U = 32`, 12 Aug 1918) |
|---|---:|---:|
| `gap <= 10` | **`3`** (`p = 0.00000`) | `0` (`p = 1.00000`) |
| `gap <= 100` | **`7`** (`p = 0.00000`) | `1` (`p = 0.63260`) |
| `gap <= 1000` | **`12`** (`p = 0.00050`) | `9` (`p = 0.49330`) |
| `p2_col` (same `d[0]d[1]`) | **`10`** (`p = 0.00000`) | `5` (`p = 0.47940`) |
| `p4_col` (same `d[0..3]`) | **`3`** (`p = 0.00000`) | `0` (`p = 1.00000`) |
| `d[0]` `chi2` (`df = 9`) | **`41.80`** (`0:11, 2:5, 5:3, 7:3, 3:1, 4:1, 9:1`) | `15.50` |
| `d[1]` `chi2` (`df = 9`) | **`19.40`** | `13.00` |
| `d[2]` `chi2` (`df = 9`) | `11.40` | `6.75` |
| `d[3]` `chi2` (`df = 9`) | `6.60` | `23.00` |
| `d[4]` `chi2` (`df = 9`) | `5.00` | `17.38` |

**Interpretation:**
- `#3149` (`13 Sep 1915`) displays extreme same-block (`07713/07714`, `01332/01336`, `53320/53326`) and same-hundred (`09xxx` ×4 unique, `28xxx` ×4 unique) codebook locality (`p < 0.0001`).
- **`d[3]`-permutation test (`100,000`-trial MC, `seed=3149`):** Holding `(d[0], d[1], d[2], d[4])` fixed per unique `#3149` group and applying a random 10-digit bijection to `d[3]`, the observed **`4`** non-same-`p4` pairs with `|a - b| <= 50` (`09541/09552 d=11`, `09056/09084 d=28`, `28173/28205 d=32`, `28406/28450 d=44`) yield **`5,697/100,000` (`p = 0.05697`)** (and for `|a - b| <= 100`: `50,224/100,000`, `p = 0.50224`).
- **Honest verdict:** Suggestive (`p = 0.057`), **not** decisive! `#3149`'s locality is consistent with **either** a Lasry (HistoCrypt 2018) Table 1 3-slider (which preserves `d[0]`, `d[4]`, and `p4_col`) **or** a page-preserving / constant additive *Wechselschlüssel*. By contrast, `#3153` (`12 Aug 1918`) is indistinguishable from uniform random — consistent with late-war additive/shuffled *VB* superencipherment.
- Sample Table 1 inverse decodes (`SLIDER = [7,0,9,2,6,3,5,8,1,4]`) for reference keys `469`, `718`, `000` are stored in `nara_vb_verified.json` but cannot be scored without `ADM 137/4374`.

---

## 5. Archival Next Steps & Mirror Policy

- **Next archival step (requires offline/reading-room access):** Obtain `TNA ADM 137/4374` (*Verkehrsbuch 1908*), its supplement `TNA ADM 137/4314`, and locate the *Wechselschlüssel* directives **`C 3081 Ch.`** (25 Nov 1914) and **`C.2007 Ch.`** (12 Jun 1915) on NARA `T1022` rolls.
- **Mirror whitelist (text/code only):** `HUNT31B_REPORT.md`, `nara_vb_verified.json`, `analyze_nara_vb.py`, `build_hunt31b_deliverables.py`, `verify_hunt31b.py`.
- **Excluded from mirror:** `_local_t1022/`, `../hunt31b_global_recon/_ia/`, and all `.tif`, `.png`, `.pdf` binary assets (`24` local SHA-256 hashes recorded inside `nara_vb_verified.json`).
