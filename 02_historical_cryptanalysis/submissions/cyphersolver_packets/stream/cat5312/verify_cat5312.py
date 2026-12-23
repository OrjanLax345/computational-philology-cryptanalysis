#!/usr/bin/env python3
"""Standalone verification script for Cat #5312 (HCPortal 1099).

Works both in the working directory (with packet_manifest.json) and standalone
in the archive mirror (using STATIC_WHITELIST fallback).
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
    "REPORT_cat5312.md",
    "cat5312_verified.json",
    "cat5312_key.tsv",
    "cat5312_lines.tsv",
    "replay_cat5312.py",
    "verify_cat5312.py",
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

    data = json.loads((HERE / "cat5312_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 5312 or data.get("hcportal_id") != 1099:
        errors.append("unexpected catalogue_id / hcportal_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat5312_key.tsv").open("r", encoding="utf-8") as f:
        key_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat5312_lines.tsv").open("r", encoding="utf-8") as f:
        line_rows = list(csv.DictReader(f, delimiter="\t"))

    tokens: list[str] = []
    for lr in line_rows:
        toks = lr["tokens_separated"].split()
        if len(toks) != int(lr["token_count"]):
            errors.append(f"line {lr['line']} token_count mismatch")
        tokens.extend(toks)

    counts = Counter(tokens)
    seen_glyphs: set[str] = set()
    key_total = 0
    for kr in key_rows:
        g = kr["glyph"]
        if g in seen_glyphs:
            errors.append(f"duplicate glyph in key TSV: {g}")
        seen_glyphs.add(g)
        c = int(kr["count"])
        if c != counts[g]:
            errors.append(f"count mismatch for {g}: key={c} lines={counts[g]}")
        key_total += c

    if key_total != len(tokens):
        errors.append(f"total token mismatch: key={key_total} lines={len(tokens)}")

    # Ensure visually distinct variants remain unmerged
    required_distinct = [
        "V_plain", "v_hook",
        "e_dot_below", "e_dot_above",
        "corner_TR", "corner_TL", "perp",
        "C", "arc_R",
        "mu_2", "w_3",
        "y_tail", "u_sharp",
    ]
    for g in required_distinct:
        if g not in seen_glyphs:
            errors.append(f"missing distinct variant in key TSV: {g}")

    m = data.get("metrics", {})
    if m.get("transcribed_tokens") != len(tokens):
        errors.append("metrics.transcribed_tokens mismatch")
    if m.get("distinct_glyphs_strict") != len(counts):
        errors.append("metrics.distinct_glyphs_strict mismatch")

    n = len(tokens)
    ic_calc = round(sum(c * (c - 1) for c in counts.values()) / (n * (n - 1)), 4)
    if m.get("index_of_coincidence_strict") != ic_calc:
        errors.append(f"IC mismatch: json={m.get('index_of_coincidence_strict')} calc={ic_calc}")

    if data.get("negative_rule_tests", {}).get("readable_plaintext_hits"):
        errors.append("unexpected readable plaintext hit reported")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat5312 verified ({len(line_rows)} lines, {len(tokens)} tokens, "
        f"{len(counts)} strict glyphs, IC={ic_calc}, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
