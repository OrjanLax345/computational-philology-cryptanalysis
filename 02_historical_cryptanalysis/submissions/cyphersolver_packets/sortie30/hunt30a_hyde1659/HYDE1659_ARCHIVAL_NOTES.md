# Sortie 30 / Track 30A — Archival Leads: `Cat #352` (Hyde → "Good Mr. Milles", 1 Nov 1659)

**Date:** 2026-12-21  
**Target:** `Cat #352` (`Cryptoole XX1659-1`, `BL Add MS 4166 ff. 92–93`, `DECODE R4886`, *Thurloe State Papers* Vol. VII pp. 775–776)  
**Gate 1 (live space-encoded `gh api`):** **`0` PRs, `0` solutions, `0` exact hits** (`XX1659-1`, `hyde1659`, `R4886`, `honest Tom` = `0` raw; `352 hyde` → closed `#352` McClellan; `milles/mills 1659` → closed PR `#1659`).

## 1. Major Identity Correction: Who Is "Good Mr. Milles"?

- **Prior claim (*Cryptiana* & `catalogue.json` `#352`):** wrote `"'Mr Mills' = Hyde"`.
- **Archival correction (*Nicholas Papers Vol. IV*, Camden Society 1920, Preface pp. xiv–xv, pp. 88–179, Index):**
  - **"Mr. Milles" / "Mr. Miles" / "W. Miles"** is **Sir Edward Nicholas's London Royalist correspondent** (recipient of `#352`, *not* Hyde!), author of **17 surviving 1659 letters** under aliases `A. Giles`, `W. Greene`, `T. Hill`, `W. Hughes`, `W. Moore`, `W. Tirrell`, `T. Young`, `J. Younge`, `W. Younge/Younger`.
  - He uses the **exact same `"business/suite in Chancery"` cover metaphor** as `#352`:
    - *Nicholas IV* p. 88 (11 Apr 1659, `f. 348`): *"Your suite in chancery is in a slow, tho, I hope, in a sure motion."*
    - *Nicholas IV* p. 154 (June 1659, `R. 280`): *"W. M. I sent you ye 2 last post letters for Mr. Macklin [Hyde] and for Mr. Edmundson [the King] his master. ... Endorsed by Nicholas: Mr. Milles to me by Mr. Thomas."*
  - **Corroborated identities:** `Mr. Edmundson` = **Charles II** (*Clarendon IV* `3×` + *Nicholas IV* p. 154), `Mr. Macklin` = **Sir Edward Hyde** (*Nicholas IV* p. 154), `Mr. Minden` (`866` / `Tristram Thomas`) = **Maj.-Gen. Edward Massey** (*Nicholas IV* Preface p. xiv).

## 2. Prime Lead for "honest Tom. S." & "your countryman"

- **`Thomas Stead` (strongest archival hit!):** On *Nicholas IV* p. 154 — **immediately above** the *"Mr. Milles to me by Mr. Thomas"* endorsement — Mr. Milles explicitly refers to **`"my countrey-man Thomas Stead"`** (and earlier `"My countrey man Thomas"`!). Compare `#352`: *"I have gotten your countryman to put it into his cypher, which he hath with honest Tom. S."*
- **Secondary candidates:** `Thomas Slingsby` (`2` hits in *Clarendon IV*; `Henry Slingsby`, alias `Mr. Samborne`, has `31` cipher mentions), `Thomas Stradling`, `Thomas Seymour`, `Thomas Steward of Stuntney` (*Thurloe VII*). (`Thomas Scot` is ruled out as regicide/republican.)

## 3. Cover-Name Identifications from *Clarendon IV* & *Nicholas IV*

| `#352` cover name | Identification | Source | Confidence |
| --- | --- | --- | --- |
| `Mr. Perkins` | **Robert Phillips** (*alias Richard Perkins*) | *Clarendon IV* (20 Apr 1660) | High (1660 date) |
| `Mr. Cauton` | **Rev. Thomas Cauton** (English minister at Rotterdam, Royalist mail drop) | *Clarendon IV* & *Nicholas IV* p. 70 | High |
| `Mr. Bray` | **Philip Honeywood** (*"left a power with Mr. Bray [Honeywood]"*) | *Clarendon IV* (12 hits) | High |
| `Mr. Barton` | **Miles Barton** (writes to *"Mrs. Sarah Fairfax [Hyde]"* at Brussels, deciphered cipher) | *Clarendon IV* (Mar–Apr 1660) | Moderate-High |
| `Mr. Harle` | Possibly **Harley** at Flushing | *Clarendon IV* p. 304 (Aug 1659) | Low-Moderate |
| `Mr. Sharpe, Mr. Fuller, Mr. Holt, Mr. Cotton, Frith` | Multiple name collisions (*Sharpe* = Scots minister; *Holt* of Hurst) | *Clarendon IV*, *Nicholas IV*, Coate 1945 | Low |

## 4. Direct Structural Clues for Cryptanalysis

1. **`670` = `"Mr."`?:** *Nicholas IV* p. 76 footnote explicitly records: **`"'Mr.' is prefixed to this and several other numerical ciphers not representing proper names."`** Directly motivates testing **`670`** (6× total, 5× at the head of `"Mr. X"` entries) as `"Mr."` or an honorific prefix!
2. **Sibling key refs:** *Nicholas IV* p. 89 cites **`BL Egerton MS 2550, f. 24`** (1659 Nicholas–Jennings/Titus cipher key; physical MS). Already ruled out in Sortie 25: `targets/hyde/barwick_key.py` (`max 688` vs `#352 max 966`, `670=Portsmouth`, `601=Mazarine Cardinal`), and `0` sibling bigram hits across *Thurloe* 1–7, *Clarendon* 1/4, *Nicholas* 1–4, *Stuart* 1–3, *HMC*.
3. **Chancery date sync:** *Clarendon IV* (4 Nov 1659, Jo. Collins [Cooper] to Gregory Coles [Hyde]) notes *"The Court of Chancery was abolished last night"* — 3 days after `#352`!
4. **Cached source texts (`_ia/`):** `nicholas_vol4.txt` (`746,033 B`, SHA-256 `c10b33725ff4...`), `mordaunt_coate1945.txt` (`752,454 B`, SHA-256 `1edc735388cd...`).
