#!/usr/bin/env python3
"""Packet verifier for CDLIV Libro 2 (Aug 1893) Borthwick & Caslob research bundle.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent


def main() -> int:
    errors: list[str] = []
    required = [
        "LICENSE",
        "HUNT34A_REPORT.md",
        "limantour1893_verified.json",
        "codebook_matrix_28sources.tsv",
        "replay_limantour1893.py",
        "verify_hunt34a.py",
        "packet_manifest.json",
    ]
    for name in required:
        fp = ROOT / name
        if not fp.is_file() or fp.stat().st_size == 0:
            errors.append(f"missing or empty required file: {name}")

    mp = ROOT / "packet_manifest.json"
    if mp.is_file():
        m = json.loads(mp.read_text(encoding="utf-8"))
        if m.get("schema_version") != 2:
            errors.append(f"expected schema_version=2, got {m.get('schema_version')!r}")
        if m.get("upstream_action") != "archive_mirror_only":
            errors.append(f"expected upstream_action='archive_mirror_only', got {m.get('upstream_action')!r}")
        for rel in m.get("mirror_whitelist", []):
            p = ROOT / rel
            if not p.is_file():
                errors.append(f"whitelisted file missing: {rel}")

    jp = ROOT / "limantour1893_verified.json"
    if jp.is_file():
        d = json.loads(jp.read_text(encoding="utf-8"))
        if d.get("verdict") != "UNSOLVED_NEGATIVE_RESULT_WITH_CODEBOOK_FAMILY_ID":
            errors.append(f"unexpected verdict: {d.get('verdict')!r}")
        if len(d.get("codebook_matrix_28sources", [])) != 28:
            errors.append("expected 28 rows in codebook_matrix_28sources")
        if len(d.get("source_scans_sha256_not_redistributed", [])) != 7:
            errors.append("expected 7 scan SHA-256 records")

    proc = subprocess.run(
        [sys.executable, str(ROOT / "replay_limantour1893.py")],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0 or "REPLAY_OK: 0 errors" not in proc.stdout:
        errors.append(f"replay failed (rc={proc.returncode}): {proc.stdout} {proc.stderr}")

    if errors:
        for e in errors:
            print(f"VERIFY_ERROR: {e}")
        return 1

    print(proc.stdout.strip())
    print("VERIFY_OK: 0 errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
