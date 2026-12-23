#!/usr/bin/env python3
"""Standalone verifier for Cat #12032 (works in local workspace and archive mirror).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "replay_cat12032.py",
    "verify_cat12032.py",
    "cat12032_tokens.tsv",
    "verified_cat12032.json",
    "REPORT_cat12032.md",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    mp = HERE / "packet_manifest.json"
    wl = json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST) if mp.is_file() else STATIC_WHITELIST
    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            print(f"FAIL: missing/empty {rel}")
            return 1

    vj = json.loads((HERE / "verified_cat12032.json").read_text(encoding="utf-8"))
    lines = [ln for ln in (HERE / "cat12032_tokens.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    c = vj["counts"]
    clear5 = [r["token"] for r in rows if r["kind"] == "5digit_code"]
    occ5 = [r["token"] for r in rows if r["kind"] == "5digit_occluded"]
    svc4 = [r["token"] for r in rows if r["kind"] == "4digit_service"]
    assert len(rows) == c["total_tokens"] == 177, len(rows)
    assert len(clear5) == c["code5_clear_d0"] == 159, len(clear5)
    assert len(occ5) == c["code5_occluded"] == 1 and occ5[0] == "[?]5997"
    assert len(svc4) == c["service_4digit"] == 17, len(svc4)
    assert sum(1 for g in clear5 if g[0] == "0") == 0

    ia = HERE / "_ia"
    checked = 0
    if ia.is_dir():
        for s in vj["nara_scans"]:
            fp = ia / s["file"]
            if fp.is_file():
                actual = sha256_file(fp)
                if actual != s["sha256"]:
                    print(f"FAIL: sha mismatch {s['file']}")
                    return 1
                checked += 1

    rep_txt = (HERE / "REPORT_cat12032.md").read_text(encoding="utf-8").lower()
    for s in vj["nara_scans"]:
        assert len(s["sha256"]) == 64 and s["sha256"].lower() in rep_txt

    print(f"VERIFY_OK cat12032: total=177 (159 clear5 + 1 occ5 + 17 svc4), d0=0 count=0, scans_checked={checked}/{len(vj['nara_scans'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
