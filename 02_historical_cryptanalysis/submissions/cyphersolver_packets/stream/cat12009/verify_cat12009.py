#!/usr/bin/env python3
"""Standalone verifier for Catalogue 12009 packet (works with zero external manifest).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = (
    "REPORT_cat12009.md",
    "cat12009_messages.tsv",
    "cat12009_tokens.tsv",
    "replay_cat12009.py",
    "verified_cat12009.json",
    "verify_cat12009.py",
)

FORBIDDEN_EXTS = (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".pdf", ".webp", ".bmp", ".gif")
ALPHA30 = set("abcdefghijklmnopqrstuvwxyzäöüß")


def load_tsv(path: Path) -> list[dict[str, str]]:
    lines = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def main() -> int:
    errors: list[str] = []

    for rel in STATIC_WHITELIST:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
        if p.suffix.lower() in FORBIDDEN_EXTS:
            errors.append(f"binary not allowed: {rel}")
    if errors:
        print("VERIFY FAIL:", "; ".join(errors))
        return 1

    data = json.loads((HERE / "verified_cat12009.json").read_text(encoding="utf-8"))
    msg_rows = load_tsv(HERE / "cat12009_messages.tsv")
    tok_rows = load_tsv(HERE / "cat12009_tokens.tsv")

    msg_ids = [r["msg_id"].strip() for r in msg_rows]
    if len(msg_ids) != len(set(msg_ids)):
        errors.append("duplicate msg_id in cat12009_messages.tsv")
    if len(msg_rows) != data["message_count_total"]:
        errors.append(f"message count mismatch: tsv={len(msg_rows)} json={data['message_count_total']}")

    tok_ids = [r["tok_id"].strip() for r in tok_rows]
    if len(tok_ids) != len(set(tok_ids)):
        errors.append("duplicate tok_id in cat12009_tokens.tsv")
    if len(tok_rows) != data["corpus_groups_total"]:
        errors.append(f"token count mismatch: tsv={len(tok_rows)} json={data['corpus_groups_total']}")

    # Validate token alphabet and repeat-char flag
    groups = []
    n_dbl = 0
    for r in tok_rows:
        g = r["group"].strip()
        if len(g) != 4 or any(c not in ALPHA30 for c in g):
            errors.append(f"invalid 4-letter group: {g}")
        is_dbl = "yes" if len(set(g)) < 4 else "no"
        if r["has_repeat_char"] != is_dbl:
            errors.append(f"repeat flag mismatch for {r['tok_id']} ({g})")
        if is_dbl == "yes":
            n_dbl += 1
        groups.append(g)

    if n_dbl != data["groups_with_repeated_letter"]:
        errors.append(f"repeated-letter group count mismatch: {n_dbl} != {data['groups_with_repeated_letter']}")

    # Verify target group count
    n_target = sum(1 for r in tok_rows if r["kind"] == "target")
    if n_target != data["target_groups_total"] or n_target != 67:
        errors.append(f"expected 67 target groups, got {n_target}")

    # Verify exact overlap between nara242-036 and crib-1922
    g036 = {r["group"] for r in tok_rows if r["msg_id"] == "nara242-036"}
    g1922 = {r["group"] for r in tok_rows if r["msg_id"] == "crib-1922"}
    if g036 & g1922 != {"aßqo"}:
        errors.append(f"unexpected overlap nara242-036 & crib-1922: {g036 & g1922}")

    # Verify 14 scans SHA-256 format
    if len(data["scans"]) != 14:
        errors.append(f"expected 14 scans, got {len(data['scans'])}")
    for s in data["scans"]:
        if len(s["sha256"]) != 64 or not all(c in "0123456789abcdef" for c in s["sha256"]):
            errors.append(f"bad sha256 for {s['file']}")

    rep = (HERE / "REPORT_cat12009.md").read_text(encoding="utf-8")
    for tok in ("TRAFFIC_CARD_ONLY", "335905305", "aßqo", "kkvä", "adjt", "βjä", "yß", "MIT License"):
        if tok not in rep:
            errors.append(f"REPORT_cat12009.md missing token: {tok}")
    if "![" in rep:
        errors.append("REPORT_cat12009.md contains embedded image markdown")

    if (HERE / "__pycache__").exists():
        errors.append("__pycache__ directory present")

    if errors:
        print("VERIFY FAIL:")
        for e in errors:
            print(" -", e)
        return 1

    print(
        f"VERIFY PASS: cat12009 | msgs={len(msg_rows)} | target={n_target} | "
        f"total={len(tok_rows)} ({len(set(groups))} unique) | dbl={n_dbl} | "
        f"scans={len(data['scans'])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
