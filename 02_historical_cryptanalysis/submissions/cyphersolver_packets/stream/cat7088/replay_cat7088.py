#!/usr/bin/env python3
"""Standalone stdlib replay of Cat #7088 (Zweno 4-digit/2-digit radiograms No. 87/ch & No. 12).

Recomputes cross-copy collation stats, deduplicated 2-digit pair IC & z-score,
occupied/empty cell counts, 00..49 vs 50..99 split, Pearson r(d1d2, d3d4),
and d1-vs-d3 / d2-vs-d4 homogeneity chi-square directly from cat7088_groups.tsv
and verifies parity with cat7088_verified.json.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import math
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ic(seq: list[str]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def pearson_r(x: list[float], y: list[float]) -> float:
    n = len(x)
    mx = sum(x) / n
    my = sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx and dy else 0.0


def chi2_2x10(a: list[int], b: list[int]) -> float:
    sa, sb = sum(a), sum(b)
    tot = sa + sb
    stat = 0.0
    for j in range(10):
        col = a[j] + b[j]
        if col == 0:
            continue
        ea = sa * col / tot
        eb = sb * col / tot
        stat += (a[j] - ea) ** 2 / ea + (b[j] - eb) ** 2 / eb
    return stat


def main() -> int:
    errors: list[str] = []
    with (HERE / "cat7088_groups.tsv").open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    verified = json.loads((HERE / "cat7088_verified.json").read_text(encoding="utf-8"))
    st = verified["stats"]
    col = verified["collation"]

    m87_rows = [r for r in rows if r["message"] == "87/ch"]
    m12_rows = [r for r in rows if r["message"] == "12"]
    if len(m87_rows) != col["m87_total_groups"] or len(m12_rows) != col["m12_total_groups"]:
        errors.append(f"message count mismatch: 87={len(m87_rows)} 12={len(m12_rows)}")

    m87_ov = [r for r in m87_rows if r["chisinau_p57_58"] and r["iasi_p61_62"]]
    m87_mt = sum(1 for r in m87_ov if r["chisinau_p57_58"] == r["iasi_p61_62"])
    m12_ov = [r for r in m12_rows if r["chisinau_p57_58"] and r["iasi_p61_62"] and r["witness_status"] != "IASI_ONLY"]
    m12_mt = sum(1 for r in m12_ov if r["chisinau_p57_58"] == r["iasi_p61_62"])
    if (len(m87_ov), m87_mt) != (col["m87_overlap_groups"], col["m87_exact_matches"]):
        errors.append(f"m87 collation mismatch: {len(m87_ov)}/{m87_mt}")
    if (len(m12_ov), m12_mt) != (col["m12_overlap_groups"], col["m12_exact_matches"]):
        errors.append(f"m12 collation mismatch: {len(m12_ov)}/{m12_mt}")

    m87 = [r["consensus"] for r in m87_rows]
    m12 = [r["consensus"] for r in m12_rows]
    pool = m87 + m12
    uniq_pool = list(dict.fromkeys(pool))
    if len(pool) != st["pool_4digit_total"] or len(uniq_pool) != st["pool_4digit_unique"]:
        errors.append(f"pool size mismatch: {len(pool)}/{len(uniq_pool)}")

    raw_pairs = [p for g in pool for p in (g[:2], g[2:])]
    u12 = [g[:2] for g in uniq_pool]
    u34 = [g[2:] for g in uniq_pool]
    u_all = u12 + u34

    ic_raw = ic(raw_pairs)
    ic_u = ic(u_all)
    n = len(u_all)
    p0 = 0.01
    z_u = (ic_u - p0) / math.sqrt(2 * p0 * (1 - p0) / (n * (n - 1)))
    if abs(ic_raw - st["pair_ic_raw_262"]) > 0.0005:
        errors.append(f"pair_ic_raw_262 mismatch: {ic_raw:.4f}")
    if abs(ic_u - st["pair_ic_uniq4d_246"]) > 0.0005:
        errors.append(f"pair_ic_uniq4d_246 mismatch: {ic_u:.4f}")
    if abs(z_u - st["pair_ic_uniq4d_z_vs_uniform"]) > 0.05:
        errors.append(f"z mismatch: {z_u:.2f}")

    occ = len(set(u_all))
    if occ != st["occupied_cells_00_99"]:
        errors.append(f"occupied_cells mismatch: {occ}")
    lo = sum(1 for x in u_all if int(x) < 50)
    hi = len(u_all) - lo
    if lo != st["low_00_49_count"] or hi != st["high_50_99_count"]:
        errors.append(f"low/hi mismatch: {lo}/{hi}")

    c12 = [float(u12.count(f"{i:02d}")) for i in range(100)]
    c34 = [float(u34.count(f"{i:02d}")) for i in range(100)]
    r_val = pearson_r(c12, c34)
    if abs(r_val - st["pearson_r_d1d2_vs_d3d4"]) > 0.001:
        errors.append(f"pearson_r mismatch: {r_val:.4f}")

    d1 = [sum(1 for g in uniq_pool if g[0] == str(i)) for i in range(10)]
    d3 = [sum(1 for g in uniq_pool if g[2] == str(i)) for i in range(10)]
    d2 = [sum(1 for g in uniq_pool if g[1] == str(i)) for i in range(10)]
    d4 = [sum(1 for g in uniq_pool if g[3] == str(i)) for i in range(10)]
    if abs(chi2_2x10(d1, d3) - st["d1_vs_d3_chi2"]) > 0.05:
        errors.append(f"d1_vs_d3_chi2 mismatch: {chi2_2x10(d1, d3):.2f}")
    if abs(chi2_2x10(d2, d4) - st["d2_vs_d4_chi2"]) > 0.05:
        errors.append(f"d2_vs_d4_chi2 mismatch: {chi2_2x10(d2, d4):.2f}")

    p87 = {p for g in m87 for p in (g[:2], g[2:])}
    p12 = {p for g in m12 for p in (g[:2], g[2:])}
    if len(p87 & p12) != st["pair_vocab_overlap_m87_m12"]:
        errors.append(f"pair overlap mismatch: {len(p87 & p12)}")
    if sorted(set(m87) & set(m12)) != st["group_4d_overlap_m87_m12"]:
        errors.append(f"4d overlap mismatch: {sorted(set(m87) & set(m12))}")

    if errors:
        for e in errors:
            print("REPLAY_FAIL:", e)
        return 1

    print(
        f"REPLAY_OK: m87={len(m87)} ({m87_mt}/{len(m87_ov)}) m12={len(m12)} ({m12_mt}/{len(m12_ov)}) "
        f"uniq4d={len(uniq_pool)} ic_u={ic_u:.4f} (z=+{z_u:.2f}) r={r_val:.4f} "
        f"occ={occ}/100 lo50={lo}/{len(u_all)} ({100*lo/len(u_all):.1f}%)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
