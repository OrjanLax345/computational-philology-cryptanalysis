#!/usr/bin/env python3
"""Deterministic stdlib-only structural cryptanalysis replay for cat4538.

FMSMB / Casa Comum, Fundo Afonso Costa, Cota 07218.135
(http://hdl.handle.net/11002/fms_dc_45276), Paris, 27 March 1921.
Afonso Costa -> Maria Emilia (daughter).

Verdict: TRAFFIC_CARD_ONLY (underlying codebook absent; strong interleaved
mod-3 structural law discovered across both independent coded blocks).
"""
from __future__ import annotations

import itertools
import json
import math
from collections import Counter

BLOCK_A_OCC = [
    "19445", "85921", "44563", "85921", "80855",
    "19445", "85921", "30547", "42526", "85921",
    "71632", "36507", "51262", "86081", "93544",
    "71632", "36507", "51262", "86081", "93544",
]

BLOCK_B_OCC = [
    "52736", "75757", "32673", "59812", "62689",
    "44104", "61758", "11432", "52617", "60261",
    "55888", "67943", "42912", "66465", "52232",
    "80773", "58403", "52585", "43589", "31291",
    "95128", "84914",
]


def binom_ge(n: int, p: float, k: int) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def run_stats() -> dict:
    uniq_a = sorted(set(BLOCK_A_OCC))
    uniq_b = sorted(set(BLOCK_B_OCC))
    overlap = sorted(set(uniq_a) & set(uniq_b))
    all_g = sorted(set(uniq_a + uniq_b))
    n = len(all_g)
    vals = [int(g) for g in all_g]

    # Core discovery: interleaved odd-position sum (d0 + d2 + d4) mod 3
    m3_all = sum(1 for g in all_g if (int(g[0]) + int(g[2]) + int(g[4])) % 3 == 0)
    m3_a = sum(1 for g in uniq_a if (int(g[0]) + int(g[2]) + int(g[4])) % 3 == 0)
    m3_b = sum(1 for g in uniq_b if (int(g[0]) + int(g[2]) + int(g[4])) % 3 == 0)
    p_m3_all = binom_ge(n, 1 / 3, m3_all)
    p_m3_bonf = p_m3_all * (31 * 3)  # 31 nonempty subsets x 3 residues
    p_m3_a = binom_ge(len(uniq_a), 1 / 3, m3_a)
    p_m3_b = binom_ge(len(uniq_b), 1 / 3, m3_b)

    g_ge3 = [g for g in all_g if g[0] >= "3"]
    g_eq1 = [g for g in all_g if g[0] == "1"]
    ge3_m3 = sum(1 for g in g_ge3 if (int(g[0]) + int(g[2]) + int(g[4])) % 3 == 0)
    eq1_d24_m3 = sum(1 for g in g_eq1 if (int(g[2]) + int(g[4])) % 3 == 0)
    p_ge3 = (1 / 3) ** ge3_m3
    p_eq1_d24 = (1 / 3) ** eq1_d24_m3
    p_combined = p_ge3 * p_eq1_d24

    # Verify (0,2,4) is the unique subset achieving >=20/33 mod 3
    subsets_ge20 = []
    for r in range(1, 6):
        for comb in itertools.combinations(range(5), r):
            c = Counter(sum(int(g[i]) for i in comb) % 3 for g in all_g)
            res, cnt = c.most_common(1)[0]
            if cnt >= 20:
                subsets_ge20.append({"positions": list(comb), "residue": res, "count": cnt})

    # Secondary conditional checks on the 31 d0>=3 groups
    m11_31 = [g for g in g_ge3 if int(g) % 11 == 0]
    alt11_31 = [
        g for g in g_ge3
        if (int(g[0]) + int(g[2]) + int(g[4]) - int(g[1]) - int(g[3])) == 11
    ]
    p_m11_cond = binom_ge(len(g_ge3), 1 / 11, len(m11_31))
    p_m11_bonf = p_m11_cond * 11

    # Even-position (d1 + d3) mod 3 check
    d13_mod3 = Counter((int(g[1]) + int(g[3])) % 3 for g in all_g)
    p_d13_m3_1 = binom_ge(n, 1 / 3, d13_mod3[1])

    # Collision proof that (d1, d3) carry independent payload
    by_024: dict[str, list[str]] = {}
    for g in all_g:
        by_024.setdefault(g[0] + g[2] + g[4], []).append(g)
    d024_collisions = {k: sorted(v) for k, v in sorted(by_024.items()) if len(v) > 1}

    # Zero / forbidden leading-digit counts
    zeros_by_pos = {f"d{i}": sum(1 for g in all_g if g[i] == "0") for i in range(5)}
    d0_counts = dict(sorted(Counter(g[0] for g in all_g).items()))
    zeros_024 = sum(1 for g in all_g for i in (0, 2, 4) if g[i] == "0")
    zeros_13 = sum(1 for g in all_g for i in (1, 3) if g[i] == "0")

    # Digit uniformity & prefix clustering
    dc = Counter("".join(all_g))
    digit_chi2 = sum((dc[str(d)] - 16.5) ** 2 / 16.5 for d in range(10))
    prefix2 = Counter(g[:2] for g in all_g)
    prefix2_ge2 = {k: v for k, v in sorted(prefix2.items()) if v >= 2}

    # Quotients under d0=1 -> 0 hypothesis (142->042=3*14, 145->045=3*15)
    e_alt = [(0 if g[0] == "1" else int(g[0])) * 100 + int(g[2] + g[4]) for g in all_g]
    q_alt = sorted(x // 3 for x in e_alt)

    # Full 33-group residue check mod 33
    m33_22 = [g for g in all_g if int(g) % 33 == 22]

    return {
        "block_a_occurrences": len(BLOCK_A_OCC),
        "block_a_distinct": len(uniq_a),
        "block_b_occurrences": len(BLOCK_B_OCC),
        "block_b_distinct": len(uniq_b),
        "block_overlap": overlap,
        "total_occurrences": len(BLOCK_A_OCC) + len(BLOCK_B_OCC),
        "total_distinct": n,
        "min_group": min(all_g),
        "max_group": max(all_g),
        "distinct_sorted": all_g,
        "mod3_d0d2d4": {
            "count_all": m3_all,
            "of_all": n,
            "p_all": float(f"{p_m3_all:.3e}"),
            "p_bonf_93": float(f"{p_m3_bonf:.3e}"),
            "block_a": f"{m3_a}/{len(uniq_a)}",
            "p_block_a": float(f"{p_m3_a:.3e}"),
            "block_b": f"{m3_b}/{len(uniq_b)}",
            "p_block_b": float(f"{p_m3_b:.3e}"),
            "d0_ge3_exact": f"{ge3_m3}/{len(g_ge3)}",
            "p_d0_ge3": float(f"{p_ge3:.3e}"),
            "d0_eq1_groups": g_eq1,
            "d0_eq1_d2_plus_d4_mod3_eq0": f"{eq1_d24_m3}/{len(g_eq1)}",
            "p_combined_31_and_2": float(f"{p_combined:.3e}"),
            "subsets_ge20_mod3": subsets_ge20,
        },
        "secondary_signals": {
            "d0_ge3_val_mod11_eq0": m11_31,
            "d0_ge3_val_mod11_count": f"{len(m11_31)}/{len(g_ge3)}",
            "d0_ge3_alt_sum_eq11_count": f"{len(alt11_31)}/{len(g_ge3)}",
            "p_mod11_cond_on_d0_ge3": round(p_m11_cond, 5),
            "p_mod11_cond_bonf_x11": round(p_m11_bonf, 5),
            "val_mod33_eq22": m33_22,
            "d1_plus_d3_mod3": {str(k): d13_mod3[k] for k in sorted(d13_mod3)},
            "p_d1_plus_d3_mod3_eq1": round(p_d13_m3_1, 5),
        },
        "d0d2d4_collisions": d024_collisions,
        "zeros_by_pos": zeros_by_pos,
        "zeros_in_024": f"{zeros_024}/99",
        "zeros_in_13": f"{zeros_13}/66",
        "d0_counts": d0_counts,
        "digit_uniform_chi2": round(digit_chi2, 2),
        "prefix2_ge2": prefix2_ge2,
        "q_alt_d0eq1_to_0_sorted": q_alt,
    }


def main() -> None:
    print(json.dumps(run_stats(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
