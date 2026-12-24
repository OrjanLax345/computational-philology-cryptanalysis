#!/usr/bin/env python3
"""Self-contained verification script for Catalogue #7095 packet.

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat7095.md",
    "cat7095_groups.tsv",
    "cat7095_verified.json",
    "replay_cat7095.py",
    "verify_cat7095.py",
]


def main() -> int:
    mp = HERE / "packet_manifest.json"
    wl = json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"] if mp.is_file() else STATIC_WHITELIST
    for fn in wl:
        assert (HERE / fn).is_file(), f"missing whitelisted file: {fn}"

    meta = json.loads((HERE / "cat7095_verified.json").read_text(encoding="utf-8"))
    with (HERE / "cat7095_groups.tsv").open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    assert meta["catalog_id"] == 7095
    assert meta["verdict"] == "TRAFFIC_CARD_ONLY"
    assert [int(r["id"]) for r in rows] == list(range(1, 33))
    assert rows[17]["token"] == "2279"

    ec = meta["escalation_checklist"]
    for k in (
        "check1_companion_folder_sweep",
        "check2_digit_perm_120",
        "check3_block_route_transposition",
        "check4_sibling_target_lookup",
        "check5_free_homophone_and_full_corpus",
    ):
        assert k in ec and ec[k].get("status") in {"HIT", "RUN", "NOT_APPLICABLE"}
    en = meta["escalation_nomination"]
    assert en["nominate"] is False and en["priority"] == "NONE" and en["hook_type"] == "none"

    proc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat7095.py")], capture_output=True, text=True)
    assert proc.returncode == 0, f"replay failed: {proc.stderr}"
    rep = json.loads(proc.stdout)
    st = meta["stats"]
    assert rep["cat7095_total_tokens"] == st["cat7095_total_tokens"] == 18
    assert rep["cat7095_four_digit_groups"] == st["cat7095_four_digit_groups"] == 15
    assert rep["sibling_11171_four_digit_groups"] == st["sibling_11171_four_digit_groups"] == 14
    assert rep["shared_exact_4d"] == st["shared_exact_4d_with_11171"] == ["3120", "8402"]
    assert rep["shared_d34"] == st["shared_d34_with_11171"] == ["02", "20", "27", "67"]
    assert rep["ic_7095_4d"] == st["ic_7095_4d"]
    assert rep["ic_11171_d34"] == st["ic_11171_d34"]
    assert rep["ic_pooled_d12"] == st["ic_pooled_d12"]
    assert rep["ic_pooled_d34"] == st["ic_pooled_d34"]

    print(f"PASS: verify_cat7095.py (whitelist={len(wl)}, tokens=18+14, shared_4d=3120/8402, 5/5 checks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
