#!/usr/bin/env python3
"""Standalone verifier for Catalogue 12075 packet (works with zero external manifest).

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
    "REPORT_cat12075.md",
    "cat12075_codebook.tsv",
    "cat12075_tokens.tsv",
    "replay_cat12075.py",
    "verified_cat12075.json",
    "verify_cat12075.py",
)

FORBIDDEN_EXTS = (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".pdf", ".webp", ".bmp", ".gif")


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

    data = json.loads((HERE / "verified_cat12075.json").read_text(encoding="utf-8"))
    cb_rows = load_tsv(HERE / "cat12075_codebook.tsv")
    tok_rows = load_tsv(HERE / "cat12075_tokens.tsv")

    cb_codes = [r["code"].strip() for r in cb_rows]
    if len(cb_codes) != len(set(cb_codes)):
        errors.append("duplicate keys in cat12075_codebook.tsv")
    if len(cb_rows) != data["codebook_total_entries"]:
        errors.append(f"codebook count mismatch: tsv={len(cb_rows)} json={data['codebook_total_entries']}")
    cb_set = set(cb_codes)

    tok_ids = [r["tok_id"].strip() for r in tok_rows]
    if len(tok_ids) != len(set(tok_ids)):
        errors.append("duplicate tok_id in cat12075_tokens.tsv")
    if len(tok_rows) != data["message_total_groups"]:
        errors.append(f"token count mismatch: tsv={len(tok_rows)} json={data['message_total_groups']}")

    exact_recomp = 0
    for r in tok_rows:
        g = r["group"].strip()
        in_cb = g in cb_set
        if in_cb and r["status"] != "EXACT_HIT":
            errors.append(f"{r['tok_id']} ({g}) in codebook but status={r['status']}")
        if not in_cb and r["status"] == "EXACT_HIT":
            errors.append(f"{r['tok_id']} ({g}) not in codebook but status=EXACT_HIT")
        if in_cb:
            exact_recomp += 1

    if exact_recomp != data["exact_codebook_hits"]:
        errors.append(f"exact hit mismatch: tsv={exact_recomp} json={data['exact_codebook_hits']}")

    # Signature check
    sig = [r["group"] for r in tok_rows if r["paragraph"] == "SIG"]
    if sig != ["13232", "46729", "46819"]:
        errors.append(f"unexpected signature groups: {sig}")

    # SHA-256 check
    if len(data["scans"]) != 18:
        errors.append(f"expected 18 scans, got {len(data['scans'])}")
    for s in data["scans"]:
        if len(s["sha256"]) != 64 or not all(c in "0123456789abcdef" for c in s["sha256"]):
            errors.append(f"bad sha256 for {s['file']}")

    rep = (HERE / "REPORT_cat12075.md").read_text(encoding="utf-8")
    for tok in ("TRAFFIC_CARD_ONLY", "369364816", "13232", "46729", "46819", "7961594616", "r260_1024", "MIT License"):
        if tok not in rep:
            errors.append(f"REPORT_cat12075.md missing token: {tok}")
    if "![" in rep:
        errors.append("REPORT_cat12075.md contains embedded image markdown")

    if (HERE / "__pycache__").exists():
        errors.append("__pycache__ directory present")

    if errors:
        print("VERIFY FAIL:")
        for e in errors:
            print(" -", e)
        return 1

    print(
        f"VERIFY PASS: cat12075 | cb={len(cb_rows)} entries | "
        f"msg={len(tok_rows)} groups | exact={exact_recomp}/{len(tok_rows)} "
        f"({100.0*exact_recomp/len(tok_rows):.1f}%) | sig=K.N.St.(13232 46729 46819) | scans={len(data['scans'])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
