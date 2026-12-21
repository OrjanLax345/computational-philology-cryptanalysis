# Solvable Online Global Recon — Track 32B (Staged Archive-Only)

- **Generated (UTC):** 2026-12-21T19:10:15Z
- **Upstream Baseline:** `dbourdeau/cyphersolver` `main` at `85e5d6c437d0` (`7,569` entries, `1,123` precise `SOLVED_CATALOGUE` IDs)
- **Dispatch Mode:** **Staged archive-only** (no outbound upstream issue/PR until pending reviews close)
- **Raw Downloads Policy:** All scans and reference texts live in `_ia/` and are **excluded from public mirroring**.

## #1 Recommended Primary Target — Catalogue `#7271` (+ Uncatalogued Sibling `f0601`)

> **Direct online full-break path verified.** Both `Cat #7271` (12 Feb 1890) and its uncatalogued 29 Jan 1890 sibling (`t201_f0601`) align **1-to-1, word-for-word** to official printed English plaintexts in **Canada Sessional Paper 8b (`archive.org/details/cihm_14814`, Nos. 175 & 170)** — exposing **~28–30 British Colonial Office dictionary-word telegraph codewords** with **zero hits** on `dbourdeau/cyphersolver`!

- **Title:** London (Lord Knutsford, Colonial Office) → Lord Stanley of Preston (Ottawa), Bering Sea code telegram, 12 February 1890 (+ 29 January 1890 sibling)
- **System:** British Colonial Office dictionary-word telegraph code (distinct from the 4-digit Washington embassy cipher in `#2747` / `Cat #5305`!)
- **Shelfmark:** Library and Archives Canada, Governor General's Office, `RG 7, G21, Vol. 49, File 158, Pt. 2b`, reel `T-201`, frames `612–613` (`No. 175`) and `601` (`No. 170`)
- **Direct Online Sources (`HTTP 200`):**
  - `https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/612` (office copy, `12.2.90`, `Colonial`)
  - `https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/613` (Great North Western Telegraph form, Cable No. `16`, `27 Govt`)
  - `https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/601` (bonus sibling, `Jan 29, 1890`)
  - `https://archive.org/details/cihm_14814` (*Canada Sessional Paper 8b*, full `3.84 MB` OCR cached in `_ia/cihm_14814_djvu.txt`)

### Gate-1 Live Verification (`dbourdeau/cyphersolver`)

- `7271` → `1` raw, **`0` exact** (only unrelated `#2190`)
- `Bering Sea` → `1` raw, **`0` exact** (only closed `#2747` for `Cat #5305`, Pauncefote 4-digit wire of 13 Apr 1890)
- `Lord Stanley 1890` → `2` raw, **`0` exact** (only `#1890` & `#2747`)
- `Kettlepins`, `Anaclastic`, `scapolite`, `dewworm`, `14814`, `Knutsford` → **`0` raw, `0` exact**
- `SOLVED_CATALOGUE.md` → **`0` hits**

### Verbatim Witness #1 — `Cat #7271` (`No. 175`, 12 February 1890, frames `612–613`)

- **Ciphertext:** `Kettlepins Anaclastic heartiest commence lepers close season and organic assessment Causeway also fieldworks chlorates you associable scapolite dewworm pitfalls beckon at Washington to atmometer him`
- **Printed Plaintext (`cihm_14814`, No. 175):** *"Minister at United States received instructions commence negotiations for close season and provisionally for assessment claims for damages; also instructions will be given communicate with you as to fixing time for Dominion Government representative to be at Washington to give assistance to him."*

| Codeword | Preliminary Alignment | Cross-Witness |
|---|---|---|
| `Kettlepins` | *[opening/subject indicator — Behring Sea?]* | **2×** (`No. 175` & `No. 170`) |
| `Anaclastic` | `Minister at United States` | `No. 175` |
| `heartiest` | `received instructions` | `No. 175` |
| `lepers` | `negotiations (for)` | **2×** (`No. 175` & `No. 170`) |
| `organic` | `provisionally for` | `No. 175` |
| `Causeway` | `claims for damages` | `No. 175` |
| `fieldworks` | `instructions will be given` | `No. 175` |
| `chlorates` | `communicate with` | `No. 175` |
| `associable` | `as to` | `No. 175` |
| `scapolite` | `fixing` | `No. 175` |
| `dewworm` | `time for` | `No. 175` |
| `pitfalls` | `Dominion Government` | `No. 175` |
| `beckon` | `representative to be` | `No. 175` |
| `atmometer` | `give assistance to` | `No. 175` |

### Verbatim Witness #2 — Bonus Uncatalogued Sibling (`No. 170`, 29 January 1890, frame `601`)

- **Ciphertext:** `Kettlepins Pathognomy higgled Washington - has connexion magnetizer from shackling scheming archetype admitted & bilobed anhydrite - attackable of kindred famegiving grovelling proposed lepers cherubim lithocarp clubmen previously settled`
- **Printed Plaintext (`cihm_14814`, No. 170):** *"Referring to my telegram of 4th January, Minister at Washington has sent official communication from United States' Government to you. The arguments are not admitted, and will be answered by post without delay with assistance of your Ministers. In my opinion, proposed negotiations should be commenced, notwithstanding, on the conditions previously settled."*

### Wordlist-Family Clue & Expansion Path

- **`7/15` ultra-rare words match `Moreing & Neal` (1891)** (`newgeneralmining00morerich_djvu.txt`, cached in `_ia/`): `kettlepins`, `anaclastic`, `scapolite`, `dewworm`, `pathognomy`, `lithocarp`, `associable` (vs. `0/15` Adams Cable Codex, `1/15` Western Union, `1/15` ABC 2nd/4th, `2/15` Lieber's). Meanings differ completely — pointing to a **shared 19th-century dictionary wordlist source** used by the British Colonial Office Telegraph Code.
- **Immediate expansion:** Sweep `oocihm.lac_reel_t201` (`2,076` IIIF frames) and `oocihm.lac_reel_t200` against `cihm_14814_djvu.txt` to extract **all** sibling Knutsford↔Stanley dictionary-word telegrams (1886–1891), refine exact phrase boundaries (e.g., `lepers` = `negotiations` vs `negotiations for`, `famegiving`/`grovelling`), and pin down the exact published wordlist/codebook.

## Verified `0`-Hit Backups

| Rank | Cat ID | Target | Source | Exact GH Hits | Online Break Path |
|---|---|---|---|---:|---|
| 2 | `#5298` | Colin Robertson → Alexander McDonald, Fort Chipewyan staffing cipher (1819) | HBCA `B39-B-1.pdf` p. 23 (`HTTP 200`, cached) | `0` | Clear staffing plan survives in same 36-page PDF |
| 3 | `#4494` | Valencia → Moscow radio telegram 15 (29 Jan 1937) | `ugr.es` `gce001.jpg` (`HTTP 200`) | `0` | 4-line 5-letter intercept |
| 4 | `#6153` | Hyde de Neuville → Guillemin, Washington (9 Nov 1818) | French Diplomatic Archives (`HTTP 200` SPA) | `0` | Same pair as closed `#2011` (`Cat #6155`, 169-group decrypt + partial key) |
| 5 | `#7065` | British Baltic mission cipher traffic via Riga (18 Jul 1919) | U.S. Serial Set PDF (`govinfo.gov`) | `0` | Public-domain U.S. government document |

## Excluded Candidates Audited (Lag / Open PRs)

| Cat ID | Reason |
|---|---|
| `#5468-5472` | Bunker Hill 1899 already solved (PR #1695 Bedford McNeill, #1696, #1775, #1777). |
| `#2530` | Simon de Petkum 1665 already solved (#2628). |
| `#1500` | Benito Varela 1850 already solved (PR #517). |
| `#5512` | French Resistance JFGEU closed (#2404). |
| `#7266` | Le Train de Plaisir postcard claimed/closed (#2720). |
| `#7128` | Dedera 1916 open PR #2574. |
| `#7139` | MTCI Alexandria 1942 claimed/closed (#2719, #2761). |
| `#11036` | Mazzini 1870 Salvatori already solved (PR #2595, #2626, #2598). |
| `#7063` | Budapest/Rakovsky family touched (#2182, #2596). |

## Local `_ia/` SHA-256 Manifest (Excluded from Public Mirror)

| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `_ia/t201_f0612.jpg` | primary_7271_office_copy | 426,916 | `34521710d3ca578c767ac0eaf027cf12ae73cb61d76357654ec9f73c0eff0055` |
| `_ia/t201_f0613.jpg` | primary_7271_cable_form_no16 | 685,896 | `ec70f2fb3971e5b6882048b846ab9a3ec9ba9928e01b6ca589e041a2197ee9fb` |
| `_ia/t201_f0601.jpg` | sibling_1890_01_29_no170 | 540,258 | `d1645b205cbe1f235b6900e6252770ccce6b5d1809d03b360d28ae529e1751a4` |
| `_ia/t201_f0614.jpg` | context_pauncefote_1890_02_22_no193 | 353,667 | `3633decb03ee0e4f92de9a3eadc125ab58b1a91b82090ad870e64b0bcc147e8a` |
| `_ia/t201_f0610.jpg` | context_stanley_1890_02_03_minnie | 164,891 | `37c0f5e65321e81ca262b5405566243bf4af307f87de9dce2710ec418fc6e0bf` |
| `_ia/cihm_14814_djvu.txt` | printed_plaintext_sessional_paper_8b | 3,840,227 | `81f7da50694f63c600003dc476c2207dafdf266ef90f5b26ea04f5c39fd17195` |
| `_ia/newgeneralmining00morerich_djvu.txt` | wordlist_family_match_7of15_moreing_neal_1891 | 1,849,348 | `609d54c616dc64aa930428c3c2fcc128e40762ef31892ceab5484d095661a94f` |
| `_ia/adamscablecodex00cogoog_djvu.txt` | negative_control_adams_1894 | 332,709 | `efa207f39255a5c4c7048535b6e9b81caff7e196907ac25a878b87d1d18d12cb` |
| `_ia/hbca_B39-B-1.pdf` | backup_5298_full_pdf | 12,751,478 | `e38de6ee8adf4f50ebf72f8f625225a09f286d6cd827bb6fed5fc5b6ed5689f6` |
| `_ia/hbca_B39-B-1_p023.png` | backup_5298_cipher_page_preview | 1,257,266 | `782abb6caf558e6b67d9fe4f6da3e584c9b3a8178d834a2bf35c9f9e5c429b30` |
