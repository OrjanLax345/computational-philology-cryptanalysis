#!/usr/bin/env python3
"""Standalone verification script for Cat #5476 (HCPortal 1112).

Works both with packet_manifest.json and standalone in the archive mirror
using STATIC_WHITELIST fallback.
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat5476.md",
    "cat5476_verified.json",
    "cat5476_key.tsv",
    "cat5476_lines.tsv",
    "replay_cat5476.py",
    "verify_cat5476.py",
]


def expected_files() -> list[str]:
    mf = HERE / "packet_manifest.json"
    if mf.is_file():
        data = json.loads(mf.read_text(encoding="utf-8"))
        wl = data.get("mirror_whitelist")
        if isinstance(wl, list) and wl:
            return list(wl)
    return list(STATIC_WHITELIST)


def main() -> int:
    errors: list[str] = []
    for rel in expected_files():
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    data = json.loads((HERE / "cat5476_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 5476 or data.get("hcportal_id") != 1112:
        errors.append("unexpected catalogue_id / hcportal_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat5476_key.tsv").open("r", encoding="utf-8") as f:
        key_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat5476_lines.tsv").open("r", encoding="utf-8") as f:
        line_rows = list(csv.DictReader(f, delimiter="\t"))

    all_toks: list[str] = []
    for lr in line_rows:
        toks = lr["tokens_separated"].split()
        if len(toks) != int(lr["token_count"]):
            errors.append(f"{lr['line_id']} token_count mismatch")
        if sum(1 for t in toks if t == "OCCL") != int(lr["occluded_count"]):
            errors.append(f"{lr['line_id']} occluded_count mismatch")
        all_toks.extend(toks)

    counts = Counter(all_toks)
    seen_low: set[str] = set()
    for kr in key_rows:
        g = kr["glyph"]
        if g.lower() in seen_low:
            errors.append(f"duplicate case-insensitive key: {g}")
        seen_low.add(g.lower())
        if int(kr["count"]) != counts[g]:
            errors.append(f"count mismatch for {g}: key={kr['count']} lines={counts[g]}")

    clear = [t for t in all_toks if t != "OCCL"]
    cnt_c = Counter(clear)
    ic = round(sum(c * (c - 1) for c in cnt_c.values()) / (len(clear) * (len(clear) - 1)), 4)

    m = data.get("metrics", {})
    if m.get("clear_tokens") != len(clear):
        errors.append("metrics.clear_tokens mismatch")
    if m.get("distinct_clear_glyphs") != len(cnt_c):
        errors.append("metrics.distinct_clear_glyphs mismatch")
    if m.get("index_of_coincidence_clear") != ic:
        errors.append(f"IC mismatch: json={m.get('index_of_coincidence_clear')} calc={ic}")

    # Confirm visually distinct double-stroke signs remain unmerged
    for req in ("N_double", "M_arch", "H_stroke", "c_plain", "c_dot", "n_arch", "n_dot"):
        if req not in counts:
            errors.append(f"expected unmerged glyph missing: {req}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat5476 verified ({len(line_rows)} lines, {len(clear)} clear tokens, "
        f"{counts['OCCL']} occluded, {len(cnt_c)} distinct glyphs, IC={ic}, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
