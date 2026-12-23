#!/usr/bin/env python3
"""Standalone verification script for Cat #5474 (HCPortal 1064).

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
    "REPORT_cat5474.md",
    "cat5474_groups.tsv",
    "cat5474_key.tsv",
    "cat5474_verified.json",
    "replay_cat5474.py",
    "verify_cat5474.py",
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

    data = json.loads((HERE / "cat5474_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 5474 or data.get("hcportal_id") != 1064:
        errors.append("unexpected catalogue_id / hcportal_id")
    if data.get("verdict") != "FULL_BREAK":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat5474_groups.tsv").open("r", encoding="utf-8") as f:
        g_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat5474_key.tsv").open("r", encoding="utf-8") as f:
        k_rows = list(csv.DictReader(f, delimiter="\t"))

    if len(g_rows) != 9:
        errors.append(f"expected 9 cipher groups, got {len(g_rows)}")
    if len(k_rows) != 19:
        errors.append(f"expected 19 key rows, got {len(k_rows)}")

    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat5474.py")],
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

    print(f"VERIFY OK: cat5474 ({len(expected_files())} files, 9 groups, 63/63 forward match, 19 key rows, verdict=FULL_BREAK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
