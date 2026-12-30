Thank you, @bdudout — both points are completely right, and we own both cleanly.

## 1. Credit Correction (`targets/ewsum1593/aaymeloglu/`, 23 December 2026)

Our opening summary in #5207 under-credited Andrew Aymeloglu's 23 December second transcription and should explicitly credit `targets/ewsum1593/aaymeloglu/` for all of the following already on `main`:

- **25 of the 31 open words in `words.tsv`** across `#8924/#8925/#8926/#8928`, which already have the exact same letters in `aaymeloglu/comparison.tsv`:
  - **#8924 (10):** `gnogsame`, `twe`, `halue`, `corteuwen`, `uan`, `runen`, `ende`, `ter`, `klenke`, `moders`
  - **#8925 (5):** `derwers`, `den`, `opt`, `an`, `besten`
  - **#8926 (7):** `op`, `die`, `by`, `na`, `an`, `u`, `twe`
  - **#8928 (3):** `het`, `des`, `uiants`
- **The `⊙ = Groningen` sign identification** at `8928 B.L06.21` (already matched in `aaymeloglu/comparison.tsv` and noted in `targets/ewsum1593/NOTES.md`; excluded from the alphabetic-only count in both).
- **Both `8924` `[BLOT]` spots read as nulls:** in `aaymeloglu/8924.transcription.txt`, Aymeloglu already transcribed `A.L08.24` as `N_A` and `A.L09.25` as `N_F` (producing the blank entries in `aaymeloglu/comparison.tsv`). What #5207 adds there is confirming `NULL_TLRH` and `NULL_F` at 10x and proposing the resulting denominator adjustment (`104 -> 102`), since `aaymeloglu/NOTES.md` retained the `words.tsv` denominator (`104`).
- **The existing `#8928` bound:** `aaymeloglu/NOTES.md` already gives `#8928` as **23/24 (95.8%)** on both lower and upper bounds (zero disputed firm words; only `Groningen` outside the alphabetic-only count).
- **Other prior findings already credited / recorded:** the recovered `u` after `8926 A.L05.10`, the 14 disputed firm words across these four letters (of 21 across all seven), and the clear-text readings (`verloepen`, `Vlcke`), alongside the 13 clean spelling differences recorded in `diff_audit.tsv` (`aaymeloglu_reading` column) where our check confirmed Aymeloglu's letters.

## 2. Scope: Bare-Ink Verification & Adjudication Pass

Both `words.tsv` (Vander Galien, 18 Dec) and `aaymeloglu/comparison.tsv` (Aymeloglu, 23 Dec) were consulted before inspecting the native IIIF scans. Accordingly, **#5207 is a bare-ink verification and adjudication pass — not an independent blind third transcription** of those 25 open words, `Groningen`, or the two blot nulls.

For human image review, the strictly new or score-affecting items are **20 positions** across `#8924`, `#8925`, and `#8926` (`#8928` adds no new score change beyond `aaymeloglu/NOTES.md`'s 23/24):
1. **6 open / denominator positions** (the 5 remaining open words in `words.tsv` outside the 25 matches and `Groningen`, plus `8926 A.L05.11` `u`).
2. **14 disputed firm words** (`6` in `8924`, `4` in `8925`, `4` in `8926`) where `words.tsv` marks firm and `aaymeloglu/comparison.tsv` flags `?` or `^` — bare ink demotes **8** to non-firm (7 clerk slips + 1 struck pen-slip) and keeps **6** firm.

## 3. Image-Check Checklist (Strictly New / Disputed Positions Only)

Coordinates use upstream `words.tsv` / `<id>.txt` line and sign numbering.

### A. Open-Word Disagreements & Denominator Changes (6 positions)

| Cat | Coordinate | `words.tsv` | `aaymeloglu` | Bare-Ink Call & Score Impact |
|---|---|---|---|---|
| 8924 | `A.L08.24` | `[…]` (`[BLOT]`) | blank (`N_A` in `L08`) | `NULL_TLRH` above tan stain; confirms Aymeloglu's null, **drops blot slot (`104->102`)** |
| 8924 | `A.L09.25` | `[…]` (`[BLOT]`) | blank (`N_F` in `L09`) | `NULL_F` through stain; confirms Aymeloglu's null, **drops blot slot (`104->102`)** |
| 8926 | `A.L04.24–27` | `[iden?]` | `?iden` (open in both) | Two solid-bar `NULL_E` signs at `22–23`; **stays non-firm** (clerk slip for *luiden*) |
| 8926 | `A.L05.11` | omitted (`NULL_E`) | `u` (`TLB2`) | `TLB_2 = u` (2 dots, no bar); confirms Aymeloglu's `u` (**+1 firm, denom `94->95`**) |
| 8926 | `E.L14.28–31` (pos 30) | `[hout?]` (`TLB_2`) | `holt` (`TLB1`) | `TLB_1 = l` (1 dot); sides with Aymeloglu (**`holt`, firm**; cf. `aaymeloglu`'s `holde` in `8929 C.L07.20`) |
| 8926 | `E.L14.37–39` (`words.tsv` 38–39; pos 37) | `[an?]` (`NULL_E`) | `uan` (`TLB2/N_E`) | Solid middle bar (`NULL_E`, matching pos 45); **sides with `words.tsv` (`an`) -> non-firm** |

### B. Adjudication of the 14 Disputed Firm Words (8 demoted non-firm, 6 kept firm)

| Cat | Coordinate | `words.tsv` | `aaymeloglu` | Bare-Ink Call & Firmness Decision |
|---|---|---|---|---|
| 8924 | `B.L12.26–29` (pos 29) | `also` (`TBLR_1`) | `?alse` (`BOX0`) | `TBLR_0 = e` (0 dots) -> **`alse`, non-firm** (clerk slip) |
| 8924 | `B.L13.8–9` (pos 8) | `om` (`TBLR_1`) | `?em` (`BOX0`) | `TBLR_0 = e` (0 dots) -> **`em`, non-firm** (clerk slip) |
| 8924 | `B.L13.28–33` (pos 29) | `konnen` (`TBLR_1`) | `^konnen` (`BOX2/BOX1`) | 1 central dot (`TBLR_1 = o`) -> **`konnen`, firm** |
| 8924 | `B.L14.33–37` (pos 37) | `enich` (`TRB_0`) | `?enicr` (`TRB1`) | 1 interior dot (`TRB_1 = r`) -> **`enicr`, non-firm** (clerk slip) |
| 8924 | `B.L15.25–34` (28–29) | `geschieden` | `?gesc_hieden` | Vertical strike between `c` & `h` -> **`gesc[STRUCK]hieden`, non-firm** (`99/102` if ignored) |
| 8924 | `C.L18.11–13` (pos 12) | `tyt` (`TBLR_2`) | `^tyt` (`BOX1/BOX2`) | 2 vertical dots (`TBLR_2 = y`) -> **`tyt`, firm** |
| 8925 | `A.L04.15–19` (pos 16) | `enige` (`TLR_1`) | `?edige` (`LTR0`) | Empty cap (`TLR_0 = d`, 0 dots) -> **`edige`, non-firm** (clerk slip) |
| 8925 | `A.L07.15–19` (pos 18) | `selue` (`TLB_2`) | `?seloe` (`BOX1`) | Closed 4-wall square + 1 dot (`TBLR_1 = o`) -> **`seloe`, non-firm** (clerk slip) |
| 8925 | `C.PS01.1–8` (pos 1) | `angaende` (`TL_0`) | `?kngaende` (`TL1`) | Bold dot (`TL_1 = k`) -> **`kngaende`, non-firm** (clerk slip) |
| 8925 | `D.PS03.8–15` (`8–9`, `14–15`) | `de uiandt` | `die ^uiant` (`LTR2/TL2`) | Inserts `BR_0 = i` between `8–9` (`diff_audit.tsv` `8925:D.PS03.8-9`), drops phantom `d` at `14`, `TL_2 = t` beside smudge at `15` -> **`die uiant`, firm** |
| 8926 | `A.L01.5–7` (pos 5) | `syn` (`BR_1`) | `^syn` (`RB2/RB1`) | 1 interior dot (`BR_1 = s`) + outer speck; KHA `074`/`086` has no `BR_2` -> **`syn`, firm** |
| 8926 | `A.L02.30–32` (pos 32) | `syn` (`TLR_1`) | `^syn` (`N_A/LTR1`) | Clean `TLR_1 = n` (no crossbar) -> **`syn`, firm** |
| 8926 | `C.L08B.6–12` (pos 9) | `bestelt` (`TL_2`) | `?beslelt` (`TLB1`) | Bottom bar + 1 dot (`TLB_1 = l`) -> **`beslelt`, non-firm** (clerk slip) |
| 8926 | `E.L15.16–22` (pos 18; insert `22–23`) | `geschut` (`BR_1`, no final `s`) | `?ge_chuts` (`RB2/TRB1` + `RB1`) | **Hybrid:** `words.tsv` at `18` (`BR_1 = s`, no `BR_2` in key 26) + insert Aymeloglu's final `BR_1 = s` between `22–23` (`diff_audit.tsv` `8926:E.L15.22-23`; `aaymeloglu` pos `23`) -> **`geschuts`, firm** |

### C. Score-Neutral Disagreements (For Completeness)

- **13 clean spelling adjudications** (firm in both; bare ink follows Aymeloglu in all 13): `8924` (`A.L05.21` `perden`, `B.L11.14` `uiant`, `B.L15.12` `solde`, `C.L17.13–14` `uersterckt`, `C.L19.1` `luiden`); `8926` (`A.L03.23` `te`, `A.L04.44` `graefschap`, `A.L05.5` `bentem`, `A.L06.4` `uan`, `B.L07B.8` `swol`, `C.L09.17` `contschap`, `C.L09.24` `wt`, `D.L12.11` `datelich`).
- **Division / margin checks (no count change):** `8924 B.L14.18` (`daerdeur`, 1 word), `8926 A.L03.32` (`waer tegen`, 2 words), `8928 B.L06.47` (`connen`, `TLR_1 = n` intact near margin; `LTR1/TL1` in `aaymeloglu`).
- **3 null-sign edits:** `8924 A.L09.37` (`NULL_Q?->NULL_Q`), `8926 C.L08B.23` (drop phantom `NULL_SHIN`), `8926 C.L09.23–24` (insert `NULL_TLBV`).

With credit and scope stated cleanly, the totals (`98/102`, `78/81`, `92/95`, `23/24`; `291/302 = 96.4%`) rest strictly on checking the 20 positions in 3A–3B above (alongside the maintainer's decision on accepting the 25 prior open-word readings from `aaymeloglu/comparison.tsv`, including `8925` `derwers` and `an besten`).
