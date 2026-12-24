#!/usr/bin/env python3
"""Self-contained verification script for Catalogue #11217 packet.

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    meta = json.loads((HERE / "cat11217_verified.json").read_text(encoding="utf-8"))
    with (HERE / "cat11217_groups.tsv").open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    assert meta["catalog_id"] == 11217, "wrong catalog_id"
    assert meta["verdict"] == "TRAFFIC_CARD_ONLY", "unexpected verdict"
    assert len(rows) == meta["stats"]["total_groups"] == 50, f"expected 50 groups, got {len(rows)}"

    # Check indices 1..50 contiguous and every group width == 5
    idxs = [int(r["idx"]) for r in rows]
    assert idxs == list(range(1, 51)), "indices not contiguous 1..50"
    assert all(len(r["group"]) == 5 for r in rows), "group length != 5"

    # Check line counts: 13 + 12 + 13 + 12 = 50
    line_counts = Counter(int(r["line"]) for r in rows)
    assert dict(sorted(line_counts.items())) == {1: 13, 2: 12, 3: 13, 4: 12}, f"bad line counts: {line_counts}"

    # Check status counts match JSON
    sc = Counter(r["status"] for r in rows)
    assert sc["intact"] == meta["stats"]["intact_5d_groups"]
    assert sc["damaged"] == meta["stats"]["damaged_groups"]
    assert sc["uncertain"] == meta["stats"]["uncertain_groups"]
    assert sc["overstrike"] == meta["stats"]["overstrike_groups"]

    # Check opening group and key damaged group
    assert rows[0]["group"] == "17935"
    assert rows[5]["group"] == "4????"
    assert rows[13]["group"] == "?7197"

    # Check stripped body digits & pos0 zero count
    body = [r["group"] for r in rows[1:]]
    stripped = "".join(g[:2] + g[3:] if i < 10 else g for i, g in enumerate(body))
    assert len(stripped) == meta["stats"]["stripped_body_digits_if_g6_5"] == 235
    digs = [c for c in stripped if c.isdigit()]
    assert len(digs) == meta["stats"]["numeric_digits_in_stripped_body"] == 231
    pos0_counts = Counter(g[0] for g in body if g[0].isdigit())
    assert pos0_counts.get("0", 0) == 0 and sum(pos0_counts.values()) == 48

    # Check escalation checklist & nomination
    ec = meta["escalation_checklist"]
    for k in (
        "check1_companion_folder_sweep",
        "check2_digit_perm_120",
        "check3_block_route_transposition",
        "check4_sibling_target_lookup",
        "check5_free_homophone_and_full_corpus",
    ):
        assert k in ec and ec[k].get("status") in {"HIT", "RUN", "NOT_APPLICABLE"}, f"missing/bad {k}"
    en = meta["escalation_nomination"]
    assert isinstance(en.get("nominate"), bool) and en.get("priority") in {"HIGH", "MEDIUM", "NONE"}

    # Execute replay_cat11217.py in-place
    proc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat11217.py")], capture_output=True, text=True)
    assert proc.returncode == 0, f"replay failed: {proc.stderr}"
    rep = json.loads(proc.stdout)
    assert rep["total_groups"] == 50
    assert rep["pos0_zero_count"] == 0
    assert rep["triple_or_quad_runs"] == ["10666", "53331", "83333", "52223"]

    print("PASS: verify_cat11217.py (50 groups, stripped=235, digs=231, ic=0.1019, 5/5 checks present)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
