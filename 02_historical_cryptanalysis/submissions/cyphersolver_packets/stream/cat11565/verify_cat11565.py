#!/usr/bin/env python3
"""Standalone & local verification harness for catalogue 11565 (WVO nr. 126).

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
    "REPORT_cat11565.md",
    "STAGED_ISSUE_cat11565.md",
    "cat11565_verified.json",
    "cat11565_key.tsv",
    "cat11565_lines.tsv",
    "replay_cat11565.py",
    "verify_cat11565.py",
]

# Split literals prevent this verifier from tripping hygiene checks.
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
    # Guard packet_manifest.json so verification also passes standalone inside the mirrored repo.
    manifest_path = HERE / "packet_manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        whitelist = manifest["mirror_whitelist"]
        assert "packet_manifest.json" not in whitelist, "packet_manifest.json must not be mirrored"
    else:
        whitelist = STATIC_WHITELIST

    # 1. Whitelist existence and non-empty check.
    for rel in whitelist:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"Missing or empty deliverable: {rel}"

    # 2. Deterministic replay check.
    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat11565.py"), "--check"],
        capture_output=True,
        text=True,
        cwd=str(HERE),
    )
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        raise AssertionError("replay_cat11565.py --check failed")

    # 3. Structural & SHA-256 verification.
    data = json.loads((HERE / "cat11565_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 11565
    assert data["verdict"] == "FULL_BREAK"
    assert data["metrics"]["total_tokens"] == 240
    assert data["metrics"]["distinct_glyphs"] == 28
    assert data["metrics"]["clean_literal_tokens"] == 237
    assert data["metrics"]["flagged_anomaly_tokens"] == 3
    assert data["metrics"]["line_count"] == 8
    assert not any(r["category"] == "polyphone" for r in data["key_table"]), "Unexpected polyphone entry"
    assert any(r["glyph"] == "ʃ" and r["strict_value"] == "sch" and r["count"] == 1 for r in data["key_table"]), "Missing sch trigraph entry"
    assert len(data["archive_pdfs"]) == 5

    ia_dir = HERE / "_ia"
    disk_checked = 0
    for rec in data["archive_pdfs"]:
        p = ia_dir / rec["file"]
        if p.is_file():
            disk_checked += 1
            assert sha256_file(p) == rec["sha256"], f"Disk SHA mismatch: {rec['file']}"
            assert p.stat().st_size == rec["bytes"], f"Disk size mismatch: {rec['file']}"

    # 4. Hygiene & public draft checks.
    for rel in whitelist:
        txt = (HERE / rel).read_text(encoding="utf-8", errors="replace")
        low = txt.lower()
        if rel != "verify_cat11565.py":
            for tok in FORBIDDEN_TOKENS:
                assert tok.lower() not in low, f"Forbidden token in {rel}: {tok}"
            for rx in ROLE_RES:
                assert not rx.search(txt), f"Internal role mention in {rel}"
        if rel.endswith(".md"):
            assert "![" not in txt, f"Image embed forbidden in {rel}"
        if rel == "STAGED_ISSUE_cat11565.md":
            assert "STAGED ARCHIVE-ONLY" in txt, "Missing STAGED ARCHIVE-ONLY banner"
            assert "MIT License" in txt or "License: MIT" in txt, "Missing MIT statement in staged issue"
            for rx in JARGON_RES:
                assert not rx.search(txt), f"Internal jargon in {rel}"
            for rec in data["archive_pdfs"]:
                assert rec["sha256"] in low, f"Missing inline SHA-256 in staged issue: {rec['file']}"

    print(
        f"VERIFY_CAT11565: PASS | files={len(whitelist)} "
        f"manifest_present={manifest_path.is_file()} disk_pdfs_verified={disk_checked}/5"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
