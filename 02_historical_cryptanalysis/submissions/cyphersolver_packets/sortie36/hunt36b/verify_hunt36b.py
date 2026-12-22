#!/usr/bin/env python3
"""Verification suite for Cat #11849 (Hunt 36B) packet."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent

REQUIRED = [
    "LICENSE",
    "sr1907_key.tsv",
    "sr1907_slips.tsv",
    "sr1907_greek_tokens.tsv",
    "sr1907_verified.json",
    "replay_sr1907.py",
    "verify_hunt36b.py",
    "HUNT36B_REPORT.md",
    "STAGED_ISSUE_sr1907_cat11849.md",
]


def main() -> int:
    errors = 0
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            print(f"ERROR: missing required file {name}")
            errors += 1

    lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
    if "MIT License" not in lic or "Permission is hereby granted" not in lic:
        print("ERROR: LICENSE is not valid MIT License text")
        errors += 1

    ver = json.loads((ROOT / "sr1907_verified.json").read_text(encoding="utf-8"))
    if ver.get("verdict") != "PARTIAL_BREAK":
        print(f"ERROR: unexpected verdict {ver.get('verdict')!r}")
        errors += 1

    for doc_name in ("HUNT36B_REPORT.md", "STAGED_ISSUE_sr1907_cat11849.md"):
        text = (ROOT / doc_name).read_text(encoding="utf-8")
        if "![" in text:
            print(f"ERROR: image embed found in {doc_name}")
            errors += 1
        for fname, info in ver["deliverable_hashes"].items():
            actual_bytes = (ROOT / fname).stat().st_size
            actual_sha = hashlib.sha256((ROOT / fname).read_bytes()).hexdigest()
            if actual_bytes != info["bytes"] or actual_sha != info["sha256"]:
                print(f"ERROR: disk hash mismatch for {fname}")
                errors += 1
            if actual_sha not in text:
                print(f"ERROR: missing inline SHA-256 for {fname} in {doc_name}")
                errors += 1
        vj_sha = hashlib.sha256((ROOT / "sr1907_verified.json").read_bytes()).hexdigest()
        if vj_sha not in text:
            print(f"ERROR: missing inline SHA-256 for sr1907_verified.json in {doc_name}")
            errors += 1

    staged_txt = (ROOT / "STAGED_ISSUE_sr1907_cat11849.md").read_text(encoding="utf-8")
    if "STAGED ARCHIVE-ONLY" not in staged_txt[:300]:
        print("ERROR: STAGED ARCHIVE-ONLY banner missing at top of staged issue")
        errors += 1

    res = subprocess.run([sys.executable, str(ROOT / "replay_sr1907.py")], capture_output=True, text=True)
    print(res.stdout.strip())
    if res.returncode != 0:
        print(res.stderr.strip())
        errors += 1

    if errors:
        print(f"VERIFY_FAIL: {errors} errors")
        return 1
    print(f"VERIFY_OK: 0 errors (files={len(REQUIRED)} verdict={ver['verdict']} target_images={ver['counts']['target_images']} greek_tokens={ver['counts']['greek_tokens_tsv']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
