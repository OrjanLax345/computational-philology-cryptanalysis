#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #13078.

Target: Paris, Bibliotheque nationale de France (BnF), Francais 15994,
        ff. 72r-73r (f. 73v blank), ark:/12148/btv1b9007464s.
Letter: Jean de Montereul (Newcastle) to Cardinal Jules Mazarin,
        1/11 June 1646 (French, 308 cipher groups).
System: Two-figure numeric syllabic nomenclator with double-dot (¨) and
        overbar (¯) modifiers plus a small set of alphabetic/special signs.
Result: Decoded — 307/308 groups (99.7%) mapped after 8 logged bare-ink
        clerk slips/omitted diacritics (303/308 = 98.4% mapped directly on
        raw bare ink; 287/308 = 93.2% clean confirmed raw tokens; 1 crossed-
        zero token 0/ left honestly unassigned). 100 active key entries
        (0 zero-occurrence entries, 0 bijectivity conflicts).

Read-only: performs zero filesystem writes and uses Python standard library only.
Runs both in-place (asserting exact byte-parity with sibling files and inline
TSV blocks in ISSUE_DRAFT_cat13078.md) and standalone (e.g. from an empty temp dir).
"""

from __future__ import annotations

import collections
import csv
import hashlib
import io
import json
import pathlib
import re
import sys

D = "\u00a8"  # ¨
B = "\u00af"  # ¯

EXPECTED_KEY_SHA256 = '8b6f8d69a3266d0691ab8f972c3dad7aa95cc1df9f9666f3e6cd393ea7b9d054'
EXPECTED_TOKENS_SHA256 = '15e54fa6ef87dd6a41a525b73b1a3b65863e87718b7214603702aaa6ed726ec2'

KEY_SPECS: tuple[tuple[str, str, str, str, str], ...] = (
    ('0', 'a', 'letter_plain', 'homophone', 'probable'),
    ('1', 'm', 'letter_plain', 'm-q (1-5)', 'confirmed'),
    ('2', 'n', 'letter_plain', 'm-q (1-5)', 'confirmed'),
    ('3', 'o', 'letter_plain', 'm-q (1-5)', 'confirmed'),
    ('4', 'p', 'letter_plain', 'm-q (1-5)', 'confirmed'),
    ('6', 'y', 'letter_plain', 's-y desc (10-6)', 'confirmed'),
    ('8', 'u', 'letter_plain', 's-y desc (10-6)', 'confirmed'),
    ('9', 't', 'letter_plain', 's-y desc (10-6)', 'confirmed'),
    ('10', 's', 'letter_plain', 's-y desc (10-6)', 'confirmed'),
    ('11', 'a', 'letter_plain', 'a-l (11-20)', 'confirmed'),
    ('13', 'c', 'letter_plain', 'a-l (11-20)', 'confirmed'),
    ('14', 'd', 'letter_plain', 'a-l (11-20)', 'confirmed'),
    ('15', 'e', 'letter_plain', 'a-l (11-20)', 'confirmed'),
    ('16', 'f', 'letter_plain', 'a-l (11-20)', 'confirmed'),
    ('17', 'g', 'letter_plain', 'a-l (11-20)', 'confirmed'),
    ('19', 'i', 'letter_plain', 'a-l (11-20)', 'confirmed'),
    ('20', 'l', 'letter_plain', 'a-l (11-20)', 'confirmed'),
    ('22', 'r', 'letter_plain', 'r (22)', 'confirmed'),
    ('q', 'u', 'letter_alphabetic', 'homophone', 'confirmed'),
    ('d', 'f', 'special_alphabetic', 'doubler', 'probable'),
    ('uy', 'en', 'special_digraph', 'homophone', 'probable'),
    ('24', 'la Reyne', 'nomenclator_royalty', 'royalty (24-32)', 'probable'),
    ('30', 'le Roy', 'nomenclator_royalty', 'royalty (24-32)', 'confirmed'),
    ('32', 'le Prince', 'nomenclator_royalty', 'royalty (24-32)', 'probable'),
    ('53', 'auant', 'nomenclator_plain', 'A-block', 'probable'),
    ('55', 'au', 'nomenclator_plain', 'A-block', 'confirmed'),
    ('69', 'con', 'nomenclator_plain', 'C-block', 'confirmed'),
    ('71', 'Comte', 'nomenclator_plain', 'C-block', 'confirmed'),
    ('72', 'Chevalier', 'nomenclator_plain', 'C-block', 'probable'),
    ('76', 'dans', 'nomenclator_plain', 'D-block', 'confirmed'),
    ('77', 'deputez', 'nomenclator_plain', 'D-block', 'probable'),
    ('78', 'dit', 'nomenclator_plain', 'D-block', 'confirmed'),
    ('81', 'Eminence', 'nomenclator_plain', 'E-block', 'probable'),
    ('82', 'Ecosse', 'nomenclator_plain', 'E-block', 'confirmed'),
    ('83', 'Ecossois', 'nomenclator_plain', 'E-block', 'confirmed'),
    ('88', 'en', 'nomenclator_plain', 'E-block', 'confirmed'),
    ('89', 'et', 'nomenclator_plain', 'E-block', 'confirmed'),
    ('91', 'fait', 'nomenclator_plain', 'F-block', 'confirmed'),
    ('92', 'faire', 'nomenclator_plain', 'F-block', 'confirmed'),
    ('94', 'France', 'nomenclator_plain', 'F-block', 'confirmed'),
    ('4¯', 'icy', 'nomenclator_barred', 'I-block', 'probable'),
    ('5¯', 'il', 'nomenclator_barred', 'I-block', 'confirmed'),
    ('11¯', 'les', 'nomenclator_barred', 'L-block', 'confirmed'),
    ('16¯', 'luy', 'nomenclator_barred', 'L-block', 'confirmed'),
    ('31¯', 'on', 'nomenclator_barred', 'O-block', 'confirmed'),
    ('34¯', 'Parlement', 'nomenclator_barred', 'P-block', 'confirmed'),
    ('35¯', 'par', 'nomenclator_barred', 'P-block', 'confirmed'),
    ('36¯', 'peu', 'nomenclator_barred', 'P-block', 'confirmed'),
    ('39¯', 'pas', 'nomenclator_barred', 'P-block', 'confirmed'),
    ('40¯', 'pour', 'nomenclator_barred', 'P-block', 'confirmed'),
    ('48¯', 'quel', 'nomenclator_barred', 'Q-block', 'confirmed'),
    ('49¯', 'quil', 'nomenclator_barred', 'Q-block', 'confirmed'),
    ('57¯', 'sans', 'nomenclator_barred', 'S-block', 'confirmed'),
    ('70¯', 'son', 'nomenclator_barred', 'S-block', 'confirmed'),
    ('72¯', 'tout', 'nomenclator_barred', 'T-block', 'confirmed'),
    ('93¯', 'Vostre', 'nomenclator_barred', 'V-block', 'probable'),
    ('97¯', 'be', 'syllable_barred', 'b-row (96-99)', 'confirmed'),
    ('99¯', 'bo', 'syllable_barred', 'b-row (96-99)', 'confirmed'),
    ('11¨', 'ca', 'syllable_dotted', 'c-row (11-15)', 'confirmed'),
    ('12¨', 'ce', 'syllable_dotted', 'c-row (11-15)', 'confirmed'),
    ('13¨', 'ci', 'syllable_dotted', 'c-row (11-15)', 'confirmed'),
    ('14¨', 'co', 'syllable_dotted', 'c-row (11-15)', 'confirmed'),
    ('17¨', 'de', 'syllable_dotted', 'd-row (16-20)', 'confirmed'),
    ('18¨', 'di', 'syllable_dotted', 'd-row (16-20)', 'confirmed'),
    ('19¨', 'do', 'syllable_dotted', 'd-row (16-20)', 'confirmed'),
    ('20¨', 'du', 'syllable_dotted', 'd-row (16-20)', 'confirmed'),
    ('22¨', 'fe', 'syllable_dotted', 'f-row (21-25)', 'confirmed'),
    ('23¨', 'fi', 'syllable_dotted', 'f-row (21-25)', 'confirmed'),
    ('25¨', 'fu', 'syllable_dotted', 'f-row (21-25)', 'confirmed'),
    ('27¨', 'ge', 'syllable_dotted', 'g-row (26-30)', 'confirmed'),
    ('30¨', 'gu', 'syllable_dotted', 'g-row (26-30)', 'confirmed'),
    ('36¨', 'hu', 'syllable_dotted', 'h-row (32-36)', 'confirmed'),
    ('38¨', 'je', 'syllable_dotted', 'j-row (37-41)', 'confirmed'),
    ('40¨', 'jo', 'syllable_dotted', 'j-row (37-41)', 'confirmed'),
    ('42¨', 'la', 'syllable_dotted', 'l-row (42-46)', 'confirmed'),
    ('43¨', 'le', 'syllable_dotted', 'l-row (42-46)', 'confirmed'),
    ('44¨', 'li', 'syllable_dotted', 'l-row (42-46)', 'confirmed'),
    ('45¨', 'lo', 'syllable_dotted', 'l-row (42-46)', 'confirmed'),
    ('47¨', 'ma', 'syllable_dotted', 'm-row (47-51)', 'confirmed'),
    ('48¨', 'me', 'syllable_dotted', 'm-row (47-51)', 'confirmed'),
    ('49¨', 'mi', 'syllable_dotted', 'm-row (47-51)', 'confirmed'),
    ('50¨', 'mo', 'syllable_dotted', 'm-row (47-51)', 'confirmed'),
    ('53¨', 'ne', 'syllable_dotted', 'n-row (52-56)', 'confirmed'),
    ('54¨', 'ni', 'syllable_dotted', 'n-row (52-56)', 'confirmed'),
    ('57¨', 'pa', 'syllable_dotted', 'p-row (57-61)', 'confirmed'),
    ('58¨', 'pe', 'syllable_dotted', 'p-row (57-61)', 'confirmed'),
    ('63¨', 'que', 'syllable_dotted', 'qu-row (62-66)', 'confirmed'),
    ('64¨', 'qui', 'syllable_dotted', 'qu-row (62-66)', 'confirmed'),
    ('65¨', 'quo', 'syllable_dotted', 'qu-row (62-66)', 'confirmed'),
    ('67¨', 'ra', 'syllable_dotted', 'r-row (67-71)', 'confirmed'),
    ('68¨', 're', 'syllable_dotted', 'r-row (67-71)', 'confirmed'),
    ('69¨', 'ri', 'syllable_dotted', 'r-row (67-71)', 'confirmed'),
    ('70¨', 'ro', 'syllable_dotted', 'r-row (67-71)', 'confirmed'),
    ('72¨', 'sa', 'syllable_dotted', 's-row (72-76)', 'confirmed'),
    ('73¨', 'se', 'syllable_dotted', 's-row (72-76)', 'confirmed'),
    ('74¨', 'si', 'syllable_dotted', 's-row (72-76)', 'confirmed'),
    ('90¨', 'te', 'syllable_dotted', 't-row (89-93)', 'confirmed'),
    ('91¨', 'ti', 'syllable_dotted', 't-row (89-93)', 'confirmed'),
    ('95¨', 've', 'syllable_dotted', 'v-row (94-98)', 'confirmed'),
    ('96¨', 'vi', 'syllable_dotted', 'v-row (94-98)', 'confirmed'),
)

LINES: tuple[tuple[str, int, tuple[tuple[str, object], ...]], ...] = (
    ('72r', 1, (('C', "La haste du partement de M.r de Bellieure m'oblige"),)),
    ('72r', 2, (('C', 'Encore a presser le mien pour luy donner auis'),)),
    ('72r', 3, (('C', 'que '), ('X', ('30', '89', '11¯', '83')), ('C', ' qui sont presque '), ('X', ('17¨', '69', '9', '67¨', '19', '68¨')), ('C', ' sentiment'),)),
    ('72r', 4, (('C', "en touttes choses s'accordent maintenant dans la"),)),
    ('72r', 5, (('C', 'pencee quils ont '), ('X', ('64¨', '20', '19¨', '19', '9', '95¨', '54¨', '22', '0')), ('C', ' Newcastell'),)),
    ('72r', 6, (('C', 'presente '), ('X', ('48¨', '2', '9')), ('C', ' et quil ne peut rien faire auprés'),)),
    ('72r', 7, (('X', ('20¨', '34¯', '0/', '53', '63¨')), ('C', ' les affaires '), ('X', ('17¨', '17¨', '11¨', '53¨')), ('C', ' soient reglees.'),)),
    ('72v', 1, (('C', 'Cependant comme on ne me conseille point'),)),
    ('72v', 2, (('C', 'dutout '), ('X', ('17¨', '57¨', '10', '73¨', '22', '35¯', '45¨', '2', '14', '68¨', '10')), ('C', ' particulieremt'),)),
    ('72v', 3, (('C', 'depuis que '), ('X', ('43¨', '34¯')), ('C', ' a vn nouueau sujet de me'),)),
    ('72v', 4, (('C', 'vouloir '), ('X', ('47¨', '20')), ('C', ' pour auoir fait '), ('X', ('72¨', '8', '95¨', '22', '43¨', '57¨', '8')),)),
    ('72v', 5, (('X', ('q', '68¨', '36¨', '14', '70¯')), ('C', ' qui '), ('X', ('11', '30¨', '19', '17¨', '30', '76')), ('C', ' son voyage'),)),
    ('72v', 6, (('C', 'et que Je ne scay pas si ie pourray faire grande'),)),
    ('72v', 7, (('C', 'diligence par mer.'),)),
    ('72v', 8, (('C', "J'ecri ce billet en partant pour supplier V. Em.ce"),)),
    ('72v', 9, (('C', 'de vouloir faire en sorte que '), ('X', ('43¨', '78', '74¨', '15', '8', '22', '17¨', '97¯')),)),
    ('72v', 10, (('X', ('20', '44¨', '15', '8', '68¨', '53¨', '35¯', '90¨', '39¯')), ('C', ' auant que Jaye lhonneur'),)),
    ('72v', 11, (('C', "de me rendre prés delle, ou s'il est "), ('X', ('35¯', '91¨', '49¯', '39¯', '73¨')),)),
    ('72v', 12, (('C', 'seulement '), ('X', ('11', '45¨', '2', '14', '68¨', '10', '57¯', '10', '6')), ('C', ' arrester . au'),)),
    ('72v', 13, (('C', 'reste quelque '), ('X', ('36¯', '17¨')), ('C', ' satisfaction que '), ('X', ('30',)), ('C', ' recoiue'),)),
    ('72v', 14, (('X', ('4¯',)), ('C', ' presentement, et quelque '), ('X', ('36¯',)), ('C', ' quil en espere'),)),
    ('72v', 15, (('C', 'Encore a laduenir, Il ne laisse pas de temoigner'),)),
    ('72v', 16, (('C', 'dans touttes les Rencontres quil a dextremes'),)),
    ('72v', 17, (('C', 'obligations '), ('X', ('11', '[3]93¯', '81')), ('C', ' Il écrit '), ('X', ('11', '24', '72¨', '22¨', '1', '48¨', '17¨')),)),
    ('72v', 18, (('X', ('92', '39¯', '73', '22', '88', '94', '32', '70¯', '23¨', '20', '10')), ('C', ' le plus promptement'),)),
    ('72v', 19, (('C', 'quil se pourra et cela ce semble auec beaucoup de'),)),
    ('72v', 20, (('C', 'sujet.'),)),
    ('72v', 21, (('C', "Je parts auec lagreement des Seigneurs d'Ecosse"),)),
    ('72v', 22, (('C', 'qui sont en cette ville qui eussent desiré seulemt'),)),
    ('72v', 23, (('C', 'que Jeusse '), ('X', ('11', '9', '90¨', '2', '20¨', '48¯', '63¨', '10', '40¨', 'q', '22', '10')), ('C', ' Mais'),)),
    ('72v', 24, (('C', 'outre ceque Je viens de mander a V. Em.ce '), ('X', ('30',)), ('C', ' ne'),)),
    ('72v', 25, (('X', ('48¨',)), ('C', " l'a point encore voulu permettre "), ('X', ('43¨', '71', '17¨', '45¨')),)),
    ('72v', 26, (('X', ('18¨', '11', '2', '12¨', '16¯')), ('C', ' duquel Jauois eu plus de sujet '), ('X', ('17¨', '48¨', '4')),)),
    ('72v', 27, (('X', ('42¨', '19', '2', '14', '68¨')), ('C', ' et '), ('X', ('11',)), ('C', ' qui Jauois '), ('X', ('15', '96¨', '90¨', '17¨', '35¯', '43¨', '22')),)),
    ('72v', 28, (('C', 'depuis que Je suis Icy me vint trouuer chéz'),)),
    ('72v', 29, (('C', 'moy '), ('X', ('95¨', '2', '14', '68¨', '18')), ('C', ' dernier pour me dire que'),)),
    ('72v', 30, (('C', 'non seulement '), ('X', ('31¯', '11', '13', '13¨', '22', '17¨', '70¨', '19', '9', '11¯', '27¨', '2')),)),
    ('73r', 1, (('X', ('10', '17¨', '50¨', '2', '9', '70¨', '73¨', '40¯')), ('C', ' les recreües du Regiment'),)),
    ('73r', 2, (('C', "des gardes Ecossoises aincy que Je l'auois demandé,"),)),
    ('73r', 3, (('C', 'Mais '), ('X', ('65¨', '2', '19¨', '2', '57¨', '70¨', '19', '9', '8', '53¨')), ('C', ' permission '), ('X', ('17¨', '43¨', '95¨')),)),
    ('73r', 4, (('X', ('22', '17¨', '10', '27¨', 'uy', '10', '35¯', '72¯', '15', '20', '82')), ('C', ' et que luy mesme'),)),
    ('73r', 5, (('C', 'comme '), ('X', ('4', '68¨', '74¨', '17¨', '2', '9', '20¨', '14¨', '1', '49¨', '90¨', '3', '16', 'd', '70¨', '19', '9')),)),
    ('73r', 6, (('C', "d'en faire la proposition. ce nest pas touttefois "), ('X', ('12¨',)),)),
    ('73r', 7, (('X', ('14¨', '1', '49¨', '9', '90¨', '13¨')), ('C', ' qui en doit '), ('X', ('11', '13', '14¨', '22', '17¨', '22', '42¨', '58¨', '22')),)),
    ('73r', 8, (('X', ('49¨', '10', '74¨', '31¯')), ('C', ' mais '), ('X', ('5¯', 'uy', '15', '13', '69¨', '70¨', '2', '9', '11')), ('C', ' celuy qui est'),)),
    ('73r', 9, (('X', ('11', '15', '17¨', '19', '1', '99¯', '9', '22', '17', '43¨', '72', '50¨', '67¨', '6', '11')), ('C', ' Sans doutte'),)),
    ('73r', 10, (('C', "beaucoup contribué a cela. M. le Comte d'Angus"),)),
    ('73r', 11, (('C', "m'a enuoyé Icy vn officier de son Regiment pour"),)),
    ('73r', 12, (('C', "m'asseurer quil trouueroit moyen d'enuoyer des"),)),
    ('73r', 13, (('C', 'recreües aux siens '), ('X', ('38¨', '42¨', '6', '91', '11', '22', '68¨', '10', '90¨', '22')), ('C', ' afin'),)),
    ('73r', 14, (('C', 'quaussitost que '), ('X', ('11¯', '77', '18¨', '13¨', '55', '70¨', '2', '9', '15', '13', '69¨', '9', '88')),)),
    ('73r', 15, (('C', 'faueur '), ('X', ('20', '78', '72', '50¨', '67¨', '6', '5¯')), ('C', ' demande la mesme'),)),
    ('73r', 16, (('C', 'chose, '), ('X', ('12¨',)), ('C', ' qui luy pourra difficilement '), ('X', ('15', '10', '9', '68')),)),
    ('73r', 17, (('X', ('68¨', '25¨', '73¨')), ('C', ' Je demande a V. Em.ce la permission de'),)),
    ('73r', 18, (('C', 'me dire auec toutte sorte de Respect'),)),
)

SLIPS: dict[tuple[str, int, int], tuple[str, str, str]] = {
    ('72v', 17, 2): ('[3]93¯', '93¯', 'false_start_blot'),
    ('72v', 18, 3): ('73', '73¨', 'omitted_diaeresis'),
    ('72v', 29, 5): ('18', '18¨', 'omitted_diaeresis'),
    ('72v', 30, 4): ('13¨', '14¨', 'digit_slip'),
    ('73r', 3, 5): ('57¨', '53¨', 'digit_slip'),
    ('73r', 9, 7): ('9', 'q', 'perseveration_slip'),
    ('73r', 15, 1): ('20', '20¨', 'omitted_diaeresis'),
    ('73r', 16, 5): ('68', '68¨', 'omitted_diaeresis'),
}

WORDS: tuple[tuple[int, int, str, str], ...] = (
    (1, 1, 'le Roy', 'exact_confirmed'),
    (2, 2, 'et', 'exact_confirmed'),
    (3, 3, 'les', 'exact_confirmed'),
    (4, 4, 'Ecossois', 'exact_confirmed'),
    (5, 5, 'de', 'exact_confirmed'),
    (6, 10, 'contraire', 'exact_confirmed'),
    (11, 12, 'quil', 'exact_confirmed'),
    (13, 15, 'doit', 'exact_confirmed'),
    (16, 18, 'venir', 'exact_confirmed'),
    (19, 19, 'a', 'exact_probable'),
    (20, 22, '-ment (presentement)', 'mixed_clear'),
    (23, 23, 'du', 'exact_confirmed'),
    (24, 24, 'Parlement', 'exact_confirmed'),
    (25, 25, '[0/?]', 'unassigned'),
    (26, 26, 'auant', 'exact_probable'),
    (27, 27, 'que', 'exact_confirmed'),
    (28, 28, 'de', 'exact_confirmed'),
    (29, 30, 'deca', 'exact_confirmed'),
    (31, 31, 'ne', 'exact_confirmed'),
    (32, 32, 'de', 'exact_confirmed'),
    (33, 36, 'passer', 'exact_confirmed'),
    (37, 37, 'par', 'exact_confirmed'),
    (38, 42, 'londres', 'exact_confirmed'),
    (43, 43, 'le', 'exact_confirmed'),
    (44, 44, 'Parlement', 'exact_confirmed'),
    (45, 46, 'mal', 'exact_confirmed'),
    (47, 50, 'sauver', 'exact_confirmed'),
    (51, 51, 'le', 'exact_confirmed'),
    (52, 55, 'pauure', 'exact_confirmed'),
    (56, 58, 'hudson', 'exact_confirmed'),
    (59, 59, 'a', 'exact_confirmed'),
    (60, 62, 'guide', 'exact_confirmed'),
    (63, 63, 'le Roy', 'exact_confirmed'),
    (64, 64, 'dans', 'exact_confirmed'),
    (65, 65, 'le', 'exact_confirmed'),
    (66, 66, 'dit', 'exact_confirmed'),
    (67, 70, 'sieur', 'exact_confirmed'),
    (71, 71, 'de', 'exact_confirmed'),
    (72, 77, 'bellieure', 'exact_confirmed'),
    (78, 78, 'ne', 'exact_confirmed'),
    (79, 80, 'parte', 'exact_confirmed'),
    (81, 81, 'pas', 'exact_confirmed'),
    (82, 83, 'parti', 'exact_confirmed'),
    (84, 84, 'quil', 'exact_confirmed'),
    (85, 86, 'passe', 'exact_confirmed'),
    (87, 87, 'a', 'exact_confirmed'),
    (88, 92, 'londres', 'exact_confirmed'),
    (93, 93, 'sans', 'exact_confirmed'),
    (94, 95, 'sy', 'exact_confirmed'),
    (96, 96, 'peu', 'exact_confirmed'),
    (97, 97, 'de', 'exact_confirmed'),
    (98, 98, 'le Roy', 'exact_confirmed'),
    (99, 99, 'icy', 'exact_probable'),
    (100, 100, 'peu', 'exact_confirmed'),
    (101, 101, 'a', 'exact_confirmed'),
    (102, 102, 'Vostre', 'slip_repaired'),
    (103, 103, 'Eminence', 'exact_probable'),
    (104, 104, 'a', 'exact_confirmed'),
    (105, 105, 'la Reyne', 'exact_probable'),
    (106, 106, 'sa', 'exact_confirmed'),
    (107, 109, 'femme', 'exact_confirmed'),
    (110, 110, 'de', 'exact_confirmed'),
    (111, 111, 'faire', 'exact_confirmed'),
    (112, 114, 'passer', 'slip_repaired'),
    (115, 115, 'en', 'exact_confirmed'),
    (116, 116, 'France', 'exact_confirmed'),
    (117, 117, 'le Prince', 'exact_probable'),
    (118, 118, 'son', 'exact_confirmed'),
    (119, 121, 'fils', 'exact_confirmed'),
    (122, 126, 'attendu', 'exact_confirmed'),
    (127, 129, 'quelques', 'exact_confirmed'),
    (130, 133, 'jours', 'exact_confirmed'),
    (134, 134, 'le Roy', 'exact_confirmed'),
    (135, 135, 'me', 'exact_confirmed'),
    (136, 136, 'le', 'exact_confirmed'),
    (137, 137, 'Comte', 'exact_confirmed'),
    (138, 138, 'de', 'exact_confirmed'),
    (139, 142, 'lodian', 'exact_confirmed'),
    (143, 144, 'celuy', 'exact_confirmed'),
    (145, 145, 'de', 'exact_confirmed'),
    (146, 146, 'me', 'exact_confirmed'),
    (147, 152, 'plaindre', 'exact_confirmed'),
    (153, 153, 'a', 'exact_confirmed'),
    (154, 156, 'evite', 'exact_confirmed'),
    (157, 157, 'de', 'exact_confirmed'),
    (158, 160, 'parler', 'exact_confirmed'),
    (161, 165, 'vendredi', 'slip_repaired'),
    (166, 166, 'on', 'exact_confirmed'),
    (167, 174, 'accorderoit', 'slip_repaired'),
    (175, 175, 'les', 'exact_confirmed'),
    (176, 178, 'gens', 'exact_confirmed'),
    (179, 179, 'de', 'exact_confirmed'),
    (180, 184, 'montrose', 'exact_confirmed'),
    (185, 185, 'pour', 'exact_confirmed'),
    (186, 187, 'quon', 'exact_confirmed'),
    (188, 193, 'donneroit', 'slip_repaired'),
    (194, 195, 'une', 'exact_confirmed'),
    (196, 196, 'de', 'exact_confirmed'),
    (197, 199, 'lever', 'exact_confirmed'),
    (200, 201, 'des', 'exact_confirmed'),
    (202, 204, 'geens (gens)', 'orthographic_overlap'),
    (205, 205, 'par', 'exact_confirmed'),
    (206, 207, 'toute', 'exact_confirmed'),
    (208, 209, 'lEcosse', 'exact_confirmed'),
    (210, 215, 'president', 'exact_confirmed'),
    (216, 216, 'du', 'exact_confirmed'),
    (217, 220, 'commite', 'exact_confirmed'),
    (221, 226, 'offroit', 'exact_probable'),
    (227, 227, 'ce', 'exact_confirmed'),
    (228, 232, 'committe', 'exact_confirmed'),
    (233, 233, 'ci', 'exact_confirmed'),
    (234, 239, 'accorder', 'exact_confirmed'),
    (240, 240, 'la', 'exact_confirmed'),
    (241, 246, 'permission', 'exact_confirmed'),
    (247, 247, 'il (il[s])', 'orthographic_overlap'),
    (248, 248, 'en', 'exact_probable'),
    (249, 254, 'ecriront', 'exact_confirmed'),
    (255, 255, 'a', 'exact_confirmed'),
    (256, 256, 'a', 'exact_confirmed'),
    (257, 264, 'Edimbourg', 'slip_repaired'),
    (265, 265, 'le', 'exact_confirmed'),
    (266, 266, 'Chevalier', 'exact_probable'),
    (267, 269, 'moray', 'exact_confirmed'),
    (270, 270, 'a', 'exact_confirmed'),
    (271, 271, 'je', 'exact_confirmed'),
    (272, 273, 'lay', 'exact_confirmed'),
    (274, 274, 'fait', 'exact_confirmed'),
    (275, 280, 'arrester', 'exact_confirmed'),
    (281, 281, 'les', 'exact_confirmed'),
    (282, 282, 'deputez', 'exact_probable'),
    (283, 284, 'dici', 'exact_confirmed'),
    (285, 288, 'auront', 'exact_confirmed'),
    (289, 292, 'ecrit', 'exact_confirmed'),
    (293, 293, 'en', 'exact_confirmed'),
    (294, 294, 'du', 'slip_repaired'),
    (295, 295, 'dit', 'exact_confirmed'),
    (296, 296, 'Chevalier', 'exact_probable'),
    (297, 299, 'moray', 'exact_confirmed'),
    (300, 300, 'il', 'exact_confirmed'),
    (301, 301, 'ce', 'exact_confirmed'),
    (302, 305, 'estre', 'slip_repaired'),
    (306, 308, 'refuse', 'exact_confirmed'),
)

ROW_BASES: dict[str, int] = {
    "c": 11, "d": 16, "f": 21, "g": 26, "h": 32, "j": 37,
    "l": 42, "m": 47, "n": 52, "p": 57, "qu": 62, "r": 67,
    "s": 72, "t": 89, "v": 94,
}
VOWEL_OFFSETS: dict[str, int] = {"a": 0, "e": 1, "i": 2, "o": 3, "u": 4}


def verify_internal() -> dict[str, object]:
    """Run all standalone cryptanalytic, structural, and attestation checks."""
    key_map: dict[str, tuple[str, str, str, str]] = {}
    for sym, val, series, block, conf in KEY_SPECS:
        assert sym not in key_map, f"Duplicate/conflicting symbol in key: {sym}"
        key_map[sym] = (val, series, block, conf)
    assert len(key_map) == 100, f"Expected 100 active key entries, got {len(key_map)}"

    # Verify strict +5 alphabetical CV syllabic grid for all dotted syllables
    grid_count = 0
    for sym, (val, series, _block, _conf) in key_map.items():
        if series == "syllable_dotted":
            assert sym.endswith(D), f"Dotted syllable missing diaeresis: {sym}"
            num = int(sym[:-1])
            cons = "qu" if val.startswith("qu") else val[0]
            vow = val[2:] if val.startswith("qu") else val[1:]
            expected = ROW_BASES[cons] + VOWEL_OFFSETS[vow]
            assert num == expected, f"Syllabic grid mismatch: {sym}={val} (expected {expected})"
            grid_count += 1
    assert grid_count == 42, f"Expected 42 dotted syllables, got {grid_count}"

    # Verify bare-ink token stream and slip repairs
    tokens: list[dict[str, object]] = []
    raw_counts: collections.Counter[str] = collections.Counter()
    rep_counts: collections.Counter[str] = collections.Counter()
    folio_counts: collections.Counter[str] = collections.Counter()

    gidx = 0
    for fol, ln, segs in LINES:
        lpos = 0
        for kind, val in segs:
            if kind == "X":
                assert isinstance(val, tuple)
                for tok in val:
                    gidx += 1
                    lpos += 1
                    folio_counts[fol] += 1
                    raw_counts[tok] += 1
                    slip = SLIPS.get((fol, ln, lpos))
                    if slip is not None:
                        exp_raw, rep_sym, slip_type = slip
                        assert exp_raw == tok, f"Slip mismatch at {(fol, ln, lpos)}"
                    else:
                        rep_sym, slip_type = tok, ""
                    rep_counts[rep_sym] += 1
                    raw_val = key_map[tok][0] if tok in key_map else "[?]"
                    rep_val = key_map[rep_sym][0] if rep_sym in key_map else "[?]"
                    conf = key_map[rep_sym][3] if rep_sym in key_map else "unassigned"
                    tokens.append({
                        "token_id": gidx,
                        "folio": fol,
                        "line": ln,
                        "line_pos": lpos,
                        "raw_ink": tok,
                        "raw_decode": raw_val,
                        "repaired_symbol": rep_sym,
                        "editorial_decode": rep_val,
                        "confidence": conf,
                        "slip_type": slip_type,
                    })

    assert len(tokens) == 308, f"Expected 308 tokens, got {len(tokens)}"
    assert dict(folio_counts) == {"72r": 31, "72v": 146, "73r": 131}
    assert len(SLIPS) == 8

    # Zero 0-occurrence key entries check
    for sym in key_map:
        assert rep_counts[sym] >= 1, f"Zero-occurrence key entry: {sym}"

    # Attestation splits
    rep_ge2 = sum(1 for sym in key_map if rep_counts[sym] >= 2)
    rep_s1 = sum(1 for sym in key_map if rep_counts[sym] == 1)
    assert rep_ge2 == 54 and rep_s1 == 46
    raw_active = sum(1 for sym in key_map if raw_counts[sym] >= 1)
    raw_ge2 = sum(1 for sym in key_map if raw_counts[sym] >= 2)
    raw_s1 = sum(1 for sym in key_map if raw_counts[sym] == 1)
    assert raw_active == 99 and raw_ge2 == 54 and raw_s1 == 45

    # Coverage counts
    raw_mapped = sum(1 for t in tokens if t["raw_ink"] in key_map)
    raw_clean_confirmed = sum(
        1 for t in tokens
        if t["slip_type"] == "" and t["raw_ink"] in key_map and key_map[str(t["raw_ink"])][3] == "confirmed"
    )
    rep_mapped = sum(1 for t in tokens if t["repaired_symbol"] in key_map)
    rep_confirmed = sum(1 for t in tokens if t["confidence"] == "confirmed")
    rep_probable = sum(1 for t in tokens if t["confidence"] == "probable")
    rep_unassigned = sum(1 for t in tokens if t["confidence"] == "unassigned")
    assert raw_clean_confirmed == 287
    assert raw_mapped == 303
    assert rep_mapped == 307
    assert rep_confirmed == 294 and rep_probable == 13 and rep_unassigned == 1

    # Verify exact unmodified received whole cipher words
    assert WORDS[0][0] == 1 and WORDS[-1][1] == 308
    for i in range(len(WORDS) - 1):
        assert WORDS[i][1] + 1 == WORDS[i + 1][0]
    w_counts: collections.Counter[str] = collections.Counter()
    for s, e, label, cat in WORDS:
        w_counts[cat] += 1
        sl = tokens[s - 1 : e]
        if cat == "exact_confirmed":
            assert all(t["slip_type"] == "" and t["confidence"] == "confirmed" for t in sl)
            assert "".join(str(t["raw_decode"]) for t in sl).lower() == label.lower()
        elif cat == "exact_probable":
            assert all(t["slip_type"] == "" and t["confidence"] in ("confirmed", "probable") for t in sl)
            assert "".join(str(t["raw_decode"]) for t in sl).lower() == label.lower()
        elif cat == "slip_repaired":
            assert any(t["slip_type"] != "" for t in sl)

    assert w_counts["exact_confirmed"] == 119
    assert w_counts["exact_confirmed"] + w_counts["exact_probable"] == 130
    assert len(WORDS) - w_counts["mixed_clear"] - w_counts["unassigned"] == 140

    return {
        "tokens": tokens,
        "raw_counts": raw_counts,
        "rep_counts": rep_counts,
        "grid_count": grid_count,
    }


def verify_sibling_files(here: pathlib.Path, state: dict[str, object]) -> bool:
    """When run in-place, assert byte-parity across TSVs, JSON, and inline ISSUE_DRAFT blocks."""
    key_p = here / "key.tsv"
    tok_p = here / "tokens.tsv"
    json_p = here / "cat13078_verified.json"
    issue_p = here / "ISSUE_DRAFT_cat13078.md"
    report_p = here / "REPORT_cat13078.md"
    lic_p = here / "LICENSE"

    if not any(p.exists() for p in (key_p, tok_p, json_p, issue_p)):
        return False

    for p in (key_p, tok_p, json_p, issue_p, report_p, lic_p):
        assert p.exists(), f"Missing sibling packet file: {p.name}"
        raw_bytes = p.read_bytes()
        assert b"\r" not in raw_bytes, f"CR found in {p.name} (must be pure LF)"
        text = raw_bytes.decode("utf-8")
        for idx, ch in enumerate(text):
            code = ord(ch)
            if code < 32 and ch not in ("\n", "\t"):
                raise AssertionError(f"ASCII control char 0x{code:02x} in {p.name} at offset {idx}")

    # Exact SHA-256 parity on key.tsv and tokens.tsv
    key_bytes = key_p.read_bytes()
    tok_bytes = tok_p.read_bytes()
    assert hashlib.sha256(key_bytes).hexdigest() == EXPECTED_KEY_SHA256, "key.tsv hash mismatch"
    assert hashlib.sha256(tok_bytes).hexdigest() == EXPECTED_TOKENS_SHA256, "tokens.tsv hash mismatch"

    # Cross-check parsed key.tsv and tokens.tsv rows against embedded state
    key_rows = list(csv.DictReader(io.StringIO(key_bytes.decode("utf-8")), delimiter="\t"))
    tok_rows = list(csv.DictReader(io.StringIO(tok_bytes.decode("utf-8")), delimiter="\t"))
    assert len(key_rows) == 100
    assert len(tok_rows) == 308
    raw_counts = state["raw_counts"]
    rep_counts = state["rep_counts"]
    assert isinstance(raw_counts, collections.Counter)
    assert isinstance(rep_counts, collections.Counter)
    for r in key_rows:
        assert int(r["raw_count"]) == raw_counts[r["symbol"]]
        assert int(r["repaired_count"]) == rep_counts[r["symbol"]]
        assert int(r["repaired_count"]) >= 1

    # Assert exact BYTE-IDENTICAL inline ```tsv blocks inside ISSUE_DRAFT_cat13078.md
    issue_text = issue_p.read_text(encoding="utf-8")
    tsv_blocks = re.findall(r"```tsv\n(.*?)\n```", issue_text, flags=re.DOTALL)
    assert len(tsv_blocks) == 2, f"Expected 2 inline tsv blocks in ISSUE_DRAFT, got {len(tsv_blocks)}"
    assert (tsv_blocks[0] + "\n").encode("utf-8") == key_bytes, "Inline key.tsv is not byte-identical!"
    assert (tsv_blocks[1] + "\n").encode("utf-8") == tok_bytes, "Inline tokens.tsv is not byte-identical!"

    # Cross-check JSON metrics
    meta = json.loads(json_p.read_text(encoding="utf-8"))
    assert meta["catalogue_id"] == 13078
    assert meta["metrics"]["total_cipher_groups"] == 308
    assert meta["metrics"]["active_key_entries_total"] == 100
    assert meta["metrics"]["zero_occurrence_key_entries"] == 0
    assert meta["metrics"]["bijectivity_conflicts"] == 0
    assert meta["metrics"]["token_coverage"]["raw_clean_confirmed_only"] == 287
    assert meta["metrics"]["token_coverage"]["raw_bare_ink_mapped"] == 303
    assert meta["metrics"]["token_coverage"]["editorial_repaired_mapped"] == 307
    assert meta["metrics"]["exact_unmodified_received_whole_words"]["confirmed_only_whole_words"] == 119
    assert meta["metrics"]["exact_unmodified_received_whole_words"]["all_keyed_whole_words"] == 130

    # Verify LICENSE attribution
    lic_text = lic_p.read_text(encoding="utf-8")
    assert "Vincent Johansson, assisted by Google Gemini (via Google Antigravity)" in lic_text
    return True


def main() -> int:
    state = verify_internal()
    here = pathlib.Path(__file__).resolve().parent
    in_place = verify_sibling_files(here, state)
    mode = "in-place (with byte-parity checks)" if in_place else "standalone"
    print(
        f"PASS [{mode}]: Cat #13078 verified — 308 groups (72r=31, 72v=146, 73r=131), "
        f"100 active key entries (54 >=2x + 46 singletons, 0 unused, 0 conflicts), "
        f"42/42 dotted CV grid exact, 287/308 (93.2%) raw clean confirmed, "
        f"303/308 (98.4%) raw mapped, 307/308 (99.7%) slip-repaired mapped, "
        f"119 confirmed-only / 130 all-keyed exact unmodified received whole words."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
