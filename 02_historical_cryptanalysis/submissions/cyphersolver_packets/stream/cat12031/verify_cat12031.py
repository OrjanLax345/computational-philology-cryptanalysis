#!/usr/bin/env python3
"""Standalone packet verifier for Cat #12031.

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
STATIC_WHITELIST = ['LICENSE', 'REPORT_cat12031.md', 'cat12031_messages.tsv', 'cat12031_sb6_pages.tsv', 'cat12031_tokens.tsv', 'cat12031_verified.json', 'replay_cat12031.py', 'verify_cat12031.py']


def main() -> int:
    mp = HERE / "packet_manifest.json"
    if mp.exists():
        expected_files = list(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"])
    else:
        expected_files = list(STATIC_WHITELIST)
    missing = [fn for fn in expected_files if not (HERE / fn).is_file()]
    assert not missing, f"missing whitelisted files: {missing}"

    ver = json.loads((HERE / "cat12031_verified.json").read_text(encoding="utf-8"))
    assert ver["catalogue_id"] == 12031
    assert ver["verdict"] == "FULL_BREAK"
    assert ver["message_count"] == 5
    assert ver["total_codegroups"] == 339
    assert ver["sb6_half_pages_unused"] == 0
    assert ver["escalation_nomination"]["nominate"] is False

    with (HERE / "cat12031_messages.tsv").open(encoding="utf-8") as f:
        msgs = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12031_tokens.tsv").open(encoding="utf-8") as f:
        toks = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12031_sb6_pages.tsv").open(encoding="utf-8") as f:
        sb6_rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))

    assert len(msgs) == 5, len(msgs)
    assert len(toks) == 339, len(toks)
    assert sum(int(m["token_count"]) for m in msgs) == 339
    assert len(ver["primary_sources"]) == 6
    assert len(ver["witness_discrepancies"]) >= 5

    # Assert 0 unused SB6 half-pages (attested-only discipline)
    used_sb6 = {
        row["bam_token"][0] + row["bam_token"][2] + row["bam_token"][4]
        for row in toks
        if row["msg_id"] == "cat12031-04" and 4 <= int(row["idx"]) <= 41
    }
    listed_sb6 = {r["sb6_page"] for r in sb6_rows}
    assert len(sb6_rows) == len(listed_sb6), "duplicate SB6 page rows"
    assert listed_sb6 <= used_sb6, f"unused SB6 rows present: {sorted(listed_sb6 - used_sb6)}"
    assert len(sb6_rows) == ver["sb6_half_pages_loaded"]

    # Verify local _ia/ TIFF SHA-256s when running inside local workspace
    ia_dir = HERE / "_ia"
    checked_scans = 0
    if ia_dir.is_dir():
        for src in ver["primary_sources"]:
            p = ia_dir / src["filename"]
            if p.is_file():
                digest = hashlib.sha256(p.read_bytes()).hexdigest()
                assert digest == src["sha256"], f"SHA-256 mismatch on {p.name}: {digest} != {src['sha256']}"
                checked_scans += 1
        assert checked_scans == len(ver["primary_sources"]), f"only {checked_scans}/{len(ver['primary_sources'])} local scans checked"

    res = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat12031.py")],
        capture_output=True, text=True, check=True,
    )
    rep = json.loads(res.stdout)
    assert rep["status"] == "REPLAY_OK"
    assert rep["sb4_decoded"] == ver["sb4_decoded_groups"]
    assert rep["sb7_decoded"] == ver["sb7_decoded_groups"]
    assert rep["sb6_half_pages"] == len(sb6_rows)
    print("VERIFY_OK", json.dumps({**rep, "whitelist": len(expected_files), "disk_sha256": checked_scans}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
