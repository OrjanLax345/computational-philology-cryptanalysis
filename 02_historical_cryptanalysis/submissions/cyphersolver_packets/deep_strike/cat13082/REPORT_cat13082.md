# Philological & Cryptanalytic Report — Catalogue #13082 (Orgesch Heidelberg Cryptograms, May–June 1921)

## 1. Archival Identification & Full-File Prior-Art Audit

- **Catalogue ID:** `#13082`
- **Repository & Shelfmark:** Landesarchiv Baden-Württemberg, Generallandesarchiv Karlsruhe, **`309 Nr. 6146`** (Staatsanwaltschaft Mosbach, Vorsignatur `D1 1738/21`, 1921; 230 digital scans; permalink `http://www.landesarchiv-bw.de/plink/?f=4-1105361`).
- **Historical Context:** Investigation by the Mosbach and Heidelberg prosecutors into the Baden-Nord staff headquarters (*Stabsleitung*) of the *Organisation Escherich* (Orgesch) in Heidelberg — headed by former Captain **Erich Damm** (*Hauptmann a.D.*) and the brothers **Robert Kessler** (*Leutnant a.D.*, resident at Hauptstraße 31, Heidelberg) and **Albrecht Kessler** (*Leutnant a.D.*, resident at Neuenheimerlandstraße 68, Heidelberg) — in May–June 1921 during the weeks preceding the formal dissolution of the Orgesch under Allied disarmament ultimatums.
- **Cover Address (*Deckadresse*):** All four target cryptograms (`#008`–`#011`) were mailed to **`Herrn Philipp Klar, Heidelberg, Hauptstr. 31`**. The Heidelberg criminal police report (`#004`–`#005`, 4 June 1921) records that Damm and the Kessler brothers used the soapmaker (*Seifensieder*) Philipp Klar at Hauptstraße 31 as an unwitting double-envelope mail drop after Fräulein Scherrer at Neuenheimerlandstraße 68 ended the practice.
- **Full 230-Scan Sweep (`#001`–`#230`):**
  - Prior vetting (`catalogue.json`, `vetting.key_in_volume`, 27 Dec 2026, `dbourdeau with Claude (Opus 5.6)`) already noted the key sentence **`DER MAI IST GEKOMMEN`** in the prosecutors' file and confirmed it opens the messages, while no reading was kept and 96 of the 230 scans (`#135`–`#230`) remained unchecked for a contemporary decipherment.
  - All 230 scans were inspected via contact sheets, and full-resolution audits were performed on `#002`–`#006` (arrest and raid reports), `#008`–`#011` (the four target cryptograms), `#013` and `#016`–`#017` (prosecutor correspondence), `#070`–`#074` (fifth cryptogram `Chi. 278`, its contemporary decipherment `#071`, and follow-up police reports on Oberst Thierry), `#147`–`#155` (the Badisches Oberlandesgericht Strafsenat rulings of 28 June and 2 July 1921 on Tautphoeus/Wins and Damm/Robert Kessler), `#185`–`#187` and `#197`–`#198` (*Volkszeitung* clippings of 29–30 July 1921 covering the Orgesch affair and Landtag debate), and `#200`–`#217` (official *Verhandlungen des Badischen Landtags*, 83. Sitzung, 29 July 1921, pp. 2403–2467).
  - **Finding:** Neither the appellate court rulings nor the newspaper articles nor the parliamentary transcript quote, decipher, or paraphrase any of `#008`–`#011`. They note only generically that the defendants used *"Geheimschrift, Geheimzeichen und Deckadressen"* (`#151`) and *"chiffrierte Briefe"* (`#186`, `#214`). Only `#070` (`Chi. 278`, 7 June 1921) has a contemporary decipherment in the file (`#071`, `Abschrift!`).
  - **External Print / Catalogue Sweep:** No record in DECODE, Cryptiana, `cyphersolver` targets/issues/PRs, or online print editions of `#008`–`#011` was found.

## 2. Cipher Mechanism & Key-Rotation Evidence

- **System:** Width-17 ascending alphabetical columnar transposition (standard ties left-to-right).
  - Key sentence: **`DER MAI IST GEKOMMEN`** (`DERMAIISTGEKOMMEN`, 17 letters)
  - Column readout ranks (1-based, verified directly on `#071`):
    `D(2) E(3) R(15) M(10) A(1) I(7) I(8) S(16) T(17) G(6) E(4) K(9) O(14) M(11) M(12) E(5) N(13)`
  - 0-based readout order: `[4, 0, 1, 10, 15, 9, 5, 6, 11, 3, 13, 14, 16, 12, 2, 7, 8]`
- **Bottom Pencil Note on `#010`:** A contemporary investigator's pencil note at the foot of scan `#010` records the Orgesch key-sentence rotation:
  - Active since 1 March 1921 (`seit 1. 3. 21 so`): `"Ich hab mich ergeben"` and `"der Mai ist gekommen"` (both 17 letters).
  - Earlier (`früher`): `"Deutschland über alles"` and `"Freiheit die ich meine" (nur Anfang)`.
- **Independent Confirmation on `#009`:** Pencil column markers `1|` through `17|` and long division (`258 / 17 = 15`, remainder `3`) are penciled directly on `#009` by the 1921 investigators, confirming width 17 on the target sheets themselves.

## 3. Bare-Ink Visual Audit & Mechanical Decryption of `#008`–`#011`

Every contested or slightly smudged glyph across all four target cryptograms was inspected at 4x zoom directly from the native-resolution archive scans (`2664x2203` JPEG). All bare-ink slips are retained verbatim in the raw transcriptions and logged with exact group, character, and plaintext coordinates.

### 3.1 Scan `#008` (`Chi. 196`, dated `1/6`, postmark `Mannheim 2. 6. 21 4-5 N`)
- **Length:** `196` letters (`39 × 5 + 1`, matches header `Chi. 196`).
- **Verbatim lines:**
```text
uslsd, ngrfü, ncchr, idgen, evceh, tscse
rüieh, rfhbg, asege, tzibr, ighni, unhtc
nüneg, iistn, eevue, szfge, hdrse, nafäe
untüf, ibnsz, euath, ehtne, eeafi, ifrhr
unios, dunoe, sfucl, zecce, nnete, zrsvn
üssae, epnna, ilche, bwbwr, eneli, rgdrh
nnjer, iefer, aldge, t.
```
- **Raw unedited decryption:**
```text
chi hundertfünf nicht leserlich für oberschlesien bisher nichts verfügbsr sind sendungen an aufgegebene adressen uhterwegs fragezeicnen überzählige polizeiwaffen die uns zur verfügung standen scheinen jetzt auch vernichtet
```
- **Bare-ink slips & ink self-correction:**
  1. `ct[152]` (group 31 `üssae`, char 3): clearly typed `s` instead of QWERTZ neighbor `a` -> `pt[63]` gives `verfügbsr` (`verfügbar`).
  2. `ct[52:54]` (group 11 `ighni`, chars 3–4): clearly typed `hn` instead of `nh` (adjacent rows 6–7 in rank-5 column `E`, 1-based column 16) -> a single 2-letter swap produces both `pt[100]` `uhterwegs` (`unterwegs`) and `pt[117]` `fragezeicnen` (`fragezeichen`).
  3. `ct[177]` (group 36 `rgdrh`, char 3): `d` overstruck cleanly over `a` on the sheet, confirming the typist caught that error (`adressen`).
- **Metrics:** `24/27` (`88.9%`) exact unmodified received whole words; `193/196` (`98.5%`) exact received letters.
- **Cleaned German:** *« Chi hundertfünf nicht leserlich. Für Oberschlesien bisher nichts verfügbar. Sind Sendungen an aufgegebene Adressen unterwegs? Überzählige Polizeiwaffen, die uns zur Verfügung standen, scheinen jetzt auch vernichtet. »*
- **English:** *"Cipher [message] 105 illegible. Nothing available for Upper Silesia so far. Are shipments to the given addresses on the way? Surplus police weapons that were at our disposal now also appear destroyed."*

### 3.2 Scan `#009` (`Chi: 258`, dated `25.V.21.`)
- **Length:** `258` letters (`51 × 5 + 3`, matches header `Chi: 258`).
- **Verbatim lines (taking the interlinear replacement `oawhn,` in place of the slashed-out `corte, oawl`):**
```text
lsrht, tsieu, iibeh, mtses, ndlnr, ldikt,
loetr, tdoid, teego, eewgn, ngaml, bemri,
crieo, ihlpg, veirg, lerne, eihmf, gflek,
seiek, lwmbv, hleee, micnu, eease, nivrz,
ueevn, bdnue, isiin, hmgte, corte, oawhn,
mssnc, leggu, tsgdr, etevh, diesn, etloa,
ltsrb, gudou, elete, siioa, ardng, tttmf,
niena, snerz, lrnre, mnnhd, nsnrt, rucif,
inreu, gidki, pnheu, rdh.
```
- **Raw unedited decryption:**
```text
moeglicherweise ist entsendung von verstaerkungen nach oberschlesien baldigst notwendig dreihundert mark handgeld dort sbstimmungspolizei verpflegung und loehnung bitte vertraulich feststellen wieviel mitglieder hierfuer im dortigen bezirk in frage kommem und schnellstens hierher mitteilen
```
- **Bare-ink slips & physical corrections on sheet:**
  1. `ct[6]` (group 2 `tsieu`, char 2): clearly typed `s` instead of QWERTZ neighbor `a` -> `pt[106]` gives `sbstimmungspolizei` (`abstimmungspolizei`).
  2. `ct[105]` (group 22 `micnu`, char 1): clearly typed `m` instead of QWERTZ neighbor `n` -> `pt[226]` gives `kommem` (`kommen`).
  3. Line 5 physical correction: the typist duplicated `corte,` and started `oawl`, then struck both out with typewriter slashes (`/`) and typed `oawhn,` interlinearly directly above, correcting char 2 in dark ink to `a` (decodes to `o, a, w, h, n` in `loehnung`, `vertraulich`, `wieviel`, `hierfuer`, `dortigen`).
  4. Group 19 (`seiek`): `s` and `e` are partly covered by the archival binding cord; the lower strokes are visible and match `schnellstens` and `hierher`.
- **Metrics:** `31/33` (`93.9%`) exact unmodified received whole words; `256/258` (`99.2%`) exact received letters.
- **Cleaned German:** *« Möglicherweise ist Entsendung von Verstärkungen nach Oberschlesien baldigst notwendig. Dreihundert Mark Handgeld, dort Abstimmungspolizei, Verpflegung und Löhnung. Bitte vertraulich feststellen, wieviel Mitglieder hierfür im dortigen Bezirk in Frage kommen, und schnellstens hierher mitteilen. »*
- **English:** *"Dispatch of reinforcements to Upper Silesia is possibly necessary very soon. Three hundred Marks bounty, plebiscite police there, rations and pay. Please ascertain confidentially how many members in your district come into consideration for this, and report here as quickly as possible."*

### 3.3 Scan `#010` (`Chi: 105.`, dated `31.V.`, postmark `Oberschefflenz 2. 6. 21 8-9 V`) — Defective 95-Character Witness & Exact Gap Analysis
- **Length:** `95` typed letters (`19 × 5`, 10 letters short of header `Chi: 105.`, ending in a comma `drbbh,` rather than a period, followed by a large handwritten `§` sign).
- **Verbatim lines (kept strictly unmodified):**
```text
Taned, thsta, gllao, sbrie, aerrs,
vitge, isdvt, eetmb, ehzna, evuui,
ngsau, mgkef, nmnet, ehnss, mhtor,
runee, uernn, eercn, drbbh,
```
- **Raw 95-character unedited decryption (misaligned):**
```text
hlngttenngivtknrnsaesaehndeeuoeesstoeanezeriaurftvsasuuetnebseirneimgbemdmarbdrnumhthlrrgtbechv
```
- **Why `#010` failed to read in 1921 (and exact gap recovery):**
  - Testing every single insertion of `10` placeholder characters (`.`) across positions `0..95` under `DERMAIISTGEKOMMEN` (`L = 105 = 17 × 6 + 3`) yields one unique coherent German reading at **exact index `50`** — the exact line break between line 2 group 10 (`evuui,`) and line 3 group 11 (`ngsau,`):
```text
hau.tmann da.m seit son.abend ve.haftet se.ne vertr.tung habe .eh ueber.ommen grund zur bes.rgnis liegt nicht v.r kessler
```
  - The 10 omitted ciphertext positions `ct[50:60]` correspond to all 6 letters of rank-9 column `K` (col 12, `mrenoo`) plus the first 4 letters of rank-10 column `M` (col 4, `pniing`), forming two exact five-letter groups **`mreno, opnii,`**.
  - Re-encrypting the 105-letter German text `hauptmanndammseitsonnabendverhaftetseinevertretunghabeichuebernommengrundzurbesorgnisliegtnichtvorkessler` and dropping `ct[50:60]` matches **`94/95` (`98.9%`)** of the typed characters on scan `#010` verbatim. The sole remaining discrepancy is `ct[3]` (group 1 `Taned`, char 4), clearly typed `e` on bare ink instead of `c` (`.eh` for `ich`).
  - **Cross-message confirmation:** Scan `#008` (`Chi. 196`, dated `1/6`, one day after `#010`'s `31.V.`) opens with **"Chi hundertfünf nicht leserlich"**, directly confirming that the two dropped groups prevented the 1921 recipient from reading `Chi: 105`.
  - **Historical confirmation:** Scan `#002` (prosecutor's memo, 6 June 1921) confirms Hauptmann Erich Damm was detained in the Mosbach jail in late May 1921 (Saturday 28 May 1921).
- **Metrics (under separate index-50 gap alignment, raw witness unmodified):** `7/17` (`41.2%`) intact unmodified whole words (`seit`, `habe`, `grund`, `zur`, `liegt`, `nicht`, `kessler`), `9/17` single-dot gap words, `1/17` gap+slip word (`.eh`); `94/95` (`98.9%`) typed chars matching.
- **Cleaned German (under index-50 gap alignment):** *« Hauptmann Damm seit Sonnabend verhaftet. Seine Vertretung habe ich übernommen. Grund zur Besorgnis liegt nicht vor. Kessler. »*
- **English (under index-50 gap alignment):** *"Captain Damm arrested since Saturday. I have taken over his duties. There is no cause for concern. Kessler."*

### 3.4 Scan `#011` (`Chi 114.`, dated `2. 6. 21.`, postmark `Adelsheim 2. 6. 21 4-5 N`, `Postkarte`)
- **Length:** `114` letters (`22 × 5 + 4`, matches header `Chi 114.`).
- **Verbatim lines:**
```text
ifsrn rhlaa rcrme lhthd
mssiz janng srwnr eetst
atfol enete ltnir ectde
unwat kieng lnmzg eaget
etnas uolhu etfiw mieee
mnlrb crebz oihm.
```
- **Raw unedited decryption:**
```text
lei wittmer selgental waffen beschlagnahmt soll zeitungsartikrl trotzdem erscheinen bis jetzt wurde er nicht aufgenommen herrmann
```
- **Bare-ink slips:**
  1. `ct[7]` (group 2 `rhlaa`, char 3): clearly typed `l` instead of `b` -> `pt[0]` gives `lei` (`bei`).
  2. `ct[3]` (group 1 `ifsrn`, char 4): clearly typed `r` instead of QWERTZ neighbor `e` -> `pt[55]` gives `zeitungsartikrl` (`zeitungsartikel`).
- **Historical corroboration in file:** *Volkszeitung* (`#186`, 29 July 1921) reports the major Orgesch arms seizure at **Gut Seligenthal** (`Selgental`) near Osterburken (immediately adjacent to Adelsheim), and Abg. Strobel's Landtag speech (`#207`, p. 2427) explicitly names **Wittmer** alongside Damm.
- **Metrics:** `14/16` (`87.5%`) exact unmodified received whole words; `112/114` (`98.2%`) exact received letters.
- **Cleaned German:** *« Bei Wittmer Selgental Waffen beschlagnahmt. Soll Zeitungsartikel trotzdem erscheinen? Bis jetzt wurde er nicht aufgenommen. Herrmann. »*
- **English:** *"Weapons seized at Wittmer's [estate] Seligenthal. Should the newspaper article appear anyway? Up to now it has not been accepted [for publication]. Herrmann."*

## 4. Contemporary Control Witness (`#070` / `#071`, Already Deciphered in File)

Scan `#070` (`Chi. 278`, `7. VI.`) is accompanied by scan `#071` (`Abschrift!`), a contemporary 1921 decipherment written into a 17-column grid headed `DERMAIISTGEKOMMEN` with ranks `2 3 15 10 1 7 8 16 17 6 4 9 14 11 12 5 13`. The grid contains `16 × 17 + 6 = 278` letters (signed `albrecht`, Albrecht Kessler). Inspection of `#070` at 3x zoom shows that row 10 group 1 (`etlhnd`) contains 6 jammed letters (accounting for all 278 characters even though the typist's arithmetic at the foot of `#070` types `54 + 5=277:17=16`, totaling `277`), and `#071` row 13 col 15 annotates `(e)` directly beneath `d` (matching `umefa` on `#070`). Because `#070` was already deciphered in 1921, it is segregated strictly as a mechanical control witness and excluded from all new reading totals.
