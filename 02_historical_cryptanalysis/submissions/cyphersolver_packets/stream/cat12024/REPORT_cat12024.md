# Cat #12024 — Minensonderkommando Bulgarien Five-Figure Code (Sofia, May 1917)

**Verdict:** `TRAFFIC_CARD_ONLY` (archive-mirror only; no codebook held in roll 278, so target messages No. 559, No. 572, and most of No. 595 remain unread in full)
**Archive Source:** U.S. National Archives, RG 242, Microfilm T1022, roll 278, NAID 336084781 (`PG/63034`, *Akten des Minensonderkommandos Bulgarien*, telegram file & *Kriegstagebuch*, May 1917)
**License:** MIT License (see `LICENSE`)

## Summary of Findings

High-resolution inspection of the three target frames (**f. 270** No. 595, **f. 278** No. 572, **f. 287** No. 559; **82 tokens** including `5555` separators, **77** five-digit groups) plus surrounding telegram file, *Aktenverzeichnis*, and *Kriegstagebuch* frames on T1022 roll 278 confirms the target cipher is a **static five-figure code in `52000–59999`** (with `5555` as part/sentence separator) used between *Minensonderkommando Bulgarien* (M.S.B., Drama/Kavalla), the German Naval Attaché at Sofia (*Fregattenkapitän* Joachim von Arnim), and the German liaison officer at the II Bulgarian Army (*V.O. II. bulg. Armee*).

No codebook or full contemporary decrypt appears on the examined frames of roll 278. However, systematic scanning of adjacent frames and the *Aktenverzeichnis* (**f. 267**) substantially expands the cryptanalytic record:

1. **Three newly recovered `52000–59999` outgoing telegrams (+26 tokens):**
   - **f. 300 — No. 565 (15 May 1917):** to Marineattaché Sofia & V.O. II. bulg. Armee, 14 tokens (`12` five-digit groups + `2x 5555`). *Aktenverzeichnis* f. 267 #116: *"Über ausgelegte Minen"*. Shares `55560` (with No. 595) and `55963` (with No. 559), and introduces `55819`, `56543`, and `52880`.
   - **f. 288 — No. 553 (ca. 17 May 1917):** to Deutscher Generalstabsoffizier II. bulg. Armee (draft Nr. 543 crossed out to 553), 7 groups. *Aktenverzeichnis* f. 267 #145: *"Minenplan Kavalla übersandt"*. Adds `59811` (`= 11` in the `59800+n` table) and shares `56542` (with No. 560) and `58442` (with No. 560 and No. 572).
   - **f. 285 — No. 560 (19 May 1917):** to Marineattaché Sofia (*Auf Telegr. 1765*), 5 groups. *Aktenverzeichnis* f. 267 #152: *"Wiederholung T. p. 515"*. Shares `56542` (with No. 553) and `58442` (with No. 553 and No. 572).
   - Combined corpus (targets + prior cited snippets + new recoveries): **11 message segments, 140 token occurrences, 91 unique tokens** (`90` unique five-digit groups spanning `52133–59945`, plus `5555`).

2. **Four parallel full-range (`00000–99999`) ciphertexts to *Admiralstab* / *S.K. Türkei*:**
   - **No. 525 (f. 306) vs. No. 526 (f. 305), 13 May 1917** (`12` vs `13` groups; indicator `58479:`): both report *"Weitere 10 Minen im Quadrat VIII und 15 Minen im Quadrat IX ausgelegt"* (*KTB* f. 216). Repeated `33103` in No. 525 aligns with repeated `54908 56671` (`im Quadrat`) in No. 526.
   - **No. 567 (f. 298) vs. No. 565 (f. 300), 15/16 May 1917** (`15` vs `12` content groups; `90822`): both *"Über ausgelegte Minen"* (*Aktenverzeichnis* f. 267 #116/#118).
   - **No. 570a (f. 279) vs. No. 572 (f. 278), 20 May 1917** (`33` vs `34` content groups; bracketed `93622`): both *"Beschießung Kavallas"* (*Aktenverzeichnis* f. 267 #154/#155; *KTB* f. 225).
   - **No. 593 (f. 272) vs. No. 595 (f. 270), 25 May 1917** (`27` vs `29` content groups; underlined `11697`): exact parallel containing the identical embedded plaintext *"Die gemäß Telegr. 383 vom 13. IV. angeforderten"* (trailing plaintext differs slightly: No. 595 *"Kommando befindet sich auf Transport."* vs. No. 593 *"Kommando befindet sich auf Rücktransport bis Sofia."*).
   - Testing No. 595 part 2 against No. 593 part 2 (9 aligned groups) shows **0 constant additive hits** (`9` distinct differences and `9` distinct sums mod `100000`) and **0 exact token overlaps** between the `52000–59999` and `00000–99999` corpora. However, No. 593 exhibits striking internal 100-block clustering (`08102/08140/08157/08176`, `90213/90267/90274`, `38320/38343`, `59208/59265`, `19934/19991`).

3. **Supporting plaintext context recovered on roll 278:**
   - **f. 282 (B.No. 559, *Arnim 1756*, 17 May 1917):** incoming trigger for target **No. 559**, relaying Marineamt `A6 S 8431` requesting transfer of a motorboat to *Seeflugstation Xanthi* (*"wann kann boot abgegeben werden?"*).
   - **f. 281 (B.No. 560, *Arnim 1765*, 17 May 1917):** incoming trigger for **No. 560**, requesting urgent repeat of telegram 515 of 11 May.
   - **f. 267 (*Aktenverzeichnis*):** notes clerk duplicate numbering for `Nr. 559` (#146 *"Weiterverwendung des Kommandos"* vs. #151 *"Zusendung eines Motorbootes an Seeflugstation Xanthi"*, matching f. 287's pencil `146` and `Auf T. 1756`) and `Nr. 560` (#148 vs. #152).
   - **f. 216–217 (*Kriegstagebuch*, 14–15 May 1917):** mine-laying in Quadrats VIII, IX, and X (`10 Minen` + `10 Minen` on 15 May; monitor sighted at 5:25 a.m.).
   - **f. 225–226 (*Kriegstagebuch*, 19–28 May 1917):** naval/aerial bombardment of Kavalla harbour and town on Sunday 20 May (`4:45–8:00 a.m.`); subsequent withdrawal, transfer of motorboat *Fliege* to Xanthi, and return transport to Sofia.

## Prior-Art Cribs & New Structural Evidence

The catalogue key note already identified (from No. 526 vs. *KTB* f. 216, *Sofia 1859*, and *B.No. 543* f. 292):
- `59800+n` = integer `n` (`59801, 59802, 59808, 59809, 59810, 59815, 59820, 59840`), now extended by **`59811 = 11`** (No. 553).
- `55818` = *Minen*, `54908 56671` = *im Quadrat*, `56456` = *ausgelegt*, `58343` = *und* (likely).

Because all shared codegroups (`54908`, `56671`, `55818`, `56456`, `58343`, `55560`, `55963`, `56542`, `58442`, `53478 55289`, `598xx`) stay invariant across **13–25 May 1917**, the `52000–59999` cipher is a **static codebook without a rotating daily additive**. Fourteen near-neighbor pairs (`diff <= 5`) appear in the 90 unique five-digit groups, notably:
- `55818` (*Minen*, 5×) / `55819` (No. 565) / `55820` (B.No. 543)
- `56542` (No. 553, No. 560) / `56543` (No. 565)
- `52879` (No. 572) / `52880` (No. 565) / `52885` (No. 565)
- `59942` (No. 526) / `59944` (No. 595) / `59945` (No. 595)

## Transcription Corrections & Ink Notes

Zoomed full-resolution verification on the primary NARA TIFFs flags:
- **f. 292 (`B.No. 543`):** typewritten group 7 reads **`53670`** (curved lower loop matching `3` in `53471`/`59334`, faint ink ribbon — not `55670`), and group 9 reads **`59334`** (two flat-top `3`s, not `59354`).
- **f. 300 (`No. 565`):** group `52787` has its 4th digit overlapped by the printed vertical margin line (`8`/`0`/`6` possible).
- **f. 278 (`No. 572`):** German crossed `7`s throughout (`58627`, `55754`, `58774`, `57583`, `57648`, `57182`, `52879`); `57648` 4th digit slightly overwritten.
- **f. 306 (`No. 525`):** group `00928` has a faint leading digit (`0` rather than tall-looped `6`).
- **f. 272 (`No. 593`):** duplicate `81458` is crossed out once; leading `0` of `00604` lies near the left shadow edge.

## Prior Art & External References

- Prior catalogue vetting checked `DECODE` cached dumps, Tomokiyo notes, Lasry notes, and `ww1ciphers.com` undeciphered/unidentified lists with no match for roll 278.
- Our web checks confirmed *PG/63034* in Bundesarchiv/Marinearchiv finding aids and *Joachim von Arnim* as German *Marineattaché* Sofia (1915–1918). No published decrypt or codebook identification for the `52000–59999` Sofia code was found (the `Verkehrsbuch` and `Satzbuch` are the known candidate German naval/attaché five-figure families, though the exact book remains unverified without comparing captured codebooks).

## Reproducibility

- `python -B replay_cat12024.py` verifies all counts read-only (`--write` regenerates `cat12024_messages.tsv`, `cat12024_codegroups.tsv`, `cat12024_parallels.tsv`, and `cat12024_verified.json`).
- `python -B verify_cat12024.py` validates file integrity, token ranges, TSV/JSON parity, and negative/structural tests standalone (with `STATIC_WHITELIST` fallback).
- Raw archival TIFF scans are excluded from the archive mirror; exact byte counts and SHA-256 digests for all 22 inspected NARA frames are recorded in `cat12024_verified.json`.
