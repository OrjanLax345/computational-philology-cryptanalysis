#!/usr/bin/env python3
"""Standalone verifier for Cat #12015 (works in local workspace and archive mirror).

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
    "replay_cat12015.py",
    "verify_cat12015.py",
    "cat12015_tokens.tsv",
    "verified_cat12015.json",
    "REPORT_cat12015.md",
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

    vj = json.loads((HERE / "verified_cat12015.json").read_text(encoding="utf-8"))
    lines = [ln for ln in (HERE / "cat12015_tokens.tsv").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    m60_5 = [r["token"] for r in rows if r["message"] == "nara242-060" and r["kind"] == "5char_code"]
    m61_5 = [r["token"] for r in rows if r["message"] == "nara242-061" and r["kind"] == "5char_code"]
    rep_rows = [r["token"] for r in rows if r["message"] == "f554L_1250_repeat"]
    c = vj["counts"]
    assert len(m60_5) == c["m60_5char_code"] == 7, len(m60_5)
    assert len(m61_5) == c["m61_5char_code"] == 43, len(m61_5)
    assert len(set(m61_5)) == c["m61_unique_5char"] == 36, len(set(m61_5))
    assert m61_5[0] == m61_5[-1] == "aεprl", (m61_5[0], m61_5[-1])
    assert len(rep_rows) == c["f554L_repeat_tokens"] == 7, len(rep_rows)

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

    rep_txt = (HERE / "REPORT_cat12015.md").read_text(encoding="utf-8").lower()
    for s in vj["nara_scans"]:
        assert len(s["sha256"]) == 64 and s["sha256"].lower() in rep_txt

    print(f"VERIFY_OK cat12015: m60=7x5, m61=43x5 (36 uniq, aεprl==aεprl), f554L_repeat=7, scans_checked={checked}/{len(vj['nara_scans'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
