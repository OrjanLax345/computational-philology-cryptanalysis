# Sortie 09 — Hunt 9B Report: Cat 7270 (Lord Lyons Pigeon Dispatch, Oct 1870)

- **Verdict:** **`TRAFFIC_CARD_ONLY`** (hard physical-resolution + missing-codebook blocker; zero fabricated digit transcriptions or forced plaintexts)
- **Archival item:** First-series Tours official pigeongram broadsheet (`Dépêche officielle 1ère série sur papier photo`), lower-right panel headed **`à l'Ambassade d'Angleterre`** — La Postale Philatélie sale 53, lot 1012, photo **`82693.jpg`**
- **Correspondents / Route:** Lord Lyons (British Ambassador, Tours) → British Embassy, besieged Paris (Franco-Prussian War, October 1870; Hayhurst cites *"Tours 23rd October Lyons"*, exact date not independently readable on `82693.jpg`)
- **Evidence plate:** [`fig_7270_lyons_pigeongram_plate.png`](plates/fig_7270_lyons_pigeongram_plate.png) (`1800×1220`, SHA-256 `46568cdd6b17f6a1db7f75a6d58882db66cd0469de02a33e499bee96c848a4fb`)
- **Machine-readable inventory:** `cat7270_inventory.json` | **Verifier:** `verify_hunt9b.py`

---

## 1. Primary Files Verified (`scans/`)

| File | Bytes | Dimensions | SHA-256 |
|---|---:|---:|---|
| `lapostale_82693.jpg` | 101,082 | 527×874 | `ea063f04d1f6fe74d8b7edda2c5bf2c9e7c55680e2527d1d07b6e217aa59aa66` |
| `Wodehouse_1870-71.pdf` | 3,610,797 | 92 pp. | `584ad136d268be7539e3245682669015ef96d67d6bb3287f4b958cdd02b14ead` |

---

## 2. Gate 1 — Prior Work, Sale Record & Diary Timeline

- **GitHub / `cyphersolver`:** `0` hits for `lord lyons`, `wodehouse`, or `82693` (per `hunt9_shortlist.json`).
- **La Postale sale 53, lot 1012 (`lapostale-vo.com`):** Identifies the broadsheet as *"Depêche Officielle 1ère série sur papier photo, Message chiffré de Steenackers à Favre et de Lord Lyons à l'ambassade d'Angleterre; note de Steenackers à Mercadier: 'Prière d'accuser récept par les ballons de toutes les dêpêches parvenues par les pigeons', TB."*
- **Hayhurst / Stanhope Microworks (`The-Pigeon-Post-into-Paris-1870-1871_ep_48.html`):** Mentions *"one (Fig 10) in late October in a numerical cipher and concluding with 'Tours 23rd October Lyons'"* — prints **no** decipherment or transcription. (`figure10.gif` returned HTTP `404` on both `stanhopemicroworks.com` and `cix.co.uk/~mhayhurst/...`.)
- **No higher-resolution public copy found** on Wikimedia Commons or open web searches.
- **No published 1870 British Foreign Office 4-figure diplomatic codebook** found online.
- **Wodehouse 1870–71 diary (`Wodehouse_1870-71.pdf`, pp. 38–46 [PDF pp. 46–54]):**
  - **Oct 20 (evening):** Letter from Count Bismarck conveying Lord Granville's instructions to leave Paris with British subjects.
  - **Oct 21:** *"Received a pigeon despatch from Lord Lyons instructing me to leave."* (**Precedes** a 23 Oct dispatch; **not** a companion plaintext for `Cat 7270`.)
  - **Oct 22–28:** Favre refusal (Oct 22), permission (Oct 24), Bismarck false start (Oct 27), second permission (Oct 28).

---

## 3. Physical & Cryptographic Assessment (Honest Gate 3 Audit)

1. **Exact panel geometry:** Within the `527×874` whole-sheet photo, the `à l'Ambassade d'Angleterre` panel occupies **`218×299` px** (`[0.508, 0.548, 0.922, 0.890]`), ruled into **`12 rows × 9 columns` = `107` four-digit cipher groups + cursive signature `Lyons` in cell `R12C9`**.
2. **Resolution blocker (`~4 px/digit`):** Each handwritten 4-digit cell spans only `~23×19` px total (`~4 px` per digit). While the 4-digit structure and leading-digit span (`~1xxx–7xxx`) are discernible in Rows 1–2, **individual digits across Rows 3–11 are degraded by heavy JPEG compression and are NOT reliably transcribable**. Zero fabricated transcriptions are reported.
3. **Date header:** The bracketed date immediately right of `à l'Ambassade d'Angleterre` is blurred below resolution; cannot independently confirm `23 October` from `82693.jpg` alone.
4. **Cipher class:** Four-digit numerical groups (`~1xxx–7xxx`) signed `Lyons` match a **British Foreign Office 4-figure diplomatic codebook/nomenclator** (NOT a monoalphabetic or simple 2-digit substitution). With `107` groups, no statistical solver can decrypt it without the codebook or an external plaintext duplicate.

---

## 4. What Is Required to Break `Cat 7270`

1. A **`≥ 2,500` px archival scan** of the first-series Tours official pigeongram (from La Postale lot 1012 buyer, *Musée de La Poste*, or equivalent philatelic copy), **AND**
2. Either (a) the matching **1870 British Foreign Office codebook**, or (b) the corresponding Tours→Paris telegram / clear-text copy in **UK National Archives `FO 27` (France, 1870) / `FO 146` (British Embassy, Paris, 1870)**.

**Verdict:** **`TRAFFIC_CARD_ONLY`** (zero forced plaintexts; zero GitHub spam on `dbourdeau/cyphersolver`).
