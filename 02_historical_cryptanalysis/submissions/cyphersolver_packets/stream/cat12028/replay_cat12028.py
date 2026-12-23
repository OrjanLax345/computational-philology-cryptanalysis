#!/usr/bin/env python3
"""Deterministic replay and generator for Cat #12028 (German General Staff Balkan attache telegrams, Nov 1915 - Jan 1916).

Read-only by default; pass --write to regenerate verified_cat12028.json, TSVs,
REPORT_cat12028.md, and STAGED_ISSUE_CAT12028.md.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
IA_DIR = HERE / "_ia"

# ---------------------------------------------------------------------------
# Primary NARA RG 242 T1022 TIFF metadata (SHA-256 recorded for disk checks)
# ---------------------------------------------------------------------------
NARA_SCANS = [
    {
        "file": "T1022-0854-00310.tif",
        "roll": 854,
        "naid": "336609854",
        "frame": 310,
        "date": "1915-11-11",
        "role": "Unprefixed reciprocal cipher words (wysuoar, utnyjusy, hesla, oter)",
        "bytes": 35910478,
        "sha256": "",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0854/T1022-0854-00310.tif",
    },
    {
        "file": "T1022-0854-00438.tif",
        "roll": 854,
        "naid": "336609854",
        "frame": 438,
        "date": "1915-12-12",
        "role": "nara242-att-02 to Athens (14 qe-prefixed tokens, 40692/47692/49192)",
        "bytes": 35910478,
        "sha256": "",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0854/T1022-0854-00438.tif",
    },
    {
        "file": "T1022-0854-00447.tif",
        "roll": 854,
        "naid": "336609854",
        "frame": 447,
        "date": "1915-12-14",
        "role": "Athens telegram (11 qe-prefixed tokens, 41492/41692/46353, closing 40692 86450 47692 49092)",
        "bytes": 35423558,
        "sha256": "",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0854/T1022-0854-00447.tif",
    },
    {
        "file": "T1022-0854-00475.tif",
        "roll": 854,
        "naid": "336609854",
        "frame": 475,
        "date": "1915-12-29",
        "role": "nara242-att-01 to Athens with collation repeat (41092 30157 42892 41292)",
        "bytes": 34084542,
        "sha256": "",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0854/T1022-0854-00475.tif",
    },
    {
        "file": "T1022-0854-00488.tif",
        "roll": 854,
        "naid": "336609854",
        "frame": 488,
        "date": "1916-01-06",
        "role": "Athens telegram (4 qe-prefixed tokens confirming b<->z both directions)",
        "bytes": 37371222,
        "sha256": "",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0854/T1022-0854-00488.tif",
    },
    {
        "file": "T1022-0759-00895.tif",
        "roll": 759,
        "naid": "336511516",
        "frame": 895,
        "date": "1915-12-22",
        "role": "nara242-att-22 No. 592 to Constantinople (75742, 31040, 53046..98538)",
        "bytes": 36371662,
        "sha256": "",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00895.tif",
    },
    {
        "file": "T1022-0694-01025.tif",
        "roll": 694,
        "naid": "336445789",
        "frame": 1025,
        "date": "1915-12-08",
        "role": "nara242-att-21 (Athens No. 572) and nara242-att-05 (Sofia No. 573) with collation repeats",
        "bytes": 32758524,
        "sha256": "",
        "url": "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0694/T1022-0694-01025.tif",
    },
]

# Embedded 12-pair self-reciprocal involution (q = qe- prefix from Dec 1915; x unattested)
INVOLUTION_PAIRS = [
    ("a", "u"), ("b", "z"), ("c", "g"), ("d", "m"),
    ("e", "o"), ("f", "l"), ("h", "k"), ("i", "y"),
    ("j", "v"), ("n", "t"), ("p", "w"), ("r", "s"),
]

# Strictly separated: ink-verified on downloaded NARA TIFFs vs OCR-only on roll 854
QE_TOKENS = [
    # --- Roll 854 f.310 (11 Nov 1915, unprefixed, ink-verified) ---
    ("r854_f310", "1915-11-11", "ink_verified", False, "wysuoar", "piraeus", "Piraeus"),
    ("r854_f310", "1915-11-11", "ink_verified", False, "utnyjusy", "antivari", "Antivari (Montenegro)"),
    ("r854_f310", "1915-11-11", "ink_verified", False, "hesla", "korfu", "Corfu"),
    ("r854_f310", "1915-11-11", "ink_verified", False, "oter", "enos", "Enos (Thrace/Aegean)"),
    # --- Roll 854 f.438 (12 Dec 1915, att-02, qe-prefixed, ink-verified) ---
    ("r854_f438", "1915-12-12", "ink_verified", True, "qekelldutt", "hoffmann", "surname Hoffmann"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qegemo", "code", "Code"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qeheotodutt", "koenemann", "surname Koenemann"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qehsytcz", "kringb", "raw decoded name/code kringb (b<->z)"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qewysuor", "piraes", "Piraeus (clerk omission of cipher 'a' -> plain 'u')"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qecofucosnot", "gelagerten", "gelagerten"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qedamser", "mudros", "Mudros (Lemnos)"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qehesla", "korfu", "Corfu (occ 1/2)"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qelathnyetyosn", "funktioniert", "funktioniert"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qehesla", "korfu", "Corfu (occ 2/2)"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qehupufu", "kawala", "Kavala (spelled Kawala)"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qedyfer", "milos", "Milos"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qetez", "nob", "raw decoded token nob (context: 13046 [nob] Nr. roemisch 6)"),
    ("r854_f438", "1915-12-12", "ink_verified", True, "qeseodyrgk", "roemisch", "roemisch (before 40692 = 6)"),
    # --- Roll 854 f.447 (14 Dec 1915, qe-prefixed, ink-verified) ---
    ("r854_f447", "1915-12-14", "ink_verified", True, "qetygutmser", "nicandros", "name Nicandros"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "qedosbutyr", "merzanis", "name Merzanis"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "qehujufu", "kavala", "Kavala (spelled Kavala; occ 1/3)"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "qeutcofer", "angelos", "name Angelos"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "qepulyur", "wafias", "name Wafias (raw decoded)"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "qemsudu", "drama", "Drama (Macedonia)"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "qelsymosygy", "friderici", "surname Friderici"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "qehujufu", "kavala", "Kavala (occ 2/3)"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "qedunkyfmo", "mathilde", "name Mathilde"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "gehekf", "kohl", "surname/word Kohl (clerk prefix typo: tape prints ge- for qe-; OCR on f.448 misreads k->l as gehelf)"),
    ("r854_f447", "1915-12-14", "ink_verified", True, "qehujufu", "kavala", "Kavala (occ 3/3)"),
    # --- Roll 854 f.488 (6 Jan 1916, qe-prefixed, ink-verified) ---
    ("r854_f488", "1916-01-06", "ink_verified", True, "qegkufgkymygo", "chalchidice", "Chalchidice (Chalkidiki)"),
    ("r854_f488", "1916-01-06", "ink_verified", True, "qeridy", "symi", "Symi (Dodecanese)"),
    ("r854_f488", "1916-01-06", "ink_verified", True, "qezamsad", "budrum", "Bodrum (Budrum)"),
    ("r854_f488", "1916-01-06", "ink_verified", True, "qegurnoffesybe", "castellorizo", "Castellorizo"),
    # --- Roll 854 OCR-only corroboration (not image-downloaded in this packet) ---
    ("r854_f310", "1915-11-11", "ocr_only", False, "uryunyrgkot", "asiatischen", "asiatischen (below crop)"),
    ("r854_f310", "1915-11-11", "ocr_only", False, "had", "kum", "Kum (with hufory = Kum Kalesi)"),
    ("r854_f310", "1915-11-11", "ocr_only", False, "hufory", "kalesi", "Kalesi (with had = Kum Kalesi)"),
    ("r854_f311", "1915-11-11", "ocr_only", False, "umutu", "adana", "Adana"),
    ("r854_f311", "1915-11-11", "ocr_only", False, "risyrgkot", "syrischen", "syrischen"),
    ("r854_f311", "1915-11-11", "ocr_only", False, "uociwnyrgkot", "aegyptischen", "aegyptischen"),
    ("r854_f311", "1915-11-11", "ocr_only", False, "uzrefan", "absolut", "absolut"),
    ("r854_f457", "1915-12-16", "ocr_only", True, "qeseodyrgk", "roemisch", "roemisch (before 40692 7346)"),
    ("r854_f539", "1916-01-18", "ocr_only", True, "qedeturnys", "monastir", "Monastir"),
    ("r854_f542", "1916-01-19", "ocr_only", True, "qeuociwnot", "aegypten", "Aegypten"),
    ("r854_f551", "1916-01-21", "ocr_only", True, "qedeturnys", "monastir", "Monastir"),
    ("r854_f551", "1916-01-21", "ocr_only", True, "qelfesytu", "florina", "Florina"),
    ("r854_f551", "1916-01-21", "ocr_only", True, "qerosjygo", "service", "Service"),
    ("r854_f551", "1916-01-21", "ocr_only", True, "qefusyrru", "larissa", "Larissa"),
]

# 5-figure codebook cribs and proven 4xx92 numbers page
CODEBOOK_CRIBS = [
    ("40292", "numbers_page_d145_492", "2", "ocr_only", "r854 f.443-445: 20711 23540 40292"),
    ("40492", "numbers_page_d145_492", "4", "ocr_only", "r854 f.520: 23540 40492 30157 40592 25742 (Nr. 4 vom 5.)"),
    ("40592", "numbers_page_d145_492", "5", "ocr_only", "r854 f.520: 23540 40492 30157 40592 25742 (Nr. 4 vom 5.)"),
    ("40692", "numbers_page_d145_492", "6", "ink_verified", "r854 f.438: qeseodyrgk 40692 = roemisch 6 (VI); closing marker across Dec 1915-Jan 1916"),
    ("40992", "numbers_page_d145_492", "9", "ocr_only", "r854 f.410: 05451 23540 40992"),
    ("41092", "numbers_page_d145_492", "10", "ink_verified", "r854 f.475 (att-01): 23540 41092 30157 42892 41292 (Nr. 10 vom 28.12.)"),
    ("41192", "numbers_page_d145_492", "11", "ocr_only", "r854 f.549: 23540 41192 70316 41592"),
    ("41292", "numbers_page_d145_492", "12", "ink_verified", "r854 f.475 (att-01): 42892 41292 (28.12.); also r854 f.477, f.482"),
    ("41492", "numbers_page_d145_492", "14", "ink_verified", "r854 f.447: 23540 41492 46353 41692; r854 f.477: 14, 16, 18, 20, 22"),
    ("41592", "numbers_page_d145_492", "15", "ocr_only", "r854 f.520, f.549"),
    ("41692", "numbers_page_d145_492", "16", "ink_verified", "r854 f.447: 23540 41492 46353 41692; r854 f.477: 14, 16, 18, 20, 22"),
    ("41792", "numbers_page_d145_492", "17", "ocr_only", "r854 f.539 (18 Jan 1916): 23540 41792"),
    ("41892", "numbers_page_d145_492", "18", "ocr_only", "r854 f.477: 41492 64433 41692 64433 41892 64433 42092 64433 42292"),
    ("42092", "numbers_page_d145_492", "20", "ocr_only", "r854 f.477, f.542 (19 Jan 1916): 23540 42092"),
    ("42292", "numbers_page_d145_492", "22", "ocr_only", "r854 f.477, f.551 (21 Jan 1916): 42292"),
    ("42892", "numbers_page_d145_492", "28", "ink_verified", "r854 f.475 (att-01, 29 Dec 1915): 30157 42892 41292 (vom 28.12.)"),
    ("42992", "numbers_page_d145_492", "29", "ocr_only", "r854 f.477 (30 Dec 1915): 30157 42992 25742 41292 25742 (vom 29.12.)"),
    ("43192", "numbers_page_d145_492", "31", "ocr_only", "r854 f.482: 23540 47792 30157 43192 25742 41292 25742 (Nr. 77 vom 31.12.)"),
    ("47692", "numbers_page_d145_492", "76_pattern", "ink_verified", "r854 f.438 & f.447 closing before 49192/49092"),
    ("49092", "numbers_page_d145_492", "90_pattern", "ink_verified", "r854 f.447 closing: 40692 86450 47692 49092"),
    ("49192", "numbers_page_d145_492", "91_pattern", "ink_verified", "r854 f.438 closing: 40692 25742 47692 49192 25742"),
    ("23540", "contextual_crib", "Nr.", "ink_verified", "Before 39 (f.438), 41092 (f.475), 41492 46353 41692 (f.447), 578/582/9699/83."),
    ("25742", "contextual_crib", "Punkt (.)", "ink_verified", "Athens sentence separator; 75742 in Constantinople att-22 (f.895)"),
    ("75742", "contextual_crib", "Punkt (.)", "ink_verified", "Constantinople variant of 25742 on r759 f.895 (att-22)"),
    ("30157", "contextual_crib", "vom", "ink_verified", "r854 f.475: 41092 30157 42892 41292 (10 vom 28.12.); also f.477, f.482, f.520"),
    ("46353", "contextual_crib", "und", "ink_verified", "r854 f.447: 23540 41492 46353 41692 (Nr. 14 und 16)"),
    ("64433", "contextual_crib", "comma_or_sep", "ocr_only", "r854 f.477: separates 14, 16, 18, 20, 22; r854 f.438 before wird"),
    ("31040", "contextual_crib", "person_or_rank_noun", "ink_verified", "r759 f.895 (att-22): 'der 31040 kann in jeder hinsicht warm empfohlen werden'"),
]

# Station d1 shift comparison (d2345 identical between Athens & Constantinople/Bucharest)
STATION_D1_PAIRS = [
    ("3046", "13046", "53046", "58230", "30", "closing group 1"),
    ("6169", "36169", "56169", "87261", "61", "closing group (also r672 Bucharest 56169, r759 att-03 56169)"),
    ("8719", "18719", "18719", "25987", "87", "closing group (d1 unchanged)"),
    ("6113", "36113", "96113", "22461", "61", "closing group (also r672 Bucharest 96113)"),
    ("8538", "78538", "98538", "51685", "85", "closing group (also r672 Bucharest 98538)"),
    ("5742", "25742", "75742", "", "57", "Punkt (.)"),
    ("1716", "71716", "51716", "", "17", "att-19 vs att-03/att-22"),
    ("1040", "31040", "31040", "", "10", "person/rank noun (d1 unchanged)"),
    ("5019", "15019", "15019", "", "50", "att-02/19/21 vs att-03 (d1 unchanged)"),
    ("3540", "23540", "23540", "", "35", "Nr. (d1 unchanged)"),
]

# Prior-art transcriptions from dbourdeau/cyphersolver research/hunt_2026-12-22/nara_242/messages.json
# (stored verbatim so standalone verifier works without network or _ia/)
ATHENS_GROUPS_9MSG = {
    "nara242-att-01": "96926 92639 64949 68841 29942 83654 62933 22760 13019 29742 42251 em 05451 23540 41092 30157 42892 41292 62933 96839 01719 79829 16656 42511 64433 08439 62021 16719 13046 92939 36169 23540 10844 34937 31245 40692 86450 8236",
    "nara242-att-02": "96926 92639 von qekelldutt an 92639 31040 36169 bitte qegemo 14453 mit qeheotodutt 53855 92315 mit 09910 62827 qehsytcz 36169 25742 absatz 96926 92639 64949 qewysuor 62933 46718 nach 65631 31037 vom 13 25742 11 25742 23540 39 von 15019 an 57533 38968 e 14934 20811 nicht 16422 werden 67133 64433 70016 62231 mit 03410 14934 von vor qecofucosnot 12274 en 33131 zu 36553 69721 25742 qedamser mit 31221 64433 im 38453 en 21213 30753 25742 absatz 10124 16319 39554 von qehesla 73333 39663 qelathnyetyosn 64433 wird 38457 aus 92650 12253 54363 en 20811 92639 ueber qehesla zu 23735 25742 absatz nach 11460 19634 32573 in qehupufu und 13115 qedyfer als 02639 n 91350 25742 21343 ige 23224 und 16319 31037 13046 qetez 23540 qeseodyrgk 40692 25742 47692 49192 25742",
    "nara242-att-03": "32760 23540 83. 94123 60257 96123 43936 58821 08729 12559 51716 36650 60357 65822 91253 85013 96058 31140 96353 56836 58821 64132 25520 37935 15019 43021 88248 23540 9699 41741 64442 34610 08682 87058 22620 64342 56169 4209",
    "nara242-att-19": "15558 02119 05451 23540 578 62933 22760 15019 63881 88821 05451 23540 12 25742 71716 27311 02119 04239 14456 88821 05451 23540 49992 30157 08010 04619 15358 07758 19480 04239 22760 28824 13046 18719 36113 36169 23540 578 05451 13046 13046 18719 36113 36169 23540 582",
    "nara242-att-20": "71854 04239 14456 69923 05451 22548 60018 84412 92536 61618 30257 06519 65049 07458 65331 73816 88821 64659 04239 79329 05451 38420 61021 67633 07458 78838 07928 40622 55312 09317 18248 61418 39827 14458 65331 55312 24040 61618 60649 01719 26235 73816 88821 68633 19160 05719 66331 99417 49118 25626 30820 03751 26135 39447 38420 68633 19160 12048 88531 27960 61118 53459 22148 17135 80212 65331 55312 09317 22148 46353 80212 07928 38420 55312 92148 13046 36169 40892 36113 78538 589",
    "nara242-att-21": "69923 17858 60018 84412 92636 61618 15019 05451 38420 61021 67633 07458 98888 07928 40622 55312 62933 26135 39447 38420 73354 86450 88821 68633 19160 63833 78538 64559 73254 62149 63518 57547 64559 09317 18248 13046 36169 40892 36113 78538 572",
    "nara242-att-22": "75937 85586 51716 36650 eventuelles 86453 s 82928 57584 55336 linrorch in 13987 06619 zu 09754 75742 der 31040 kann in jeder hinsicht warm empfohlen werden 75742 53046 18719 96113 56169 98538 592",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_involution_map() -> dict[str, str]:
    mp: dict[str, str] = {}
    for a, b in INVOLUTION_PAIRS:
        mp[a] = b
        mp[b] = a
    return mp


def apply_involution(s: str, mp: dict[str, str]) -> str:
    return "".join(mp[c] for c in s)


def compute_all() -> dict[str, Any]:
    mp = build_involution_map()

    # Check scans on disk if _ia/ exists
    scans_out = []
    for rec in NARA_SCANS:
        p = IA_DIR / rec["file"]
        entry = dict(rec)
        if p.is_file():
            entry["bytes"] = p.stat().st_size
            entry["sha256"] = sha256_file(p)
        scans_out.append(entry)

    # Check embedded cipher tokens
    ink_ok = 0
    ink_tot = 0
    ocr_ok = 0
    ocr_tot = 0
    ink_distinct = set()
    ocr_distinct = set()
    letter_counts_ink = collections.Counter()
    letter_counts_all = collections.Counter()
    tok_rows = []
    for src, dt, ev, has_qe, raw, expected_plain, gloss in QE_TOKENS:
        if has_qe:
            assert raw.startswith("qe") or (src == "r854_f447" and raw == "gehekf"), f"unexpected prefix on {raw}"
            body = raw[2:]
        else:
            body = raw
        dec = apply_involution(body, mp)
        roundtrip = (apply_involution(dec, mp) == body)
        ok = (dec == expected_plain) and roundtrip
        if ev == "ink_verified":
            ink_tot += 1
            ink_distinct.add(raw)
            if ok:
                ink_ok += 1
            letter_counts_ink.update(body)
        else:
            ocr_tot += 1
            ocr_distinct.add(raw)
            if ok:
                ocr_ok += 1
        letter_counts_all.update(body)
        tok_rows.append({
            "source": src,
            "date": dt,
            "evidence": ev,
            "prefix_qe": has_qe,
            "raw_token": raw,
            "cipher_body": body,
            "decoded": dec,
            "roundtrip_ok": roundtrip,
            "match_expected": ok,
            "gloss": gloss,
        })

    # Key attestation table
    key_rows = []
    for a, b in INVOLUTION_PAIRS:
        row = {
            "cipher_a": a,
            "cipher_b": b,
            "a_to_b_ink": letter_counts_ink[a],
            "b_to_a_ink": letter_counts_ink[b],
            "a_to_b_all": letter_counts_all[a],
            "b_to_a_all": letter_counts_all[b],
            "bidirectional_ink": letter_counts_ink[a] > 0 and letter_counts_ink[b] > 0,
        }
        key_rows.append(row)

    # Structural stats on the 7 Athens/Constantinople transcribed messages
    all_g5 = []
    for mid, txt in ATHENS_GROUPS_9MSG.items():
        all_g5.extend(t for t in txt.split() if re.fullmatch(r"\d{5}", t))
    uniq_g5 = sorted(set(all_g5))
    d4_zero_count = sum(1 for g in all_g5 if g[3] == "0")

    by45 = collections.defaultdict(list)
    for g in uniq_g5:
        by45[g[3:]].append(int(g[:3]))
    same_d1 = 0
    tot_pairs = 0
    circ_dists = []
    for d45, vs in by45.items():
        if len(vs) >= 2:
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    tot_pairs += 1
                    if vs[i] // 100 == vs[j] // 100:
                        same_d1 += 1
                    dd = abs(vs[i] - vs[j])
                    circ_dists.append(min(dd, 1000 - dd))
    gd1 = collections.Counter(g[0] for g in uniq_g5)
    n_u = len(uniq_g5)
    chance_same_d1 = sum((v / n_u) ** 2 for v in gd1.values())

    # Numbers page 4xx92 verification count
    num_page = [r for r in CODEBOOK_CRIBS if r[1] == "numbers_page_d145_492"]
    exact_num_rows = [r for r in num_page if r[2].isdigit()]
    exact_num_match = sum(1 for r in exact_num_rows if int(r[0][1:3]) == int(r[2]))

    # Verify verified_cat12028.json if SHAs are unavailable (standalone mode)
    existing_vj = HERE / "verified_cat12028.json"
    if existing_vj.is_file() and any(not s["sha256"] for s in scans_out):
        old = json.loads(existing_vj.read_text(encoding="utf-8"))
        old_map = {s["file"]: s["sha256"] for s in old.get("nara_scans", []) if s.get("sha256")}
        for s in scans_out:
            if not s["sha256"] and s["file"] in old_map:
                s["sha256"] = old_map[s["file"]]

    return {
        "catalogue_id": 12028,
        "title": "General Staff code telegrams to the military attachés at Athens, Constantinople and Sofia, November 1915 to January 1916",
        "verdict": "PARTIAL_BREAK",
        "system_summary": "Two-layer system: (1) embedded 12-pair self-reciprocal alphabetical substitution cipher (unprefixed on 11 Nov 1915; qe-prefixed from Dec 1915) — FULLY SOLVED; (2) 5-figure General Staff Balkan attaché codebook (d2d3=line, d1d4d5=page/station-shifted, 4xx92=numbers page 00..99) — PARTIALLY BROKEN (numbers page + station d1 shift + contextual cribs; remainder of codebook open).",
        "prior_art": {
            "source_repo": "dbourdeau/cyphersolver",
            "path": "research/hunt_2026-12-22/nara_242/",
            "notes": "Transcriptions of nara242-att-01..05, 19..22 and initial structural observation (Athens d2d3 vs Sofia d4d5 line numbers, p=0.0002; Bucharest roll 672 match) credited to nara_242. Not previously solved: the 12-pair reciprocal alphabetical cipher, the 4xx92 numbers page, the 30157/46353/64433 cribs, and the d1d4d5 circular clustering.",
        },
        "nara_scans": scans_out,
        "involution_cipher": {
            "pair_count": len(INVOLUTION_PAIRS),
            "unattested_cipher_letters": ["v", "x"],
            "prefix_marker_from_dec1915": "qe",
            "bidirectional_ink_verified_pairs": sum(1 for r in key_rows if r["bidirectional_ink"]),
            "ink_verified_tokens": ink_tot,
            "ink_verified_distinct": len(ink_distinct),
            "ink_verified_decoded_ok": ink_ok,
            "ocr_only_tokens": ocr_tot,
            "ocr_only_distinct": len(ocr_distinct),
            "ocr_only_decoded_ok": ocr_ok,
            "key_rows": key_rows,
            "tokens": tok_rows,
        },
        "codebook_structure": {
            "athens_const_groups_total": len(all_g5),
            "athens_const_groups_unique": len(uniq_g5),
            "d4_equals_zero_count": d4_zero_count,
            "same_d1_given_same_d45": same_d1,
            "same_d45_pair_count": tot_pairs,
            "same_d1_rate": round(same_d1 / tot_pairs, 4) if tot_pairs else 0.0,
            "chance_same_d1_rate": round(chance_same_d1, 4),
            "mean_circular_dist_d123_given_d45": round(sum(circ_dists) / len(circ_dists), 1) if circ_dists else 0.0,
            "uniform_expected_circular_dist": 250.0,
            "numbers_page_exact_verified_count": exact_num_match,
            "numbers_page_exact_total": len(exact_num_rows),
            "numbers_page_ink_verified_count": sum(1 for r in exact_num_rows if r[3] == "ink_verified"),
            "contextual_cribs": [
                {"group": g, "kind": k, "value": v, "evidence": ev, "context": ctx}
                for g, k, v, ev, ctx in CODEBOOK_CRIBS
            ],
            "station_d1_pairs": [
                {"d2345": a, "athens": b, "constantinople_bucharest": c, "sofia": d, "line": li, "note": nt}
                for a, b, c, d, li, nt in STATION_D1_PAIRS
            ],
        },
    }


def emit_tsvs(data: dict[str, Any]) -> None:
    # 1. cat12028_involution_key.tsv
    lines = [
        "# Cat 12028 embedded 12-pair self-reciprocal alphabetical cipher key",
        "# Prefix marker from Dec 1915: qe (unprefixed on 11 Nov 1915 r854 f.310-312); v and x unattested as ciphertext letters",
        "pair\ta_to_b_ink\tb_to_a_ink\ta_to_b_all\tb_to_a_all\tbidirectional_ink",
    ]
    for r in data["involution_cipher"]["key_rows"]:
        lines.append(
            f"{r['cipher_a']}<->{r['cipher_b']}\t{r['a_to_b_ink']}\t{r['b_to_a_ink']}\t"
            f"{r['a_to_b_all']}\t{r['b_to_a_all']}\t{str(r['bidirectional_ink']).lower()}"
        )
    (HERE / "cat12028_involution_key.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # 2. cat12028_qe_words.tsv
    lines = [
        "# Cat 12028 decoded embedded alphabetical cipher tokens (ink_verified strictly separated from ocr_only)",
        "token_id\tsource\tdate\tevidence\tprefix_qe\traw_token\tcipher_body\tdecoded\tgloss",
    ]
    for idx, t in enumerate(data["involution_cipher"]["tokens"], start=1):
        lines.append(
            f"tok{idx:02d}\t{t['source']}\t{t['date']}\t{t['evidence']}\t{str(t['prefix_qe']).lower()}\t"
            f"{t['raw_token']}\t{t['cipher_body']}\t{t['decoded']}\t{t['gloss']}"
        )
    (HERE / "cat12028_qe_words.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # 3. cat12028_codebook_cribs.tsv
    lines = [
        "# Cat 12028 5-figure General Staff codebook numbers page (4xx92) and contextual cribs",
        "group\tkind\tvalue\tevidence\tcontext",
    ]
    for c in data["codebook_structure"]["contextual_cribs"]:
        lines.append(f"{c['group']}\t{c['kind']}\t{c['value']}\t{c['evidence']}\t{c['context']}")
    (HERE / "cat12028_codebook_cribs.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


def emit_docs(data: dict[str, Any]) -> None:
    ic = data["involution_cipher"]
    cs = data["codebook_structure"]
    scans = data["nara_scans"]

    scan_table = "\n".join(
        f"| `{s['file']}` | Roll {s['roll']} f. {s['frame']} ({s['date']}) | `{s['bytes']}` | `{s['sha256']}` |"
        for s in scans
    )
    key_table = "\n".join(
        f"| `{r['cipher_a']} <-> {r['cipher_b']}` | {r['a_to_b_ink']} | {r['b_to_a_ink']} | {r['a_to_b_all']} | {r['b_to_a_all']} | {'yes' if r['bidirectional_ink'] else 'no'} |"
        for r in ic["key_rows"]
    )
    ink_rows = "\n".join(
        f"| `{t['source']}` | `{t['raw_token']}` | `{t['decoded']}` | {t['gloss']} |"
        for t in ic["tokens"] if t["evidence"] == "ink_verified"
    )
    ocr_rows = "\n".join(
        f"| `{t['source']}` | `{t['raw_token']}` | `{t['decoded']}` | {t['gloss']} |"
        for t in ic["tokens"] if t["evidence"] == "ocr_only"
    )
    crib_rows = "\n".join(
        f"| `{c['group']}` | `{c['kind']}` | `{c['value']}` | `{c['evidence']}` | {c['context']} |"
        for c in cs["contextual_cribs"]
    )
    d1_rows = "\n".join(
        f"| `{p['d2345']}` | `{p['athens']}` | `{p['constantinople_bucharest']}` | `{p['sofia'] or '-'}` | `{p['line']}` | {p['note']} |"
        for p in cs["station_d1_pairs"]
    )

    body = f"""## Summary

**Verdict: `PARTIAL_BREAK`** — German General Staff code telegrams to the military attachés at Athens, Constantinople, and Sofia, November 1915 to January 1916 (NARA RG 242, T1022, rolls 694, 695, 759, 854).

We fully broke the **embedded alphabetical substitution cipher** embedded inside these telegrams, recovered the **numbers page (`4xx92`)** and additional contextual cribs of the 5-figure General Staff codebook, and quantified the page/station digit structure linking Athens, Constantinople, Bucharest (roll 672), and Sofia. The remainder of the underlying 5-figure General Staff codebook remains open (it does not match the held 1918 *Satzbuch* / *SBi* line numbers).

## Prior Art & Provenance

- **Existing repository research:** `dbourdeau/cyphersolver` (`research/hunt_2026-12-22/nara_242/`) already transcribed 9 telegrams (`nara242-att-01..05`, `19..22`) and documented that Athens (`d2 d3`), Constantinople (`d1`-shifted), Bucharest (roll 672), and Sofia (`d4 d5`) share one codebook (`p = 0.0002`).
- **New results in this packet (ciphertext-only with respect to key material):**
  1. Complete recovery of the **12-pair self-reciprocal alphabetical involution** (`a<->u, b<->z, c<->g, d<->m, e<->o, f<->l, h<->k, i<->y, j<->v, n<->t, p<->w, r<->s`; unprefixed on 11 Nov 1915 `r.854 f.310-312`, `qe-` prefixed from Dec 1915; `v` and `x` unattested as ciphertext letters) — **{ic['bidirectional_ink_verified_pairs']}/{ic['pair_count']} pairs** verified in **both directions** on full-resolution NARA TIFF scans (and `j -> v` verified `4x` ink + `1x` OCR; `v -> j` unattested).
  2. Verification of **{ic['ink_verified_decoded_ok']}/{ic['ink_verified_tokens']}** ink-verified tokens ({ic['ink_verified_distinct']} distinct) across four full-res scans (`r.854 f.310, f.438, f.447, f.488`), plus **{ic['ocr_only_decoded_ok']}/{ic['ocr_only_tokens']}** separate OCR-only corroborating tokens ({ic['ocr_only_distinct']} distinct) from Roll 854.
  3. Structural break of the **`4xx92` numbers page**: **`{cs['numbers_page_exact_verified_count']}/{cs['numbers_page_exact_total']}`** literal integer mappings (`d2 d3 = n` unshifted, including {cs['numbers_page_ink_verified_count']} ink-verified), plus `23540 = Nr.`, `25742 / 75742 = Punkt (.)`, `30157 = vom`, `46353 = und`, `64433 = comma/separator`, and `31040 = person/rank noun`.
  4. Quantitative proof that Athens `(d1, d4, d5)` encodes a structured page index: `d4 = 0` occurs **`{cs['d4_equals_zero_count']}/{cs['athens_const_groups_total']}`** times; same `d1` given same `d4 d5` occurs **`{cs['same_d1_given_same_d45']}/{cs['same_d45_pair_count']}` ({100*cs['same_d1_rate']:.1f}%)** vs. `{100*cs['chance_same_d1_rate']:.1f}%` chance; mean circular `|d123_i - d123_j|` given `d4 d5` is **`{cs['mean_circular_dist_d123_given_d45']:.1f}`** vs. `250.0` uniform random.

## Primary NARA Scans Inspected (SHA-256)

| File | Frame | Bytes | SHA-256 |
| --- | --- | ---: | --- |
{scan_table}

## Embedded 12-Pair Self-Reciprocal Involution Key

| Pair | a->b (ink) | b->a (ink) | a->b (all) | b->a (all) | Both dirs ink-verified |
| --- | ---: | ---: | ---: | ---: | --- |
{key_table}

## Decoded Embedded Cipher Tokens — Ink-Verified ({ic['ink_verified_tokens']} tokens, {ic['ink_verified_distinct']} distinct)

| Frame | Raw token | Decoded | Gloss / Note |
| --- | --- | --- | --- |
{ink_rows}

## Decoded Embedded Cipher Tokens — OCR-Only Corroboration ({ic['ocr_only_tokens']} tokens, {ic['ocr_only_distinct']} distinct)

| Frame | Raw token | Decoded | Gloss / Note |
| --- | --- | --- | --- |
{ocr_rows}

## Paleographic & Transcription Audit Notes

- **`r.854 f.438` (`att-02`):** `qewysuor` decodes to `piraes` (missing plain `u` / cipher `a` compared to `wysuoar` -> `piraeus` on `f.310`). `qehsytcz` is clearly typed and decodes raw to `kringb`; `qetez` decodes raw to `nob` before `23540 qeseodyrgk 40692` (`Nr. roemisch 6`).
- **`r.854 f.447`:** `qehujufu` (3x) decodes to `kavala` while `f.438` writes `qehupufu` (`kawala`), confirming both `j -> v` and `p <-> w`. On `f.447`, 3x-zoom ink between `qedunkyfmo` and `qehujufu` prints a double-story `g` (`gehekf` -> prefix typo `ge-` for `qe-`, `hekf -> kohl`; OCR on `f.448` misreads `k -> l` as `gehelf`, not the initial `g`). Codegroups read `86450` (OCR `36450`) and `10844` (OCR `10344`).
- **`r.694 f.1025` (`att-21` / `att-05`):** Typewriter `8` prints with a faint/open left side; both text and `vergleichungen` collation repeat confirm `40892` and `78538` on `att-21` and overtyped `24516` / `25950` on `att-05`.
- **`r.759 f.895` (`att-22`):** Clearly typed `linrorch` and `75742` (Constantinople `d1`-variant of `25742`).

## Five-Figure Codebook Structure: `4xx92` Numbers Page & Contextual Cribs

| Group | Kind | Value | Evidence | Context |
| --- | --- | --- | --- | --- |
{crib_rows}

## Station `d1` Shift Comparison (Athens vs. Constantinople/Bucharest vs. Sofia)

| `d2345` | Athens | Constantinople / Bucharest | Sofia | Line | Note |
| --- | --- | --- | --- | --- | --- |
{d1_rows}

## Remaining Gaps

- The underlying 5-figure General Staff Balkan attaché codebook (outside the `4xx92` numbers page and contextual cribs above) is **not recovered** and remains open; held 1918 *Satzbuch* / *SBi* line numbers do not align with `d2 d3` (Athens/Const) or `d4 d5` (Sofia).

## License

MIT License — Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""

    (HERE / "REPORT_cat12028.md").write_text(
        f"# Catalogue 12028: Partial Break — Embedded 12-Pair Reciprocal Cipher, `4xx92` Numbers Page, and Station Structure\n\n{body}",
        encoding="utf-8",
    )

    staged_banner = (
        "> **STAGED ARCHIVE-ONLY** — Not submitted upstream. "
        "MIT License (standing DECODE consent #3041 does not cover archive-only staging without explicit approval).\n\n"
    )
    (HERE / "STAGED_ISSUE_CAT12028.md").write_text(
        f"{staged_banner}# Partial break: catalogue 12028 — German General Staff Balkan attaché telegrams (Nov 1915 – Jan 1916)\n\n{body}",
        encoding="utf-8",
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Replay and optionally regenerate Cat #12028 deliverables.")
    ap.add_argument("--write", action="store_true", help="Write verified JSON, TSVs, and markdown reports.")
    args = ap.parse_args(argv)

    data = compute_all()
    ic = data["involution_cipher"]
    cs = data["codebook_structure"]

    assert ic["ink_verified_decoded_ok"] == ic["ink_verified_tokens"], "ink decode mismatch"
    assert ic["ocr_only_decoded_ok"] == ic["ocr_only_tokens"], "ocr decode mismatch"
    assert ic["bidirectional_ink_verified_pairs"] == 11, "expected 11/12 pairs bidirectional in ink (j->v unidirectional)"

    if args.write:
        (HERE / "verified_cat12028.json").write_text(
            json.dumps(data, indent=2, ensure_ascii=True) + "\n", encoding="utf-8"
        )
        emit_tsvs(data)
        emit_docs(data)
        print("WROTE verified_cat12028.json, 3 TSVs, REPORT_cat12028.md, STAGED_ISSUE_CAT12028.md")
    else:
        print(f"REPLAY_OK (read-only) cat12028: {ic['bidirectional_ink_verified_pairs']}/12 pairs bidir ink, "
              f"{ic['ink_verified_decoded_ok']}/{ic['ink_verified_tokens']} ink tokens, "
              f"{ic['ocr_only_decoded_ok']}/{ic['ocr_only_tokens']} ocr tokens, "
              f"{cs['numbers_page_exact_verified_count']}/{cs['numbers_page_exact_total']} numbers-page exact, "
              f"d4==0: {cs['d4_equals_zero_count']}/{cs['athens_const_groups_total']}, "
              f"same_d1|d45: {cs['same_d1_given_same_d45']}/{cs['same_d45_pair_count']} ({100*cs['same_d1_rate']:.1f}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
