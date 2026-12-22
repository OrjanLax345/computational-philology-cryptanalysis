#!/usr/bin/env python3
"""Standalone & local verification harness for catalogue 11860 (Kassel Ms. chem. 60[9,2).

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
    "REPORT_cat11860.md",
    "cat11860_verified.json",
    "cat11860_f52v.tsv",
    "cat11860_f46r_draft.tsv",
    "replay_cat11860.py",
    "verify_cat11860.py",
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

    proc = subprocess.run([sys.executable, str(HERE / "replay_cat11860.py")], capture_output=True, text=True, check=False)
    assert proc.returncode == 0, f"replay_cat11860.py failed: {proc.stdout}\n{proc.stderr}"

    data = json.loads((HERE / "cat11860_verified.json").read_text(encoding="utf-8"))
    assert data["verdict"] == "TRAFFIC_CARD_ONLY", f"Unexpected verdict: {data['verdict']}"
    f52_lines = [ln for ln in (HERE / "cat11860_f52v.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    f52_map = {r["entry_id"]: r["german_translit"] for r in csv.DictReader(f52_lines, delimiter="\t")}
    for r in data["f52v_findings"]:
        assert f52_map.get(r["id"]) == r["german_translit"], f"f52v TSV drift on {r['id']}"

    f46_lines = [ln for ln in (HERE / "cat11860_f46r_draft.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    f46_map = {r["span_id"]: r["draft_tokens"] for r in csv.DictReader(f46_lines, delimiter="\t")}
    for r in data["f46r_draft_spans"]:
        assert f46_map.get(r["span_id"]) == r["draft_tokens"], f"f46r TSV drift on {r['span_id']}"

    for rel in whitelist:
        txt = (HERE / rel).read_text(encoding="utf-8")
        if rel != "verify_cat11860.py":
            for tok in FORBIDDEN_TOKENS:
                assert tok not in txt, f"Forbidden token {tok!r} in {rel}"
            for rx in ROLE_RES + JARGON_RES:
                m = rx.search(txt)
                assert m is None, f"Forbidden jargon/role {m.group(0)!r} in {rel}"
        if rel == "STAGED_ISSUE_cat11860.md":
            assert "STAGED ARCHIVE-ONLY" in txt[:250], "Missing STAGED ARCHIVE-ONLY banner"
            assert not re.search(r"!\[[^\]]*\]\(", txt), "Image embed found in staged issue"
            for sha_entry in data["archive_sources"]:
                assert sha_entry["sha256"] in txt, f"Missing SHA-256 for {sha_entry['file']}"

    report = (HERE / "REPORT_cat11860.md").read_text(encoding="utf-8")
    fm = data["f46r_metrics"]
    for needle in [
        str(fm["draft_tokens"]),
        f"{fm['ic_raw']:.4f}",
        f"{fm['ic_merged']:.4f}",
        "halben untz golden dran bringen",
    ]:
        assert needle in report, f"Report missing {needle!r}"

    print(f"PASS: verify_cat11860.py ({len(whitelist)} whitelisted files, replay EXIT 0, JSON/TSV/report synced, hygiene clean)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
