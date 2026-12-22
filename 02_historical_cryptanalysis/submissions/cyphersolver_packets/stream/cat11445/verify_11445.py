#!/usr/bin/env python3
"""Standalone verifier for catalogue #11445 packet (MIT License).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FALLBACK_WHITELIST = (
    "LICENSE",
    "REPORT_11445_PARTIAL_BREAK.md",
    "STAGED_ISSUE_11445.md",
    "codebook_delta_11445.tsv",
    "replay_11445.py",
    "verified_11445.json",
    "verify_11445.py",
)
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
PLACEHOLDER_RE = re.compile(r"\b(WAIT|TODO|FIXME)\b")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


def main() -> int:
    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        wl = tuple(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"])
    else:
        wl = FALLBACK_WHITELIST

    for rel in wl:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"Missing or empty: {rel}"

    proc = subprocess.run([sys.executable, str(HERE / "replay_11445.py")], capture_output=True, text=True)
    assert proc.returncode == 0, f"replay failed: {proc.stderr or proc.stdout}"

    data = json.loads((HERE / "verified_11445.json").read_text(encoding="utf-8"))
    st = data["stats"]

    rpt = (HERE / "REPORT_11445_PARTIAL_BREAK.md").read_text(encoding="utf-8")
    assert data["strict_decode_text"] in rpt, "Strict decode string missing from report"
    assert f"{st['code_occurrences_decoded_strict']}/{st['code_occurrences_total']}" in rpt
    assert f"{st['unique_codewords_decoded_strict']}/{st['unique_codewords_total']}" in rpt
    assert f"{st['code_occurrence_coverage_pct']:.1f}%" in rpt
    assert f"{st['unique_codeword_coverage_pct']:.1f}%" in rpt

    iss = (HERE / "STAGED_ISSUE_11445.md").read_text(encoding="utf-8")
    assert "STAGED ARCHIVE-ONLY" in iss
    assert "![" not in iss
    all_shas = [e["sha256"] for e in data["primary_scans"]] + [e["sha256"] for e in data["neighbor_witness_scans"]]
    for s in all_shas:
        assert SHA_RE.match(s), f"Bad sha256: {s}"
        assert s in iss, f"SHA-256 missing from STAGED_ISSUE: {s}"
        assert s in rpt, f"SHA-256 missing from REPORT: {s}"

    disk_checked = 0
    for e in data["primary_scans"]:
        lp = HERE / "_ia" / e["file"]
        if lp.is_file():
            assert sha256_file(lp) == e["sha256"], f"Disk SHA mismatch: {e['file']}"
            disk_checked += 1
    for e in data["neighbor_witness_scans"]:
        lp = HERE / "_ia" / "neighbors" / e["file"]
        if lp.is_file():
            assert sha256_file(lp) == e["sha256"], f"Disk SHA mismatch: {e['file']}"
            disk_checked += 1

    tsv_lines = [
        ln for ln in (HERE / "codebook_delta_11445.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    seen = set()
    for r in csv.DictReader(tsv_lines, delimiter="\t"):
        k = r["code"].strip().lower()
        assert k not in seen, f"Duplicate TSV key: {k}"
        seen.add(k)
        assert not PLACEHOLDER_RE.search("\t".join(r.values())), f"Placeholder in {k}"

    print(f"VERIFY OK: {len(wl)} files | all {len(all_shas)} SHA-256 valid (disk_checked={disk_checked}) | replay EXIT 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
