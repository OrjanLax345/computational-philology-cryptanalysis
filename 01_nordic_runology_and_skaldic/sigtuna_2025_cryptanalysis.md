# Riksantikvarieämbetet’s 2025 Sigtuna Finds (*Runristade lösföremål från Sigtuna*): Full Cryptanalysis & Philology Audit

> [!NOTE]
> **Scope:** Harvested all **51 newly published/revised 2025 `Sl-*.pdf` reports** from Riksantikvarieämbetet (`raa.se`) plus all **60 live Samnordisk Runtextdatabas records** from Sigtuna’s literate heart (`Kv. Professorn 1–4`, c. 1040–1160 CE) and Magnus Källström’s *Runråd 103* dossier (`Stodpapper-Runrad-103-2020.pdf`). Every unsolved cipher and cryptic bone was audited visually and computationally ([crack_sigtuna2025_deep.py](scripts/crack_sigtuna2025_deep.py), `crack_sigtuna_wave2.py`, [crack_sigtuna_wave3.py](scripts/crack_sigtuna_wave3.py)).

---

## 1. Tier 1 — Philological Proposals & Peer-Review Status (Updated 2026-12-23)

> [!WARNING]
> **Peer-Review Audit (2026-12-23, Assoc. Prof. Magnus Källström, Riksantikvarieämbetet):** Following direct review of our `Sl 72` and `Sl 82` proposals by Magnus Källström (`2026-12-23`), we have **retracted** `týja` (*týði* / *týddi*) on `Sl 82`, **qualified** `dytta` (*dytti*) on `Sl 82` as formally viable but semantically unconfirmed, and **downgraded** the `6-6-6` `tblmRy` model on `Sl 72` from *"Verified Solution"* to **Unproven Speculative Hypothesis**.

| Find | Date & Object | Carved Runes | Current Status & Best Reading | Peer-Review Audit Notes |
| :--- | :--- | :--- | :--- | :--- |
| **`Sl 72`** *(Apr 2025 PDF)* | c. 1090–1105, rib bone (`Kv. Professorn 1`) | `3:6 1:6 2:5 1:4 3:6` | **UNPROVEN HYPOTHESIS** *(downgraded)*: `6-6-6` `tblmRy` → `k y s m k` (*Kyss mik!*) | Källström confirmed our critique of East Norse `ʀ = /y/` around 1100 CE (strictly West Norse, though the carver's origin is unknown), **but rightly rejected** our `6-6-6` dotted-rune *ætt* base: no attested *ætt* cipher system incorporates dotted runes (`e`, `y`), their placement at `2:6`/`1:6` is unmotivated, and `m`/`l` transposition is chiefly associated with *gyllentalsrunor* (though Seim 1998, pp. 118 ff., cited in RAÄ's `Sl 71`, notes `lm/ml` variation in West Norse futharks; the occurrence of `1:6` on both `Sl 72` and `Sl 89` Side B in `fas 11a` remains an open puzzle). |
| **`Sl 82`** *(Feb 2025 PDF)* | c. 1075–1090, antler comb plate (`Kv. Professorn 1`) | `kuþrikr ; o ; kufri ; tyti` *(100% intact!)* | **TENTATIVE FORMAL MATCH ONLY**: *Guðrīkʀ ā. Kofri dytti(?)* — **`týja` RETRACTED** | **Retracted:** Old Norse `týja` (*týði*) is **orthographically impossible** because `/ð/` strictly requires `þ` (`*tyþi`), never `t` (and our earlier *týddi* was an error for *týða/þýða*). **Qualified:** Källström is more positive toward linking `tyti` formally to Old Norse **`dytta`** (*dytti*), which fits `/d/ + /y/ + /tt/ + /i/`, but rightly notes it is sparsely attested in ONP and neither ONP nor *Norsk Ordbok* (`nno/no/234555`, senses *"stop up / plug / tinker"*) provides a direct semantic parallel for comb-plate assembly. |
| **`Sl 74`** *(Runråd 103)* | c. 1072–1092, rib bone (`Kv. Professorn 1`) | A: `...|a|þRu|r|u|n|a|r :`<br>B *(pricked)*: `...[k-/?t]nes : eke · runar` | **PROPOSAL (UNREVIEWED)**: A: ***[R]āð þū rūnaʀ!***<br>B: ***Kunnes ekki rūnaʀ!*** (**"The runes cannot be known/read!"**) | Plugging `u` into Nordby’s `k + ? + n` reading gives mediopassive **`kunnes`** (*kunna/kenna* + `-s`) + Runic Swedish **`eke`** (*ekki*, "not") + **`runar`** — pending specialist review. |

---

## 2. Tier 2 — Partial Breakthroughs & Cipher Systems Exhaustively Ruled Out

### `Sl 83` *(Feb 2025 PDF, `NY! [ej i runtextdatabasen]`, c. 1055–1075, cattle rib)*
- **Side A:** `raþu runar fiilfar[a/e]ltfiort[a]...` *(broken at rune 25)*
- **Side B:** `ttttlik` *(four left-twig `t`-runes + `lik`)*
- **Ruled out programmatically:** All 16 Caesar shifts, Atbash, *ætt*-mirrors, all 127 affine ciphers, all 47 vowel/consonant-only shifts, pairwise swaps, and 2-period alternating shifts (0 clean Norse hits).
- **What it actually is:** Almost certainly **NOT** a monoalphabetic cipher — notice the **3-fold `f`-alliteration** (`fiil` + `far[a/e]lt` [*farald*, "pestilence/way" or *far allt*] + `fiort[a...]` [*fjórða* "fourth" or *fjórtán* "fourteen"]) paired with **4-fold `t` + `lik`** on Side B (either a compressed *tistill-mistill-kistill*-style 4-word `-lik` riddle or a 4-fold **Týr** charm paralleling `Sl 114` `þþþ`). **Hard wall:** Right edge breaks off mid-word after `fiort-`.

### `Sl 71` *(Feb 2025 PDF, c. 1090–1105, rib bone — left-running mirror runes)*
- **Side A:** `lua | fuþorkhnisatbRlm | Roþat`
- **Side B:** `mbut | rema | þera | abab | þo` *(or with `m↔ʀ` swap: `Rbut | reRa | þera/þern | þo`)*
- **Ruled out programmatically:** All Caesar shifts, Atbash, reversals, and vowel/consonant shifts using **BOTH** standard futhark **AND** the bone’s own carved futhark `fuþorkhnisatbRlm`!
- **Real Old Swedish fragments visible:** `lua` (reversed `aul` = *ǫl* "ale"? cf. `Sl 95` *ǫl gōtt*!), `Roþat` (*rǭð þat!* "Decipher that!"), `þera` (*þēra* "their"), `þo` (*þō* "though"), `reRa` (*rœra* "stir/move"). **Hard wall:** Appears to be real Runic Swedish words garbled/abbreviated or a magic/training mix rather than a recoverable mathematical cipher.

### `Sl 70` *(Runråd 103, unpublished 1100s bone, `Kv. Professorn 2`)*
- **Runes:** `...[l/t]ofðu · gafogsfram...` *(broken at both ends!)*
- **Best grammatical anchor:** 3rd pl. preterite **`[l]ofðu`** (*"[they] praised/promised"*) + either matching 3rd pl. **`gāfo`** (*"[they] gave"*) + cryptic `gs fram...`, or **`gaf`** (*"gave"*) + `ogs` + **`fram`** (*"forth"*). Missing edges prevent unique recovery.

---

## 3. Tier 3 — Proven Hard Walls (Information-Theoretic & Epigraphic)

1. **`Sl 91` *(Feb 2025 PDF, c. 1055–1075, rib bone)* — Side A `raþu` (`3:5 2:4 3:3 3:2`) / Side B `isiiiuuii`:**
   - **PROVEN MATHEMATICAL HARD WALL:** `isiiiuuii` contains only **3 distinct symbols** (`i` × 6, `u` × 2, `s` × 1) = **1.22 bits/char (11.0 bits total entropy)**.
   - **Ruled out:** All Caesar/Atbash/V-C shifts (`iii` forces 3 identical consecutive output letters); *jǫtunvillur* (zero Younger Futhark rune names end in `i` or `u`); coordinate/*ísrúnir* run-lengths (`[1, 1, 3, 2, 2]` gives at most 2.5 letter-pairs).
   - **Most plausible real-world explanation:** A deliberate **twig-omitted prank/stave cipher** (leaving twigs off 6 vertical staves to tease the reader of Side A’s *"Decipher thou!"*, matching Sigtuna’s playful tavern/school culture on `Sl 74`, `Sl 89`, `Sl 95`) — mathematically uninvertible without the missing twigs.
2. **`Sl 89` Side B *(Feb 2025 PDF, c. 1090–1105)* — `r-ki` + twig runes `1:6 0:3`:**
   - Side A (`raþ þat`) is already solved via 180° flip bind-runes (same system as `Sl 95` `aul kut` = *"Good ale!"*). On Side B, `1:6` decodes cleanly to `k` (normal *ætt* order) or `y` (our `Sl 72` `tblmRy` order), but **`0:3` has zero left twigs** (unfinished/malformed), and `rki`/`ruki` (3–4 letters) is too short to break uniquely.
3. **`Sl 78` (`nnnikbo-[þ/l]m`), `Sl 114` (`þþþ | fþþf` + triangle/triskele), `Sl 92` (`nera[þ]nae`), `Sl 108` (`-s- iiiktui`):**
   - `Sl 78` (*nauð* × 3) and `Sl 114` (*þurs* × 3, *fé* × 2 + geometric triskele) are **letter-magic charms**, not linguistic ciphers; `Sl 108` and `Sl 112` (`' iau`) are flagged by Magnus Källström as practice scratches / possibly non-genuine.
