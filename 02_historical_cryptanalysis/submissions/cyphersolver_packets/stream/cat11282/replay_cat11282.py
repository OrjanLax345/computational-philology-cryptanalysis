#!/usr/bin/env python3
"""Standalone stdlib replay of Cat #11282 (QY->B3 ADFGVX intercept, I.301.8.665 part 1, PDF pp. 97-98).

Recomputes group counts, character frequencies, chi-square vs. uniform 1/6,
even/odd contingency chi-square, digraph IC (offset 0 & 1), MC-2000 null mean,
and repeated 4-/5-grams directly from cat11282_groups.tsv and compares against
cat11282_verified.json.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADFGVX = "ADFGVX"


def chi2_uniform_6(s: str) -> float:
    n = len(s)
    exp = n / 6.0
    c = Counter(s)
    return sum((c[ch] - exp) ** 2 / exp for ch in ADFGVX)


def chi2_2x6(row1: list[int], row2: list[int]) -> float:
    s1, s2 = sum(row1), sum(row2)
    tot = s1 + s2
    stat = 0.0
    for j in range(6):
        col = row1[j] + row2[j]
        if col == 0:
            continue
        e1 = s1 * col / tot
        e2 = s2 * col / tot
        stat += (row1[j] - e1) ** 2 / e1 + (row2[j] - e2) ** 2 / e2
    return stat


def ic(s: str) -> float:
    n = len(s)
    if n < 2:
        return 0.0
    c = Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def digraph_ic(s: str) -> float:
    n = len(s) // 2
    if n < 2:
        return 0.0
    c = Counter(s[2 * i : 2 * i + 2] for i in range(n))
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def count_repeated_ngrams(s: str, k: int) -> int:
    pos: dict[str, int] = {}
    for i in range(len(s) - k + 1):
        sub = s[i : i + k]
        pos[sub] = pos.get(sub, 0) + 1
    return sum(1 for v in pos.values() if v > 1)


def main() -> int:
    errors: list[str] = []
    with (HERE / "cat11282_groups.tsv").open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat11282_chatter.tsv").open("r", encoding="utf-8", newline="") as f:
        chatter = list(csv.DictReader(f, delimiter="\t"))
    verified = json.loads((HERE / "cat11282_verified.json").read_text(encoding="utf-8"))

    ts = verified["transcription_summary"]
    st = verified["stats"]

    if len(rows) != ts["groups_total"]:
        errors.append(f"groups_total mismatch: {len(rows)} != {ts['groups_total']}")
    if len(chatter) != 12:
        errors.append(f"chatter rows mismatch: {len(chatter)} != 12")

    raw_s = "".join(r["literal"] for r in rows).upper()
    norm163 = "".join(r["norm_p_to_g"] for r in rows).upper()
    norm162 = "".join(r["norm_drop_p"] for r in rows).upper()
    raw151 = "".join(c for c in raw_s if c in ADFGVX)

    if len(raw_s) != ts["raw_chars"]:
        errors.append(f"raw_chars mismatch: {len(raw_s)} != {ts['raw_chars']}")
    if len(raw151) != ts["raw_in_adfgvx"]:
        errors.append(f"raw_in_adfgvx mismatch: {len(raw151)} != {ts['raw_in_adfgvx']}")
    if len(norm163) != 163 or len(norm162) != 162:
        errors.append(f"norm lengths unexpected: {len(norm163)}, {len(norm162)}")

    p97 = sum(1 for r in rows if int(r["pdf_page"]) == 97)
    p98 = sum(1 for r in rows if int(r["pdf_page"]) == 98)
    if p97 != ts["groups_p097"] or p98 != ts["groups_p098"]:
        errors.append(f"page split mismatch: p97={p97} p98={p98}")

    c_raw151 = {ch: raw151.count(ch) for ch in ADFGVX}
    c_n163 = {ch: norm163.count(ch) for ch in ADFGVX}
    c_n162 = {ch: norm162.count(ch) for ch in ADFGVX}
    if c_raw151 != st["raw_151_counts"]:
        errors.append(f"raw_151_counts mismatch: {c_raw151}")
    if c_n163 != st["norm_163_p_to_g_counts"]:
        errors.append(f"norm_163 counts mismatch: {c_n163}")
    if c_n162 != st["norm_162_drop_p_counts"]:
        errors.append(f"norm_162 counts mismatch: {c_n162}")

    for key, val in [
        ("raw_151_chi2_uniform", chi2_uniform_6(raw151)),
        ("norm_163_chi2_uniform", chi2_uniform_6(norm163)),
        ("norm_162_chi2_uniform", chi2_uniform_6(norm162)),
    ]:
        if abs(val - st[key]) > 0.02:
            errors.append(f"{key} mismatch: {val:.3f} vs {st[key]}")

    ev = [norm162[0::2].count(ch) for ch in ADFGVX]
    od = [norm162[1::2].count(ch) for ch in ADFGVX]
    if dict(zip(ADFGVX, ev)) != st["even_counts_norm_162"]:
        errors.append(f"even_counts mismatch: {dict(zip(ADFGVX, ev))}")
    if dict(zip(ADFGVX, od)) != st["odd_counts_norm_162"]:
        errors.append(f"odd_counts mismatch: {dict(zip(ADFGVX, od))}")
    eo_stat = chi2_2x6(ev, od)
    if abs(eo_stat - st["even_vs_odd_chi2"]) > 0.02:
        errors.append(f"even_vs_odd_chi2 mismatch: {eo_stat:.3f} vs {st['even_vs_odd_chi2']}")

    ic_val = ic(norm162)
    d0 = digraph_ic(norm162)
    d1 = digraph_ic(norm162[1:-1])
    if abs(ic_val - st["norm_162_ic"]) > 0.0005:
        errors.append(f"norm_162_ic mismatch: {ic_val:.4f} vs {st['norm_162_ic']}")
    if abs(d0 - st["digraph_ic_offset0_norm_162"]) > 0.0005:
        errors.append(f"digraph_ic_offset0 mismatch: {d0:.4f}")
    if abs(d1 - st["digraph_ic_offset1_norm_162"]) > 0.0005:
        errors.append(f"digraph_ic_offset1 mismatch: {d1:.4f}")

    # Recompute non-ADFGVX breakdown
    non_bd = dict(Counter(c for c in raw_s if c not in ADFGVX))
    if non_bd != ts["non_adfgvx_breakdown"]:
        errors.append(f"non_adfgvx_breakdown mismatch: {non_bd}")

    r5 = count_repeated_ngrams(norm163, 5)
    r4 = count_repeated_ngrams(norm163, 4)
    if r5 != st["repeated_5grams_norm_163"] or r4 != st["repeated_4grams_norm_163"]:
        errors.append(f"repeated ngrams mismatch: r5={r5} r4={r4}")

    # Fast MC-2000 null sanity check
    rng = random.Random(42)
    arr = list(norm162)
    nulls = []
    for _ in range(2000):
        rng.shuffle(arr)
        nulls.append(digraph_ic("".join(arr)))
    mc_mean = sum(nulls) / len(nulls)
    if abs(mc_mean - st["digraph_ic_mc2000_null_mean"]) > 0.001:
        errors.append(f"mc_mean drift: {mc_mean:.4f} vs {st['digraph_ic_mc2000_null_mean']}")

    if errors:
        for e in errors:
            print("REPLAY_FAIL:", e)
        return 1

    print(
        f"REPLAY_OK: groups={len(rows)} raw={len(raw_s)} adfgvx={len(raw151)} "
        f"chi2_n162={chi2_uniform_6(norm162):.2f} ic={ic_val:.4f} "
        f"dig_ic0={d0:.4f} dig_ic1={d1:.4f} mc_mean={mc_mean:.4f} "
        f"r5={r5} r4={r4} chatter={len(chatter)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
