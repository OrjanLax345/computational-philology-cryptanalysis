# Sortie 10 — Hunt 10B Report: Royal, Bismarck & Bollati Print-Match Triage

- **Overall Verdict:** **`TRAFFIC_CARD_ONLY`** across all 3 primary targets + 1 backup (zero fabricated plaintexts; exact token counts, prefix anomalies, cross-message overlaps, and negative open-access edition checks verified)
- **Working Dir:** `scratch/sigint_bureau/sorties/sortie10/hunt10b_royal_bismarck/`
- **Machine-Readable Ledger:** `hunt10b_results.json` | **Verifier:** `verify_hunt10b.py`
- **`robots.txt` compliance:** Strictly respected `ww1ciphers.com` `Disallow: /api/` (fetched public SSR HTML pages only).

---

## 1. Summary Table & Shortlist Count Corrections

| Target | Date | Slug (`ww1ciphers.com`) | Status | Actual Groups | Shortlist Count | Unique | Key Repeats | Verdict |
|---|---|---|---|---:|---:|---:|---|---|
| **1. Kaiser Wilhelm II → Tsar Nicholas II** | `12 Jun 1908` | `paaa-rz201-3573-img373-unidentified` | `Not deciphered` | **78** | 106 *(off)* | 68 | `6569` (4×), `0590/8844/6566/4306/8972/11/12` (2×) | `TRAFFIC_CARD_ONLY` |
| **2. Bismarck → Prussian Min., Athens** | `25 Dec 1868` | `paaa-rz201-12187-img448-unidentified` | `Not deciphered` | **44** | 78 *(off)* | 42 | `1013` (3×) | `TRAFFIC_CARD_ONLY` |
| **3a. King Constantine (`0063`)** | `15 Jul 1917` | `nara-rg242-t136-r43-0063-unidentified` | `Not deciphered` | **17** | — | 17 | *(none)* | `TRAFFIC_CARD_ONLY` |
| **3b. King Constantine (`0058`)** | `19 Jul 1917` | `nara-rg242-t136-r43-0058-unidentified` | `Not deciphered` | **29** | — | 28 | `7818` (2×) | `TRAFFIC_CARD_ONLY` |
| **3c. King Constantine (`21849-img246`)** | `28 Jul 1917` | `paaa-rz201-21849-img246-unidentified` | `Not deciphered` | **26** | — | 25 | `3872` (2×) | `TRAFFIC_CARD_ONLY` |
| **4. Backup: Bollati (Italy → GHQ)** | `11 Apr 1915` | `paaa-rz201-1828-087-italian` | `Not deciphered` | **105** | 123 *(off)* | 93 | `2530` (3×), `17582` (3×), `48/1390/2896/4819/5056/19248/27710/85500` (2×) | `TRAFFIC_CARD_ONLY` |

---

## 2. Target-by-Target Audit & Print-Match Results

### 2.1 Kaiser Wilhelm II → Tsar Nicholas II (`12 June 1908, 10.05 p.m.`, *Neues Palais* → *Peterhof*, signed *Willy*)
- **Context:** Two days after the **Reval Summit** (9–10 June 1908, Edward VII & Nicholas II); `per Privatchiffre` (likely English per Dec 1903 draft in same file). Two identical archival copies (`PAAA RZ 201/3573`, img. 373 f. 75 & img. 416) agree on all **`78` groups**.
- **Structural findings:** Lengths `{2:8, 3:2, 4:60, 5:8}`. Strong prefix clustering: **`64xx/65xx` = `11/78` (`14.1%`)** (led by **`6569` `4×`**, `6566` `2×`) and **`88xx/89xx` = `9/78` (`11.5%`)** (incl. `8844` `2×`, `8972` `2×`, `88431`, `18943`). Eight 2-digit markers (`12` `2×`, `11` `2×`, `10`, `73`, `74`, and final **`07`**) appear consistent with punctuation/control or low-page dictionary entries.
- **Open-access print-match sweep (`3` full-text volumes in `refs/`):**
  - `lettersfromkaise00will` (Levine 1920, `429,819 B`): `0` hits for `12 June 1908` / `12/6` (jumps from `28 XII 1907` to `3 IV 1909`).
  - `willynickycorres00bernuoft` (Bernstein 1918, `147,088 B`): `0` hits (`1904–1907` telegrams only).
  - `briefewilhelmsii00will` (Goetz 1920, `733,978 B`): `0` hits for `12. Juni 1908` / `12/6` (jumps from `28. XII. 1907` to `18. VIII. 1908`).
- **Next step:** Check *Die Große Politik* **Bd. 25** (Teil 1–2, *Die Englisch-Russische Entente und der Osten*), Russian GARF/AVPRI *Krasnyi Arkhiv* 1908 files, and sibling `Privatchiffre` telegrams in `PAAA RZ 201/3573`.

### 2.2 Otto von Bismarck → Prussian Minister, Athens (`No. 101`, `25 Dec 1868`, rec'd `1 Jan 1869`)
- **Context:** Cretan Crisis (1866–1869), immediately preceding the Paris Conference (Jan–Feb 1869). Covering report (`Athens, 1 Jan 1869`, journal `A 200a`) explicitly notes the telegram arrived *completely garbled* (`16` red interlinear corrections logged on `ww1ciphers.com`).
- **Structure:** **`44` groups** (`42` unique, lengths `{1:1, 3:9, 4:26, 5:8}`, only repeat `1013` `3×`).
- **Open-access print-match sweep:** *Auswärtige Politik Preußens* (APP Bd. X, Duncker & Humblot) and *Bismarck GW* Bd. 6b are **not** full-text open-access on `archive.org`.
- **Next step:** Consult *APP* Bd. X (Dec 1868, *Athen / Kreta*) or the Berlin *Chiffrirbüreau* outgoing `Konzept` for No. 101 of 25 Dec 1868.

### 2.3 King Constantine of Greece (`15, 19, 28 July 1917`, 3 radio dispatches via Bern/Romberg)
- **Total:** `17 + 29 + 26 = 72` groups across 3 `Not deciphered` dispatches:
  - `0063` (`15 Jul`, `17` groups, header `1917 1193`, Peloponnese royalists via `P.O.Z.` Nauen)
  - `0058` (`19 Jul`, `29` groups, header `1917 1016`, closing `9948`, to King Alexander — covering note states *instructions on summoning the dissolved Chamber and ordering new elections*)
  - `21849-img246` (`28 Jul`, `26` groups, header `1414 A`, Tripolis station; reply-start marker `1515` also appears at pos 12; `3872` doubled)
- **Cross-message overlap:** Only **`1917`** shared between `0063` and `0058`; **zero** overlaps with `21849-img246`.
- **Open-access print-match sweep (`2` volumes in `refs/`):**
  - `greekwhitebooksu00gree` (*Greek White Book, Supplementary*, 1919, `265,395 B`): latest 1917 dispatch is **27 Jan / 9 Feb 1917** — **predates** the June 1917 abdication and July 1917 radio cables.
  - `storyofkingconst00willrich` (1919, `197,892 B`): `0` hits for `15/19/28 July 1917`, `Tripolis`, `Dutgos`, `Peloponnese`, `Papoulas`.
  - *(Note: `greekwhitebookdi00gree` returned HTTP `500` on `archive.org`.)*
- **Next step:** Greek royalist / Venizelist archival collections covering July 1917 Bern–Athens radio traffic (`PAAA RZ 201/21849`, `A 23944`, `AS 2827/2866/2985`).

### 2.4 Backup — Italian Embassy Berlin / Riccardo Bollati → Italian Military Attaché at German GHQ (`11 Apr 1915`)
- **Scan spot-verified:** `scans/rz201-1828-087-italy-telegram.jpg` (`176,334 B`, SHA-256 `35b6b40fc1645c8ebdf54296916b15d1cf9459748ce88e20cbc49a7ab2f280fc`) matches the **`105`-group** transcript (Rows 1, 12, 13, 18 checked verbatim).
- **Split confirmed programmatically:** Groups `1–71` max = **`31,879`** (no leading zeros); groups `72–105` max = **`85,500`** (all 5-digit with leading zeros `00623`, `06294`, `03304`), with **`14` groups > `31,879`**.
- **Print-match status:** *I Documenti Diplomatici Italiani* (`DDI`), 5ª serie, Vol. III (`3 marzo – 24 maggio 1915`, Anchieri & Pastorelli, 1985) covers this date range (`esteri.it` / `diplomatic-documents.org`), and Gen. Bongiovanni's talks with Falkenhayn (`10 Apr 1915`) match the attaché context, but no open-access full text surfaced in our sweep.

---

## 3. Conclusion

None of the 4 targets yielded an open-access printed plaintext or shared solved codebook in our sweep; all 4 are logged honestly as **`TRAFFIC_CARD_ONLY`**, with **3 shortlist group-count corrections** (`Wilhelm`: `78` not `106`; `Bismarck`: `44` not `78`; `Bollati`: `105` not `123`) and exact next archival targets recorded.
