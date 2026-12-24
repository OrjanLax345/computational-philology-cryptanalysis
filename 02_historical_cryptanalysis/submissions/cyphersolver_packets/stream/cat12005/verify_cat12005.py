#!/usr/bin/env python3
"""Standalone packet verifier for Cat #12005.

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
STATIC_WHITELIST = ['LICENSE', 'REPORT_cat12005.md', 'cat12005_groups.tsv', 'cat12005_messages.tsv', 'cat12005_verified.json', 'replay_cat12005.py', 'verify_cat12005.py']


def main() -> int:
    mp = HERE / "packet_manifest.json"
    expected = list(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"]) if mp.exists() else list(STATIC_WHITELIST)
    missing = [fn for fn in expected if not (HERE / fn).is_file()]
    assert not missing, f"missing whitelisted files: {missing}"

    ver = json.loads((HERE / "cat12005_verified.json").read_text(encoding="utf-8"))
    assert ver["catalogue_id"] == 12005
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"
    assert ver["message_count"] == 7
    assert ver["escalation_nomination"]["nominate"] is True

    with (HERE / "cat12005_messages.tsv").open(encoding="utf-8") as f:
        msgs = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12005_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(msgs) == 7 and len(rows) == ver["total_tokens"]
    assert sum(int(m["token_count"]) for m in msgs) == len(rows)

    ia_dir = HERE / "_ia"
    checked = 0
    if ia_dir.is_dir():
        for src in ver["primary_sources"]:
            p = ia_dir / src["filename"]
            if p.is_file():
                assert hashlib.sha256(p.read_bytes()).hexdigest() == src["sha256"], src["filename"]
                checked += 1
        assert checked == len(ver["primary_sources"])

    rep = json.loads(subprocess.check_output([sys.executable, "-B", str(HERE / "replay_cat12005.py")], text=True))
    assert rep["status"] == "REPLAY_OK"
    assert rep["ic_5char"] == ver["ic_5char"]
    assert rep["ic_4char"] == ver["ic_4char"]
    assert rep["cipher_5char_count"] == ver["cipher_5char_count"]
    assert rep["cipher_4char_count"] == ver["cipher_4char_count"]
    assert rep["exact_repeats_5char"] == ver["exact_repeats_5char"]
    assert rep["marker_counts"] == ver["marker_counts"]
    print("VERIFY_OK", json.dumps({"messages": 7, "total_tokens": len(rows), "ic_5char": rep["ic_5char"], "whitelist": len(expected), "disk_sha256": checked}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
