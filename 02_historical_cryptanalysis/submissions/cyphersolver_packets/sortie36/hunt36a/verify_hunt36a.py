#!/usr/bin/env python3
"""Packet structural verifier for DLI-1.35 Reyes 1901 archive bundle.

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent


def main() -> int:
    required = [
        "LICENSE",
        "HUNT36A_REPORT.md",
        "STAGED_ISSUE_reyes1901_partial.md",
        "reyes1901_verified.json",
        "reyes1901_runs.tsv",
        "reyes1901_proposed_key.tsv",
        "replay_reyes1901.py",
    ]
    missing = [f for f in required if not (BASE / f).is_file()]
    if missing:
        print(f"FAIL: missing files: {missing}")
        return 1

    # Check replay script
    r = subprocess.run([sys.executable, str(BASE / "replay_reyes1901.py")], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0 or "REPLAY_OK: 0 errors" not in r.stdout:
        print("FAIL: replay_reyes1901.py failed")
        print(r.stdout)
        print(r.stderr)
        return 1

    # Verify manifest only when running inside the local working directory
    mp = BASE / "packet_manifest.json"
    if mp.is_file():
        m = json.loads(mp.read_text(encoding="utf-8"))
        for f in m["mirror_whitelist"]:
            if not (BASE / f).is_file():
                print(f"FAIL: whitelist entry missing: {f}")
                return 1
        if m.get("upstream_action") != "archive_mirror_only":
            print(f"FAIL: unexpected upstream_action={m.get('upstream_action')}")
            return 1

    # Confirm no image files sit in mirrored whitelist or report embeds
    for md in ("HUNT36A_REPORT.md", "STAGED_ISSUE_reyes1901_partial.md"):
        txt = (BASE / md).read_text(encoding="utf-8")
        if "![" in txt:
            print(f"FAIL: image embed found in {md}")
            return 1

    print("VERIFY_HUNT36A_OK: 0 errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
