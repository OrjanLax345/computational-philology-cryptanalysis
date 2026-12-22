#!/usr/bin/env python3
"""Packet verifier for VANGLO Cat #10758 FULL_BREAK & ANGLOVAL 1910.27.136 bundle.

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
        "HUNT35A_REPORT.md",
        "STAGED_ISSUE_vanglo_cat10758_full_break.md",
        "vanglo_sortie35a_verified.json",
        "clave_docena_vanglo_sortie35a.tsv",
        "replay_vanglo_35a.py",
        "verify_hunt35a.py",
    ]
    for name in required:
        fp = ROOT / name
        if not fp.is_file() or fp.stat().st_size == 0:
            errors.append(f"missing or empty required file: {name}")

    # Only check packet_manifest.json when running in the source directory (not mirrored bundle)
    mp = ROOT / "packet_manifest.json"
    if mp.is_file():
        m = json.loads(mp.read_text(encoding="utf-8"))
        if m.get("schema_version") != 2:
            errors.append(f"expected schema_version=2, got {m.get('schema_version')!r}")
        if m.get("upstream_action") != "archive_mirror_only":
            errors.append(f"expected upstream_action='archive_mirror_only', got {m.get('upstream_action')!r}")
        for rel in m.get("mirror_whitelist", []):
            if not (ROOT / rel).is_file():
                errors.append(f"whitelisted file missing: {rel}")

    proc = subprocess.run(
        [sys.executable, str(ROOT / "replay_vanglo_35a.py")],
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
