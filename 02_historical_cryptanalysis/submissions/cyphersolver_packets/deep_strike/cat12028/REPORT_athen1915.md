# targets/athen1915 (Catalogue 12028): Decoding Five Unpublished Roll 854 Athens Telegrams in the Mackensen Satzbuch

## Executive Summary

**Verdict: `DECODED`** — Five unpublished German General Staff (Abteilung III b / Nachrichtenoffizier Berlin) code telegrams forwarded via the Admiralstab der Marine (Dezernat B 3) to the German military attaché at Athens between 11 November 1915 and 6 January 1916 (NARA RG 242, T1022, Roll 854, frames `310–312`, `438–439`, `447–448`, `475`, and `488`).

All five telegrams use the **Athens variant (`Punkt = 25742`)** of the **Yellow "Mackensen" Satzbuch** (reconstructed and published by George Lasry on The WWI Cipher Repository, [satzbuch-mackensen](https://ww1ciphers.com/chapter/satzbuch-mackensen)) combined with an embedded **12-pair self-reciprocal alphabetical involution cipher** ([satzbuch-mackensen-letter-groups](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups)). None of these five Roll 854 telegrams appears among the five Athens telegrams published on `ww1ciphers.com` ([x-sb-punkt-25742-athen](https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen)), which all come from Rolls 694 and 695 (`r.694 ff.1025, 1054, 1059, 1075–1076; r.695 f.0076`).

### Key Findings

1. **Full Corpus Recovery Including Continuation and Collation Sheets:** Neighboring-frame inspection across Roll 854 established that frame `310` is a partially covered first view whose full sheet 1 is frame `311` and whose continuation plus complete `vergl.` collation repeat is frame `312`; frame `439` is the numeric `zahlenvergleich` for frame `438`; and frame `448` is the verso `qe-` letter-group collation repeat for frame `447` (correcting the front's `gehekf` prefix typo to `qehekf` = `kohl`). All **9 full-resolution NARA TIFF frames** were visually verified at native ink resolution.
2. **Exact Mackensen GLIPA Decoding (`323/367` = `88.0%` Exact Published Lookups):** Exhaustive sweep of all `5! = 120` intra-group digit permutations confirms the cyclic rotation `DEABC` (`GLIPA -> PAGLI`, Athens page `d4 d5 d1`, line `d2 d3`) at `z = +9.91` (`88.0%` exact hits vs. `4.4%` identity). Including `2/2` 4-digit supplement signs (`1518 = 081-51`, `1528 = 081-52`) and `2` documented raw-ink adjacent-digit clerk transposition slips (`88513 -> 88531 = ist`; `21438 -> 21348 = sofort`), **327/369 (`88.6%`)** numeric codegroups map directly to published `ww1ciphers.com` entries, while the remaining **42/367 (`11.4%`, `38` unique)** fall on valid Mackensen pages whose specific lines are absent from the partial published reconstruction and are tightly bracketed alphabetically.
3. **New Athens Page Mappings Beyond `ww1ciphers.com` Table 3:**
   - **`Athens 416 = Bukarest 414`** (`68841 -> 414-88 = Pass-`, attested `3x` in `Nachrichtenstelle Pass-Quelle`, `athen1915-03..05`).
   - **`Athens 533 = Bukarest 538`** (`38453 -> 538-84 = übrig`, exact published entry in `athen1915-02`; also `36553 -> 538-65 [überwachen?]` and `30753 -> 538-07 [überlassen?]`).
   - **Geographical A-Pages `Athens 685 = Bukarest 682` and `Athens 688 = Bukarest 683`:** `54868` (`682-48 [Albani-?]`), `56268` (`682-62 [Alexandrien?]`), `83968` (`683-39 [asiatisch?]`), `89668` (`683-96 [Athen?]`).
4. **Complete 12-Pair Letter Involution Key (`42/42` Ink-Verified Tokens; 2 Pairs New Beyond `ww1ciphers.com`):** All `42` embedded letter tokens (`38` distinct; unprefixed on 11 Nov 1915, `qe-` prefixed from Dec 1915) round-trip deterministically. While `ww1ciphers.com` lists `10` pairs for Athens/Galatz (`a-u, c-g, d-m, e-o, f-l, h-k, i-y, n-t, p-w, r-s`), these Roll 854 scans additionally attest **`b <-> z`** in both directions (`2x b->z`, `5x z->b` ink: `uzrefan -> absolut`, `qezamsad -> budrum`, `qehsytcz -> kringb`, `qetez`/`tez -> nob`, `qedosbutyr -> merzanis`, `qegurnoffesybe -> castellorizo`) and **`j -> v`** (`4x` ink: `utnyjusy -> antivari`, `qehujufu -> kavala` ×3). Furthermore, `tez` (`athen1915-01`) and `qetez` (`athen1915-02`) both decode to `nob` = **N.O.B.** (*Nachrichtenoffizier Berlin*), matching the codebook signature `92939 36169` in `athen1915-04` and `athen1915-05`.

## Primary NARA Roll 854 Scans Verified (SHA-256)

| File | Frame | Date | Bytes | SHA-256 | Role |
| --- | ---: | --- | ---: | --- | --- |
| `T1022-0854-00310.tif` | 310 | 1915-11-11 | `35910478` | `2e996816688189affdbb6ef208c0dbbb382e47c2b9b23a5d8013448b62d986b1` | `athen1915-01` top half (overlaid by clear slip; full sheet on f.311) |
| `T1022-0854-00311.tif` | 311 | 1915-11-11 | `35910478` | `d227edf1f5769224ac726a4556ff40a130e462dc50b6edcbc8ae0a7d6e425e3f` | `athen1915-01` complete sheet 1 (file B 21444) |
| `T1022-0854-00312.tif` | 312 | 1915-11-11 | `35910478` | `d03838141f8153761c04ed4331210a4d22319be74d19782f9ead1452bcd4f9fe` | `athen1915-01` sheet 2 continuation + full `vergl.` collation repeat |
| `T1022-0854-00438.tif` | 438 | 1915-12-12 | `35910478` | `12b2f6f9dd9ea0ccad26a929e925179dd1b21310dafcf32061eb0db6805bc19e` | `athen1915-02` complete telegram (file B 24219) |
| `T1022-0854-00439.tif` | 439 | 1915-12-12 | `35788750` | `b158761aaa359332a1ab7e5f293589d54b2f818c6f29b9d73a7e9447b9f54953` | `athen1915-02` numeric `zahlenvergleich` collation repeat |
| `T1022-0854-00447.tif` | 447 | 1915-12-14 | `35423558` | `86cd1d63f44ed02dc96006972e605aff69f66dd99d7a68231ff64d67045430bf` | `athen1915-03` complete telegram + `zahlenvergleichung` (file B 24389) |
| `T1022-0854-00448.tif` | 448 | 1915-12-14 | `35910478` | `35dc8c69063f88af0af26d8703ba81e73f00325d6a060e69cfa838399557c3d2` | `athen1915-03` verso `qe-` collation repeat (`qehekf`) |
| `T1022-0854-00475.tif` | 475 | 1915-12-29 | `34084542` | `c6c98277fe80e1970832353d9ae14635a34d04aa8b301eea4e44815f4b93e5b4` | `athen1915-04` complete telegram + `vergleichung` (file B 25449) |
| `T1022-0854-00488.tif` | 488 | 1916-01-06 | `37371222` | `357190c48f01d53b7e97c7b6d05954cc1e9d1ca4b2665330754d0db33af0fe1e` | `athen1915-05` complete telegram (file B 414) |

## Corpus Statistics & Attestation Split

| Message ID | Date | Roll 854 Frames | File Ref | 5-Digit Exact | 4-Digit Supp. | Clerk Slips | Unpublished Lines | Involution Tokens |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| `athen1915-01` | 1915-11-11 | 310–312 | B 21444 | `95/106` (89.6%) | 2 | 1 | 10 | 13 |
| `athen1915-02` | 1915-12-12 | 438–439 | B 24219 | `63/77` (81.8%) | 0 | 0 | 14 | 14 |
| `athen1915-03` | 1915-12-14 | 447–448 | B 24389 | `64/73` (87.7%) | 0 | 1 | 8 | 11 |
| `athen1915-04` | 1915-12-29 | 475 | B 25449 | `35/36` (97.2%) | 0 | 0 | 1 | 0 |
| `athen1915-05` | 1916-01-06 | 488 | B 414 | `66/75` (88.0%) | 0 | 0 | 9 | 4 |
| **Total** | | **9 frames** | | **`323/367` (88.0%)** | **2** | **2** | **42 (38 unique)** | **42 (38 distinct)** |

- **Attested codebook key table (`athen1915_key_attested.tsv`):** `201` unique codegroups attested `>= 1x` in these five telegrams (`63` attested `>= 2x` + `138` singletons `1x`; `0` unattested entries). Of these, `161` are exact published `ww1ciphers.com` values (`157` 5-digit via Table 3 + `2` 4-digit supplement signs + `2` via new Athens pages `a416=b414`, `a533=b538`: `59` attested `>= 2x` + `102` singletons `1x`), `2` are raw-ink clerk slips (`88513`, `21438`), and `38` are unpublished Mackensen lines with alphabetical brackets.
- **Copyright discipline:** Only the `201` codegroups actually attested in these five telegrams are included in `athen1915_key_attested.tsv`; the full `ww1ciphers.com` Satzbuch table is never copied.

## Embedded 12-Pair Self-Reciprocal Letter Involution Key

| Pair | `a -> b` (ink) | `b -> a` (ink) | Total | Bidirectional Ink | `ww1ciphers.com` Athens Table |
| --- | ---: | ---: | ---: | --- | --- |
| `a <-> u` | 10 | 40 | 50 | yes | present |
| `b <-> z` | 2 | 5 | 7 | yes | **MISSING — newly attested** |
| `c <-> g` | 5 | 11 | 16 | yes | present |
| `d <-> m` | 11 | 10 | 21 | yes | present |
| `e <-> o` | 19 | 22 | 41 | yes | present |
| `f <-> l` | 14 | 8 | 22 | yes | present |
| `h <-> k` | 13 | 9 | 22 | yes | present |
| `i <-> y` | 3 | 25 | 28 | yes | present |
| `j <-> v` | 4 | 0 | 4 | no (`j->v` 4x) | **MISSING — newly attested** |
| `n <-> t` | 9 | 22 | 31 | yes | present |
| `p <-> w` | 2 | 3 | 5 | yes | present |
| `r <-> s` | 19 | 19 | 38 | yes | present |

## Paleographic Audit & Clerk Slips (Raw Ink vs. Editorial Reading)

- **Teleprinter `3` vs. `8` disambiguation:** On the Berlin Admiralstab Ferndruck ticker tape (`f.438/439`, `f.447`), `3` has a wide flat horizontal top bar while `8` has a narrow rounded upper loop whose left stroke prints faintly, causing OCR to misread `8` as `3` across dozens of groups. Native-resolution ink inspection resolved every case, restoring exact Mackensen matches including `14785 = Sofia` (2× on `f.447`), `92839 = Nachrichtendienst` (`f.447`), `78838 = nach` (`f.438`), `51338 = mit` (`f.447`), `17858 = wird` (`f.447`), `86414 = beide` (`f.447`), `89554 = Verbindung` (`f.438/447`), `88821 = en` (`f.447`), `28124 = b241-81 [finanz?]` (`f.447`), `68841 = Pass-` (`f.447/475/488`), and date `18.11. Nr. 39` (`f.438`).
- **Four raw-ink clerk slips preserved verbatim in `athen1915_messages.tsv`:**
  1. `athen1915-01` (`f.312` body & `vergl.`): `88513` (`a138-85`, non-existent page) — adjacent-digit transposition for `88531` (`a318 = b315-85 = ist`).
  2. `athen1915-02` (`f.438`): `qewysuor` decodes raw to `piraes` (omitted cipher `a` -> plain `u`; cf. `wysuoar -> piraeus` on `f.311`). `qehsytcz` is sharply printed in ink and decodes raw to `kringb` (kept unedited).
  3. `athen1915-03` (`f.447` body & `zahlenvergleichung`): `21438` (`a382-14`, non-existent page) — adjacent-digit transposition for `21348` (`a482 = b489-13 = sofort`).
  4. `athen1915-03` (`f.447` front vs. `f.448` verso): front prints `gehekf` (prefix typo `ge-` for `qe-`), while verso collation repeat `f.448` prints `qehekf` (`kohl`).
- **Note on `70654` (`b540-06`) in `athen1915-03`:** `ww1ciphers.com` glosses `540-06` as `und`; we preserve that exact published gloss in `athen1915_key_attested.tsv` while noting its alphabetical position immediately before `540-07 unmöglich`, where `unmittelbar` also fits the sentence (*wird Nachrichtenoffizier Sofia unmittelbar Verbindung aufnehmen*).
- **Remaining open entry:** `56284` (`b844-62`, between `844-50 Salonik` and `844-88 Saß-`) followed by `15308` (`081-53 = drop the last three letters`) before `, Symi und Budrum besetzt?` in `athen1915-05` is left honestly open (`[open:Sa...?]`) pending fuller reconstruction of geographical page `844`.

## Readings & Translations Summary

Full verbatim codegroup streams, raw unedited deterministic decodes (matching `replay_athen1915.py`), cleaned German readings, and English translations appear in `PR_athen1915_reading.md`. In brief:
- **`athen1915-01` (11 Nov 1915, ff. 310–312):** Orders Nachrichtenstelle Piraeus to observe the coast from Antivari to Corfu, Saloniki to Enos, and the Asia Minor coast from Kum Kalesi to Adana (especially landings and preparations), and to prepare an intelligence network along the Syrian and Egyptian coasts from Adana to `[Alexandrien?]` under strict secrecy — preparation only, no execution or firm agreements yet; dispatch of agents only on special order.
- **`athen1915-02` (12 Dec 1915, ff. 438–439):** Relays instructions from Hoffmann to Nachrichtenoffizier Berlin using the code agreed with Koenemann (address General `Kringb` Berlin), then instructs Nachrichtenstelle Piraeus: since agents cannot be sent directly to the Asia Minor coast, Berlin approves observing it from offshore Greek islands including Mudros; if the telegraph link Corfu–Athens works, proposes routing Southwest Albanian agent reports via Corfu; requests immediate verification of press reports that British troops landed at Kavala and occupied Milos as a new base.
- **`athen1915-03` (14 Dec 1915, ff. 447–448):** Orders Nachrichtenstelle Pass-Quelle that Agent 14 (Nicandros Merzanis, Kavala) and Agent 16 (Angelos Wafias, Drama) are being transferred to Nachrichtenoffizier Sofia, Major Friderici, who directs intelligence against Entente troops in the direction of Saloniki and Kavala; requests immediate telegram of the financial agreements made with both agents; notes Sofia will establish contact with Mathilde Kohl (Kavala) and Agents 14 and 16.
- **`athen1915-04` (29 Dec 1915, f. 475):** Tells Nachrichtenstelle Pass-Quelle regarding its telegram No. 10 of 28 December that the harbor names arrived garbled and must be wired again.
- **`athen1915-05` (6 Jan 1916, f. 488):** Queries Nachrichtenstelle Pass-Quelle on four points: (a) which agents are currently in Italy; (b) what landing, `[quartering?]`, and `[defense?]` preparations by the Entente are underway on Chalkidiki, directing heightened attention there; (c) by whom `[open:Sa...?]`, Symi, and Bodrum are occupied; and (d) whether any reason is known for the French occupation of Castellorizo.

## Attribution & License

- **Codebook & Variant Reference:** George Lasry, *The WWI Cipher Repository*, [The Yellow "Mackensen" Satzbuch](https://ww1ciphers.com/chapter/satzbuch-mackensen) and [Spelling names and words with letters](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups).
- **AI Assistance Credit:** Google Gemini (via Google Antigravity).
- **License:** MIT License — Copyright (c) 2026 (applies to original scripts, transcriptions, and commentary; Mackensen Satzbuch codebook values remain George Lasry's reconstruction on `ww1ciphers.com`).
