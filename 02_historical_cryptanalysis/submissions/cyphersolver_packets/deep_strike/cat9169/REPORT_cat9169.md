# Cryptanalytic & Archival Report: Catalogue #9169 — Soviet SWET 1921 Radiogram 685 (21 July 1921) and Exact Clerical-Shift Proof of Order `005` (`005b`)

- **Attribution:** Google Gemini (via Google Antigravity)
- **Catalogue ID:** `#9169` (`dbourdeau/cyphersolver`: `counted: true`, `verdict: "open"`; zero open/closed issues, PRs, or `targets/` entries)
- **Dispatch:** Viktor Kopp (Berlin) → Georgy Chicherin (Moscow), `funkspruch nummer 685 vom 21 juli 1921 swet`, Berlin relay `nr 248`, count `167`, intercepted 23 July 1921 at 20:00 (`L. 681`)
- **Archival Source:** Central Military Archive of the Military Historical Bureau (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 1, PDF p. 120 (pencil f. `119`; source PDF `I_301_8_660_1.pdf`, 138,434,621 bytes, SHA-256 `87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20`)
- **Cipher System:** Frozen SWET 1921 Russian dinome table (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`; indicator table `decimal.txt`, SHA-256 `b52254cb...`) paired with **Order `005b`**, proven here to be exact frozen `targets/swet1921/pool.tsv` Order `005` (`joint-005`, width 30) with **one single-message clerical column shift** (`col 0`: readout block `9 -> 19`, 1-based `10 -> 20`)
- **Prior Art & Attribution:** David Oranchak (public page §12, 19–21 December 2026) published a machine-decoded English gist labeled `new 005b (9169)` without publishing any permutation, transcription, or Russian text. The upstream SWET 1921 Russian dinome table, indicator table, contact matrix, DVP 4-gram LM, and Order `005` (`pool.tsv`) are credited to Craig Vander Galien and contributors in `dbourdeau/cyphersolver`. This report provides an independent solution, the first complete Russian/English edition and 4x bare-ink transcription, and the exact structural key-sheet proof linking `005b` directly to `pool.tsv` Order `005`.
- **Classification:** **Read** — **`79 / 83` literal words (`95.2%`)** under the exact `targets/swet1921/replay.py` word-counting rule (`4` holes; `78 / 82 = 95.1%` excluding `зпт`; `365 / 365` dinomes decoded).

---

## 1. Archival Description & Witness Survey

The sole located Polish Cipher Bureau copy survives on `I.301.8.660/1` p. 120 (`f. 119`), a single clean blue-ink carbon typescript sheet signed in violet ink by the receiving operator:

- **Top annotations:** Violet pencil `- 3 -` (top center), pencil folio `119` (top right), typed `L.` with violet pencil `681` (far right), red pencil `9` in the left margin across `juli` and red pencil line down the left margin of Rows 2–4 and below `17320`.
- **Typed service header:**
  - `Msp do Poz dnia 23/7 godzina2000`
  - `z Berlin nr 248 167 -tschotscherin mosku -funkspruch nummer 685 vom 21`
  - `juli 1921 swet` (with `swet` circled in pencil)
- **Typed footer & signature:** `Kopp`, followed in violet ink by `Przyjął kapr. Olejniczak / st. r. Nr 2.` (the same receiving clerk, Corporal Olejniczak of Radio Station No. 2, who also signed `I.301.8.660/2` p. 14).
- **Duplicate-witness sweep:** Systematic visual inspection of `I.301.8.660/1` (pp. 113–128: wires `687`, `688`, `689`, `685`, Behrendt 23/7), `I.301.8.660/2` (pp. 1–20: wires `627`, `693`, `686`, `689`, `690`, `704`, `659`, `667`, `666`, `664`), and `I.301.8.660/3` (which contains no 21 July Berlin traffic) confirmed that no second Polish reception of wire `685` exists in those volumes. Neither `DVP IV` (docs. 156–158) nor *Soviet–German Relations II* (docs. 204–206) prints this dispatch.

---

## 2. Framing, Counters, and Indicator Verification

| Feature | Observed Bare Ink (`I.301.8.660/1` p. 120) | Decoded Value (`decimal.txt`) |
|---|---|---|
| Total printed groups | `156` (Rows 1–13: `10 + 11×13 + 3`) | `1` opener + `150` body + `5` counters |
| Opener group (`raw000`) | `40604` *(catalogue folio note `40804` corrected at 4x)* | Excluded from payload |
| Counters | `00025`, `00050`, `00075`, `00100`, `00125` | Exact 26-step raw indices `[25, 51, 77, 103, 129]` (0 dropped groups) |
| Early indicator (3rd digits of body 1..10) | `15275 11750` | `15→0, 27→0, 5→5` (**Order `005`**) · `11→7, 75→3, 0→0` (**length `730`**) |
| Late indicator (body 148..149) | `17320 19375` | `17→7, 32→3, 0→0` (**length `730`**) · `19→0, 37→0, 5→5` (**Order `005`**) |
| Terminal group (body 150) | `99443` | `0` trailing fill zeros (`148×5 - 10 = 730` exact ciphertext digits = `365` dinomes) |

---

## 3. Exact Structural Proof: `005b` = Frozen Order `005` + One Clerical Shift (`col 0: 9 -> 19`)

David Oranchak (§12, December 2026) observed that edition Order `005` did not read `#9169`, and concluded that *"the same order code does not always mean the same permutation"* and that `#9169` read with a new width-30 order (`new 005b`).

Direct structural analysis demonstrates a much sharper result: **`005b` is not an independent permutation at all.**

### 3.1 Comparison of `pool.tsv` Order `005` vs. `#9169` Order `005b`

```text
Block (0-based):  0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29
Frozen pool 005: 11 12  7  1 15 24  2  6 23 [0] 10 16 25 28  8  5 13 27  9 22  3 19 21 17 14 26 29  4 18 20
Exact 005b:      11 12  7  1 15 24  2  6 23 10 16 25 28  8  5 13 27  9 22 [0]  3 19 21 17 14 26 29  4 18 20
                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                                             plain col 0 moved block 9 -> 19 (1-based 10 -> 20)
```

- **19 of 30 columns (`0..8` and `20..29`) are completely identical** in exact block index and stream offset.
- **Residual signal of unmodified `pool 005`:** Evaluating unmodified frozen `pool 005` directly on `#9169` already yields `score = -1.4394` (`z = +4.42`) on the frozen DVP+contact scorer and `-0.3509` (`z = +5.42`) on the pair+contact scorer, with 5/15 column pairs immediately aligned and emitting readable Russian fragments (`июль`, `посол`, `потребо...`).
- **Unique `#1 / 870` single-column move:** Testing every single-column relocation `(i -> j)` (`30 × 29 = 870` candidates) from frozen `pool 005` ranks `(9 -> 19, plain col 0)` `#1 / 870` by `+0.7006` log-score units over `#2`:

| Rank | Move (0-based block) | Plain Column (0-based) | Frozen Table Score | Pair+Contact Score |
|---:|---|---:|---:|---:|
| **1** | **`9 -> 19` (1-based `10 -> 20`)** | **`0`** | **`+1.2681`** | **`+0.6440`** |
| 2 | `9 -> 20` | `0` | `+0.5675` | `+0.4196` |
| 3 | `9 -> 21` | `0` | `+0.3902` | `+0.4372` |
| 4 | `9 -> 18` | `0` | `+0.3570` | `+0.4137` |
| 5 | `9 -> 17` | `0` | `+0.1093` | `+0.3338` |

### 3.2 Historical Proof via Same-Day Continuation Wire `686`

Five other Berlin → Moscow wires in `targets/swet1921` use Order `005`:
- `#177` (4 April 1921, `M316-041-0789`) — unmodified `pool 005`
- `#630` (11 July 1921, `M316-043-1192` / `CAW 660/3 pp. 46, 54`) — unmodified `pool 005`
- `#645` (14 July 1921, `M316-043-1203` / `CAW 660/3 pp. 9–10`) — unmodified `pool 005`
- `#672` (19 July 1921, `M316-044-0186`) — unmodified `pool 005`
- **`#686` (21 July 1921, `M316-044-0187` / `CAW 660/2 p. 13`)** — **unmodified `pool 005`**, opening literally **`Прод нр шесть восемь пять`** (*"Continuation of no. 685"*)!

Because wire `686` was enciphered on the **same day immediately following wire `685`** using exact unmodified `pool 005`, the transposition shift in `#9169` was demonstrably a **one-off clerical readout error on wire `685`** (`10` misread as `20` above plain column `0`), NOT a permanent second Order `005` key sheet.

---

## 4. 4x Native-Resolution Paleographic Audit (`I.301.8.660/1` p. 120)

All 156 five-digit groups were audited at 400 DPI (`11912 × 12795` px) with side-by-side raw and autocontrast macro crops:

| Group Index | Grid Coord | Prior / Draft Reading | Verified 4x Bare Ink | Visual Evidence & Effect |
|---:|---|---|---|---|
| `raw000` | `R01C01` | `40804` (`catalogue.json`) | **`40604`** | Open upper-right stem and round bottom bowl of typewriter `6` (opener group, outside payload). |
| `raw010` | `R02C01` | `01080` (initial draft) | **`01020`** | Unmistakable curved top, diagonal down-stroke, and flat horizontal base of `2` in digit 4; resolves `плагау` → `плану` (`p216: 23=н`). |
| `raw036` | `R04C01` | `14826` (initial draft) | **`14820`** | Completely closed right vertical wall of oval `0` (matching `0` in `04804`, contrasting with open upper-right gap of `6` in `62738` and `96406`); red pencil line crosses left edge; resolves `яваняется` → `является` (`p271: 07=л`). |
| `raw060` | `R05C12` | `30320` (initial draft) | **`20320`** | Flat horizontal base of `2` identical to digit 4 `2` and distinct from adjacent `3`; resolves `нпросе` → `вопросе` (`p117: 22=во`). |
| `raw009+` | `R01 end` | — | `51524 [xxx]` | Typist started Row 2 (`010`) at end of Row 1 and cancelled with `xxx`; excluded from body. |
| `raw028` | `R03C06` | `20424` | `20424` | Digit 3 (`4`) struck slightly below baseline; crisp. |
| `raw041` | `R04C06` | `24093` | `24093` | Heavily inked `0` in digit 3, faint dropped `9` below digit 4; clear `24093`. |
| `raw055` | `R05C07` | `92240` | `92240` | Overstruck `22` with crisp clarifying `22` typed directly above; clear `92240`. |
| `raw070` | `R06C09` | `84386` | `84386` | Crisp `8` in digit 1 (distinct from adjacent `92800`), confirming `холо` (`89=хо` for `99=да`, `дало`) is a genuine 1-digit wire reception slip. |
| `raw033`, `raw104` | `R03C11`, `R09C04` | `31547`, `71148` | `31547`, `71148` | Crisp bare ink confirming `отт` (`66=от`, `14=т`) is a genuine encipherer doubled-letter typo. |
| `raw149`, `raw114` | `R12C10`, `R10C01` | `32733`, `18322` | `32733`, `18322` | Crisp bare ink confirming `породолжение` (`38=ро` for `03=р`) is a genuine encipherer syllable slip. |

---

## 5. Statistical Controls, Attestation Split, and Strict Word Count

### 5.1 `N = 5,000` Random Width-30 Permutation Null Controls (`seed = 9169`)

| Variant | Frozen `swet1921` DVP+Contact (`z`, `ge/5000`) | Standalone Stdlib Pair+Contact (`z`, `ge/5000`) | Disjoint DVP 4-gram LM (`z`, `ge/5000`) | Unmodified `pool 005` (`Table z` / `Pairs z`) |
|---|---:|---:|---:|---:|
| **Scan-verified (primary)** | `+1.2681` (`z = +30.24`, `0/5000`) | `+0.6440` (`z = +24.15`, `0/5000`) | `-2.2278` (`z = +18.34`, `0/5000`) | `+4.42` / `+5.42` |
| **All 3 contested masked** | `+1.2401` (`z = +29.87`, `0/5000`) | `+0.6384` (`z = +24.06`, `0/5000`) | `-2.2779` (`z = +17.75`, `0/5000`) | `+4.44` / `+5.39` |
| **Pre-audit initial draft** | `+1.2130` (`z = +29.56`, `0/5000`) | `+0.6359` (`z = +23.99`, `0/5000`) | `-2.2742` (`z = +17.87`, `0/5000`) | `+4.13` / `+5.27` |

### 5.2 Key & Dinome Attestation

- **Order `005b` columns:** `30 / 30` columns attested (`25` digits in columns `0..9`, `24` digits in columns `10..29`; `730` digits total; `0` zero-occurrence columns).
- **Frozen `targets/swet1921/key.tsv` dinomes:** **`83 / 100` active entries = `62` attested `>= 2×` + `21` singletons (`1×`)** (`17` unused entries out of the frozen 100-entry upstream table; `365 / 365` dinomes observed in `#9169`).

### 5.3 Strict Literal Word Count (`targets/swet1921/replay.py` Rule)

Applying `replay.py`'s exact `fold()` (`ё→е`, `й→и`, `э→е`, stripping punctuation) and `words()` rules (excluding `?=:` as `stop?`, counting every repaired word as a hole):

- **Scan-verified bare ink:** **`79 / 83` literal words (`95.2%`)**, **`4` holes** (`отт~От`, `восем~восемь`, `холо~дало`, `породолжение~Продолжение`) — qualifies as **`read` (`>= 95.0%`)**!
- **Sensitivity checks:** Excluding `зпт` as punctuation gives **`78 / 82` (`95.1%`)** (still `>= 95.0%`). Pre-audit initial draft gave `76 / 83` (`91.6%`, `7` holes).

---

## 6. Complete Texts

### 6.1 Raw Unedited Decode (Scan-Verified 4x Bare Ink)
```text
отт"михальскогонродиндваноль.избюльпольминоделотодинвосемиодиндевятьиюля?францпосолв"варшаве""панафие"отименифранцпрапотребовалу"скирмунта"точнопридерживатьсяввиленскомвопросеуказаниифранцпра.польминоделхолосвоемуделегатув"лигенации""аскенази"неограниченныеполномочияпоручаяемуразрешить"виленскии"вопроссогласноплану"франциинивкоемслучаенедопускаясрывапереговоров.мотивометоиуступчивостиявляетсяфактбалтиискогосоюзазптукреплениюкоторого"францияпридаетгромадноезначениечтодолжнобылоповлиятьинапольскуюполитику.породолжениеследует
```

### 6.2 `replay.py`-Compatible Editorial Division
```text
отт~От «Михальского» нр один два ноль. Из бюль Польминодел от один восем~восемь и один девять июля ?=:
Францпосол в «Варшаве» «Панафие» от имени францпра потребовал у «Скирмунта» точно придерживаться в виленском вопросе указаний францпра. Польминодел холо~дало своему делегату в «Лиге наций» «Аскенази» неограниченные полномочия, поручая ему разрешить «виленский» вопрос согласно плану «Франции», ни в коем случае не допуская срыва переговоров. Мотивом этой уступчивости является факт балтийского союза зпт, укреплению которого «Франция» придает громадное значение, что должно было повлиять и на польскую политику. породолжение~Продолжение следует
```

### 6.3 Normalized Russian Edition
> [?От] «Михальского» нр один два ноль. Из бюль Польминодел от один [?восемь] и один девять июля [?:] Францпосол в «Варшаве» «Панафие» от имени францпра потребовал у «Скирмунта» точно придерживаться в виленском вопросе указаний францпра. Польминодел [?дало] своему делегату в «Лиге наций» «Аскенази» неограниченные полномочия, поручая ему разрешить «виленский» вопрос согласно плану «Франции», ни в коем случае не допуская срыва переговоров. Мотивом этой уступчивости является факт балтийского союза зпт, укреплению которого «Франция» придает громадное значение, что должно было повлиять и на польскую политику. [?Продолжение] следует.

### 6.4 English Translation
> [From] "Michalski" No. 120. From the bulletin of the Polish Foreign Ministry of 18 and 19 July: The French envoy in "Warsaw", "Panafieu", demanded in the name of the French government that "Skirmunt" strictly adhere in the Vilna question to the instructions of the French government. The Polish Foreign Ministry [gave] its delegate to the "League of Nations", "Askenazy", unlimited full powers, instructing him to settle the "Vilna" question according to the plan of "France", in no case permitting a breakdown of negotiations. The motive of this concession is the fact of the Baltic union, to whose strengthening "France" attaches enormous importance, which was bound to influence Polish policy as well. [To be] continued.

---

## 7. Verification & Companion Files

- `order_005b.tsv` — `pool.tsv`-format row for `005b` (`P9169`, width 30)
- `key.tsv` — byte-identical frozen upstream `targets/swet1921/key.tsv` (`SHA-256 7d0a1868...`)
- `cat9169_verified.json` — full machine-readable verification dataset
- `verify_cat9169.py` — 100% stdlib, read-only verifier (`python -B verify_cat9169.py` exits `0` both in-place and standalone in any temporary directory)
- `ISSUE_DRAFT_cat9169.md` — publication-ready issue draft with byte-identical inline TSVs and ciphertext
- `LICENSE` — scoped MIT License excluding CAW-WBH archival scans
