#!/usr/bin/env python3
"""Standalone packet verifier for Cat #4535 (7/7) & Cat #4536 p4 (11/11) 100% Full Breaks.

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
    "ISSUE_COMMENT_3722.md",
    "LICENSE",
    "REPORT_cat4535.md",
    "cat4535_4536_decodes.tsv",
    "cat4535_groups.tsv",
    "cat4535_verified.json",
    "replay_cat4535.py",
    "verify_cat4535.py",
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

    ver = json.loads((HERE / "cat4535_verified.json").read_text(encoding="utf-8"))
    assert ver["catalogue_id"] == 4535
    assert ver["verdict"] == "FULL_BREAK"
    assert ver["cat4535_coverage"] == "7/7 (100.0%)"
    assert ver["cat4536_p4_coverage"] == "11/11 (100.0%)"
    assert ver["total_full_break_groups"] == 18
    assert ver["total_codegroups_pooled"] == 63
    assert ver["sibling_catalogue_ids"] == [4533, 4534, 4536]

    with (HERE / "cat4535_4536_decodes.tsv").open(encoding="utf-8") as f:
        drows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(drows) == 18, len(drows)
    assert len({r["group_id"] for r in drows}) == 18

    with (HERE / "cat4535_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(rows) == 63, len(rows)
    assert len({r["group_id"] for r in rows}) == 63
    r06_grp = [r for r in rows if r["group_id"] == "4535-06"][0]
    r06_dec = [r for r in drows if r["group_id"] == "4535-06"][0]
    assert r06_grp["num_token"] == "13655" and r06_dec["num_token"] == "13655"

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

    res = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat4535.py")], capture_output=True, text=True, check=True)
    rep = json.loads(res.stdout)
    assert rep["status"] == "REPLAY_OK"
    assert rep["cat4535_decoded"] == "7/7"
    assert rep["cat4536_p4_decoded"] == "11/11"
    assert rep["unique_book_cells"] == 17
    assert rep["shared_cell_and_suffix_4535_p4"] == [["122", "19", "s"]]
    assert rep["d3_eq_1_pooled"] == "16/19"
    print("VERIFY_OK", json.dumps({**rep, "whitelist": len(expected), "disk_sha256": checked}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
