#!/usr/bin/env python3
"""Deterministic replay and parity check for Cat #7088 (Zweno 1922 complete dossier).

Recomputes every collation, frequency, phase, bigram, directional-asymmetry, and
shared-crib statistic directly from cat7088_groups.tsv and verifies exact parity
with cat7088_cell_stats.tsv and cat7088_verified.json.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pearson(xs: list[int], ys: list[int]) -> float:
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    cov = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    dx = sum((a - mx) ** 2 for a in xs)
    dy = sum((b - my) ** 2 for b in ys)
    return cov / math.sqrt(dx * dy) if dx > 0 and dy > 0 else 0.0


def cos_sim(c1: Counter, c2: Counter) -> float:
    ks = set(c1) & set(c2)
    if not ks:
        return 0.0
    num = sum(c1[k] * c2[k] for k in ks)
    d1 = math.sqrt(sum(v * v for v in c1.values()))
    d2 = math.sqrt(sum(v * v for v in c2.values()))
    return num / (d1 * d2) if d1 > 0 and d2 > 0 else 0.0


def main() -> int:
    groups_p = HERE / "cat7088_groups.tsv"
    cells_p = HERE / "cat7088_cell_stats.tsv"
    verified_p = HERE / "cat7088_verified.json"

    rows = []
    with groups_p.open("r", encoding="utf-8") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        assert hdr == [
            "uid", "cat_id", "message", "pos", "chisinau", "iasi",
            "consensus", "pair_hi", "pair_lo", "witness_status",
            "is_clean_stream", "note",
        ], f"Unexpected header: {hdr}"
        for line in f:
            parts = line.rstrip("\n").split("\t")
            assert len(parts) == 12, f"Bad row width: {parts}"
            rows.append(parts)

    clean_by_msg: dict[str, list[str]] = defaultdict(list)
    all_4d: list[str] = []
    for r in rows:
        is_clean = int(r[10])
        cons, hi, lo = r[6], r[7], r[8]
        if is_clean == 1:
            assert len(cons) == 4 and cons.isdigit(), f"Invalid clean group: {r}"
            assert hi == cons[:2] and lo == cons[2:], f"Pair split mismatch: {r}"
            clean_by_msg[r[2]].append(cons)
            all_4d.append(cons)

    all_2d = [x for g in all_4d for x in (g[:2], g[2:])]
    hi_2d = [g[:2] for g in all_4d]
    lo_2d = [g[2:] for g in all_4d]
    n_tok = len(all_2d)
    cnt = Counter(all_2d)
    cnt_hi = Counter(hi_2d)
    cnt_lo = Counter(lo_2d)
    per_msg = {m: Counter(x for g in gs for x in (g[:2], g[2:])) for m, gs in clean_by_msg.items()}

    seq_4 = {m: [x for g in clean_by_msg[m] for x in (g[:2], g[2:])] for m in ["87/ch", "12", "84/ch", "6"]}
    lctx: dict[str, Counter] = defaultdict(Counter)
    rctx: dict[str, Counter] = defaultdict(Counter)
    for s in seq_4.values():
        for i, t in enumerate(s):
            if i > 0:
                lctx[t][s[i - 1]] += 1
            if i + 1 < len(s):
                rctx[t][s[i + 1]] += 1

    # Verify cat7088_cell_stats.tsv exact cell-by-cell parity
    with cells_p.open("r", encoding="utf-8") as f:
        chdr = f.readline().rstrip("\n").split("\t")
        assert chdr == [
            "cell", "total", "hi_cnt", "lo_cnt", "m87_cnt",
            "m12_cnt", "m84_cnt", "m06_cnt", "uniq_left", "uniq_right",
        ]
        seen_cells = 0
        for line in f:
            p = line.rstrip("\n").split("\t")
            c = p[0]
            expected = [
                c, str(cnt[c]), str(cnt_hi[c]), str(cnt_lo[c]),
                str(per_msg["87/ch"][c]), str(per_msg["12"][c]),
                str(per_msg["84/ch"][c]), str(per_msg["6"][c]),
                str(len(lctx[c])), str(len(rctx[c])),
            ]
            assert p == expected, f"Cell stats mismatch on {c}: {p} != {expected}"
            seen_cells += 1
        assert seen_cells == 100, f"Expected 100 cells, got {seen_cells}"

    # Verify key statistics against cat7088_verified.json
    ver = json.loads(verified_p.read_text(encoding="utf-8"))
    st = ver["stats"]
    ic = sum(v * (v - 1) for v in cnt.values()) / (n_tok * (n_tok - 1))
    z_ic = (ic - 0.01) / math.sqrt(2 * 0.01 * 0.99 / (n_tok * (n_tok - 1)))
    r_hilo = pearson([cnt_hi[f"{i:02d}"] for i in range(100)], [cnt_lo[f"{i:02d}"] for i in range(100)])
    r_87_6 = pearson([per_msg["87/ch"][f"{i:02d}"] for i in range(100)], [per_msg["6"][f"{i:02d}"] for i in range(100)])
    r_87_12 = pearson([per_msg["87/ch"][f"{i:02d}"] for i in range(100)], [per_msg["12"][f"{i:02d}"] for i in range(100)])

    bgs = [(s[i], s[i + 1]) for s in seq_4.values() for i in range(len(s) - 1)]
    bc = Counter(bgs)
    bic = sum(v * (v - 1) for v in bc.values()) / (len(bgs) * (len(bgs) - 1))
    hi_cells = [c for c, v in cnt.items() if v >= 7]
    lr_csim = sum(cos_sim(lctx[c], rctx[c]) for c in hi_cells) / len(hi_cells)
    all_up = set((min(a, b), max(a, b)) for a, b in bc if a != b)
    asym = sum(abs(bc[(a, b)] - bc[(b, a)]) for a, b in all_up) / sum(bc[(a, b)] + bc[(b, a)] for a, b in all_up)

    assert len(rows) == ver["collation"]["total_raw_rows"] == 274
    assert len(all_4d) == st["clean_4d_groups"] == 267
    assert n_tok == st["clean_2d_tokens"] == 534
    assert len(cnt) == st["occupied_cells_00_99"] == 90
    assert abs(round(ic, 5) - st["pair_ic_even"]) < 1e-6
    assert abs(round(z_ic, 2) - st["pair_ic_even_z_vs_uniform"]) < 1e-3
    assert abs(round(r_hilo, 4) - st["pearson_r_hi_lo"]) < 1e-5
    assert abs(round(r_87_6, 4) - st["cross_msg_r_87_vs_6_shift0"]) < 1e-5
    assert abs(round(r_87_12, 4) - st["cross_msg_r_87_vs_12_shift0"]) < 1e-5
    assert abs(round(bic, 6) - st["bigram_ic_lag1"]) < 1e-7
    assert abs(round(lr_csim, 4) - st["directional_lr_csim_ge7"]) < 1e-5
    assert abs(round(asym, 4) - st["directional_bigram_asymmetry"]) < 1e-5

    # Verify shared opening crib & cross-message trigram verbatim
    assert seq_4["87/ch"][0:8] == ["21", "01", "43", "12", "34", "25", "32", "55"]
    assert seq_4["6"][0:7] == ["34", "43", "12", "60", "25", "32", "55"]
    assert seq_4["12"][25:28] == ["21", "01", "43"]

    print(
        f"REPLAY_OK: raw_rows={len(rows)} clean_4d={len(all_4d)} clean_2d={n_tok} "
        f"occ={len(cnt)}/100 ic={ic:.5f} (z={z_ic:+.2f}) r_hilo={r_hilo:+.4f} "
        f"r_87_6={r_87_6:+.4f} bic={bic:.6f} lr_csim={lr_csim:.4f} asym={asym:.4f}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
