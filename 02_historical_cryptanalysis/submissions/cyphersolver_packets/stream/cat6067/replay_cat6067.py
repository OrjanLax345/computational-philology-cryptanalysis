#!/usr/bin/env python3
"""Deterministic statistical replay for Cat #6067 and pooled 1892-1893 Le Figaro number-pair notices.

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import collections
import json
import math
import re
from pathlib import Path

PAIR_RE = re.compile(r"\b(\d+),(\d+)\b")


def poisson_upper_tail(k: int, lam: float) -> float:
    """Compute P(X >= k) for X ~ Poisson(lam) with exact log-space stability."""
    if k <= 0:
        return 1.0
    if lam <= 0.0:
        return 0.0
    cdf = 0.0
    log_p = -lam
    for i in range(k):
        if i > 0:
            log_p += math.log(lam) - math.log(i)
        cdf += math.exp(log_p)
    return max(0.0, 1.0 - cdf)


def compute_stats(notices: list[dict]) -> dict:
    pairs: list[tuple[int, int]] = []
    for n in notices:
        pairs.extend((int(a), int(b)) for a, b in PAIR_RE.findall(n["text"]))
    xs = [a for a, _ in pairs]
    ys = [b for _, b in pairs]
    cnt = collections.Counter(pairs)
    pcnt = collections.Counter(xs)
    n_pairs = len(pairs)
    max_p = max(xs)
    max_q = max(ys)
    obs_coll = sum(c * (c - 1) // 2 for c in cnt.values())
    exp_coll = n_pairs * (n_pairs - 1) / (2.0 * max_p * max_q)
    obs_same_p = sum(c * (c - 1) // 2 for c in pcnt.values())
    exp_same_p = n_pairs * (n_pairs - 1) / (2.0 * max_p)

    # Second-coordinate decay (bins 1-9, 10-19, 20-29, 30-39, 40-49, 50-56)
    bin_defs = [(1, 9), (10, 19), (20, 29), (30, 39), (40, 49), (50, 56)]
    q_bins = {}
    chi2_q = 0.0
    for lo, hi in bin_defs:
        obs = sum(1 for y in ys if lo <= y <= hi)
        width = hi - lo + 1
        exp = n_pairs * (width / 56.0)
        chi2_q += (obs - exp) ** 2 / exp
        q_bins[f"{lo:02d}-{hi:02d}"] = {"count": obs, "per_slot": round(obs / width, 2)}

    repeats = {f"{a},{b}": c for (a, b), c in cnt.most_common() if c >= 2}
    return {
        "notices": len(notices),
        "total_pairs": n_pairs,
        "unique_pairs": len(cnt),
        "p_min": min(xs),
        "p_max": max_p,
        "q_min": min(ys),
        "q_max": max_q,
        "exact_collisions_obs": obs_coll,
        "exact_collisions_exp": round(exp_coll, 4),
        "exact_collision_ratio": round(obs_coll / exp_coll, 2),
        "poisson_upper_tail_p": poisson_upper_tail(obs_coll, exp_coll),
        "same_p_collisions_obs": obs_same_p,
        "same_p_collisions_exp": round(exp_same_p, 2),
        "same_p_ratio": round(obs_same_p / exp_same_p, 2),
        "q_eq_1_count": ys.count(1),
        "q_eq_1_exp": round(n_pairs / max_q, 2),
        "q_uniform_chi2_df5": round(chi2_q, 2),
        "q_bins": q_bins,
        "repeats": repeats,
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    data = json.loads((here / "cat6067_verified.json").read_text(encoding="utf-8"))
    n_1892 = [n for n in data["transcribed_notices"] if n["date"].startswith("1892")]
    s_1892 = compute_stats(n_1892)
    s_all = compute_stats(data["transcribed_notices"])
    print("=== 1892 (11 notices) ===")
    print(json.dumps(s_1892, indent=2))
    print("=== 1892 + 3x1893 (14 notices) ===")
    print(json.dumps(s_all, indent=2))


if __name__ == "__main__":
    main()
