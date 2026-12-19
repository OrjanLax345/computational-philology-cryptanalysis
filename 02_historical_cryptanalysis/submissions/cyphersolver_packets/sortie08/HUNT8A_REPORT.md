# Hunt 8A Dossier — Cat 4725 (Mordaunt, 15 April 1659)

**Status:** **`TRAFFIC_CARD_ONLY` (plaintext NOT solvable at `N=6` occurrences without a matching April 1659 key — ZERO forced plaintexts) + VERIFIED PRIMARY-SOURCE ERRATUM refuting Coate (1945) p. 7 fn. 1 (`120 = Massey` on `Thurloe VII. 856`)**  
**Desk:** Desk 2 (`desk2-crypt`, Hut 6 Cryptanalysis & Quantitative Verification)  
**Target:** Catalogue ID **`4725`** | **15 April 1659** | English | *Unknown correspondent (possibly Silius Titus) to John Mordaunt*  
**Shelfmark:** John Rylands Research Institute and Library, English MS 55 (Spencer 19140), Coate no. 13; HMC 10th Rep., App. VI (1887), p. 192  
**Proof Plate:** [`fig_4725_coate_erratum_plate.png`](plates/fig_4725_coate_erratum_plate.png) (`1800×1380`, SHA-256 printed by `verify_hunt8a.py`)

---

## 1. Executive Summary

1. **Plaintext verdict: UNSOLVED (`TRAFFIC_CARD_ONLY`).** `Cat 4725` preserves only **6 code occurrences (5 distinct values)**: `120, 120, 582, 147, 95, 365` (SHA-256 of `"120 120 582 147 95 365"` = `9be1e61f2a5ee67eba08fd8c9e10ec09954590e88a7325bca64d8561b8f6b2d4`, matching `catalogue.json`). No surviving April 1659 Mordaunt–Titus key was found across HMC (1887), Coate (1945), *Thurloe S.P.* VII (1742), *Nicholas Papers* IV (1920), *Calendar of the Clarendon State Papers* IV, or Tomokiyo's `charlesii.htm`. **Both** tested companion keys fail completely (`Hyde–Barwick` direct + shifts `-3..+3`, and `Massey–Hyde` March 1659/60).
2. **Major verified scholarship / catalogue erratum:** Direct inspection of the **1742 printed scans** of *Thurloe S.P.* VII (**pp. 855, 856, 865, 866**) **refutes Mary Coate's (1945, p. 7 fn. 1) cited proof** — repeated verbatim in `Cat 4725`'s `vetting` note — that *"Massey in a letter to Hyde of 16 March 1659–60 uses the number 120 for himself (Thurloe, S.P., vii. 856)."*
   - In the **Massey–Hyde (1660) cipher**, **Massey is `474`** (**9/9** occurrences across pp. 855–856 and 865–866, including his signature `779 253 474 732`).
   - **`120` is NOT Massey** — the strongest direct alignments show **`120` = `and`** (matching Tomokiyo's note that numbers `>50` run roughly alphabetically from `56 = assist` to `853 = zeal`!), e.g.:
     - `p. 855 l. 34`: `721 726 120 474` = *`"to Tytus and Massey"`*
     - `p. 865 l. 7`: `120 497` = *`"and others"`*
     - `p. 866 l. 22`: `120 141 559 314 63 718 307 721 352` = *`"and be of good advantage to the king's service"`*
     - `p. 865 l. 4`: `555 847 446 702 40 20 11 120` = *`"your lordship's hands"`* (`11[h]` + `120[and]`, preceded by `40[null] 20[s]`).
   - Coate evidently misread the slightly left-shifted 1742 interlinear gloss *"Massey and Tytus, and other"* above `831 377 120 726 137 497` on **p. 856 l. 11**. *(Note: one occurrence on `p. 855 l. 7` [`359 120 627` in *"The fanatique party and the rumpe resolve"*] may reflect a typesetting offset or secondary sense — flagged honestly; in none of the 8 occurrences does `120` stand for Massey.)*

---

## 2. Gate 1 Prior-Work & GitHub Audit

- **`dbourdeau/cyphersolver` GitHub search:** `GH["mordaunt"] = 0`. Closed PR **`#2697`** (Round 16) matched `"catalogue 4725"` only because `Catalogue 2740` references BnF shelfmark **`fr. 4725`** — completely unrelated. `Cat 4725` has **`0`** issues/PRs.
- **HMC 10th Rep., App. VI (1887), p. 192** (`hmc_p192.jpg`): prints the full letter unglossed:
  > *"1659, April 15.— ——to John Mordaunt. '1. I received yours of the sixteenth of the last month, but on Tuesday last. And tho' **120** tells mee you have writt others to mee, of later dates, as yet I have not received any of them. **120** (to whom I give this) is so fully instructed of all things in these parts, that it is not necessary to me to say any thing else to you but that I was sorry not to have been **582. 147.** when you and **95. 365.** were there. Which is all I shall say, but that you shall always find mee.--The Same.'"*
- **Coate (1945), pp. 6–7, no. 13** (`coate_p6.jpg`, `coate_p7.jpg`): confirms *"The key to the cipher in this letter has not been found"*, repeats the exact same 5 values (`120`, `582.147`, `95.365`), suggests Titus as writer, cites `Thurloe S.P. vii. 856` for `120 = Massey` (**refuted below**), and suggests `365` may be Sir William Waller (citing *Nicholas Papers* iv. 115 for the meeting context and comparing `356` in Clarendon MSS lx, fo. 91).
- **Full-volume search of HMC 1887 Mordaunt section** (`hmc_1887_djvu.txt`, offsets `770k–820k`): **`582`**, **`147`**, and **`365`** occur **only** in this single letter (`1×` each). No key sheet appears in the volume.
- **Targeted web & primary-edition checks:** Zero published decipherments of `582. 147.` or `95. 365.` located. *Nicholas Papers* IV, p. 115 confirms Titus and Massey were trying to arrange a meeting with Sir William Waller in April 1659, supporting Coate's *contextual* suspicion — while *Calendar of Clarendon S.P.* IV shows `356 [Sir W. Waller?]` (`2` bracketed glosses, Vol. 60 fo. 91) and **`0`** bracketed glosses for `365` (nor for `95`, `120`, `147`, `582`).

---

## 3. Companion-Key Tests (Strictly Out-of-Sample)

### A. Hyde–Barwick Cipher (`targets/hyde/barwick_key.py`, shifts `-3..+3`)

| Shift | `120` (bearer) | `582` (place 1) | `147` (place 2) | `95` (title/name 1) | `365` (name 2) | Fit? |
|---:|---|---|---|---|---|---|
| `-3` | `re` | `England` | `dr` | `he` | `quarrel` | No |
| `-2` | `ri` | `English` | `el` | `hi` | `quality` | No |
| `-1` | `sa` | `Essex` | `ex` | `I` | `right` | No |
| **`0` (direct)** | **`se`** | **`Fleet`** | **`er`** | **`ja`** | **`resist`** | **No** |
| `+1` | `si` | `France` | `fo` | `je` | `rite` | No |
| `+2` | `ta` | `French` | `fu` | `ka` | `such` | No |
| `+3` | `te` | `Glocester Duke` | `fr` | `ke` | `fame` | No |

### B. Massey–Hyde Cipher (March 1659/60, *Thurloe S.P.* VII, pp. 855–856 & 865–866)

Verified directly from the four 1742 printed page scans (`thur_n0862.jpg`, `thur_n0863.jpg`, `thur_n0872.jpg`, `thur_n0873.jpg`) and Tomokiyo's single-letter table `charlesii3.jpg` (`1–43`):

| `Cat 4725` Code | Role in `Cat 4725` | Value / Context in Massey–Hyde (1660) | Fit? |
|---:|---|---|---|
| `120` (2×) | Bearer / person | **NOT Massey** (`474` = Massey **9×**). Appears as **`and`** (`p.855 l.34`, `p.856 l.11`, `p.865 l.7`, `p.866 l.22`, and `h+and` in `p.865 l.4`; `p.855 l.7` flagged possible offset/second sense). | **No** |
| `582` | Place (part 1) | `1` hit: `p.866 l.35` inside *`"that fifty pound"`* (`582 267 789 876 593`) — not a meeting place. | **No** |
| `147` | Place (part 2) | **`0` hits** in Massey–Hyde pp. 855–856 and pp. 865–866. | **No** |
| `95` | Person (part 1) | `1` hit: `p.866 l.30` inside *`"satisfy him concerning the king, to cleare those"`* — not a title/person. | **No** |
| `365` | Person (part 2) | **`0` hits** in Massey–Hyde pp. 855–856 and pp. 865–866. | **No** |

*(Evidence for **`474 = Massey` (9/9 hits)**: `p.855 l.29` `460 474`; `p.855 l.34` `721 726 120 474` [`to Tytus and Massey`]; `p.856 l.8` `474 265...` [`Massey dares not`]; `p.856 l.13` `113 474 137 726` [`Massey and Titus`]; `p.856 sig.` `779 253 474 732`; `p.865 l.11` `474 492 713...` [`Massey should act`]; `p.866 l.16` `732 474` [`Massey cheked`]; `p.866 l.26` `884 474` [`meeting betweene Massey`]; `p.866 l.31` `839 474 773 217` [`which Massey doubts not`].)*

---

## 4. Primary Source Manifest (SHA-256)

| File | Bytes | SHA-256 | Source |
|---|---:|---|---|
| `hmc_p192.jpg` | `1,393,922` | `281eefecc00f1a8d947b9f3838f78ce0644d8a0393e87ef9f880f70b3a876da2` | `archive.org/download/manuscriptsofmar00grea_0/page/n201/mode/1up` |
| `coate_p6.jpg` | `1,907,775` | `32ee0b64a0a9eb27bd5e7cbf0ccc6934e10674907187fc7603230d4c882686d6` | `archive.org/download/in.ernet.dli.2015.227199/page/n27/mode/1up` |
| `coate_p7.jpg` | `1,815,373` | `b92b8833fd67ff31eed9e79ee4a8951577bc7a7521518644402fd9c5121d03b0` | `archive.org/download/in.ernet.dli.2015.227199/page/n28/mode/1up` |
| `barwick_key.py` | `7,480` | `07aec2c9bedb1cc65be2b7e2f5deab769f573c959a19d0c3a82e7ec5485146d2` | `dbourdeau/cyphersolver/main/targets/hyde/barwick_key.py` |
| `charlesii.htm` | `50,427` | `6d917054a5549836f54fb1d1c2a5fc907fa1a4ed55f97db214f4d4cfcec5f726` | `cryptiana.web.fc2.com/code/charlesii.htm` |
| `thurloe_pages/thur_n0862.jpg` | `554,485` | `9f1d45e4f126fc7e7d4b95e2efb021d51140633910101922ef96d1f63d7b9534` | `collectionofstat07thur/page/n862_w1200.jpg` (p. 855) |
| `thurloe_pages/thur_n0863.jpg` | `514,084` | `d213b2e303119d6e89e9c1d3c98cfc637b7ecbba967b98f2b9c3e79ac4370465` | `collectionofstat07thur/page/n863_w1200.jpg` (p. 856) |
| `thurloe_pages/thur_n0872.jpg` | `432,034` | `f311c840f02e4b0f988aa3f6fa314d64634a3e5b008f6557d3612452e0363d2b` | `collectionofstat07thur/page/n872_w1200.jpg` (p. 865) |
| `thurloe_pages/thur_n0873.jpg` | `534,380` | `350822df49211453875e18573a00f51345f8e572488f3a1c8c9146e38c4f5e84` | `collectionofstat07thur/page/n873_w1200.jpg` (p. 866) |

*(Note: exact byte counts and SHA-256s for all 14 archived files including the 4 Thurloe scans, `charlesii3.jpg`, and the 4 `djvu.txt` volumes are recorded in `source_hashes.json` and `extra_hashes.json` and verified by `verify_hunt8a.py`.)*

---

## 5. Recommendation

- **Keep `Cat 4725` open as unsolved (`TRAFFIC_CARD_ONLY`)** — do **not** claim a plaintext break at `N=6` occurrences.
- **Note the verified primary-source erratum** against Coate (1945) p. 7 fn. 1: `Thurloe S.P. vii. 856` does **not** prove `120 = Massey` (Massey is `474`; `120` is `and` in the Massey–Hyde 1660 cipher), and future searches should look specifically in the **Rylands English MS 55 / Clarendon / Nicholas** holdings for an April 1659 Mordaunt–Titus cipher sheet (distinct from both Hyde–Barwick and Massey–Hyde 1660).
