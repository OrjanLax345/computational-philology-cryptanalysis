#!/usr/bin/env python3
"""Standalone verifier for cat5309 (HCPortal 911) archive packet.

Runs both inside the sortie folder and standalone in the mirror repository.
Uses a STATIC_WHITELIST fallback so packet_manifest.json is never required.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "CAT5309_REPORT.md",
    "verified_cat5309.json",
    "cat5309_key.tsv",
    "cat5309_words.tsv",
    "replay_cat5309.py",
    "verify_cat5309.py",
]


def ic_of(seq: list[str]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


def load_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main() -> int:
    errors: list[str] = []

    for rel in STATIC_WHITELIST:
        p = BASE_DIR / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing_or_empty:{rel}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1

    data = json.loads((BASE_DIR / "verified_cat5309.json").read_text(encoding="utf-8"))
    key_rows = load_tsv(BASE_DIR / "cat5309_key.tsv")
    word_rows = load_tsv(BASE_DIR / "cat5309_words.tsv")

    if data.get("target_id") != 5309:
        errors.append("bad_target_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append("bad_verdict")

    # Verify no case-insensitive duplicate keys in key TSV
    seen_keys: set[str] = set()
    for r in key_rows:
        kl = r["glyph"].strip().lower()
        if kl in seen_keys:
            errors.append(f"dup_key:{r['glyph']}")
        seen_keys.add(kl)

    # Recompute token counts and IC strictly from words TSV
    all_toks: list[str] = []
    for wr in word_rows:
        toks = wr["tokens"].split()
        if len(toks) != int(wr["length"]):
            errors.append(f"word_len_mismatch:{wr['word_id']}")
        all_toks.extend(toks)

    st = data["stats"]
    if len(word_rows) != st["total_words"]:
        errors.append("total_words_mismatch")
    if len(all_toks) != st["total_tokens"]:
        errors.append("total_tokens_mismatch")

    counts = Counter(all_toks)
    if len(counts) != st["unique_strict_glyphs"] or len(key_rows) != len(counts):
        errors.append("unique_glyphs_mismatch")

    for r in key_rows:
        g = r["glyph"]
        if counts[g] != int(r["count"]):
            errors.append(f"glyph_count_mismatch:{g}")

    ic_strict = ic_of(all_toks)
    if ic_strict != st["ic_strict"]:
        errors.append(f"ic_strict_mismatch:{ic_strict}!={st['ic_strict']}")

    # Ensure merged variants never silently collapsed inside key TSV
    for distinct in ("1", "1_uml", "l", "b", "u", "u_uml", "9", "g", "y", "cap_U", "cap_L", "cap_C"):
        if distinct not in counts:
            errors.append(f"missing_distinct_glyph:{distinct}")

    # Verify archive digest format
    arch = data.get("archive_files", [])
    if len(arch) != 4:
        errors.append(f"archive_files_count:{len(arch)}")
    for entry in arch:
        sha = entry.get("sha256", "")
        if len(sha) != 64 or not all(ch in "0123456789abcdef" for ch in sha.lower()):
            errors.append(f"bad_sha256:{entry.get('file')}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1

    print(
        f"VERIFY_CAT5309: PASS "
        f"(words={len(word_rows)}, tokens={len(all_toks)}, unique_strict={len(counts)}, "
        f"IC_strict={ic_strict:.4f}, archive_digests={len(arch)})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
