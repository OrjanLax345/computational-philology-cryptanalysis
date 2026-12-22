#!/usr/bin/env python3
"""Standalone & local verification harness for catalogue 11859 (Kassel Ms. chem. 60[8).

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
    "REPORT_cat11859.md",
    "STAGED_ISSUE_cat11859.md",
    "cat11859_verified.json",
    "cat11859_key.tsv",
    "cat11859_lines.tsv",
    "replay_cat11859.py",
    "verify_cat11859.py",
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
    # Guard packet_manifest.json so verification passes standalone in the mirror repo.
    manifest_path = HERE / "packet_manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        whitelist = manifest["mirror_whitelist"]
        assert "packet_manifest.json" not in whitelist, "packet_manifest.json must not be mirrored"
    else:
        whitelist = STATIC_WHITELIST

    for rel in whitelist:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"Missing or empty deliverable: {rel}"

    proc = subprocess.run([sys.executable, str(HERE / "replay_cat11859.py")], capture_output=True, text=True, check=False)
    assert proc.returncode == 0, f"replay_cat11859.py failed: {proc.stdout}\n{proc.stderr}"

    data = json.loads((HERE / "cat11859_verified.json").read_text(encoding="utf-8"))
    k_lines = [ln for ln in (HERE / "cat11859_key.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    k_map = {r["glyph_id"]: r["value"] for r in csv.DictReader(k_lines, delimiter="\t")}
    for r in data["key_table"]:
        assert k_map.get(r["glyph_id"]) == r["value"], f"Key TSV drift on {r['glyph_id']}"

    l_lines = [ln for ln in (HERE / "cat11859_lines.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    l_map = {r["entry_id"]: r["strict_decode"] for r in csv.DictReader(l_lines, delimiter="\t")}
    for r in data["flagship_115r_lines"]:
        assert l_map.get(r["line"]) == r["strict_decode"], f"Lines TSV drift on {r['line']}"

    for rel in whitelist:
        txt = (HERE / rel).read_text(encoding="utf-8")
        if rel != "verify_cat11859.py":
            for tok in FORBIDDEN_TOKENS:
                assert tok not in txt, f"Forbidden token {tok!r} in {rel}"
            for rx in ROLE_RES + JARGON_RES:
                m = rx.search(txt)
                assert m is None, f"Forbidden jargon/role {m.group(0)!r} in {rel}"
        if rel == "STAGED_ISSUE_cat11859.md":
            assert "STAGED ARCHIVE-ONLY" in txt[:250], "Missing STAGED ARCHIVE-ONLY banner"
            assert not re.search(r"!\[[^\]]*\]\(", txt), "Image embed found in staged issue"
            for sha_entry in data["archive_sources"]:
                assert sha_entry["sha256"] in txt, f"Missing SHA-256 for {sha_entry['file']}"

    report = (HERE / "REPORT_cat11859.md").read_text(encoding="utf-8")
    m = data["metrics"]
    for needle in [
        str(m["flagship_115r_tokens"]),
        f"{m['flagship_115r_ic']:.4f}",
        f"{m['flagship_115r_decoded_pct']:.1f}%",
        str(m["folios_inspected"]),
        str(m["multi_folio_anchor_runs"]),
    ]:
        assert needle in report, f"Report missing metric {needle!r}"

    print(f"PASS: verify_cat11859.py ({len(whitelist)} whitelisted files, replay EXIT 0, JSON/TSV/report synced, hygiene clean)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
