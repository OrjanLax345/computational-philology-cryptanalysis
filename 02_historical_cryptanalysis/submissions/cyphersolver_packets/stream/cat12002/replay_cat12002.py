#!/usr/bin/env python3
"""Deterministic statistical replay for Cat #12002 (S.M.S. Posen chif/FVB intercepts).

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    with (HERE / "cat12002_messages.tsv").open(encoding="utf-8") as f:
        msgs = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12002_groups.tsv").open(encoding="utf-8") as f:
        grps = list(csv.DictReader(f, delimiter="\t"))

    clean4 = [r["raw_group"] for r in grps if int(r["length"]) == 4]
    flat = "".join(clean4)
    n = len(flat)
    cnt = Counter(flat)
    ic_all = sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1))
    repeats = sum(c - 1 for c in Counter(clean4).values() if c > 1)
    internal_dup = [g for g in clean4 if len(set(g)) < 4]

    pos_stats = {}
    for p in range(4):
        pc = Counter(g[p] for g in clean4)
        pic = sum(v * (v - 1) for v in pc.values()) / (len(clean4) * (len(clean4) - 1))
        exp = len(clean4) / 30.0
        chi2 = sum(((v - exp) ** 2) / exp for v in pc.values()) + (30 - len(pc)) * exp
        pos_stats[f"pos_{p}"] = {
            "distinct": len(pc),
            "ic": round(pic, 5),
            "chi2_30": round(chi2, 2),
        }

    print(json.dumps({
        "status": "REPLAY_OK",
        "messages": len(msgs),
        "total_groups": len(grps),
        "clean_4char_groups": len(clean4),
        "total_letters": n,
        "distinct_symbols": len(cnt),
        "ic_clean4": round(ic_all, 5),
        "exact_repeats": repeats,
        "internal_dup_count": len(internal_dup),
        "position_stats": pos_stats,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
