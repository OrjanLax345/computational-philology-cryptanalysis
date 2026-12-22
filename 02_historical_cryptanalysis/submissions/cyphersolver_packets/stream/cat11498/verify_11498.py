#!/usr/bin/env python3
"""Standalone verifier for catalogue #11498 packet (MIT License).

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
    "REPORT_11498_TRAFFIC_CARD.md",
    "low_tier_crosswalk_11498.tsv",
    "replay_11498.py",
    "transcription_11498.txt",
    "verified_11498.json",
    "verify_11498.py",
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
    wl = tuple(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"]) if mp.is_file() else FALLBACK_WHITELIST
    for rel in wl:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"Missing or empty: {rel}"

    proc = subprocess.run([sys.executable, str(HERE / "replay_11498.py")], capture_output=True, text=True)
    assert proc.returncode == 0, f"replay failed: {proc.stderr or proc.stdout}"

    data = json.loads((HERE / "verified_11498.json").read_text(encoding="utf-8"))
    m = data["metrics"]
    rpt = (HERE / "REPORT_11498_TRAFFIC_CARD.md").read_text(encoding="utf-8")
    assert str(m["encoded_tokens_total"]) in rpt
    assert str(m["distinct_normalized_tokens"]) in rpt
    assert "TRAFFIC_CARD_ONLY" in rpt

    disk_checked = 0
    for e in data["source_scans"]:
        assert SHA_RE.match(e["sha256"])
        assert e["sha256"] in rpt, f"SHA missing from report: {e['file']}"
        candidates = [HERE / "_ia" / e["file"]] + sorted(HERE.parent.glob(f"*/_ia/{e['file']}"))
        lp = next((c for c in candidates if c.is_file()), None)
        if lp is not None:
            assert sha256_file(lp) == e["sha256"], f"Disk SHA mismatch: {e['file']}"
            disk_checked += 1

    tsv_lines = [
        ln for ln in (HERE / "low_tier_crosswalk_11498.tsv").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    seen = set()
    for r in csv.DictReader(tsv_lines, delimiter="\t"):
        k = r["code"].strip().lower()
        assert k not in seen, f"Duplicate TSV key: {k}"
        seen.add(k)
        assert not PLACEHOLDER_RE.search("\t".join(r.values())), f"Placeholder in {k}"

    print(f"VERIFY OK: {len(wl)} files | {len(data['source_scans'])} SHA-256 valid (disk_checked={disk_checked}) | replay EXIT 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
