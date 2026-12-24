#!/usr/bin/env python3
"""Standalone verification script for PT/MPR/ASP/CX025/087 (cat11766).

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
    "REPORT_cat11766.md",
    "cat11766_groups.tsv",
    "cat11766_verified.json",
    "replay_cat11766.py",
    "verify_cat11766.py",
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

    data = json.loads((HERE / "cat11766_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 11766:
        errors.append(f"unexpected catalogue_id: {data.get('catalogue_id')}")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat11766_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if len(rows) != 47:
        errors.append(f"expected 47 group rows, got {len(rows)}")

    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat11766.py")],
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
        f"VERIFY OK: cat11766 ({len(wl)} files, 47 groups [43x5 + 4x2], "
        f"pos-4 missing={{3,6,9}}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
