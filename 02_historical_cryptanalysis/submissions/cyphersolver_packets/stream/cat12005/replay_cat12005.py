#!/usr/bin/env python3
"""Deterministic statistical replay for Cat #12005 (S.M.S. Breslau 5-letter & 4-letter wireless).

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def calc_ic(toks: list[str]) -> tuple[float, int, int]:
    s = "".join(toks)
    n = len(s)
    c = Counter(s)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 5), n, len(c)


def main() -> int:
    with (HERE / "cat12005_messages.tsv").open(encoding="utf-8") as f:
        msgs = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12005_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    g5 = [r["raw_token"] for r in rows if r["kind"] == "cipher_5ch"]
    g4 = [r["raw_token"] for r in rows if r["kind"] == "cipher_4ch"]
    markers = Counter(r["raw_token"] for r in rows if r["kind"] == "marker")
    clear_w = sum(1 for r in rows if r["kind"] == "clear_word")

    ic5, n5, k5 = calc_ic(g5)
    ic4, n4, k4 = calc_ic(g4)
    rep5 = {k: v for k, v in Counter(g5).items() if v > 1}

    print(json.dumps({
        "status": "REPLAY_OK",
        "messages": len(msgs),
        "total_tokens": len(rows),
        "cipher_5char_count": len(g5),
        "cipher_4char_count": len(g4),
        "clear_word_count": clear_w,
        "ic_5char": ic5,
        "letters_5char": n5,
        "distinct_5char": k5,
        "ic_4char": ic4,
        "letters_4char": n4,
        "distinct_4char": k4,
        "exact_repeats_5char": rep5,
        "marker_counts": dict(markers),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
