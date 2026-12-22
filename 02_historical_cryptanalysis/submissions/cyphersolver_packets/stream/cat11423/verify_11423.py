#!/usr/bin/env python3
"""Standalone packet verifier for catalogue #11423 (CEHM-Carso CDLIV.Copiadores.Ministro-I.3.Libro7.33).

MIT License: Copyright (c) 2026 Contributors.
Free to use, modify, and distribute with attribution.
Works both in the authoring directory and standalone in the archive mirror.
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
    "REPORT_11423.md",
    "codebook_brackets_11423.tsv",
    "replay_11423.py",
    "verified_11423.json",
    "verify_11423.py",
]
FORBIDDEN_FRAGMENTS = (
    "Users" + "\\" + "kabel",
    "Users" + "/" + "kabel",
    "papers" + "_2027",
    "projects" + "\\" + "test",
    "projects" + "/" + "test",
    "file" + "://",
    "BUREAU" + "-8",
    "@" + "coordinator",
    "@" + "dbour" + "deau",
)
SHA_RE = re.compile(r"^[0-9a-f]{64}$", re.IGNORECASE)


def main() -> int:
    errors: list[str] = []

    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        mdata = json.loads(mp.read_text(encoding="utf-8"))
        wl = mdata.get("mirror_whitelist", STATIC_WHITELIST)
    else:
        wl = STATIC_WHITELIST

    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing/empty whitelisted file: {rel}")
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        low = txt.lower()
        for frag in FORBIDDEN_FRAGMENTS:
            if frag.lower() in low:
                errors.append(f"forbidden fragment in {rel}: {frag}")

    # Verify JSON structure, verdict, SHA-256 format, and inline presence in report
    vj = json.loads((HERE / "verified_11423.json").read_text(encoding="utf-8"))
    report_txt = (HERE / "REPORT_11423.md").read_text(encoding="utf-8")

    if vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {vj.get('verdict')}")
    if (HERE / "STAGED_ISSUE_11423.md").exists():
        errors.append("STAGED_ISSUE_11423.md must not exist on TRAFFIC_CARD_ONLY packet")
    if "MIT License" not in report_txt:
        errors.append("MIT License missing in report")

    for scan in vj.get("source_scans", []):
        sha = scan.get("sha256", "")
        if not SHA_RE.match(sha):
            errors.append(f"invalid sha256: {sha}")
        if sha not in report_txt:
            errors.append(f"sha256 missing from report: {sha}")

    # Check report-vs-JSON parity for key counts and verbatim lines
    c = vj["counts"]
    expected_snippets = [
        f"{c['strict_read_body_tokens']}/{c['total_body_tokens']}",
        f"{c['strict_read_body_pct']:.1f}%",
        f"{c['decoded_codeword_tokens']}/{c['coded_or_ambiguous_total']}",
        f"{c['strict_decoded_code_pct_conservative']:.1f}%",
        vj["strict_decoded_body"],
    ]
    for sn in expected_snippets:
        if sn not in report_txt:
            errors.append(f"report missing expected JSON snippet: {sn}")

    # Check TSV hygiene
    tsv_lines = [ln for ln in (HERE / "codebook_brackets_11423.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    rows = list(csv.DictReader(tsv_lines, delimiter="\t"))
    seen: set[str] = set()
    for r in rows:
        k = r["codeword"].strip().lower()
        if k in seen:
            errors.append(f"duplicate TSV codeword: {k}")
        seen.add(k)
        if int(r["occ_11423"]) < 1:
            errors.append(f"zero-occ TSV row: {k}")

    # Execute replay_11423.py read-only
    proc = subprocess.run([sys.executable, "-B", str(HERE / "replay_11423.py")], capture_output=True, text=True)
    if proc.returncode != 0:
        errors.append(f"replay_11423.py failed (rc={proc.returncode}): {proc.stderr.strip()}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(f"VERIFY_OK: 0 errors | whitelist={len(wl)} | tsv_rows={len(rows)} | replay=OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
