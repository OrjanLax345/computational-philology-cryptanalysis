#!/usr/bin/env python3
"""Standalone & local verification harness for catalogue 11855 (HAB Cod. Guelf. 22 Noviss. 8°, p. 438).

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
    "REPORT_cat11855.md",
    "cat11855_verified.json",
    "cat11855_lines.tsv",
    "cat11855_scribal_notes.tsv",
    "replay_cat11855.py",
    "verify_cat11855.py",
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
    manifest_path = HERE / "packet_manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        whitelist = manifest["mirror_whitelist"]
        assert "packet_manifest.json" not in whitelist, "packet_manifest.json must not be mirrored"
        assert not manifest.get("public_drafts"), "TRAFFIC_CARD_ONLY must not have public_drafts"
    else:
        whitelist = STATIC_WHITELIST

    for rel in whitelist:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"Missing or empty deliverable: {rel}"

    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat11855.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"replay_cat11855.py failed: {proc.stdout}\n{proc.stderr}"

    data = json.loads((HERE / "cat11855_verified.json").read_text(encoding="utf-8"))
    assert data["verdict"] == "TRAFFIC_CARD_ONLY", f"Unexpected verdict: {data['verdict']}"
    assert data["upstream_action"] == "archive_mirror_only", f"Unexpected upstream_action: {data['upstream_action']}"

    # Verify cat11855_lines.tsv parity
    line_rows = [
        ln for ln in (HERE / "cat11855_lines.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    tsv_lines = {r["line_id"]: r for r in csv.DictReader(line_rows, delimiter="\t")}
    assert len(tsv_lines) == len(data["ft2015_lines"]), "lines TSV row count mismatch"
    for r in data["ft2015_lines"]:
        tr = tsv_lines.get(r["line_id"])
        assert tr is not None, f"Missing {r['line_id']} in TSV"
        assert tr["ft2015_diplomatic"] == r["ft2015_diplomatic"], f"Diplomatic text drift on {r['line_id']}"
        assert tr["width"] == r["width"], f"Width drift on {r['line_id']}"
        assert (tr["stamp_occluded"] == "True") == r["stamp_occluded"], f"Stamp flag drift on {r['line_id']}"

    # Verify cat11855_scribal_notes.tsv parity
    note_rows = [
        ln for ln in (HERE / "cat11855_scribal_notes.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    tsv_notes = {r["note_id"]: r for r in csv.DictReader(note_rows, delimiter="\t")}
    assert len(tsv_notes) == len(data["ft2015_scribal_notes"]), "scribal_notes TSV row count mismatch"
    for n in data["ft2015_scribal_notes"]:
        tn = tsv_notes.get(n["note_id"])
        assert tn is not None, f"Missing {n['note_id']} in TSV"
        assert tn["form"] == n["form"], f"Form drift on {n['note_id']}"
        assert tn["category"] == n["category"], f"Category drift on {n['note_id']}"

    # Verify hygiene & report parity
    for rel in whitelist:
        txt = (HERE / rel).read_text(encoding="utf-8")
        if rel != "verify_cat11855.py":
            for tok in FORBIDDEN_TOKENS:
                assert tok.lower() not in txt.lower(), f"Forbidden token {tok!r} in {rel}"
            for rx in ROLE_RES + JARGON_RES:
                m = rx.search(txt)
                assert m is None, f"Forbidden jargon/role {m.group(0)!r} in {rel}"

    report = (HERE / "REPORT_cat11855.md").read_text(encoding="utf-8")
    assert "![" not in report, "Image embed found in report"
    m = data["metrics"]
    for needle in [
        "TRAFFIC_CARD_ONLY",
        "10.17167/MKSZ.2015.4.443",
        f"`{m['physical_lines']}`",
        f"`{m['diplomatic_letters_base_only']}`",
        f"`{m['ft2015_superscript_insertions']}`",
        f"`{m['scribal_footnote_count']}`",
        "Minden állat dicsír Úristen tégedet.",
        "Semmiben nem késik én édes táplálóm.",
    ]:
        assert needle in report, f"Report missing {needle!r}"
    for a in data["archive_sources"]:
        assert a["sha256"] in report, f"Report missing SHA-256 for {a['file']}"

    print(f"PASS: verify_cat11855.py ({len(whitelist)} whitelisted files, replay EXIT 0, JSON/TSV/report synced, hygiene clean)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
