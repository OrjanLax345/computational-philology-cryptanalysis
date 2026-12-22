#!/usr/bin/env python3
"""Packet structural verifier for Molina 1906 + Carranza 1913 archive bundle.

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
        "HUNT37A_REPORT.md",
        "STAGED_ISSUE_molina1906_partial.md",
        "hunt37a_verified.json",
        "molina1906_key.tsv",
        "molina1906_telegrams.tsv",
        "carranza1913_runs.tsv",
        "replay_hunt37a.py",
    ]
    missing = [f for f in required if not (BASE / f).is_file()]
    if missing:
        print(f"FAIL: missing files: {missing}")
        return 1

    r = subprocess.run([sys.executable, str(BASE / "replay_hunt37a.py")], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0 or "REPLAY_OK: 0 errors" not in r.stdout:
        print("FAIL: replay_hunt37a.py failed")
        print(r.stdout)
        print(r.stderr)
        return 1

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

    for md in ("HUNT37A_REPORT.md", "STAGED_ISSUE_molina1906_partial.md"):
        if "![" in (BASE / md).read_text(encoding="utf-8"):
            print(f"FAIL: image embed found in {md}")
            return 1

    print("VERIFY_HUNT37A_OK: 0 errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
