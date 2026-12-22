#!/usr/bin/env python3
"""Standalone & local verification harness for catalogue 11856 (HAB Cod. Guelf. 236.10 Extrav., f. 55r).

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
    "REPORT_cat11856.md",
    "cat11856_verified.json",
    "cat11856_lines.tsv",
    "cat11856_glyph_notes.tsv",
    "cat11856_tests.tsv",
    "replay_cat11856.py",
    "verify_cat11856.py",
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

    proc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat11856.py")], capture_output=True, text=True, check=False)
    assert proc.returncode == 0, f"replay_cat11856.py failed: {proc.stdout}\n{proc.stderr}"

    data = json.loads((HERE / "cat11856_verified.json").read_text(encoding="utf-8"))
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    assert data["upstream_action"] == "archive_mirror_only"

    # TSV parity checks
    for fname, key_col, rows, check_col in [
        ("cat11856_lines.tsv", "line_id", data["lines"], "raw_spaced"),
        ("cat11856_glyph_notes.tsv", "note_id", data["glyph_notes"], "token"),
        ("cat11856_tests.tsv", "test_id", data["tests_run"], "result"),
    ]:
        tlines = [ln for ln in (HERE / fname).read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
        tmap = {r[key_col]: r for r in csv.DictReader(tlines, delimiter="\t")}
        assert len(tmap) == len(rows), f"{fname} row count mismatch"
        for row in rows:
            assert tmap[row[key_col]][check_col] == row[check_col], f"{fname} drift on {row[key_col]}"

    # Hygiene checks
    for rel in whitelist:
        txt = (HERE / rel).read_text(encoding="utf-8")
        if rel != "verify_cat11856.py":
            for tok in FORBIDDEN_TOKENS:
                assert tok.lower() not in txt.lower(), f"Forbidden token {tok!r} in {rel}"
            for rx in ROLE_RES + JARGON_RES:
                assert rx.search(txt) is None, f"Forbidden jargon/role in {rel}"

    report = (HERE / "REPORT_cat11856.md").read_text(encoding="utf-8")
    assert "![" not in report, "Image embed found in report"
    m = data["metrics"]
    for needle in [
        "TRAFFIC_CARD_ONLY",
        f"`{m['total_chars']}`",
        f"`{m['ic_raw_norm']:.5f}`",
        f"`{m['chi2_by_lang']['German']}`",
        f"`z = {m['ic_z_vs_german']}`",
    ]:
        assert needle in report, f"Report missing {needle!r}"
    for a in data["archive_sources"]:
        assert a["sha256"] in report, f"Report missing SHA-256 for {a['file']}"

    print(f"PASS: verify_cat11856.py ({len(whitelist)} whitelisted files, replay EXIT 0, JSON/TSV/report synced, hygiene clean)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
