#!/usr/bin/env python3
"""Programmatic replay & audit generator for catalogue 12029 (NARA RG 242, T1022, roll 759).

Prior-art resolution + primary-scan forensic audit of the three November 1915 Pless ->
Constantinople telegrams (No. 741 / f. 0616, No. 742 / f. 0618, No. 9774 p / ff. 0691-0694).

Read-only by default: validates existing packet artifacts against embedded verified data.
Pass --write to regenerate TSVs, JSON, REPORT_cat12029.md, and STAGED_ISSUE_CAT12029.md.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import io
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Complete verified group sequences for the three telegrams (from primary NARA T1022 roll 759
# full-res TIFFs, cross-checked against ww1ciphers.com modern decryption by George Lasry, Nov 2026).
# For f0691-f0694 (nr 9774 p), tokens preserve the baseline ww1ciphers.com Ferndruck reading AND
# carry explicit primary-scan correction columns in cat12029_tokens.tsv / cat12029_errata.tsv so
# every 3<->8 and non-8 discrepancy is 100% auditable without silent overwriting.

MSG_741_F0616 = [
    ("40490", "zur", "404-90"), ("31074", "bald", "310-74"), ("37394", "Säuber", "373-94"),
    ("30232", "null", "302-32"), ("32135", "der", "321-35"), ("33615", "Ga", "336-15"),
    ("35228", "l", "352-28"), ("35228", "l", "352-28"), ("34537", "i", "345-37"),
    ("36785", "pol", "367-85"), ("34537", "i", "345-37"), ("34223", "Halbinsel", "342-23"),
    ("33771", "Gegner", "337-71"), ("31175", "beabsichtige", "311-75"), ("34545", "ich", "345-45"),
    ("30992", "ausser", "309-92"), ("32135", "der", "321-35"), ("32867", "erobert-/erprobt-", "328-67"),
    ("30716", "Artillerie", "307-16"), ("36268", "noch", "362-68"), ("36251", "nicht", "362-51"),
    ("40313", "zeitgemäss", "403-13"), ("38577", "Th-", "385-77"), ("35963", "möglichst", "359-63"),
    ("40490", "zur", "404-90"), ("39328", "Verfügung", "393-28"), ("40455", "zu", "404-55"),
    ("38200", "stellen", "382-00"), ("33103", "falls", "331-03"), ("32116", "die", "321-16"),
    ("36468", "örtlich", "364-68"), ("39356", "Verhältnis(s)", "393-56"), ("32139", "die", "321-39"),
    ("39641", "Verwendung", "396-41"), ("33927", "gestatten", "339-27"), ("40455", "zu", "404-55"),
    ("32832", "Erkundung", "328-32"), ("40598", "Zwecke", "405-98"), ("40001", "werde", "400-01"),
    ("34545", "ich", "345-45"), ("31948", "daher", "319-48"), ("32094", "den", "320-94"),
    ("36344", "Oberst", "363-44"), ("39705", "von", "397-05"), ("31387", "Ber", "313-87"),
    ("32678", "end", "326-78"), ("38432", "t", "384-32"), ("32200", "dort", "322-00"),
    ("34403", "hin", "344-03"), ("32726", "entsenden", "327-26"), ("39026", "und", "390-26"),
    ("34545", "ich", "345-45"), ("31635", "bitte", "316-35"), ("33071", "Fall", "330-71"),
    ("33083", "Fällen", "330-83"), ("34599", "immer", "345-99"), ("33538", "für", "335-38"),
    ("37832", "seine", "378-32"), ("32832", "Erkundung", "328-32"), ("34757", "jede", "347-57"),
    ("35942", "möglich", "359-42"), ("39198", "Unterstützung", "391-98"), ("40455", "zu", "404-55"),
    ("38587", "Theil", "385-87"), ("40007", "werden", "400-07"), ("40455", "zu", "404-55"),
    ("35397", "lassen", "353-97"), ("39705", "von", "397-05"), ("33022", "Fa", "330-22"),
    ("35228", "l", "352-28"), ("34939", "ken", "349-39"), ("34174", "ha", "341-74"),
    ("40223", "y", "402-23"), ("36070", "n", "360-70"),
]

MSG_742_F0618 = [
    ("40490", "zur", "404-90"), ("31074", "bald", "310-74"), ("37394", "Säuber", "373-94"),
    ("30232", "null", "302-32"), ("32135", "der", "321-35"), ("33615", "Ga", "336-15"),
    ("35228", "l", "352-28"), ("35228", "l", "352-28"), ("34537", "i", "345-37"),
    ("36785", "pol", "367-85"), ("34537", "i", "345-37"), ("34223", "Halbinsel", "342-23"),
    ("33771", "Gegner", "337-71"), ("31175", "beabsichtige", "311-75"), ("34545", "ich", "345-45"),
    ("30992", "ausser", "309-92"), ("32135", "der", "321-35"), ("32867", "erobert-/erprobt-", "328-67"),
    ("30716", "Artillerie", "307-16"), ("36268", "noch", "362-68"), ("36251", "nicht", "362-51"),
    ("40313", "zeitgemäss", "403-13"), ("38577", "Th-", "385-77"), ("35963", "möglichst", "359-63"),
    ("40490", "zur", "404-90"), ("39328", "Verfügung", "393-28"), ("40455", "zu", "404-55"),
    ("38200", "stellen", "382-00"), ("33103", "falls", "331-03"), ("32116", "die", "321-16"),
    ("36468", "örtlich", "364-68"), ("39356", "Verhältnis(s)", "393-56"), ("32139", "die", "321-39"),
    ("39641", "Verwendung", "396-41"), ("33927", "gestatten", "339-27"), ("40455", "zu", "404-55"),
    ("32832", "Erkundung", "328-32"), ("40598", "Zwecke", "405-98"), ("40001", "werde", "400-01"),
    ("34545", "ich", "345-45"), ("31948", "daher", "319-48"), ("32094", "den", "320-94"),
    ("36344", "Oberst", "363-44"), ("39705", "von", "397-05"), ("31387", "Ber", "313-87"),
    ("32678", "end", "326-78"), ("38432", "t", "384-32"), ("32200", "dort", "322-00"),
    ("34403", "hin", "344-03"), ("32726", "entsenden", "327-26"), ("39026", "und", "390-26"),
    ("34545", "ich", "345-45"), ("31635", "bitte", "316-35"), ("37910", "Sie", "379-10"),
    ("34500", "hülfs-", "345-00"), ("31224", "bei", "312-24"), ("37836", "seinen", "378-36"),
    ("32832", "Erkundung", "328-32"), ("34550", "ihm", "345-50"), ("34761", "jederzeit", "347-61"),
    ("31524", "bestens", "315-24"), ("31222", "behilflich", "312-22"), ("40455", "zu", "404-55"),
    ("37830", "sein", "378-30"), ("36344", "Oberst", "363-44"), ("39705", "von", "397-05"),
    ("31387", "Ber", "313-87"), ("32678", "end", "326-78"), ("38432", "t", "384-32"),
    ("31485", "bestimm-", "314-85"), ("38432", "t", "384-32"), ("31495", "betreffend", "314-95"),
    ("32855", "Ermittlung", "328-55"), ("30805", "auf", "308-05"), ("32048", "dem", "320-48"),
    ("33626", "Gebiet(e)", "336-26"), ("32135", "der", "321-35"), ("30716", "Artillerie", "307-16"),
    ("39641", "Verwendung", "396-41"), ("32493", "ein-", "324-93"), ("31412", "Besichtigung", "314-12"),
    ("30518", "aller", "305-18"), ("36464", "Organisation(en)", "364-64"), ("39026", "und", "390-26"),
    ("38290", "Streitkräfte", "382-90"), ("38822", "über", "388-22"), ("32116", "die", "321-16"),
    ("32867", "erobert-/erprobt-", "328-67"), ("30716", "Artillerie", "307-16"), ("34243", "halte", "342-43"),
    ("34545", "ich", "345-45"), ("31948", "daher", "319-48"), ("32386", "eine solche", "323-86"),
    ("33538", "für", "335-38"), ("32294", "durchaus", "322-94"), ("32986", "erwünscht", "329-86"),
    ("39025", "und", "390-25"), ("38013", "soweit/sowie", "380-13"), ("35760", "mehr", "357-60"),
    ("30599", "annähernd [left edge grazed]", "305-99"), ("32541", "einschränk-", "325-41"),
    ("32116", "die", "321-16"), ("40291", "Zahl", "402-91"), ("32135", "der", "321-35"),
    ("39133", "uns", "391-33"), ("40490", "zur", "404-90"), ("39328", "Verfügung", "393-28"),
    ("38243", "stehen", "382-43"), ("32094", "den", "320-94"), ("37829", "schwer", "378-29"),
    ("30716", "Artillerie", "307-16"), ("36156", "nämlich", "361-56"), ("33774", "geht", "337-74"),
    ("32493", "ein-", "324-93"), ("31445", "besonder-", "314-45"), ("34670", "Interesse", "346-70"),
    ("30534", "andere", "305-34"), ("37844", "seit", "378-44"), ("30359", "Abgang", "303-59"),
    ("32135", "der", "321-35"), ("31179", "befohlen", "311-79"), ("32861", "ermöglicht", "328-61"),
    ("34550", "ihm", "345-50"), ("35281", "länger-", "352-81"), ("40301", "Zeit", "403-01"),
    ("32491", "einen", "324-91"), ("38714", "Transport", "387-14"), ("36020", "Munition", "360-20"),
    ("39705", "von", "397-05"), ("33022", "Fa", "330-22"), ("35228", "l", "352-28"),
    ("34939", "ken", "349-39"), ("34174", "ha", "341-74"), ("40223", "y", "402-23"),
    ("36070", "n", "360-70"),
]

# Full 227-group sequence of nr 9774 p (ff. 0691-0693, cross-checked against Vergleichung copy ff. 0693-0694).
# Tuple: (ww1ciphers_group, scan_group_or_corrected, ww1_gloss, corrected_gloss, evidence_tag)
MSG_9774_BASE = [
    ("33533", "33538?", "führ-", "für [cand. 3->8]", "TW_MATCH_CAND"),
    ("32676", "32676", "en", "en", "MATCH"),
    ("39213", "3921[3/8]", "unverzüglich", "unverzüglich", "MATCH"),
    ("33071", "33071", "Fall", "Fall", "MATCH"),
    ("33033", "33083", "fahr-", "Fällen [33071 33083 bigram in f.0616]", "VISUAL+TW_MATCH"),
    ("33503", "3350[3/8]", "Frist", "Frist [335-03 < 335-07 Front]", "ALPHA_KEEP_3"),
    ("39703", "39703", "vom", "vom", "MATCH"),
    ("45929", "45929", "date", "date", "MATCH"),
    ("33552", "33552", "Fussartillerie", "Fussartillerie", "MATCH"),
    ("34212", "34212", "haben", "haben", "MATCH"),
    ("35390", "35390", "leider", "leider", "MATCH"),
    ("30305", "30305/30805", "aber", "aber/auf [cand. 3->8]", "TW_MATCH_CAND"),
    ("37337", "37337", "Sache", "Sache", "MATCH"),
    ("36253", "36253", "nichts", "nichts", "MATCH"),
    ("31426", "31426", "besonder-", "besonder-", "MATCH"),
    ("30202", "30202", "ergeben", "ergeben", "MATCH"),
    ("34550", "34550", "ihm", "ihm", "MATCH"),
    ("39952", "39952", "weiter", "weiter", "MATCH"),
    ("34169", "34169", "H", "H", "MATCH"),
    ("40414", "40414", "Ziffer", "Ziffer", "MATCH"),
    ("30232", "30232", "null", "null", "MATCH"),
    ("34577", "34577", "ihn-/Ihr-", "ihn-/Ihr-", "MATCH"),
    ("32676", "32676", "en", "en", "MATCH"),
    ("39920", "39920", "was", "was", "MATCH"),
    ("37910", "37910", "Sie", "Sie", "MATCH"),
    ("39137", "39137", "unsere", "unsere", "MATCH"),
    ("31303", "31303", "Beispiel", "Beispiel", "MATCH"),
    ("32993", "3299[3/8]", "etwa(ig)", "etwa(ig)", "MATCH"),
    ("39356", "39356", "Verhältnis(s)", "Verhältnis(s)", "MATCH"),
    ("30305", "30305/30805", "aber", "aber/auf [cand. 3->8]", "TW_MATCH_CAND"),
    ("33145", "33145", "Feld-", "Feld-", "MATCH"),
    ("39026", "39026", "und", "und", "MATCH"),
    ("40039", "40039", "wie", "wie", "MATCH"),
    ("37316", "37316", "?", "?", "UNREAD"),
    ("37910", "37910", "Sie", "Sie", "MATCH"),
    ("31173", "31173", "beabsichtigen", "beabsichtigen", "MATCH"),
    ("36069", "36069", "müssen", "müssen", "MATCH"),
    ("33910", "33910", "Geschütz-", "Geschütz-", "MATCH"),
    ("37964", "37964", "sofort", "sofort", "MATCH"),
    ("34526", "34526", "?", "?", "UNREAD"),
    ("34047", "34047", "gleichzeitig", "gleichzeitig", "MATCH"),
    ("37976", "37976", "sollen", "sollen", "MATCH"),
    ("33533", "33538?", "führ-", "für [cand. 3->8]", "TW_MATCH_CAND"),
    ("32114", "32114", "der/des", "der/des", "MATCH"),
    ("33776", "33776", "gehört", "gehört", "MATCH"),
    ("37303", "37303", "rund", "rund", "MATCH"),
    ("34169", "34169", "H", "H", "MATCH"),
    ("32363", "32363", "eigene", "eigene", "MATCH"),
    ("37349", "37349", "sagen", "sagen", "MATCH"),
    ("40455", "40455", "zu", "zu", "MATCH"),
    ("40060", "40060", "wirken", "wirken", "MATCH"),
    ("36314", "36814", "Punkt (.)", "Punkt (.)", "VISUAL+ALPHA"),
    ("35927", "35927", "mit", "mit", "MATCH"),
    ("31495", "31495", "betreffend", "betreffend", "MATCH"),
    ("36394", "36394", "obwohl", "obwohl", "MATCH"),
    ("33507", "33507", "Front", "Front", "MATCH"),
    ("34130", "34130", "Grund", "Grund", "MATCH"),
    ("34545", "34545", "ich", "ich", "MATCH"),
    ("39705", "39705", "von", "von", "MATCH"),
    ("33071", "33071", "Fall", "Fall", "MATCH"),
    ("33033", "33083", "fahr-", "Fällen [33071 33083 bigram in f.0616]", "VISUAL+TW_MATCH"),
    ("31414", "31314", "Besitz", "bekannt [scan reads 31314]", "VISUAL_NON8"),
    ("40030", "40030", "wichtig", "wichtig", "MATCH"),
    ("34925", "34925", "keine", "keine", "MATCH"),
    ("30305", "30805", "aber", "auf", "VISUAL+TW_MATCH"),
    ("32043", "32048", "dazu", "dem", "VISUAL+TW_MATCH"),
    ("32532", "32502", "einschiff-", "[unverified 325-02; scan reads 0]", "VISUAL_NON8"),
    ("32676", "32676", "en", "en", "MATCH"),
    ("39969", "39969", "welche", "welche", "MATCH"),
    ("33455", "33455", "fortwährend", "fortwährend", "MATCH"),
    ("40455", "40455", "zu", "zu", "MATCH"),
    ("37745", "37745", "schwächen", "schwächen", "MATCH"),
    ("35039", "350[3/8]9", "Komma (,)", "Komma (,)", "MATCH"),
    ("39934", "39934", "wegen", "wegen", "MATCH"),
    ("32993", "3299[3/8]", "etwa(ig)", "etwa(ig)", "MATCH"),
    ("36317", "36317", "nötige", "nötige", "MATCH"),
    ("37330", "37830", "sagen", "sein [f.0618 match]", "TW_MATCH_CAND"),
    ("33051", "33051", "Fall", "Fall", "MATCH"),
    ("35039", "350[3/8]9", "Komma (,)", "Komma (,)", "MATCH"),
    ("34949", "34949", "Kenntnis", "Kenntnis", "MATCH"),
    ("36201", "36201", "nehmen", "nehmen", "MATCH"),
    ("39026", "39026", "und", "und", "MATCH"),
    ("31601", "31601", "bitte", "bitte", "MATCH"),
    ("35796", "35796", "melden", "melden", "MATCH"),
    ("37372", "37372", "sämtliche", "sämtliche", "MATCH"),
    ("39533", "395[3/8]9", "verständig-", "[scan final digit 9, not 3]", "VISUAL_NON8"),
    ("33304", "33304", "Flieger", "Flieger", "MATCH"),
    ("36070", "36070", "n", "n", "MATCH"),
    ("31314", "31314", "bekannt", "bekannt", "MATCH"),
    ("35039", "350[3/8]9", "Komma (,)", "Komma (,)", "MATCH"),
    ("31933", "3193[3/8]", "con-", "con-", "MATCH"),
    ("40455", "40455", "zu", "zu", "MATCH"),
    ("34369", "34369", "herstellen", "herstellen", "MATCH"),
    ("39026", "39026", "und", "und", "MATCH"),
    ("30305", "30305/30805", "aber", "aber/auf [cand. 3->8]", "TW_MATCH_CAND"),
    ("34504", "34504", "hundert", "hundert", "MATCH"),
    ("30526", "30526", "also", "also", "MATCH"),
    ("40507", "40507", "zurück", "zurück", "MATCH"),
    ("40455", "40455", "zu", "zu", "MATCH"),
    ("34036", "34036", "gleich", "gleich", "MATCH"),
    ("35039", "350[3/8]9", "Komma (,)", "Komma (,)", "MATCH"),
    ("33017", "33017", "Exzellenz", "Exzellenz", "MATCH"),
    ("32993", "3299[3/8]", "etwa(ig)", "etwa(ig)", "MATCH"),
    ("32114", "32114", "der/des", "der/des", "MATCH"),
    ("39093", "3909[3/8]", "ungünstig", "ungünstig", "MATCH"),
    ("32367", "32867", "eigenen", "erobert-/erprobt-", "VISUAL+TW_MATCH"),
    ("35651", "35651", "Mannschaften", "Mannschaften", "MATCH"),
    ("33053", "33053", "Fall/falls", "Fall/falls", "MATCH"),
    ("36314", "36814", "Punkt (.)", "Punkt (.)", "VISUAL+ALPHA"),
    ("33769", "33769", "gegenwärtig", "gegenwärtig", "MATCH"),
    ("37430", "37430", "schaffen", "schaffen", "MATCH"),
    ("35390", "35390", "leider", "leider", "MATCH"),
    ("32164", "32164", "dies-", "dies-", "MATCH"),
    ("36235", "36235", "nicht", "nicht", "MATCH"),
    ("32137", "32137", "die/der", "die/der", "MATCH"),
    ("33036", "33036", "fal", "fal", "MATCH"),
    ("40455", "40455", "zu", "zu", "MATCH"),
    ("37330", "37830", "sagen", "sein [f.0618 match]", "VISUAL+TW_MATCH"),
    ("36314", "36814", "Punkt (.)", "Punkt (.)", "VISUAL+ALPHA"),
    ("39925", "39925", "weder", "weder", "MATCH"),
    ("41334", "41334", "Bulgaren", "Bulgaren", "MATCH"),
    ("30513", "30518", "allerdings", "aller", "VISUAL+TW_MATCH"),
    ("31494", "31494", "betreff-", "betreff-", "MATCH"),
    ("30232", "30232", "null", "null", "MATCH"),
    ("30214", "30214", "figure", "figure", "MATCH"),
    ("35039", "350[3/8]9", "Komma (,)", "Komma (,)", "MATCH"),
    ("33013", "38013?", "Exzellenz", "soweit/sowie [cand. 3->8]", "TW_MATCH_CAND"),
    ("37303", "37303", "rund", "rund", "MATCH"),
    ("33071", "33071", "Fall", "Fall", "MATCH"),
    ("33033", "33083", "fahr-", "Fällen [33071 33083 bigram in f.0616]", "VISUAL+TW_MATCH"),
    ("40125", "40125", "wollen", "wollen", "MATCH"),
    ("40455", "40455", "zu", "zu", "MATCH"),
    ("37733", "37733", "schützen", "schützen", "MATCH"),
    ("36314", "36814", "Punkt (.)", "Punkt (.)", "VISUAL+ALPHA"),
    ("36076", "36076", "nach", "nach", "MATCH"),
    ("35794", "35794", "Meldung", "Meldung", "MATCH"),
    ("34949", "34949", "Kenntnis", "Kenntnis", "MATCH"),
    ("34212", "34212", "haben", "haben", "MATCH"),
    ("41334", "41334", "Bulgaren", "Bulgaren", "MATCH"),
    ("32114", "32114", "der/des", "der/des", "MATCH"),
    ("32425", "32425", "Eingeborenen", "Eingeborenen", "MATCH"),
    ("30232", "30232", "null", "null", "MATCH"),
    ("35453", "35453", "letzte", "letzte", "MATCH"),
    ("30469", "30469", "Adjutant", "Adjutant", "MATCH"),
    ("35927", "35927", "mit", "mit", "MATCH"),
    ("32137", "32137", "die/der", "die/der", "MATCH"),
    ("45273", "45273", "Schweiz or Türkei", "Schweiz or Türkei", "MATCH"),
    ("32045", "32045", "dazu", "dazu", "MATCH"),
    ("31932", "31932", "con-", "con-", "MATCH"),
    ("34526", "34526", "?", "?", "UNREAD"),
    ("31436", "31436", "besonder-", "besonder-", "MATCH"),
    ("36070", "36070", "n", "n", "MATCH"),
    ("32594", "32594", "Eisenbahn", "Eisenbahn", "MATCH"),
    ("30242", "30242", "?", "?", "UNREAD"),
    ("30242", "30242", "?", "?", "UNREAD"),
    ("36193", "3619[3/8]", "nehmen", "nehmen", "MATCH"),
    ("30305", "30305/30805", "aber", "aber/auf [cand. 3->8]", "TW_MATCH_CAND"),
    ("32137", "32137", "die/der", "die/der", "MATCH"),
    ("34733", "34733", "ja", "ja", "MATCH"),
    ("33924", "33924", "Geschütz-", "Geschütz-", "MATCH"),
    ("32676", "32676", "en", "en", "MATCH"),
    ("34102", "34102", "Grenze", "Grenze", "MATCH"),
    ("40455", "40455", "zu", "zu", "MATCH"),
    ("30363", "30363", "abgeben", "abgeben", "MATCH"),
    ("36314", "36814", "Punkt (.)", "Punkt (.)", "VISUAL+ALPHA"),
    ("39026", "39026", "und", "und", "MATCH"),
    ("42643", "42643", "Italien", "Italien", "MATCH"),
    ("40056", "40056", "wird", "wird", "MATCH"),
    ("33515", "33515", "Front", "Front", "MATCH"),
    ("31639", "31639", "gebeten", "gebeten", "MATCH"),
    ("35039", "350[3/8]9", "Komma (,)", "Komma (,)", "MATCH"),
    ("39934", "39934", "wegen", "wegen", "MATCH"),
    ("39705", "39705", "von", "von", "MATCH"),
    ("32137", "32137", "die/der", "die/der", "MATCH"),
    ("45273", "45273", "Schweiz or Türkei", "Schweiz or Türkei", "MATCH"),
    ("30531", "30531", "an", "an", "MATCH"),
    ("39463", "39463", "Verpflegung", "Verpflegung", "MATCH"),
    ("40056", "40056", "wird", "wird", "MATCH"),
    ("35039", "350[3/8]9", "Komma (,)", "Komma (,)", "MATCH"),
    ("39925", "39925", "weder", "weder", "MATCH"),
    ("39705", "39705", "von", "von", "MATCH"),
    ("39143", "39143", "unseren", "unseren", "MATCH"),
    ("33771", "33771", "Gegner", "Gegner", "MATCH"),
    ("36070", "36070", "n", "n", "MATCH"),
    ("30599", "30599", "annähernd", "annähernd", "MATCH"),
    ("42643", "42643", "Italien", "Italien", "MATCH"),
    ("30242", "30242", "?", "?", "UNREAD"),
    ("39316", "39316", "verfügbar", "verfügbar", "MATCH"),
    ("30905", "30905", "ausgiebig", "ausgiebig", "MATCH"),
    ("33733", "33733", "Gefangene", "Gefangene", "MATCH"),
    ("30202", "30202", "ergeben", "ergeben", "MATCH"),
    ("40007", "40007", "werden", "werden", "MATCH"),
    ("35043", "35043", "können", "können", "MATCH"),
    ("36314", "36814", "Punkt (.)", "Punkt (.)", "VISUAL+ALPHA"),
    ("34526", "34526", "?", "?", "UNREAD"),
    ("33963", "33963", "gewähr-", "gewähr-", "MATCH"),
    ("32676", "32676", "en", "en", "MATCH"),
    ("40001", "40001", "werde", "werde", "MATCH"),
    ("34545", "34545", "ich", "ich", "MATCH"),
    ("34707", "34707", "ist", "ist", "MATCH"),
    ("34495", "34495", "Hülfe", "Hülfe", "MATCH"),
    ("33432", "38432?", "fortgesetzt", "t [cand. 3->8]", "TW_MATCH_CAND"),
    ("35453", "35453", "letzte", "letzte", "MATCH"),
    ("34550", "34550", "ihm", "ihm", "MATCH"),
    ("39930", "39930", "Weg(e)", "Weg(e)", "MATCH"),
    ("32676", "32676", "en", "en", "MATCH"),
    ("33450", "33450", "Fortsetzung", "Fortsetzung", "MATCH"),
    ("32676", "32676", "en", "en", "MATCH"),
    ("32114", "32114", "der/des", "der/des", "MATCH"),
    ("32425", "32425", "Eingeborenen", "Eingeborenen", "MATCH"),
    ("34136", "34136", "Gruppe", "Gruppe", "MATCH"),
    ("35039", "350[3/8]9", "Komma (,)", "Komma (,)", "MATCH"),
    ("35927", "35927", "mit", "mit", "MATCH"),
    ("33071", "33071", "Fall", "Fall", "MATCH"),
    ("33033", "33083", "fahr-", "Fällen [33071 33083 bigram in f.0616]", "VISUAL+TW_MATCH"),
    ("33322", "38822", "Flugzeug-", "über [f.0618 match]", "VISUAL+TW_MATCH"),
    ("32166", "32166", "Disposition", "Disposition", "MATCH"),
    ("32130", "32130", "die", "die", "MATCH"),
    ("36093", "36093", "[unreadable]", "[unreadable]", "UNREAD"),
    ("33147", "33147", "Feld-", "Feld-", "MATCH"),
    ("40455", "40455", "zu", "zu", "MATCH"),
    ("35042", "35042", "kommen", "kommen", "MATCH"),
    ("33036", "33036", "fal", "fal", "MATCH"),
    ("30232", "30232", "null", "null", "MATCH"),
    ("34939", "34939", "ken", "ken", "MATCH"),
    ("34174", "34174", "ha", "ha", "MATCH"),
    ("40251", "40251", "yn", "yn", "MATCH"),
]

# Explicit catalogue + primary-scan errata table
ERRATA_ROWS = [
    ("CAT_META", "catalogue_record.folio_note", "40493", "40490", "1", "PROVED_SCAN", "Both f.0616 and f.0618 clearly type 40490 (= zur), not 40493."),
    ("CAT_META", "catalogue_record.status", "Code not established / no reading", "Red Falkenhayn Satzbuch (ww1ciphers.com, Nov 2026)", "3", "PRIOR_ART", "All 3 telegrams already published on ww1ciphers.com under /messages/sb-falkenhayn/x-pless-constantinople-gallipoli-1915."),
    ("CAT_META", "catalogue_record.folio_note (f.0616 vs f.0618)", "nr. 17760 op only noted", "f.0616 = nr . 17761 op; f.0618 = nr . 17760 op", "2", "PROVED_SCAN", "Sequential Pless Ops-Abt. numbers distinguish No. 741 (17761) and No. 742 (17760)."),
    ("WW1_F0618", "f.0618 left dark margin", "[?]0599 (lost digit)", "[3]0599 (annähernd)", "1", "VISUAL_GAMMA", "Gamma=0.45 lift of raw 4800x7016 TIFF reveals curved right half of '3' aligned under '3' of 37829; left curve grazed by scan crease."),
    ("WW1_F0691_8", "f.0691-0694 Punkt (.)", "36314", "36814", "6", "VISUAL+ALPHA", "363-14 violates alphabetical order (falls between 362-68 noch and 363-44 Oberst); 368-14 fits P. Native 4x TIFF shows closed figure-8."),
    ("WW1_F0691_8", "f.0691-0694 über", "33322 (Flugzeug-)", "38822 (über)", "1", "VISUAL+TW_MATCH", "Native 3x TIFF (f.0692 L14) shows closed 8s in d2 and d3; matches f.0618 38822 = über."),
    ("WW1_F0691_8", "f.0691-0694 erobert-/erprobt-", "32367 (eigenen)", "32867 (erobert-/erprobt-)", "1", "VISUAL+TW_MATCH", "Native TIFF (f.0692 L1 & f.0693 Vergleichung row 6) shows closed 8 in d3; matches f.0616/f.0618 32867."),
    ("WW1_F0691_8", "f.0691-0694 aller", "30513 (allerdings)", "30518 (aller)", "1", "VISUAL+TW_MATCH", "Native TIFF (f.0692 L3 & f.0693 Vergleichung row 8R) shows closed 8 in d5; matches f.0618 30518."),
    ("WW1_F0691_8", "f.0691-0694 33071 33083 bigram", "33033 (fahr-)", "33083 (Fällen)", "4", "VISUAL+TW_MATCH", "All 4 follow 33071; native TIFF shows closed 8 in d4; matches unambiguous typewriter bigram 33071 33083 in f.0616."),
    ("WW1_F0691_8", "f.0691 L8 / f.0693 V2 dem", "32043 (dazu)", "32048 (dem)", "1", "VISUAL+TW_MATCH", "Native TIFF (f.0693 Vergleichung row 2) shows closed 8 in d5; matches f.0618 32048."),
    ("WW1_F0691_8", "f.0691 L8 / f.0693 V2 auf", "30305 (aber)", "30805 (auf)", "1", "VISUAL+TW_MATCH", "Native TIFF (f.0693 Vergleichung row 2) shows closed 8 in d3; matches f.0618 30805 (other 4 occurrences flagged as TW_MATCH_CAND)."),
    ("WW1_F0691_8", "f.0692 L2 / f.0693 V8 sein", "37330 (sagen)", "37830 (sein)", "1", "VISUAL+TW_MATCH", "40455 37830 36814 = 'zu sein .', identical to f.0618 '40455 37830 punkt'; second occ. at f.0691 L9 flagged as TW_MATCH_CAND."),
    ("WW1_F0691_8", "f.0691-0694 remaining 3->8 candidates", "30305/33533/33013/33432/37330", "30805/33538/38013/38432/37830", "9", "TW_MATCH_CAND", "Additional 3->8 collisions with f.0616/f.0618 typewriter codebook not independently forced without the complete Red Satzbuch key."),
    ("WW1_F0691_N8", "f.0691 L8 / f.0693 V2", "31414 (Besitz)", "31314 (bekannt)", "1", "VISUAL_NON8", "Both Copy I (f.0691 L8) and Vergleichung Copy II (f.0693 row 2) clearly print 31314, not 31414."),
    ("WW1_F0691_N8", "f.0691 L8 / f.0693 V3", "32532 (einschiff-)", "32502", "1", "VISUAL_NON8", "Both Copy I (f.0691 L8) and Vergleichung Copy II (f.0693 row 3) clearly print open-top '0' in d4 (32502), not '3'."),
    ("WW1_F0691_N8", "f.0691 L10 / f.0693 V4", "39533 (verständig-)", "395[3/8]9", "1", "VISUAL_NON8", "Both Copy I (f.0691 L10) and Vergleichung Copy II (f.0693 row 4) clearly print final digit '9', not '3'."),
]

EXPECTED_COUNTS = {
    "msg_741_groups": 74,
    "msg_742_groups": 135,
    "msg_9774_groups": 227,
}

# Verified SHA-256 digests of downloaded NARA T1022 roll 759 full-res TIFF frames (NAID 336511516)
# Recomputed from disk whenever _ia/f*.tif are present.
PINNED_NARA_SHAS = [
    ("f0615.tif", 33789758, "336512131", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00615.tif"),
    ("f0616.tif", 35922638, "336512132", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00616.tif"),
    ("f0617.tif", 33565246, "336512133", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00617.tif"),
    ("f0618.tif", 33677502, "336512134", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00618.tif"),
    ("f0619.tif", 33565246, "336512135", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00619.tif"),
    ("f0620.tif", 33452990, "336512136", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00620.tif"),
    ("f0621.tif", 31738286, "336512137", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00621.tif"),
    ("f0690.tif", 34608710, "336512206", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00690.tif"),
    ("f0691.tif", 36176718, "336512207", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00691.tif"),
    ("f0692.tif", 36371662, "336512208", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00692.tif"),
    ("f0693.tif", 36259406, "336512209", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00693.tif"),
    ("f0694.tif", 36259406, "336512210", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00694.tif"),
    ("f0695.tif", 36147150, "336512211", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00695.tif"),
    ("f0696.tif", 36259406, "336512212", "https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-0759/T1022-0759-00696.tif"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def digit_stats(groups: list[str]) -> dict:
    all_d = "".join(groups)
    tail_d = "".join(g[1:] for g in groups)
    ca = collections.Counter(all_d)
    ct = collections.Counter(tail_d)
    return {
        "groups": len(groups),
        "total_digits": len(all_d),
        "count_8_all": ca["8"],
        "pct_8_all": round(100.0 * ca["8"] / len(all_d), 2),
        "count_3_all": ca["3"],
        "pct_3_all": round(100.0 * ca["3"] / len(all_d), 2),
        "tail_digits": len(tail_d),
        "count_8_pos1_4": ct["8"],
        "pct_8_pos1_4": round(100.0 * ct["8"] / len(tail_d), 2),
        "count_3_pos1_4": ct["3"],
        "pct_3_pos1_4": round(100.0 * ct["3"] / len(tail_d), 2),
    }


def compute_all() -> dict:
    g741 = [g for g, _, _ in MSG_741_F0616]
    g742 = [g for g, _, _ in MSG_742_F0618]
    g9774_ww1 = [w for w, _, _, _, _ in MSG_9774_BASE]

    assert len(g741) == EXPECTED_COUNTS["msg_741_groups"], f"741 len {len(g741)}"
    assert len(g742) == EXPECTED_COUNTS["msg_742_groups"], f"742 len {len(g742)}"
    assert len(g9774_ww1) == EXPECTED_COUNTS["msg_9774_groups"], f"9774 len {len(g9774_ww1)}"

    s741 = digit_stats(g741)
    s742 = digit_stats(g742)
    s9774 = digit_stats(g9774_ww1)

    pool_n = s741["total_digits"] + s742["total_digits"]
    pool_k8 = s741["count_8_all"] + s742["count_8_all"]
    p8_all = pool_k8 / pool_n
    pval_all = (1.0 - p8_all) ** s9774["total_digits"]

    pool_tn = s741["tail_digits"] + s742["tail_digits"]
    pool_tk8 = s741["count_8_pos1_4"] + s742["count_8_pos1_4"]
    p8_tail = pool_tk8 / pool_tn
    pval_tail = (1.0 - p8_tail) ** s9774["tail_digits"]

    # Shared prefix length between No. 741 and No. 742
    shared_prefix = 0
    for a, b in zip(g741, g742):
        if a == b:
            shared_prefix += 1
        else:
            break

    # Unambiguous typewriter codebook (f.0616 + f.0618)
    tw_map: dict[str, str] = {}
    for g, m, _ in MSG_741_F0616 + MSG_742_F0618:
        tw_map[g] = m

    # 3->8 collisions from ww1ciphers f.0691 baseline into typewriter codebook
    c9774 = collections.Counter(g9774_ww1)
    collisions = []
    for g, cnt in sorted(c9774.items()):
        pos = [i for i in range(1, 5) if g[i] == "3"]
        hits = []
        for r in range(1, len(pos) + 1):
            for comb in itertools.combinations(pos, r):
                arr = list(g)
                for i in comb:
                    arr[i] = "8"
                cand = "".join(arr)
                if cand in tw_map:
                    hits.append((cand, tw_map[cand]))
        if hits:
            collisions.append({"ww1_group": g, "count_in_9774": cnt, "tw_matches": hits})

    # Compute/load scan SHA-256 digests
    ia_dir = HERE / "_ia"
    existing_json = HERE / "cat12029_verified.json"
    prior_shas = {}
    if existing_json.is_file():
        old = json.loads(existing_json.read_text(encoding="utf-8"))
        for rec in old.get("nara_scans", []):
            prior_shas[rec["file"]] = rec["sha256"]

    nara_scans = []
    for fname, exp_bytes, obj_id, url in PINNED_NARA_SHAS:
        p = ia_dir / fname
        if p.is_file():
            digest = sha256_file(p)
            sz = p.stat().st_size
        elif fname in prior_shas:
            digest = prior_shas[fname]
            sz = exp_bytes
        else:
            raise FileNotFoundError(f"Missing scan {fname} and no prior SHA-256 in cat12029_verified.json")
        nara_scans.append({
            "file": fname,
            "bytes": sz,
            "nara_object_id": obj_id,
            "url": url,
            "sha256": digest,
        })

    # Build deduplicated verified codebook entries (key.tsv) from unambiguous typewriter f.0616 + f.0618
    # plus proved corrections from f.0691-0694
    key_entries: dict[str, tuple[str, str, str]] = {}
    for g, m, pl in MSG_741_F0616:
        key_entries[g] = (m, "f0616", "TYPEWRITER_VERIFIED")
    for g, m, pl in MSG_742_F0618:
        if g in key_entries:
            src = "f0616+f0618"
        else:
            src = "f0618"
        status = "TYPEWRITER_GAMMA_LIFT" if g == "30599" else "TYPEWRITER_VERIFIED"
        key_entries[g] = (m, src, status)
    if "36814" not in key_entries:
        key_entries["36814"] = ("Punkt (.)", "f0691-0693 (x6)", "VISUAL+ALPHA_VERIFIED")

    # Verified errata counts
    proved_8_groups = sum(
        int(r[4]) for r in ERRATA_ROWS if r[0] == "WW1_F0691_8" and r[5] in ("VISUAL+ALPHA", "VISUAL+TW_MATCH")
    )
    cand_8_groups = sum(int(r[4]) for r in ERRATA_ROWS if r[5] == "TW_MATCH_CAND")
    non8_groups = sum(int(r[4]) for r in ERRATA_ROWS if r[5] == "VISUAL_NON8")

    return {
        "catalogue_id": 12029,
        "verdict": "PARTIAL_BREAK",
        "verdict_subtype": "PRIOR_ART_RESOLUTION_WITH_PRIMARY_SCAN_ERRATA",
        "novelty_claim": f"Prior-art resolution (NOT a new modern break): all three telegrams were already decoded and published by George Lasry (Nov 2026) on ww1ciphers.com using the Red 'Falkenhayn' Satzbuch (PAGLI, pages 303-406, initial 1 -> 3). New original contribution: primary-scan forensic audit of 14 full-res NARA TIFFs proving systematic 8->3 Ferndruck teleprinter misreadings (0/{s9774['total_digits']} '8' digits in ww1ciphers.com nr 9774 p vs {100.0*p8_all:.2f}% in f.0616+f.0618, P = {pval_all:.3e}), recovering {non8_groups} non-'8' digit discrepancies on f.0691-0694, lifting clipped [3]0599 on f.0618, and correcting catalogue_record metadata (40493 -> 40490; 17761 op vs 17760 op).",
        "archive_source": {
            "repository": "U.S. National Archives (NARA)",
            "record_group": "RG 242, microfilm T1022, roll 759",
            "naid": "336511516",
            "frames_inspected": ["0615", "0616", "0617", "0618", "0619", "0620", "0621", "0690", "0691", "0692", "0693", "0694", "0695", "0696"],
            "telegrams": [
                {"no": "741", "pless_op": "17761 op", "date": "1915-11-07", "frames": "0616-0617", "admiralstab_ref": "B 21006 III", "etappe": "ZOM 1002 / Germania Etappe Nr. 551", "groups": len(g741)},
                {"no": "742", "pless_op": "17760 op", "date": "1915-11-07", "frames": "0618-0619", "admiralstab_ref": "B 21007 III", "etappe": "ZOM 1003 / Germania Etappe Nr. 552", "groups": len(g742)},
                {"no": "9774 p", "pless_op": "3 b st n 542", "date": "1915-11-16", "frames": "0691-0695", "admiralstab_ref": "B 21584 III (Ferndr. 752)", "etappe": "Germania Etappe Constantinopel Nr. 621", "groups": len(g9774_ww1)},
            ],
        },
        "prior_art": [
            {
                "source": "The WWI Cipher Repository (ww1ciphers.com) — The Red 'Falkenhayn' Satzbuch",
                "author": "George Lasry",
                "date": "November 2026",
                "urls": [
                    "https://ww1ciphers.com/chapter/satzbuch-falkenhayn",
                    "https://ww1ciphers.com/messages/sb-falkenhayn/x-pless-constantinople-gallipoli-1915",
                    "https://ww1ciphers.com/message/nara-rg242-t1022-r759-0616-unidentified",
                    "https://ww1ciphers.com/message/nara-rg242-t1022-r759-0618-unidentified",
                    "https://ww1ciphers.com/message/nara-rg242-t1022-r759-0691-unidentified",
                ],
                "note": "Identifies the codebook as the Red 'Falkenhayn' Satzbuch (PAGLI, pages 303-406, initial 1 replaced by 3; place-name supplement 407+; null 30232; Givierge Dec 1915). Also notes Mackensen SB Punkt 42577 on roll 759 frame 0669 (14 Nov 1915).",
            }
        ],
        "counts": {
            "msg_741_groups": len(g741),
            "msg_742_groups": len(g742),
            "msg_9774_groups": len(g9774_ww1),
            "total_groups": len(g741) + len(g742) + len(g9774_ww1),
            "shared_prefix_741_742": shared_prefix,
            "unique_typewriter_entries": len(tw_map),
            "verified_key_tsv_rows": len(key_entries),
            "errata_total_rows": len(ERRATA_ROWS),
            "proved_3_to_8_occurrences": proved_8_groups,
            "candidate_3_to_8_occurrences": cand_8_groups,
            "non8_scan_corrections_f0691": non8_groups,
            "collision_types_9774_to_tw": len(collisions),
        },
        "digit_8_forensics": {
            "f0616_typewriter": s741,
            "f0618_typewriter": s742,
            "f0691_ww1ciphers_ferndruck": s9774,
            "pooled_typewriter_p8_all": round(p8_all, 6),
            "expected_8s_in_f0691_all": round(p8_all * s9774["total_digits"], 2),
            "exact_binomial_p_zero_8s_all": f"{pval_all:.3e}",
            "pooled_typewriter_p8_pos1_4": round(p8_tail, 6),
            "expected_8s_in_f0691_pos1_4": round(p8_tail * s9774["tail_digits"], 2),
            "exact_binomial_p_zero_8s_pos1_4": f"{pval_tail:.3e}",
        },
        "collisions_3_to_8": collisions,
        "key_entries": key_entries,
        "errata_rows": ERRATA_ROWS,
        "nara_scans": nara_scans,
    }


def render_key_tsv(data: dict) -> str:
    buf = io.StringIO()
    buf.write("# Verified Red 'Falkenhayn' Satzbuch entries from NARA T1022 roll 759 (Cat 12029)\n")
    buf.write("# Prior art: George Lasry / ww1ciphers.com (Nov 2026); primary-scan audited.\n")
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(["codegroup", "meaning", "page_line", "source_frame", "status"])
    for g in sorted(data["key_entries"]):
        meaning, src, status = data["key_entries"][g]
        pl = f"{g[:3]}-{g[3:]}"
        w.writerow([g, meaning, pl, src, status])
    return buf.getvalue()


def render_tokens_tsv() -> str:
    buf = io.StringIO()
    buf.write("# Token-by-token audit of Cat 12029: No. 741 (f.0616), No. 742 (f.0618), No. 9774 p (ff.0691-0694)\n")
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(["token_id", "message", "idx", "ww1_or_baseline_group", "scan_verified_group", "ww1_gloss", "audit_gloss", "audit_status"])
    for i, (g, m, _) in enumerate(MSG_741_F0616, start=1):
        w.writerow([f"741_f0616:{i:03d}", "741_f0616", i, g, g, m, m, "TYPEWRITER_MATCH"])
    for i, (g, m, _) in enumerate(MSG_742_F0618, start=1):
        st = "GAMMA_LIFTED_MARGIN" if g == "30599" else "TYPEWRITER_MATCH"
        w.writerow([f"742_f0618:{i:03d}", "742_f0618", i, "[?]0599" if g == "30599" else g, "[3]0599" if g == "30599" else g, "?" if g == "30599" else m, m, st])
    for i, (wg, sg, wm, am, st) in enumerate(MSG_9774_BASE, start=1):
        w.writerow([f"9774p_f0691:{i:03d}", "9774p_f0691", i, wg, sg, wm, am, st])
    return buf.getvalue()


def render_errata_tsv() -> str:
    buf = io.StringIO()
    buf.write("# Primary-scan errata vs catalogue_record and ww1ciphers.com (Nov 2026)\n")
    w = csv.writer(buf, delimiter="\t", lineterminator="\n")
    w.writerow(["erratum_id", "category", "location", "baseline_reading", "verified_reading", "occurrences", "evidence_class", "notes"])
    for idx, row in enumerate(ERRATA_ROWS, start=1):
        w.writerow([f"E{idx:02d}", *row])
    return buf.getvalue()


def render_report(data: dict) -> str:
    c = data["counts"]
    d = data["digit_8_forensics"]
    lines = [
        "---",
        "license: MIT",
        "catalogue_id: 12029",
        f"verdict: {data['verdict']}",
        f"verdict_subtype: {data['verdict_subtype']}",
        "---",
        "",
        "# Catalogue 12029 — Prior-Art Resolution & Primary-Scan Forensic Audit (NARA RG 242, T1022, roll 759)",
        "",
        "> **License:** MIT License (see `LICENSE`). All counts, tables, and statistics are emitted programmatically by `replay_cat12029.py`.",
        "",
        "## 1. Executive Summary & Honest Prior-Art Framing",
        "",
        "Catalogue item **#12029** (*Code telegrams from Pless to Colonel von Lossow and Marshal Liman von Sanders, Constantinople, 7 and 16 November 1915*) is **NOT a new modern break**. All three telegrams were already decoded and published by **George Lasry (November 2026)** on *The WWI Cipher Repository* (`ww1ciphers.com`) under the **Red \"Falkenhayn\" *Satzbuch*** (`PAGLI`, pages `303–406`, initial `1 → 3`, place-name supplement `407+`, null `30232`).",
        "",
        "The catalogue record (`status: \"No reading on the sheets viewed... Code not established\"`) expressly noted that *\"the site's deciphered lists were not consulted\"*. Consulting those pages and independently auditing all **14 full-resolution NARA TIFF scans** (`f0615`–`f0621`, `f0690`–`f0696`, NAID `336511516`) establishes three concrete contributions:",
        "",
        f"1. **Prior-art resolution:** Links all three telegrams (**{c['total_groups']}** five-digit groups total: **{c['msg_741_groups']}** in No. 741, **{c['msg_742_groups']}** in No. 742, **{c['msg_9774_groups']}** in No. 9774 p; shared prefix of **{c['shared_prefix_741_742']}** groups between Nos. 741 and 742) to the published Red \"Falkenhayn\" *Satzbuch* reading.",
        f"2. **Forensic discovery of systematic `8 → 3` teleprinter misreadings in `nr 9774 p` (`f0691`–`f0694`):** On the Admiralstab *Ferndruck-Anlage* ticker tape, the digit `8` has a thin/faint upper-left loop. The published `ww1ciphers.com` transcription contains **`0` occurrences of `'8'` across all {d['f0691_ww1ciphers_ferndruck']['total_digits']} digits**, versus **{d['f0616_typewriter']['count_8_all']}/{d['f0616_typewriter']['total_digits']} ({d['f0616_typewriter']['pct_8_all']:.2f}%)** in typed `f.0616` and **{d['f0618_typewriter']['count_8_all']}/{d['f0618_typewriter']['total_digits']} ({d['f0618_typewriter']['pct_8_all']:.2f}%)** in typed `f.0618` (pooled `p('8') = {d['pooled_typewriter_p8_all']:.4f}`; expected **{d['expected_8s_in_f0691_all']:.1f}** `'8'`s; exact binomial **`P = {d['exact_binomial_p_zero_8s_all']}`**; positions 1–4 only: **`P = {d['exact_binomial_p_zero_8s_pos1_4']}`**).",
        f"   - **{c['proved_3_to_8_occurrences']}** token occurrences are independently proved `3 → 8` errors by native-resolution glyph inspection plus alphabetical order (`36314 → 36814` *Punkt* ×6) or exact match to typed `f.0616`/`f.0618` (`33322` *\"Flugzeug-\"* → `38822` *über*, `32367` *\"eigenen\"* → `32867` *erobert-/erprobt-*, `30513` *\"allerdings\"* → `30518` *aller*, `33033` *\"fahr-\"* → `33083` ×4 in bigram `33071 33083`, `32043` → `32048` *dem*, `30305` → `30805` *auf* at L8, `37330` → `37830` *sein* at `40455 37830 36814`).",
        f"   - **{c['candidate_3_to_8_occurrences']}** further occurrences across `30305/33533/33013/33432/37330` collide with typed `f.0616`/`f.0618` under `3 → 8` and are conservatively tagged `TW_MATCH_CAND` pending the full printed codebook.",
        f"3. **Non-`'8'` primary-scan & catalogue errata:** Both Copy I (`f.0691`) and the checked *Vergleichung* Copy II (`f.0693`) clearly print `31314` (not `31414`), `32502` (not `32532`), and `395[3/8]9` (final digit `9`, not `3`). Gamma-lifting `f.0618`'s dark left crease recovers `[3]0599` (*annähernd*) for `[?]0599`. Catalogue metadata is corrected from `40493` to **`40490`** (*zur*), and sequential Pless references `nr . 17761 op` (`f.0616`) vs `nr . 17760 op` (`f.0618`) are separated.",
        "",
        "## 2. Archival Sources & Telegram Inventory",
        "",
        "| Telegram | Pless Ref | Date | NARA Frames | Admiralstab Routing | Groups |",
        "|---|---|---|---|---|---:|",
    ]
    for t in data["archive_source"]["telegrams"]:
        lines.append(f"| No. {t['no']} | `{t['pless_op']}` | {t['date']} | T1022 r.759 ff. {t['frames']} | `{t['admiralstab_ref']}` ({t['etappe']}) | {t['groups']} |")
    lines += [
        "",
        "Adjacent frames checked: `f.0615`, `f.0620`–`f.0621` (separate clear telegram, no draft for Nos. 741–742), `f.0690`, `f.0696` (17 Nov clear telegram to Major Schlee, no draft for No. 9774 p).",
        "",
        "## 3. Digit-`'8'` Forensic Test (`Ferndruck` Tape vs. Typewriter)",
        "",
        "| Telegram / Copy | Groups | Total Digits | `'8'` Count (%) | `'3'` Count (%) | Pos 1–4 `'8'` (%) |",
        "|---|---:|---:|---:|---:|---:|",
        f"| No. 741 (`f.0616`, typed) | {d['f0616_typewriter']['groups']} | {d['f0616_typewriter']['total_digits']} | {d['f0616_typewriter']['count_8_all']} ({d['f0616_typewriter']['pct_8_all']:.2f}%) | {d['f0616_typewriter']['count_3_all']} ({d['f0616_typewriter']['pct_3_all']:.2f}%) | {d['f0616_typewriter']['count_8_pos1_4']} ({d['f0616_typewriter']['pct_8_pos1_4']:.2f}%) |",
        f"| No. 742 (`f.0618`, typed) | {d['f0618_typewriter']['groups']} | {d['f0618_typewriter']['total_digits']} | {d['f0618_typewriter']['count_8_all']} ({d['f0618_typewriter']['pct_8_all']:.2f}%) | {d['f0618_typewriter']['count_3_all']} ({d['f0618_typewriter']['pct_3_all']:.2f}%) | {d['f0618_typewriter']['count_8_pos1_4']} ({d['f0618_typewriter']['pct_8_pos1_4']:.2f}%) |",
        f"| No. 9774 p (`f.0691`, *ww1ciphers* transcript) | {d['f0691_ww1ciphers_ferndruck']['groups']} | {d['f0691_ww1ciphers_ferndruck']['total_digits']} | {d['f0691_ww1ciphers_ferndruck']['count_8_all']} ({d['f0691_ww1ciphers_ferndruck']['pct_8_all']:.2f}%) | {d['f0691_ww1ciphers_ferndruck']['count_3_all']} ({d['f0691_ww1ciphers_ferndruck']['pct_3_all']:.2f}%) | {d['f0691_ww1ciphers_ferndruck']['count_8_pos1_4']} ({d['f0691_ww1ciphers_ferndruck']['pct_8_pos1_4']:.2f}%) |",
        "",
        f"Exact binomial test against pooled typewriter `p('8') = {d['pooled_typewriter_p8_all']:.4f}`: **`P(0 '8's in {d['f0691_ww1ciphers_ferndruck']['total_digits']}) = {d['exact_binomial_p_zero_8s_all']}`** (expected **{d['expected_8s_in_f0691_all']:.1f}** `'8'`s). Excluding leading digit position 0 (`p('8') = {d['pooled_typewriter_p8_pos1_4']:.4f}`): **`P(0 in {d['f0691_ww1ciphers_ferndruck']['tail_digits']}) = {d['exact_binomial_p_zero_8s_pos1_4']}`**.",
        "",
        "## 4. Errata Summary (see `cat12029_errata.tsv`)",
        "",
        "| ID | Location | Baseline | Verified | Occ. | Class |",
        "|---|---|---|---|---:|---|",
    ]
    for r in ERRATA_ROWS:
        lines.append(f"| `{r[0]}` | {r[1]} | `{r[2]}` | `{r[3]}` | {r[4]} | `{r[5]}` |")
    lines += [
        "",
        "## 5. Primary-Scan SHA-256 Digests (NARA T1022 roll 759, NAID `336511516`)",
        "",
        "| Frame | Bytes | NARA Object ID | SHA-256 |",
        "|---|---:|---|---|",
    ]
    for s in data["nara_scans"]:
        lines.append(f"| `{s['file']}` | {s['bytes']} | `{s['nara_object_id']}` | `{s['sha256']}` |")
    lines += [
        "",
        "## 6. Prior-Art Citations",
        "",
        "- George Lasry, *The Red \"Falkenhayn\" Satzbuch*, The WWI Cipher Repository (`ww1ciphers.com`, November 2026): `/chapter/satzbuch-falkenhayn`, `/messages/sb-falkenhayn/x-pless-constantinople-gallipoli-1915`, and individual message pages for frames `0616`, `0618`, and `0691`.",
        "- Historical background noted there: Givierge (December 1915 study of Falkenhayn–Sofia/Constantinople traffic); Liman von Sanders, *Fünf Jahre Türkei* (1920, pp. 125–126).",
        "",
    ]
    return "\n".join(lines)


def render_staged_issue(data: dict) -> str:
    c = data["counts"]
    d = data["digit_8_forensics"]
    lines = [
        "> **STAGED ARCHIVE-ONLY** — Do **not** submit upstream without explicit maintainer/user authorization.",
        "",
        "# Prior-art resolution & errata: catalogue 12029 — Pless to Lossow / Liman von Sanders, Nov 1915 (Red Falkenhayn Satzbuch)",
        "",
        "**License:** MIT License (see `LICENSE`). All counts and statistics below are computed deterministically by `replay_cat12029.py`.",
        "",
        "## Status: Already Decoded (Prior Art) + Primary-Scan Errata",
        "",
        "Catalogue **#12029** (`NARA, RG 242, T1022, roll 759, ff. 0616–0619, 0691–0695`; NAID `336511516`) is **already decoded and published** by **George Lasry (November 2026)** on *The WWI Cipher Repository* (`ww1ciphers.com`) under the **Red \"Falkenhayn\" *Satzbuch*** (`PAGLI`, pages `303–406`, initial `1 → 3`, null `30232`). We make **no novelty claim** to breaking the codebook or the three telegrams.",
        "",
        "However, an independent audit of all **14 full-resolution NARA TIFF scans** (`f0615`–`f0621`, `f0690`–`f0696`) surfaces three concrete catalogue & transcription corrections:",
        "",
        f"1. **Systematic `8 → 3` teleprinter misreading in `nr 9774 p` (`ff. 0691–0694`) on `ww1ciphers.com`:** The published transcript contains **`0` occurrences of `'8'` across {d['f0691_ww1ciphers_ferndruck']['total_digits']} digits** ({c['msg_9774_groups']} five-digit groups), versus **{d['f0616_typewriter']['count_8_all']}/{d['f0616_typewriter']['total_digits']} ({d['f0616_typewriter']['pct_8_all']:.2f}%)** in typed `f.0616` and **{d['f0618_typewriter']['count_8_all']}/{d['f0618_typewriter']['total_digits']} ({d['f0618_typewriter']['pct_8_all']:.2f}%)** in typed `f.0618` (exact binomial **`P = {d['exact_binomial_p_zero_8s_all']}`**, expected **{d['expected_8s_in_f0691_all']:.1f}** `'8'`s; positions 1–4: **`P = {d['exact_binomial_p_zero_8s_pos1_4']}`**).",
        "   - Notable proved corrections (visual + alphabetical / typed-frame match):",
        "     - `36314` → **`36814`** (*Punkt (.)*, ×6; `363-14` violates alphabetical order between *noch* and *Oberst*).",
        "     - `33322` (*\"Flugzeug-\"*) → **`38822`** (*über*, ×1; matches typed `f.0618`).",
        "     - `32367` (*\"eigenen\"*) → **`32867`** (*erobert-/erprobt-*, ×1; matches typed `f.0616`/`f.0618`).",
        "     - `30513` (*\"allerdings\"*) → **`30518`** (*aller*, ×1; matches typed `f.0618`).",
        "     - `33033` (*\"fahr-\"*) → **`33083`** (×4, in repeated bigram `33071 33083` matching typed `f.0616`).",
        "     - `32043` → **`32048`** (*dem*, ×1 at `f.0691` L8 / `f.0693` V2).",
        "     - `30305` → **`30805`** (*auf*, ×1 proved at `f.0691` L8 / `f.0693` V2; 4 further occurrences flagged as candidates).",
        "     - `37330` → **`37830`** (*sein*, ×1 proved in `40455 37830 36814` matching `f.0618`; 1 further occurrence flagged as candidate).",
        f"   - **{c['candidate_3_to_8_occurrences']}** additional occurrences (`30305`, `33533`, `33013`, `33432`, `37330`) collide with `f.0616`/`f.0618` under `3 → 8` and are conservatively tagged `TW_MATCH_CAND`.",
        "2. **Three non-`'8'` digit corrections on `nr 9774 p` (confirmed on both Copy I `f.0691` and *Vergleichung* Copy II `f.0693`) + margin recovery on `f.0618`:**",
        "   - `f.0691` L8 / `f.0693` V2: `31414` (*Besitz*) → **`31314`** (*bekannt*).",
        "   - `f.0691` L8 / `f.0693` V3: `32532` (*einschiff-*) → **`32502`** (open-top `0` in `d4`).",
        "   - `f.0691` L10 / `f.0693` V4: `39533` (*verständig-*) → **`395[3/8]9`** (final digit `9`, not `3`).",
        "   - `f.0618` left margin: `[?]0599` → **`[3]0599`** (*annähernd*; gamma-lifted `3` aligned under `37829`).",
        "3. **Catalogue metadata corrections:** `folio_note` `40493` → **`40490`** (*zur*); `f.0616` ends `nr . 17761 op` (No. 741) whereas `f.0618` ends `nr . 17760 op` (No. 742).",
        "",
        "## Primary Scan Digests (key frames)",
        "",
    ]
    for s in data["nara_scans"]:
        if s["file"] in ("f0616.tif", "f0618.tif", "f0691.tif", "f0692.tif", "f0693.tif", "f0694.tif"):
            lines.append(f"- `{s['file']}` ({s['bytes']} B, NARA `{s['nara_object_id']}`): `{s['sha256']}`")
    lines += [
        "",
        "## References",
        "",
        "- `https://ww1ciphers.com/chapter/satzbuch-falkenhayn`",
        "- `https://ww1ciphers.com/message/nara-rg242-t1022-r759-0616-unidentified`",
        "- `https://ww1ciphers.com/message/nara-rg242-t1022-r759-0618-unidentified`",
        "- `https://ww1ciphers.com/message/nara-rg242-t1022-r759-0691-unidentified`",
        "",
    ]
    return "\n".join(lines)


def build_json_payload(data: dict) -> dict:
    # Strip internal dicts used only for TSV rendering
    out = {k: v for k, v in data.items() if k not in ("key_entries", "errata_rows")}
    out["errata"] = [
        {
            "erratum_id": f"E{idx:02d}",
            "category": r[0],
            "location": r[1],
            "baseline_reading": r[2],
            "verified_reading": r[3],
            "occurrences": int(r[4]),
            "evidence_class": r[5],
            "notes": r[6],
        }
        for idx, r in enumerate(data["errata_rows"], start=1)
    ]
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Replay/generate Cat 12029 audit packet")
    ap.add_argument("--write", action="store_true", help="Regenerate output files")
    args = ap.parse_args()

    data = compute_all()
    outputs = {
        "cat12029_key.tsv": render_key_tsv(data),
        "cat12029_tokens.tsv": render_tokens_tsv(),
        "cat12029_errata.tsv": render_errata_tsv(),
        "cat12029_verified.json": json.dumps(build_json_payload(data), indent=2, ensure_ascii=False) + "\n",
        "REPORT_cat12029.md": render_report(data),
        "STAGED_ISSUE_CAT12029.md": render_staged_issue(data),
    }

    if args.write:
        for name, content in outputs.items():
            (HERE / name).write_text(content, encoding="utf-8")
            print(f"WROTE {name} ({len(content)} chars)")
        return 0

    mismatches = 0
    for name, expected in outputs.items():
        p = HERE / name
        if not p.is_file():
            print(f"MISSING {name}")
            mismatches += 1
            continue
        actual = p.read_text(encoding="utf-8")
        if actual != expected:
            print(f"DRIFT {name} (actual={len(actual)} vs expected={len(expected)})")
            mismatches += 1
        else:
            print(f"OK {name}")
    if mismatches:
        print(f"FAIL: {mismatches} mismatched file(s)")
        return 1
    print(f"PASS: Cat 12029 replay exact match (groups={data['counts']['total_groups']}, P_zero_8s={data['digit_8_forensics']['exact_binomial_p_zero_8s_all']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
