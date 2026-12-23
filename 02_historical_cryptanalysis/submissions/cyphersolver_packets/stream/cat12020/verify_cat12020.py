#!/usr/bin/env python3
"""Standalone verifier for Cat 12020 packet (passes inside mirror repo without packet_manifest.json).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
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
    "REPORT_cat12020.md",
    "cat12020_groups.tsv",
    "cat12020_messages.tsv",
    "cat12020_verified.json",
    "replay_cat12020.py",
    "verify_cat12020.py",
]


def load_whitelist() -> list[str]:
    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        return list(json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST))
    return STATIC_WHITELIST


def read_tsv(name: str) -> list[dict[str, str]]:
    lines = [ln for ln in (HERE / name).read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main() -> int:
    for rel in load_whitelist():
        assert (HERE / rel).is_file(), f"Missing {rel}"

    rc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat12020.py")], check=False).returncode
    assert rc == 0, f"replay_cat12020.py exited {rc}"

    v = json.loads((HERE / "cat12020_verified.json").read_text(encoding="utf-8"))
    msgs = read_tsv("cat12020_messages.tsv")
    grps = read_tsv("cat12020_groups.tsv")

    assert v["catalogue_id"] == 12020
    assert v["verdict"] == "TRAFFIC_CARD_ONLY"
    assert len(msgs) == v["counts"]["total_messages"] == 13
    assert len(grps) == v["counts"]["total_numeric_groups"] == 168
    assert len(v["nara_scans"]) == 8
    assert not (HERE / "STAGED_ISSUE_CAT12020.md").exists(), "TRAFFIC_CARD_ONLY must omit STAGED_ISSUE"

    # Unique primary keys
    assert len({r["msg_id"] for r in msgs}) == len(msgs)
    assert len({r["token_id"] for r in grps}) == len(grps)

    # Per-sender filing-time monotonicity for PS serials (NOT globally monotonic across stations)
    ps_rows = v["statistics"]["ps_serials"]
    assert len(ps_rows) == 6
    by_sender: dict[str, list[tuple[str, str, int]]] = {}
    for row in ps_rows:
        by_sender.setdefault(row["from_stn"], []).append((row["date"], row["filing_time"], int(row["serial"])))
    for stn, items in by_sender.items():
        items_sorted = sorted(items, key=lambda t: (t[0], t[1]))
        vals = [t[2] for t in items_sorted]
        assert vals == sorted(vals), f"Non-monotonic serials for sender {stn}: {items_sorted}"
    assert [int(r["serial"]) for r in ps_rows] == [1074, 1114, 1124, 1105, 1127, 1156]

    # No image embeds
    report_txt = (HERE / "REPORT_cat12020.md").read_text(encoding="utf-8")
    assert "![" not in report_txt
    assert "z_839R_737x3.png" not in report_txt and "z_840R_737x3.png" not in report_txt

    print(f"VERIFY PASS: Cat 12020 | msgs={len(msgs)} | groups={len(grps)} | scans={len(v['nara_scans'])} | ps_by_sender={ {k: [t[2] for t in sorted(val)] for k, val in by_sender.items()} }")
    return 0


if __name__ == "__main__":
    sys.exit(main())
