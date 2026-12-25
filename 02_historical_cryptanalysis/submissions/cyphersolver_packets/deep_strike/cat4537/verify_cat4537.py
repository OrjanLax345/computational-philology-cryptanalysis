#!/usr/bin/env python3
"""Standalone verifier for Cat #4537 (Casa Comum 06748.140, 25 May 1911) Tier-2 Traffic Card packet.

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
    "REPORT_cat4537.md",
    "cat4537_groups.tsv",
    "cat4537_verified.json",
    "replay_cat4537.py",
    "verify_cat4537.py",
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

    ver = json.loads((HERE / "cat4537_verified.json").read_text(encoding="utf-8"))
    assert ver["catalogue_id"] == 4537
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"
    assert ver["total_groups"] == 19
    assert ver["total_digits"] == 95

    with (HERE / "cat4537_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(rows) == 19 and len({r["group_id"] for r in rows}) == 19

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

    res = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat4537.py")], capture_output=True, text=True, check=True)
    rep = json.loads(res.stdout)
    assert rep["status"] == "REPLAY_OK"
    assert rep["lag3_mod6"] == "39/92"
    assert rep["dc1890_60perm_linear_hits"] == 0
    assert rep["dc1890_60perm_base9_hits"] == 0
    print("VERIFY_OK", json.dumps({**rep, "whitelist": len(expected), "disk_sha256": checked}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
