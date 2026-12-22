#!/usr/bin/env python3
"""Standalone & local verification harness for catalogue 11659 (PT/MPR/AOC/CX081/007).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11659.md",
    "cat11659_verified.json",
    "cat11659_tokens.tsv",
    "cat11659_groups.tsv",
    "replay_cat11659.py",
    "verify_cat11659.py",
]

FORBIDDEN_TOKENS = (
    "Users" + "\\" + "kabel",
    "Users" + "/" + "kabel",
    "C:" + "\\" + "Users",
    "C:" + "/" + "Users",
    "papers" + "_2027",
    "projects" + "\\" + "test",
    "projects" + "/" + "test",
    "file" + "://",
    "BUREAU" + "-8",
    "@" + "coordinator",
    "@" + "de" + "sk",
    "@" + "dbour" + "deau",
    "@" + "bdu" + "dout",
)

ROLE_RES = (
    re.compile(r"\b" + "De" + r"sk\s*[1-6]\b"),
    re.compile(r"\b" + "de" + r"sk[1-6]-", re.IGNORECASE),
)

JARGON_RES = (
    re.compile(r"\b" + "sor" + r"tie\s*\d+", re.IGNORECASE),
    re.compile(r"\b" + "hu" + r"nt\s*\d+", re.IGNORECASE),
    re.compile(r"\b" + "bur" + r"eau-8\b", re.IGNORECASE),
)


def main() -> int:
    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        manifest = json.loads(mp.read_text(encoding="utf-8"))
        whitelist = manifest["mirror_whitelist"]
        assert "packet_manifest.json" not in whitelist, "packet_manifest.json must not be mirrored"
        assert not manifest.get("public_drafts"), "TRAFFIC_CARD_ONLY must not have public_drafts"
    else:
        whitelist = STATIC_WHITELIST

    for rel in whitelist:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"Missing or empty deliverable: {rel}"

    proc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat11659.py")], capture_output=True, text=True, check=False)
    assert proc.returncode == 0, f"replay_cat11659.py failed: {proc.stdout}\n{proc.stderr}"

    data = json.loads((HERE / "cat11659_verified.json").read_text(encoding="utf-8"))
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    assert data["upstream_action"] == "archive_mirror_only"

    # TSV parity checks
    tlines = [ln for ln in (HERE / "cat11659_tokens.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    tmap = {int(r["token_idx"]): r for r in csv.DictReader(tlines, delimiter="\t")}
    assert len(tmap) == len(data["tokens"]), "tokens TSV row count mismatch"
    for row in data["tokens"]:
        assert tmap[row["token_idx"]]["token"] == row["token"]
        assert tmap[row["token_idx"]]["kind"] == row["kind"]
        assert tmap[row["token_idx"]]["ticked"] == row["ticked"]

    glines = [ln for ln in (HERE / "cat11659_groups.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    gmap = {r["group"]: r for r in csv.DictReader(glines, delimiter="\t")}
    assert len(gmap) == len(data["unique_groups"]), "groups TSV row count mismatch"
    for row in data["unique_groups"]:
        assert int(gmap[row["group"]]["count"]) == row["count"]
        assert gmap[row["group"]]["d2d3"] == row["d2d3"]

    for rel in whitelist:
        txt = (HERE / rel).read_text(encoding="utf-8")
        if rel != "verify_cat11659.py":
            for tok in FORBIDDEN_TOKENS:
                assert tok.lower() not in txt.lower(), f"Forbidden token {tok!r} in {rel}"
            for rx in ROLE_RES + JARGON_RES:
                assert rx.search(txt) is None, f"Forbidden jargon/role in {rel}"

    report = (HERE / "REPORT_cat11659.md").read_text(encoding="utf-8")
    assert "![" not in report, "Image embed found in report"
    m = data["metrics"]
    for needle in [
        "TRAFFIC_CARD_ONLY",
        f"`{m['code_groups_total']}`",
        f"`{m['code_groups_unique']}`",
        f"`{m['d2_in_2_5_count']}/{m['code_groups_total']}`",
        "03850 44755",
        "joze paias",
    ]:
        assert needle in report, f"Report missing {needle!r}"
    for a in data["archive_sources"]:
        assert a["sha256"] in report, f"Report missing SHA-256 for {a['file']}"

    print(f"PASS: verify_cat11659.py ({len(whitelist)} whitelisted files, replay EXIT 0, JSON/TSV/report synced, hygiene clean)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
