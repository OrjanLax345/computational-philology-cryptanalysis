#!/usr/bin/env python3
"""Standalone verifier for Cat 12051 packet (passes inside mirror repo without packet_manifest.json).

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
    "REPORT_cat12051.md",
    "cat12051_groups.tsv",
    "cat12051_verified.json",
    "replay_cat12051.py",
    "verify_cat12051.py",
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

    rc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat12051.py")], check=False).returncode
    assert rc == 0, f"replay_cat12051.py exited {rc}"

    v = json.loads((HERE / "cat12051_verified.json").read_text(encoding="utf-8"))
    grps = read_tsv("cat12051_groups.tsv")

    assert v["catalogue_id"] == 12051
    assert v["verdict"] == "TRAFFIC_CARD_ONLY"
    assert len(grps) == v["counts"]["groups"] == 14
    assert len({r["group_id"] for r in grps}) == 14
    assert len(v["nara_scans"]) == 10
    assert not (HERE / "STAGED_ISSUE_CAT12051.md").exists(), "TRAFFIC_CARD_ONLY must omit STAGED_ISSUE"
    assert "![" not in (HERE / "REPORT_cat12051.md").read_text(encoding="utf-8")

    assert v["counts"]["even_vowels_p0_p2"] == 15
    assert v["counts"]["total_vowels_aeiou"] == 16
    assert v["counts"]["vowels_by_pos"][1] == 0
    assert v["counts"]["aligned_p2_vowels_exploratory"] == 14

    print(f"VERIFY PASS: Cat 12051 | groups={len(grps)} | scans={len(v['nara_scans'])} | even_vowels=15/16 | p_per4={v['permutation_mc']['p_mean_ic_per4']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
