#!/usr/bin/env python3
"""Standalone packet verifier for Cat #12002.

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
STATIC_WHITELIST = ['LICENSE', 'REPORT_cat12002.md', 'cat12002_groups.tsv', 'cat12002_messages.tsv', 'cat12002_verified.json', 'replay_cat12002.py', 'verify_cat12002.py']


def main() -> int:
    mp = HERE / "packet_manifest.json"
    expected = list(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"]) if mp.exists() else list(STATIC_WHITELIST)
    missing = [fn for fn in expected if not (HERE / fn).is_file()]
    assert not missing, f"missing whitelisted files: {missing}"

    ver = json.loads((HERE / "cat12002_verified.json").read_text(encoding="utf-8"))
    assert ver["catalogue_id"] == 12002
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"
    assert ver["message_count"] == 4
    assert ver["total_groups"] == 50
    assert ver["clean_4char_groups"] == 49
    assert ver["escalation_nomination"]["nominate"] is True

    with (HERE / "cat12002_messages.tsv").open(encoding="utf-8") as f:
        msgs = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12002_groups.tsv").open(encoding="utf-8") as f:
        grps = list(csv.DictReader(f, delimiter="\t"))
    assert len(msgs) == 4 and len(grps) == 50
    assert sum(int(m["group_count"]) for m in msgs) == 50

    ia_dir = HERE / "_ia"
    checked = 0
    if ia_dir.is_dir():
        for src in ver["primary_sources"]:
            p = ia_dir / src["filename"]
            if p.is_file():
                d = hashlib.sha256(p.read_bytes()).hexdigest()
                assert d == src["sha256"], f"SHA-256 mismatch on {p.name}"
                checked += 1
        assert checked == len(ver["primary_sources"])

    rep = json.loads(subprocess.check_output([sys.executable, "-B", str(HERE / "replay_cat12002.py")], text=True))
    assert rep["status"] == "REPLAY_OK"
    assert rep["ic_clean4"] == ver["ic_clean4"]
    assert rep["distinct_symbols"] == ver["distinct_symbols_clean4"]
    assert rep["exact_repeats"] == ver["exact_group_repeats"]
    assert rep["internal_dup_count"] == len(ver["groups_with_internal_repeat"])
    for k in ("pos_0", "pos_1", "pos_2", "pos_3"):
        assert rep["position_stats"][k]["chi2_30"] == ver["position_stats"][k]["chi2_30"]
        assert rep["position_stats"][k]["ic"] == ver["position_stats"][k]["ic"]

    print("VERIFY_OK", json.dumps({"messages": 4, "total_groups": 50, "ic_clean4": rep["ic_clean4"], "whitelist": len(expected), "disk_sha256": checked}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
