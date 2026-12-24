#!/usr/bin/env python3
"""Deterministic structural replay for Cat #4563 (AHEA A00122, AHEA009 p. 1, telegram 45).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import collections
import json
import re
from pathlib import Path

GROUP_RE = re.compile(r"\b(\d{4,5})\b")


def extract_groups(lines: list[dict]) -> list[str]:
    """Extract only 4- and 5-digit cipher groups (excluding preamble indicator '(6789)' and receipt year '1938')."""
    groups: list[str] = []
    for row in lines:
        raw = row["raw"]
        if row.get("line") == 2:
            continue
        if "Recibido" in raw:
            raw = raw.split("=", 1)[0]
        groups.extend(GROUP_RE.findall(raw))
    return groups


def index_of_coincidence(seq: list) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    cnt = collections.Counter(seq)
    return sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1))


def compute_stats(lines: list[dict]) -> dict:
    groups = extract_groups(lines)
    g4 = [g for g in groups if len(g) == 4]
    g5 = [g for g in groups if len(g) == 5]
    aa = [int(g[:2]) for g in g4]
    bb = [int(g[2:]) for g in g4]
    g5_int = [int(g) for g in g5]
    bb_low = sum(1 for b in bb if 1 <= b <= 9)
    bb_gap = sum(1 for b in bb if 10 <= b <= 18)
    bb_hi = sum(1 for b in bb if 19 <= b <= 46)
    p_gap_10_18 = (37.0 / 46.0) ** len(bb)
    repeats = {k: v for k, v in collections.Counter(groups).most_common() if v >= 2}
    return {
        "total_groups": len(groups),
        "unique_groups": len(set(groups)),
        "count_4d": len(g4),
        "unique_4d": len(set(g4)),
        "count_5d": len(g5),
        "unique_5d": len(set(g5)),
        "aa_min": min(aa),
        "aa_max": max(aa),
        "aa_unique": len(set(aa)),
        "aa_ic": round(index_of_coincidence(aa), 6),
        "bb_min": min(bb),
        "bb_max": max(bb),
        "bb_unique": len(set(bb)),
        "bb_ic": round(index_of_coincidence(bb), 6),
        "bb_in_01_09": bb_low,
        "bb_in_10_18": bb_gap,
        "bb_in_19_46": bb_hi,
        "bb_gap_prob_uniform_01_46": round(p_gap_10_18, 8),
        "g5_min": min(g5_int),
        "g5_max": max(g5_int),
        "repeats": repeats,
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    data = json.loads((here / "cat4563_verified.json").read_text(encoding="utf-8"))
    print(json.dumps(compute_stats(data["transcription_lines"]), indent=2))


if __name__ == "__main__":
    main()
