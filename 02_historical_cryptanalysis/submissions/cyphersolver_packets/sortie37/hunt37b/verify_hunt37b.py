#!/usr/bin/env python3
"""Verification suite for Cat #11857 (Hunt 37B) packet."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent

REQUIRED = [
    "LICENSE",
    "ritthaler1681_key.tsv",
    "ritthaler1681_folios.tsv",
    "ritthaler1681_sweep.tsv",
    "ritthaler1681_verified.json",
    "replay_ritthaler1681.py",
    "verify_hunt37b.py",
    "HUNT37B_REPORT.md",
    "STAGED_ISSUE_ritthaler1681_cat11857.md",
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

    ver = json.loads((ROOT / "ritthaler1681_verified.json").read_text(encoding="utf-8"))
    if ver.get("verdict") != "FULL_BREAK":
        print(f"ERROR: unexpected verdict {ver.get('verdict')!r}")
        errors += 1

    for doc_name in ("HUNT37B_REPORT.md", "STAGED_ISSUE_ritthaler1681_cat11857.md"):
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
        vj_sha = hashlib.sha256((ROOT / "ritthaler1681_verified.json").read_bytes()).hexdigest()
        if vj_sha not in text:
            print(f"ERROR: missing inline SHA-256 for ritthaler1681_verified.json in {doc_name}")
            errors += 1
        # Check all primary source hashes inline
        for group in (ver["primary_hashes"]["pages"], ver["primary_hashes"]["extra_max"]):
            for info in group:
                if info["sha256"] not in text:
                    print(f"ERROR: missing inline SHA-256 for {info['file']} in {doc_name}")
                    errors += 1
        if ver["primary_hashes"]["facsimile.xml"]["sha256"] not in text:
            print(f"ERROR: missing inline SHA-256 for facsimile.xml in {doc_name}")
            errors += 1

    staged_txt = (ROOT / "STAGED_ISSUE_ritthaler1681_cat11857.md").read_text(encoding="utf-8")
    if "STAGED ARCHIVE-ONLY" not in staged_txt[:300]:
        print("ERROR: STAGED ARCHIVE-ONLY banner missing at top of staged issue")
        errors += 1

    res = subprocess.run([sys.executable, str(ROOT / "replay_ritthaler1681.py")], capture_output=True, text=True)
    print(res.stdout.strip())
    if res.returncode != 0:
        print(res.stderr.strip())
        errors += 1

    if errors:
        print(f"VERIFY_FAIL: {errors} errors")
        return 1
    print(f"VERIFY_OK: 0 errors (files={len(REQUIRED)} verdict={ver['verdict']} cipher_folios=9 sweep=128)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
