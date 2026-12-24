#!/usr/bin/env python3
"""Deterministic stdlib-only replay script for Catalogue #6185 (TRAFFIC_CARD_ONLY).

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import collections
import json
import math

GROUPS = [
    "52294", "72386",
    "71936", "83730", "54573",
    "43346", "11358",
    "22082", "21199", "13759",
    "24331", "31419", "32866",
    "26350", "54174", "71437",
    "56717", "46134", "54961",
    "24726",
    "36101", "95718", "81641",
    "46132", "04613", "75414",
    "85443", "11034", "12147",
    "84596", "74962", "15832",
    "21154", "54574",
]

SUFFIX_S_GROUPS = ["13759", "24331", "74962"]


def run_stats() -> dict:
    n = len(GROUPS)
    assert n == 34
    digit_counts = []
    chi2_by_pos = []
    for pos in range(5):
        c = collections.Counter(int(g[pos]) for g in GROUPS)
        arr = [c[d] for d in range(10)]
        digit_counts.append(arr)
        exp = n / 10.0
        chi2_by_pos.append(round(sum((v - exp) ** 2 / exp for v in arr), 4))

    d1_in_1_6 = sum(1 for g in GROUPS if g[1] in "123456")
    p_d1_raw = 0.6 ** n
    p_d1_bonf_1050 = min(1.0, p_d1_raw * 5 * math.comb(10, 6))

    d1d2d3_mod3 = collections.Counter((int(g[1]) + int(g[2]) + int(g[3])) % 3 for g in GROUPS)
    k_123 = d1d2d3_mod3[1]
    p_123_raw = sum(math.comb(n, j) * (1 / 3) ** j * (2 / 3) ** (n - j) for j in range(k_123, n + 1))

    d0d2d4_mod3 = collections.Counter((int(g[0]) + int(g[2]) + int(g[4])) % 3 for g in GROUPS)

    sub4 = collections.defaultdict(list)
    for g in GROUPS:
        sub4[g[:4]].append(g)
        sub4[g[1:]].append(g)
    sub4_clusters = {k: v for k, v in sorted(sub4.items()) if len(v) >= 2}

    pref3 = collections.defaultdict(list)
    for g in GROUPS:
        pref3[g[:3]].append(g)
    pref3_clusters = {k: v for k, v in sorted(pref3.items()) if len(v) >= 2}

    return {
        "total_occurrences": n,
        "total_distinct": len(set(GROUPS)),
        "min_group": min(GROUPS),
        "max_group": max(GROUPS),
        "suffix_s_count": len(SUFFIX_S_GROUPS),
        "digit_counts_by_pos": digit_counts,
        "chi2_by_pos": chi2_by_pos,
        "d0_missing": [str(d) for d in range(10) if digit_counts[0][d] == 0],
        "d1_missing": [str(d) for d in range(10) if digit_counts[1][d] == 0],
        "d4_missing": [str(d) for d in range(10) if digit_counts[4][d] == 0],
        "d1_in_1_6_count": d1_in_1_6,
        "d1_in_1_6_p_raw": float(f"{p_d1_raw:.6e}"),
        "d1_in_1_6_p_bonf_1050": float(f"{p_d1_bonf_1050:.6e}"),
        "d1d2d3_mod3": {str(k): d1d2d3_mod3[k] for k in range(3)},
        "d1d2d3_mod3_eq1_p_raw": float(f"{p_123_raw:.6e}"),
        "d0d2d4_mod3": {str(k): d0d2d4_mod3[k] for k in range(3)},
        "sub4_clusters": sub4_clusters,
        "pref3_clusters": pref3_clusters,
        "zeros_in_d0": digit_counts[0][0],
        "sole_d0_zero_group": "04613",
    }


if __name__ == "__main__":
    print(json.dumps(run_stats(), indent=2))
