#!/usr/bin/env python3
"""Deterministic replay and report generator for Catalogue 12075 (von Igel J.Nr. 192/16).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Usage:
  python -B replay_cat12075.py          # read-only parity check against generated files
  python -B replay_cat12075.py --write  # regenerate JSON, TSVs, and REPORT_cat12075.md
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent

SCAN_MANIFEST = [
    {"file": "r260_1023.jpg", "frame": 1023, "bytes": 675180, "sha256": "fd29661d3bf4e92f22c2c7460eb0bf591d52797d1547f727b60f5ca68ce35884", "role": "Primary target: J.Nr. 192/16, New York, 3 March 1916 (weak speckled negative)."},
    {"file": "r260_1024.jpg", "frame": 1024, "bytes": 642587, "sha256": "fe0d579fb53142418154b4fb6bb0f4460e12c956b857cb7a011e39eca172873a", "role": "Discovery: contemporary handwritten partial-plaintext worksheet of J.Nr. 192/16 itself."},
    {"file": "r260_1026.jpg", "frame": 1026, "bytes": 368948, "sha256": "3fd0e2a90abb1b81819f0e9590dde8466385e37c4276726a3bc1fd10c4adccff", "role": "Bureau of Investigation glossary p. 1 (0087-2883)."},
    {"file": "r260_1027.jpg", "frame": 1027, "bytes": 354570, "sha256": "8092996738d4b8347d81d51203fa3846394db31c823a7fcbf42b471441ddf1dc", "role": "Bureau of Investigation glossary p. 2 (3433-6121)."},
    {"file": "r260_1028.jpg", "frame": 1028, "bytes": 347910, "sha256": "9cbc9e3d3e469968e730e40760b6efc93c4162607c3aa0ab4993784b1fa26ebf", "role": "Bureau of Investigation glossary p. 3 (6204-25553)."},
    {"file": "r260_1029.jpg", "frame": 1029, "bytes": 349333, "sha256": "689dcb95c26aeea56082b350f2d0df2a478b55cca119bba00ca5b4db0cf40a47", "role": "Bureau of Investigation glossary p. 4 (28128-89651)."},
    {"file": "r260_1030.jpg", "frame": 1030, "bytes": 418500, "sha256": "f2dd8df2a24fb0d7aa2c37f653686a7e304a113812b168ca15d443900b81fabf", "role": "Bureau of Investigation glossary p. 5 (90026-99635)."},
    {"file": "r260_1089.jpg", "frame": 1089, "bytes": 480757, "sha256": "170763be5b13d971de716546b6a27951a773ccf38186a778bc4593802c0b1f29", "role": "Parallel J.No. 245/16 (21 March 1916) coded text; signature 13232 46729 46819."},
    {"file": "r260_1090.jpg", "frame": 1090, "bytes": 529929, "sha256": "1169200030dba427ce544be01da6c7334f79198323c37e60034b46febcf8a14d", "role": "Parallel J.No. 245/16 interlinear German decrypt signed K.N.St."},
    {"file": "r260_1336.jpg", "frame": 1336, "bytes": 385070, "sha256": "4aa63f181cefe5142f3bd1b577f8354da50b61706a45ec4a1b4c8fc710e9ec25", "role": "Duplicate Bureau glossary p. 1 (Ex. 63)."},
    {"file": "r260_1337.jpg", "frame": 1337, "bytes": 326033, "sha256": "2a34f54426a399e31055b49c091413b22ed112cd61ddd085f1abd8cde0d2cfc1", "role": "Duplicate Bureau glossary p. 2 (Ex. 63)."},
    {"file": "r260_1338.jpg", "frame": 1338, "bytes": 325470, "sha256": "d2a27c7c0dc2a7a135b65f5e831d56c8a7f0127a20c17ca75ac90e31aae272a9", "role": "Duplicate Bureau glossary p. 3 (Ex. 63)."},
    {"file": "r260_1339.jpg", "frame": 1339, "bytes": 378883, "sha256": "17767775036a5dd14617f51257d024982f80e5cb0fb17ec7f9efcef4bcd6a659", "role": "Duplicate Bureau glossary p. 4 (Ex. 63)."},
    {"file": "r260_1340.jpg", "frame": 1340, "bytes": 363277, "sha256": "7cc080a16caa83ff08ecf82b8691caddfce0fe0bfce3d4062ee321202e3c2c7f", "role": "Duplicate Bureau glossary p. 5 (Ex. 63)."},
    {"file": "r260_1348.jpg", "frame": 1348, "bytes": 345096, "sha256": "a9209afe7427cb94d9569f578486470a180c6404d5455f92735ff95ed42f364b", "role": "Interlinear English decode of J.No. 303/16 reference message (4- and 5-digit keys)."},
    {"file": "r260_1372.jpg", "frame": 1372, "bytes": 535174, "sha256": "bd5dbae93f97fc5f862b05ac425447f3e6f81058039d163c5521077cc636548c", "role": "J.Nr. 303/16 (7 April 1916, K.N.St.) coded text (Chakrabarty)."},
    {"file": "r260_1375.jpg", "frame": 1375, "bytes": 540020, "sha256": "8fd7a2ba4898b804170b8f78d3ea86dccc2fd37ff513da94bddfd8217ec3c166", "role": "J.Nr. 303/16 English copy signed K.N.St. (Military Information Bureau)."},
    {"file": "r260_1376.jpg", "frame": 1376, "bytes": 442648, "sha256": "ab7b9d29ff8c1fcd0d44de1ee9248ac7afb021771ce5617231c8fbfe8e656776", "role": "J.Nr. 303/16 plaintext & word-level code breakdown."},
]

# Consolidated verified codebook: (code, german_or_gloss, english_gloss, source_frame, tier)
CODEBOOK_ENTRIES: list[tuple[str, str, str, str, str]] = [
    # 4-digit section — Glossary p. 1 (f. 1026 / 1336)
    ("0087", "abgelegt", "made (confessions)", "f1026/1336", "4d"),
    ("0113", "absendung", "transmission; sent by", "f1026/1336", "4d"),
    ("0122", "abschneidung", "cutting off", "f1026/1336", "4d"),
    ("0125", "copie", "copy", "f1026/1336", "4d"),
    ("0263", "amt", "office", "f1026/1336", "4d"),
    ("0266", "an", "on, at, etc.", "f1026/1336", "4d"),
    ("0300", "angelegenheit", "matter, affair", "f1026/1336", "4d"),
    ("0311", "diversion", "diversion (w/ 2513: attacks)", "f1026/1336", "4d"),
    ("0326", "anklage", "complaint", "f1026/1336", "4d"),
    ("0334", "ankage [sic]", "establishment", "f1026/1336", "4d"),
    ("0500", "-at", "at (syllable/word)", "f1348", "4d"),
    ("0518", "-", "offered up", "f1348", "4d"),
    ("0616", "auf", "on, upon, by, etc.", "f1026/1336", "4d"),
    ("0619", "aus", "from, out of", "f1026/1336", "4d"),
    ("0752", "auswaertigen", "foreign", "f1026/1336", "4d"),
    ("1023", "-", "known", "f1348", "4d"),
    ("1066", "-", "informed", "f1348", "4d"),
    ("1087", "abreise", "departure", "f1026/1336", "4d"),
    ("1109", "offizielle/berichtes", "official / report", "f1026/1336", "4d"),
    ("1111", "berichten", "report", "f1026/1336", "4d"),
    ("1367", "bitte", "please, I beg you", "f1026/1336", "4d"),
    ("1455", "Botschaft", "Embassy", "f1026/1336", "4d"),
    ("1476", "Braun", "Braun", "f1348", "4d"),
    ("1592", "Ca", "Ca (w/ 7327: Carl Heynen)", "f1026/1336", "4d"),
    ("1777", "dann", "then", "f1026/1336", "4d"),
    ("1883", "den", "the", "f1026/1336", "4d"),
    ("1910", "des", "of the", "f1026/1336", "4d"),
    ("1974", "dies", "this", "f1026/1336", "4d"),
    ("1975", "diese", "this", "f1026/1336", "4d"),
    ("1979", "nicht", "not", "f1026/1336", "4d"),
    ("1991", "direktor", "director", "f1026/1336", "4d"),
    ("2306", "einiger", "some, of some", "f1026/1336", "4d"),
    ("2490", "um", "around; roundabout", "f1026/1336", "4d"),
    ("2513", "en", "en / En(gland)", "f1026/1336", "4d"),
    ("2583", "entscheiden", "decide", "f1026/1336", "4d"),
    ("2637", "er", "he", "f1026/1336", "4d"),
    ("2664", "erfolg", "success", "f1026/1336", "4d"),
    ("2666", "erfolgreich", "successful", "f1026/1336", "4d"),
    ("2675", "erhalten", "to receive; preserve", "f1026/1336", "4d"),
    ("2680", "erhoben", "raised, made", "f1026/1336", "4d"),
    ("2801", "-", "recommended", "f1348", "4d"),
    ("2810", "ersieht", "requests", "f1026/1336", "4d"),
    ("2876", "Eu-", "Eu- (syllable)", "f1348", "4d"),
    ("2878", "ew", "your", "f1026/1336", "4d"),
    ("2883", "Excellenc", "Excellency", "f1026/1336", "4d"),
    # 4-digit section — Glossary p. 2 (f. 1027 / 1337)
    ("3215", "Flotten", "fleet", "f1027/1337", "4d"),
    ("3433", "fuer", "for", "f1027/1337", "4d"),
    ("3600", "gegen", "against", "f1027/1337", "4d"),
    ("3614", "geld", "money", "f1027/1337", "4d"),
    ("3616", "geheimen", "secret", "f1027/1337", "4d"),
    ("3795", "gestaendnisse", "confessions", "f1027/1337", "4d"),
    ("3925", "gleichzeitig", "simultaneously", "f1027/1337", "4d"),
    ("4105", "Haefen", "harbors", "f1027/1337", "4d"),
    ("4165", "hat", "has", "f1027/1337", "4d"),
    ("4207", "-", "he", "f1027/1337", "4d"),
    ("4311", "-", "here", "f1348", "4d"),
    ("4410", "hilfe", "help", "f1027/1337", "4d"),
    ("4478", "-", "to him", "f1348", "4d"),
    ("4492", "-", "is", "f1348", "4d"),
    ("4495", "I.A.", "by order of", "f1027/1337", "4d"),
    ("4507", "in", "in", "f1027/1337", "4d"),
    ("4602", "ir", "ir-", "f1027/1337", "4d"),
    ("4621", "ist", "is", "f1027/1337", "4d"),
    ("4661", "-", "year", "f1348", "4d"),
    ("4702", "Journal", "Journal", "f1348", "4d"),
    ("4743", "Kaiserliche", "Imperial", "f1027/1337", "4d"),
    ("4769", "kann", "can", "f1027/1337", "4d"),
    ("4871", "die", "the, who, which", "f1027/1337", "4d"),
    ("4872", "keinerlei", "no, no kind of", "f1027/1337", "4d"),
    ("4917", "Kiste", "case (box)", "f1027/1337", "4d"),
    ("5027", "kommission", "commission", "f1027/1337", "4d"),
    ("5050", "Konsul", "Consul", "f1027/1337", "4d"),
    ("5121", "krieg", "war", "f1027/1337", "4d"),
    ("5151", "Kriegsminister", "Minister of War", "f1027/1337", "4d"),
    ("5225", "kueste", "coast", "f1027/1337", "4d"),
    ("5294", "landung", "landing", "f1027/1337", "4d"),
    ("5460", "-", "last", "f1348", "4d"),
    ("5602", "luft", "air", "f1027/1337", "4d"),
    ("5603", "-", "zeppelins", "f1027/1337", "4d"),
    ("5636", "machen", "make, to make", "f1027/1337", "4d"),
    ("5637", "macht/gehorsamst", "makes / most respectfully", "f1027/1337", "4d"),
    ("5918", "-", "me", "f1348", "4d"),
    ("5934", "mit", "with", "f1027/1337", "4d"),
    ("5995", "moeglich", "possible", "f1027/1337", "4d"),
    ("6071", "munition", "ammunition", "f1027/1337", "4d"),
    ("6118", "huelsen", "shells, cartridge cases", "f1027/1337", "4d"),
    ("6121", "nach", "after; to, toward; according to", "f1027/1337", "4d"),
    # 4-digit section — Glossary p. 3 (f. 1028 / 1338) & f. 1348/1376
    ("6204", "nahrungsmittel", "food", "f1028/1338", "4d"),
    ("6367", "notwendig", "necessary", "f1028/1338", "4d"),
    ("6383", "No.", "No.", "f1348", "4d"),
    ("6471", "offizier", "officers", "f1028/1338", "4d"),
    ("6492", "Oct.", "Oct.", "f1348", "4d"),
    ("6768", "-phr-", "-phr- (syllable)", "f1348", "4d"),
    ("6915", "propaganda", "propaganda", "f1376", "4d"),
    ("6944", "pulver", "powder", "f1028/1338", "4d"),
    ("6950", ".", "period", "f1028/1338", "4d"),
    ("7284", "revolution", "revolution", "f1028/1338", "4d"),
    ("7296", "Richter", "Judge", "f1028/1338", "4d"),
    ("7327", "Scher", "rl / Scher", "f1028/1338", "4d"),
    ("8031", "sein", "to be", "f1028/1338", "4d"),
    ("8066", "gesandt", "sent", "f1028/1338", "4d"),
    ("8122", "sie", "them, they, she, her", "f1028/1338", "4d"),
    ("8218", "-", "as far as", "f1348", "4d"),
    ("8384", "stationen", "stations", "f1028/1338", "4d"),
    ("8715", "activity", "activity", "f1376", "4d"),
    ("8719", "Tau", "Tau (w/ 7655: Tauscher)", "f1028/1338", "4d"),
    ("8740", "000", "000", "f1028/1338", "4d"),
    ("8765", "telegram", "telegram", "f1028/1338", "4d"),
    ("8778", "telegraph", "telegraph", "f1028/1338", "4d"),
    ("8871", "tonnen", "tons or barrels", "f1028/1338", "4d"),
    ("9877", "treten", "to step, to enter", "f1028/1338", "4d"),
    # 5-digit section — Glossary pp. 3-5 (ff. 1028-1030 / 1338-1340), f. 1089-1090, f. 1348, f. 1376
    ("02312", "bekannt", "known", "f1028/1338", "5d"),
    ("03247", "seine", "his, its", "f1028/1338", "5d"),
    ("03547", "seiner/seines", "of his, of its", "f1028/1338", "5d"),
    ("09432", "ueber", "regarding; over", "f1028/1338", "5d"),
    ("10347", "sich", "himself, itself, themselves", "f1028/1338", "5d"),
    ("11012", "berichte", "reports", "f1028/1338", "5d"),
    ("12837", "nachdem", "after", "f1028/1338", "5d"),
    ("13232", "K.", "K. (of K.N.St. signature)", "f1089/1090", "5d"),
    ("13612", "beschaffen", "procure", "f1028/1338", "5d"),
    ("15147", "sind", "are", "f1028/1338", "5d"),
    ("18727", "Hauptmann", "Captain", "f1028/1338", "5d"),
    ("18817", "akkreditiv", "appropriation, allowance", "f1028/1338", "5d"),
    ("20358", "waren", "were", "f1028/1338", "5d"),
    ("20458", "waeren", "were; would be", "f1028/1338", "5d"),
    ("25518", "ein", "a; one", "f1028/1338", "5d"),
    ("28128", "Herr", "Mr", "f1029/1339", "5d"),
    ("28228", "Herrn", "Mr.", "f1029/1339", "5d"),
    ("28438", "nicht", "not", "f1029/1339", "5d"),
    ("30953", "und", "and", "f1029/1339", "5d"),
    ("31128", "hierseins", "here / being here", "f1029/1339", "5d"),
    ("32653", "fuer", "for", "f1029/1339", "5d"),
    ("32938", "noch", "yet, still", "f1029/1339", "5d"),
    ("33948", "Staaten", "States", "f1029/1339", "5d"),
    ("41119", "eingetroffen", "arrived", "f1029/1339", "5d"),
    ("43324", "sein", "to be; to have (been)", "f1029/1339", "5d"),
    ("43549", "gestellt", "placed", "f1029/1339", "5d"),
    ("43554", "unterrichtet", "instructed, informed", "f1029/1339", "5d"),
    ("45259", "worden", "become, having become", "f1029/1339", "5d"),
    ("46729", "N.", "N. (of K.N.St. signature)", "f1089/1090", "5d"),
    ("46819", "St.", "St. (of K.N.St. signature)", "f1089/1090", "5d"),
    ("47829", "ihm", "to him, to it", "f1029/1339", "5d"),
    ("48139", "ohne", "without", "f1029/1339", "5d"),
    ("49626", "im besonderen", "especially", "f1029/1339", "5d"),
    ("50129", "immer", "always, still", "f1029/1339", "5d"),
    ("50729", "in", "in", "f1029/1339", "5d"),
    ("54519", "entschloss", "concluded, decided", "f1029/1339", "5d"),
    ("62130", "ist", "is", "f1029/1339", "5d"),
    ("63355", "(zur) verfuegung", "(at the) disposal", "f1029/1339", "5d"),
    ("63720", "ermoeglichen", "enable, make possible", "f1029/1339", "5d"),
    ("64425", "geldmittel", "money, funds", "f1029/1339", "5d"),
    ("68555", "verlassen", "leave, quit", "f1029/1339", "5d"),
    ("70340", "persoenlichkeit", "personality", "f1029/1339", "5d"),
    ("73060", "Ziele", "aims, purposes", "f1029/1339", "5d"),
    ("74415", "da", "as, inasmuch as; there", "f1029/1339", "5d"),
    ("77845", "sich", "himself, itself, themselves", "f1029/1339", "5d"),
    ("77860", "zu", "to", "f1029/1339", "5d"),
    ("79115", "das", "the; that", "f1029/1339", "5d"),
    ("79615", "dass", "that (conjunction)", "f1029/1339", "5d"),
    ("81656", "versprochene", "promised", "f1029/1339", "5d"),
    ("82746", "schnell", "soon, quickly", "f1029/1339", "5d"),
    ("84136", "menschen", "men, people, persons", "f1029/1339", "5d"),
    ("84326", "gewesen", "been", "f1029/1339", "5d"),
    ("84661", "zur", "to the", "f1029/1339", "5d"),
    ("87256", "vertrauen", "trust, confidence", "f1029/1339", "5d"),
    ("88316", "den", "the", "f1029/1339", "5d"),
    ("88941", "presse", "press", "f1029/1339", "5d"),
    ("90026", "Truppen", "troops", "f1030/1340", "5d"),
    ("90309", "und", "and", "f1030/1340", "5d"),
    ("90404", "unterdruecken", "suppress", "f1030/1340", "5d"),
    ("90452", "unterstuetzt", "supported", "f1030/1340", "5d"),
    ("90550", "verbindung", "connection", "f1030/1340", "5d"),
    ("90616", "der", "of the; the", "f1030/1340", "5d"),
    ("90667", "verkauf", "sale", "f1030/1340", "5d"),
    ("90986", "vom", "from the, of the", "f1030/1340", "5d"),
    ("90987", "von", "from, of", "f1030/1340", "5d"),
    ("91081", "-", "cautiously", "f1348", "5d"),
    ("91150", "waffen", "weapons", "f1030/1340", "5d"),
    ("91178", "zu", "to", "f1030/1340", "5d"),
    ("91316", "werden", "become, are", "f1030/1340", "5d"),
    ("91319", "wird", "become, is", "f1030/1340", "5d"),
    ("91392", "-", "is being", "f1348", "5d"),
    ("91452", "-", "been", "f1348", "5d"),
    ("91478", "aufforderung", "demand", "f1030/1340", "5d"),
    ("91778", "zu", "to", "f1030/1340", "5d"),
    ("91840", "wege", "way", "f1030/1340", "5d"),
    ("91899", "zufuhr", "supply, conveyance", "f1030/1340", "5d"),
    ("91931", "zuverlaessig", "reliable, trustworthy", "f1030/1340", "5d"),
    ("92584", "Berlin", "Berlin", "f1030/1340", "5d"),
    ("93255", "Deutschland", "Germany", "f1030/1340", "5d"),
    ("93436", "mit", "with; follow", "f1030/1340", "5d"),
    ("93437", "England", "England", "f1030/1340", "5d"),
    ("93994", "Holland", "Holland", "f1030/1340", "5d"),
    ("93996", "Hollaendischer", "Dutch", "f1030/1340", "5d"),
    ("94066", "India", "India", "f1348", "5d"),
    ("94067", "India(n)", "India(n)", "f1376", "5d"),
    ("94076", "Irland", "Ireland", "f1030/1340", "5d"),
    ("94077", "Irischer", "Irish", "f1030/1340", "5d"),
    ("94136", "mitglieder", "members", "f1030/1340", "5d"),
    ("94616", "die/schweigsamkeit", "the, who, which / discretion", "f1030/1340", "5d"),
    ("95016", "die", "the, which, who", "f1030/1340", "5d"),
    ("95861", "zweck", "purpose", "f1030/1340", "5d"),
    ("96313", "Schweden", "Sweden", "f1030/1340", "5d"),
    ("97416", "diesseits", "by this office", "f1030/1340", "5d"),
    ("98200", "200", "200", "f1030/1340", "5d"),
    ("98246", "schwierigkeit", "difficulty", "f1030/1340", "5d"),
    ("98300", "300", "300", "f1030/1340", "5d"),
    ("98303", "303", "303", "f1348", "5d"),
    ("98756", "von", "of, from", "f1030/1340", "5d"),
    ("99635", "moeglichst", "as possible", "f1030/1340", "5d"),
]

# Provisional J.Nr. 192/16 code groups transcribed from inverted/enhanced r260_1023.jpg
# Format: (paragraph, group, suffix_after, clarity_note)
MSG_GROUPS: list[tuple[str, str, str, str]] = [
    # P1 (verified Opening w/ f. 1024 handwritten worksheet: Vorstehendes gehorsamst gebeten ... Kgl. M. A. weiterzugeben)
    ("P1", "12137", "", "f1024_gloss:Vorstehendes"),
    ("P1", "40549", "", "f1024_gloss:gehorsamst"),
    ("P1", "91016", "", "f1024_gloss:gebeten"),
    ("P1", "63125", "st", "provisional_weak_film"),
    ("P1", "36913", "", "provisional_weak_film"),
    ("P1", "2658", "", "provisional_weak_film"),
    ("P1", "79115", "", "clear"),
    ("P1", "04032", "", "f1024_gloss:Kgl."),
    ("P1", "13132", "", "f1024_gloss:M.A."),
    ("P1", "63130", "", "provisional_weak_film"),
    ("P1", "27658", "", "f1024_gloss:weiter-"),
    ("P1", "77860", "", "clear"),
    ("P1", "43234", "", "f1024_gloss:-geben"),
    # P2
    ("P2", "31913", "", "f1024_gloss:Mit_Bezug_auf"),
    ("P2", "97416", "", "clear"),
    ("P2", "03547", "", "provisional_weak_film"),
    ("P2", "46729", "e", "clear_cf_sig"),
    ("P2", "11012", "", "clear"),
    ("P2", "96656", "", "provisional_weak_film"),
    ("P2", "01796", "", "provisional_weak_film"),
    ("P2", "30953", "", "clear"),
    ("P2", "02796", "", "provisional_weak_film"),
    ("P2", "66730", "", "provisional_weak_film"),
    ("P2", "70230", "", "provisional_weak_film"),
    ("P2", "38338", "", "provisional_weak_film"),
    # P3
    ("P3", "90616", "", "clear"),
    ("P3", "23213", "", "provisional_weak_film"),
    ("P3", "91016", "", "clear"),
    ("P3", "28228", "", "clear"),
    ("P3", "73150", "", "provisional_weak_film"),
    ("P3", "63720", "", "provisional_weak_film"),
    ("P3", "50729", "", "clear"),
    ("P3", "13592", "", "provisional_weak_film"),
    ("P3", "16827", "", "provisional_weak_film"),
    ("P3", "67220", "", "provisional_weak_film"),
    ("P3", "76915", "", "provisional_weak_film"),
    # P4
    ("P4", "94616", "", "clear"),
    ("P4", "69155", "", "provisional_weak_film"),
    ("P4", "13752", "", "provisional_weak_film"),
    ("P4", "87031", "e", "provisional_weak_film"),
    ("P4", "03327", "e", "provisional_weak_film"),
    ("P4", "86611", "", "provisional_weak_film"),
    ("P4", "43649", "", "provisional_weak_film"),
    ("P4", "98756", "", "clear"),
    ("P4", "77025", "n", "provisional_weak_film"),
    ("P4", "38183", "", "provisional_weak_film"),
    ("P4", "00447", "", "provisional_weak_film"),
    ("P4", "76550", "", "provisional_weak_film"),
    ("P4", "50729", "", "clear"),
    ("P4", "73510", "", "provisional_weak_film"),
    ("P4", "25938", "", "provisional_weak_film"),
    ("P4", "16827", "", "provisional_weak_film"),
    ("P4", "26638", "", "provisional_weak_film"),
    ("P4", "21545", "", "provisional_weak_film"),
    ("P4", "00120", "", "provisional_weak_film"),
    ("P4", "51319", "", "provisional_weak_film"),
    ("P4", "91016", "", "clear"),
    ("P4", "00547", "", "provisional_weak_film"),
    ("P4", "12132", "", "provisional_weak_film"),
    ("P4", "94616", "", "clear"),
    ("P4", "94031", "", "provisional_weak_film"),
    ("P4", "51319", "", "provisional_weak_film"),
    ("P4", "78130", "", "provisional_weak_film"),
    ("P4", "10347", "", "clear"),
    ("P4", "2886", "", "provisional_weak_film"),
    ("P4", "32888", "", "provisional_weak_film"),
    ("P4", "37334", "", "provisional_weak_film"),
    ("P4", "82821", "", "provisional_weak_film"),
    # P5
    ("P5", "94616", "", "clear"),
    ("P5", "4349", "", "provisional_weak_film"),
    ("P5", "94616", "", "clear"),
    ("P5", "43324", "", "clear"),
    ("P5", "2418", "", "provisional_weak_film"),
    ("P5", "78130", "", "provisional_weak_film"),
    ("P5", "09452", "", "provisional_weak_film"),
    ("P5", "07717", "", "clear_repeat"),
    ("P5", "76560", "", "clear_repeat"),
    ("P5", "77860", "", "clear"),
    ("P5", "2748", "", "provisional_weak_film"),
    ("P5", "57111", "", "provisional_weak_film"),
    ("P5", "50729", "", "clear"),
    ("P5", "90616", "", "clear"),
    ("P5", "1377", "", "provisional_weak_film"),
    ("P5", "94616", "", "clear"),
    ("P5", "77025", "", "provisional_weak_film"),
    ("P5", "03436", "", "provisional_weak_film"),
    ("P5", "29818", "", "provisional_weak_film"),
    ("P5", "05327", "", "provisional_weak_film"),
    ("P5", "51319", "", "provisional_weak_film"),
    ("P5", "30548", "", "provisional_weak_film"),
    ("P5", "26033", "", "provisional_weak_film"),
    ("P5", "2568", "", "provisional_weak_film"),
    ("P5", "36115", "", "provisional_weak_film"),
    ("P5", "77860", "", "clear"),
    ("P5", "42654", "", "provisional_weak_film"),
    # P6
    ("P6", "2568", "", "provisional_weak_film"),
    ("P6", "58836", "", "provisional_weak_film"),
    ("P6", "43324", "", "clear"),
    ("P6", "38783", "", "provisional_weak_film"),
    ("P6", "91321", "", "clear_repeat"),
    ("P6", "5009", "", "clear_repeat"),
    ("P6", "59429", "", "clear_repeat"),
    ("P6", "07717", "", "clear_repeat"),
    ("P6", "76560", "", "clear_repeat"),
    ("P6", "66646", "", "provisional_weak_film"),
    ("P6", "30953", "", "clear"),
    ("P6", "07717", "", "clear_repeat"),
    ("P6", "76560", "", "clear_repeat"),
    ("P6", "07926", "", "provisional_weak_film"),
    ("P6", "50929", "", "provisional_weak_film"),
    # P7 (note: 7961594616 run together on typescript -> split into 79615 + 94616)
    ("P7", "79615", "", "clear_split_from_7961594616"),
    ("P7", "94616", "", "clear_split_from_7961594616"),
    ("P7", "91321", "", "clear_repeat"),
    ("P7", "5009", "", "clear_repeat"),
    ("P7", "59429", "", "clear_repeat"),
    ("P7", "90756", "", "provisional_weak_film"),
    ("P7", "77025", "n", "provisional_weak_film"),
    ("P7", "12137", "", "clear_repeat"),
    ("P7", "36965", "", "provisional_weak_film"),
    ("P7", "04517", "", "provisional_weak_film"),
    ("P7", "29661", "", "provisional_weak_film"),
    ("P7", "23321", "", "provisional_weak_film"),
    ("P7", "63720", "", "provisional_weak_film"),
    ("P7", "63542", "", "provisional_weak_film"),
    ("P7", "94616", "", "clear"),
    ("P7", "91321", "", "clear_repeat"),
    ("P7", "5009", "", "clear_repeat"),
    ("P7", "59429", "", "clear_repeat"),
    ("P7", "50034", "", "provisional_weak_film"),
    ("P7", "26518", "", "provisional_weak_film"),
    ("P7", "77860", "", "clear"),
    ("P7", "43449", "", "provisional_weak_film"),
    ("P7", "30953", "", "clear"),
    ("P7", "94616", "", "clear"),
    ("P7", "91321", "", "clear_repeat"),
    ("P7", "77860", "", "clear"),
    ("P7", "76745", "", "provisional_weak_film"),
    ("P7", "93436", "", "clear"),
    ("P7", "90616", "", "clear"),
    ("P7", "88311", "", "provisional_weak_film"),
    ("P7", "94616", "", "clear"),
    ("P7", "91321", "", "clear_repeat"),
    ("P7", "67530", "", "provisional_weak_film"),
    ("P7", "64760", "", "provisional_weak_film"),
    ("P7", "50729", "", "clear"),
    ("P7", "57063", "", "provisional_weak_film"),
    ("P7", "16697", "", "provisional_weak_film"),
    ("P7", "56068", "", "provisional_weak_film"),
    ("P7", "43324", "", "clear"),
    ("P7", "36453", "", "provisional_weak_film"),
    ("P7", "4229", "", "provisional_weak_film"),
    ("P7", "77860", "", "clear"),
    ("P7", "35732", "", "provisional_weak_film"),
    # Signature (matched to r260_1089.jpg / 1090.jpg = K.N.St.)
    ("SIG", "13232", "", "matched_f1089_1090_K.N.St."),
    ("SIG", "46729", "", "matched_f1089_1090_K.N.St."),
    ("SIG", "46819", "", "matched_f1089_1090_K.N.St."),
]


def compute_data() -> dict[str, Any]:
    cb_codes = [r[0] for r in CODEBOOK_ENTRIES]
    if len(cb_codes) != len(set(cb_codes)):
        dups = [k for k, v in Counter(cb_codes).items() if v > 1]
        raise AssertionError(f"Duplicate codebook entries: {dups}")
    cb_map = {r[0]: {"german": r[1], "english": r[2], "source": r[3], "tier": r[4]} for r in CODEBOOK_ENTRIES}

    n_total = len(MSG_GROUPS)
    n_exact = 0
    exact_by_group: Counter[str] = Counter()
    h1_candidates: dict[str, list[str]] = {}
    for _, g, _, _ in MSG_GROUPS:
        if g in cb_map:
            n_exact += 1
            exact_by_group[g] += 1
        elif g not in h1_candidates:
            cands = [
                f"{k}={cb_map[k]['german'] if cb_map[k]['german'] != '-' else cb_map[k]['english']}"
                for k in sorted(cb_map)
                if len(k) == len(g) and sum(1 for a, b in zip(g, k) if a != b) == 1
            ]
            if cands:
                h1_candidates[g] = cands

    # Check 4-digit vs 5-digit counts
    n_4d_cb = sum(1 for r in CODEBOOK_ENTRIES if r[4] == "4d")
    n_5d_cb = sum(1 for r in CODEBOOK_ENTRIES if r[4] == "5d")
    n_4d_msg = sum(1 for _, g, _, _ in MSG_GROUPS if len(g) == 4)
    n_5d_msg = sum(1 for _, g, _, _ in MSG_GROUPS if len(g) == 5)
    uniq_msg = sorted({g for _, g, _, _ in MSG_GROUPS})
    freq = Counter(g for _, g, _, _ in MSG_GROUPS)
    top_repeats = [{"group": g, "count": c, "exact_gloss": cb_map[g]["german"] if g in cb_map else "-"} for g, c in freq.most_common() if c > 1]

    return {
        "catalogue_id": 12075,
        "verdict": "TRAFFIC_CARD_ONLY",
        "title": "Code message J.Nr. 192/16 from the von Igel papers, New York, 3 March 1916",
        "shelfmark": "NARA RG 65, Investigative Case Files of the Bureau of Investigation 1908-22, Old German Files (M1085 roll 260), frames 1023-1024",
        "naid": "369364816",
        "date": "3 March 1916",
        "sender_signature": "K.N.St. (13232 46729 46819, verified via parallel J.No. 245/16 on ff. 1089-1090)",
        "cipher_system": "German one-part two-tier alphabetical code (4-digit + 5-digit sections with syllable/letter fallback and uncoded German inflection suffixes)",
        "scans": SCAN_MANIFEST,
        "codebook_total_entries": len(CODEBOOK_ENTRIES),
        "codebook_4digit_entries": n_4d_cb,
        "codebook_5digit_entries": n_5d_cb,
        "message_total_groups": n_total,
        "message_unique_groups": len(uniq_msg),
        "message_4digit_groups": n_4d_msg,
        "message_5digit_groups": n_5d_msg,
        "exact_codebook_hits": n_exact,
        "exact_codebook_pct": round(100.0 * n_exact / n_total, 1),
        "exact_unique_hits": len(exact_by_group),
        "exact_hit_counts": [{"group": g, "count": c, "german": cb_map[g]["german"], "english": cb_map[g]["english"]} for g, c in exact_by_group.most_common()],
        "provisional_h1_optical_candidates": [{"group": g, "candidates": cands} for g, cands in sorted(h1_candidates.items())],
        "top_repeated_groups": top_repeats,
        "f1024_opening_gloss": "Vorstehendes gehorsamst gebeten ... Kgl. M. A. weiterzugeben (contemporary handwritten partial-plaintext worksheet of J.Nr. 192/16 on f. 1024; previously uncatalogued)",
        "corrections_and_discoveries": [
            {
                "item": "f. 1024 identification",
                "prior": "Not cited in catalogue 12075 record",
                "finding": "Negative frame r260_1024.jpg is a contemporary handwritten partial-plaintext worksheet of J.Nr. 192/16 itself (same 12137 40549 91016 opening, 31913 paragraph, 13/16 und 67/16 refs), giving 'Vorstehendes gehorsamst gebeten ... Kgl. M. A. weiterzugeben'.",
            },
            {
                "item": "Signature code groups",
                "prior": "Catalogue read '13238' and '46729 44019'",
                "finding": "Direct comparison with crisp parallel message J.No. 245/16 (ff. 1089-1090) confirms signature is '13232 46729 46819' = K.N.St. (Military Information Bureau, New York).",
            },
            {
                "item": "Run-together group in P7",
                "prior": "10-digit string on weak scan",
                "finding": "'7961594616' splits cleanly into '79615' (dass) + '94616' (die).",
            },
            {
                "item": "Consolidated codebook",
                "prior": "5-page glossary only (ff. 1026-1030 / 1336-1340)",
                "finding": f"Unified {len(CODEBOOK_ENTRIES)} unique entries by adding parallel translations from ff. 1089-1090, f. 1348, and ff. 1372/1375/1376 (exact matches in J.Nr. 192/16: {n_exact}/{n_total} = {100.0*n_exact/n_total:.1f}%).",
            },
        ],
        "prior_art_and_gate1": {
            "cyphersolver_12075_hits": 0,
            "cyphersolver_igel_hits": 0,
            "cyphersolver_12137_hits": 0,
            "cyphersolver_46729_hits": 0,
            "note": "No prior solution; M1085 roll 671 clearer copy could not be located via public NARA proxy search. Recommended next step: inspect physical M1085 roll 671 and von Igel grand-jury exhibits.",
        },
    }


def render_codebook_tsv() -> str:
    lines = [
        "# Consolidated M1085 r260 K.N.St. / von Igel codebook (MIT License)",
        "code\tgerman\tenglish\tsource_frame\ttier",
    ]
    for code, de, en, src, tier in CODEBOOK_ENTRIES:
        lines.append(f"{code}\t{de}\t{en}\t{src}\t{tier}")
    return "\n".join(lines) + "\n"


def render_tokens_tsv(data: dict[str, Any]) -> str:
    cb_map = {r[0]: (r[1], r[2]) for r in CODEBOOK_ENTRIES}
    h1_map = {r["group"]: ";".join(r["candidates"]) for r in data["provisional_h1_optical_candidates"]}
    lines = [
        "# J.Nr. 192/16 (M1085 r260 f. 1023) provisional code groups and exact codebook hits (MIT License)",
        "tok_id\tparagraph\tgroup\tsuffix\texact_german\texact_english\tstatus\tclarity_note\th1_optical_candidates",
    ]
    for i, (para, g, suf, note) in enumerate(MSG_GROUPS, start=1):
        if g in cb_map:
            de, en = cb_map[g]
            st = "EXACT_HIT"
            h1 = "-"
        else:
            de, en = "-", "-"
            st = "UNSOLVED"
            h1 = h1_map.get(g, "-")
        lines.append(f"t_{i:03d}\t{para}\t{g}\t{suf or '-'}\t{de}\t{en}\t{st}\t{note}\t{h1}")
    return "\n".join(lines) + "\n"


def render_report(data: dict[str, Any]) -> str:
    hit_rows = "\n".join(
        f"| `{r['group']}` | {r['count']} | `{r['german']}` | {r['english']} |"
        for r in data["exact_hit_counts"]
    )
    h1_rows = "\n".join(
        f"| `{r['group']}` | {', '.join(f'`{c}`' for c in r['candidates'])} |"
        for r in data["provisional_h1_optical_candidates"]
    )
    rep_rows = "\n".join(
        f"| `{r['group']}` | {r['count']} | `{r['exact_gloss']}` |"
        for r in data["top_repeated_groups"]
        if r["exact_gloss"] == "-"
    )
    corr_rows = "\n".join(
        f"| {c['item']} | {c['prior']} | {c['finding']} |"
        for c in data["corrections_and_discoveries"]
    )
    scan_rows = "\n".join(
        f"| `{s['file']}` | {s['bytes']:,} | `{s['sha256']}` | {s['role']} |"
        for s in data["scans"]
    )
    return f"""# Catalogue 12075 — Von Igel Papers `J.Nr. 192/16` Archival Traffic Card & Partial Key

**Verdict:** `{data['verdict']}` (key content nouns remain unread on weak negative microfilm; zero guessed plaintext)  
**Title:** {data['title']}  
**Shelfmark:** {data['shelfmark']} (NAID `{data['naid']}`)  
**Date:** {data['date']}  
**Signature:** {data['sender_signature']}  
**License:** MIT License (Copyright (c) 2026; free to use, modify, and distribute with attribution)

---

## 1. Summary

Inspection of 18 NARA RG 65 M1085 roll 260 frames (`1023–1024`, `1026–1030`, `1089–1090`, `1336–1340`, `1348`, `1372`, `1375–1376`) yields:

1. **Consolidated K.N.St. / von Igel codebook:** **{data['codebook_total_entries']} unique verified entries** ({data['codebook_4digit_entries']} four-digit, {data['codebook_5digit_entries']} five-digit), unifying the 5-page Bureau of Investigation glossary (`ff. 1026–1030` = duplicate `ff. 1336–1340`) with parallel decoded messages (`ff. 1089–1090`, `f. 1348`, `ff. 1372/1375/1376`).
2. **Exact-match coverage on `J.Nr. 192/16`:** **{data['exact_codebook_hits']}/{data['message_total_groups']} groups ({data['exact_codebook_pct']}%)**, spanning {data['exact_unique_hits']} distinct codebook entries (predominantly function words plus `Berichte`, `Herrn`, `ermöglichen`, `diesseits`, and the `K.N.St.` signature), strictly separated from {len(data['provisional_h1_optical_candidates'])} provisional Hamming-1 optical candidates.
3. **Uncatalogued worksheet discovery (`f. 1024`):** Negative frame `r260_1024.jpg` is a contemporary handwritten partial-plaintext worksheet of `J.Nr. 192/16` itself, giving the opening forwarding phrase *`{data['f1024_opening_gloss']}`*.
4. **Honest verdict limit:** Because `r260_1023.jpg` is a weak, speckled negative and the full `K.N.St.` codebook is absent, key content nouns (especially the objects/firms tied to `Spezifikationen` and repeated group `91321`) cannot be recovered rigorously without inspecting a cleaner copy (e.g., M1085 roll 671 or grand-jury exhibits).

---

## 2. Key Discoveries & Corrections

| Item | Prior Catalogue Record | Verified Scan Finding |
|---|---|---|
{corr_rows}

---

## 3. Exact Codebook Hits in `J.Nr. 192/16` ({data['exact_codebook_hits']}/{data['message_total_groups']} = {data['exact_codebook_pct']}%)

| Group | Occurrences | German | English Gloss |
|---|---:|---|---|
{hit_rows}

### Unsolved Repeated Code Groups (Prime Targets for Roll 671 / Codebook Match)

| Group | Occurrences | Exact Gloss |
|---|---:|---|
{rep_rows}

### Provisional Hamming-1 Optical Neighbors (NOT Counted as Exact Hits)

Because `r260_1023.jpg` is a noisy negative copy, these single-digit neighbors are listed strictly as optical verification targets rather than accepted readings:

| Provisional Group | Hamming-1 Codebook Neighbor(s) |
|---|---|
{h1_rows}

---

## 4. Clear German Framing (`r260_1023.jpg`)

- **Header:** `J. Nr. 192/16` | `New York, den 3. März 1916.` | handwritten `Botschaft`
- **P2 tail:** `... 13/16 und 67/16.`
- **P4 tail:** `... da nach den ... hätten;`
- **P5:** `94616 4349 94616 Spezifikationen 43324 ...`
- **P6:** `Es kommen ... in 50929.`
- **P7:** `Unter den Umständen dürfte es, falls die diesseitige Voraussetzung zutrifft, 79615 [dass] 94616 [die] ... Spezifikationen ... vielleicht am zweckmässigsten sein, ... aufzustellen ...`
- **Closing:** `Die Ausarbeitung eines diesbezüglichen Vorschlages und umfassende Erhebungen über die Zweckmässigkeit eines derartigen Schrittes sind hier eingeleitet worden.`
- **Signature:** `13232 / 46729 . 46819` (`K.N.St.`, verified via `r260_1089.jpg`–`r260_1090.jpg`).

---

## 5. Archival Scans Verified (SHA-256)

Raw JPEG frames are archived locally and excluded from this repository mirror.

| Local File | Bytes | SHA-256 | Role |
|---|---:|---|---|
{scan_rows}
"""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Replay/generate Catalogue 12075 packet outputs.")
    parser.add_argument("--write", action="store_true", help="Regenerate JSON, TSVs, and REPORT_cat12075.md.")
    args = parser.parse_args(argv)

    data = compute_data()
    outputs = {
        "verified_cat12075.json": json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        "cat12075_codebook.tsv": render_codebook_tsv(),
        "cat12075_tokens.tsv": render_tokens_tsv(data),
        "REPORT_cat12075.md": render_report(data),
    }

    if args.write:
        for name, content in outputs.items():
            (HERE / name).write_text(content, encoding="utf-8", newline="\n")
        print(
            f"WROTE {len(outputs)} files (cb={data['codebook_total_entries']}, "
            f"msg={data['message_total_groups']}, exact={data['exact_codebook_hits']}={data['exact_codebook_pct']}%)"
        )
        return 0

    mismatches = []
    for name, expected in outputs.items():
        p = HERE / name
        if not p.is_file():
            mismatches.append(f"{name}: missing")
        elif p.read_text(encoding="utf-8") != expected:
            mismatches.append(f"{name}: content drift")
    if mismatches:
        print("REPLAY FAIL:", "; ".join(mismatches))
        return 1
    print(
        f"REPLAY OK: {len(outputs)}/{len(outputs)} exact match "
        f"(cb={data['codebook_total_entries']}, msg={data['message_total_groups']}, "
        f"exact={data['exact_codebook_hits']}/{data['message_total_groups']}={data['exact_codebook_pct']}%)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
