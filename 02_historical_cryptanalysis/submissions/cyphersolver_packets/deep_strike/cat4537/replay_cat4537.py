#!/usr/bin/env python3
"""Deterministic structural replay for Cat #4537 (Casa Comum 06748.140, 25 May 1911, Bernardino Machado -> Paris).

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import itertools
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    with (HERE / "cat4537_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(rows) == 19
    groups = [r["code_group"] for r in rows]
    assert len(set(groups)) == 19
    s = "".join(groups)
    assert len(s) == 95
    d = [int(c) for c in s]

    # 1. Lag-3 mod-6 and mod-3 periodicity across 5-digit boundaries
    lag3_mod6 = sum(d[i] % 6 == d[i + 3] % 6 for i in range(len(d) - 3))
    lag3_mod3 = sum(d[i] % 3 == d[i + 3] % 3 for i in range(len(d) - 3))
    assert lag3_mod6 == 39 and lag3_mod3 == 55

    # 2. Signed +-6 vs +-4 proof in phase 0 & phase 1 (proves non-wrapping +-6, NOT mod-10 wraparound)
    signed_pm6_p01 = 0
    signed_pm4_p01 = 0
    for ph in (0, 1):
        col = [d[i] for i in range(ph, len(d), 3)]
        diffs = [col[i + 1] - col[i] for i in range(len(col) - 1)]
        signed_pm6_p01 += diffs.count(6) + diffs.count(-6)
        signed_pm4_p01 += diffs.count(4) + diffs.count(-4)
    assert signed_pm6_p01 == 16 and signed_pm4_p01 == 3

    # 3. Phase-1 1-indexed {1..6} + {0,6} toggle & tail 3,3,3|6,6,6|3,3,3|6,6,6|3,3|6
    pos1 = [d[i] for i in range(1, len(d), 3)]
    assert len(pos1) == 32
    assert 0 not in pos1 and 5 not in pos1
    assert pos1.count(6) == 8
    pos1_16 = [6 if x == 6 else (x % 6) for x in pos1]
    assert pos1_16[17:] == [3, 3, 3, 6, 6, 6, 3, 3, 3, 6, 6, 6, 3, 3, 6]
    runs_16 = 1 + sum(pos1_16[i] != pos1_16[i + 1] for i in range(len(pos1_16) - 1))
    assert runs_16 == 15

    rng = random.Random(20261225)
    mc_trials = 20000
    mc_le_runs = 0
    for _ in range(mc_trials):
        perm = pos1_16[:]
        rng.shuffle(perm)
        r = 1 + sum(perm[i] != perm[i + 1] for i in range(len(perm) - 1))
        if r <= runs_16:
            mc_le_runs += 1

    # 4. Exhaustive elimination of 1890 Diccionario Cryptographico 3-position linear/base-9 rules (all 60 perms)
    linear_hits = 0
    base9_hits = 0
    for perm in itertools.permutations(range(5), 3):
        L = [int(g[perm[0]]) * 100 + int(g[perm[1]]) * 10 + int(g[perm[2]]) for g in groups]
        if max(L) - min(L) <= 260:
            linear_hits += 1
        for k in (2, 3, 4):
            rems = [x % k for x in L]
            best_cnt = max(rems.count(r) for r in set(rems))
            if best_cnt >= 16 and (max(L) - min(L)) <= 245 * k:
                linear_hits += 1
        L9 = [9 * (10 * int(g[perm[0]]) + int(g[perm[1]])) + int(g[perm[2]]) for g in groups]
        if max(L9) - min(L9) <= 250:
            base9_hits += 1
    assert linear_hits == 0 and base9_hits == 0

    out = {
        "status": "REPLAY_OK",
        "groups": len(groups),
        "digits": len(s),
        "lag3_mod6": f"{lag3_mod6}/92",
        "lag3_mod3": f"{lag3_mod3}/92",
        "phase01_signed_pm6_vs_pm4": f"{signed_pm6_p01}/62 vs {signed_pm4_p01}/62",
        "phase1_missing_digits": [0, 5],
        "phase1_six_count": pos1.count(6),
        "phase1_16_runs": runs_16,
        "phase1_16_runs_mc": f"{mc_le_runs}/{mc_trials}",
        "phase1_tail_t17_t31": pos1_16[17:],
        "dc1890_60perm_linear_hits": linear_hits,
        "dc1890_60perm_base9_hits": base9_hits,
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
