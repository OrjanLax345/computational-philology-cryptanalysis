#!/usr/bin/env python3
"""Standalone verification script for S.M.S. Posen γα wireless (cat12003).

Works both in the working directory (with packet_manifest.json) and standalone
in the archive mirror (using STATIC_WHITELIST fallback).
MIT License: Copyright (c) 2026 Historical Cryptanalysis Contributors.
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
    "REPORT_cat12003.md",
    "cat12003_groups.tsv",
    "cat12003_verified.json",
    "replay_cat12003.py",
    "verify_cat12003.py",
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
    wl = expected_files()
    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1

    data = json.loads((HERE / "cat12003_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 12003:
        errors.append(f"unexpected catalogue_id: {data.get('catalogue_id')}")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat12003_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if len(rows) != 44:
        errors.append(f"expected 44 group rows (33 target + 11 context), got {len(rows)}")

    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat12003.py")],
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

    print(
        f"VERIFY OK: cat12003 ({len(wl)} files, 44 rows [33x4 target + 11x3 context], "
        f"exact repeats={{öhpw,zöλd}}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
