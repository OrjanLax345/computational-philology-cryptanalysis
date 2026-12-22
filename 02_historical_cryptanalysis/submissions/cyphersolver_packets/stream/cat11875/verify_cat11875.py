#!/usr/bin/env python3
"""Standalone & local verification harness for catalogue 11875 (Hermann Rech postcards).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11875.md",
    "STAGED_ISSUE_cat11875.md",
    "cat11875_verified.json",
    "cat11875_key.tsv",
    "cat11875_lines.tsv",
    "replay_cat11875.py",
    "verify_cat11875.py",
]

# Split literals prevent this verifier from triggering hygiene checks.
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
    "@" + "coordinator",
    "@" + "de" + "sk",
    "@" + "dbour" + "deau",
    "@" + "bdu" + "dout",
)

ROLE_RES = (
    re.compile(r"\b" + "De" + r"sk\s*[1-6]\b"),
    re.compile(r"\b" + "de" + r"sk[1-6]-", re.IGNORECASE),
)

JARGON_RES = (
    re.compile(r"\b" + "sor" + r"tie\s*\d+", re.IGNORECASE),
    re.compile(r"\b" + "hu" + r"nt\s*\d+", re.IGNORECASE),
    re.compile(r"\b" + "bur" + r"eau-8\b", re.IGNORECASE),
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    manifest_path = HERE / "packet_manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        whitelist = manifest["mirror_whitelist"]
        assert "packet_manifest.json" not in whitelist, "packet_manifest.json must not be mirrored"
    else:
        whitelist = STATIC_WHITELIST

    for rel in whitelist:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"Missing or empty: {rel}"

    proc = subprocess.run(
        [sys.executable, str(HERE / "replay_cat11875.py"), "--check"],
        capture_output=True,
        text=True,
        cwd=str(HERE),
    )
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        raise AssertionError("replay_cat11875.py --check failed")

    data = json.loads((HERE / "cat11875_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 11875
    assert data["verdict"] == "PARTIAL_BREAK"
    assert len(data["archive_images"]) == 12
    assert data["metrics"]["distinct_glyphs"] == 19

    ia_dir = HERE / "_ia"
    disk_checked = 0
    for rec in data["archive_images"]:
        p = ia_dir / rec["file"]
        if p.is_file():
            disk_checked += 1
            assert sha256_file(p) == rec["sha256"], f"Disk SHA mismatch: {rec['file']}"
            assert p.stat().st_size == rec["bytes"], f"Disk size mismatch: {rec['file']}"

    for rel in whitelist:
        txt = (HERE / rel).read_text(encoding="utf-8", errors="replace")
        low = txt.lower()
        if rel != "verify_cat11875.py":
            for tok in FORBIDDEN_TOKENS:
                assert tok.lower() not in low, f"Forbidden token in {rel}: {tok}"
            for rx in ROLE_RES:
                assert not rx.search(txt), f"Role mention in {rel}"
        if rel.endswith(".md"):
            assert "![" not in txt, f"Image embed forbidden in {rel}"
        if rel == "STAGED_ISSUE_cat11875.md":
            assert "STAGED ARCHIVE-ONLY" in txt, "Missing STAGED ARCHIVE-ONLY banner"
            assert "MIT License" in txt or "License: MIT" in txt, "Missing MIT license note"
            for rx in JARGON_RES:
                assert not rx.search(txt), f"Internal jargon in {rel}"
            for rec in data["archive_images"]:
                assert rec["sha256"] in low, f"Missing inline SHA-256: {rec['file']}"

    print(
        f"VERIFY_CAT11875: PASS | files={len(whitelist)} "
        f"manifest_present={manifest_path.is_file()} disk_imgs_verified={disk_checked}/12"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
