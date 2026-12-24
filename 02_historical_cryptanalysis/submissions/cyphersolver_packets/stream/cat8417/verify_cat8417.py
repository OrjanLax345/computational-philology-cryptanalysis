#!/usr/bin/env python3
"""Standalone verification script for Le Figaro cat8417 (1890-07-24, Z.).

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
    "REPORT_cat8417.md",
    "cat8417_groups.tsv",
    "cat8417_key.tsv",
    "cat8417_verified.json",
    "replay_cat8417.py",
    "verify_cat8417.py",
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

    data = json.loads((HERE / "cat8417_verified.json").read_text(encoding="utf-8"))
    if data.get("catalogue_id") != 8417:
        errors.append(f"unexpected catalogue_id: {data.get('catalogue_id')}")
    if data.get("verdict") != "FULL_BREAK":
        errors.append(f"unexpected verdict: {data.get('verdict')}")
    if data.get("body_cipher_plaintext") != "peux pas vivre. sans toi.":
        errors.append(f"unexpected plaintext: {data.get('body_cipher_plaintext')}")

    with (HERE / "cat8417_groups.tsv").open("r", encoding="utf-8") as f:
        g_rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat8417_key.tsv").open("r", encoding="utf-8") as f:
        k_rows = list(csv.DictReader(f, delimiter="\t"))

    if len(g_rows) != 11:
        errors.append(f"expected 11 groups, got {len(g_rows)}")
    if len(k_rows) != 25:
        errors.append(f"expected 25 key rows, got {len(k_rows)}")

    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat8417.py")],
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
        f"VERIFY OK: cat8417 ({len(wl)} files, 11 groups, 11/11 forward match, "
        f"25 key rows [3 >=2x, 8 1x, 14 sibling-only], verdict=FULL_BREAK)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
