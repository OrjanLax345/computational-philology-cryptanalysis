#!/usr/bin/env python3
"""Standalone packet verifier for Cat #4494.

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
    "REPORT_cat4494.md",
    "cat4494_groups.tsv",
    "cat4494_verified.json",
    "replay_cat4494.py",
    "verify_cat4494.py",
]


def main() -> int:
    mp = HERE / "packet_manifest.json"
    expected = list(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"]) if mp.exists() else list(STATIC_WHITELIST)
    missing = [fn for fn in expected if not (HERE / fn).is_file()]
    assert not missing, f"missing whitelisted files: {missing}"

    for fn in expected:
        raw = (HERE / fn).read_bytes()
        bad = [b for b in raw if b < 32 and b not in (9, 10, 13)]
        assert not bad, f"ASCII control bytes in {fn}: {bad[:5]}"

    ver = json.loads((HERE / "cat4494_verified.json").read_text(encoding="utf-8"))
    assert ver["catalogue_id"] == 4494
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"
    assert ver["m15_cipher_groups"] == 34
    assert ver["m155_cipher_groups"] == 23
    assert ver["escalation_nomination"]["nominate"] is False

    with (HERE / "cat4494_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    gids = [r["group_id"] for r in rows]
    assert len(gids) == len(set(gids)), "duplicate group_id"
    assert len(rows) == 36 + 24, len(rows)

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

    res = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat4494.py")], capture_output=True, text=True, check=True)
    rep = json.loads(res.stdout)
    assert rep["status"] == "REPLAY_OK"
    assert rep["combined_chars"] == 285
    assert set(rep["alphabet"]) == set("AEIOUPRTWZ")
    print("VERIFY_OK", json.dumps({**rep, "whitelist": len(expected), "disk_sha256": checked}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
