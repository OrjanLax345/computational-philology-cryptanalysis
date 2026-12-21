# Sortie 32 / Track 32B — British Colonial Office Telegraph Code (`1888–1890`, `Cat #7271`)

**Verdict:** `FULL_BREAK_MULTI_WITNESS_CODEBOOK_RECONSTRUCTION`
**Dispatch Mode:** **Staged archive-only** (no outbound GitHub issue/PR until pending reviews close)
**Primary Target:** Catalogue `#7271` — Lord Knutsford (Colonial Office, London) to Lord Stanley of Preston (Ottawa), 12 February 1890 (`No. 175`), plus **`9` sibling telegrams** across `RG 7, G21, Vols. 49–50, File 158, Pts. 2b–2c` (Library and Archives Canada, Canadiana reel `T-201`).

---

## 1. Gate 1 & Scope

- **Status:** `OPEN_NO_SOLUTIONS` (`0` exact hits on `dbourdeau/cyphersolver` for `7271`, `Bering Sea`, `Lord Stanley 1890`, `Kettlepins`, `Anaclastic`, `scapolite`, `dewworm`, `14814`, `Knutsford`).
- **System Distinction:** British Colonial Office dictionary-word telegraph code (c. `1885–1890`, max `10`-letter words). Distinct from the **Foreign Office / British Legation Washington `6`-digit numeric cipher** found on `T-201 f0619` (`24 Feb 1890`: `306774 473557 858955 756050 291849 824681 428230 963544`) and from the `4`-digit Washington wire in closed issue `#2747` (`Cat #5305`).

---

## 2. Corpus of `10` Pixel-Verified Cipher Telegrams (`1888–1890`)

| ID | Date | SP8b Ref | Shelfmark (Canadiana `T-201`) | Match Type |
|---|---|---|---|---|
| `CO_1888_08_07_N96` | 1888-08-07 | `No. 96` | Vol. 50, Pt. 2c, `f0832` (`0204`) | Inline decrypt on form + SP8b |
| `CO_1888_08_08_N87_PARTIAL` | 1888-08-08 | Unpublished (`No. 87`) | Vol. 50, Pt. 2c, `f0837` (`0205`) | Partial witness (no SP8b print) |
| `CO_1888_08_27_N100` | 1888-08-27 | `No. 100` | Vol. 50, Pt. 2c, `f0850` (`0222`) | Full SP8b match |
| `CO_1889_08_18_PR144` | 1889-08-18 | Encl. 1 in `No. 144` | Vol. 49, Pt. 2b, `f0489` (`0144`) | Full SP8b match + `f0511` |
| `CO_1889_09_06_N137` | 1889-09-06 | `No. 137` | Vol. 49, Pt. 2b, `f0495` (`0150`) & `f0497` (`0152`) | Full SP8b match (`2` cipher witnesses) |
| `CO_1889_09_12_SEIZURES` | 1889-09-12 | Clear `f0501` | Vol. 49, Pt. 2b, `f0504` (`0159`) & `f0505` (`0160`) | Full same-file clear copy (`2` cipher witnesses) |
| `CO_1889_11_09_N150` | 1889-11-09 | `No. 150` | Vol. 49, Pt. 2b, `f0533` (`0188`) & `f0534` (`0189`) | Full SP8b match |
| `CO_1890_01_29_N170` | 1890-01-29 | `No. 170` | Vol. 49, Pt. 2b, `f0601` (`0256`) | Full SP8b match |
| `CO_1890_02_03_N172` | 1890-02-03 | `No. 172 / 191` | Vol. 49, Pt. 2b, `f0606` (`0261`) & `f0607` (`0262`) | Downing St interlinear glosses (`2` cipher witnesses) + `f0611` |
| `CO_1890_02_12_N175_CAT7271` | 1890-02-12 | `No. 175` (**`Cat #7271`**) | Vol. 49, Pt. 2b, `f0612` (`0267`) & `f0613` (`0268`) | Full SP8b match (`2` cipher witnesses) |

---

## 3. Reconstructed Codebook (`90` Unique Entries, `100.0%` `<= 10` Letters)

- **`MULTI_WITNESS_VERIFIED` (`2×–4×`):** **`13`** entries (`pathos`, `shackling`, `chapelries`, `kettlepins`, `backbiting`, `brethren`, `heartiest`, `preferably`, `fishery`, `chlorates`, `associable`, `lepers`, `kindred`).
- **`CONTEMPORARY_GLOSS`:** **`9`** entries directly glossed on `f0606` (`4 Feb 1890`, R. G. W. Herbert) and `f0832` (`7 Aug 1888`).
- **`SINGLE_WITNESS_EXACT`:** **`51`** entries isolated 1-to-1 against `f0501` clear text or `SP8b` (`cihm_14814`).
- **`AMBIGUOUS_SPAN`:** **`17`** entries conservatively flagged where multi-word phrase boundaries can shift by one adjacent word (incl. `anaclastic` pending resolution of `kettlepins`'s dual opening role).
- **Unpaired (`f0837`, zero guessed glosses):** `5` words (`holograph`, `niobium`, `overflowed`, `somersault`, `ecthlipsis`).

### Key Structural Discoveries
1. **Strict Alphabetical Calendar-Date Blocks:**
   - **August (`Ba*`):** `bacchanals` (`1888-08-02`) < `backbiting` (`1888-08-04`) < `backworm` (`1889-08-27`) — **`3/3` strictly monotonic**.
   - **July (`Ho*`):** `hodograph` (`1889-07-11`) < `hogcote` (`1889-07-15`) < `hoisted` (`1889-07-31`) — **`3/3` strictly monotonic**.
2. **Prefix-Clustered Semantic Families:**
   - `Path*`: `pathognomy` (*Ref. my tel. 4 Jan*), `pathos` (*Ref. your tel. of*)
   - `Caus*`: `causeful` (*claim for compensation*), `causality` (*claim summary*), `causeway` (*claims for damages*)
   - `Hard*`: `hardfisted` (*information received*), `hardhanded` (*information*)
   - `Over*`: `overflowen` (*settlement of question of*), `overflowed` (*`f0837` unpaired*)
   - `Chap*`: `chapelries` (*Colonial Office / Secretary of State*, cursive `t/l` variant `Chapetries`)
3. **Wordlist Provenance & Convention:** **`40/90` (`44.4%`)** appear in *Moreing & Neal* (1891) with unrelated mining definitions, proving a shared late-19th-century English dictionary vocabulary pool; **`90/90` (`100.0%`)** satisfy the `10`-letter International Telegraph Convention maximum (`day-peep` transmitted hyphenated/split on `f0850` as `daypeep` normalized).

---

## 4. Deliverables & Mirror Policy

- **Text/code mirror whitelist (`6` files):** `clave_colonial_office_1890.tsv`, `colonial_office_1890_verified.json` (`23` local scan/text SHA-256 hashes), `replay_colonial_office_1890.py` (MIT), `HUNT32B_REPORT.md`, `STAGED_ISSUE_colonial_office_1890_cat7271.md` (MIT, held — not filed), `verify_hunt32b.py`.
- **Excluded from mirror:** `_ia/`, `renders/`, `build_hunt32b.py`, `probe_t201_and_ia.py`, `sweep_t201_thumbs.py`, `sweep_t201_bands.py`, all `.jpg`/`.png`/`.txt`.
