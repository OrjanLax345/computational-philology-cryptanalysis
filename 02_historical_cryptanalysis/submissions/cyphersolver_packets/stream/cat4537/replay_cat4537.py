#!/usr/bin/env python3
"""Deterministic stdlib-only replay verifier for cat4537 (FMSMB 06748.140).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import json
import math
import random
from collections import Counter

GROUPS = [
    "06379", "01361", "93138",
    "12618", "76276", "45515",
    "91178", "07191", "79071",
    "43812", "58336", "96596",
    "76516", "97689", "95392",
    "33426", "17621", "68832",
    "89426",
]


def binom_ge(n: int, k: int, p: float) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def fisher_one_sided(a: int, b: int, c: int, d: int) -> float:
    n = a + b + c + d
    total = math.comb(n, a + c)
    return sum(
        math.comb(a + b, k) * math.comb(c + d, a + c - k) / total
        for k in range(a, min(a + b, a + c) + 1)
    )


def runs_count(seq: list[int]) -> int:
    if not seq:
        return 0
    return 1 + sum(seq[i] != seq[i - 1] for i in range(1, len(seq)))


def max_run(seq: list[int]) -> int:
    best = cur = 1
    for i in range(1, len(seq)):
        if seq[i] == seq[i - 1]:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 1
    return best


def z_lag_mod(seq: list[int], m_val: int, lag: int) -> tuple[float, int, int, float]:
    cnt = Counter(x % m_val for x in seq)
    n0 = len(seq)
    p0 = sum(v * (v - 1) for v in cnt.values()) / (n0 * (n0 - 1))
    n = n0 - lag
    eq = sum((seq[i + lag] - seq[i]) % m_val == 0 for i in range(n))
    z = (eq - n * p0) / math.sqrt(n * p0 * (1.0 - p0))
    return z, eq, n, p0


def run_stats() -> dict:
    stream_str = "".join(GROUPS)
    s = [int(c) for c in stream_str]
    n_digits = len(s)
    n_groups = len(GROUPS)
    assert n_digits == 95 and n_groups == 19

    # Global lag-3 mod-3 & mod-6 statistics
    z_m3, eq_m3, n_lag3, p0_m3 = z_lag_mod(s, 3, 3)
    z_m6, eq_m6, _, p0_m6 = z_lag_mod(s, 6, 3)
    eq_exact = sum(s[i + 3] == s[i] for i in range(n_lag3))
    pm6_excl0 = sum((s[i + 3] - s[i]) in (-6, 6) for i in range(n_lag3))
    pm3_excl0 = sum((s[i + 3] - s[i]) in (-3, 3) for i in range(n_lag3))
    in_m6_set = sum((s[i + 3] - s[i]) in (-6, 0, 6) for i in range(n_lag3))

    # Split halves (G01..G10 = 50 digits, G11..G19 = 45 digits)
    s_first = [int(c) for c in "".join(GROUPS[:10])]
    s_second = [int(c) for c in "".join(GROUPS[10:])]
    half1_m3 = sum((s_first[i + 3] - s_first[i]) % 3 == 0 for i in range(len(s_first) - 3))
    half2_m3 = sum((s_second[i + 3] - s_second[i]) % 3 == 0 for i in range(len(s_second) - 3))

    # Phase breakdown (3-digit regrouping offset=0: 31 full triples + 2-digit tail)
    ph_m3_eq = []
    ph_m6_eq = []
    ph_m3_runs = []
    ph_pm6 = []
    for ph in range(3):
        col = s[ph::3]
        col3 = [x % 3 for x in col]
        col6 = [x % 6 for x in col]
        ph_m3_eq.append(f"{sum(col3[i] == col3[i - 1] for i in range(1, len(col3)))}/{len(col3) - 1}")
        ph_m6_eq.append(f"{sum(col6[i] == col6[i - 1] for i in range(1, len(col6)))}/{len(col6) - 1}")
        ph_m3_runs.append(runs_count(col3))
        ph_pm6.append(f"{sum((col[i] - col[i - 1]) in (-6, 6) for i in range(1, len(col)))}/{len(col) - 1}")

    # Phase 1 special invariants (d1 = s[1::3], length 32)
    d0 = s[0::3]
    d1 = s[1::3]
    d2 = s[2::3]
    d1_mod3 = [x % 3 for x in d1]
    d1_zero_or_five = sum(x in (0, 5) for x in d1)
    d1_mult3 = sum(x in (3, 6, 9) for x in d1)
    d1_tail15_mult3 = sum(x in (3, 6, 9) for x in d1[17:32])
    d1_max_run_m3 = max_run(d1_mod3)

    # Simultaneous (d0%6, d1%6) consecutive run-locking
    pairs_m6 = [(s[3 * t] % 6, s[3 * t + 1] % 6) for t in range(32)]
    consec_pair_m6 = sum(pairs_m6[i] == pairs_m6[i - 1] for i in range(1, 32))
    d0_in_0123_m6 = sum(x in (0, 1, 2, 3, 6, 7, 8, 9) for x in d0)
    d1_in_0123_m6 = sum(x in (0, 1, 2, 3, 6, 7, 8, 9) for x in d1)
    d2_in_0123_m6 = sum(x in (0, 1, 2, 3, 6, 7, 8, 9) for x in d2)

    # Conditional Fisher exact test: P(eq_mod2 | eq_mod3)
    tt = sum((s[i + 3] - s[i]) % 3 == 0 and (s[i + 3] - s[i]) % 2 == 0 for i in range(n_lag3))
    tf = sum((s[i + 3] - s[i]) % 3 == 0 and (s[i + 3] - s[i]) % 2 != 0 for i in range(n_lag3))
    ft = sum((s[i + 3] - s[i]) % 3 != 0 and (s[i + 3] - s[i]) % 2 == 0 for i in range(n_lag3))
    ff = sum((s[i + 3] - s[i]) % 3 != 0 and (s[i + 3] - s[i]) % 2 != 0 for i in range(n_lag3))
    p_fisher = fisher_one_sided(tt, tf, ft, ff)

    # Contrast with 5-digit interleaved rule
    five_digit_d024_m3 = sum((int(g[0]) + int(g[2]) + int(g[4])) % 3 == 0 for g in GROUPS)
    five_digit_d024_m2 = sum((int(g[0]) + int(g[2]) + int(g[4])) % 2 == 0 for g in GROUPS)
    d4_mod5_eq1 = sum(int(g[4]) % 5 == 1 for g in GROUPS)

    # Digit counts & chi-squared
    dcnt = Counter(stream_str)
    chi2 = round(sum((dcnt.get(str(d), 0) - n_digits / 10.0) ** 2 / (n_digits / 10.0) for d in range(10)), 2)

    # Deterministic permutation Monte Carlo checks (fixed seed)
    rng = random.Random(19110525)

    def best_z_270(seq: list[int]) -> float:
        best = -1e9
        n0 = len(seq)
        for m_val in range(2, 11):
            cnt = Counter(x % m_val for x in seq)
            p0 = sum(v * (v - 1) for v in cnt.values()) / (n0 * (n0 - 1))
            for lag in range(1, 31):
                n = n0 - lag
                eq = sum((seq[i + lag] - seq[i]) % m_val == 0 for i in range(n))
                z = (eq - n * p0) / math.sqrt(n * p0 * (1.0 - p0))
                if z > best:
                    best = z
        return best

    obs_max_z = best_z_270(s)
    tmp = s[:]
    mc_270_ge = 0
    n_mc_270 = 2000
    for _ in range(n_mc_270):
        rng.shuffle(tmp)
        if best_z_270(tmp) >= obs_max_z:
            mc_270_ge += 1

    # Permutation MC for phase-1 runs (<= 8) and max run (>= 15)
    tcol = d1_mod3[:]
    mc_runs_le = 0
    mc_mrun_ge = 0
    n_mc_runs = 10000
    obs_p1_runs = ph_m3_runs[1]
    for _ in range(n_mc_runs):
        rng.shuffle(tcol)
        if runs_count(tcol) <= obs_p1_runs:
            mc_runs_le += 1
        if max_run(tcol) >= d1_max_run_m3:
            mc_mrun_ge += 1

    # Permutation MC for consecutive (d0%6, d1%6) matches (>= 11/31)
    d0m = [p[0] for p in pairs_m6]
    d1m = [p[1] for p in pairs_m6]
    mc_pair_ge = 0
    n_mc_pair = 20000
    for _ in range(n_mc_pair):
        rng.shuffle(d0m)
        rng.shuffle(d1m)
        cc = sum(d0m[i] == d0m[i - 1] and d1m[i] == d1m[i - 1] for i in range(1, 32))
        if cc >= consec_pair_m6:
            mc_pair_ge += 1

    return {
        "script": "replay_cat4537.py",
        "stdlib_only": True,
        "total_groups": n_groups,
        "distinct_groups": len(set(GROUPS)),
        "total_digits": n_digits,
        "min_group": min(GROUPS),
        "max_group": max(GROUPS),
        "digit_counts": {str(d): dcnt.get(str(d), 0) for d in range(10)},
        "digit_uniform_chi2": chi2,
        "lag3_periodicity": {
            "n_pairs": n_lag3,
            "mod6_eq": f"{eq_m6}/{n_lag3}",
            "mod6_ic_expected": round(n_lag3 * p0_m6, 1),
            "mod6_z": round(z_m6, 3),
            "mod3_eq": f"{eq_m3}/{n_lag3}",
            "mod3_ic_expected": round(n_lag3 * p0_m3, 1),
            "mod3_z": round(z_m3, 3),
            "mod3_p_uniform": float(f"{binom_ge(n_lag3, eq_m3, 1/3):.3e}"),
            "mod3_p_ic_adj": float(f"{binom_ge(n_lag3, eq_m3, p0_m3):.3e}"),
            "exact_eq": f"{eq_exact}/{n_lag3}",
            "pm6_excl0": f"{pm6_excl0}/{n_lag3}",
            "pm6_excl0_p_uniform": float(f"{binom_ge(n_lag3, pm6_excl0, 0.08):.3e}"),
            "pm3_excl0": f"{pm3_excl0}/{n_lag3}",
            "in_minus6_0_plus6": f"{in_m6_set}/{n_lag3}",
            "half_g01_g10_mod3": f"{half1_m3}/{len(s_first) - 3}",
            "half_g11_g19_mod3": f"{half2_m3}/{len(s_second) - 3}",
            "mc_270_look_elsewhere_trials": n_mc_270,
            "mc_270_max_z_observed": round(obs_max_z, 3),
            "mc_270_exceedances": mc_270_ge,
        },
        "mod3_mod2_contingency": {
            "eq3_eq2": tt,
            "eq3_neq2": tf,
            "neq3_eq2": ft,
            "neq3_neq2": ff,
            "p_eq2_given_eq3": round(tt / (tt + tf), 4),
            "p_eq2_given_neq3": round(ft / (ft + ff), 4),
            "fisher_one_sided_p": round(p_fisher, 6),
        },
        "phase_breakdown_offset0": {
            "mod3_eq_by_phase": ph_m3_eq,
            "mod6_eq_by_phase": ph_m6_eq,
            "mod3_runs_by_phase": ph_m3_runs,
            "pm6_excl0_by_phase": ph_pm6,
            "phase1_digits": "".join(str(x) for x in d1),
            "phase1_mod3": "".join(str(x) for x in d1_mod3),
            "phase1_zero_or_five": f"{d1_zero_or_five}/32",
            "phase1_zero_or_five_p": float(f"{0.8 ** 32:.3e}"),
            "phase1_in_369": f"{d1_mult3}/32",
            "phase1_in_369_p": float(f"{binom_ge(32, d1_mult3, 0.3):.3e}"),
            "phase1_tail_t17_t31_in_369": f"{d1_tail15_mult3}/15",
            "phase1_tail_15_union_bound_p03": float(f"{18 * (0.3 ** 15):.3e}"),
            "phase1_max_run_mod3": d1_max_run_m3,
            "phase1_mc_trials": n_mc_runs,
            "phase1_mc_runs_le8": mc_runs_le,
            "phase1_mc_max_run_ge15": mc_mrun_ge,
        },
        "pair_d0d1_mod6_lock": {
            "consecutive_exact_matches": f"{consec_pair_m6}/31",
            "mc_trials": n_mc_pair,
            "mc_exceedances": mc_pair_ge,
            "d0_in_0123_mod6": f"{d0_in_0123_m6}/32",
            "d1_in_0123_mod6": f"{d1_in_0123_m6}/32",
            "d2_in_0123_mod6": f"{d2_in_0123_m6}/31",
            "d0d1_in_0123_mod6_p": float(f"{binom_ge(64, d0_in_0123_m6 + d1_in_0123_m6, 0.8):.3e}"),
            "pair_mod6_seq": " ".join(f"{a}{b}" for a, b in pairs_m6),
        },
        "five_digit_contrast": {
            "d0d2d4_mod3_eq0": f"{five_digit_d024_m3}/19",
            "d0d2d4_mod2_eq0": f"{five_digit_d024_m2}/19",
            "d4_mod5_eq1": f"{d4_mod5_eq1}/19",
        },
    }


if __name__ == "__main__":
    print(json.dumps(run_stats(), indent=2))
