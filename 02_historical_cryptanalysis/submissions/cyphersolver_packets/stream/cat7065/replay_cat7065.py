#!/usr/bin/env python3
"""Deterministic replay script for Catalogue ID 7065 (CAW-WBH I.301.8.628/1 p. 54).

Recomputes block counts, deduplication, cross-block overlap, digit chi-square,
binomial digit-'8' deficit tail, modulus checks, and digit-perm score directly
from cat7065_groups.tsv.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import collections
import csv
import itertools
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_tsv(path: Path) -> list[dict[str, str]]:
    lines = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def chi2_uniform(counts: dict, k_bins: int, n_total: int) -> float:
    exp = n_total / k_bins
    return round(sum((counts.get(i, 0) - exp) ** 2 / exp for i in range(k_bins)), 2)


def main() -> int:
    rows = read_tsv(HERE / "cat7065_groups.tsv")
    b1 = [r["normalized"] for r in rows if r["block"] == "B1" and r["token_type"] == "code_5d"]
    b1_part = [r for r in rows if r["block"] == "B1" and r["token_type"] == "partial"]
    b2 = [r["normalized"] for r in rows if r["block"] == "B2" and r["token_type"] == "code_5d"]
    b2_part = [r for r in rows if r["block"] == "B2" and r["token_type"] == "partial"]
    b3 = [r["normalized"] for r in rows if r["block"] == "B3" and r["token_type"] == "saf_ababab"]

    both = b1 + b2
    uniq = list(dict.fromkeys(both))
    pos_unique = [len({g[i] for g in both}) for i in range(5)]

    all_d = "".join(uniq)
    c_all = collections.Counter(all_d)
    d_counts = {str(d): c_all.get(str(d), 0) for d in range(10)}
    chi2_digits = round(sum((c_all.get(str(d), 0) - len(all_d) / 10) ** 2 / (len(all_d) / 10) for d in range(10)), 2)

    k_obs = c_all.get("8", 0)
    n_dig = len(all_d)
    p_d8 = sum(math.comb(n_dig, i) * (0.1 ** i) * (0.9 ** (n_dig - i)) for i in range(k_obs + 1))

    def mod_chi2(fn, k_bins: int) -> float:
        c = collections.Counter(fn(g) for g in uniq)
        return chi2_uniform(c, k_bins, len(uniq))

    # Match escalation_checks.py prefix_concentration score
    def is_cyclic(p: tuple[int, ...]) -> bool:
        return any(all(p[i] == (i + s) % 5 for i in range(5)) for s in range(5))

    def score_perm(p: tuple[int, ...]) -> float:
        return sum((5 - o) * (10 - pos_unique[s]) for o, s in enumerate(p)) + (0.05 if is_cyclic(p) else 0.0)

    id_score = round(score_perm((0, 1, 2, 3, 4)), 2)
    best_score = round(max(score_perm(p) for p in itertools.permutations(range(5))), 2)

    b3_top = {k: v for k, v in collections.Counter(b3).items() if v > 1}

    out = {
        "catalog_id": 7065,
        "total_tokens": len(rows),
        "b1_complete_5d": len(b1),
        "b1_partial": len(b1_part),
        "b1_unique_5d": len(set(b1)),
        "b1_repeats": {k: v for k, v in collections.Counter(b1).items() if v > 1},
        "b2_complete_5d": len(b2),
        "b2_partial": len(b2_part),
        "b2_unique_5d": len(set(b2)),
        "b2_repeats": {k: v for k, v in collections.Counter(b2).items() if v > 1},
        "total_complete_5d": len(both),
        "total_partial": len(b1_part) + len(b2_part),
        "total_unique_5d": len(uniq),
        "cross_block_overlaps": len(set(b1) & set(b2)),
        "b3_saf_ababab_count": len(b3),
        "b3_saf_value_counts_top": b3_top,
        "pos_unique_counts": pos_unique,
        "digit_counts_unique_90": d_counts,
        "digit_chi2_df9": chi2_digits,
        "p_digit8_le_11_of_450": float(f"{p_d8:.3e}"),
        "val_mod3_chi2_df2": mod_chi2(lambda g: int(g) % 3, 3),
        "val_mod9_chi2_df8": mod_chi2(lambda g: int(g) % 9, 9),
        "val_mod11_chi2_df10": mod_chi2(lambda g: int(g) % 11, 11),
        "dsum_mod10_chi2_df9": mod_chi2(lambda g: sum(int(ch) for ch in g) % 10, 10),
        "perm120_identity_score": id_score,
        "perm120_best_score": best_score,
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
