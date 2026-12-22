#!/usr/bin/env python3
"""Standalone packet verifier for catalogue #11424 (CEHM-Carso CDLIV.Copiadores.Ministro-I.3.Libro7.54).

MIT License: Copyright (c) 2026 Contributors.
Free to use, modify, and distribute with attribution.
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
    "REPORT_11424.md",
    "codebook_brackets_11424.tsv",
    "replay_11424.py",
    "verified_11424.json",
    "verify_11424.py",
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
    wl = json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST) if mp.is_file() else STATIC_WHITELIST

    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing/empty file: {rel}")
            continue
        low = p.read_text(encoding="utf-8", errors="replace").lower()
        for frag in FORBIDDEN_FRAGMENTS:
            if frag.lower() in low:
                errors.append(f"forbidden fragment in {rel}: {frag}")

    vj = json.loads((HERE / "verified_11424.json").read_text(encoding="utf-8"))
    report_txt = (HERE / "REPORT_11424.md").read_text(encoding="utf-8")

    if vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {vj.get('verdict')}")
    if (HERE / "STAGED_ISSUE_11424.md").exists():
        errors.append("STAGED_ISSUE_11424.md must not exist on TRAFFIC_CARD_ONLY packet")
    if "MIT License" not in report_txt:
        errors.append("missing MIT License mention")

    for scan in vj.get("source_scans", []):
        sha = scan.get("sha256", "")
        if not SHA_RE.match(sha):
            errors.append(f"bad sha256: {sha}")
        if sha not in report_txt:
            errors.append(f"sha256 missing in report: {sha}")

    c = vj["counts"]
    for sn in [
        f"{c['stem5_decoded_codeword_tokens']}/{c['coded_total']}",
        f"{c['stem5_decoded_code_pct']:.1f}%",
        f"{c['read_body_tokens_incl_stem']}/{c['total_body_tokens']}",
        f"{c['read_body_pct_incl_stem']:.1f}%",
        vj["strict_decoded_body"],
    ]:
        if sn not in report_txt:
            errors.append(f"report missing snippet: {sn}")

    tsv_lines = [ln for ln in (HERE / "codebook_brackets_11424.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    rows = list(csv.DictReader(tsv_lines, delimiter="\t"))
    seen: set[str] = set()
    for r in rows:
        k = r["codeword"].strip().lower()
        if k in seen:
            errors.append(f"duplicate TSV key: {k}")
        seen.add(k)
        if int(r["occ_11424"]) < 1:
            errors.append(f"zero-occ TSV row: {k}")

    proc = subprocess.run([sys.executable, "-B", str(HERE / "replay_11424.py")], capture_output=True, text=True)
    if proc.returncode != 0:
        errors.append(f"replay_11424.py failed: {proc.stderr.strip()}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(f"VERIFY_OK: 0 errors | whitelist={len(wl)} | tsv_rows={len(rows)} | replay=OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
