# Catalogue #858 — Heidelberg, Urk. Lehmann 593 (`18/28 October 1630`)

**Classification:** `FULL_BREAK` (100% of letter-cipher tokens, nulls, and `1274 = Capucin` solved and independently verified against contemporary interlinear-glossed Palatine Chancery manuscripts in the Bavarian State Library, plus recovery of the exact incoming letters from Father Alessandro d'Ales of 9–10 October 1630; `4931` and `4879` contextually inferred as `van/de` and `der/la` for *Johann van der Veecken*).

## 1. Gate-1 Prior-Work & Archival Recovery Summary
- **`upstream/main:targets/`:** `0` matches for `lehm593`, `Lehmann 593`, or `URKLEHMANN` (only `upstream/main:catalogue.json` entry `858`).
- **Distinction on publication status:** Clear-text summary catalogued at Heidelberg UB; neither the full deciphered French text nor the 1627–1630 Palatine letter/nomenclator key for `Urk. Lehmann 593` has been published in `cyphersolver` or in Cuhn (1789), Loen (1725), or Krüner (1876).
- **Four independent archival recoveries made in this investigation (all via open public IIIF APIs, HTTP 200; HTML anti-bot URLs logged in `blocked_sources.json` without bypass):**
  1. **Missed verso of `Urk. Lehmann 593` (`2_rueckseite.jpg`):** Recovered via `digi.ub.uni-heidelberg.de/diglit/iiif/lehm593/manifest.json` (Public Domain Mark 1.0), yielding the third cipher run (`verso_run3`), dateline (`donné à la Haije, le 28/18 d'octobre 1630`), and autograph signature (`Frideric`).
  2. **Exact incoming letters to which `Urk. Lehmann 593` replies (`BSB Clm 10398`, `bsb00116447`, `Collectio Camerariana` Vol. 48, n. 160–161, ff. 312r–316v):**
     - `n. 160` (f. 312r–v): Italian letter from **`Fré. Alessandro d'Ales Capuc.o`** (*alias Franciscus de Rota*) to King Frederick V of Bohemia, dated **`Ratisbona 9 Octobr. 1630`**, begging Frederick not to refuse **`"la presente figurina che le mando, secondo il consueto della mia professione"`** — the exact **`"petit pourtraict qu'il m'a envoyé"`** thanked in `Urk. Lehmann 593` verso!
     - `n. 161` (ff. 313r–316v): Companion memorandum from Alessandro d'Ales to Rusdorf (Ratisbona, Oct 1630), proposing that Frederick V convert to Catholicism or at least place his children in the hands of Emperor Ferdinand II and Catholic princes (`f. 315v`) — the exact proposal rejected by Frederick V on `Urk. Lehmann 593` recto (`"ne à permettre, que mes Enfans soyent nourris en aucune autre Religion"`).
  3. **Contemporary interlinear-glossed cipher witnesses (`BSB Clm 10375`, `bsb00116431`, Ludwig Camerarius → Rusdorf, 1627–1630):** Contains Rusdorf's own interlinear decipherments in the exact same 1627–1630 Palatine cipher, including **two direct glosses of `1274 = Capucinus`** (c.522 f.254v & c.529 f.258r), a direct interlinear gloss of **`23 = G`** (c.523 f.255r `23.78.66.99.24.32.54.39.` = `Goronio`), an unglossed Latin-context witness of **`13 = NULL`** (c.526 f.256v `24.40.56.13.107.` = `nec`), and the explicit historical note (c.522 f.254v & c.537 f.262r) that **`1274 [Capucinus]`** operated in The Hague through **`1343 [Electoris Coloniensis] 702 [Agentem]`** — i.e., **Johann van der Veecken (1582–1636)**, agent of Elector Ferdinand of Cologne at the States General in The Hague.
  4. **Contemporary interlinear-glossed cipher witnesses (`BSB Clm 10373`, `bsb00116429`, Andreas Pawel → Ludwig Camerarius, 1628–1629):** Contains Ludwig Camerarius's interlinear decipherments in the identical cipher, independently attesting the remaining letter numbers (`22=A`, `35=D`, `38=X`, `84=D`, etc.) so that **20 out of 20 (100.0%) distinct letter numbers in `Urk. Lehmann 593` are independently attested in contemporary BSB manuscripts**.

## 2. Downloaded Target Scans (Heidelberg UB, Public Domain Mark 1.0)
| File | Dimensions | Bytes | SHA-256 |
|---|---:|---:|---|
| `scans/1_vorderseite.jpg` | 1784 x 2711 | 1,118,594 | `9fd7e8de26638212f7a39a6ed8d51fdd70663915f8c448dde602b33f409a86cc` |
| `scans/2_rueckseite.jpg` | 1793 x 2699 | 914,880 | `14338bc9c53ee49250608b74a15f268dbf63f7491b6002bf2633b15ed7e1bf76` |

## 3. Exact 1627–1630 Palatine Cipher Key Structure
The Palatine Chancery cipher used across `BSB Clm 10375` (1627–1630), `BSB Clm 10373` (1628–1629), and `Urk. Lehmann 593` (Oct 1630) evolves directly from the `rusdorff1625` `4x6` layout (`A,G,N,T | B,H,O,U | C,I,P,W | D,K,Q,X | E,L,R,Y | F,M,S,Z`) with **two nulls (`30`, `39`) inserted into Block 1 (`22..47`)** and **five extra vowel homophones (`96..100`) appended after Block 3 (`72..95`)**:

| Row | Col 0 | Col 1 | Col 2 | Col 3 | Col 4 | Col 5 |
|---|---|---|---|---|---|---|
| Row 0 | **A** = 22, 48, 72, 96 | **B** = 26, 52, 76 | **C** = 31, 56, 80 | **D** = 35, 60, 84 | **E** = 40, 64, 88, 97 | **F** = 44, 68, 92 |
| Row 1 | **G** = 23, 49, 73 | **H** = 27, 53, 77 | **I** = 32, 57, 81, 98 | **K** = 36, 61, 85 | **L** = 41, 65, 89 | **M** = 45, 69, 93 |
| Row 2 | **N** = 24, 50, 74 | **O** = 28, 54, 78, 99 | **P** = 33, 58, 82 | **Q** = 37, 62, 86 | **R** = 42, 66, 90 | **S** = 46, 70, 94 |
| Row 3 | **T** = 25, 51, 75 | **U/V** = 29, 55, 79, 100 | **W** = 34, 59, 83 | **X** = 38, 63, 87 | **Y** = 43, 67, 91 | **Z** = 47, 71, 95 |

- **Nulls:** `1..21` (e.g. `6, 7, 12, 13`), `30`, `39`, and `101..115` (all verified on BSB interlinear words such as `Charnasseus` with `30`, `Zobelio` with `39`, `nec` with `13, 107`, `manifesto` with `30, 107`).
- **Elision apostrophe:** The superscript strokes on `60'` (`R2`) and `84'` (`R3`) match the clear-text French apostrophes (`m'a`, `qu'il`, `d'octobre`) in the same hand and mark elided `d'` before vowel `A` (`72`, `48`).
- **Nomenclator (~5,000 entries, alphabetical up to ~4800 with particles/function words in 4800–4999):**
  - `1274` = **`Capucin` / `Capucinus`** — **directly glossed twice** in `BSB Clm 10375` (`c.522 f.254v` and `c.529 f.258r`, right beside `1275 = Cardinalis` on `c.533 f.260r`).
  - `4931` = **`[van / de]`** — **contextually inferred** from two independent witnesses: `BSB Clm 10375 c.526 (f.256v)` (`Et tamen 2829. 4931. 2055[pace]. 4915. audire voluit`, Latin `de pace ... audire voluit`) and `lehm593` (`par les mains du Sr 4931: 4879. Veecken`).
  - `4879` = **`[der / la]`** — **contextually inferred** from two independent witnesses: `BSB Clm 10373 c.751 (f.238r)` (`postquam variae 4879. 2788[Caesareorum]. 975[minae].`, preceding a genitive plural without separate Latin gloss, paralleling `4877` before genitives `Caesaris`/`persecutionis`) and `lehm593` (`par les mains du Sr 4931: 4879. Veecken` = **Johann van der Veecken**).

### Paleographic Audit Notes (Recto Line 3 `12. ?3.` & Verso Line 1 `84'. 48`)
- **Recto line 3 right edge (`12. ?3.`):** At 6× native zoom comparing the right-margin token after `12.` against all unambiguous `1`s (`4931:`, `31.`, `41.`, `12.`, `1274.`, `18`) and `2`s (`12.`, `22.`, `72.`, `1274.`) in the same hand, every unambiguous `1` is a pure straight `/` stroke, whereas the first digit of `?3.` displays a narrow top arch curving up-right and a curved rightward base foot — visually consistent with either a cramped/hooked `13.` or a dittographic clerk slip `23.` (echoing adjacent `12.`) for intended null `13.`. Cryptographically, **`23 = G`** is directly interlinear-attested on `BSB Clm 10375 c.523 (f.255r)` (`23.78.66.99.24.32.54.39.` = `Goronio`), which rules out an impossible trailing `G` (`D'ALESG Capucin`), while **`13 = NULL`** is witnessed in unglossed Latin context on `BSB Clm 10375 c.526 (f.256v)` (`24.40.56.13.107.` = `nec`), matching the paired nulls `12. 13.` before `1274` and `12. 7. 6.` in `R3`.
- **Verso line 1 right margin (`84'. 48`):** No ink dot is visible after `48` at the right paper edge before the line break to `12. 7. 6. 41. 64. 47.`.

## 4. Exact Verbatim Ciphertext, Raw Decode & Attestation Split
Programmatically verified by `replay_cat858.py` (see `key_cat858.tsv`, zero `0`-occurrence entries):
- **Total raw tokens in `Urk. Lehmann 593`:** `34` (`26` letter tokens + `5` nulls + `3` 4-digit nomenclator codes).
- **Active key entries in `Urk. Lehmann 593`:** **`27` = `5` attested `>= 2x` + `22` singletons (`1x`)**.
- **Out-of-sample independent BSB verification:** **`20 / 20` (100.0%)** distinct letter numbers + `1274 = Capucinus` (2×) verified across **`25 / 25` interlinear-glossed BSB words (`183` tokens, 100.0% exact match)** in `BSB Clm 10375` and `BSB Clm 10373`, plus **`1` unglossed Latin-context BSB witness (`Clm 10375 c.526`, `5` tokens, `24.40.56.13.107.` = `nec`)** attesting null `13` (`26` total words / `188` tokens, 100.0% exact).

| Run | Verbatim Raw Ink Ciphertext | Raw Unedited Decode | Normalized French Reading |
|---|---|---|---|
| Recto Run 1 | `4931: 4879. 29. 40. 64. 31. 36. 97. 24.` | `[van/de] [der/la] UEECKEN` | `[van der] Veecken` (Johann van der Veecken) |
| Recto Run 2 | `22. 41. 64. 38. 48. 74. 35. 64. 66. 60'. 72. 65. 40. 46. 12. 13. 1274.` | `ALEXANDERD'ALES Capucin` | `Alexander d'Ales Capucin` |
| Verso Run 3 | `84'. 48 12. 7. 6. 41. 64. 47.` | `D'ALEZ` | `d'Alez` |

## 5. Complete Deciphered Text & English Translation

### Deciphered French Text (Clear Text + Decoded Cipher in Brackets)
> `1630. / Monsr de Rustorff`
>
> `J'ay receu par les mains du Sr [van/de] [der/la] [Veecken] les lettres que m'a escrites le Sr [Alexander d'Ales] [Capucin] lequel partant vous salueréz de ma part, et luy diréz que j'ay veu fort volontiers la prompte volonté qu'il tesmoigne porter à l'avancement du bien et accommodement de mes affaires; le priant en suite de ses offres, de faire et contribuer ses bons offices envers l'Empereur, et par tout où il les jugera utiles, et necessaires, pour faciliter ma restitution, ce qui servira grandement au restablissemt de la paix en l'Empire, et au soulagement d'un nombre infini d'ames innocentes qui brament apres icelle, et par ce moyen il s'obligera avec moy touts ceux qui desirent la tranquillité publiq; Mais quant aux voyes qu'il propose, pr parvenir à madite restitution il peut bien considerer luy mesme, que tant plus le Ciel est eslevé par dessus la terre, tant plus se doit preferer le salut de l'ame, et le spirituel, à tous biens terriens, et à toute prosperité temporele; ainsi que je suis tout entierement resolu de faire, sans me laisser induire à aucune chose contraire, ne à permettre, que mes Enfans soyent nourris en aucune autre Religion, qu'en celle en laquelle ils ont esté jusques icy fidelement instruits, et que je tien en ma conscience estre vrayement orthodoxe et la meilleure; Et puis que dés le commencement de ces troubles, sa Mté. Impl.e asseura iterativement tous les Estats de l'Empire, qu'elle ne vouloit en façon quelconque mesler la Religion avec les affaires dont il s'agit, ne inquieter persone en sa conscience, j'espere qu'elle demeurera en ces mesmes termes, et que son intention ne sera pas, d'exiger de moy aucune chose contre ma conscience; Pour le reste, je m'accommoderay à tout ce qui sera trouvé raisonable, juste, practicable et possible; Vous remercierez pareillement le dit Sr [d'Alez] du petit pourtraict qu'il m'a envoyé; et prendréz en vostre particulier toute certitude, de ma bonne volonté, de laquelle je prie le Createur vous avoir et maintenir en sa souveraine protection: donné à la Haije, le 28/18 d'octobre 1630.`
>
> `Frideric`

### English Summary / Translation
Writing from The Hague on 18/28 October 1630, Frederick V informs his envoy Johann Joachim von Rusdorf (then at the Diet of Regensburg) that he has received, through the hands of **Sieur [van der] Veecken** (Johann van der Veecken, the Elector of Cologne's agent in The Hague), the letters written to him by **Sieur Alexander d'Ales, Capuchin** (Father Alessandro d'Ales, dated Regensburg 9 October 1630, preserved in `BSB Clm 10398`, ff. 312–316). Frederick instructs Rusdorf to greet d'Ales on his behalf, thank him for his good offices with the Emperor toward Frederick's restitution, and firmly reject the conversion terms d'Ales had proposed: salvation of the soul stands as far above worldly goods as heaven above earth, and Frederick will never allow himself to be induced to act against his conscience nor permit his children to be raised in any religion other than the Reformed faith in which they have been instructed. Finally, on the verso, Frederick asks Rusdorf likewise to thank **the said Sieur d'Alez** for the **small devotional picture/portrait (`petit pourtraict`, corresponding to `"la presente figurina"` in `Clm 10398` f. 312v)** he sent.

## 6. Reproducibility & Attribution
- `python replay_cat858.py` — verifies Heidelberg scan SHA-256s (mirror-safe when `scans/` is absent), tests all 25 interlinear-glossed BSB words (183 tokens) + 1 unglossed Latin-context BSB witness (5 tokens, 100.0% exact), decodes `R1`/`R2`/`R3`, and verifies `key_cat858.tsv` read-only by default (pass `--write` to regenerate).
- `python verify_cat858.py` — standalone read-only verifier checking all required files, `0` control chars, JSON/TSV/replay parity, zero `0`-occurrence key entries, scan digests, `blocked_sources.json`, and scoped MIT `LICENSE`.
- **Attribution & License:** Original transcriptions, decipherment, scripts, verification data, and report by **Google Gemini (via Google Antigravity)**, released under the scoped **MIT License** (`LICENSE`); underlying Heidelberg UB and BSB Munich scans are Public Domain Mark 1.0 / CC0.
