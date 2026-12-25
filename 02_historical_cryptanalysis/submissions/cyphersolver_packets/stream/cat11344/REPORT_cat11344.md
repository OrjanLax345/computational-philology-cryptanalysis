# Catalogue #11344 — Abbé du Bourg to Abbé Dubois (Vienna, 2 Feb 1718)

**Classification:** `TRAFFIC_CARD_ONLY` (honest negative — `DECODE_AUTH_REQUIRED_AND_BL_UNDIGITISED`)  
**Target:** Catalogue `#11344` / DECODE `R8086` (`Add-MS-61574_35`)  
**Shelfmark:** British Library, `Add MS 61574 ff. 173–174` (Blenheim Papers, intercepted correspondence)  
**Correspondents:** Abbé Jean-Baptiste Radiguet du Bourg (French chargé d'affaires at Vienna) → Abbé Guillaume Dubois  
**Date:** 2 February 1718  
**Date checked:** 25 December 2026  

---

## 1. Gate-1 Check (No Prior Solve)
- `upstream/main:catalogue.json` entry `#11344` is **open** (split out from lead `#11327` on 18 Dec 2026).
- `upstream/main:targets/` contains **no** solve for `R8086`. The only Add MS 61574 target (`targets/iberville1717`) covers `R8071–R8073` (Louis XV → d'Iberville, April 1717).
- `live_open_index.json` carries no active solve or PR claiming `#11344` / `R8086`.

## 2. Access-Control Block & Resolution Deficit (Zero Bypass)
All four primary image/manuscript sources are either auth-gated or undigitised (logged in `blocked_sources.json`; `bypass_attempted: false`):

| Source | Status | Evidence |
|---|---|---|
| DECODE `R8086` full-res images (`IMG_R8086_I36565_P1..P3.jpg`, 3000×4000) | **Authentication required** | Public record page (`https://de-crypt.org/decrypt-web/RecordsView/8086`, HTTP 200, `104,304` B, SHA-256 `1ec0cb7ea12062932ca56ddbe3f1478da67c0a450aed1a3c0d5b21bdf34f060e`) explicitly marks **`Access mode: Authentication required`** and **`Private Ciphertext: True`**. Full-resolution URLs were **not** requested or probed. |
| BL `Add MS 61574 ff. 173–174` (`040-001950571`) | **Not digitised** | Public catalogue record (HTTP 200, `54,482` B, SHA-256 `d66bdd5da1882e2673061205c3d7159e102374b50493c1ae8397b314fd623eda`) has an empty `Digitised Content:` field (reading room only). |
| BL `Add MS 20335` (`040-002090616`, du Bourg → Gualterio, 1716–1719) | **Not digitised** | Public catalogue record (HTTP 200, `43,906` B) has an empty `Digitised Content:` field. |
| BL `Add MS 20582` (`040-002090908`, Gualterio cipher tables) | **Not digitised** | Public catalogue record (HTTP 200) has an empty `Digitised Content:` field; no du Bourg table listed in the summary. |

The unauthenticated DECODE HTML page embeds only three **200×266 px** thumbnails (downloaded locally for verification only, **not** for redistribution):
- `TH_IMG_R8086_I36565_P1.jpg` (`10,584` B, SHA-256 `45ad0c59a7d3ded81a705558ce3a091d743cf9e43f4eacb386fc1acd740f5f0e`): `Copie`, dated `Vienne le 2 fevr 1718`, clear French upper half, 5 lines of bare dot-separated number groups, no interlinear plaintext.
- `TH_IMG_R8086_I36565_P2.jpg` (`6,120` B, SHA-256 `178fd44b6fc3c141e2ebb1e9816cd6e5de59a80419311276909c03f360f006ce`): docket leaf (`Vienne 2 fevr 1718 / a Mons. l'abbe du Bois / de Mr du Bourg / NB / part Cypher / D1-31`).
- `TH_IMG_R8086_I36565_P3.jpg` (`8,542` B, SHA-256 `39e75bdebda530a3dadbd07c72bee0c7a858b5a97bab80527599c5cd35a8e171`): 7 lines of bare dot-separated number groups, closing formula and signature, no interlinear plaintext.

**Pixel-density proof:** At 200×266 px across ~11.5–12 groups per line (~13.3–14.8 px/group incl. full stop and spacing), each digit occupies only **~3.3–3.7 px** horizontally — a **15.0× linear** (**225.6× pixel-area**) deficit below the 3000×4000 scan. No reliable transcription of the ~140 bare number groups is possible from these thumbnails, so **0 groups are transcribed or fabricated**.

## 3. Check 6: Sibling Keys & `archive.org` Edition Search

### 3.1 `upstream/main:targets/` sibling 1710–1720 keys
All sibling keys remain **untestable** without a full-resolution transcription of `R8086`, and `Add MS 61574` is already proven **not** to use a single shared nomenclator:
- **`targets/iberville1717`** (`Louis XV → d'Iberville`, Apr 1717, BL `Add MS 61574 R8071–R8072`, 63 numeric values, range `3–824`): `comparaison-table3.txt` proves it shares 5 codes (`18, 19, 115, 284, 384`) with Châteauneuf's 52-value table from the same volume with **0/5 agreements**, and `R8073` itself covers only `9.0%` vs `30.6%`/`31.1%`. Neither `36` nor `75` (cited in the catalogue's opening handoff `"J'ay appris Monsieur que parmy la 36.75."`) appears in `table-paris.tsv`.
- **`targets/vincelles1719`** (Dubois ↔ chevalier de Vincelles, Jul–Oct 1719, Dijon Ms 717, 293 numeric values, range `1–831`): contains `36=troupe` (inferred `C`; `75` absent). Different post/year (Naples 1719); untestable without full-res transcription.
- **`targets/torring1718`** (Munich ↔ Vienna, 1718, 358 numeric values, range `23–786`): neither `36` nor `75` present; unrelated court.
- **`targets/chateauneuf1691`** (Constantinople, 1691–1694, 190 numeric values, range `3–368`): `36=e`, `75=ta`. Twenty-four years earlier and different post.
- **`targets/windischgraetz1720` / `1720b`**: contain `Du Bourg` only as a plaintext nomenclator entry (`431` in `key5017`, `60` in `key5018`).

### 3.2 `archive.org` OCR scan (12 volumes)
Full-text `_djvu.txt` scans returned **0 printed texts or keys** of du Bourg's 2 Feb 1718 Vienna dispatch across:
- **Bourgeois (1909)**, *La diplomatie secrète au XVIIIe siècle*, vols. 1–3 (`ladiplomatiesecr01bouruoft`, `v-2`, `v-3`)
- **Sorel (1884)**, *Recueil des instructions… Autriche* (`sc_0000914514_00000000432379`)
- **Wiesener (1891)**, *Le Régent, l'abbé Dubois et les Anglais* (4 volumes)
- **Seilhac (1862)**, *L'abbé Dubois, premier ministre de Louis XV* (2 volumes)
- **Leclercq (1921–1922)**, *Histoire de la régence pendant la minorité de Louis XV* (2 volumes)

**Recovered archival provenance leads:**
- **Bourgeois vol. 1** cites `Dubois à Dubourg, 18 février 1718` (`A. ÉTR., Ang., t. 315, f° 172`), `5 mars 1718` (`t. 316, f° 169`), and `25 mars 1718` (`t. 316, f° 168`).
- **Leclercq vols. 1–2** cite `Dubois à du Bourg, 25 mars 1718` (`A. ÉTR., Ang., t. 316`) and `Dubourg à Dubois` in `A. ÉTR., Vienne` (`t. 135, f° 3` OCR).
- **Sorel (1884)** prints `Instruction pour le sieur du Bourg, 1er mars 1717` (pp. 191–196+), explaining that Comte du Luc left his embassy secretary du Bourg as chargé d'affaires at Vienna; it also records the French Foreign Ministry's practice of supplying Vienna ambassadors with **two cipher tables** (one routine, one secret personal table not entrusted to secretaries).

## 4. Exact Unblock Path
1. **Transcribe R8086 cleanly** either via an authenticated DECODE researcher account (`IMG_R8086_I36565_P1.jpg` and `P3.jpg` at 3000×4000) or via a British Library reading-room consultation / imaging order (`Add MS 61574 ff. 173–174`).
2. **Check French diplomatic originals** at AMAE La Courneuve (`Correspondance politique, Autriche` 1718 and `Angleterre` t. 315–316) for unenciphered drafts, contemporary decipherments, or du Bourg's 1717–1718 cipher table.
3. **Treat `Add MS 20335` (du Bourg → Gualterio) as secondary**, since it involves a different recipient and is also undigitised.

## 5. Verification
Run `python verify_cat11344.py` (stdlib-only) to re-run `replay_cat11344.py`, verify all byte counts, SHA-256 hashes, thumbnail pixel geometry, `blocked_sources.json`, and hygiene checks (`0` ASCII control chars, `0` external handles/emails).
