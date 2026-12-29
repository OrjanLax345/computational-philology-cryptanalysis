#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #1169 (targets/hacki1668).

Target:  Montpellier, BU historique de medecine, H 258 t. 4 (ff. 312-354; Folia 3642),
         H 258 bis vol. 1 (ff. 55-60; Folia 3648), H 258 t. 9 (ff. 56v-99r; Folia 3647).
Corresp: Pere Michel Antoine Hacki (Poland) -> Queen Christina of Sweden (Rome), 1668-1669.
Credits: Brice Dudout (#1135), Viktor Kvant / Precatio (PR #1645/#1673, #1646),
         Daniel Bourdeau (Round 32-33 reviews); independent Folia manuscript verification
         and fuller-reading audit by Vincent Johansson assisted by Google Gemini.

Read-only: performs zero filesystem writes and uses Python 3 standard library only.
Runs both in-place (asserting LF-only hygiene, key.tsv zero-occurrence hygiene, 100%
exact digit replay across all 734 runs in tokens.tsv, JSON parity, and byte-identical
inline key.tsv parity in ISSUE_DRAFT_cat1169.md) AND standalone in an empty temp dir
(replaying all 197 bare-ink audited training runs and reproducing LOLO = 0.8564 >= 0.85
with 200 shuffled controls, seed=20261209).
"""

from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict

CATALOGUE_ID: int = 1169
TARGET_SLUG: str = "hacki1668"
NULL2: frozenset[str] = frozenset({"80", "81", "82", "83", "84", "85", "86", "87", "88"})
TOK_RE: re.Pattern[str] = re.compile(r"([0-9]+)=([^=]+?)(?=\s+[0-9]+=|$)")

EXPECTED_KEY_COUNT: int = 143
EXPECTED_KEY_GE2: int = 121
EXPECTED_KEY_EQ1: int = 22
EXPECTED_TRAIN_RUNS: int = 197
EXPECTED_TARGET_RUNS: int = 537
EXPECTED_GUTTER_RUNS: int = 7
EXPECTED_LOLO_POOLED: float = 0.8564
EXPECTED_LOLO_CHARS: int = 1483
EXPECTED_LOLO_ERRORS: int = 213
EXPECTED_KEY_SHA256: str = '2d8e2771bec19e8895b2bf929d0b3366a60759740507c3398eea0e94883f2a4a'
EXPECTED_TOK_SHA256: str = 'b3a09b4bb4fd9485d8f79a4d9157ad7aa6e29584297bd4e23abc32403945ebe7'

# Canonical active key table (143 active entries, 0 zero-occurrence entries):
# (code, length, value, provenance, train_occ, target_occ, total_occ)
CANONICAL_KEY: tuple[tuple[str, int, str, str, int, int, int], ...] = (
    ('00', 2, 'son', 'W', 3, 8, 11),
    ('01', 2, 'si', 'W', 6, 13, 19),
    ('02', 2, 'se', 'W', 5, 22, 27),
    ('04', 2, 'sa', 'W', 3, 3, 6),
    ('05', 2, 'qui', 'AC', 0, 5, 5),
    ('06', 2, 'pas', 'W', 2, 3, 5),
    ('07', 2, 'par', 'W', 11, 24, 35),
    ('09', 2, 'ou', 'W', 1, 4, 5),
    ('10', 2, 'on', 'W', 16, 41, 57),
    ('12', 2, 's', 'W', 24, 44, 68),
    ('14', 2, 'c', 'W', 20, 38, 58),
    ('15', 2, 'e', 'W', 17, 32, 49),
    ('16', 2, 'y', 'W', 7, 9, 16),
    ('17', 2, 's', 'W', 15, 34, 49),
    ('19', 2, 'm', 'W', 12, 20, 32),
    ('21', 2, 'z', 'AC', 0, 3, 3),
    ('22', 2, 'ne', 'W', 6, 10, 16),
    ('24', 2, 'b', 'W', 2, 9, 11),
    ('25', 2, 'ce', 'P', 0, 1, 1),
    ('26', 2, 'n', 'W', 9, 23, 32),
    ('27', 2, 'u', 'W', 17, 29, 46),
    ('29', 2, 'n', 'W', 8, 37, 45),
    ('40', 2, 'me', 'W', 2, 16, 18),
    ('41', 2, 'k', 'AC', 0, 1, 1),
    ('42', 2, 'ce', 'W', 7, 20, 27),
    ('44', 2, 'ma', 'W', 1, 7, 8),
    ('45', 2, 'les', 'W', 7, 17, 24),
    ('46', 2, 'x', 'W', 10, 4, 14),
    ('47', 2, 'a', 'W', 34, 68, 102),
    ('49', 2, 'le', 'W', 23, 33, 56),
    ('50', 2, 'la', 'W', 21, 52, 73),
    ('51', 2, 'o', 'W', 10, 13, 23),
    ('52', 2, 'u', 'W', 8, 13, 21),
    ('54', 2, 'p', 'W', 17, 30, 47),
    ('55', 2, 'mon', 'W', 2, 2, 4),
    ('56', 2, 'f', 'W', 3, 3, 6),
    ('57', 2, 'qu', 'W', 3, 3, 6),
    ('59', 2, 'g', 'W', 6, 9, 15),
    ('60', 2, 'ils', 'W', 1, 3, 4),
    ('61', 2, 'de', 'W', 26, 80, 106),
    ('62', 2, 'l', 'W', 5, 12, 17),
    ('64', 2, 'o', 'W', 22, 32, 54),
    ('65', 2, 'r', 'W', 59, 92, 151),
    ('66', 2, 'i', 'W', 4, 7, 11),
    ('67', 2, 'a', 'W', 11, 23, 34),
    ('69', 2, 'f', 'W', 8, 10, 18),
    ('70', 2, 'je', 'W', 6, 6, 12),
    ('71', 2, 'c', 'W', 3, 10, 13),
    ('72', 2, 'a', 'W', 1, 3, 4),
    ('74', 2, 'et', 'W', 1, 12, 13),
    ('75', 2, 'h', 'W', 4, 11, 15),
    ('76', 2, 'l', 'W', 15, 32, 47),
    ('77', 2, 'en', 'W', 15, 25, 40),
    ('79', 2, 'au', 'W', 2, 7, 9),
    ('90', 2, 'du', 'W', 5, 11, 16),
    ('91', 2, 't', 'W', 44, 76, 120),
    ('92', 2, 'i', 'W', 29, 44, 73),
    ('94', 2, 'd', 'W', 10, 21, 31),
    ('95', 2, 'e', 'W', 36, 74, 110),
    ('96', 2, 'des', 'W', 2, 13, 15),
    ('97', 2, 'i', 'W', 11, 8, 19),
    ('99', 2, 'b', 'W', 3, 2, 5),
    ('3', 1, 'NULL', 'W', 32, 96, 128),
    ('80', 2, 'NULL', 'W', 14, 45, 59),
    ('81', 2, 'NULL', 'W', 8, 21, 29),
    ('82', 2, 'NULL', 'W', 8, 30, 38),
    ('84', 2, 'NULL', 'W', 9, 32, 41),
    ('85', 2, 'NULL', 'W', 6, 28, 34),
    ('86', 2, 'NULL', 'W', 12, 23, 35),
    ('87', 2, 'NULL', 'W', 12, 23, 35),
    ('88', 2, 'NULL', 'W', 3, 12, 15),
    ('102', 3, 'Ambassadeur', 'AC', 0, 1, 1),
    ('107', 3, 'Archevesque', 'W', 1, 1, 2),
    ('115', 3, 'Brandembourg', 'W', 1, 3, 4),
    ('119', 3, 'Cardinal', 'W', 2, 0, 2),
    ('121', 3, 'Chancelier', 'AC', 0, 4, 4),
    ('125', 3, 'Comte', 'P', 0, 1, 1),
    ('126', 3, 'confidence', 'W', 1, 0, 1),
    ('140', 3, 'Couronne', 'W', 2, 4, 6),
    ('142', 3, 'Cracovie', 'AC', 0, 3, 3),
    ('146', 3, '[146:D-noun?]', 'U', 0, 1, 1),
    ('149', 3, 'diete', 'AC', 0, 7, 7),
    ('150', 3, 'discorde', 'W', 1, 3, 4),
    ('152', 3, 'Duc', 'AC', 0, 1, 1),
    ('155', 3, 'election', 'W', 6, 28, 34),
    ('156', 3, 'Empereur', 'AC', 0, 4, 4),
    ('159', 3, 'ennemi', 'AC', 0, 1, 1),
    ('162', 3, '[162:E-noun?]', 'U', 0, 1, 1),
    ('164', 3, 'estat', 'W', 1, 1, 2),
    ('165', 3, 'Evesque', 'AC', 0, 1, 1),
    ('169', 3, 'faction', 'W', 6, 3, 9),
    ('171', 3, 'France', 'W', 2, 8, 10),
    ('172', 3, 'françois', 'W', 2, 2, 4),
    ('174', 3, 'guerre', 'AC', 0, 2, 2),
    ('175', 3, 'Hambourg', 'AC', 0, 3, 3),
    ('191', 3, 'Italie', 'AC', 0, 1, 1),
    ('194', 3, 'lettres', 'W', 2, 5, 7),
    ('195', 3, 'liberté', 'AC', 0, 1, 1),
    ('196', 3, 'ligue', 'W', 1, 0, 1),
    ('199', 3, 'Mr', 'W', 10, 9, 19),
    ('200', 3, 'Moscovie', 'AC', 0, 10, 10),
    ('204', 3, 'Neubourg', 'W', 4, 19, 23),
    ('206', 3, 'noblesse', 'W', 1, 5, 6),
    ('207', 3, 'Nonce', 'W', 11, 10, 21),
    ('209', 3, 'nonces', 'W', 1, 2, 3),
    ('214', 3, 'ordre', 'AC', 0, 4, 4),
    ('215', 3, 'Pape', 'W', 1, 0, 1),
    ('217', 3, 'Pologne', 'W', 3, 8, 11),
    ('219', 3, 'Polonois', 'W', 3, 6, 9),
    ('225', 3, 'Prince', 'AC', 0, 2, 2),
    ('226', 3, 'Prince de Condé', 'AC', 0, 2, 2),
    ('240', 3, 'proposition', 'W', 1, 1, 2),
    ('246', 3, 'Republique', 'W', 1, 1, 2),
    ('249', 3, 'Reine', 'W', 1, 0, 1),
    ('250', 3, 'Rome', 'W', 1, 1, 2),
    ('251', 3, 'Roy', 'AC', 0, 5, 5),
    ('252', 3, 'Roy(2)', 'AC', 0, 3, 3),
    ('259', 3, 'Royaume', 'W', 1, 4, 5),
    ('260', 3, 'Sa Majesté', 'W', 1, 0, 1),
    ('261', 3, 'Sa Sainteté', 'W', 4, 3, 7),
    ('264', 3, 'Senateur', 'AC', 0, 2, 2),
    ('265', 3, 'Senateurs', 'AC', 0, 3, 3),
    ('266', 3, 'Suede', 'W', 2, 1, 3),
    ('270', 3, 'Varsovie', 'W', 5, 13, 18),
    ('271', 3, 'Vienne', 'AC', 0, 2, 2),
    ('272', 3, 'V.M.', 'W', 22, 51, 73),
    ('274', 3, 'affaire', 'W', 1, 8, 9),
    ('275', 3, 'change', 'AC', 0, 1, 1),
    ('277', 3, 'Convocation', 'AC', 0, 2, 2),
    ('279', 3, 'Dantzigk', 'P', 0, 1, 1),
    ('290', 3, 'Discours', 'AC', 0, 7, 7),
    ('296', 3, 'Lettre', 'AC', 0, 2, 2),
    ('297', 3, 'Lithuanie', 'W', 1, 0, 1),
    ('299', 3, 'Loraine', 'W', 2, 12, 14),
    ('400', 3, '[400:milice?]', 'P', 0, 1, 1),
    ('402', 3, 'Prétendant', 'W', 1, 2, 3),
    ('404', 3, 'volonté', 'W', 1, 1, 2),
    ('406', 3, 'Prusse', 'AC', 0, 4, 4),
    ('409', 3, '[409:dest?]', 'U', 0, 1, 1),
    ('410', 3, 'Chiffre', 'W', 1, 0, 1),
    ('411', 3, 'personne', 'AC', 0, 7, 7),
    ('412', 3, 'instruction', 'AC', 0, 3, 3),
    ('415', 3, 'Grande', 'AC', 0, 6, 6),
)

# Canonical bare-ink audited training corpus (197 runs across 7 glossed / Mise-en-clair letters):
# (letter_id, folio, line, raw_ink_digits, period_gloss_or_clear)
CANONICAL_TRAIN: tuple[tuple[str, str, str, str, str], ...] = (
    ('L1_t4_323r_324r', 't4_323r_324r', 'T001', '1943', 'lettres'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T002', '79199804920787', 'au mr le nonce'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T003', '074965', 'parler'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T004', '5465671491925715', 'practique'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T005', '659501612991', 'resident'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T006', '76646565479722', 'lorraine'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T007', '12686', 'confidence'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T008', '4920788', 'le nonce'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T009', '4765597791', 'argent'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T010', '27649246', 'voix'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T011', '916551275295', 'trouue'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T012', '6947921491', 'faict'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T013', '4257956915651012', 'ce que ferons'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T014', '659277645669659265', 'rien offrir'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T015', '47566967976515', 'affaire'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T016', '9517914799769765', 'establir'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T017', '916564272449', 'trouble'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T018', '1508012', 'discordes'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T019', '0791929512', 'parties'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T020', '26515212', 'nous'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T021', '19982492073', 'mr le nonce'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T022', '94922795650110', 'diuersion'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T023', '16484', 'estat'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T024', '6595019477916120484', 'resident de neubourg'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T025', '47074965', 'a parler'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T026', '515454640265', 'opposer'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T027', '966547970012', 'des raisons'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T028', '4791917794', 'attend'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T029', '909195195417', 'du temps'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T030', '546515179112', 'prests'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T031', '4794926515', 'a dire'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T032', '24686', 'republique'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T033', '1721215', 'francoise'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T034', '492073', 'le nonce'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T035', '777647919726', 'en latin'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T036', '7291642712', 'a tous'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T037', '452193', 'les polonois'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T038', '75679212171595', 'haissee'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T039', '272', 'vm'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T040', '916691659512', 'titres'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T041', '4521988', 'les polonois'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T042', '75642651659517', 'honores'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T043', '27282', 'vm'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T044', '5054769529925464917742', 'la plenipotence'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T045', '199814920787', 'mr le nonce'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T046', '6027645294651091', 'ils voudront'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T047', '27280', 'vm'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T048', '47711464656165', 'accorder'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T049', '4954471615197791', 'le payement'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T050', '61501997769242', 'de la milice'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T051', '0212', 'ses'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T052', '70', 'je'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T053', '4716', 'ay'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T054', '7045', 'je les'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T055', '592747656729919295', 'guarantie'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T056', '6126181', 'de sa saintete'),
    ('L1_t4_323r_324r', 't4_323r_324r', 'T057', '4521980', 'les polonois'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T058', '2723', 'vm'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T059', '5024080', 'la proposition'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T060', '2651521214642991654794926595', 'nous contradire'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T061', '515454', 'opp'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T062', '0416982', 'sa faction'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T063', '20985', 'nonces'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T064', '4914109115', 'le conte'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T065', '946492249117', 'doibts'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T066', '1992769242', 'milice'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T067', '615246', 'deux'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T068', '196662921017', 'milions'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T069', '1994920787', 'mr le nonce'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T070', '10781', 'archevesque'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T071', '5929951222', 'gnesne'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T072', '4725080', 'a rome'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T073', '26181', 'sa saintete'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T074', '1193', 'cardinal'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T075', '15585', 'election'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T076', '27280', 'vm'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T077', '1994920786', 'mr le nonce'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T078', '4727287', 'a vm'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T079', '47199391154695926567', 'a mr texeira'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T080', '4991916595', 'lettre'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T081', '61147547295995', 'de change'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T082', '075021787', 'par la pologne'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T083', '6964654065615020686', 'former de la noblesse'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T084', '26511291659547695667976515', 'nostre affaire'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T085', '5054770110', 'la pension'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T086', '19649217', 'mois'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T087', '15580', 'election'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T088', '4727080', 'a varsovie'),
    ('L2_t4_325r_326r', 't4_325r_326r', 'T089', '4765597791', 'argent'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T090', '472723', 'a vm'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T091', '5021787', 'la pologne'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T092', '615246196662921012', 'deux milions'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T093', '502973', 'la lithuanie'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T094', '615099512622', 'de la bonne'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T095', '5747916595', 'quatre'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T096', '196662921012', 'milions'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T097', '27282', 'vm'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T098', '971416', 'icy'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T099', '1410916515', 'contre'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T100', '5017181', 'la france'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T101', '1410916595041693', 'contre sa faction'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T102', '20484', 'neubourg'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T103', '1968617', 'ligues'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T104', '0750171326637411585', 'par la france suede et brandembourg'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T105', '9546147627926595', 'excluire'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T106', '612746', 'deux'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T107', '44920012', 'maisons'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T108', '7721787', 'en pologne'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T109', '0015585', 'son election'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T110', '169312', 'factions'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T111', '761553', 'lelection'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T112', '0745', 'par les'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T113', '26642712', 'nous'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T114', '1017', 'ons'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T115', '6122659277074965', 'de ne rien parler'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T116', '499195195417', 'le temps'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T117', '477114646594', 'accord'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T118', '141061', 'conde'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T119', '9546146227', 'exclu'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T120', '0265402991', 'serment'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T121', '6215580', 'lelection'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T122', '6499769259156547', 'obligera'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T123', '6122', 'de ne'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T124', '0645', 'pas les'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T125', '1410147627926567', 'concluira'),
    ('L3_t4_328rv_329rv', 't4_328rv_329rv', 'T126', '6727086', 'a varsovie'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T127', '4925984', 'le royaume'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T128', '2723', 'vm'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T129', '074965', 'parler'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T130', '155246', 'eux'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T131', '6127286', 'de vm'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T132', '9019934920787', 'du mr le nonce'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T133', '26182', 'sa saintete'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T134', '0440484', 'sa volonte'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T135', '7627487', 'laffaire'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T136', '7022074906614250', 'je ne parle pas de cela'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T137', '70', 'je'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T138', '9177919565', 'tenter'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T139', '50', 'la'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T140', '4250', 'cela'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T141', '706995654716', 'je feray'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T142', '941527280', 'de vm'),
    ('L4_t4_338r_339r', 't4_338r_339r', 'T143', '546564547595919295', 'prophetie'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T144', '19481', 'lettres'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T145', '5041085', 'la chiffre'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T146', '07910991', 'partout'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T147', '502993', 'la loraine'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T148', '5476271269646591', 'plus fort'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T149', '9679', 'des au'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T150', '169317', 'factions'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T151', '615016936120484', 'de la faction de neubourg'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T152', '615014080', 'de la couronne'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T153', '475016984172315', 'a la faction francoise'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T154', '55', 'mon'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T155', '471916', 'amy'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T156', '6120486', 'de neubourg'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T157', '6127080', 'de varsovie'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T158', '2723', 'vm'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T159', '6127086', 'de varsovie'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T160', '472703', 'a varsovie'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T161', '6727286', 'a vm'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T162', '19981492073', 'mr le nonce'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T163', '27282', 'vm'),
    ('L5_t4_344rv_345rv', 't4_344rv_345rv', 'T164', '195116', 'moy'),
    ('L6_t4_316rv', 't4_316rv', 'T165', '5477011012', 'pensions'),
    ('L6_t4_316rv', 't4_316rv', 'T166', '9512142717', 'escus'),
    ('L6_t4_316rv', 't4_316rv', 'T167', '949527288', 'de vm'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T168', '4727284', 'a vm'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T169', '6727286', 'a vm'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T170', '9029982', 'du loraine'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T171', '6127286', 'de vm'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T172', '2723', 'vm'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T173', '11935246', 'cardinalux'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T174', '26080502493612663', 'sa majeste la reine de suede'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T175', '9021585', 'du pape'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T176', '26181', 'sa saintete'),
    ('L7_bis1_55r_56r', 'bis1_55r_56r', 'T177', '7615587', 'lelection'),
    ('L1_t4_323r_324r', '323r', 'L16', '659501612991', 'resident'),
    ('L1_t4_323r_324r', '323r', 'L16', '19934920787', 'mr le nonce'),
    ('L1_t4_323r_324r', '323v', 'L02', '141071276565779112', 'concurrents'),
    ('L1_t4_323r_324r', '323v', 'L04', '6402', 'ose'),
    ('L1_t4_323r_324r', '324r', 'L01', '265117', 'nos'),
    ('L1_t4_323r_324r', '324r', 'L06', '91654790976595', 'traduire'),
    ('L1_t4_323r_324r', '324r', 'L06', '777647919726', 'en latin'),
    ('L1_t4_323r_324r', '324r', 'L12', '19934920787', 'mr le nonce'),
    ('L1_t4_323r_324r', '324r', 'L13', '27282', 'vm'),
    ('L2_t4_325r_326r', '325v', 'L14', '47279702656716', 'aduiseray'),
    ('L3_t4_328rv_329rv', '328r', 'L13', '9546147627926515', 'exclurre'),
    ('L3_t4_328rv_329rv', '328v', 'L08', '146465', 'cor'),
    ('L3_t4_328rv_329rv', '328v', 'L08', '921017', 'ions'),
    ('L4_t4_338r_339r', '338r', 'L12', '420745', 'ce par les'),
    ('L4_t4_338r_339r', '339r', 'L01', '70', 'je'),
    ('L4_t4_338r_339r', '339r', 'L03', '2723', 'vm'),
    ('L5_t4_344rv_345rv', '344r', 'L19', '55', 'mon'),
    ('L5_t4_344rv_345rv', '344v', 'L04', '2723', 'vm'),
    ('L6_t4_316rv', '316r', 'L07', '49146419546195', 'le compte'),
    ('L7_bis1_55r_56r', '55r', 'L11', '402395125014084', 'pretendentes la courone'),
)

EXPECTED_LOLO_PER_LETTER: dict[str, tuple[int, int, int, float, float, float, float]] = {
    'L1_t4_323r_324r': (66, 491, 62, 0.8737, 0.0002, 0.0163, 596.07),
    'L2_t4_325r_326r': (33, 260, 41, 0.8423, 0.0006, 0.0423, 226.03),
    'L3_t4_328rv_329rv': (40, 307, 43, 0.8599, 0.0119, 0.0977, 40.63),
    'L4_t4_338r_339r': (20, 126, 21, 0.8333, 0.006, 0.1746, 35.35),
    'L5_t4_344rv_345rv': (23, 174, 15, 0.9138, 0.0146, 0.2874, 24.94),
    'L6_t4_316rv': (4, 25, 2, 0.92, 0.002, 0.12, 73.5),
    'L7_bis1_55r_56r': (11, 100, 29, 0.71, 0.0236, 0.28, 12.85),
}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return "".join(c for c in s if c.isalpha()).replace("v", "u").replace("j", "i")


def levenshtein(a: str, b: str) -> int:
    m, n = len(a), len(b)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        curr = [i] + [0] * n
        for j in range(1, n + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
        prev = curr
    return prev[n]


def parse_exact(digits_raw: str, k2: dict[str, str], k3: dict[str, str]) -> list[tuple[str, str, str]]:
    digits = re.sub(r"[^0-9]", "", digits_raw)
    n = len(digits)
    inf = 10**9
    dp: list[tuple[int, list[tuple[str, str, str]]] | None] = [None] * (n + 1)
    dp[n] = (0, [])
    for i in range(n - 1, -1, -1):
        best: tuple[int, list[tuple[str, str, str]]] = (inf, [])
        if i + 4 <= n and digits[i : i + 3] in k3 and digits[i + 3] == "3":
            nxt = dp[i + 4]
            assert nxt is not None
            cand = (nxt[0], [(digits[i : i + 4], k3[digits[i : i + 3]], "N3")] + nxt[1])
            if cand[0] < best[0]:
                best = cand
        if i + 5 <= n and digits[i : i + 3] in k3 and digits[i + 3 : i + 5] in NULL2:
            nxt = dp[i + 5]
            assert nxt is not None
            cand = (nxt[0], [(digits[i : i + 5], k3[digits[i : i + 3]], "N3")] + nxt[1])
            if cand[0] < best[0]:
                best = cand
        if (
            i + 4 <= n
            and digits[i] in "124"
            and "3" not in digits[i : i + 3]
            and "8" not in digits[i : i + 3]
            and digits[i + 3] == "3"
            and digits[i : i + 3] not in k3
        ):
            nxt = dp[i + 4]
            assert nxt is not None
            cand = (nxt[0] + 3, [(digits[i : i + 4], f"[{digits[i:i+3]}]", "N3_unk")] + nxt[1])
            if cand[0] < best[0]:
                best = cand
        if (
            i + 5 <= n
            and digits[i] in "124"
            and "3" not in digits[i : i + 3]
            and "8" not in digits[i : i + 3]
            and digits[i + 3 : i + 5] in NULL2
            and digits[i : i + 3] not in k3
        ):
            nxt = dp[i + 5]
            assert nxt is not None
            cand = (nxt[0] + 3, [(digits[i : i + 5], f"[{digits[i:i+3]}]", "N3_unk")] + nxt[1])
            if cand[0] < best[0]:
                best = cand
        if i + 2 <= n and digits[i : i + 2] in k2:
            nxt = dp[i + 2]
            assert nxt is not None
            cand = (nxt[0] + 1, [(digits[i : i + 2], k2[digits[i : i + 2]], "K2")] + nxt[1])
            if cand[0] < best[0]:
                best = cand
        if i + 3 <= n and digits[i : i + 3] in ("199", "155", "194", "272", "296", "172") and digits[i : i + 3] in k3:
            nxt = dp[i + 3]
            assert nxt is not None
            cand = (nxt[0] + 5, [(digits[i : i + 3], k3[digits[i : i + 3]], "N3_nonull")] + nxt[1])
            if cand[0] < best[0]:
                best = cand
        if i + 2 <= n and digits[i : i + 2] not in k2 and "3" not in digits[i : i + 2] and "8" not in digits[i : i + 2]:
            nxt = dp[i + 2]
            assert nxt is not None
            cand = (nxt[0] + 9, [(digits[i : i + 2], f"<{digits[i:i+2]}>", "K2_unk")] + nxt[1])
            if cand[0] < best[0]:
                best = cand
        if digits[i] == "3":
            nxt = dp[i + 1]
            assert nxt is not None
            cand = (nxt[0] + 12, [("3", "·", "NULL")] + nxt[1])
            if cand[0] < best[0]:
                best = cand
        if i + 2 <= n and digits[i : i + 2] in NULL2:
            nxt = dp[i + 2]
            assert nxt is not None
            cand = (nxt[0] + 12, [(digits[i : i + 2], "·", "NULL")] + nxt[1])
            if cand[0] < best[0]:
                best = cand
        nxt = dp[i + 1]
        assert nxt is not None
        cand = (nxt[0] + 25, [(digits[i], f"?{digits[i]}?", "ERR")] + nxt[1])
        if cand[0] < best[0]:
            best = cand
        dp[i] = best
    res = dp[0]
    assert res is not None
    toks = res[1]
    assert "".join(t[0] for t in toks) == digits, f"REPLAY MISMATCH on {digits}"
    return toks


def verify_embedded_core() -> list[str]:
    notes: list[str] = []
    assert len(CANONICAL_KEY) == EXPECTED_KEY_COUNT
    seen_codes: set[str] = set()
    k2: dict[str, str] = {}
    k3: dict[str, str] = {}
    ge2 = 0
    eq1 = 0
    for code, length, val, prov, tc, uc, tot in CANONICAL_KEY:
        assert code not in seen_codes, f"Duplicate key code {code}"
        seen_codes.add(code)
        assert tot == tc + uc and tot >= 1, f"Zero-occurrence or bad sum for {code}"
        if tot >= 2:
            ge2 += 1
        else:
            eq1 += 1
        if length == 2 and val != "NULL":
            k2[code] = val
        elif length == 3 and val != "NULL":
            k3[code] = val
    assert ge2 == EXPECTED_KEY_GE2 and eq1 == EXPECTED_KEY_EQ1
    notes.append(f"Embedded key hygiene PASS ({len(CANONICAL_KEY)} active = {ge2} >=2x + {eq1} singletons, 0 zero-occ)")

    # Verify exact digit replay and LOLO validation across all 197 audited training runs
    assert len(CANONICAL_TRAIN) == EXPECTED_TRAIN_RUNS
    by_let: dict[str, list[tuple[str, str]]] = defaultdict(list)
    letter_order: list[str] = []
    for lid, _fol, _ln, dig, exp in CANONICAL_TRAIN:
        toks = parse_exact(dig, k2, k3)
        assert "".join(t[0] for t in toks) == dig
        if lid not in by_let:
            letter_order.append(lid)
        by_let[lid].append((dig, exp))

    def codes_in_letter(runs: list[tuple[str, str]]) -> tuple[set[str], set[str]]:
        s2: set[str] = set()
        s3: set[str] = set()
        for dig, _ in runs:
            for raw, _, kind in parse_exact(dig, k2, k3):
                if kind == "K2":
                    s2.add(raw)
                elif kind in ("N3", "N3_nonull"):
                    s3.add(raw[:3])
        return s2, s3

    rng = random.Random(20261209)
    pool_c = 0
    pool_e = 0
    for held_name in letter_order:
        held_runs = by_let[held_name]
        train_2: set[str] = set()
        train_3: set[str] = set()
        for lname in letter_order:
            if lname == held_name:
                continue
            s2, s3 = codes_in_letter(by_let[lname])
            train_2 |= s2
            train_3 |= s3
        tk2 = {k: k2[k] for k in sorted(train_2) if k in k2}
        tk3 = {k: k3[k] for k in sorted(train_3) if k in k3}
        tot_c = 0
        tot_e = 0
        for dig, exp in held_runs:
            toks = parse_exact(dig, tk2, tk3)
            dec = "".join(t[1] for t in toks if t[2] in ("K2", "N3", "N3_nonull"))
            na, nb = norm(dec), norm(exp)
            tot_c += len(nb)
            tot_e += levenshtein(na, nb)
        acc_raw = max(0.0, 1.0 - tot_e / max(1, tot_c))
        acc = round(acc_raw, 4)
        pool_c += tot_c
        pool_e += tot_e

        k2k, k2v = list(tk2.keys()), list(tk2.values())
        k3k, k3v = list(tk3.keys()), list(tk3.values())
        ctrls: list[float] = []
        for _ in range(200):
            v2 = k2v[:]
            rng.shuffle(v2)
            v3 = k3v[:]
            rng.shuffle(v3)
            sk2, sk3 = dict(zip(k2k, v2)), dict(zip(k3k, v3))
            ce = 0
            for dig, exp in held_runs:
                toks = parse_exact(dig, sk2, sk3)
                dec = "".join(t[1] for t in toks if t[2] in ("K2", "N3", "N3_nonull"))
                ce += levenshtein(norm(dec), norm(exp))
            ctrls.append(max(0.0, 1.0 - ce / max(1, tot_c)))
        mean_raw = sum(ctrls) / len(ctrls)
        mc = round(mean_raw, 4)
        sc = (sum((x - mean_raw) ** 2 for x in ctrls) / len(ctrls)) ** 0.5
        z = round((acc_raw - mean_raw) / sc if sc > 0 else 99.9, 2)
        cmax = round(max(ctrls), 4)
        exp_tuple = EXPECTED_LOLO_PER_LETTER[held_name]
        assert (len(held_runs), tot_c, tot_e, acc, mc, cmax, z) == exp_tuple, (
            f"LOLO mismatch on {held_name}: got {(len(held_runs), tot_c, tot_e, acc, mc, cmax, z)} vs {exp_tuple}"
        )

    pool_acc = round(1.0 - pool_e / pool_c, 4)
    assert pool_c == EXPECTED_LOLO_CHARS and pool_e == EXPECTED_LOLO_ERRORS
    assert pool_acc == EXPECTED_LOLO_POOLED and pool_acc >= 0.85
    notes.append(
        f"Deterministic LOLO PASS: pooled={pool_acc:.4f} ({pool_c - pool_e}/{pool_c} chars, "
        f"{EXPECTED_TRAIN_RUNS} runs, 200 controls, seed=20261209; clears >=0.85 bar)"
    )
    return notes


def check_sibling_files(here: pathlib.Path) -> list[str]:
    notes: list[str] = []
    key_path = here / "key.tsv"
    tok_path = here / "tokens.tsv"
    json_path = here / "cat1169_verified.json"
    issue_path = here / "ISSUE_DRAFT_cat1169.md"
    report_path = here / "REPORT_cat1169.md"
    lic_path = here / "LICENSE"

    # LF-only check across any present packet text files
    for p in (key_path, tok_path, json_path, issue_path, report_path, lic_path, pathlib.Path(__file__)):
        if p.is_file():
            raw_b = p.read_bytes()
            assert b"\r" not in raw_b, f"CRLF detected in {p.name}"

    if not key_path.is_file():
        notes.append("Sibling packet files absent (standalone %TEMP% mode PASS)")
        return notes

    key_bytes = key_path.read_bytes()
    assert hashlib.sha256(key_bytes).hexdigest() == EXPECTED_KEY_SHA256, "key.tsv SHA-256 mismatch"
    with key_path.open("r", encoding="utf-8", newline="") as f:
        key_rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(key_rows) == EXPECTED_KEY_COUNT
    meta_map: dict[str, str] = {}
    for row, exp in zip(key_rows, CANONICAL_KEY):
        assert (
            row["code"],
            int(row["length"]),
            row["value"],
            row["provenance"],
            int(row["train_occurrences"]),
            int(row["target_occurrences"]),
            int(row["total_occurrences"]),
        ) == exp
        assert int(row["total_occurrences"]) >= 1
        meta_map[row["code"]] = row["value"]
    notes.append(f"key.tsv parity PASS ({len(key_rows)} active, 0 zero-occ, SHA-256 exact)")

    if tok_path.is_file():
        tok_bytes = tok_path.read_bytes()
        assert hashlib.sha256(tok_bytes).hexdigest() == EXPECTED_TOK_SHA256, "tokens.tsv SHA-256 mismatch"
        with tok_path.open("r", encoding="utf-8", newline="") as f:
            tok_rows = list(csv.DictReader(f, delimiter="\t"))
        train_rows = [r for r in tok_rows if r["scope"].startswith("training_")]
        target_rows = [r for r in tok_rows if r["scope"] == "target_unglossed"]
        assert len(train_rows) == EXPECTED_TRAIN_RUNS and len(target_rows) == EXPECTED_TARGET_RUNS
        train_cnt: Counter[str] = Counter()
        target_cnt: Counter[str] = Counter()
        gutter_cnt = 0
        for r in tok_rows:
            pt = r["parsed_tokens"].strip()
            if pt == "GUTTER_CLIPPED":
                gutter_cnt += 1
                continue
            raw_dig = re.sub(r"[^0-9]", "", r["raw_ink_digits"])
            toks = [(m[0], m[1].strip()) for m in TOK_RE.findall(pt)]
            assert "".join(t[0] for t in toks) == raw_dig, f"Replay mismatch seq={r['seq']}: {raw_dig}"
            ctr = train_cnt if r["scope"].startswith("training_") else target_cnt
            for code_raw, val in toks:
                if code_raw in meta_map:
                    ctr[code_raw] += 1
                    exp_v = "·" if meta_map[code_raw] == "NULL" else meta_map[code_raw]
                    assert val == exp_v, f"Value mismatch seq={r['seq']} {code_raw}: {val} != {exp_v}"
                elif len(code_raw) in (4, 5) and code_raw[:3] in meta_map:
                    ctr[code_raw[:3]] += 1
                    if code_raw[3:] in meta_map:
                        ctr[code_raw[3:]] += 1
                    assert val == meta_map[code_raw[:3]], f"Nom mismatch seq={r['seq']} {code_raw}"
        assert gutter_cnt == EXPECTED_GUTTER_RUNS
        for code, _ln, _v, _p, exp_tc, exp_uc, _exp_tot in CANONICAL_KEY:
            assert train_cnt[code] == exp_tc and target_cnt[code] == exp_uc, (
                f"Occurrence count mismatch for {code}: got ({train_cnt[code]}, {target_cnt[code]}) vs ({exp_tc}, {exp_uc})"
            )
        notes.append(
            f"tokens.tsv parity PASS ({len(tok_rows)} runs = {len(train_rows)} train + {len(target_rows)} target, "
            f"{gutter_cnt} gutter clips, 100.0% exact digit & occurrence replay)"
        )

    if json_path.is_file():
        j = json.loads(json_path.read_text(encoding="utf-8"))
        assert j["catalogue_id"] == CATALOGUE_ID
        assert j["key_hygiene"]["active_entries"] == EXPECTED_KEY_COUNT
        assert j["key_hygiene"]["zero_occurrence_entries"] == 0
        assert j["validation"]["lolo_pooled_char_acc"] == EXPECTED_LOLO_POOLED
        assert j["validation"]["lolo_clears_0_85_bar"] is True
        assert j["file_hashes_sha256"]["key.tsv"] == EXPECTED_KEY_SHA256
        assert j["file_hashes_sha256"]["tokens.tsv"] == EXPECTED_TOK_SHA256
        notes.append("cat1169_verified.json parity PASS")

    if issue_path.is_file():
        md_text = issue_path.read_text(encoding="utf-8")
        assert len(md_text) <= 65536, f"ISSUE_DRAFT exceeds 65,536 chars ({len(md_text)})"
        assert "C:\\" not in md_text and "scratch\\" not in md_text, "Local path found in ISSUE_DRAFT"
        blocks = [m.group(1) for m in re.finditer(r"```tsv\n(.*?)```", md_text, re.DOTALL)]
        assert len(blocks) >= 1, "Missing inline ```tsv block in ISSUE_DRAFT"
        assert blocks[0] == key_path.read_text(encoding="utf-8"), "Inline key.tsv block is not byte-identical to key.tsv"
        notes.append(f"ISSUE_DRAFT_cat1169.md parity PASS ({len(md_text)} chars <= 65,536, inline key.tsv byte-identical)")

    return notes


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    notes = verify_embedded_core() + check_sibling_files(here)
    for line in notes:
        print(f"[PASS] {line}")
    print(
        f"FINGERPRINT: cat{CATALOGUE_ID} | {TARGET_SLUG} | LOLO={EXPECTED_LOLO_POOLED*100:.1f}% "
        f"({EXPECTED_LOLO_CHARS - EXPECTED_LOLO_ERRORS}/{EXPECTED_LOLO_CHARS}, {EXPECTED_TRAIN_RUNS} runs) | "
        f"KEY={EXPECTED_KEY_COUNT} active ({EXPECTED_KEY_GE2}>=2x + {EXPECTED_KEY_EQ1}x1, 0 zero-occ)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
