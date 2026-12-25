#!/usr/bin/env python3
"""Standalone verifier for Cat #4532 (23/23) + Cat #4536 p3 ('indecifravel') Full Break packet.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATIC_WHITELIST = [
    "ISSUE_COMMENT_3722_p3.md",
    "ISSUE_DRAFT_cat4532.md",
    "LICENSE",
    "REPORT_cat4532.md",
    "cat4532_decodes.tsv",
    "cat4532_verified.json",
    "cat4536_p3_decodes.tsv",
    "replay_cat4532.py",
    "verify_cat4532.py",
]


def main() -> int:
    mp = HERE / "packet_manifest.json"
    expected = list(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"]) if mp.exists() else list(STATIC_WHITELIST)
    missing = [fn for fn in expected if not (HERE / fn).is_file()]
    assert not missing, f"missing files: {missing}"

    for fn in expected:
        raw = (HERE / fn).read_bytes()
        bad = [b for b in raw if b < 32 and b not in (9, 10, 13)]
        assert not bad, f"ASCII control chars in {fn}: {bad[:5]}"

    ver = json.loads((HERE / "cat4532_verified.json").read_text(encoding="utf-8"))
    assert ver["catalogue_id"] == 4532
    assert ver["verdict"] == "FULL_BREAK"
    assert ver["cat4532_exact_groups"] == 22
    assert ver["cat4532_documented_slip_groups"] == 1
    assert ver["cat4532_total_groups"] == 23
    assert ver["cat4536_p3_context_resolved"] == "6/7"

    with (HERE / "cat4532_decodes.tsv").open(encoding="utf-8") as f:
        r32 = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(r32) == 23 and len({r["group_id"] for r in r32}) == 23

    with (HERE / "cat4536_p3_decodes.tsv").open(encoding="utf-8") as f:
        r36 = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(r36) == 7 and len({r["group_id"] for r in r36}) == 7

    ia_dir = HERE / "_ia"
    checked = 0
    if ia_dir.is_dir():
        for src in ver["primary_sources"]:
            p = ia_dir / src["filename"]
            if p.is_file():
                d = hashlib.sha256(p.read_bytes()).hexdigest()
                assert d == src["sha256"], f"SHA-256 mismatch {p.name}"
                checked += 1
        assert checked == len(ver["primary_sources"]), f"only {checked}/{len(ver['primary_sources'])}"

    res = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat4532.py")], capture_output=True, text=True, check=True)
    rep = json.loads(res.stdout)
    assert rep["status"] == "REPLAY_OK"
    assert rep["cat4532_exact"] == 22
    assert rep["cat4532_documented_slip"] == 1
    assert rep["cat4536_p3_context_resolved"] == "6/7"
    print("VERIFY_OK", json.dumps({**rep, "whitelist": len(expected), "disk_sha256": checked}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
