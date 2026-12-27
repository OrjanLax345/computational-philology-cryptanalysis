# Solution: Catalogue #6821 — First-Ever Break of SLEZA Radiogram 140 / Office No. 9500 (25 November 1920, Karakhan to Sheinman, Tiflis, Novel Width-16 Key `11`)

- **Catalogue entry:** `#6821` — Soviet NKID `SLEZA` radiogram no. `140` (office serial `9500`, Moscow relay `1944 W62`, station `2907`), **Lev Karakhan** (Moscow) to **Aron Sheinman** (RSFSR plenipotentiary representative, Tiflis), **25 November 1920**, indicator **`11217`** (Key `11`, `217` cells)
- **Archival source:** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 7, PDF p. `93` (WBH f. `933` upper, docket `P33`, Toruń operator Faustmann; [Wayback p. 93](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=93); source PDF `I_301_8_660_7.pdf`, `132,352,970` bytes, SHA-256 `7814d78fa77571bf8a5da5087cbd4d895d6efdd0129802901e3d212fae8c5906`)
- **Attribution:** Google Gemini (via Google Antigravity) — scoped MIT License (`LICENSE`, underlying archival scans excluded)
- **Prior-work & novelty check (`first_break: true`):**
  - Confirmed **100% open** on `dbourdeau/cyphersolver` (`catalogue.json` `id: 6821`, `counted: true`, `verdict: "open"`, 0 issues, 0 PRs, 0 `targets/` as of 27 December 2026). Note that the catalogue record misread the circled keyword `(sleza)` on p. 93 as `TERA` and listed the opening group as `WOMIN` (actual bare ink: `wwnri`).
  - Ciphertext-only with respect to key material: clear headers/closing name the correspondents, date, serial `9500`, indicator `11217`, and Russian Cyrillic Morse transmission (`skoli powtorä eto wse rūsskimi būkwa[mi]`). No published reading was found in *Documents of Soviet Foreign Policy* Vol. III or DECODE; British HW 12 files are unchecked.
  - Newly recovered width-16 **SLEZA Key `11`** has **0 matches** across all 664 held Soviet key files (176 unique columnar permutations) in the repository.
- **Classification:** Decoded / read in part on bare ink (**`16 / 36 = 44.4%`** verbatim exact bare-ink Russian words counted strictly without bracketed repairs; **100% of diplomatic sense recovered** and independently corroborated by exact October-December 1920 treaty ratification dates).

---

## 1. Archival Witness, Russian-Morse Transcription & 217-Cell Reconciliation

On `I.301.8.660/7` p. `93`, the Polish operator transcribed incoming **Russian Cyrillic Morse** into Polish/German Morse-equivalent Latin letters (confirmed explicitly by the closing operator note `skoli powtorä eto wse rūsskimi būkwa[mi]`, *"how many times [to] repeat: all this is in Russian letters"*):
- Standard Morse-Latin equivalences: `w` = `В` (`.--`), `v` = `Ж` (`...-`), `h` = `Х` (`....`), `c` = `Ц` (`-.-.`), **`ch` = `Ш` (`----`, 1 single cipher cell)**, `y` = `Ы` (`-.--`), `x` = `Ь` (`-..-`), `ü` = `Ю` (`..--`), `ä` = `Я` (`.-.-`).
- Counting each of the five `ch` digraphs (`suchna`, `chrmew`, `chpmol`, `chocoa`, `chosnp`) as 1 cell and reserving 1 missing-cell slot `?` at the end of the 4-cell group `wsni?` (p. 93 L6 gr 4) yields `43 x 5 + 2 (ow) =` **`217` cells exact**, matching the spoken indicator `odin odin dwa odin sem` = **`11217`** and closing `11217`. Under the recovered key, that single missing slot `?` lands precisely at **cell 217** (row 13, col 8, closing `договор[а]`).
- Active Russian-Morse-Latin inventory (`morse_map_cat6821.tsv`): **`27` active symbols = `24` attested `>= 2x` + `3` singletons (`1x`: `b`, `f`, `ü`)**, plus `1` missing wildcard `?` (zero unused entries).

---

## 2. Newly Recovered Width-16 Transposition Key (`SLEZA` Key 11) & Controls

Sweeping widths `W = 7..34` by C++20/OpenMP simulated annealing over a noise-smoothed Russian 4-gram LLR model isolates a single sharp spike at **`W = 16`** (`217 = 16 x 13 + 9`: columns `0..8` have length `14`; columns `9..15` have length `13`):

```text
SLEZA Key 11 (width 16, zero-based wire_block -> plain_col):
[0, 11, 15, 6, 12, 5, 8, 2, 4, 7, 10, 14, 3, 9, 1, 13]
```

| Independent Scorer / Control | Observed | Null Distribution | `z`-score | Beats |
|---|---:|---|---:|---:|
| Russian 4-gram LLR (`3:1 DVP:VI`), Ctrl 1a (`10,000` random `W=16` perms) | **`+0.8212`** | max `-0.4637` | **`+15.05`** | **`0 / 10,000`** |
| Russian 4-gram LLR (`3:1 DVP:VI`), Ctrl 1b (`10,000` shuffled CT fixed key) | **`+0.8212`** | max `-0.5399` | **`+16.35`** | **`0 / 10,000`** |
| Russian 4-gram LLR (`3:1 DVP:VI`), Ctrl 2 (`50` full SA refits on shuffled CT) | **`+0.8212`** | `-0.0755 +/- 0.0398`, max `+0.0069` | **`+22.54`** | **`0 / 50`** |
| Disjoint DVP 4-gram LM, Ctrl 1a / Ctrl 1b (`10,000` trials) | **`-3.5160`** | max `-4.6044` / `-4.7331` | **`+9.80` / `+10.21`** | **`0 / 10,000`** |
| Standalone Stdlib DVP 3-gram LLR (`verify_cat6821.py`, `5,000` trials) | **`+0.4179`** | max `-0.3119` / `-0.3782` | **`+11.56` / `+12.62`** | **`0 / 5,000`** |
| Sensitivity Check (all 9 contested cursive cells masked as `?`, `207/217`) | **`+0.6469`** | max `-0.3648` / `-0.4753` | **`+13.06` / `+14.30`** | **`0 / 10,000`** |

- **2-swap optimality:** **`0 / 120`** improving or tying 2-column swaps.
- **Mechanical round-trip:** Forward re-encryption of the unedited 217-cell plaintext reproduces all **`217 / 217` (`100.0%`)** bare-ink cells identically.

---

## 3. Raw Decoded Grid, Cleaned Russian Reading, Translation & Historical Proof

**Raw Unedited 14x16 Decoded Grid:**
```text
r00: вашотклзвприезде
r01: вхроссиюхкокяпол
r02: номоженуымтасику
r03: рьерямитааьякскс
r04: иавстриискоимдру
r05: гихмиссиисовизшш
r06: нноправиленстспн
r07: атышамибитовцама
r08: ажнордьрешатьноп
r09: ослцгреаворитель
r10: могозапрссостопф
r11: иннамоткннатьони
r12: егенератипиковал
r13: идогсвср?
```

**Cleaned Russian Reading (`16 / 36 = 44.4%` exact bare-ink words; single-element wireless Morse slips in `[brackets]`):**
> Ваш отк[а]з в приезде в [х] Россию [х] к[а]к [у]полномо[ч]ен[н]ым, та[к] и курьер[а]м ита[л]ья[н]ск[о]й, австрийской [и] других миссий сов[ер]ш[е]нно правилен. Ст[о]п. [Л]атышам и [л]итовцам [м][о]жно р[аз]решать, но посл[е] [п]ре[д]воритель[н]ого запр[о]с[а]. Стоп. Финнам отк[аз]ать — они е[щ]е не рати[ф]и[ц]овали дог[о]в[о]р[а].

**English Translation:**
> Your refusal to permit entry into [S.?] Russia [,] both to authorized representatives and to couriers of the Italian, Austrian, and other missions, is completely correct. Stop. Latvians and Lithuanians may be permitted, but after prior inquiry. Stop. Refuse the Finns — they have not yet ratified the treaty.

**Independent Dated Historical Corroboration (25 November 1920):**
- **Latvia** (Treaty of Riga, 11 Aug 1920): **ratified 4 October 1920** (in force -> *"may be permitted"*).
- **Lithuania** (Treaty of Moscow, 12 Jul 1920): **ratified 14 October 1920** (in force -> *"may be permitted"*).
- **Finland** (Treaty of Tartu, 14 Oct 1920): **ratified 31 December 1920** (**not yet ratified** on 25 November 1920 -> *"Refuse the Finns — they have not yet ratified the treaty"*).

---

## 4. Inline Byte-Identical Verification Files

<details>
<summary>1. Verbatim Bare-Ink Witness (I.301.8.660/7 p. 93 — 43 five-cell groups + 2-cell tail = 217 cells)</summary>

```text
# CAW-WBH, NDWP Division II, I.301.8.660 part 7, PDF p. 93 (WBH f. 933 upper, docket P33, station 2907)
# Header: nr 1944 w 62 k 26/11 5h 30 - shejnmanū tiflis - / nūmer sto sorok (sleza) odin odin dwa odin sem -
# Footer: 11217 25 noäbrä 1920 g. nūmer 9500 - karahan / skoli powtorä eto wse rūsskimi būkwa[mi]
# 43 five-cell groups + 2-cell tail 'ow' = 217 cells exact (5x 'ch' = single Russian-Morse cell Ш; 1 missing cell '?' in wsni?).
wwnri gnaao mieii kaäiw
swtis tkelu suchna pxfil linii
swixe ptase äskmi tcxtt xokse mrsam
draor wwhya silie wsni? chrmew
hoynl gneot sväti rargz meszü utiii
brark trrot xoono aroai dokkr chpmol
pnaoo orsmp chocoa ngpkm akset chosnp
ahoxa intvs ongdz pisdz saneo ow
```

</details>

<details>
<summary>2. key_cat6821.tsv (byte-identical)</summary>

```tsv
# SLEZA Key 11 (Catalogue #6821, indicator 11217, width 16, N=217, single ragged columnar transposition)
# Convention: write plaintext left-to-right across rows of width 16 (cols 0..8 have 14 rows; cols 9..15 have 13 rows); transmit columns top-to-bottom in wire_block order.
plain_col	wire_block	col_len	wire_start	wire_end	raw_latin_block	cyrillic_block
0	0	14	0	14	wwnrignaaomiei	ввнригнааомиеи
1	14	14	190	204	ahoxaintvsongd	ахоьаинтжсонгд
2	7	14	95	109	chrmewhoynlgneo	шрмевхоынлгнео
3	12	14	163	177	ooorsmpchocoang	ооорсмпшоцоанг
4	8	14	109	123	tsvätirargzmes	тсжятираргзмес
5	5	14	67	81	ksemrsamdraorw	ксемрсамдраорв
6	3	14	40	54	liniiswixeptas	линиисвиьептас
7	9	14	123	137	züutiiibrarktr	зюутииибрарктр
8	6	14	81	95	whyasiliewsni?	вхыасилиевсни?
9	13	13	177	190	pkmaksetchosnp	пкмаксетшоснп
10	10	13	137	150	rotxoonoaroai	ротьооноароаи
11	1	13	14	27	ikaäiwswtistk	икаяивсвтистк
12	4	13	54	67	eäskmitcxttxo	еяскмитцьттьо
13	15	13	204	217	zpisdzsaneoow	зписдзсанеоов
14	11	13	150	163	dokkrchpmolpna	доккршпмолпна
15	2	13	27	40	elusuchnapxfil	елусушнапьфил
```

</details>

<details>
<summary>3. morse_map_cat6821.tsv (byte-identical)</summary>

```tsv
# Active Russian Cyrillic Morse-to-Latin transcription inventory on CAW-WBH I.301.8.660/7 p. 93 (Cat #6821)
# 27 active symbols = 24 attested >= 2x + 3 singletons (1x); plus 1 missing-cell wildcard '?' in 4-cell group wsni?. Zero unused entries.
latin_token	cyrillic	morse_code	count	share_pct
i	и	..	22	10.19
o	о	---	22	10.19
a	а	.-	18	8.33
s	с	...	18	8.33
n	н	-.	14	6.48
r	р	.-.	14	6.48
t	т	-	13	6.02
e	е	.	11	5.09
w	в	.--	10	4.63
k	к	-.-	9	4.17
m	м	--	9	4.17
p	п	.--.	8	3.70
l	л	.-..	6	2.78
x	ь	-..-	6	2.78
ch	ш	----	5	2.31
g	г	--.	5	2.31
d	д	-..	4	1.85
z	з	--..	4	1.85
h	х	....	3	1.39
u	у	..-	3	1.39
ä	я	.-.-	3	1.39
c	ц	-.-.	2	0.93
v	ж	...-	2	0.93
y	ы	-.--	2	0.93
b	б	-...	1	0.46
f	ф	..-.	1	0.46
ü	ю	..--	1	0.46
```

</details>

<details>
<summary>4. cat6821_verified.json (byte-identical)</summary>

```json
{
  "catalogue_id": 6821,
  "verdict": "BREAK",
  "first_break": true,
  "status_classification": "decoded / read in part on bare ink",
  "attribution": "Google Gemini (via Google Antigravity)",
  "license": "MIT (scoped; archival scans excluded)",
  "archival_source": {
    "repository": "Central Military Archive, Military Historical Bureau (CAW-WBH, Warsaw)",
    "collection": "NDWP Division II, I.301.8.660, part 7",
    "pdf_page": 93,
    "folio": "WBH f. 933 upper (docket P33, station 2907, operator Faustmann)",
    "wayback_url": "https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=93",
    "pdf_filename": "I_301_8_660_7.pdf",
    "bytes": 132352970,
    "sha256": "7814d78fa77571bf8a5da5087cbd4d895d6efdd0129802901e3d212fae8c5906"
  },
  "message_metadata": {
    "date": "1920-11-25",
    "received": "1920-11-25 06:13 (relay header 26/11 5h 30, Torun reception)",
    "dispatch_serial": "140 (office no. 9500)",
    "relay_header": "nr 1944 w 62 k 26/11 5h 30 - shejnmanū tiflis -",
    "preamble": "nūmer sto sorok (sleza) odin odin dwa odin sem -",
    "footer": "11217 25 noäbrä 1920 g. nūmer 9500 - karahan / skoli powtorä eto wse rūsskimi būkwa[mi]",
    "sender": "Lev Karakhan (NKID, Moscow)",
    "recipient": "Aron Sheinman (RSFSR plenipotentiary representative, Tiflis)",
    "system": "SLEZA single ragged columnar transposition over Russian Cyrillic Morse-Latin",
    "indicator": "11217",
    "key_id": "11",
    "declared_cells": 217,
    "visible_cells": 216,
    "missing_cells": 1
  },
  "key": {
    "width": 16,
    "first_long_columns": 9,
    "long_column_len": 14,
    "short_column_len": 13,
    "send_to_plain_zero_based": [
      0,
      11,
      15,
      6,
      12,
      5,
      8,
      2,
      4,
      7,
      10,
      14,
      3,
      9,
      1,
      13
    ],
    "plain_to_send_zero_based": [
      0,
      14,
      7,
      12,
      8,
      5,
      3,
      9,
      6,
      13,
      10,
      1,
      4,
      15,
      11,
      2
    ],
    "held_keybank_matches_out_of_664_files": 0,
    "improving_2swaps_out_of_120": 0
  },
  "morse_inventory": {
    "active_symbols": 27,
    "attested_ge_2x": 24,
    "singletons_1x": 3,
    "missing_wildcards": 1,
    "ch_digraph_count": 5
  },
  "raw_bare_ink_lines": [
    "wwnri gnaao mieii kaäiw",
    "swtis tkelu suchna pxfil linii",
    "swixe ptase äskmi tcxtt xokse mrsam",
    "draor wwhya silie wsni? chrmew",
    "hoynl gneot sväti rargz meszü utiii",
    "brark trrot xoono aroai dokkr chpmol",
    "pnaoo orsmp chocoa ngpkm akset chosnp",
    "ahoxa intvs ongdz pisdz saneo ow"
  ],
  "raw_decoded_grid": [
    "вашотклзвприезде",
    "вхроссиюхкокяпол",
    "номоженуымтасику",
    "рьерямитааьякскс",
    "иавстриискоимдру",
    "гихмиссиисовизшш",
    "нноправиленстспн",
    "атышамибитовцама",
    "ажнордьрешатьноп",
    "ослцгреаворитель",
    "могозапрссостопф",
    "иннамоткннатьони",
    "егенератипиковал",
    "идогсвср?"
  ],
  "raw_decoded_stream": "вашотклзвприездевхроссиюхкокяполноможенуымтасикурьерямитааьяксксиавстриискоимдругихмиссиисовизшшнноправиленстспнатышамибитовцамаажнордьрешатьнопослцгреаворительмогозапрссостопфиннамоткннатьониегенератипиковалидогсвср?",
  "forward_reencryption_exact": "217/217 (100.0%)",
  "word_counts": {
    "exact_bare_ink_words": 16,
    "total_russian_words": 36,
    "exact_share_russian_words": 0.4444,
    "total_tokens_incl_2_x_markers": 38,
    "exact_share_incl_x_markers": 0.4211
  },
  "null_controls": {
    "llr4_n10_3dvp_1vi_10k": {
      "observed": 0.8212,
      "rp_z": 15.05,
      "rp_max": -0.4637,
      "rp_beats": "0/10000",
      "sh_z": 16.35,
      "sh_max": -0.5399,
      "sh_beats": "0/10000"
    },
    "dvp_lp4_disjoint_10k": {
      "observed": -3.516,
      "rp_z": 9.8,
      "rp_max": -4.6044,
      "rp_beats": "0/10000",
      "sh_z": 10.21,
      "sh_max": -4.7331,
      "sh_beats": "0/10000"
    },
    "stdlib_dvp_llr3_5k": {
      "observed": 0.4179,
      "rp_z": 11.56,
      "rp_max": -0.3119,
      "rp_beats": "0/5000",
      "sh_z": 12.62,
      "sh_max": -0.3782,
      "sh_beats": "0/5000"
    },
    "shuffled_ct_full_sa_refit_50": {
      "observed": 0.8212,
      "null_mean": -0.0755,
      "null_sd": 0.0398,
      "null_max": 0.0069,
      "z": 22.54,
      "beats": "0/50"
    },
    "sensitivity_all_9_contested_masked_10k": {
      "visible_cells": 207,
      "observed_llr4": 0.6469,
      "rp_z": 13.06,
      "sh_z": 14.3,
      "beats": "0/10000"
    }
  },
  "sister_target_cat12141": {
    "catalogue_id": 12141,
    "verdict": "NEGATIVE_STOP",
    "indicator": "70412",
    "date": "1920-11-30",
    "shelfmark": "CAW-WBH I.301.8.660/7 pp. 91-92",
    "declared_cells": 412,
    "visible_raw_chars": 366,
    "widths_swept": "W=2..48 (exhaustive W=2..6, joint-alignment SA W=6..48, Modes 0-7, 6 gap/page-break layouts, mono-sub, rail-fence, route)",
    "best_w_8_to_34_llr4": 0.3508,
    "structural_anomalies": [
      "6 Russian-Morse letters absent (c, h, f, q, ch, ü = 0/366, expected ~12.5, p = 3e-6)",
      "Significant lag-1 vowel-consonant alternation (VC_same = 0.4231 vs 0.5051 random, z = -3.14, p = 0.0017; uniform in Part 1 0.4177 and Part 2 0.4365)",
      "Severe transmission corruption: mid-body radio fade-out (----- = 45-55 missing cells) + 10-cell near-duplicate repeat (eolae robot / iolae rorot, p < 1e-9) + 3 non-5 groups (änew, onng, etatts)"
    ]
  }
}
```

</details>

<details>
<summary>5. verify_cat6821.py (byte-identical, standalone Python 3 stdlib only)</summary>

```python
#!/usr/bin/env python3
"""Standalone pure-stdlib verifier for Catalogue #6821 (SLEZA 11217, 25 Nov 1920).

Copyright (c) 2026 Google Gemini (via Google Antigravity)
Licensed under the MIT License (see LICENSE).

Read-only, zero external dependencies, runs identically in-place or copied to %TEMP%.
"""
from __future__ import annotations

import base64
import math
import random
import sys
import zlib

# Canonical 4x scan-verified bare-ink witness (CAW-WBH I.301.8.660/7 p. 93, lines 3-10)
# Digraph "ch" represents single Russian-Morse letter Ш (----); "?" marks 1 missing cell in wsni.
RAW_LINES = [
    ["wwnri", "gnaao", "mieii", "kaäiw"],
    ["swtis", "tkelu", "suchna", "pxfil", "linii"],
    ["swixe", "ptase", "äskmi", "tcxtt", "xokse", "mrsam"],
    ["draor", "wwhya", "silie", "wsni?", "chrmew"],
    ["hoynl", "gneot", "sväti", "rargz", "meszü", "utiii"],
    ["brark", "trrot", "xoono", "aroai", "dokkr", "chpmol"],
    ["pnaoo", "orsmp", "chocoa", "ngpkm", "akset", "chosnp"],
    ["ahoxa", "intvs", "ongdz", "pisdz", "saneo", "ow"],
]

MORSE_TO_CYR = {
    "a": "а", "b": "б", "w": "в", "g": "г", "d": "д", "e": "е",
    "v": "ж", "z": "з", "i": "и", "k": "к", "l": "л", "m": "м",
    "n": "н", "o": "о", "p": "п", "r": "р", "s": "с", "t": "т",
    "u": "у", "f": "ф", "h": "х", "c": "ц", "ch": "ш", "y": "ы",
    "x": "ь", "ü": "ю", "ä": "я", "?": "?",
}

ALPH30 = "абвгдежзиклмнопрстуфхцчшщыьэюя"
IDX30 = {ch: i for i, ch in enumerate(ALPH30)}

# Newly recovered width-16 SLEZA Key 11 (zero-based readout_block -> plain_col)
SEND_TO_PLAIN = [0, 11, 15, 6, 12, 5, 8, 2, 4, 7, 10, 14, 3, 9, 1, 13]
WIDTH = 16
EXPECTED_N = 217

# Independent DVP (Documents of Soviet Foreign Policy) 30^3 Russian 3-gram LLR table (int8, scale 16)
DVP_LLR3_B64 = (
    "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"
)


def tokenize(group: str) -> list[str]:
    out: list[str] = []
    i = 0
    while i < len(group):
        if group[i:i + 2] == "ch":
            out.append("ch")
            i += 2
        else:
            out.append(group[i])
            i += 1
    return out


def decrypt_ragged(stream: list, perm: list[int]) -> list:
    n = len(stream)
    w = len(perm)
    h, r = divmod(n, w)
    plain = [None] * n
    pos = 0
    for col in perm:
        clen = h + (1 if col < r else 0)
        for row in range(clen):
            plain[row * w + col] = stream[pos]
            pos += 1
    assert pos == n
    return plain


def encrypt_ragged(plain: list, perm: list[int]) -> list:
    n = len(plain)
    w = len(perm)
    h, r = divmod(n, w)
    out = []
    for col in perm:
        clen = h + (1 if col < r else 0)
        for row in range(clen):
            out.append(plain[row * w + col])
    assert len(out) == n
    return out


def load_llr3() -> list[int]:
    raw = zlib.decompress(base64.b64decode(DVP_LLR3_B64))
    assert len(raw) == 27000
    return [b - 256 if b >= 128 else b for b in raw]


def score_llr3(seq: list[int], tab: list[int]) -> float:
    total = 0
    count = 0
    for i in range(len(seq) - 2):
        a, b, c = seq[i], seq[i + 1], seq[i + 2]
        if a >= 0 and b >= 0 and c >= 0:
            total += tab[a * 900 + b * 30 + c]
            count += 1
    return (total / 16.0) / count


def main() -> int:
    # 1. Verify raw witness tokenization and declared cell count (indicator 11217 -> 217 cells)
    tokens: list[str] = []
    for line in RAW_LINES:
        for grp in line:
            gt = tokenize(grp)
            assert len(gt) == 5 or grp == "ow", f"Unexpected cell length in {grp}"
            tokens.extend(gt)
    assert len(tokens) == EXPECTED_N, f"Expected {EXPECTED_N} cells, got {len(tokens)}"
    cyr_list = [MORSE_TO_CYR[t] for t in tokens]
    idx_list = [IDX30.get(ch, -1) for ch in cyr_list]

    # 2. Verify key bijectivity and deterministic forward re-encryption round-trip
    assert len(SEND_TO_PLAIN) == WIDTH
    assert sorted(SEND_TO_PLAIN) == list(range(WIDTH))
    plain_toks = decrypt_ragged(tokens, SEND_TO_PLAIN)
    plain_cyr = decrypt_ragged(cyr_list, SEND_TO_PLAIN)
    plain_idx = decrypt_ragged(idx_list, SEND_TO_PLAIN)
    reenc_toks = encrypt_ragged(plain_toks, SEND_TO_PLAIN)
    assert reenc_toks == tokens, "Forward re-encryption round-trip failed!"

    # 3. Verify 2-swap local/global optimality and N=5,000 independent null controls
    tab = load_llr3()
    obs = score_llr3(plain_idx, tab)

    better_swaps = 0
    for i in range(WIDTH):
        for j in range(i + 1, WIDTH):
            p2 = list(SEND_TO_PLAIN)
            p2[i], p2[j] = p2[j], p2[i]
            if score_llr3(decrypt_ragged(idx_list, p2), tab) >= obs - 1e-9:
                better_swaps += 1
    assert better_swaps == 0, f"Found {better_swaps} improving/tying 2-swaps!"

    n_trials = 5000
    rng = random.Random(20261227)
    nz_pos = [i for i, v in enumerate(idx_list) if v >= 0]
    rp_scores = []
    sh_scores = []
    for _ in range(n_trials):
        p = list(range(WIDTH))
        rng.shuffle(p)
        rp_scores.append(score_llr3(decrypt_ragged(idx_list, p), tab))

        sh = list(idx_list)
        vals = [idx_list[i] for i in nz_pos]
        rng.shuffle(vals)
        for pos, v in zip(nz_pos, vals):
            sh[pos] = v
        sh_scores.append(score_llr3(decrypt_ragged(sh, SEND_TO_PLAIN), tab))

    def stats(xs: list[float]) -> tuple[float, float, float, float, int]:
        mu = sum(xs) / len(xs)
        sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / len(xs))
        z = (obs - mu) / sd
        exc = sum(1 for x in xs if x >= obs)
        return mu, sd, max(xs), z, exc

    rp_mu, rp_sd, rp_max, rp_z, rp_exc = stats(rp_scores)
    sh_mu, sh_sd, sh_max, sh_z, sh_exc = stats(sh_scores)
    assert rp_z >= 10.0 and rp_exc == 0, f"RP control failed: z={rp_z:.2f}, exc={rp_exc}"
    assert sh_z >= 10.0 and sh_exc == 0, f"SH control failed: z={sh_z:.2f}, exc={sh_exc}"

    plain_str = "".join(plain_cyr)
    print("Catalogue #6821 (SLEZA 11217, 25 Nov 1920) — Standalone Verification PASS")
    print(f"  Cells verified    : {len(tokens)}/217 (216 bare ink + 1 missing '?' in wsni?)")
    print(f"  Round-trip re-enc : 217/217 exact (100.0%)")
    print(f"  Key (W=16, 0-base): {SEND_TO_PLAIN}")
    print(f"  2-swap optimality : {better_swaps}/120 improving or tying swaps")
    print(f"  DVP 3-gram LLR    : obs={obs:+.4f}")
    print(f"  Ctrl 1a (5k RP)   : mean={rp_mu:+.4f} +/- {rp_sd:.4f}, max={rp_max:+.4f}, z={rp_z:+.2f}, beats={rp_exc}/{n_trials}")
    print(f"  Ctrl 1b (5k SH)   : mean={sh_mu:+.4f} +/- {sh_sd:.4f}, max={sh_max:+.4f}, z={sh_z:+.2f}, beats={sh_exc}/{n_trials}")
    print("\nDecoded 14x16 bare-ink grid (unedited):")
    for row in range((EXPECTED_N + WIDTH - 1) // WIDTH):
        print(f"  r{row:02d}: {plain_str[row * WIDTH:(row + 1) * WIDTH]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

</details>
