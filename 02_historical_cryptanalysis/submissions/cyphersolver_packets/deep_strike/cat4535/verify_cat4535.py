#!/usr/bin/env python3
"""Standalone packet verifier for Cat #4535 (deep-strike cluster #4533/#4534/#4535/#4536).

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
    "ISSUE_DRAFT_cat4535.md",
    "LICENSE",
    "REPORT_cat4535.md",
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
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"
    assert ver["total_codegroups_pooled"] == 63
    assert ver["upstream_anchor_pool"]["unique_cells"] == 306
    assert ver["sibling_catalogue_ids"] == [4533, 4534, 4536]

    with (HERE / "cat4535_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    gids = [r["group_id"] for r in rows]
    assert len(gids) == len(set(gids)), "duplicate group_id"
    assert len(rows) == 63, len(rows)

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
    assert rep["total_pooled_groups"] == 63
    assert rep["d3_eq_1_pooled"] == "16/19"
    assert rep["shared_cell_and_suffix_4535_p4"] == [["122", "19", "s"]]
    assert rep["plural_s_counts_4535_p4"] == [3, 2]
    assert rep["valid_K_4534_238pp"] == [11, 14]
    assert rep["valid_K_4533_214pp_vocab"] == [190, 213]
    print("VERIFY_OK", json.dumps({**rep, "whitelist": len(expected), "disk_sha256": checked}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
