#!/usr/bin/env python3
"""Standalone mirror-safe packet verifier for cat #11422.

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "CASLOB_CAT11422_REPORT.md",
    "cat11422_verified.json",
    "codebook_matrix_cat11422.tsv",
    "replay_cat11422.py",
    "verify_cat11422.py",
]

DISALLOWED_EXTS = (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".pdf", ".webp", ".bmp", ".gif")
FORBIDDEN = (
    "Users" + "\\" + "kabel",
    "Users" + "/" + "kabel",
    "papers" + "_2027",
    "file" + "://",
)
SHA256_RE = re.compile(r"^[0-9a-f]{64}$", re.IGNORECASE)


def main() -> int:
    errors: list[str] = []
    manifest_path = HERE / "packet_manifest.json"
    if manifest_path.is_file():
        wl = json.loads(manifest_path.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST)
    else:
        wl = STATIC_WHITELIST

    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
            continue
        if p.suffix.lower() in DISALLOWED_EXTS:
            errors.append(f"disallowed extension: {rel}")
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        for tok in FORBIDDEN:
            if tok.lower() in txt.lower():
                errors.append(f"forbidden token in {rel}: {tok}")

    vj = json.loads((HERE / "cat11422_verified.json").read_text(encoding="utf-8"))
    for s in vj.get("source_scans", []):
        if not SHA256_RE.match(str(s.get("sha256", ""))):
            errors.append(f"bad sha256 for {s.get('file')}")

    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat11422.py")],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        errors.append(f"replay failed: {proc.stdout.strip()} {proc.stderr.strip()}")

    if errors:
        for e in errors:
            print("ERROR:", e)
        print(f"VERIFY_FAIL: {len(errors)} errors")
        return 1

    print(f"VERIFY_OK: 0 errors ({len(wl)} whitelisted files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
