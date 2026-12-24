# targets/athen1915 Part 3 (Catalogue 12028): Six Newly Added Roll 854 Athens Telegrams in the Mackensen Satzbuch

## Executive Summary

**Verdict: `DECODED`** — All six remaining uncatalogued NARA RG 242 T1022 Roll 854 Athens telegrams (**`ff. 450, 482, 520, 542, 549, 551`**), extending `targets/athen1915` (Part 1: `athen1915-01`..`05`, PR `#3490` / `#3503`; Part 2: `athen1915-06`..`12`, PR `#3548`) with **`athen1915-13` through `athen1915-18`** across **6 full-resolution NARA TIFF scans** (dated 14 December 1915 to 21 January 1916). Five of the six telegrams are **read in full (`100.0%` exact)** and one (`athen1915-14`) is **read in part (`91.0%` exact)** with six tightly bracketed unpublished lines.

Every single frame was addressed to the German military attaché at **Athens** (`militaerattachee deutsche gesandtschaft athen`) and enciphered in the **Athens GLIPA variant (`Punkt = 25742`)** of the **Yellow "Mackensen" Satzbuch** ([satzbuch-mackensen](https://ww1ciphers.com/chapter/satzbuch-mackensen)) together with its embedded **12-pair self-reciprocal alphabetical involution cipher** (*Tafel eins*, [satzbuch-mackensen-letter-groups](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups)).

### Prior-Work Transparency (Gate 1 Check, 24 December 2026)

On **24 December 2026**, George Lasry uploaded all 18 Roll 854 Athens Mackensen telegrams — including all six Part 3 frames (`ff. 450, 482, 520, 542, 549, 551`) — as modern decryptions on [ww1ciphers.com (`x-sb-punkt-25742-athen`)](https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen). Part 3 is therefore documented transparently as a **catalogue extension (`athen1915-13..18`) and independent full-resolution NARA archival verification** rather than an unpublished first solution. Beyond completing all 18 Roll 854 frames in `targets/athen1915`, Part 3 contributes four concrete original results not present on `ww1ciphers.com`:

1. **Decoding Three Serial Codegroups Left Undecoded on `ww1ciphers.com` (`a955 = b955` and Newly Established `a966 = b966`):**
   - `athen1915-16` (`19 Jan 1916`, `f.542`): **`52595`** = `a955-25 -> b955-25` = **`725`** (`700–799` page; left raw as `52595` on `ww1ciphers.com`).
   - `athen1915-17` (`20 Jan 1916`, `f.549`): **`54195`** = `a955-41 -> b955-41` = **`741`** (`700–799` page; left raw as `54195` on `ww1ciphers.com`).
   - `athen1915-18` (`21 Jan 1916`, `f.551`): **`60296`** = `a966-02 -> b966-02` = **`802`** (newly establishes **`Athens 966 = Bukarest 966`**, `800–899`; left raw as `60296` on `ww1ciphers.com`).
   - Together with plain `543` (`f.520`, 14 Jan) and Part 2's `33995 = 639` (`f.539`, 18 Jan), these form a strictly monotonic daily serial sequence for *Nachrichtenoffizier Berlin Nr. röm. VI*: **`543 -> 639 -> 725 -> 741 -> 802`**.
2. **5× Native-Resolution Ink Correction to `ww1ciphers.com` on `f.450` (`15358`, Zero Clerk Slips):** `ww1ciphers.com` transcribes `15353` on `f.450` and treats it as a clerk slip for `15358` (`wiederholen`). Side-by-side 5× native-resolution inspection of `15358` against unambiguous `3`s (`15[3]58`, `1[3]046`) and `8`s (`10[8]44`, `5963[8]`, `61[8]31`) on both the primary tape and `vergleich` proves the teleprinter actually printed narrow rounded-dome **`8`** (`15358`) in ink — zero clerk slips exist on `f.450` (or anywhere in Part 3).
3. **Bold-Font Re-Confirmation of `Athens 533 = Bukarest 538`:** `athen1915-14` (`f.482`, bold crisp Ferndruck font) prints unambiguous **`34253`** (`a533-42 -> b538-42 [überschreiten?]`), locking in Part 2's erratum to Part 1.
4. **Full Archival Provenance & Reproducible Verification:** Disk SHA-256 checksums for all six NARA TIFFs, strictly attested-only TSVs (`0` unused rows), stdlib-only deterministic replay/verification scripts (`0` ASCII control chars), and combined Parts 1–3 `Tafel eins` statistics (`362` cipher letters total; `11/12` pairs bidirectional; `j -> v` re-attested in `f.551` `qerosjygo -> service` for `5x` total).

## Primary NARA Roll 854 Scans Verified (SHA-256)

| File | Frame | Date | Bytes | SHA-256 | Role |
| --- | ---: | --- | ---: | --- | --- |
| `T1022-0854-00450.tif` | 450 | 1915-12-14 | `35667022` | `a3697f3c7e77a0515cca06a810c109eb6445b0514ee6f0d37bf355d2b2c12163` | `athen1915-13` complete telegram + `vergleich` (file `B 24405`; receipt `14. Dez. 1915`, fwd `15. Dez. 1915`) |
| `T1022-0854-00482.tif` | 482 | 1916-01-02 | `35423558` | `f377329bb0ba5a45f8236edf769ef107c0ba98dc009402f5194678cc03dcf3d7` | `athen1915-14` complete telegram + `vergleichung` (file `B 77`; bold `34253` re-confirms `a533=b538`) |
| `T1022-0854-00520.tif` | 520 | 1916-01-14 | `37249494` | `6b432ae4721e725dda1c49b4338ab0181c5fdef5852814eafd8d7336188c49ef` | `athen1915-15` complete telegram + `vergleichung` + Sofia note Nr. 13 (file `B 1122`; plain serial `543`) |
| `T1022-0854-00542.tif` | 542 | 1916-01-19 | `37371222` | `cc56c4be7dfb0e3c92c1157f0a0874ad1ce4c5ea58484b0e21a06a6a2a810ca0` | `athen1915-16` complete telegram + `vergleich` (file `B 1520`; `qeuociwnot -> aegypten`; `52595 = 725`) |
| `T1022-0854-00549.tif` | 549 | 1916-01-20 | `37249494` | `f83b858836cf398b66738c7e53e5557a94b1eaa80531a1e05d61f1097f5ec564` | `athen1915-17` complete telegram + `Vergleichung` (file `B 1656`; `70816 = bis`; `54195 = 741`) |
| `T1022-0854-00551.tif` | 551 | 1916-01-21 | `36519118` | `5fa50647ef1427394dabd43ddb4be761b276a668f0d9a25355a3451be9b177eb` | `athen1915-18` complete telegram + `vergleich` (file `B 1682`; 4 `qe-` tokens incl. `j -> v`; `60296 = 802`) |

## Corpus Statistics & Attestation Split

| Message ID | Date | Roll 854 Frame | File Ref | Status | 5-Digit Exact | Clerk Slips | Unpub. Lines | `qe-` Inv. |
| --- | --- | ---: | --- | --- | ---: | ---: | ---: | ---: |
| `athen1915-13` | 1915-12-14 | 450 | B 24405 | read in full | `35/35` (100.0%) | 0 | 0 | 0 |
| `athen1915-14` | 1916-01-02 | 482 | B 77 | read in part | `61/67` (91.0%) | 0 | 6 | 0 |
| `athen1915-15` | 1916-01-14 | 520 | B 1122 | read in full | `32/32` (100.0%) | 0 | 0 | 0 |
| `athen1915-16` | 1916-01-19 | 542 | B 1520 | read in full | `25/25` (100.0%) | 0 | 0 | 1 |
| `athen1915-17` | 1916-01-20 | 549 | B 1656 | read in full | `26/26` (100.0%) | 0 | 0 | 0 |
| `athen1915-18` | 1916-01-21 | 551 | B 1682 | read in full | `29/29` (100.0%) | 0 | 0 | 4 |
| **Total** | | **6 frames** | | **5 full / 1 part** | **`208/214` (97.2%)** | **0** | **6 (6 uniq.)** | **5 (5 dist.)** |

- **120-Permutation Digit Check (`Check 2`):** Exhaustive `5! = 120` digit-permutation sweep on all `214` five-digit codegroups against the pre-Part-3 `PAGLI` codebook gives a single overwhelming peak at **`DEABC` (`perm = [3, 4, 0, 1, 2]`)**: **`205/214` (`95.8%`, `z = +9.63`)** vs. `4.7%` identity (`ABCDE`) and `30.8%` second place (`DEACB`), rising to **`208/214` (`97.2%`)** with `a955 = b955` and `a966 = b966`.
- **Attested codebook key table (`athen1915_part3_key_attested.tsv`):** `97` unique codegroups attested `>= 1x` (`32` attested `>= 2x` + `65` singletons `1x`; `0` unused entries). Of these, `91` are exact published/new-page values (`32 >= 2x` + `59` singletons) and `6` are alphabetically bracketed unpublished Mackensen lines (`1x` each, all in `athen1915-14`).
- **Embedded letter involution (`athen1915_part3_involution_key.tsv`):** All `5/5` distinct `qe-` tokens (`37` cipher letters across `10/12` pairs) verified against the involution table by deterministic replay.

## Summary of Decoded Contents

Full unedited deterministic decodes, cleaned German readings, and English translations appear in `PR_athen1915_part3_reading.md`. In brief:
- **`athen1915-13` (14/15 Dec 1915, f. 450):** Reports that the last paragraph of Athens's Telegram 53 — from *"Agent 13 goes to Salonika tomorrow"* onwards — arrived garbled, and asks for a repeat.
- **`athen1915-14` (2 Jan 1916, f. 482):** Confirms Agent 24 has been transferred to Intelligence Officer Sofia, reiterates that no further payments are to be made for Sofia, asks for the totals of all expenses incurred for Sofia, and asks how auxiliary staff will handle Bauer's journey and where he will cross the Greek border.
- **`athen1915-15` (14 Jan 1916, f. 520):** Replying to No. 4 of 5 January, announces Bauer departs for Athens on 15 January (`Nr. röm. 6 – 543`).
- **`athen1915-16` (19 Jan 1916, f. 542):** Replying to Telegram No. 20, orders that no agents be sent to **Egypt** (`<aegypten>`) (`Nr. röm. 6 – 725`).
- **`athen1915-17` (20 Jan 1916, f. 549):** Reports that Athens's Telegrams No. 11 to 15 inclusive have not arrived in Berlin (`Nr. röm. 6 – 741`).
- **`athen1915-18` (21 Jan 1916, f. 551):** Announces Bauer leaves **Monastir** on 22 January via **Florina**, **Servia** (`<service>`), and **Larissa**, and stresses that a Greek escort (*Bedeckung*; codebook table `140-54` prints `Bedenken`) for him is urgently needed (`Nr. röm. 6 – 802`).

## Attribution & License

- **Codebook & Variant Reference:** George Lasry, *The WWI Cipher Repository* ([The Yellow "Mackensen" Satzbuch](https://ww1ciphers.com/chapter/satzbuch-mackensen), [Spelling names and words with letters](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups), and [SB Punkt 25742 (Athen)](https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen)).
- **AI Assistance Credit:** Google Gemini (via Google Antigravity).
- **License:** MIT License — Copyright (c) 2026 (applies to original scripts, transcriptions, and commentary; Mackensen Satzbuch codebook values remain George Lasry's reconstruction on `ww1ciphers.com`).
