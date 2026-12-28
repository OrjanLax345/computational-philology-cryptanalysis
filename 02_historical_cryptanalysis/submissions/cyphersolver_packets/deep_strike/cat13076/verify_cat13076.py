#!/usr/bin/env python3
"""Standalone, read-only verifier for Catalogue #13076 (BnF Francais 15955, ff. 171-172 & 174v).

Verifies embedded canonical bare-ink cipher runs, key table, attestation split,
polyphone splits, Dutch-French cross-passage sign overlap, and unmodified
whole-word counts when executed standalone (e.g. copied alone into an empty
temporary directory), and performs full packet cross-checks including exact
byte-for-byte inline TSV parity when sibling packet files are present.

Uses Python standard library only and performs strictly read-only operations.
MIT License: Copyright (c) 2026 Vincent Johansson, assisted by Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import os
import re
import sys
from collections import Counter

CANONICAL_CATALOGUE_ID = 13076
CANONICAL_ACTIVE_ENTRIES = 47
CANONICAL_GE2_ENTRIES = 43
CANONICAL_SINGLETON_ENTRIES = 4
CANONICAL_TOTAL_RUNS = 198
CANONICAL_TOTAL_TOKENS = 1042
CANONICAL_DUTCH_TOKENS = 702
CANONICAL_FRENCH_TOKENS = 340
CANONICAL_EXACT_WORDS_TOTAL = 170
CANONICAL_EXACT_WORDS_DUTCH = 104
CANONICAL_EXACT_WORDS_FRENCH = 66
CANONICAL_CROSS_SHARED_ALL = 41
CANONICAL_CROSS_SHARED_LETTERS = 41
CANONICAL_LETTER_DIGRAPH_TOTAL = 44

CANONICAL_SCANS = [
    ('f319', 'f. 171r', '1ee12b8bf2a29f4d49d380ba8496b3f8868b15e4b51b0c936de3125e0dfacca6'),
    ('f320', 'f. 171v', 'ae9718f874aaa95da09023b4a6993b655d3616591d69f8e7205d1cfe6954bff5'),
    ('f321', 'f. 172r', 'c0a4856d71343c8ec6afba9037c20057a6276e69a037377dda4542355df8f343'),
    ('f324', 'f. 174v', '0c34e67fbddf7c8aef524016180d2763ff509ab21effa9b4ff81000bb3c8a819')
]

CANONICAL_KEY = [
    ('3', 'a', 'letter'),
    ('6', 'a', 'letter'),
    ('f', 'a', 'letter'),
    ('4', 'b', 'letter'),
    ('d', 'b', 'letter'),
    ('2', 'c', 'letter'),
    ('8', 'd', 'letter'),
    ('h', 'd', 'letter'),
    ('9', 'e/c', 'letter_polyphone'),
    ('12', 'e', 'letter'),
    ('m', 'e', 'letter'),
    ('13', 'f', 'letter'),
    ('l', 'f', 'letter'),
    ('ll', 'ff', 'digraph'),
    ('15', 'g', 'letter'),
    ('q', 'g', 'letter'),
    ('16', 'h', 'letter'),
    ('t', 'h', 'letter'),
    ('18', 'i', 'letter'),
    ('n', 'i', 'letter'),
    ('o', 'l', 'letter'),
    ('x', 'l', 'letter'),
    ('17', 'm', 'letter'),
    ('19', 'm', 'letter'),
    ('20', 'n', 'letter'),
    ('23', 'n', 'letter'),
    ('5', 'o', 'letter'),
    ('ſ', 'o', 'letter'),
    ('ff', 'o', 'letter'),
    ('tt', 'p', 'letter'),
    ('ſſ', 'p', 'letter'),
    ('c', 'q', 'letter'),
    ('29', 'r', 'letter'),
    ('30', 'r', 'letter'),
    ('14', 's', 'letter'),
    ('36', 's', 'letter'),
    ('38', 't', 'letter'),
    ('p', 't/i', 'letter_polyphone'),
    ('22', 'u/v', 'letter'),
    ('39', 'u/v', 'letter'),
    ('40', 'x', 'letter'),
    ('42', 'y', 'letter'),
    ('a', 'y', 'letter'),
    ('51', 'z', 'letter'),
    ('H', '[H: Hugues de Croeser]', 'nomenclator'),
    ('G', '[G: open]', 'nomenclator'),
    ('Q', '[Q: open]', 'nomenclator')
]

CANONICAL_RUNS = [
    (1, '171r', 3, 'dutch_letter', 'q.m.14.2.16.29.m.22.9.20', 'geschreven', 'exact_unmodified', ['e']),
    (2, '171r', 3, 'dutch_letter', 'n.20.p', 'int', 'exact_unmodified', ['t']),
    (3, '171r', 4, 'dutch_letter', '2.a.l.13.12.30', 'cyffer', 'exact_unmodified', []),
    (4, '171r', 4, 'dutch_letter', '8.9.tt.30.m.14.12.23', 'de presen-', 'hyphenated_start', ['e']),
    (5, '171r', 5, 'dutch_letter', 'p.6.38.n.9.23', '-tatien', 'hyphenated_end', ['t', 'e']),
    (6, '171r', 5, 'dutch_letter', '8.p.9', 'die', 'exact_unmodified', ['i', 'e']),
    (7, '171r', 5, 'dutch_letter', '8.9.23', 'den', 'exact_unmodified', ['e']),
    (8, '171r', 5, 'dutch_letter', 'H', '[H]', 'nomenclator_capital', []),
    (9, '171r', 5, 'dutch_letter', '22.39.5.29.8.m.20', 'worden', 'exact_unmodified', []),
    (10, '171r', 5, 'dutch_letter', 'q.m.8.3.9.20', 'gedaen', 'exact_unmodified', ['e']),
    (11, '171r', 6, 'dutch_letter', '15.m.p.22.39.a.l.13.m.x.38', 'getwyffelt', 'exact_unmodified', ['t']),
    (12, '171r', 6, 'dutch_letter', '16.42', 'hy', 'exact_unmodified', []),
    (13, '171r', 7, 'dutch_letter', '14.5.22.8.12', 'soude', 'exact_unmodified', []),
    (14, '171r', 7, 'dutch_letter', '14.m.9.30', 'seer', 'exact_unmodified', ['e']),
    (15, '171r', 7, 'dutch_letter', 'q.m.p.12.17.p.9.12.29.38', 'getemteert', 'exact_unmodified', ['t', 't', 'e']),
    (16, '171r', 7, 'dutch_letter', '12.20.h.9', 'ende', 'exact_unmodified', ['e']),
    (17, '171r', 8, 'dutch_letter', '15.30.ſ.5.38.12', 'groote', 'exact_unmodified', []),
    (18, '171r', 8, 'dutch_letter', 'ff.ll.29.12.23', 'offren', 'exact_unmodified', []),
    (19, '171r', 8, 'dutch_letter', '15.9.tt.29.m.14.m.20.p.m.9.29.p', 'gepresenteert', 'exact_unmodified', ['e', 't', 'e', 't']),
    (20, '171r', 9, 'dutch_letter', '22.39.ſ.8.m.23', 'wo{+r}den', 'clerk_slip', []),
    (21, '171r', 9, 'dutch_letter', 'ſ.17', 'om', 'exact_unmodified', []),
    (22, '171r', 9, 'dutch_letter', 't.m.19', 'hem', 'exact_unmodified', []),
    (23, '171r', 9, 'dutch_letter', '14.a.23', 'syn', 'exact_unmodified', []),
    (24, '171r', 9, 'dutch_letter', 'q.m.p.29.5.22', 'getrou-', 'hyphenated_start', ['t']),
    (25, '171r', 10, 'dutch_letter', '22.39.n.9.t.12.42.38', '-wicheyt', 'hyphenated_end', ['c']),
    (26, '171r', 10, 'dutch_letter', '17.n.14.x.9.a.h.m.20', 'misleyden', 'exact_unmodified', ['e']),
    (27, '171r', 11, 'dutch_letter', '8.n.22.m.29.p.9.30.12.23', 'diverteren', 'exact_unmodified', ['t', 'e']),
    (28, '171r', 11, 'dutch_letter', '15.m.o.5.22.12.23', 'geloven', 'exact_unmodified', []),
    (29, '171r', 12, 'dutch_letter', '2.9.14.36.12.30.m.20', 'cesseren', 'exact_unmodified', ['e']),
    (30, '171r', 13, 'dutch_letter', '14.f.9.2', 'saec', 'exact_unmodified', ['e']),
    (31, '171r', 13, 'dutch_letter', '5.20.36', 'ons', 'exact_unmodified', []),
    (32, '171r', 13, 'dutch_letter', 'G', '[G]', 'nomenclator_capital', []),
    (33, '171r', 13, 'dutch_letter', 'ſ.tt', 'op', 'exact_unmodified', []),
    (34, '171r', 13, 'dutch_letter', 'l.n.8.9.o.n.p.9.a.p', 'fideliteyt', 'exact_unmodified', ['e', 't', 'e', 't']),
    (35, '171r', 14, 'dutch_letter', '22.ſ.ff.29', 'voor-', 'hyphenated_start', []),
    (36, '171r', 15, 'dutch_letter', '14.2.29.m.22.12.23', '-screven', 'hyphenated_end', []),
    (37, '171r', 15, 'dutch_letter', '19.p.14.36.p.22.12', 'missive', 'exact_unmodified', ['i', 'i']),
    (38, '171r', 15, 'dutch_letter', '8.9.36', 'des', 'exact_unmodified', ['e']),
    (39, '171r', 15, 'dutch_letter', 'H', '[H]', 'nomenclator_capital', []),
    (40, '171r', 16, 'dutch_letter', 'n.20.p.m.20.38.18.9', 'intentie', 'exact_unmodified', ['t', 'e']),
    (41, '171r', 16, 'dutch_letter', 'Q', '[Q]', 'nomenclator_capital', []),
    (42, '171r', 16, 'dutch_letter', '38.12', 'te', 'exact_unmodified', []),
    (43, '171r', 16, 'dutch_letter', '39.m.29', 'ver-', 'hyphenated_start', []),
    (44, '171r', 17, 'dutch_letter', 'o.f.38.12.23', '-laten', 'hyphenated_end', []),
    (45, '171r', 17, 'dutch_letter', '51.42.23', 'zyn', 'exact_unmodified', []),
    (46, '171r', 17, 'dutch_letter', '36.12.19', 'sem-', 'hyphenated_start', []),
    (47, '171r', 18, 'dutch_letter', '4.x.f.23.p', '-blant', 'hyphenated_end', ['t']),
    (48, '171r', 18, 'dutch_letter', '2.5.20.p.29.3.30.18.12', 'contrarie', 'exact_unmodified', ['t']),
    (49, '171r', 19, 'dutch_letter', 'ſ.ff.30.8.9.12.o.m.20', 'oordeelen', 'exact_unmodified', ['e']),
    (50, '171r', 19, 'dutch_letter', '17.ſ.m.38', 'moet', 'exact_unmodified', []),
    (51, '171r', 19, 'dutch_letter', '29.m.q.22.x.m', 'regule-', 'hyphenated_start', []),
    (52, '171r', 20, 'dutch_letter', '29.9.20', '-ren', 'hyphenated_end', ['e']),
    (53, '171r', 20, 'dutch_letter', '16.22.17.m.22.29.12.23', 'humeuren', 'exact_unmodified', []),
    (54, '171r', 21, 'dutch_letter', '2.29.ſ.9.36.12.30', 'Croeser', 'exact_unmodified', ['e']),
    (55, '171r', 21, 'dutch_letter', 'p.20.2.x.18.20.m.12.30.p', 'inclineert', 'exact_unmodified', ['i', 't']),
    (56, '171r', 22, 'dutch_letter', 'd.x.a.39.m.20', 'blyven', 'exact_unmodified', []),
    (57, '171r', 22, 'dutch_letter', '9.ſ.20.l.ſ.29.17.18.p.12.a.38', 'conformiteyt', 'exact_unmodified', ['c', 't']),
    (58, '171r', 23, 'dutch_letter', '36.m.2.29.m.p.12', 'secrete', 'exact_unmodified', ['t']),
    (59, '171r', 23, 'dutch_letter', '18.20.14.p.29.22.9.p.n.9', 'instructie', 'exact_unmodified', ['t', 'c', 't', 'e']),
    (60, '171r', 24, 'dutch_letter', 'f.m.20.q.m.20.3.9.17', 'aengenaem', 'exact_unmodified', ['e']),
    (61, '171r', 25, 'dutch_letter', '36.a.23', 'syn', 'exact_unmodified', []),
    (62, '171r', 25, 'dutch_letter', '39.m.29.p.30.9.2', 'vertrec', 'exact_unmodified', ['t', 'e']),
    (63, '171r', 25, 'dutch_letter', 'x.p.m.39.12.30.14.f.15.9.20', 'liever sagen', 'exact_unmodified', ['i', 'e']),
    (64, '171v', 1, 'dutch_letter', 't.a', 'hy', 'exact_unmodified', []),
    (65, '171v', 1, 'dutch_letter', 'p.20.9.x.n.20.9.m.30.38', 'inclineert', 'exact_unmodified', ['i', 'c', 'e']),
    (66, '171v', 1, 'dutch_letter', '39.9.29.p.29', 'vertr[ec]-', 'gutter_partial', ['e', 't']),
    (67, '171v', 2, 'dutch_letter', 't.a', 'hy', 'exact_unmodified', []),
    (68, '171v', 2, 'dutch_letter', '22.f.14.p', 'vast', 'exact_unmodified', ['t']),
    (69, '171v', 2, 'dutch_letter', '14.38.6.m.20', 'staen', 'exact_unmodified', []),
    (70, '171v', 2, 'dutch_letter', '16', 'h[em]', 'gutter_partial', []),
    (71, '171v', 3, 'dutch_letter', '15.m.x.ſ.l.p.9', 'gelofte', 'exact_unmodified', ['t', 'e']),
    (72, '171v', 3, 'dutch_letter', '16.42', 'hy', 'exact_unmodified', []),
    (73, '171v', 4, 'dutch_letter', 'x.3.23.8.12', 'lande', 'exact_unmodified', []),
    (74, '171v', 4, 'dutch_letter', 'q.m.3.29.30.p.22.9.12.29.38', 'gearriveert', 'exact_unmodified', ['i', 'e']),
    (75, '171v', 4, 'dutch_letter', '14.a.23.8', 'synd[e]', 'gutter_partial', []),
    (76, '171v', 5, 'dutch_letter', 'ſſ.22.20.9.38.22.m.x.42.2', 'punctuelyc', 'exact_unmodified', ['c']),
    (77, '171v', 5, 'dutch_letter', 'tt.29.9.14.p.9.30', 'prester[en]', 'gutter_partial', ['e', 't', 'e']),
    (78, '171v', 6, 'dutch_letter', '20.p.9.p', 'niet', 'exact_unmodified', ['i', 'e', 't']),
    (79, '171v', 6, 'dutch_letter', '15.m', 'ge[re]-', 'gutter_partial', []),
    (80, '171v', 7, 'dutch_letter', '14.ſ.x.22.m.9.30.p', '-solveert', 'gutter_partial', ['e', 't']),
    (81, '171v', 7, 'dutch_letter', '16.m.17', 'hem', 'exact_unmodified', []),
    (82, '171v', 7, 'dutch_letter', 'a.9.p', 'yet', 'exact_unmodified', ['e', 't']),
    (83, '171v', 7, 'dutch_letter', '38', 't[e]', 'gutter_partial', []),
    (84, '171v', 8, 'dutch_letter', '39.5.12.15.m.20', 'voegen', 'exact_unmodified', []),
    (85, '171v', 8, 'dutch_letter', '14.a.20', 'syn', 'exact_unmodified', []),
    (86, '171v', 8, 'dutch_letter', '2.5.17.14.p.12', 'comste', 'exact_unmodified', ['t']),
    (87, '171v', 9, 'dutch_letter', '16.42', 'hy', 'exact_unmodified', []),
    (88, '171v', 9, 'dutch_letter', '18.20.14.n.14.38.9.12.29.p', 'insisteert', 'exact_unmodified', ['e', 't']),
    (89, '171v', 10, 'dutch_letter', '30.m.2.ſ.17.ſſ.9.20.36.12', 'recompense', 'exact_unmodified', ['e']),
    (90, '171v', 10, 'dutch_letter', '38.m', 'te', 'exact_unmodified', []),
    (91, '171v', 10, 'dutch_letter', '16.m.d.4.9.23', 'hebben', 'exact_unmodified', ['e']),
    (92, '171v', 11, 'dutch_letter', '16.9.19', 'hem', 'exact_unmodified', ['e']),
    (93, '171v', 11, 'dutch_letter', '3.o.30.12.9.8.m', 'alreede', 'exact_unmodified', ['e']),
    (94, '171v', 11, 'dutch_letter', '38.5.9.q.9.36.m.q', 'toegeseg[t]', 'gutter_partial', ['e', 'e']),
    (95, '171v', 12, 'dutch_letter', 'm.x.3.30.q.9.30.12.23', 'elargeren', 'exact_unmodified', ['e']),
    (96, '171v', 12, 'dutch_letter', '14', 's[om]-', 'gutter_partial', []),
    (97, '171v', 13, 'dutch_letter', '19.12', '-me', 'gutter_partial', []),
    (98, '171v', 13, 'dutch_letter', '29.m.2.ſ.17.ſſ.9.23.36.12', 'recompense', 'exact_unmodified', ['e']),
    (99, '171v', 14, 'dutch_letter', '18.23.14.p.29.22.9.38.p.12', 'instructie', 'exact_unmodified', ['t', 'c', 'i']),
    (100, '171v', 14, 'dutch_letter', '39.m.29.17.9.o.p', 'vermelt', 'exact_unmodified', ['e', 't']),
    (101, '171v', 15, 'dutch_letter', '39.9.30.36.38.6.23.8.9', 'verstande', 'exact_unmodified', ['e', 'e']),
    (102, '171v', 15, 'dutch_letter', '16.42', 'hy', 'exact_unmodified', []),
    (103, '171v', 16, 'dutch_letter', '15.m.23.18.12.p.12.23', 'genieten', 'exact_unmodified', ['t']),
    (104, '171v', 16, 'dutch_letter', 't.a', 'hy', 'exact_unmodified', []),
    (105, '171v', 16, 'dutch_letter', 'x.f.20.8', 'land[e]', 'gutter_partial', []),
    (106, '171v', 17, 'dutch_letter', '51.a.20', 'zyn', 'exact_unmodified', []),
    (107, '171v', 17, 'dutch_letter', 'q.m.3.29.30.18.39.9.12.30.p', 'gearriveert', 'exact_unmodified', ['e', 't']),
    (108, '172r', 1, 'dutch_cover_note', '9.40.38.29.f.2.38', 'extract', 'exact_unmodified', ['e']),
    (109, '172r', 2, 'dutch_cover_note', '22.a.p', 'uyt', 'exact_unmodified', ['t']),
    (110, '172r', 2, 'dutch_cover_note', 'H', '[H]', 'nomenclator_capital', []),
    (111, '172r', 2, 'dutch_cover_note', 'o.m.14.p.12', 'leste', 'exact_unmodified', ['t']),
    (112, '172r', 2, 'dutch_cover_note', '17.18.14.36.n.39.12', 'missive', 'exact_unmodified', []),
    (113, '172r', 3, 'dutch_cover_note', '14.2.t.42.23.38', 'schynt', 'exact_unmodified', []),
    (114, '172r', 3, 'dutch_cover_note', '4.x.a.2', 'blyc-', 'hybrid_cipher_clear', []),
    (115, '172r', 3, 'dutch_cover_note', '8.f.p', 'dat', 'exact_unmodified', ['t']),
    (116, '172r', 3, 'dutch_cover_note', '16.a', 'hy', 'exact_unmodified', []),
    (117, '172r', 4, 'dutch_cover_note', '3.9.2.9.ſſ.p.9.12.29.p', 'accepteert', 'exact_unmodified', ['c', 'e', 't', 'e', 't']),
    (118, '172r', 4, 'dutch_cover_note', 'tt.29.9.36.12.20.38.3.p.n.9', 'presentatie', 'exact_unmodified', ['e', 't', 'e']),
    (119, '172r', 5, 'dutch_cover_note', '20.6.17.12', 'name', 'exact_unmodified', []),
    (120, '172r', 5, 'dutch_cover_note', '15.m.8.6.12.23', 'gedaen', 'exact_unmodified', []),
    (121, '172r', 6, 'dutch_cover_note', '16.42', 'hy', 'exact_unmodified', []),
    (122, '172r', 6, 'dutch_cover_note', '39.m.29.p.29.5.2', 'vertroc', 'exact_unmodified', ['t']),
    (123, '172r', 7, 'dutch_cover_note', '36.f.o', 'sal', 'exact_unmodified', []),
    (124, '172r', 7, 'dutch_cover_note', 'q.m.x.18.9.22.9.23', 'gelieven', 'exact_unmodified', ['e', 'e']),
    (125, '172r', 7, 'dutch_cover_note', 'p.m', 'te', 'exact_unmodified', ['t']),
    (126, '172r', 7, 'dutch_cover_note', 'x.9.38.p.12.23', 'letten', 'exact_unmodified', ['e', 't']),
    (127, '172r', 8, 'french_enclosure_heading', 'm.40.p.29.6.2.38', 'extract', 'exact_unmodified', ['t']),
    (128, '172r', 9, 'french_enclosure', '17.5.20.14.n.9.22.29', 'monsieur', 'exact_unmodified', ['e']),
    (129, '172r', 9, 'french_enclosure', '8.12', 'de', 'exact_unmodified', []),
    (130, '172r', 9, 'french_enclosure', '39.ſ.14.4.m.29.q.9.20', 'Vosbergen', 'exact_unmodified', ['e']),
    (131, '172r', 10, 'french_enclosure', '17.6', "m'a", 'exact_unmodified', []),
    (132, '172r', 10, 'french_enclosure', 'l.3.n.9.p', 'faict', 'exact_unmodified', ['c', 't']),
    (133, '172r', 10, 'french_enclosure', 'f.22.14.36.a', 'aussy', 'exact_unmodified', []),
    (134, '172r', 10, 'french_enclosure', '5.22.39.m.30.p.22.29.12', 'ouverture', 'exact_unmodified', ['t']),
    (135, '172r', 11, 'french_enclosure', 'x.n.d.m.29.6.o.p.38.12', 'liberalite', 'exact_unmodified', ['i']),
    (136, '172r', 11, 'french_enclosure', 'f', 'a', 'exact_unmodified', []),
    (137, '172r', 11, 'french_enclosure', '17.5.20', 'mon', 'exact_unmodified', []),
    (138, '172r', 12, 'french_enclosure', '12.20.8.29.5.n.9.38', 'endroict', 'exact_unmodified', ['c']),
    (139, '172r', 12, 'french_enclosure', 'f', 'a', 'exact_unmodified', []),
    (140, '172r', 12, 'french_enclosure', '14.9.6.22.ſ.p.30', 'scavoir', 'exact_unmodified', ['c', 'i']),
    (141, '172r', 13, 'french_enclosure', '17.9', 'me', 'exact_unmodified', ['e']),
    (142, '172r', 13, 'french_enclosure', 'q.29.3.38.18.13.n.9', 'gratifie', 'exact_unmodified', ['e']),
    (143, '172r', 13, 'french_enclosure', '8.12', 'de', 'exact_unmodified', []),
    (144, '172r', 13, 'french_enclosure', '14.9.n.q', 'seig-', 'hyphenated_start', ['e']),
    (145, '172r', 14, 'french_enclosure', '20.m.22.29.18.9', '-neurie', 'hyphenated_end', ['e']),
    (146, '172r', 14, 'french_enclosure', '16.5.x.o.12.8.m', 'Hollede', 'exact_unmodified', []),
    (147, '172r', 14, 'french_enclosure', 'ſſ.ff.39.30', 'pour', 'exact_unmodified', []),
    (148, '172r', 15, 'french_enclosure', '19.ff.42', 'moy', 'exact_unmodified', []),
    (149, '172r', 15, 'french_enclosure', '19.18.9.20.36', 'miens', 'exact_unmodified', ['e']),
    (150, '172r', 15, 'french_enclosure', '9.23.9.5.29.m.36', 'encores', 'exact_unmodified', ['e', 'c']),
    (151, '172r', 16, 'french_enclosure', 't.22.18.2.38', 'huict', 'exact_unmodified', []),
    (152, '172r', 16, 'french_enclosure', '19.18.x.o.m', 'mille', 'exact_unmodified', []),
    (153, '172r', 16, 'french_enclosure', '13.29.6.20.2.36', 'francs', 'exact_unmodified', []),
    (154, '172r', 16, 'french_enclosure', 'm.23', 'en', 'exact_unmodified', []),
    (155, '172r', 17, 'french_enclosure', 'f.29.15.12.20.38', 'argent', 'exact_unmodified', []),
    (156, '172r', 17, 'french_enclosure', '5.39', 'ou', 'exact_unmodified', []),
    (157, '172r', 17, 'french_enclosure', 'o.6', 'la', 'exact_unmodified', []),
    (158, '172r', 17, 'french_enclosure', '39.3.x.m.39.30', 'valeur', 'exact_unmodified', []),
    (159, '172r', 17, 'french_enclosure', '30.9.23', 'ren-', 'hyphenated_start', ['e']),
    (160, '172r', 18, 'french_enclosure', '38.12', '-te', 'hyphenated_end', []),
    (161, '172r', 18, 'french_enclosure', 'tt.m.29.ſſ.12.38.22.m.x.o.m', 'perpetuelle', 'exact_unmodified', []),
    (162, '172r', 18, 'french_enclosure', 'tt.o.22.14', 'plus', 'exact_unmodified', []),
    (163, '172r', 19, 'french_enclosure', '12.14.38.29.ſ.n.2.38.12.17.m.20.38', 'estroictement', 'exact_unmodified', []),
    (164, '172r', 19, 'french_enclosure', '17.m', 'me', 'exact_unmodified', []),
    (165, '172r', 19, 'french_enclosure', 'ſ.4.o.n.q.m.29', 'obliger', 'exact_unmodified', []),
    (166, '172r', 20, 'french_enclosure', '38.5.22.14', 'tous', 'exact_unmodified', []),
    (167, '172r', 20, 'french_enclosure', 'x.m.36', 'les', 'exact_unmodified', []),
    (168, '172r', 20, 'french_enclosure', '17.n.12.20.36', 'miens', 'exact_unmodified', []),
    (169, '172r', 20, 'french_enclosure', '12.38', 'et', 'exact_unmodified', []),
    (170, '172r', 20, 'french_enclosure', '8.12', 'de', 'exact_unmodified', []),
    (171, '172r', 21, 'french_enclosure', 'ſſ.29.n.m.29', 'prier', 'exact_unmodified', []),
    (172, '172r', 21, 'french_enclosure', '8.18.m.39', 'Dieu', 'interlinear_corrected', []),
    (173, '172r', 21, 'french_enclosure', 'tt.5.22.29', 'pour', 'exact_unmodified', []),
    (174, '172r', 21, 'french_enclosure', 'x.3', 'la', 'exact_unmodified', []),
    (175, '172r', 21, 'french_enclosure', 'ſſ.29.ſ.14.tt.m.29.n', 'prosperi-', 'hyphenated_start', []),
    (176, '172r', 22, 'french_enclosure', '38.12', '-te', 'hyphenated_end', []),
    (177, '172r', 22, 'french_enclosure', '2.5.20.38.n.20.22.12.29.6.42', 'continueray', 'exact_unmodified', []),
    (178, '172r', 23, 'french_enclosure', '14.5.20', 'son', 'exact_unmodified', []),
    (179, '172r', 23, 'french_enclosure', '14.m.29.22.18.2.12', 'service', 'exact_unmodified', []),
    (180, '172r', 24, 'french_enclosure', '16.5.20.23.ſ.29.m.30', 'honnorer', 'exact_unmodified', []),
    (181, '172r', 24, 'french_enclosure', '2.5.17.19.3.20.8.12', 'commande-', 'hyphenated_start', []),
    (182, '172r', 25, 'french_enclosure', '17.12.20.14', '-mens', 'hyphenated_end', []),
    (183, '172r', 25, 'french_enclosure', '2.ff.17.17.m', 'comme', 'exact_unmodified', []),
    (184, '172r', 25, 'french_enclosure', 'n.f.a', "i'ay", 'exact_unmodified', []),
    (185, '172r', 25, 'french_enclosure', 'h.n.2.38', 'dict', 'exact_unmodified', []),
    (186, '172r', 25, 'french_enclosure', 'f', 'a', 'exact_unmodified', []),
    (187, '172r', 25, 'french_enclosure', '19.ff.23', 'mon', 'exact_unmodified', []),
    (188, '172r', 26, 'french_enclosure', '14.18.m.22.30', 'sieur', 'exact_unmodified', []),
    (189, '172r', 26, 'french_enclosure', '8.12', 'de', 'exact_unmodified', []),
    (190, '172r', 26, 'french_enclosure', '22.ſ.36.4.12.29.15.m.20', 'Vosbergen', 'exact_unmodified', []),
    (191, '172r', 26, 'french_enclosure', 'x.m', 'le-', 'hyphenated_start', []),
    (192, '172r', 27, 'french_enclosure', 'c.22.12.o', '-quel', 'hyphenated_end', []),
    (193, '172r', 27, 'french_enclosure', '6', 'a', 'exact_unmodified', []),
    (194, '172r', 27, 'french_enclosure', '12.14.38.12', 'este', 'exact_unmodified', []),
    (195, '172r', 27, 'french_enclosure', 'd.n.12.23', 'bien', 'exact_unmodified', []),
    (196, '172r', 27, 'french_enclosure', '39.m.20.39', 'venu', 'exact_unmodified', []),
    (197, '172r', 27, 'french_enclosure', 'h.12', 'de', 'exact_unmodified', []),
    (198, '172r', 28, 'french_enclosure', '38.ff.39.36', 'tous', 'exact_unmodified', [])
]

EXPECTED_FILES = sorted([
    "ISSUE_DRAFT_cat13076.md",
    "LICENSE",
    "REPORT_cat13076.md",
    "cat13076_verified.json",
    "key.tsv",
    "tokens.tsv",
    "verify_cat13076.py",
])

FORBIDDEN_PATH_RE = re.compile(r"(?:[A-Za-z]:\\|" + "fi" + "le://)")
FORBIDDEN_JARGON_RE = re.compile(
    r"(?:"
    + "BUR" + "EAU-8|"
    + "stri" + r"ke-\d+|"
    + "ca" + "mp11|"
    + "@" + "coor" + "dinator|"
    + "@" + "dbour" + "deau|"
    + "@" + "bdu" + "dout)",
    re.IGNORECASE,
)


def verify_embedded_invariants() -> dict:
    assert CANONICAL_CATALOGUE_ID == 13076
    assert len(CANONICAL_KEY) == CANONICAL_ACTIVE_ENTRIES
    assert len(CANONICAL_RUNS) == CANONICAL_TOTAL_RUNS

    # Check unique keys (bijectivity/no duplicate key definitions)
    key_map = {}
    for sign, pval, cat in CANONICAL_KEY:
        assert sign not in key_map, f"Duplicate key sign {sign!r}"
        key_map[sign] = (pval, cat)

    non_poly = [s for s, (_, c) in key_map.items() if c != "letter_polyphone"]
    poly = [s for s, (_, c) in key_map.items() if c == "letter_polyphone"]
    assert len(non_poly) == 45 and sorted(poly) == ["9", "p"]

    tot = Counter()
    dutch_c = Counter()
    french_c = Counter()
    poly_c = {"9": Counter(), "p": Counter()}
    exact_dutch = 0
    exact_french = 0

    for rid, fol, ln, sec, raw, ed, st, pres in CANONICAL_RUNS:
        toks = raw.split(".")
        pi = 0
        dec = []
        is_dutch = sec.startswith("dutch")
        for t in toks:
            assert t in key_map, f"Unmapped token {t!r} at run {rid}"
            tot[t] += 1
            if is_dutch:
                dutch_c[t] += 1
            else:
                french_c[t] += 1
            pval, _ = key_map[t]
            if t in ("9", "p"):
                r = pres[pi]
                pi += 1
                poly_c[t][r] += 1
                dec.append(r)
            elif pval == "u/v":
                dec.append("u")
            elif pval.startswith("["):
                dec.append(f"[{t}]")
            else:
                dec.append(pval)
        assert pi == len(pres), f"Polyphone resolution length mismatch at run {rid}"

        if st in ("exact_unmodified", "interlinear_corrected"):
            nd = "".join(dec).lower()
            ne = ed.lower().replace(" ", "").replace("'", "").replace("v", "u").replace("w", "uu")
            assert nd == ne, f"Decode mismatch at run {rid}: {nd!r} != {ne!r}"

        if st == "exact_unmodified":
            nw = len(ed.split())
            if is_dutch:
                exact_dutch += nw
            else:
                exact_french += nw
        elif st == "hyphenated_start":
            parts = ed.split()
            if len(parts) > 1:
                if is_dutch:
                    exact_dutch += len(parts) - 1
                else:
                    exact_french += len(parts) - 1
        elif st == "hyphenated_end":
            if is_dutch:
                exact_dutch += 1
            else:
                exact_french += 1

    # Zero-occurrence check & attestation split
    zero_occ = [s for s in key_map if tot[s] == 0]
    assert not zero_occ, f"Zero-occurrence key entries found: {zero_occ}"
    ge2 = [s for s in key_map if tot[s] >= 2]
    sing = [s for s in key_map if tot[s] == 1]
    assert len(ge2) == CANONICAL_GE2_ENTRIES
    assert len(sing) == CANONICAL_SINGLETON_ENTRIES
    assert sorted(sing) == ["G", "Q", "c", "ll"]

    # Token & word totals
    assert sum(tot.values()) == CANONICAL_TOTAL_TOKENS
    assert sum(dutch_c.values()) == CANONICAL_DUTCH_TOKENS
    assert sum(french_c.values()) == CANONICAL_FRENCH_TOKENS
    assert exact_dutch == CANONICAL_EXACT_WORDS_DUTCH
    assert exact_french == CANONICAL_EXACT_WORDS_FRENCH
    assert exact_dutch + exact_french == CANONICAL_EXACT_WORDS_TOTAL

    # Polyphone splits
    assert dict(poly_c["9"]) == {"e": 65, "c": 11}
    assert dict(poly_c["p"]) == {"t": 45, "i": 11}

    # Cross-passage overlap
    shared_all = [s for s in key_map if dutch_c[s] >= 1 and french_c[s] >= 1]
    letter_keys = [s for s, (_, c) in key_map.items() if c != "nomenclator"]
    shared_letters = [s for s in letter_keys if dutch_c[s] >= 1 and french_c[s] >= 1]
    assert len(letter_keys) == CANONICAL_LETTER_DIGRAPH_TOTAL
    assert len(shared_all) == CANONICAL_CROSS_SHARED_ALL
    assert len(shared_letters) == CANONICAL_CROSS_SHARED_LETTERS

    return {
        "tot": tot,
        "dutch_c": dutch_c,
        "french_c": french_c,
        "poly_c": poly_c,
    }


def check_text_hygiene(path: str, allow_tab: bool = False, check_jargon: bool = True) -> bytes:
    with open(path, "rb") as fh:
        raw = fh.read()
    assert not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM in {os.path.basename(path)}"
    assert b"\r" not in raw, f"CR byte found in {os.path.basename(path)}"
    text = raw.decode("utf-8")
    for idx, ch in enumerate(text):
        code = ord(ch)
        if code < 32:
            if ch == "\n" or (allow_tab and ch == "\t"):
                continue
            raise AssertionError(f"Control char U+{code:04X} at offset {idx} in {os.path.basename(path)}")
    if check_jargon:
        m_path = FORBIDDEN_PATH_RE.search(text)
        assert m_path is None, f"Forbidden path {m_path.group(0)!r} in {os.path.basename(path)}"
        m_jarg = FORBIDDEN_JARGON_RE.search(text)
        assert m_jarg is None, f"Forbidden jargon {m_jarg.group(0)!r} in {os.path.basename(path)}"
    return raw


def verify_packet_directory(base_dir: str, stats: dict) -> None:
    entries = sorted(os.listdir(base_dir))
    assert "__pycache__" not in entries, "__pycache__ found in packet directory"
    assert entries == EXPECTED_FILES, f"Unexpected packet file list: {entries} != {EXPECTED_FILES}"

    # Check hygiene on every file
    key_raw = check_text_hygiene(os.path.join(base_dir, "key.tsv"), allow_tab=True)
    tok_raw = check_text_hygiene(os.path.join(base_dir, "tokens.tsv"), allow_tab=True)
    issue_raw = check_text_hygiene(os.path.join(base_dir, "ISSUE_DRAFT_cat13076.md"), allow_tab=True)
    check_text_hygiene(os.path.join(base_dir, "REPORT_cat13076.md"), allow_tab=False)
    json_raw = check_text_hygiene(os.path.join(base_dir, "cat13076_verified.json"), allow_tab=False)
    lic_raw = check_text_hygiene(os.path.join(base_dir, "LICENSE"), allow_tab=False)
    check_text_hygiene(os.path.join(base_dir, "verify_cat13076.py"), allow_tab=False, check_jargon=False)

    issue_text = issue_raw.decode("utf-8")
    lic_text = lic_raw.decode("utf-8")

    # Verify zero tabs outside ```tsv fences in ISSUE_DRAFT_cat13076.md
    fences = re.findall(r"```tsv\n(.*?)\n```", issue_text, flags=re.DOTALL)
    assert len(fences) == 2, f"Expected exactly 2 tsv fences in ISSUE_DRAFT_cat13076.md, found {len(fences)}"
    outside = re.sub(r"```tsv\n.*?\n```", "", issue_text, flags=re.DOTALL)
    assert "\t" not in outside, "Tab character found outside ```tsv fences in ISSUE_DRAFT_cat13076.md"
    assert "```csv" not in issue_text, "Unexpected ```csv fence in ISSUE_DRAFT_cat13076.md"

    # Exact byte-for-byte parity for key.tsv and tokens.tsv
    fence_key_bytes = (fences[0] + "\n").encode("utf-8")
    fence_tok_bytes = (fences[1] + "\n").encode("utf-8")
    assert fence_key_bytes == key_raw, f"key.tsv inline parity mismatch ({len(fence_key_bytes)} vs {len(key_raw)} B)"
    assert fence_tok_bytes == tok_raw, f"tokens.tsv inline parity mismatch ({len(fence_tok_bytes)} vs {len(tok_raw)} B)"

    # Parse key.tsv & tokens.tsv and check counts against embedded stats
    key_rows = list(csv.DictReader(key_raw.decode("utf-8").splitlines(), delimiter="\t"))
    assert len(key_rows) == CANONICAL_ACTIVE_ENTRIES
    seen_eids = set()
    for row in key_rows:
        eid = row["entry_id"].lower()
        assert eid not in seen_eids, f"Duplicate case-insensitive entry_id {eid!r}"
        seen_eids.add(eid)
        s = row["cipher_sign"]
        assert int(row["total_count"]) == stats["tot"][s]
        assert int(row["dutch_count"]) == stats["dutch_c"][s]
        assert int(row["french_count"]) == stats["french_c"][s]

    tok_rows = list(csv.DictReader(tok_raw.decode("utf-8").splitlines(), delimiter="\t"))
    assert len(tok_rows) == CANONICAL_TOTAL_RUNS
    assert sum(int(r["token_count"]) for r in tok_rows) == CANONICAL_TOTAL_TOKENS

    # Check JSON parity & SHA-256 presence in ISSUE_DRAFT
    vj = json.loads(json_raw.decode("utf-8"))
    assert vj["catalogue_id"] == CANONICAL_CATALOGUE_ID
    assert vj["cipher_system"]["active_entries_total"] == CANONICAL_ACTIVE_ENTRIES
    assert vj["cipher_system"]["active_entries_ge_2x"] == CANONICAL_GE2_ENTRIES
    assert vj["cipher_system"]["active_entries_singleton_1x"] == CANONICAL_SINGLETON_ENTRIES
    assert vj["cipher_system"]["zero_occurrence_entries"] == 0
    assert vj["corpus_counts"]["total_visible_tokens"] == CANONICAL_TOTAL_TOKENS
    assert vj["corpus_counts"]["exact_unmodified_whole_cipher_words"] == CANONICAL_EXACT_WORDS_TOTAL
    assert len(vj["key_table"]) == CANONICAL_ACTIVE_ENTRIES
    assert len(vj["token_runs"]) == CANONICAL_TOTAL_RUNS

    json_shas = {s["view"]: s["sha256"] for s in vj["scans"]}
    for view, _, sha in CANONICAL_SCANS:
        assert json_shas.get(view) == sha, f"SHA mismatch for {view} in JSON"
        assert sha in issue_text, f"Missing SHA-256 for {view} in ISSUE_DRAFT_cat13076.md"

    # Attribution & scoped MIT license check
    credit = "Vincent Johansson, assisted by Google Gemini (via Google Antigravity)"
    assert credit in lic_text, "Missing required attribution in LICENSE"
    assert credit in issue_text, "Missing required attribution in ISSUE_DRAFT_cat13076.md"
    assert "EXCLUDES all digitized archival manuscript scans" in lic_text, "Missing archival exclusion clause in LICENSE"


def main() -> int:
    stats = verify_embedded_invariants()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sibling_present = all(os.path.isfile(os.path.join(base_dir, fn)) for fn in EXPECTED_FILES)
    if sibling_present:
        verify_packet_directory(base_dir, stats)
        mode = "in-place (full packet + byte-identical TSV parity)"
    else:
        mode = "standalone (embedded invariants only)"

    print(
        f"PASS: Cat #{CANONICAL_CATALOGUE_ID} verified in {mode} | "
        f"active={CANONICAL_ACTIVE_ENTRIES} ({CANONICAL_GE2_ENTRIES} >=2x + {CANONICAL_SINGLETON_ENTRIES} singletons, 0 zero-occ) | "
        f"tokens={CANONICAL_TOTAL_TOKENS} (NL {CANONICAL_DUTCH_TOKENS}, FR {CANONICAL_FRENCH_TOKENS}) | "
        f"shared={CANONICAL_CROSS_SHARED_LETTERS}/{CANONICAL_LETTER_DIGRAPH_TOTAL} letter/digraph signs | "
        f"exact_words={CANONICAL_EXACT_WORDS_TOTAL} (NL {CANONICAL_EXACT_WORDS_DUTCH}, FR {CANONICAL_EXACT_WORDS_FRENCH})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
