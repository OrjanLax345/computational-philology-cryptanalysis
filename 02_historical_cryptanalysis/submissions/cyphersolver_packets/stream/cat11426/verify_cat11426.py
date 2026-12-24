#!/usr/bin/env python3
"""Standalone mirror-safe verifier for cat11426 packet.

MIT License: Copyright (c) 2026 OrjanLax345.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11426.md",
    "cat11426_tokens.tsv",
    "cat11426_verified.json",
    "replay_cat11426.py",
    "verify_cat11426.py",
]


def main() -> int:
    errors: list[str] = []
    manifest_path = HERE / "packet_manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        whitelist = list(manifest.get("mirror_whitelist", STATIC_WHITELIST))
    else:
        whitelist = list(STATIC_WHITELIST)

    for rel in whitelist:
        p = HERE / rel
        if not p.is_file():
            errors.append(f"Missing whitelisted file: {rel}")

    verified_path = HERE / "cat11426_verified.json"
    if verified_path.is_file():
        data = json.loads(verified_path.read_text(encoding="utf-8"))
        if data.get("cat_id") != 11426:
            errors.append(f"Unexpected cat_id: {data.get('cat_id')!r}")
        if data.get("verdict") != "TRAFFIC_CARD_ONLY":
            errors.append(f"Unexpected verdict: {data.get('verdict')!r}")
        ec = data.get("escalation_checklist", {})
        for k in (
            "check1_companion_folder_sweep",
            "check2_digit_perm_120",
            "check3_block_route_transposition",
            "check4_sibling_target_lookup",
            "check5_free_homophone_and_full_corpus",
        ):
            if k not in ec:
                errors.append(f"Missing escalation_checklist key: {k}")

    replay = HERE / "replay_cat11426.py"
    if replay.is_file():
        proc = subprocess.run([sys.executable, "-B", str(replay)], capture_output=True, text=True)
        if proc.returncode != 0:
            errors.append(f"replay_cat11426.py failed ({proc.returncode}): {proc.stdout} {proc.stderr}")

    if errors:
        print("VERIFY_FAIL:", len(errors), "errors")
        for e in errors:
            print("  -", e)
        return 1

    print(f"VERIFY_OK: 0 errors ({len(whitelist)} files verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
