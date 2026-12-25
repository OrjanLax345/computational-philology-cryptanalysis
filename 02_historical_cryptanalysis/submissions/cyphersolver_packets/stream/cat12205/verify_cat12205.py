#!/usr/bin/env python3
"""Self-contained integrity verifier for the Catalogue #12205 packet.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from replay_cat12205 import compute_stats, load_tokens

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat12205.md",
    "cat12205_tokens.tsv",
    "cat12205_verified.json",
    "replay_cat12205.py",
    "verify_cat12205.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_no_control_chars(path: Path) -> int:
    data = path.read_bytes()
    return sum(1 for b in data if b < 32 and b not in (9, 10, 13))


def main() -> int:
    errors: list[str] = []
    ctrl_total = 0
    for rel in STATIC_WHITELIST:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty whitelisted file: {rel}")
            continue
        c = check_no_control_chars(p)
        ctrl_total += c
        if c > 0:
            errors.append(f"Control chars found in {rel}: {c}")

    vj = json.loads((HERE / "cat12205_verified.json").read_text(encoding="utf-8"))
    rows = load_tokens(HERE / "cat12205_tokens.tsv")
    idxs = [int(r["idx"]) for r in rows]
    if len(rows) != 54 or idxs != list(range(1, 55)):
        errors.append(f"Expected 54 contiguous rows, got {len(rows)}")

    replayed = compute_stats(rows)
    recorded = vj.get("stats", {})
    if replayed != recorded:
        for k in sorted(set(replayed) | set(recorded)):
            if replayed.get(k) != recorded.get(k):
                errors.append(f"Stats mismatch for '{k}': {replayed.get(k)} != {recorded.get(k)}")

    ia_dir = HERE / "_ia"
    scans = vj.get("source_scans", [])
    checked = 0
    for entry in scans:
        target = ia_dir / entry["file"]
        if target.is_file():
            checked += 1
            actual = sha256_file(target)
            if actual != entry["sha256"]:
                errors.append(f"SHA-256 mismatch for _ia/{entry['file']}")
            if target.stat().st_size != entry["bytes"]:
                errors.append(f"Size mismatch for _ia/{entry['file']}")

    rep_txt = (HERE / "REPORT_cat12205.md").read_text(encoding="utf-8").lower()
    for entry in scans:
        if entry["sha256"] not in rep_txt:
            errors.append(f"Missing inline SHA-256 in REPORT_cat12205.md for {entry['file']}")

    if errors:
        print("VERIFY FAIL:")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"VERIFY PASS: files={len(STATIC_WHITELIST)}/{len(STATIC_WHITELIST)} "
        f"rows={len(rows)} (name={replayed['name_groups']}, code={replayed['code_groups']}) "
        f"scans_checked={checked}/{len(scans)} ctrl_chars={ctrl_total}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
