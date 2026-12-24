#!/usr/bin/env python3
"""Deterministic stdlib-only replay script for PT/MPR/ASP/CX025/087 (cat11766).

Reproduces all intrinsic structural findings without external codebook files:
1. Exact 47-group transcription parity with cat11766_groups.tsv and JSON.
2. Last-digit (pos 4) distribution: zero occurrences of {3, 6, 9} across 43
   five-digit groups (p = 0.7^43 = 2.18e-7, chi-sq = 34.44 vs uniform).
3. Even-digit bias (32/43 = 74.4%), ending '8' dominance (13/43 = 30.2%),
   and last-2-digit '58' cluster (7/43 = 16.3%).
4. Exact repeats (77558 x2, 91518 x2, 06 x3) and shared PPP suffixes
   (558 x4, 458 x2, 518 x2, 612 x2).
5. Structural separation against sibling Legation cable CX025/086 Berna
   (id=133026), whose 34 five-digit groups exclude {2, 6} rather than {3, 6, 9},
   while cat11766 contains 6 groups ending in '2'.

MIT License: Copyright (c) 2026 Historical Cryptanalysis Contributors.
"""
from __future__ import annotations

import collections
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

GROUPS = [
    # Line 1 (9)
    "49042", "36260", "39848", "26594", "58215", "77558", "46951", "30182", "91518",
    # Line 2 (9)
    "85358", "47374", "78558", "88320", "19495", "93001", "49388", "58984", "25647",
    # Line 3 (9)
    "90381", "21282", "93434", "35315", "06", "97588", "46668", "91518", "11458",
    # Line 4 (10)
    "77558", "06", "94458", "38710", "42382", "10", "32547", "79004", "62480", "22247",
    # Line 5 (9)
    "98027", "14854", "06", "24612", "36612", "79230", "33094", "98558", "33057",
    # Line 6 (1)
    "29730",
]

# Visually inspected sibling PT/MPR/ASP/CX025/086 Berna (id=133026)
BERNA_133026_GROUPS = [
    "45888", "65435", "09627", "29", "34244", "74037", "66153", "54703", "36461",
    "30555", "41077", "81497", "95853", "32773", "25087", "14581", "06", "87705",
    "08763", "47441", "96568", "84799", "51077", "70600", "41077", "92323", "62373",
    "66153", "34425", "11167", "24834", "01581", "06824", "06", "85037", "73101", "75641",
]


def main() -> int:
    assert len(GROUPS) == 47
    g5 = [g for g in GROUPS if len(g) == 5]
    g2 = [g for g in GROUPS if len(g) == 2]
    assert len(g5) == 43
    assert len(set(g5)) == 41
    assert g2 == ["06", "06", "10", "06"]

    # TSV parity
    with (HERE / "cat11766_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 47
    for idx, (row, g) in enumerate(zip(rows, GROUPS), 1):
        assert int(row["group_idx"]) == idx
        assert row["raw_ink_group"] == g
        assert int(row["group_len"]) == len(g)
        assert row["last_digit"] == g[-1]
        assert row["last2"] == g[-2:]

    # Last-digit distribution in cat11766
    ld = collections.Counter(g[4] for g in g5)
    ld_full = {str(d): ld.get(str(d), 0) for d in range(10)}
    missing = sorted(k for k, v in ld_full.items() if v == 0)
    assert missing == ["3", "6", "9"], f"Unexpected missing digits: {missing}"
    assert ld_full["2"] == 6 and ld_full["8"] == 13
    p_missing = 0.7 ** len(g5)
    exp = len(g5) / 10.0
    chi_sq = sum((v - exp) ** 2 / exp for v in ld_full.values())
    assert abs(chi_sq - 34.44) < 0.05, f"Unexpected chi_sq: {chi_sq}"

    even_cnt = sum(1 for g in g5 if int(g[4]) % 2 == 0)
    assert even_cnt == 32

    # Repeat structure
    exact_reps = {k: v for k, v in collections.Counter(g5).items() if v > 1}
    assert exact_reps == {"77558": 2, "91518": 2}
    ppp_reps = {k: v for k, v in collections.Counter(g[2:] for g in g5).items() if v > 1}
    assert ppp_reps == {"558": 4, "458": 2, "518": 2, "612": 2}
    l2_top = collections.Counter(g[-2:] for g in g5)
    assert l2_top["58"] == 7 and l2_top["82"] == 3 and l2_top["47"] == 3

    # Sibling Berna 133026 last-digit distribution
    b5 = [g for g in BERNA_133026_GROUPS if len(g) == 5]
    assert len(b5) == 34
    bld = {str(d): collections.Counter(g[4] for g in b5).get(str(d), 0) for d in range(10)}
    b_missing = sorted(k for k, v in bld.items() if v == 0)
    assert b_missing == ["2", "6"], f"Unexpected Berna missing digits: {b_missing}"

    # Verify +3 mod 10 maps cat11766 pos 4 strictly into Berna/MNE valid set (0..9 \ {2,6})
    valid_mne = set("01345789")
    mapped = [str((int(g[4]) + 3) % 10) for g in g5]
    assert all(m in valid_mne for m in mapped)

    # JSON parity
    vj = json.loads((HERE / "cat11766_verified.json").read_text(encoding="utf-8"))
    assert vj["verdict"] == "TRAFFIC_CARD_ONLY"
    assert vj["group_counts"]["total_numeric_groups"] == 47
    assert vj["group_counts"]["five_digit_groups"] == 43
    assert vj["last_digit_comparison"]["cat11766_five_digit_counts"] == ld_full
    assert vj["last_digit_comparison"]["cat11766_missing_digits"] == ["3", "6", "9"]
    assert vj["last_digit_comparison"]["sibling_berna_133026_five_digit_counts"] == bld

    print("REPLAY OK: cat11766 (PT/MPR/ASP/CX025/087)")
    print(f"  GROUPS       : 47 total (43 x 5-digit [41 unique], 4 x 2-digit: 06x3, 10x1)")
    print(f"  POS-4 DIGITS : {ld_full} (missing {missing}, p={p_missing:.2e}, chi2={chi_sq:.2f})")
    print(f"  EVEN / '58'  : {even_cnt}/43 even ({100*even_cnt/43:.1f}%), last2='58' -> {l2_top['58']}/43")
    print(f"  PPP REPEATS  : {ppp_reps}")
    print(f"  BERNA 133026 : 34 x 5-digit, missing {b_missing} (disjoint from cat11766 pos-4='2' x6)")
    print(f"  +3 MOD 10    : 43/43 map into {{0,1,3,4,5,7,8,9}} (no full superencipherment key found)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
