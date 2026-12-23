#!/usr/bin/env python3
"""Standalone verification script for Cat #7199 (HCPortal 1334 / pc_hcp_15).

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
    "REPORT_cat7199.md",
    "cat7199_verified.json",
    "cat7199_key.tsv",
    "cat7199_lines.tsv",
    "replay_cat7199.py",
    "verify_cat7199.py",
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

    data = json.loads((HERE / "cat7199_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 7199 or data.get("hcportal_id") != 1334:
        errors.append("unexpected catalogue_id / hcportal_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat7199_key.tsv").open("r", encoding="utf-8") as f:
        key_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat7199_lines.tsv").open("r", encoding="utf-8") as f:
        line_rows = list(csv.DictReader(f, delimiter="\t"))

    seq = ""
    for lr in line_rows:
        if len(lr["letters"]) != int(lr["letter_count"]):
            errors.append(f"{lr['line_id']} letter_count mismatch")
        seq += lr["letters"]

    cnt = Counter(seq)
    seen: set[str] = set()
    for kr in key_rows:
        ch = kr["letter"]
        if ch.lower() in seen:
            errors.append(f"duplicate letter key: {ch}")
        seen.add(ch.lower())
        if int(kr["count"]) != cnt[ch]:
            errors.append(f"count mismatch for {ch}: key={kr['count']} lines={cnt[ch]}")

    n = len(seq)
    ic = round(sum(c * (c - 1) for c in cnt.values()) / (n * (n - 1)), 4)
    m = data.get("metrics", {})
    if m.get("transcribed_letters") != n:
        errors.append("metrics.transcribed_letters mismatch")
    if m.get("distinct_letters") != len(cnt):
        errors.append("metrics.distinct_letters mismatch")
    if m.get("index_of_coincidence") != ic:
        errors.append(f"IC mismatch: json={m.get('index_of_coincidence')} calc={ic}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(
        f"PASS: cat7199 verified ({len(line_rows)} lines, {n} letters, "
        f"{len(cnt)} distinct, IC={ic}, verdict={data['verdict']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
