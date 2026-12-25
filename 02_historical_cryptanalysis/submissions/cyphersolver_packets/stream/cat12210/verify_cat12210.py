#!/usr/bin/env python3
"""Self-contained integrity verifier for the Catalogue #12210 packet.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from replay_cat12210 import compute_stats, load_tokens

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat12210.md",
    "cat12210_tokens.tsv",
    "cat12210_verified.json",
    "replay_cat12210.py",
    "verify_cat12210.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_no_control_chars(path: Path) -> int:
    data = path.read_bytes()
    bad = 0
    for b in data:
        if b < 32 and b not in (9, 10, 13):
            bad += 1
    return bad


def main() -> int:
    errors: list[str] = []

    # 1. Static whitelist existence & zero ASCII control chars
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

    # 2. Load verified JSON & replay stats
    vj_path = HERE / "cat12210_verified.json"
    if not vj_path.is_file():
        print("FAIL: missing cat12210_verified.json")
        return 1
    vj = json.loads(vj_path.read_text(encoding="utf-8"))

    tokens = load_tokens(HERE / "cat12210_tokens.tsv")
    idxs = [int(t["idx"]) for t in tokens]
    if len(tokens) != 393:
        errors.append(f"Expected 393 tokens, got {len(tokens)}")
    if idxs != list(range(1, 394)):
        errors.append("Token idx column is not contiguous 1..393")

    replayed = compute_stats(tokens)
    recorded = vj.get("stats", {})
    if replayed != recorded:
        for k in sorted(set(replayed) | set(recorded)):
            if replayed.get(k) != recorded.get(k):
                errors.append(f"Stats mismatch for '{k}': replay={replayed.get(k)} != json={recorded.get(k)}")

    # 3. Check conditional _ia/ SHA-256 parity
    ia_dir = HERE / "_ia"
    scans = vj.get("source_scans", [])
    checked = 0
    for entry in scans:
        fn = entry.get("file", "")
        target = ia_dir / fn
        if target.is_file():
            checked += 1
            actual = sha256_file(target)
            if actual != entry.get("sha256"):
                errors.append(f"SHA-256 mismatch for _ia/{fn}: {actual} != {entry.get('sha256')}")
            if target.stat().st_size != entry.get("bytes"):
                errors.append(f"Size mismatch for _ia/{fn}: {target.stat().st_size} != {entry.get('bytes')}")

    # 4. Report inline SHA-256 coverage
    rep_txt = (HERE / "REPORT_cat12210.md").read_text(encoding="utf-8").lower()
    for entry in scans:
        if entry["sha256"] not in rep_txt:
            errors.append(f"Missing inline SHA-256 in REPORT_cat12210.md for {entry['file']}")

    if errors:
        print("VERIFY FAIL:")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"VERIFY PASS: files={len(STATIC_WHITELIST)}/{len(STATIC_WHITELIST)} "
        f"tokens={len(tokens)} (num={replayed['numeric_tokens']}, alpha={replayed['alpha_tokens']}) "
        f"scans_checked={checked}/{len(scans)} ctrl_chars={ctrl_total}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
