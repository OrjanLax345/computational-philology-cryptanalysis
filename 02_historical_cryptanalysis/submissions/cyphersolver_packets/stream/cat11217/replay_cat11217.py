#!/usr/bin/env python3
"""Standalone replay for Catalogue #11217 (CAW-WBH I.301.8.660/1, PDF p. 107 lower).

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_groups(tsv_path: Path) -> list[dict[str, str]]:
    with tsv_path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def strip_swet_prefix(groups: list[str], skip_opener: bool = True, strip_10: bool = True) -> str:
    body = groups[1:] if skip_opener else groups[:]
    out = []
    for i, g in enumerate(body):
        if strip_10 and i < 10 and len(g) >= 4:
            out.append(g[:2] + g[3:])
        else:
            out.append(g)
    return "".join(out)


def digit_ic(digits: list[str]) -> float:
    n = len(digits)
    if n < 2:
        return 0.0
    c = Counter(digits)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def main() -> int:
    rows = load_groups(HERE / "cat11217_groups.tsv")
    meta = json.loads((HERE / "cat11217_verified.json").read_text(encoding="utf-8"))
    groups = [r["group"] for r in rows]
    status_counts = Counter(r["status"] for r in rows)
    stripped = strip_swet_prefix(groups, skip_opener=True, strip_10=True)
    digs = [ch for ch in stripped if ch.isdigit()]
    pos0 = Counter(g[0] for g in groups[1:] if g[0].isdigit())
    triple_quad = [g for g in groups if any(d * 3 in g for d in "0123456789")]

    summary = {
        "catalog_id": meta["catalog_id"],
        "verdict": meta["verdict"],
        "total_groups": len(groups),
        "status_counts": dict(status_counts),
        "stripped_body_len": len(stripped),
        "numeric_digits_in_stripped_body": len(digs),
        "digit_ic": round(digit_ic(digs), 4),
        "pos0_zero_count": pos0.get("0", 0),
        "pos0_known_count": sum(pos0.values()),
        "triple_or_quad_runs": triple_quad,
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
