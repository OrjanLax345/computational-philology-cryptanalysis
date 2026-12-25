#!/usr/bin/env python3
"""Deterministic statistical & LEE replay for Cat #4494 (+ sibling #4495).

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import math
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHA = "AEIOUPRTWZ"


def max_autocorr(seq: str, max_lag: int = 30) -> tuple[int, float]:
    best_lag, best_val = 0, -1.0
    n = len(seq)
    for k in range(1, max_lag + 1):
        val = sum(1 for i in range(n - k) if seq[i] == seq[i + k]) / (n - k)
        if val > best_val:
            best_lag, best_val = k, val
    return best_lag, best_val


def max_depth(a: str, b: str, lo: int = -20, hi: int = 20) -> tuple[int, int, int, float]:
    best = (0, 0, 0, -1.0)
    for sh in range(lo, hi + 1):
        m = ov = 0
        for i in range(len(a)):
            j = i + sh
            if 0 <= j < len(b):
                ov += 1
                if a[i] == b[j]:
                    m += 1
        r = m / ov
        if r > best[3]:
            best = (sh, m, ov, r)
    return best


def main() -> int:
    with (HERE / "cat4494_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    m15 = [r["token"] for r in rows if r["msg_id"] == "cat4494-m15" and r["role"] == "cipher_10alpha"]
    m155 = [r["token"] for r in rows if r["msg_id"] == "cat4495-m155" and r["role"] == "cipher_10alpha"]
    s15 = "".join(m15)
    s155 = "".join(m155)
    sall = s15 + s155
    assert set(sall) == set(ALPHA), (set(sall), set(ALPHA))
    c = Counter(sall)
    n = len(sall)
    ic = sum(v * (v - 1) for v in c.values()) / (n * (n - 1))
    ent = -sum((v / n) * math.log2(v / n) for v in c.values())
    chi2 = sum((c[ch] - n / 10.0) ** 2 / (n / 10.0) for ch in ALPHA)
    lag15, ac15 = max_autocorr(s15)
    sh, dm, dov, dr = max_depth(s15, s155)

    out = {
        "status": "REPLAY_OK",
        "m15_groups": len(m15),
        "m155_groups": len(m155),
        "combined_chars": n,
        "alphabet": "".join(sorted(set(sall))),
        "combined_ic": round(ic, 4),
        "combined_entropy": round(ent, 3),
        "combined_chi2_df9": round(chi2, 2),
        "m15_max_autocorr": {"lag": lag15, "rate": round(ac15, 4)},
        "depth_max": {"shift": sh, "matches": dm, "overlap": dov, "rate": round(dr, 4)},
    }
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
