#!/usr/bin/env python3
"""Standalone replay script for Catalogue #12033 structural analysis."""
import csv
import json
import os
import random
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    with open(os.path.join(HERE, "cat12033_groups.tsv"), encoding="utf-8") as fp:
        rows = list(csv.DictReader(fp, delimiter="\t"))

    body = [r for r in rows if r["role"] == "BODY"]
    inds = [r for r in rows if r["role"] == "INDICATOR"]
    sers = [r for r in rows if r["role"] == "SERIAL"]
    clean = [r for r in rows if r["status"] == "CLEAN"]
    anoms = [r for r in rows if r["status"] != "CLEAN"]

    assert len(rows) == 670, len(rows)
    assert len(clean) == 652, len(clean)
    assert len(body) == 634, len(body)
    assert len(inds) == 9, len(inds)
    assert len(sers) == 9, len(sers)
    assert len(anoms) == 18, len(anoms)

    pos2_zeros = sum(1 for r in body if r["norm_group"][1] == "0")
    assert pos2_zeros == 0, pos2_zeros

    uniq_pages = sorted(set(r["page_d2d4d5"] for r in body))
    p_ints = [int(p) for p in uniq_pages]
    obs_adj = sum(1 for i in range(len(p_ints) - 1) if p_ints[i + 1] - p_ints[i] == 1)
    cells = Counter(v // 10 for v in p_ints)
    obs_cells = len(cells)
    obs_ge5 = sum(1 for c in cells.values() if c >= 5)

    rng = random.Random(42)
    mc_adj, mc_ge5 = [], []
    for _ in range(2000):
        samp = sorted(rng.sample(range(100, 1000), len(p_ints)))
        mc_adj.append(sum(1 for i in range(len(samp) - 1) if samp[i + 1] - samp[i] == 1))
        sc = Counter(v // 10 for v in samp)
        mc_ge5.append(sum(1 for c in sc.values() if c >= 5))

    f1169 = [r for r in body if r["frame"] == "1169"]
    other_set = set(r["norm_group"] for r in body if r["frame"] != "1169")
    other_pages = set(r["page_d2d4d5"] for r in body if r["frame"] != "1169")
    raw_hits = sum(1 for r in f1169 if r["raw_group"] in other_set)
    shift_hits = sum(1 for r in f1169 if r["norm_group"] in other_set)
    page_hits = sum(1 for r in f1169 if r["page_d2d4d5"] in other_pages)

    f1121 = [r for r in body if r["frame"] == "1121"]
    rest_set = set(r["norm_group"] for r in body if r["frame"] != "1121")
    rest_pages = set(r["page_d2d4d5"] for r in body if r["frame"] != "1121")
    f1121_pages = set(r["page_d2d4d5"] for r in f1121)
    f1121_d1_0 = sum(1 for r in f1121 if r["raw_group"] in rest_set)
    f1121_d1_1 = sum(
        1 for r in f1121
        if (str((int(r["raw_group"][0]) + 1) % 10) + r["raw_group"][1:]) in rest_set
    )

    out = {
        "total_tokens": len(rows),
        "clean_5d": len(clean),
        "body_tokens": len(body),
        "indicators": len(inds),
        "serials": {r["frame"]: r["raw_group"] for r in sers},
        "pos2_zero_in_body": pos2_zeros,
        "unique_pages_d2d4d5": len(uniq_pages),
        "f1169_raw_hits": raw_hits,
        "f1169_shifted_minus3_d1_hits": shift_hits,
        "f1169_page_hits": f"{page_hits}/{len(f1169)}",
        "f1121_page_overlap": f"{len(f1121_pages & rest_pages)}/{len(f1121_pages)}",
        "f1121_d1_plus0_hits": f1121_d1_0,
        "f1121_d1_plus1_hits": f1121_d1_1,
        "mc2000_adj_gaps_1": {"obs": obs_adj, "null_mean": round(sum(mc_adj) / 2000, 1), "p": sum(1 for x in mc_adj if x >= obs_adj) / 2000},
        "mc2000_cells_ge5": {"obs": obs_ge5, "null_mean": round(sum(mc_ge5) / 2000, 1), "p": sum(1 for x in mc_ge5 if x >= obs_ge5) / 2000},
        "active_d2d4_cells": obs_cells,
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
