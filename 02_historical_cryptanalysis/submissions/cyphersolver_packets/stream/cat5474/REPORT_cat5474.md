# Catalogue #5474 — Weiden to Mitterteich Postcard Cipher (HCPortal 1064, 20 May 1918)

**Verdict:** `FULL_BREAK` (all 9 cipher groups / 63 core characters forward re-encrypted `63/63 = 100.0%`: `62/63` base `FORWARD_ENC` matches plus `1` explicitly logged visual allograph `C8#4 l -> l_bent`; polyphonic `{t, h, l} -> v` collapse, Oberpfalz phonetic spellings, and edge-clipped `C3` tail explicitly documented)  
**License:** MIT License (see `LICENSE`)  
**Source:** Historic Ciphers Portal 1064, Tobias Schrödel collection (`cpc_1918--_DE_Weiden-in-der-Oberpfalz_DE_Mitterteich_`).  
**Attribution:** Analysis prepared with assistance from Google Gemini (via Google Antigravity).

## 1. Plaintext Solution & Postal Context

This 20 May 1918 postcard from **Weiden (Oberpfalz)** to **Fräulein Betty Kögner** (*"Liebe Babet"*) in **Mitterteich** embeds 9 enciphered words/phrases (`63` core characters) in plain German text. Once the dotted-circle `⊙` (`d`, contrasting empty oval `0 = o`), stem-hook `1_b` (`b`), leading cursive loop `w_loop` (`w`), and two-word run-on `ansie` (`an sie`) are separated at 3x–4x native resolution (`3469x2298`), every single group decodes cleanly into idiomatic Oberpfalz German matching both postmark towns and the sender's network:

- **Picture side (`180 deg` cipher block):**
  - `C1` (`3 + v . + v 4 2 4`) = **`mit ihrer`**
  - `C2` (`1_b 2 5 5 2 4 2 -`) = **`besseren`**
  - `C3` (`v 6̈ v ɔ̇ 5 v 2 , 2`) = **`Hälfste, e[...]`** *(dialectal/slip for standard German Hälfte; right edge overlaps green clover leaf at glued envelope edge)*
  - `Viele` + `C4` (`8 4 ẍ 5 2`) + `C5` (`6 - 5 + 2 .`) = **`Viele Grüse an sie.`** *(classic idiom "mit ihrer besseren Hälfte — Viele Grüße an sie.")*
- **Picture side (upright bottom + `90 deg CW` right margin):**
  - `Dan laßen wir` + `C6a` (`3 + v v 2 4 v 2 + 8 :`) = **`Dan laßen wir Mitterteig:`** *(Oberpfalz phonetic Mitterteich — destination postmark town)*
  - `und` + `C6b` (`w_loop 2 + ⊙ 2 - .`) = **`und Weiden.`** *(origin postmark town)*
  - `!` + `C8` (`v 0 8 l_bent 2 1_b 2 -`) = **`hogleben!`** *(Oberpfalz phonetic hochleben)*
- **Address side (`180 deg` upper-left message block):**
  - `Von` + `C7` (`6 - v 0 -`) + `habe ich auch eine Karte bekommen` = **`Von Anton habe ich auch eine Karte bekommen`**

## 2. Prior Work Transparency

An external open-source note (`JOPPA5/hcsolve/main/ciphers/hcp-1064/SOLUTION.md`, dated 2026-11-03) lists this card as `PARTIAL (not solved)` with no key found. This packet recovers all 9 cipher groups independently from the unconverted `3469x2298` scans, providing a `63/63` deterministic forward replay.

## 3. Postal Metadata (Verified on Unconverted `3469x2298` Scans)

- **Handwritten date:** `20/5-18.` directly on the left message block of `adr-orig.jpg`.
- **Postmark:** `WEIDEN (Opf.) 2` (green Bayern stamp), `20 May 1918`.
- **Addressee:** *Fräulein Betty Kögner, bei Herrn Zehendner, in Mitterteich, Bahnhofstraße*.
- **Stock numbering:** Printed `255` at bottom-right of `adr-orig.jpg` is postcard stock numbering (same grey sans-serif print as `HWB`, `SER. 1469`, `Import`), not a handwritten house number.
- **Salutation:** *Liebe Babet*.

## 4. Cipher Key & Attestation Split (`cat5474_key.tsv`)

All `19` attested `(symbol, plaintext_value)` rows cover `63` core characters (`12` rows attested `>=2x`, `7` singleton `1x` rows, `0` unattested rows):

| Tier | Count | Pairs (`symbol -> value` [n]) |
|---|---:|---|
| Attested `>=2x` | 12 | `2->e` [14], `+->i` [6], `-->n` [6], `v->t` [6], `4->r` [5], `5->s` [5], `8->g` [3], `v->h` [3], `6->a` [2], `0->o` [2], `3->m` [2], `1_b->b` [2] |
| Singleton `1x` | 7 | `v->l` [1, C3#3], `l_bent->l` [1, C8#4], `6̈->ä` [1, C3#2], `ẍ->ü` [1, C4#3], `ɔ̇->f` [1, C3#4], `⊙->d` [1, C6b#4], `w_loop->w` [1, C6b#1] |

**Key paleographic distinctions & honest caveats:**
- **Dotted vs empty circle:** `⊙` (`d` in `Weiden`, `C6b#4`) carries a prominent central dot, directly contrasting empty oval `0` (`o` in `Anton`, `C7#4`, and `hogleben`, `C8#2`).
- **Stem-hook `1_b` (`b`):** Both `C2#1` (`besseren`) and `C8#6` (`hogleben`) share a vertical stem with a right-going horizontal/curved arm, visually distinct from `v`.
- **Many-to-one `v` collapse:** Sharp V/checkmark `v` encodes `t` (6x), `h` (3x), and `l` (1x at `C3#3`). At `C8#4` (`hogleben`), `l` appears as a visibly bent/u-shaped stroke (`l_bent`), recorded separately rather than merged.
- **Oberpfalz phonetics & clerk variation:** `Mitterteig` (*Mitterteich*), `hogleben` (*hochleben*), `Grüse` (*Grüße*), and `Hälfste` (*Hälfte*). `C3` ends in `, 2` (`e`) overlapping the green clover leaf beside the glued envelope edge.

## 5. Reproduction & Source File Digests

Run `python -B replay_cat5474.py` and `python -B verify_cat5474.py`. Raw postcard scans are excluded from the archive mirror and verified locally against the SHA-256 digests below.

| Local Source File | Bytes | Dimensions | SHA-256 |
|---|---:|---:|---|
| `pic-orig.jpg` | 1158594 | 3469x2298 | `c6b8652a454f76f301450ca966f0276c7b7dbc03310871a0b0ce9131d38042cc` |
| `adr-orig.jpg` | 1062844 | 3469x2298 | `cc51dfe467f656dcf6f3bb05ab2005325bea26c4544202447c896059c5e3672e` |
| `pic-large.jpg` | 166921 | 1024x678 | `c98d3fa19983979a103e59bcf4a83b5ef14a140b8a8a456432e21da80d321f91` |
| `adr-large.jpg` | 143870 | 1024x678 | `a7089541f942f249bd01e15fd3b375affd16ff580118ad687632951cb7927391` |
