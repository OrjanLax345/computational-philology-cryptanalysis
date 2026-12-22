#!/usr/bin/env python3
"""Read-only reproducible structural replay for catalogue 11659 (PT/MPR/AOC/CX081/007).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Recompute structural stats for catalogue 11659 (read-only by default).")
    p.add_argument("--write", action="store_true", help="Write recomputed stats to replay_summary_cat11659.json.")
    args = p.parse_args(argv)

    data = json.loads((HERE / "cat11659_verified.json").read_text(encoding="utf-8"))
    toks = data["tokens"]
    groups = [t["token"] for t in toks if t["kind"] == "code5"]
    n = len(groups)
    uniq = sorted(set(groups))
    d2_25 = sum(1 for g in groups if g[1] in "2345")
    d2d3_vals = [int(g[1:3]) for g in groups]
    d2d3_cnt = Counter(g[1:3] for g in groups)
    missing = [f"{v:02d}" for v in range(min(d2d3_vals), max(d2d3_vals) + 1) if f"{v:02d}" not in d2d3_cnt]
    rep_types = sum(1 for v in Counter(groups).values() if v > 1)
    b1 = sum(1 for v in d2d3_vals if 29 <= v <= 40)
    b2 = sum(1 for v in d2d3_vals if 44 <= v <= 52)
    ticked = sum(1 for t in toks if t["kind"] == "code5" and t["ticked"] == "true")
    unticked = sum(1 for t in toks if t["kind"] == "code5" and t["ticked"] == "false")

    m = data["metrics"]
    assert len(toks) == m["total_tokens"], "total_tokens mismatch"
    assert n == m["code_groups_total"], "code_groups_total mismatch"
    assert len(uniq) == m["code_groups_unique"], "code_groups_unique mismatch"
    assert rep_types == m["repeated_group_types"], "repeated_group_types mismatch"
    assert d2_25 == m["d2_in_2_5_count"], "d2_in_2_5_count mismatch"
    assert missing == m["d2d3_missing_in_span"], "d2d3_missing_in_span mismatch"
    assert b1 == m["block1_29_40_count"] and b2 == m["block2_44_52_count"], "block counts mismatch"
    assert ticked == m["ticked_groups"] and unticked == m["unticked_groups"], "ticked/unticked mismatch"
    assert sum(len(r["text"].split()) for r in data["lines"]) == len(toks), "line token sum mismatch"

    summary = {"total_tokens": len(toks), "code_groups": n, "unique": len(uniq), "d2_in_2_5": d2_25, "block1": b1, "block2": b2, "missing_d2d3": missing}
    if args.write:
        (HERE / "replay_summary_cat11659.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(f"OK: replay_cat11659.py (tokens={len(toks)}, groups={n}, unique={len(uniq)}, d2_in_2_5={d2_25}/{n}, gap={missing}, write={args.write})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
