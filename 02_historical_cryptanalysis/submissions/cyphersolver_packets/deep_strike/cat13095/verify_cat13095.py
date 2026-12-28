#!/usr/bin/env python3
"""Standalone, zero-dependency, read-only verifier for Catalogue #13095.

Target: Central Military Archive (CAW-WBH), Warsaw, NDWP Division II,
        I.301.8.664, part 1, PDF pp. 104-107 (archive folios 103-106;
        form nos. 87-90; Polish intercept ref. 722/I-IV).
Cable:  Sevastopol to Moscow radiogram SER no. 286 (27/12 1205, logged
        28/XII 1920 by Polish Stacja nr 11, st. szer. Dudek).
System: 1920 Soviet 6-figure additive cipher over a 29-letter Cyrillic
        alternating-columnar table (keyword МОРЕ, header indicator "more nr 3",
        alternating additives A=128732 and B=237821 mod 1,000,000, resetting
        to A on each of the 9 cipher insertions, terminal padding marker 33).
Credit: Prior screening draft by dbourdeau (23 Dec 2026 in catalogue.json);
        table rule verified 29/29 against targets/dubinushka1920 and
        targets/moskva1920.

Read-only: performs zero filesystem writes and uses Python standard library only.
Runs both in-place (with sibling TSV/JSON/Markdown byte-parity and hygiene
checks) and standalone (e.g. copied alone into an empty %TEMP% directory).
"""

from __future__ import annotations

import collections
import json
import pathlib
import re
import sys

ALPH29: str = "абвгдежзиклмнопрстуфхцчшщьыюя"
ADD_A: int = 128732
ADD_B: int = 237821

# Reference tables from targets/dubinushka1920/key.json and targets/moskva1920/key.json
REF_DUBINUSHKA: dict[str, str] = {
    "01": "д", "02": "в", "03": "п", "04": "щ", "05": "ч", "06": "о", "07": "а",
    "08": "у", "09": "г", "10": "р", "11": "ь", "12": "ц", "13": "м", "14": "к",
    "15": "б", "16": "е", "17": "с", "18": "ы", "19": "х", "20": "л", "21": "ш",
    "22": "и", "23": "ж", "24": "т", "25": "ю", "26": "я", "27": "ф", "28": "з",
    "29": "н",
}

REF_MOSKVA: dict[str, str] = {
    "01": "м", "02": "б", "03": "и", "04": "у", "05": "щ", "06": "ш", "07": "т",
    "08": "з", "09": "а", "10": "о", "11": "г", "12": "л", "13": "ф", "14": "ь",
    "15": "я", "16": "ч", "17": "р", "18": "ж", "19": "в", "20": "с", "21": "д",
    "22": "н", "23": "х", "24": "ы", "25": "ю", "26": "ц", "27": "п", "28": "е",
    "29": "к",
}

RAW_GROUPS: tuple[tuple[str, str, int, int, int, str, str, str, str, str, str], ...] = (
    ('B1.01', 'B1', 1, 104, 103, 'L06', '170351', 'A', 'clean', '', 'exact'),
    ('B1.02', 'B1', 2, 104, 103, 'L06', '398323', 'B', 'clean', '', 'encipherer spelling колосальное (single с)'),
    ('B1.03', 'B1', 3, 104, 103, 'L06', '320958', 'A', 'clean', '', 'exact'),
    ('B1.04', 'B1', 4, 104, 103, 'L06', '399325', 'B', 'clean', '', 'exact'),
    ('B1.05', 'B1', 5, 104, 103, 'L06', '290645', 'A', 'clean', '', 'exact'),
    ('B1.06', 'B1', 6, 104, 103, 'L06', '479326', 'B', 'clean', '', 'exact'),
    ('B1.07', 'B1', 7, 104, 103, 'L07', '331548', 'A', 'clean_self_corrected', '', 'clerk overwrote heavy 4 over 6 in d5'),
    ('B1.08', 'B1', 8, 104, 103, 'L07', '399247', 'B', 'clean', '', 'exact'),
    ('B1.09', 'B1', 9, 104, 103, 'L07', '279961', 'A', 'clean', '', 'exact'),
    ('B1.10', 'B1', 10, 104, 103, 'L07', '369023', 'B', 'clean', '', 'exact'),
    ('B1.11', 'B1', 11, 104, 103, 'L07', '180360', 'A', 'clean', '', 'exact'),
    ('B1.12', 'B1', 12, 104, 103, 'L07', '370648', 'B', 'clean', '', 'exact'),
    ('B1.13', 'B1', 13, 104, 103, 'L08', '421060', 'A', 'clean', '', 'exact'),
    ('B1.14', 'B1', 14, 104, 103, 'L08', '479341', 'B', 'clean', '', 'encipherer spelling взрывчетых (е for а)'),
    ('B1.15', 'B1', 15, 104, 103, 'L08', '359360', 'A', 'clean', '', 'exact'),
    ('B1.16', 'B1', 16, 104, 103, 'L08', '388536', 'B', 'clean', '', 'exact'),
    ('B1.17', 'B1', 17, 104, 103, 'L08', '180750', 'A', 'slip_valid_pair', '180760', 'bare ink crisp 5 in d5; 1-digit slip 6->5 (стж for ств in веществ)'),
    ('B2.01', 'B2', 1, 104, 103, 'L11', '411461', 'A', 'clean', '', 'exact'),
    ('B2.02', 'B2', 2, 104, 103, 'L11', '470645', 'B', 'clean', '', 'exact'),
    ('B2.03', 'B2', 3, 104, 103, 'L11', '150755', 'A', 'clean', '', 'exact'),
    ('B2.04', 'B2', 4, 104, 103, 'L11', '320636', 'B', 'clean', '', 'pre-1918 fem. pl. взрывчатыя'),
    ('B2.05', 'B2', 5, 104, 103, 'L11', '200237', 'A', 'clean', '', 'exact'),
    ('B2.06', 'B2', 6, 104, 103, 'L11', '440623', 'B', 'clean', '', 'exact'),
    ('B2.07', 'B2', 7, 105, 104, 'L01', '418959', 'A', 'clean', '', 'continuous across page break p.104->p.105'),
    ('B2.08', 'B2', 8, 105, 104, 'L01', '428035', 'B', 'clean', '', 'exact'),
    ('B2.09', 'B2', 9, 105, 104, 'L01', '149652', 'A', 'clean', '', 'exact'),
    ('B2.10', 'B2', 10, 105, 104, 'L01', '988684', 'B', 'slip_oob_pair', '288634', 'bare ink 988684; 2-digit slip d1 2->9, d5 3->8 ([75]я[63] for сяи in разлагаются и)'),
    ('B2.11', 'B2', 11, 105, 104, 'L01', '380161', 'A', 'clean', '', 'exact'),
    ('B2.12', 'B2', 12, 105, 104, 'L01', '259623', 'B', 'clean', '', 'encipherer spelling угражают (а for о)'),
    ('B2.13', 'B2', 13, 105, 104, 'L01', '220737', 'A', 'clean_self_corrected', '', 'bold 3 in d5 at right border'),
    ('B2.14', 'B2', 14, 105, 104, 'L02', '257937', 'B', 'clean', '', 'exact'),
    ('B2.15', 'B2', 15, 105, 104, 'L02', '410359', 'A', 'clean', '', 'exact'),
    ('B2.16', 'B2', 16, 105, 104, 'L02', '379450', 'B', 'clean', '', 'exact'),
    ('B2.17', 'B2', 17, 105, 104, 'L02', '151345', 'A', 'clean', '', 'exact'),
    ('B2.18', 'B2', 18, 105, 104, 'L02', '387954', 'B', 'clean_pad33', '', 'terminal 33 padding (ем[33])'),
    ('B3.01', 'B3', 1, 105, 104, 'L04', '250061', 'A', 'clean', '', 'exact'),
    ('B3.02', 'B3', 2, 105, 104, 'L04', '399836', 'B', 'clean', '', 'exact'),
    ('B3.03', 'B3', 3, 105, 104, 'L04', '191355', 'A', 'slip_valid_pair', '191345', 'bare ink 191355 at right margin; 1-digit slip d5 4->5 (хны for хни); small marginal 45 above L05 left'),
    ('B3.04', 'B3', 4, 105, 104, 'L05', '279449', 'B', 'clean_self_corrected', '', 'clerk overwrote heavy 4 in d5'),
    ('B3.05', 'B3', 5, 105, 104, 'L05', '259345', 'A', 'clean', '', 'exact'),
    ('B3.06', 'B3', 6, 105, 104, 'L05', '299125', 'B', 'slip_valid_pair', '249125', 'bare ink closed-loop 9 in d2; 1-digit slip d2 4->9 (хик for мик in химиков)'),
    ('B3.07', 'B3', 7, 105, 104, 'L05', '291565', 'A', 'clean_pad33', '', 'terminal 33 padding (ов[33])'),
    ('B4.01', 'B4', 1, 105, 104, 'L06', '411461', 'A', 'clean', '', 'exact'),
    ('B4.02', 'B4', 2, 105, 104, 'L06', '470649', 'B', 'clean', '', 'exact'),
    ('B4.03', 'B4', 3, 105, 104, 'L06', '279447', 'A', 'clean', '', 'exact'),
    ('B4.04', 'B4', 4, 105, 104, 'L06', '289849', 'B', 'clean', '', 'exact'),
    ('B5.01', 'B5', 1, 106, 105, 'L02', '290760', 'A', 'clean', '', 'exact'),
    ('B5.02', 'B5', 2, 106, 105, 'L02', '400534', 'B', 'clean', '', 'exact'),
    ('B5.03', 'B5', 3, 106, 105, 'L02', '138946', 'A', 'clean', '', 'pre-1918 gen. sg. отвозимаго'),
    ('B5.04', 'B5', 4, 106, 105, 'L02', '399435', 'B', 'clean', '', 'exact'),
    ('B5.05', 'B5', 5, 106, 105, 'L03', '390245', 'A', 'clean_self_corrected', '', 'clerk overwrote heavy 4 over 6 in d5'),
    ('B5.06', 'B5', 6, 106, 105, 'L03', '250328', 'B', 'clean', '', 'exact'),
    ('B5.07', 'B5', 7, 106, 105, 'L03', '279252', 'A', 'clean', '', 'exact'),
    ('B5.08', 'B5', 8, 106, 105, 'L03', '579252', 'SKIP', 'spurious_duplicate', '', 'stuttered duplicate of B5.07 (79252 repeated with retouched leading 5); shifts literal parity'),
    ('B5.09', 'B5', 9, 106, 105, 'L03', '518054', 'B', 'clean_pad33_after_dup_skip', '', 'bare ink 518054; under restored additive B gives 280233 = ва[33] (огнеимущества)'),
    ('B6.01', 'B6', 1, 106, 105, 'L04', '310251', 'A', 'clean', '', 'exact'),
    ('B6.02', 'B6', 2, 106, 105, 'L05', '390547', 'B', 'clean', '', 'exact'),
    ('B6.03', 'B6', 3, 106, 105, 'L05', '289048', 'A', 'clean', '', 'exact'),
    ('B6.04', 'B6', 4, 106, 105, 'L05', '529439', 'B', 'clean', '', 'exact'),
    ('B6.05', 'B6', 5, 106, 105, 'L05', '391038', 'A', 'clean', '', 'exact'),
    ('B6.06', 'B6', 6, 106, 105, 'L05', '289426', 'B', 'clean', '', 'exact'),
    ('B6.07', 'B6', 7, 106, 105, 'L05', '328970', 'A', 'slip_oob_pair', '328960', 'bare ink crossed European 7 in d5; 1-digit slip d5 6->7 (та[38] for тав in составов)'),
    ('B6.08', 'B6', 8, 106, 105, 'L06', '400634', 'B', 'clean', '', 'exact'),
    ('B6.09', 'B6', 9, 106, 105, 'L06', '248961', 'A', 'clean_self_corrected', '', 'clerk overwrote heavy 4 over 1 in d2'),
    ('B6.10', 'B6', 10, 106, 105, 'L06', '400637', 'B', 'clean', '', 'exact'),
    ('B6.11', 'B6', 11, 106, 105, 'L06', '400360', 'A', 'clean', '', 'exact'),
    ('B7.01', 'B7', 1, 106, 105, 'L07', '371647', 'A', 'clean', '', 'exact'),
    ('B7.02', 'B7', 2, 106, 105, 'L07', '510644', 'B', 'clean', '', 'unbarred 1 in d2 (confirmed vs barred 7 in B7.01)'),
    ('B7.03', 'B7', 3, 106, 105, 'L07', '268945', 'A', 'slip_valid_pair', '368945', 'bare ink baseline-tailed 2 in d1; 1-digit slip d1 3->2 (гаи for чаи in чрезвычайные)'),
    ('B7.04', 'B7', 4, 106, 105, 'L07', '500136', 'B', 'clean', '', 'exact'),
    ('B7.05', 'B7', 5, 106, 105, 'L08', '250351', 'A', 'clean', '', 'exact'),
    ('B7.06', 'B7', 6, 106, 105, 'L08', '499422', 'B', 'clean', '', 'exact'),
    ('B7.07', 'B7', 7, 106, 105, 'L08', '291145', 'A', 'clean', '', 'exact'),
    ('B7.08', 'B7', 8, 106, 105, 'L08', '3911254', 'B', 'slip_7digit', '391154', 'bare ink 7 digits 3911254; dropping extra d5 2 gives 391154 - B = 153333 = е[33][33] (expected plural я[33][33] would be 321154)'),
    ('B8.01', 'B8', 1, 107, 106, 'L02', '290158', 'A', 'clean', '', 'exact'),
    ('B8.02', 'B8', 2, 107, 106, 'L03', '388325', 'B', 'clean', '', 'exact'),
    ('B8.03', 'B8', 3, 107, 106, 'L03', '318935', 'A', 'clean', '', 'exact'),
    ('B8.04', 'B8', 4, 107, 106, 'L03', '400654', 'B', 'clean_pad33', '', 'terminal 33 padding (ов[33])'),
    ('B9.01', 'B9', 1, 107, 106, 'L08', '140396', 'A', 'slip_oob_pair', '140346', 'bare ink closed-loop 9 in d5 (distinct from open-top 4 in d2); 1-digit slip d5 4->9 (мо[64] for мог)'),
    ('B9.02', 'B9', 2, 107, 106, 'L08', '489833', 'B', 'clean', '', 'exact'),
    ('B9.03', 'B9', 3, 107, 106, 'L08', '420325', 'A', 'slip_oob_pair', '420345', 'bare ink cursive 2 in d5 (twin of d2); 1-digit slip d5 4->2 (ре[93] for рои in произойти)'),
    ('B9.04', 'B9', 4, 107, 106, 'L08', '509434', 'B', 'clean', '', 'exact'),
    ('B9.05', 'B9', 5, 107, 106, 'L08', '330037', 'A', 'clean', '', 'exact'),
    ('B9.06', 'B9', 6, 107, 106, 'L09', '440723', 'B', 'clean', '', 'exact'),
    ('B9.07', 'B9', 7, 107, 106, 'L09', '231355', 'A', 'clean_self_corrected', '', 'clerk overwrote heavy 3 over 8 in d4'),
    ('B9.08', 'B9', 8, 107, 106, 'L09', '389536', 'B', 'clean', '', 'exact'),
    ('B9.09', 'B9', 9, 107, 106, 'L09', '159352', 'A', 'slip_valid_pair', '159252', 'bare ink crisp 3 in d4; 1-digit slip d4 2->3 (дхт for дст in бедствия)'),
    ('B9.10', 'B9', 10, 107, 106, 'L09', '519129', 'B', 'clean_self_corrected', '', 'clerk overwrote heavy tall 1 over 6/0 in d4'),
    ('B9.11', 'B9', 11, 107, 106, 'L09', '181252', 'A', 'clean', '', 'exact'),
    ('B9.12', 'B9', 12, 107, 106, 'L10', '528041', 'B', 'clean', '', 'exact'),
    ('B9.13', 'B9', 13, 107, 106, 'L10', '290058', 'A', 'clean', '', 'exact'),
    ('B9.14', 'B9', 14, 107, 106, 'L10', '389126', 'B', 'clean', '', 'exact'),
    ('B9.15', 'B9', 15, 107, 106, 'L10', '369038', 'A', 'terminal_truncated_garble', '', 'bare ink 369038 -> 240306 = чдх; intercept breaks off at stop stacja nr 11 without tčk or signature'),
)

CIPHER_WORDS: tuple[tuple[str, str, str, str], ...] = (
    ('B1', 'колосальное', 'колоссальное', 'unmodified_encipherer_spelling'),
    ('B1', 'количество', 'количество', 'exact_unmodified'),
    ('B1', 'огнеприпасов', 'огнеприпасов', 'exact_unmodified'),
    ('B1', 'и', 'и', 'exact_unmodified'),
    ('B1', 'взрывчетых', 'взрывчатых', 'unmodified_encipherer_spelling'),
    ('B1', 'вещестж', 'веществ', 'damaged_slip'),
    ('B2', 'взрывчатыя', 'взрывчатыя', 'exact_unmodified'),
    ('B2', 'вещества', 'вещества', 'exact_unmodified'),
    ('B2', 'разлагают[75]я', 'разлагаются', 'damaged_slip'),
    ('B2', '[63]', 'и', 'damaged_slip'),
    ('B2', 'угражают', 'угрожают', 'unmodified_encipherer_spelling'),
    ('B2', 'самовозгоранием', 'самовозгоранием', 'exact_unmodified'),
    ('B3', 'пиротехныков', 'пиротехников', 'damaged_slip'),
    ('B3', 'и', 'и', 'exact_unmodified'),
    ('B3', 'хихиков', 'химиков', 'damaged_slip'),
    ('B4', 'взрыввеществ', 'взрыввеществ', 'exact_unmodified'),
    ('B5', 'отвозимаго', 'отвозимаго', 'exact_unmodified'),
    ('B5', 'огнеимущест[34]г[31][38][93]ь', 'огнеимущества', 'damaged_spurious_dup'),
    ('B6', 'железнодорожных', 'железнодорожных', 'exact_unmodified'),
    ('B6', 'соста[38]ов', 'составов', 'damaged_slip'),
    ('B6', 'и', 'и', 'exact_unmodified'),
    ('B6', 'паровозов', 'паровозов', 'exact_unmodified'),
    ('B7', 'чрезвыгаиные', 'чрезвычайные', 'damaged_slip'),
    ('B7', 'полномочи<3911254>', 'полномочия', 'damaged_7digit'),
    ('B8', 'огнескладов', 'огнескладов', 'exact_unmodified'),
    ('B9', 'мо[64]ут', 'могут', 'damaged_slip'),
    ('B9', 'пре[93]зоити', 'произойти', 'damaged_slip'),
    ('B9', 'страшные', 'страшные', 'exact_unmodified'),
    ('B9', 'бедхтвия', 'бедствия', 'damaged_slip'),
    ('B9', 'с', 'с', 'exact_unmodified'),
    ('B9', 'утратои', 'утратой', 'exact_unmodified'),
    ('B9', 'неисчдх', 'неисч...', 'damaged_truncated'),
)

EXPECTED_LITERAL_STREAMS: dict[str, str] = {
    "B1": "колосальноеколичествоогнеприпасовивзрывчетыхвещестж",
    "B2": "взрывчатыявеществаразлагают[75]я[63]угражаютсамовозгоранием[33]",
    "B3": "пиротехныковихихиков[33]",
    "B4": "взрыввеществ",
    "B5": "отвозимагоогнеимущест[34]г[31][38][93]ь",
    "B6": "железнодорожныхсоста[38]овипаровозов",
    "B7": "чрезвыгаиныеполномочи<3911254>",
    "B8": "огнескладов[33]",
    "B9": "мо[64]утпре[93]зоитистрашныебедхтвиясутратоинеисчдх"
}

EXPECTED_ALIGNED_STREAMS: dict[str, str] = {
    "B1": "колосальноеколичествоогнеприпасовивзрывчетыхвещестж",
    "B2": "взрывчатыявеществаразлагают[75]я[63]угражаютсамовозгоранием[33]",
    "B3": "пиротехныковихихиков[33]",
    "B4": "взрыввеществ",
    "B5": "отвозимагоогнеимущест[DUP]ва[33]",
    "B6": "железнодорожныхсоста[38]овипаровозов",
    "B7": "чрезвыгаиныеполномочи<3911254>",
    "B8": "огнескладов[33]",
    "B9": "мо[64]утпре[93]зоитистрашныебедхтвиясутратоинеисчдх"
}

EXPECTED_REPAIRED_STREAMS: dict[str, str] = {
    "B1": "колосальноеколичествоогнеприпасовивзрывчетыхвеществ",
    "B2": "взрывчатыявеществаразлагаютсяиугражаютсамовозгоранием[33]",
    "B3": "пиротехниковихимиков[33]",
    "B4": "взрыввеществ",
    "B5": "отвозимагоогнеимущества[33]",
    "B6": "железнодорожныхсоставовипаровозов",
    "B7": "чрезвычаиныеполномочие[33][33]",
    "B8": "огнескладов[33]",
    "B9": "могутпроизоитистрашныебедствиясутратоинеисчдх"
}


def build_table(keyword: str) -> tuple[list[list[str]], dict[str, str], dict[str, tuple[int, int, str]]]:
    seen: list[str] = []
    for ch in keyword.lower():
        if ch == "й":
            ch = "и"
        if ch not in seen:
            seen.append(ch)
    w = len(seen)
    for ch in ALPH29:
        if ch not in seen:
            seen.append(ch)
    rows = [seen[i : i + w] for i in range(0, len(seen), w)]
    col_order: list[tuple[int, bool]] = []
    l, r = 0, w - 1
    take_left = True
    while l <= r:
        if take_left:
            col_order.append((l, False))
            l += 1
        else:
            col_order.append((r, True))
            r -= 1
        take_left = not take_left
    pairs: dict[str, str] = {}
    grid_pos: dict[str, tuple[int, int, str]] = {}
    idx = 1
    for c, rev in col_order:
        col_rows = [ri for ri, row in enumerate(rows) if c < len(row)]
        if rev:
            col_rows = col_rows[::-1]
        for ri in col_rows:
            code = f"{idx:02d}"
            pairs[code] = rows[ri][c]
            grid_pos[code] = (ri + 1, c + 1, "up" if rev else "down")
            idx += 1
    return rows, pairs, grid_pos


def decode_group(group_str: str, additive: int, pairs: dict[str, str]) -> tuple[str, str, bool]:
    rem = (int(group_str) - additive) % 1_000_000
    s = f"{rem:06d}"
    chars: list[str] = []
    ok = True
    for p in (s[0:2], s[2:4], s[4:6]):
        if p in pairs:
            chars.append(pairs[p])
        else:
            chars.append(f"[{p}]")
            ok = False
    return s, "".join(chars), ok


def build_expected_tsvs(pairs: dict[str, str], grid_pos: dict[str, tuple[int, int, str]]) -> tuple[str, str, dict[str, int]]:
    clean_counts: collections.Counter[str] = collections.Counter()
    aligned_raw_counts: collections.Counter[str] = collections.Counter()
    literal_raw_counts: collections.Counter[str] = collections.Counter()
    status_counts: collections.Counter[str] = collections.Counter()

    lit_blocks: dict[str, list[str]] = collections.defaultdict(list)
    al_blocks: dict[str, list[str]] = collections.defaultdict(list)
    rep_blocks: dict[str, list[str]] = collections.defaultdict(list)

    grp_lines = [
        "group_id\tblock\tidx_in_block\tpdf_page\tfolio\tline\traw_ink\tliteral_additive\tliteral_remainder\tliteral_decode\taligned_additive\taligned_remainder\taligned_decode\tstatus\trepaired_group\trepaired_decode\tbare_ink_note"
    ]

    for gid, blk, idx, pno, fol, ln, raw, al_lbl, st, rep, note in RAW_GROUPS:
        status_counts[st] += 1
        lit_lbl = "A" if idx % 2 == 1 else "B"
        lit_add = ADD_A if lit_lbl == "A" else ADD_B
        if len(raw) == 6 and raw.isdigit():
            lit_rem, lit_dec, _ = decode_group(raw, lit_add, pairs)
            for p in (lit_rem[0:2], lit_rem[2:4], lit_rem[4:6]):
                if p in pairs or p == "33":
                    literal_raw_counts[p] += 1
        else:
            lit_rem, lit_dec = "NON6", f"<{raw}>"
        lit_blocks[blk].append(lit_dec)

        if al_lbl in ("A", "B"):
            al_add = ADD_A if al_lbl == "A" else ADD_B
            if len(raw) == 6 and raw.isdigit():
                al_rem, al_dec, _ = decode_group(raw, al_add, pairs)
                for p in (al_rem[0:2], al_rem[2:4], al_rem[4:6]):
                    if p in pairs or p == "33":
                        aligned_raw_counts[p] += 1
                if st.startswith("clean"):
                    for p in (al_rem[0:2], al_rem[2:4], al_rem[4:6]):
                        if p in pairs or p == "33":
                            clean_counts[p] += 1
            else:
                al_rem, al_dec = "NON6", f"<{raw}>"
            al_blocks[blk].append(al_dec)
            if rep:
                _, rep_dec, _ = decode_group(rep, al_add, pairs)
                rep_blocks[blk].append(rep_dec)
            else:
                rep_dec = ""
                rep_blocks[blk].append(al_dec)
            al_add_str = f"{al_lbl}:{al_add}"
        else:
            al_rem, al_dec, rep_dec, al_add_str = "SKIP", "[DUP]", "", "SKIP"
            al_blocks[blk].append(al_dec)

        grp_lines.append(
            "\t".join(
                str(x)
                for x in (
                    gid, blk, idx, pno, fol, ln, raw,
                    f"{lit_lbl}:{lit_add}", lit_rem, lit_dec,
                    al_add_str, al_rem, al_dec, st, rep, rep_dec, note,
                )
            )
        )

    for bname in ("B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9"):
        assert "".join(lit_blocks[bname]) == EXPECTED_LITERAL_STREAMS[bname], f"Literal mismatch on {bname}"
        assert "".join(al_blocks[bname]) == EXPECTED_ALIGNED_STREAMS[bname], f"Aligned mismatch on {bname}"
        assert "".join(rep_blocks[bname]) == EXPECTED_REPAIRED_STREAMS[bname], f"Repaired mismatch on {bname}"

    key_lines = [
        "pair\tletter\tgrid_row\tgrid_col\tread_dir\tclean_count\taligned_raw_count\tliteral_raw_count\tstatus\tnotes"
    ]
    for code in sorted(pairs.keys()):
        ch = pairs[code]
        gr, gc, rdir = grid_pos[code]
        cc = clean_counts[code]
        ac = aligned_raw_counts[code]
        lc = literal_raw_counts[code]
        if cc >= 2:
            kst = "attested_multi"
            knote = f"attested {cc}x in clean groups of Cat #13095"
        elif cc == 1:
            kst = "attested_singleton"
            knote = "attested 1x in clean groups of Cat #13095; fixed by keyword table rule"
        else:
            # Drop 0-occurrence entries (11=ф, 21=ц) from key.tsv; documented in prose/JSON
            continue
        key_lines.append(f"{code}\t{ch}\t{gr}\t{gc}\t{rdir}\t{cc}\t{ac}\t{lc}\t{kst}\t{knote}")

    key_lines.append(
        f"33\t[pad]\t0\t0\tnone\t{clean_counts['33']}\t{aligned_raw_counts['33']}\t{literal_raw_counts['33']}\tterminal_padding\tterminal single-pair null marker (B2.18, B3.07, B8.04, B5.09; doubled 3333 in repaired B7.08)"
    )

    stats = {
        "total_groups": len(RAW_GROUPS),
        "clean_literal": status_counts["clean"] + status_counts["clean_self_corrected"] + status_counts["clean_pad33"],
        "clean_aligned": status_counts["clean"] + status_counts["clean_self_corrected"] + status_counts["clean_pad33"] + status_counts["clean_pad33_after_dup_skip"],
        "key_tsv_active_letters": sum(1 for k in pairs if clean_counts[k] >= 1),
        "pairs_ge2": sum(1 for k in pairs if clean_counts[k] >= 2),
        "pairs_1x": sum(1 for k in pairs if clean_counts[k] == 1),
        "pairs_0x": sum(1 for k in pairs if clean_counts[k] == 0),
        "pad33_clean": clean_counts["33"],
        "pad33_literal": literal_raw_counts["33"],
    }
    return "\n".join(key_lines) + "\n", "\n".join(grp_lines) + "\n", stats


def check_file_hygiene(packet_dir: pathlib.Path) -> None:
    expected_files = {
        "ISSUE_DRAFT_cat13095.md",
        "LICENSE",
        "REPORT_cat13095.md",
        "cat13095_verified.json",
        "groups.tsv",
        "key.tsv",
        "verify_cat13095.py",
    }
    actual_entries = {p.name for p in packet_dir.iterdir()}
    assert actual_entries == expected_files, f"Unexpected packet entries: {sorted(actual_entries)}"

    forbidden_patterns = (
        re.compile(r"[A-Za-z]:\\"),
        re.compile(r"file:///"),
    )
    for fname in sorted(expected_files):
        raw_bytes = (packet_dir / fname).read_bytes()
        assert b"\r" not in raw_bytes, f"CR byte found in {fname}"
        text = raw_bytes.decode("utf-8")
        for idx, ch in enumerate(text):
            oc = ord(ch)
            if oc < 32 and ch not in ("\t", "\n"):
                raise AssertionError(f"ASCII control char 0x{oc:02x} at offset {idx} in {fname}")
        if fname != "verify_cat13095.py":
            for pat in forbidden_patterns:
                m = pat.search(text)
                assert m is None, f"Forbidden token {m.group(0)!r} found in {fname}"


def main() -> int:
    assert len(ALPH29) == 29
    _, dub_pairs, _ = build_table("дубинушка")
    _, msk_pairs, _ = build_table("москва")
    assert dub_pairs == REF_DUBINUSHKA, "dubinushka1920 table mismatch"
    assert msk_pairs == REF_MOSKVA, "moskva1920 table mismatch"

    _, more_pairs, more_grid_pos = build_table("море")
    assert len(more_pairs) == 29 and len(set(more_pairs.values())) == 29

    key_tsv_exp, groups_tsv_exp, stats = build_expected_tsvs(more_pairs, more_grid_pos)

    # Check exact programmatic counts
    assert stats["total_groups"] == 93
    assert stats["clean_literal"] == 80
    assert stats["clean_aligned"] == 81
    assert stats["key_tsv_active_letters"] == 27
    assert stats["pairs_ge2"] == 24
    assert stats["pairs_1x"] == 3
    assert stats["pairs_0x"] == 2
    assert stats["pad33_clean"] == 4
    assert stats["pad33_literal"] == 3

    # Verify zero 0-occurrence entries in key.tsv (27 active letters + 1 pad33 = 28 data rows)
    key_data_rows = key_tsv_exp.strip().splitlines()[1:]
    assert len(key_data_rows) == 28, f"Expected 28 data rows in key.tsv, got {len(key_data_rows)}"
    for krow in key_data_rows:
        cols = krow.split("\t")
        assert int(cols[5]) >= 1, f"Zero-occurrence row in key.tsv: {cols[0]}"

    # Verify CIPHER_WORDS literal concatenation matches EXPECTED_LITERAL_STREAMS (minus terminal [33])
    cw_by_block: dict[str, list[str]] = collections.defaultdict(list)
    for blk, raw_w, _, _ in CIPHER_WORDS:
        cw_by_block[blk].append(raw_w)
    for bname, exp_lit in EXPECTED_LITERAL_STREAMS.items():
        stripped_exp = exp_lit[:-4] if exp_lit.endswith("[33]") else exp_lit
        assert "".join(cw_by_block[bname]) == stripped_exp, f"CIPHER_WORDS mismatch on {bname}"

    word_counts = collections.Counter(w[3] for w in CIPHER_WORDS)
    assert len(CIPHER_WORDS) == 32
    assert word_counts["exact_unmodified"] == 16
    assert word_counts["unmodified_encipherer_spelling"] == 3
    assert word_counts["exact_unmodified"] + word_counts["unmodified_encipherer_spelling"] == 19

    # In-place sibling verification (skipped cleanly when run standalone in empty %TEMP%)
    here = pathlib.Path(__file__).resolve().parent
    in_place = (here / "key.tsv").is_file() and (here / "groups.tsv").is_file()
    if in_place:
        check_file_hygiene(here)
        assert (here / "key.tsv").read_bytes() == key_tsv_exp.encode("utf-8"), "key.tsv byte mismatch"
        assert (here / "groups.tsv").read_bytes() == groups_tsv_exp.encode("utf-8"), "groups.tsv byte mismatch"

        ver_json = json.loads((here / "cat13095_verified.json").read_text(encoding="utf-8"))
        assert ver_json["catalogue_id"] == 13095
        assert ver_json["cipher_system"]["pairs"] == more_pairs
        assert ver_json["counts"]["total_groups_received"] == 93
        assert ver_json["counts"]["clean_groups_literal_unmodified"] == 80
        assert ver_json["counts"]["clean_groups_aligned"] == 81
        assert ver_json["counts"]["cipher_words_total"] == 32
        assert ver_json["counts"]["cipher_words_exact_unmodified_standard_period"] == 16
        assert ver_json["counts"]["cipher_words_intact_unmodified_combined"] == 19
        assert [
            (w["block"], w["raw_word"], w["standard_word"], w["class"])
            for w in ver_json["cipher_words"]
        ] == list(CIPHER_WORDS), "JSON cipher_words mismatch"

        issue_text = (here / "ISSUE_DRAFT_cat13095.md").read_text(encoding="utf-8")
        tsv_blocks = re.findall(r"```tsv\n(.*?)\n```", issue_text, flags=re.DOTALL)
        assert len(tsv_blocks) == 2, f"Expected 2 inline TSV blocks in ISSUE_DRAFT, got {len(tsv_blocks)}"
        assert (tsv_blocks[0] + "\n").encode("utf-8") == (here / "key.tsv").read_bytes(), "Inline key.tsv byte mismatch"
        assert (tsv_blocks[1] + "\n").encode("utf-8") == (here / "groups.tsv").read_bytes(), "Inline groups.tsv byte mismatch"

        # Verify no "proof" word in public markdown deliverables
        for md_name in ("ISSUE_DRAFT_cat13095.md", "REPORT_cat13095.md"):
            md_txt = (here / md_name).read_text(encoding="utf-8")
            assert re.search(r"\bproof\b", md_txt, flags=re.IGNORECASE) is None, f"Found 'proof' in {md_name}"

        mode = "in-place (all sibling byte-parity & hygiene checks passed)"
    else:
        mode = "standalone"

    print(f"Cat #13095 verification OK [{mode}]")
    print(f"  Reference parity: dubinushka1920 (29/29), moskva1920 (29/29)")
    print(f"  Groups: {stats['total_groups']} received | {stats['clean_literal']}/93 literal clean (86.0%) | {stats['clean_aligned']}/93 aligned clean (87.1%)")
    print(f"  Table pairs (МОРЕ): key.tsv={stats['key_tsv_active_letters']} active ({stats['pairs_ge2']} >=2x + {stats['pairs_1x']} singletons, 0 unused) + pad 33 ({stats['pad33_clean']}x clean, {stats['pad33_literal']}x literal); {stats['pairs_0x']} rule-fixed unattested (11=ф, 21=ц) omitted from key.tsv")
    print(f"  Whole cipher words: 16/32 (50.0%) exact unmodified standard/period | 19/32 (59.4%) unmodified incl. 3 encipherer spellings | 13/32 damaged/truncated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
