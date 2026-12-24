#!/usr/bin/env python3
"""Standalone integrity verifier for Catalogue #12033 deliverables."""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat12033.md",
    "cat12033_frames.tsv",
    "cat12033_groups.tsv",
    "cat12033_page_blocks.tsv",
    "cat12033_verified.json",
    "replay_cat12033.py",
    "verify_cat12033.py",
]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    manifest_path = os.path.join(HERE, "packet_manifest.json")
    if os.path.exists(manifest_path):
        m = json.load(open(manifest_path, encoding="utf-8"))
        whitelist = m.get("mirror_whitelist", m.get("whitelist", STATIC_WHITELIST))
    else:
        whitelist = STATIC_WHITELIST

    missing = [f for f in whitelist if not os.path.exists(os.path.join(HERE, f))]
    if missing:
        print("MISSING:", missing)
        return 1

    ver = json.load(open(os.path.join(HERE, "cat12033_verified.json"), encoding="utf-8"))
    for fname, expected in ver.get("deliverable_sha256", {}).items():
        actual = sha256_file(os.path.join(HERE, fname))
        if actual != expected:
            print(f"HASH MISMATCH {fname}: expected={expected} actual={actual}")
            return 2

    # Check replay assertions
    import replay_cat12033
    rc = replay_cat12033.main()
    if rc != 0:
        return rc
    print("VERIFY_OK: all files present, hashes match, replay passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
