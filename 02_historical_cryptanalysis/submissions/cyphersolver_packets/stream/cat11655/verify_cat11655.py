#!/usr/bin/env python3
"""Standalone packet verifier for cat11655 (pc_hcp_181).

Supports both local manifest validation and standalone execution via
STATIC_WHITELIST when packet_manifest.json is absent.
MIT License: Copyright (c) 2026.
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
    "REPORT_cat11655.md",
    "cat11655_verified.json",
    "cat11655_groups.tsv",
    "replay_cat11655.py",
    "verify_cat11655.py",
]

DISALLOWED_EXTS = (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".pdf", ".webp", ".bmp", ".gif")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$", re.IGNORECASE)
FORBIDDEN_TOKENS = (
    "Users" + "\\" + "kabel",
    "Users" + "/" + "kabel",
    "C:" + "\\" + "Users",
    "C:" + "/" + "Users",
    "papers" + "_2027",
    "projects" + "\\" + "test",
    "projects" + "/" + "test",
    "file" + "://",
    "BUREAU" + "-8",
)


def get_whitelist() -> list[str]:
    mf = HERE / "packet_manifest.json"
    if mf.is_file():
        data = json.loads(mf.read_text(encoding="utf-8"))
        wl = data.get("mirror_whitelist")
        if isinstance(wl, list) and wl:
            return [str(x) for x in wl]
    return list(STATIC_WHITELIST)


def main() -> int:
    whitelist = get_whitelist()
    for rel in whitelist:
        p = HERE / rel
        assert p.is_file(), f"Missing whitelisted file: {rel}"
        assert not rel.lower().endswith(DISALLOWED_EXTS), f"Disallowed extension: {rel}"
        text = p.read_text(encoding="utf-8", errors="replace")
        for tok in FORBIDDEN_TOKENS:
            assert tok not in text, f"Forbidden token {tok!r} in {rel}"

    vdata = json.loads((HERE / "cat11655_verified.json").read_text(encoding="utf-8"))
    assert vdata["catalogue_id"] == 11655
    assert vdata["verdict"] == "TRAFFIC_CARD_ONLY"
    assert vdata["license"] == "MIT"
    assert len(vdata["source_scans"]) == 2
    for scan in vdata["source_scans"]:
        assert SHA256_RE.match(scan["sha256"]), f"Bad SHA-256 for {scan['filename']}"

    rep = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat11655.py")],
        cwd=str(HERE),
        capture_output=True,
        text=True,
        check=False,
    )
    if rep.returncode != 0:
        print(rep.stdout)
        print(rep.stderr, file=sys.stderr)
        return rep.returncode
    print(rep.stdout.strip())
    print(f"VERIFY PASS: cat11655 ({len(whitelist)} whitelisted files, standalone-safe)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
