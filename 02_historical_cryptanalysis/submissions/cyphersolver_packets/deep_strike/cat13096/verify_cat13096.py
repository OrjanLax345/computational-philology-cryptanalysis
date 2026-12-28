#!/usr/bin/env python3
"""Standalone read-only stdlib verifier for Catalogue #13096 (Sevastopol -> Moscow, 3 Jan 1921, СНАРЯД).

Runs both in-place (verifying sibling key.tsv, groups.tsv, cat13096_verified.json, and
byte-identical inline <details> TSV blocks in ISSUE_DRAFT_cat13096.md) and standalone
when copied into an empty temporary directory with no sibling files. Performs zero file writes.

Usage:
    python -W error -B verify_cat13096.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
A = 128732
B = 237821

EXPECTED_KEY_TSV_SHA256 = 'a1725086b45b28e57c9faeb889d77c7ab4c2afa84deb616d75642cdf03224fa9'
EXPECTED_GROUPS_TSV_SHA256 = 'ec6de9634ba9bc20e23741382a99064d8123f7cff00e56881071d09b0164d8ed'

EMBEDDED_KEY_TSV = 'pair\tletter\traw_count\tgrid_row\tgrid_col\tstatus\tnote\n01\tс\t6\t1\t1\tattested_ge2\tin-range letter pair in raw stream\n03\tи\t12\t3\t1\tattested_ge2\tin-range letter pair in raw stream\n04\tт\t5\t4\t1\tattested_ge2\tin-range letter pair in raw stream\n07\tп\t5\t3\t6\tattested_ge2\tin-range letter pair in raw stream\n08\tз\t2\t2\t6\tattested_ge2\tin-range letter pair in raw stream\n09\tд\t2\t1\t6\tattested_ge2\tin-range letter pair in raw stream\n10\tн\t5\t1\t2\tattested_ge2\tin-range letter pair in raw stream\n11\tв\t6\t2\t2\tattested_ge2\tin-range letter pair in raw stream\n12\tк\t4\t3\t2\tattested_ge2\tin-range letter pair in raw stream\n17\tо\t5\t3\t5\tattested_ge2\tin-range letter pair in raw stream\n18\tж\t1\t2\t5\tsingleton_1x\toccurs only inside bare-ink transposition slip B3.5 (210561)\n20\tа\t5\t1\t3\tattested_ge2\tin-range letter pair in raw stream\n22\tл\t4\t3\t3\tattested_ge2\tin-range letter pair in raw stream\n25\tы\t1\t5\t4\tsingleton_1x\tgenuine letter in B5.3 (активных)\n26\tх\t1\t4\t4\tsingleton_1x\tgenuine letter in B5.3 (активных)\n28\tе\t9\t2\t4\tattested_ge2\tin-range letter pair in raw stream\n29\tр\t4\t1\t4\tattested_ge2\tin-range letter pair in raw stream\n'
EMBEDDED_GROUPS_TSV = "group_id\tinsertion\tpage\tline\traw_cipher\tadditive_id\tadditive\traw_diff_mod1e6\traw_pairs\traw_plaintext\tin_range_all\tfiller_rule\teditorial_note\nB1.1\t1\tp65\tL04\t238860\tA\t128732\t110128\t11 01 28\tвсе\tY\tnone\t\nB1.2\t1\tp65\tL04\t347925\tB\t237821\t110104\t11 01 04\tвст\tY\tnone\tEncipherer omitted 'а' in 'в Сев[а]ст[опо]ле'\nB1.3\t1\tp65\tL04\t299679\tA\t128732\t170947\t17 09 47\tод[47]\tN\tnone\tOut-of-range pair 47; bare ink crisp 299679; expected 'опо' = 170717+A = 299449 (same-col 09:д vs 07:п and 7 for 4)\nB1.4\t1\tp65\tL04\t460633\tB\t237821\t222812\t22 28 [33:filler]\tле\tY\tliteral_33_end_filler\tEnd-of-insertion literal '33' two-digit filler (4606-2378=2228='ле' + '33'; naive 6d subtraction gives spurious 'к' from 33-21=12)\nB2.1\t2\tp65\tL05\t201569\tA\t128732\t072837\t07 28 37\tпе[37]\tN\tnone\tOut-of-range pair 37; bare ink crisp 201569; 1-digit slip for 201561 -> 072829 ('пер')\nB2.2\t2\tp65\tL05\t519022\tB\t237821\t281201\t28 12 01\tекс\tY\tnone\tPhonetic 'екс' in 'пе[р]ексилина' (matches B4.3 independently)\nB2.3\t2\tp65\tL05\t160935\tA\t128732\t032203\t03 22 03\tили\tY\tnone\t\nB2.4\t2\tp65\tL05\t339833\tB\t237821\t102012\t10 20 [33:filler]\tна\tY\tliteral_33_end_filler\tEnd-of-insertion literal '33' two-digit filler (3398-2378=1020='на' + '33'; naive 6d subtraction gives spurious 'к' from 33-21=12)\nB3.1\t3\tp65\tL08\t299452\tA\t128732\t170720\t17 07 20\tопа\tY\tnone\tClerk-corrected bare ink '9' overwritten over '4' (299452 -> 'опа'; underlying 249452 -> 120720 'кпа')\nB3.2\t3\tp65\tL08\t248838\tB\t237821\t011017\t01 10 17\tсно\tY\tnone\t\nB3.3\t3\tp65\tL08\t939135\tA\t128732\t810403\t81 04 03\t[81]ти\tN\tnone\tOut-of-range pair 81; bare ink crisp 939135; 1-digit slip (9 for 1) for 139135 -> 010403 ('сти')\nB3.4\t3\tp65\tL08\t310724\tB\t237821\t072903\t07 29 03\tпри\tY\tnone\tExact unmodified whole cipher word 'при'\nB3.5\t3\tp65\tL08\t210561\tA\t128732\t081829\t08 18 29\tзжр\tY\tnone\tIn-range bare-ink adjacent-digit transposition (10 for 01) of 201561 -> 072829 ('пер')\nB3.6\t3\tp65\tL08\t518938\tB\t237821\t281117\t28 11 17\tево\tY\tnone\t\nB4.1\t3\tp65\tL09\t209960\tA\t128732\t081228\t08 12 28\tзке\tY\tnone\t\nB4.2\t3\tp65\tL09\t308150\tB\t237821\t070329\t07 03 29\tпир\tY\tnone\t\nB4.3\t3\tp65\tL09\t409933\tA\t128732\t281201\t28 12 01\tекс\tY\tnone\tInternal group (not end filler): 33-32=01='с'; phonetic 'екс' in 'пирекселина'\nB4.4\t3\tp65\tL09\t520024\tB\t237821\t282203\t28 22 03\tели\tY\tnone\t\nB4.5\t3\tp65\tL09\t23073\tA\t128732\tN/A (5-digit)\t10 20 [3:trunc_filler]\tна\t5d\ttruncated_33_end_filler\t5-digit truncated end group (followed by period): 2307-1287=1020='на' + truncated literal '3[3]' filler (23073[3])\nB5.1\t4\tp65\tL12\t329936\tA\t128732\t201204\t20 12 04\tакт\tY\tnone\tResets to A after odd-length Insertion 3 (11 groups ending on A)\nB5.2\t4\tp65\tL12\t268931\tB\t237821\t031110\t03 11 10\tивн\tY\tnone\t\nB5.3\t4\tp65\tL12\t381341\tA\t128732\t252609\t25 26 09\tыхд\tY\tnone\t\nB6.1\t4\tp66\tL01\t518122\tB\t237821\t280301\t28 03 01\tеис\tY\tnone\t\nB6.2\t4\tp66\tL01\t169835\tA\t128732\t041103\t04 11 03\tтви\tY\tnone\t\nB6.3\t4\tp66\tL01\t268550\tB\t237821\t030729\t03 07 29\tипр\tY\tnone\t\nB6.4\t4\tp66\tL01\t299135\tA\t128732\t170403\t17 04 03\tоти\tY\tnone\t\nB6.5\t4\tp66\tL01\t348824\tB\t237821\t111003\t11 10 03\tвни\tY\tnone\t\nB6.6\t4\tp66\tL01\t350783\tA\t128732\t222051\t22 20 51\tла[51]\tN\tnone\tOut-of-range pair 51; bare ink crisp 350783; expected 'ка'+filler '33' = 1220+1287+'33' = 250733 (adjacent table cell 22:л for 12:к + 8 for 3)\n"
EMBEDDED_RAW_GROUPS = json.loads('[["B1.1", 1, "p65", "L04", "238860", "A", 128732, false], ["B1.2", 1, "p65", "L04", "347925", "B", 237821, false], ["B1.3", 1, "p65", "L04", "299679", "A", 128732, false], ["B1.4", 1, "p65", "L04", "460633", "B", 237821, true], ["B2.1", 2, "p65", "L05", "201569", "A", 128732, false], ["B2.2", 2, "p65", "L05", "519022", "B", 237821, false], ["B2.3", 2, "p65", "L05", "160935", "A", 128732, false], ["B2.4", 2, "p65", "L05", "339833", "B", 237821, true], ["B3.1", 3, "p65", "L08", "299452", "A", 128732, false], ["B3.2", 3, "p65", "L08", "248838", "B", 237821, false], ["B3.3", 3, "p65", "L08", "939135", "A", 128732, false], ["B3.4", 3, "p65", "L08", "310724", "B", 237821, false], ["B3.5", 3, "p65", "L08", "210561", "A", 128732, false], ["B3.6", 3, "p65", "L08", "518938", "B", 237821, false], ["B4.1", 3, "p65", "L09", "209960", "A", 128732, false], ["B4.2", 3, "p65", "L09", "308150", "B", 237821, false], ["B4.3", 3, "p65", "L09", "409933", "A", 128732, false], ["B4.4", 3, "p65", "L09", "520024", "B", 237821, false], ["B4.5", 3, "p65", "L09", "23073", "A", 128732, true], ["B5.1", 4, "p65", "L12", "329936", "A", 128732, false], ["B5.2", 4, "p65", "L12", "268931", "B", 237821, false], ["B5.3", 4, "p65", "L12", "381341", "A", 128732, false], ["B6.1", 4, "p66", "L01", "518122", "B", 237821, false], ["B6.2", 4, "p66", "L01", "169835", "A", 128732, false], ["B6.3", 4, "p66", "L01", "268550", "B", 237821, false], ["B6.4", 4, "p66", "L01", "299135", "A", 128732, false], ["B6.5", 4, "p66", "L01", "348824", "B", 237821, false], ["B6.6", 4, "p66", "L01", "350783", "A", 128732, false]]')
EMBEDDED_INS_RAW = {1: 'всевстод[47]ле', 2: 'пе[37]ексилина', 3: 'опасно[81]типризжревозкепирекселина', 4: 'активныхдеиствиипротивнила[51]'}

# Authentic Polish cipher bureau 29-letter Cyrillic order (ь before ы)
ALPH29 = "абвгдежзиклмнопрстуфхцчшщьыюя"

# Reference tables from targets/dubinushka1920 and targets/moskva1920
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

RU_FREQ = {
    "о": 0.1098, "е": 0.0848, "а": 0.0800, "и": 0.0856, "н": 0.0670, "т": 0.0632,
    "с": 0.0547, "р": 0.0475, "в": 0.0453, "л": 0.0434, "к": 0.0349, "м": 0.0320,
    "д": 0.0298, "п": 0.0280, "у": 0.0262, "я": 0.0200, "ы": 0.0190, "ь": 0.0174,
    "г": 0.0169, "з": 0.0164, "б": 0.0159, "ч": 0.0145, "х": 0.0097, "ж": 0.0094,
    "ш": 0.0072, "ю": 0.0064, "ц": 0.0049, "щ": 0.0036, "ф": 0.0027,
}


def build_table(keyword: str) -> tuple[dict[str, str], dict[str, tuple[int, int]]]:
    assert len(ALPH29) == 29
    alpha = list(ALPH29)
    seen: list[str] = []
    for ch in keyword.lower():
        ch = "и" if ch == "й" else ch
        if ch in alpha and ch not in seen:
            seen.append(ch)
    seq = seen + [c for c in alpha if c not in seen]
    cols = len(seen)
    rows = [seq[i : i + cols] for i in range(0, len(seq), cols)]
    table: dict[str, str] = {}
    coords: dict[str, tuple[int, int]] = {}
    idx = 1
    left, right = 0, cols - 1
    while left <= right:
        for ri in range(len(rows)):
            if left < len(rows[ri]):
                p = f"{idx:02d}"
                table[p] = rows[ri][left]
                coords[p] = (ri + 1, left + 1)
                idx += 1
        left += 1
        if left <= right:
            for ri in range(len(rows) - 1, -1, -1):
                if right < len(rows[ri]):
                    p = f"{idx:02d}"
                    table[p] = rows[ri][right]
                    coords[p] = (ri + 1, right + 1)
                    idx += 1
            right -= 1
    return table, coords


def load_tsv(filename: str, embedded: str, expected_sha: str) -> tuple[str, str]:
    fp = ROOT / filename
    if fp.is_file():
        raw_bytes = fp.read_bytes()
        assert b"\r" not in raw_bytes, f"CR byte found in {filename}"
        src = f"sibling {filename}"
    else:
        raw_bytes = embedded.encode("utf-8")
        src = f"embedded {filename}"
    sha = hashlib.sha256(raw_bytes).hexdigest()
    assert sha == expected_sha, f"{filename} SHA-256 mismatch: {sha} != {expected_sha}"
    return raw_bytes.decode("utf-8"), src


def main() -> int:
    dub_table, _ = build_table("дубинушка")
    msk_table, _ = build_table("москва")
    assert dub_table == REF_DUBINUSHKA, "dubinushka1920 29/29 table parity mismatch"
    assert msk_table == REF_MOSKVA, "moskva1920 29/29 table parity mismatch"

    table, coords = build_table("снаряд")
    assert len(table) == 29 and len(set(table.values())) == 29
    assert table["24"] == "ь" and table["25"] == "ы"

    key_text, key_src = load_tsv("key.tsv", EMBEDDED_KEY_TSV, EXPECTED_KEY_TSV_SHA256)
    grp_text, grp_src = load_tsv("groups.tsv", EMBEDDED_GROUPS_TSV, EXPECTED_GROUPS_TSV_SHA256)

    key_rows = list(csv.DictReader(key_text.splitlines(), delimiter="\t"))
    grp_rows = list(csv.DictReader(grp_text.splitlines(), delimiter="\t"))
    assert len(key_rows) == 17, f"Expected 17 active key entries, got {len(key_rows)}"
    assert len(grp_rows) == 28, f"Expected 28 groups, got {len(grp_rows)}"

    # Verify key.tsv entries match deterministic СНАРЯД grid
    key_counts_expected: dict[str, int] = {}
    for r in key_rows:
        p = r["pair"]
        assert table[p] == r["letter"], f"Letter mismatch for {p}"
        assert coords[p] == (int(r["grid_row"]), int(r["grid_col"])), f"Coord mismatch for {p}"
        cnt = int(r["raw_count"])
        assert cnt >= 1, f"Zero-occurrence key entry: {p}"
        key_counts_expected[p] = cnt

    # Decode all 28 groups and verify parity with groups.tsv + forward re-encryption
    obs_counts: Counter[str] = Counter()
    obs_pairs_stream: list[str] = []
    valid_6d = 0
    inrange_6d = 0
    ins_pt: dict[int, list[str]] = {1: [], 2: [], 3: [], 4: []}
    prev_ins = 0
    step_in_ins = 0

    for raw_meta, gr in zip(EMBEDDED_RAW_GROUPS, grp_rows):
        gid, ins, pg, ln, raw, aid, aval, f33 = raw_meta
        assert gr["group_id"] == gid and int(gr["insertion"]) == ins
        assert gr["page"] == pg and gr["line"] == ln and gr["raw_cipher"] == raw
        if ins != prev_ins:
            step_in_ins = 0
            prev_ins = ins
        expected_aid = "A" if step_in_ins % 2 == 0 else "B"
        expected_aval = A if expected_aid == "A" else B
        assert aid == expected_aid and aval == expected_aval
        assert gr["additive_id"] == aid and int(gr["additive"]) == aval
        step_in_ins += 1

        aval_s = f"{aval:06d}"
        if len(raw) == 6:
            diff_int = (int(raw) - aval) % 1000000
            assert (diff_int + aval) % 1000000 == int(raw)
            diff_s = f"{diff_int:06d}"
            assert gr["raw_diff_mod1e6"] == diff_s
            p_naive = [diff_s[0:2], diff_s[2:4], diff_s[4:6]]
            ok_flags = [p in table for p in p_naive]
            inrange_6d += sum(ok_flags)
            if all(ok_flags):
                valid_6d += 1
            if f33 and raw.endswith("33"):
                d4 = f"{(int(raw[:4]) - int(aval_s[:4])) % 10000:04d}"
                assert f"{(int(d4) + int(aval_s[:4])) % 10000:04d}33" == raw
                lp = [d4[0:2], d4[2:4]]
            else:
                lp = p_naive
        else:
            assert raw == "23073" and f33
            d4 = f"{(int(raw[:4]) - int(aval_s[:4])) % 10000:04d}"
            assert f"{(int(d4) + int(aval_s[:4])) % 10000:04d}3" == raw
            lp = [d4[0:2], d4[2:4]]

        pt = "".join(table.get(p, f"[{p}]") for p in lp)
        assert gr["raw_plaintext"] == pt, f"PT mismatch on {gid}: {gr['raw_plaintext']} != {pt}"
        ins_pt[ins].append(pt)
        for p in lp:
            if p in table:
                obs_counts[p] += 1
                obs_pairs_stream.append(p)

    assert dict(obs_counts) == key_counts_expected, "Observed pair counts mismatch key.tsv"
    ge2 = sum(1 for v in obs_counts.values() if v >= 2)
    eq1 = sum(1 for v in obs_counts.values() if v == 1)
    assert len(obs_counts) == 17 and ge2 == 14 and eq1 == 3 and sum(obs_counts.values()) == 77
    assert valid_6d == 23 and inrange_6d == 77

    ins_joined = {k: "".join(v) for k, v in ins_pt.items()}
    assert ins_joined == EMBEDDED_INS_RAW, f"Insertion decode mismatch: {ins_joined}"

    # Verify all 4 exact unmodified received whole cipher words in clean groups (в, при, активных, деиствии)
    assert ins_joined[1].startswith("в")
    assert "при" in ins_joined[3] and grp_rows[11]["raw_plaintext"] == "при"
    assert ins_joined[4].startswith("активных") and grp_rows[21]["raw_plaintext"] == "ыхд"
    assert "активныхдеиствии" in ins_joined[4]

    # Sensitivity check for overwritten B3.1 (underlying 249452 -> 120720 'кпа', still 23/27 valid)
    b31_alt = f"{(249452 - A) % 1000000:06d}"
    assert all(b31_alt[i : i + 2] in table for i in (0, 2, 4))

    # Continuous-phase (no-reset) ablation check
    phase = 0
    v_noreset = v_ins4_noreset = 0
    for _, ins, _, _, raw, _, _, _ in EMBEDDED_RAW_GROUPS:
        if len(raw) == 6:
            d = (int(raw) - (A if phase % 2 == 0 else B)) % 1000000
            if all(1 <= x <= 29 for x in (d // 10000, (d // 100) % 100, d % 100)):
                v_noreset += 1
                if ins == 4:
                    v_ins4_noreset += 1
        phase += 1
    assert v_noreset == 17 and v_ins4_noreset == 2

    # Analytical binomial checks
    p_grp = (29 / 100) ** 3
    pval_grp = sum(math.comb(27, k) * (p_grp ** k) * ((1 - p_grp) ** (27 - k)) for k in range(valid_6d, 28))
    pval_pair = sum(math.comb(81, k) * (0.29 ** k) * (0.71 ** (81 - k)) for k in range(inrange_6d, 82))
    assert pval_grp < 1e-30 and pval_pair < 1e-30

    # Live Monte Carlo 1: 10,000 random (A, B) additive pairs
    rng1 = random.Random(13096)
    six_grps = [(int(r[4]), r[5]) for r in EMBEDDED_RAW_GROUPS if len(r[4]) == 6]
    max_rv = max_rp = ge_rv = ge_rp = 0
    for _ in range(10000):
        rA, rB = rng1.randrange(1000000), rng1.randrange(1000000)
        v = ip = 0
        for g, aid in six_grps:
            d = (g - (rA if aid == "A" else rB)) % 1000000
            p1, p2, p3 = d // 10000, (d // 100) % 100, d % 100
            o1, o2, o3 = 1 <= p1 <= 29, 1 <= p2 <= 29, 1 <= p3 <= 29
            ip += o1 + o2 + o3
            if o1 and o2 and o3:
                v += 1
        if v > max_rv:
            max_rv = v
        if ip > max_rp:
            max_rp = ip
        if v >= valid_6d:
            ge_rv += 1
        if ip >= inrange_6d:
            ge_rp += 1
    assert ge_rv == 0 and ge_rp == 0

    # Live Monte Carlo 2: 10,000 random 29-letter table permutations (Russian unigram LL)
    s_tot = sum(RU_FREQ.values())
    ru_logp = {k: math.log(v / s_tot) for k, v in RU_FREQ.items()}
    keys_29 = sorted(table.keys())
    vals_29 = [table[k] for k in keys_29]
    real_ll = sum(ru_logp[table[p]] for p in obs_pairs_stream) / len(obs_pairs_stream)
    rng2 = random.Random(13097)
    null_lls = []
    for _ in range(10000):
        perm = list(vals_29)
        rng2.shuffle(perm)
        pmap = dict(zip(keys_29, perm))
        null_lls.append(sum(ru_logp[pmap[p]] for p in obs_pairs_stream) / len(obs_pairs_stream))
    mean_ll = sum(null_lls) / len(null_lls)
    sd_ll = math.sqrt(sum((x - mean_ll) ** 2 for x in null_lls) / len(null_lls))
    z_ll = (real_ll - mean_ll) / sd_ll
    ge_ll = sum(1 for x in null_lls if x >= real_ll - 1e-12)
    assert ge_ll == 0 and z_ll > 3.5

    print("[OK] Reference table parity verified: dubinushka1920 (29/29), moskva1920 (29/29)")
    print(f"[OK] {key_src} verified (17 active = 14 >=2x + 3 singletons, 0 unused, SHA-256 {EXPECTED_KEY_TSV_SHA256[:16]}...)")
    print(f"[OK] {grp_src} verified (28 groups = 27 six-figure + 1 five-figure 23073, SHA-256 {EXPECTED_GROUPS_TSV_SHA256[:16]}...)")
    print(f"[OK] Valid 6d groups: {valid_6d}/27 (85.2%, p={pval_grp:.3e}) | In-range 6d pairs: {inrange_6d}/81 (95.1%, p={pval_pair:.3e})")
    print(f"[OK] Insertion reset ablation: reset=23/27 (Ins4 8/9) vs no-reset={v_noreset}/27 (Ins4 {v_ins4_noreset}/9)")
    print(f"[OK] MC random additives (N=10000): max valid={max_rv}/27 ({ge_rv}/10000), max pairs={max_rp}/81 ({ge_rp}/10000)")
    print(f"[OK] MC random 29-letter tables (N=10000): real={real_ll:.4f}, null={mean_ll:.4f} +/- {sd_ll:.4f}, z={z_ll:+.2f} ({ge_ll}/10000)")

    # In-place sibling JSON & ISSUE_DRAFT inline byte-parity checks
    jp = ROOT / "cat13096_verified.json"
    if jp.is_file():
        jraw = jp.read_bytes()
        assert b"\r" not in jraw, "CR byte found in cat13096_verified.json"
        jdata = json.loads(jraw.decode("utf-8"))
        assert jdata["catalogue_id"] == 13096
        assert jdata["cipher_system"]["full_29_letter_table"] == table
        assert jdata["key_attestation"]["key_tsv_sha256"] == EXPECTED_KEY_TSV_SHA256
        assert jdata["key_attestation"]["groups_tsv_sha256"] == EXPECTED_GROUPS_TSV_SHA256
        assert jdata["key_attestation"]["counts_filler_aware"] == dict(sorted(obs_counts.items()))
        for entry in jdata["group_summary"]["insertions"]:
            assert entry["raw_decode"] == ins_joined[entry["insertion"]]
        print("[OK] Sibling cat13096_verified.json parity verified.")

    ip = ROOT / "ISSUE_DRAFT_cat13096.md"
    if ip.is_file():
        iraw = ip.read_bytes()
        assert b"\r" not in iraw, "CR byte found in ISSUE_DRAFT_cat13096.md"
        itxt = iraw.decode("utf-8")
        key_block = "```tsv\n" + key_text + "```"
        grp_block = "```tsv\n" + grp_text + "```"
        assert key_block in itxt, "Inline key.tsv block in ISSUE_DRAFT_cat13096.md is not byte-identical!"
        assert grp_block in itxt, "Inline groups.tsv block in ISSUE_DRAFT_cat13096.md is not byte-identical!"
        print("[OK] Sibling ISSUE_DRAFT_cat13096.md byte-identical inline <details> TSV blocks verified.")

    print("Raw bare-ink insertion decodes:")
    for ins_no in (1, 2, 3, 4):
        print(f"  Ins {ins_no}: {ins_joined[ins_no]}")
    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
