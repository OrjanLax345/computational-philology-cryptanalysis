#!/usr/bin/env python3
"""Standalone packet verifier for Cat #12193.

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
    "LICENSE",
    "REPORT_cat12193.md",
    "cat12193_tokens.tsv",
    "cat12193_verified.json",
    "replay_cat12193.py",
    "verify_cat12193.py",
]


def main() -> int:
    mp = HERE / "packet_manifest.json"
    expected_files = list(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"]) if mp.exists() else list(STATIC_WHITELIST)
    missing = [fn for fn in expected_files if not (HERE / fn).is_file()]
    assert not missing, f"missing whitelisted files: {missing}"

    # Verify zero ASCII control characters (other than \t, \n, \r)
    for fn in expected_files:
        raw = (HERE / fn).read_bytes()
        bad = [b for b in raw if b < 32 and b not in (9, 10, 13)]
        assert not bad, f"ASCII control bytes in {fn}: {bad[:5]}"

    ver = json.loads((HERE / "cat12193_verified.json").read_text(encoding="utf-8"))
    assert ver["catalogue_id"] == 12193
    assert ver["verdict"] == "FULL_BREAK"
    assert ver["novelty_claim"] is False
    assert ver["prior_solution_status"] == "ALREADY_PUBLISHED_EXTERNALLY"
    assert ver["message_count"] == 3
    assert ver["total_codegroups"] == 79
    assert ver["escalation_nomination"]["nominate"] is False

    with (HERE / "cat12193_tokens.tsv").open(encoding="utf-8") as f:
        toks = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(toks) == 79, len(toks)
    tids = [r["token_id"] for r in toks]
    assert len(tids) == len(set(tids)), "duplicate token_id"

    # Conditional local _ia/ SHA-256 verification
    ia_dir = HERE / "_ia"
    checked_scans = 0
    if ia_dir.is_dir():
        for src in ver["primary_sources"]:
            p = ia_dir / src["filename"]
            if p.is_file():
                digest = hashlib.sha256(p.read_bytes()).hexdigest()
                assert digest == src["sha256"], f"SHA-256 mismatch on {p.name}: {digest} != {src['sha256']}"
                checked_scans += 1
        assert checked_scans == len(ver["primary_sources"]), f"only {checked_scans}/{len(ver['primary_sources'])} scans checked"

    res = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat12193.py")],
        capture_output=True, text=True, check=True,
    )
    rep = json.loads(res.stdout)
    assert rep["status"] == "REPLAY_OK"
    assert rep["raw_roundtrip_ok"] == 79
    assert rep["used_roundtrip_ok"] == 79
    assert rep["emended_diffs"] == len(ver["witness_discrepancies"])
    print("VERIFY_OK", json.dumps({**rep, "whitelist": len(expected_files), "disk_sha256": checked_scans}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
