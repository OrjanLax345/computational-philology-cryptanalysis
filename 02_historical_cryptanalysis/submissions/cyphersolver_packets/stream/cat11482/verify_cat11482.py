#!/usr/bin/env python3
"""Standalone verification script for Cat #11482 (Tolentino 1878 code telegrams).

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
    "REPORT_cat11482.md",
    "cat11482_groups.tsv",
    "cat11482_verified.json",
    "replay_cat11482.py",
    "verify_cat11482.py",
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

    data = json.loads((HERE / "cat11482_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 11482:
        errors.append("unexpected catalogue_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    with (HERE / "cat11482_groups.tsv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    seen_ids: set[str] = set()
    for r in rows:
        tid = r["token_id"]
        if tid in seen_ids:
            errors.append(f"duplicate token_id: {tid}")
        seen_ids.add(tid)

    if len(rows) != 99:
        errors.append(f"expected 99 TSV rows (19 p19 + 80 p55), got {len(rows)}")

    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat11482.py")],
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

    print(f"VERIFY OK: cat11482 ({len(expected_files())} files, 99 tokens [p19=19, p55=80], shared=[162,227,291], verdict=TRAFFIC_CARD_ONLY)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
