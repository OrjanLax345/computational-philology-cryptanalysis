# Sortie 23 / Track 23B — Pre-1850 Archival Cipher Recon (`HUNT23B_RECON.md`)

**Desk:** `desk1-yservice` (Desk 1 — Y-Service & Recon)  
**Date:** 2026-12-21  
**Mission (`#340`):** Discover 1–2 genuinely unsolved, `0`-upstream-hit, pre-1850 archival ciphers with **actual raw cipher numbers/symbols** (not prose summaries or already-deciphered editions) and high break probability (Type A blind-breakable OR Type B archival key-linkable).

---

## 1. #1 Primary Nominee — **Type B (Archival Key-Linkable), READY FOR DESK 3**

### **`nicholas_ormonde_1651_p209`** — Sir Edward Nicholas → Marquess of Ormonde (Antwerp, 12/22 Sept 1651)

- **Primary Source:** *Historical Manuscripts Commission (HMC), Calendar of the Manuscripts of the Marquess of Ormonde, K.P., Preserved at Kilkenny Castle*, **New Series, Vol. I** (London: HMSO, 1902), **pp. 208–209**.
- **Open-Access Digitization (HTTP 200):**
  - Internet Archive item: `calendarofmanusc0001vari`
  - Page scans downloaded & verified:
    - p. 208 (letter header & opening): `https://archive.org/download/calendarofmanusc0001vari/page/n225.jpg` → `ormonde1_n225_p208.jpg` (`724,929` B, SHA-256 `65d798d01b6d0059883ff6d80d3374ce4de09ea73d1e42d1a28870204df04fa0`)
    - p. 209 (cipher passage & pseudonym signature): `https://archive.org/download/calendarofmanusc0001vari/page/n226.jpg` → `ormonde1_n226_p209.jpg` (`672,892` B, SHA-256 `c5077b1eb5c3514b9664fdbc835ea80bbdb97a6c4f50578cf6c6c0eef3472120`)
- **Sender / Recipient / Context:** Sir Edward Nicholas (signed under pseudonym *"Edward ap John ap Edward"*, footnoted `"One of Nicholas's pseudonyms"`) to James Butler, Marquess of Ormonde; dated **1651, Sept. [12-]22, Antwerp** (just 9 days after the Battle of Worcester, 3 Sept 1651 O.S. — Nicholas writes from exile via Sir R. Browne / Mr. John Samborne in Paris).
- **Verified Raw Ciphertext File:** `nicholas_ormonde_1651_p209.txt` (`1,554` B, SHA-256 `a52ba9d25b61da27d4f22e58658d751667e1645b3444c8015160a86ee0584f84`).

#### Visually Verified Excerpt (7 OCR Errors Corrected!)
High-resolution visual inspection of `ormonde1_n226_p209.jpg` corrected **7 digit errors** present in the Archive.org `_djvu.txt` OCR (`18→13` [×2], `68→63`, `38→33`, `827→327`, `8→3`, `82→32`):

> "I hear that at the `251` the `2, 7, 151` course `329, 364` some `164` that `277, 69, 318, 10, 36, 13, 33, 261` had to transport `480, 489, 324,` out of `349, 326, 31, 2` into `186` which they say is crossed by a meeting of some `364, 470, 284, 9, 393, 1, 63, 7, 21, 60, 12, 261, 69, 27, 36, 8, 33, 13, 49, 1, 15, 30.` I know not what either of the `164, 9, 522,` but if there be or were any, methinks the `1, 7, 36, 8, 5, 10, 18, 471` have been carried `523, 327, 3, 32, 4, 8, 12, 21, 1.`"

#### Statistical Profile (Verified Ground Truth)
| Metric | Value |
|---|---|
| Total cipher tokens (`N`) | **65** (across **12** embedded grammatical slots) |
| Unique symbols (`S`) | **45** |
| Ratio (`N/S`) | **1.44** |
| Index of Coincidence (`IC`) | **0.0125** |
| Token range | `1 .. 523` |
| Low tokens (`<= 75`, likely letter/null tier) | **41 tokens** (`24` unique) |
| High tokens (`>= 76`, likely nomenclator/word/syllable tier) | **24 tokens** (`21` unique) |
| Repeated tokens | `1` (×4), `7` (×3), `36` (×3), `8` (×3), `2` (×2), `364` (×2), `164` (×2), `69` (×2), `10` (×2), `13` (×2), `33` (×2), `261` (×2), `9` (×2), `21` (×2), `12` (×2) |
| Repeated bigrams | `(36, 8)` (×2) — also reversed pair `(13, 33)` / `(33, 13)` and shared `261` flank |

#### Gate-1 Verification (100% Clean!)
1. **Offline upstream `targets/` tree (`1,601` directories in `_upstream_targets.json`):**
   - `nicholas`, `antwerp`, `clarendon`, `samborne`, `apjohn`, `digby`, `wigton`: **0 hits**.
   - `ormond`: `['ormond1678', 'ormonde']` — **both verified unrelated**:
     - `targets/ormonde/NOTES.md` solves **Ormonde–Maltravers (1634–1635)** (`calmarqormonde01greauoft`, pp. 28–29).
     - `targets/ormond1678/NOTES.md` solves **Ormond → Arran (24 Jan 1677/8)** (`N=20`, HMC n.s. V pp. 454 ff.).
   - `hyde`: `['hyde', 'hyde1657', 'hyde1818']` (none cover Nicholas→Ormonde 1651 p. 209).
2. **Live `gh api` issue/PR search on upstream cipher repository (space-encoded `q`, exact raw vs exact-match counts):**
   - `ormonde`: **5 raw** (`#595` 1634–35 Maltravers, `#526`/`#2364` 1678 Arran, `#1215` Dudout notes referencing `Egerton MS 2550 f. 31` for Nicholas↔Ormonde, `#728` recount) → **0 exact**
   - `nicholas 1651`: **1 raw** (`#1651` Cardinal Albornoz 1648 — matched issue number) → **0 exact**
   - `bramhall`: **0 raw → 0 exact**
   - `hmc ormonde`: **3 raw** (`#595`, `#526`, `#2364` — all 1634–35 or 1678) → **0 exact**
   - `antwerp 1651`: **1 raw** (`#1651` Albornoz) → **0 exact**
   - `"Edward ap John"`: **0 raw → 0 exact**
   - `"nicholas" "ormonde"`: **1 raw** (`#1215` Dudout notes) → **0 exact**
   - `"calendarofmanusc0001vari"`: **0 raw → 0 exact**
   - `nicholas ormond 1651`: **1 raw** (`#1651` Albornoz) → **0 exact**
   *(Correction vs rev-1: earlier `-f q=...` used `+` separators which `gh api` percent-encoded as `%2B`, hiding unrelated raw hits; re-run with spaces verified all 9 queries above with **0 exact matches** for `nicholas_ormonde_1651_p209`.)*
3. **`cryptiana.web.fc2.com`:** Checked `unsolved.htm`, `charlesii.htm`, and `charlesii2.htm`: **0 hits** for `"Edward ap John"`, `"277, 69"`, `"p. 209"`, or Sept 1651 Nicholas→Ormonde.
4. **Web search (`search_web`):** **0** modern solutions or discussions for `"Edward ap John ap Edward"` or `"277, 69, 318"` / `"364, 470, 284"`.

#### Type-B Archival Key-Linkage Attack Path (for Desk 3)
1. Notice the **two-tier Royalist nomenclator signature**: `1..69` (homophonic/simple letter substitution + nulls, heavily clustered at `1..36`) + `151..523` (codebook words/syllables/proper names). Note `364` appears before *both* `some 164` and `470, 284, ...` (`"some [364]..."`), and `164` appears as `"some 164 that..."` AND `"either of the 164, 9, 522"` (plural/noun — e.g., *design/treaty/party/attempt*!).
2. **Contemporary key sources to test against `p. 209`:**
   - `calendarofmanusc0001vari` (`HMC Ormonde` n.s. Vol. I) printed **key at p. 293** (note: `1–3=k, 4–6=l...` — quick negative check recommended since p. 293 maxes differently, but verify word range `151..523`).
   - *The Nicholas Papers* (Camden Society, Vols. I–III, cached in `_ia_txt`) & *Clarendon State Papers* Vol. IV (`_ia_txt`, note `Samborne` appears 59×!).
   - Bodleian **Carte MSS** & BL **Egerton MSS** (Sir Edward Nicholas's 1650–1652 continental exile ciphers, incl. Nicholas–Ormonde & Nicholas–Hyde keys).
   - **Bonus contextual cribs** right from the 12 surrounding English slots:
     - `at the [251]` → place (*Hague, Paris, London, Court*)
     - `the [2, 7, 151] course` → modifier (*best, only, same, next* — likely spelled prefix + syllable/word)
     - `transport [480, 489, 324] out of [349, 326, 31, 2] into [186]` → noun(s) (*arms, men, horse, money, ships*) / place (*Scotland, Holland, Flanders, Ireland, France*) / place (*England, Ireland, Wales*).
     - `methinks the [1, 7, 36, 8, 5, 10, 18, 471] have been carried [523, 327, 3, 32, 4, 8, 12, 21, 1]` → high-value spelled suffix (`-ed`, `-ly`, `-er`, `-es`?) and plural subject ending in `471` (`-s`, `-es`, `-ers`?).

---

## 2. Secondary Reference Artifact (Not a Target — Unlinked Key Table!)

- **`miscellanyofmait02mait` (*Miscellany of the Maitland Club*, Vol. II, pp. 491–492, Wigton Papers No. XLV — *"Key to a Royalist Cypher"*)**: Complete printed 1640s–1650s Royalist cipher key (`1..75` homophonic letters + nulls + `76..225+` alphabetical two-letter/word nomenclator). Does **not** match `nicholas_ormonde_1651_p209` (different letter layout), logged here as a clean reference key for future Scottish/Royalist Type-B matching.

---

## 3. Swept & Honestly Excluded Corpus (140+ Volumes / Collections)

| Collection / Source | Volumes Swept | Result / Exclusion Reason |
|---|---|---|
| **HMC Ormonde** (IA `calendarofmanusc0001vari`, `0002vari`, `0003vari`, `08greauoft`) | 4 | **Yielded #1 pick (`Vol. I p. 209`, `N=65`)**. `Vol. I pp. 28–29` solved (`targets/ormonde`); `Vol. I p. 75` printed deciphered (`Leicester`, `Jermyn`); `Vol. I p. 214–215` supplied from Carte MSS decipher. |
| **HMC Portland** (IA `manuscriptsofhis01grea`, `02grea`, `03grea`, `reportonmanuscri0001–0007vari`) | 10 | **Digby 1645 (`Vol. I pp. 231, 245`; `Vol. III pp. xi–xiii`, Rothwell partial) EXCLUDED** — documented on `cryptiana/code/digby.htm` (`0` upstream GH hits, but strict `cryptiana` exclusion rule applied!). Remaining `Vol. I` colon-cipher letters printed with interlinear plaintext; `Vol. II p. 27` Charles II letters not printed in raw cipher. |
| **HMC Bath / Various** (`calendarofmanusc01–06grea`, `manuscriptshisg04wardgoog`) | 7 | Interlinear deciphered passages, indexes, or prose summaries only. |
| **British State Papers** (*Hardwicke*, *Winwood*, *Birch Elizabeth*, *Macpherson*, *Carte Ormonde*, *Coxe Shrewsbury*, *Kempe Loseley*, *Wright Elizabeth*, *Haynes*, *Murdin*) | 17 | `0` raw undeciphered numeric cipher runs in `_djvu.txt`. |
| **Maitland Club Miscellany** (`miscellanymaitl00`, `02`, `03`, `miscellanyofmait02`, `03`) | 5 | `0` undeciphered cipher letters; `Vol. II pp. 491–492` logs complete Royalist key table (Wigton No. XLV). |
| **Sir Ralph Sadler State Papers** (`statepaperslette01–03`) | 4 | Prose references / italicized deciphered passages only (`0` raw runs). |
| **Thurloe State Papers** (Vols. 1–6) | 6 | All raw numeric runs excluded (Birch prints `"decypher'd"`, or covered by upstream `#556` / `targets/thurloe/` / `cryptiana` `thurloe.htm` & `dutch.htm`). |
| **Stuart / Nicholas / Buccleuch / Cowper / Mar & Kellie / Clarendon** | 12 | `0` raw undeciphered numeric cipher runs (Clarendon Vol. 4 has `"undeciphered"` calendar notes pointing to Bodleian manuscripts, not printed ciphertext). |
| **REAL-J *Magyar Történelmi Tár* (`MTT`)** (1878, 1879, 1880, 1881, 1882, 1883, 1884, 1885, 1889, 1890, 1891, 1892, 1893, 1894, 1895, 1896, 1897, 1898, 1899) | 19 | `MTT 1882 (III/5) pp. 258–259` (Bethlen–Gustav Adolf 1629) **visually verified & excluded** — editor prints interlinear German plaintext above every number! `MTT 1881 (III/4) p. 657` (Pázmány–Rákóczi 1634) **excluded** — parenthetical plaintext printed inline. Remaining 17 vols: `0` raw undeciphered runs (`MTT 1887` already yielded `thokoly_1682_L88` in Sortie 19). |
| **EME *Teleki Mihály levelezése*** (`I, II, IV, V, VII`) | 5 | `C.Ken.01` (`Teleki IV p. 426`, visually verified) = only `10` tokens (`< 60`, excluded). `C.Bor.01` (`Teleki I p. 221`) = `4` tokens (excluded). `C.Tel.81` (`Teleki II p. 615`) = `0` printed tokens. `Teleki VIII` **excluded** (`targets/teleki1678`, `#1487`, 12 letters solved). |
| **REAL-EOD *Török-Magyarkori Állam-Okmánytár* (`II–VII`) + IA *TMTE*** | 9 | All indexed `Titkos iras` passages already deciphered by 19th-c. editors (letterspaced plaintext or inline parenthetical plaintext + key on `TMÁO III p. 299`). |
| **IA *Monumenta Hungariae Historica* & *Archivum Rákóczianum*** | 17 | `MHH Vol. 21 p. 314` (de Croissy → Rákóczi 1645) **excluded** — full key printed verbatim right underneath (`Ezen levél kulcsa`). Remainder: `0` raw undeciphered runs. |
| **IA *Urkunden und Actenstücke* (Brandenburg)** | 6 | Prose footnotes `"in Ziffern"` / `"in Chiffre"` only (`0` raw runs). |
| **IA *CODOIN* & *Nueva CODOIN* (Spain)** | 8 | Printed deciphered (`descifrada`) with italic/footnote annotations only. |
| **Harvard LibraryCloud API (`api.lib.harvard.edu`)** | API | `190–228` cipher catalog entries, mostly treatises/shorthand/undigitized; `1742 Interleaved almanac` (`undeciphered`, `dig=True`) outside diplomatic cipher scope. |
| **Cambridge CUDL API (`cudl.lib.cam.ac.uk`)** | API | `MS-CCCC-00468` (13th c. Psalter w/ ciphers 1–99 note) & `MS-RGO-00014-00052` (Airy astronomy papers) — non-match for Type A/B diplomatic letters. |
| **Gallica SRU / BSB-MDZ / Folger LUNA / LOC JSON** | API | Blocked by `HTTP 403` / Anubis anti-bot / Cloudflare Turnstile — immediately stopped & skipped (zero retries, zero bypasses). |

---

## 4. Honest Assessment & Next Step

- **Swept 140+ open digitized archival volumes** across English, Scottish, Hungarian, Latin, German, and Spanish primary source editions with **zero** bot bypasses and **100%** Gate-1 discipline.
- **No blind-breakable Type-A (`N >= 200, S <= 65`) non-`cryptiana` pre-1850 cipher** was found in this sweep (every long raw-number 19th-c. edition encountered — `MTT 1882`, `MHH 21`, `TMÁO III`, `Portland I` — either printed the key/interlinear plaintext alongside it OR sat on `cryptiana`).
- **One crisp, verified, `0`-GH-hit, `0`-`cryptiana`-hit Type-B nominee (`nicholas_ormonde_1651_p209`, `N=65`, `S=45`, `IC=0.0125`)** is handed over cleanly to **Desk 3** with primary high-res scans, 7 OCR errors corrected, 12 English grammatical slot contexts, and SHA-256 verification.
