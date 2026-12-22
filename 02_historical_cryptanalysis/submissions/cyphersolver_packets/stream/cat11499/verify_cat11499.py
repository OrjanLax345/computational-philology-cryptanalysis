#!/usr/bin/env python3
"""Standalone MIT verifier for Catalogue #11499 packet integrity and parity.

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
    data = json.loads((HERE / "cat11499_verified.json").read_text(encoding="utf-8"))
    with (HERE / "cat11499_tokens.tsv").open(encoding="utf-8") as fh:
        trows = list(csv.DictReader(fh, delimiter="\t"))
    with (HERE / "cat11499_key.tsv").open(encoding="utf-8") as fh:
        krows = list(csv.DictReader(fh, delimiter="\t"))
    with (HERE / "cat11499_witness_key.tsv").open(encoding="utf-8") as fh:
        wrows = list(csv.DictReader(fh, delimiter="\t"))

    assert len(trows) == len(data["tokens"]) == 26
    cnt = Counter(r["raw_token"] for r in trows)
    seen = set()
    for kr in krows:
        sym = kr["symbol"]
        assert sym not in seen, f"Duplicate key {sym}"
        seen.add(sym)
        assert int(kr["count_in_target"]) == cnt[sym] >= 1, f"Zero/bad count for active key {sym}"

    assert data["stats"]["distinct_target_symbols"] == len(krows) == len(cnt)
    sha = data["source_scans"][0]["sha256"].lower()
    for fn in ("CAT11499_REPORT.md", "STAGED_ISSUE_cat11499.md"):
        txt = (HERE / fn).read_text(encoding="utf-8")
        assert sha in txt.lower(), f"Missing SHA in {fn}"
        assert "![" not in txt, f"Image embed in {fn}"
        for tok in FORBIDDEN:
            assert tok.lower() not in txt.lower(), f"Forbidden token {tok} in {fn}"

    assert "STAGED ARCHIVE-ONLY" in (HERE / "STAGED_ISSUE_cat11499.md").read_text(encoding="utf-8")
    assert "MIT License" in (HERE / "LICENSE").read_text(encoding="utf-8")
    print(f"VERIFY_OK: {len(trows)} tokens, {len(krows)} active keys (0 zero-occ), {len(wrows)} witness entries, SHA={sha[:12]}...")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
