#!/usr/bin/env python3
"""Standalone verification script for Cat #7183 (HCPortal 1072).

Works both in the working directory (with packet_manifest.json) and standalone
in the archive mirror (using STATIC_WHITELIST fallback).
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat7183.md",
    "cat7183_groups.tsv",
    "cat7183_verified.json",
    "replay_cat7183.py",
    "verify_cat7183.py",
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

    data = json.loads((HERE / "cat7183_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 7183 or data.get("hcportal_id") != 1072:
        errors.append("unexpected catalogue_id / hcportal_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat7183_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    seen_ids: set[str] = set()
    for r in rows:
        tid = r["token_id"]
        if tid in seen_ids:
            errors.append(f"duplicate token_id: {tid}")
        seen_ids.add(tid)

    if len(rows) != 37:
        errors.append(f"expected 37 TSV rows (36 shorthand+punct + 1 date), got {len(rows)}")

    # Confirm visually distinct forms remain strictly unmerged.
    shapes = {r["shape_class"] for r in rows}
    required_distinct = [
        "curve_L_loop_dot",
        "curve_L_loop_dash",
        "circle_o",
        "circle_o_cleft",
        "vert_full",
        "vert_halved",
        "vert_crossed_wave",
        "arch_over_n",
        "cup_n_inside",
        "wave_3arch",
        "cross_stop",
        "stem_arch_dots_cap",
    ]
    for s in required_distinct:
        if s not in shapes:
            errors.append(f"missing unmerged shape_class: {s}")

    # Run deterministic replay script.
    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat7183.py")],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        errors.append(f"replay failed: {proc.stdout} {proc.stderr}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    print(f"VERIFY OK: cat7183 ({len(expected_files())} files, {len(rows)} TSV rows, verdict=TRAFFIC_CARD_ONLY)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
