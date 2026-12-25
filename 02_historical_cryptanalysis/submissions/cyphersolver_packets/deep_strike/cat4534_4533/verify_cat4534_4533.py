#!/usr/bin/env python3
"""Self-contained verification script for Cat #4534 & Cat #4533 negative full-book audit packet.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    # 1. Run deterministic replay
    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat4534_4533.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    rep = json.loads(proc.stdout)
    assert rep["status"] == "REPLAY_OK", rep

    # 2. Check verified JSON <-> TSV parity
    ver = json.loads((HERE / "cat4534_4533_verified.json").read_text(encoding="utf-8"))
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"
    assert ver["upstream_action"] == "archive_mirror_only"
    assert ver["outbound_github_authorized"] is False

    with (HERE / "cat4534_4533_groups.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))
    assert len(rows) == 38
    assert ver["exact_statistics"]["cat4534"]["total_tokens"] == 23
    assert ver["exact_statistics"]["cat4534"]["distinct_tokens"] == 20
    assert ver["exact_statistics"]["cat4533"]["total_tokens"] == 15
    assert ver["exact_statistics"]["cat4533"]["distinct_tokens"] == 12

    # 3. Check primary source SHA-256 on disk whenever _ia/ is present (and in REPORT)
    report_txt = (HERE / "REPORT_cat4534_4533.md").read_text(encoding="utf-8")
    disk_checked = 0
    for src in ver["primary_sources"]:
        assert src["sha256"] in report_txt, f"SHA-256 missing from REPORT: {src['filename']}"
        local_p = HERE / "_ia" / src["filename"]
        if local_p.is_file():
            assert local_p.stat().st_size == src["bytes"], f"byte mismatch: {src['filename']}"
            assert sha256_file(local_p) == src["sha256"], f"sha256 mismatch: {src['filename']}"
            disk_checked += 1

    # 4. Check zero ASCII control chars across all whitelisted text files
    for name in (
        "LICENSE",
        "REPORT_cat4534_4533.md",
        "cat4534_4533_groups.tsv",
        "cat4534_4533_verified.json",
        "replay_cat4534_4533.py",
        "verify_cat4534_4533.py",
    ):
        txt = (HERE / name).read_text(encoding="utf-8")
        bad = [ord(c) for c in txt if ord(c) < 32 and c not in ("\n", "\r", "\t")]
        assert not bad, f"ASCII control chars in {name}: {bad[:5]}"

    print(
        f"VERIFY_OK cat4534_4533: groups=38 (4534=23, 4533=15) "
        f"disk_sha256={disk_checked}/{len(ver['primary_sources'])} control_chars=0"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
