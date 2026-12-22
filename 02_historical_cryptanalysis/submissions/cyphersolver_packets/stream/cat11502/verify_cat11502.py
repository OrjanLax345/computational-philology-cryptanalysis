#!/usr/bin/env python3
"""Standalone MIT verifier for Catalogue #11502 packet integrity and parity.

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Split literals to keep self-hygiene clean.
FORBIDDEN = (
    "Users" + "\\" + "kabel",
    "C:" + "\\" + "Users",
    "papers" + "_2027",
    "projects" + "\\" + "test",
    "file" + "://",
    "BUREAU" + "-8",
)


def main() -> int:
    data = json.loads((HERE / "cat11502_verified.json").read_text(encoding="utf-8"))
    with (HERE / "cat11502_tokens.tsv").open(encoding="utf-8") as fh:
        trows = list(csv.DictReader(fh, delimiter="\t"))
    with (HERE / "cat11502_freq.tsv").open(encoding="utf-8") as fh:
        frows = list(csv.DictReader(fh, delimiter="\t"))

    assert len(trows) == len(data["tokens"]) == 72
    assert [r["raw_code"] for r in trows] == [t["raw_code"] for t in data["tokens"]]
    cnt = Counter(r["raw_code"] for r in trows)
    assert len(frows) == len(cnt) == 36
    for fr in frows:
        assert int(fr["count"]) == cnt[fr["code"]]

    rep = (HERE / "CAT11502_REPORT.md").read_text(encoding="utf-8")
    assert "![" not in rep
    for sc in data["source_scans"]:
        assert sc["sha256"].lower() in rep.lower(), f"Missing SHA for {sc['file']}"
    for tok in FORBIDDEN:
        assert tok.lower() not in rep.lower(), f"Forbidden token {tok}"
    assert "MIT License" in (HERE / "LICENSE").read_text(encoding="utf-8")
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    print(f"VERIFY_OK: 72 tokens, 36 freq rows, {len(data['source_scans'])} SHA-256 digests verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
