#!/usr/bin/env python3
"""Standalone replay for Catalogue #7095 (CAW-WBH I.301.8.655/4, PDF p. 95 upper) + sibling #11171 (p. 93).

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ic(vals: list[str]) -> float:
    n = len(vals)
    if n < 2:
        return 0.0
    c = Counter(vals)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def main() -> int:
    with (HERE / "cat7095_groups.tsv").open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    r7095 = [r for r in rows if r["source"] == "cat7095_p95_upper"]
    g7095 = [r["token"] for r in r7095 if r["kind"] == "4d"]
    g11171 = [r["token"] for r in rows if r["source"] == "sibling_11171_p93" and r["kind"] == "4d"]
    pooled = g7095 + g11171

    summary = {
        "cat7095_total_tokens": len(r7095),
        "cat7095_four_digit_groups": len(g7095),
        "sibling_11171_four_digit_groups": len(g11171),
        "pooled_4d_groups": len(pooled),
        "shared_exact_4d": sorted(set(g7095) & set(g11171)),
        "shared_d34": sorted(set(g[2:] for g in g7095) & set(g[2:] for g in g11171)),
        "ic_7095_4d": round(ic(g7095), 4),
        "ic_7095_d12": round(ic([g[:2] for g in g7095]), 4),
        "ic_7095_d34": round(ic([g[2:] for g in g7095]), 4),
        "ic_11171_d34": round(ic([g[2:] for g in g11171]), 4),
        "ic_pooled_d12": round(ic([g[:2] for g in pooled]), 4),
        "ic_pooled_d34": round(ic([g[2:] for g in pooled]), 4),
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
