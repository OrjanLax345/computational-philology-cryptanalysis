#!/usr/bin/env python3
"""Standalone verifier for cat11928 (Bauman 1937, pp. 55-56) archive packet.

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
    "CAT11928_REPORT.md",
    "verified_cat11928.json",
    "cat11928_key.tsv",
    "cat11928_words.tsv",
    "replay_cat11928.py",
    "verify_cat11928.py",
]


def ic_of(seq: list[int]) -> float:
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

    data = json.loads((BASE_DIR / "verified_cat11928.json").read_text(encoding="utf-8"))
    key_rows = load_tsv(BASE_DIR / "cat11928_key.tsv")
    word_rows = load_tsv(BASE_DIR / "cat11928_words.tsv")

    if data.get("target_id") != 11928:
        errors.append("bad_target_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append("bad_verdict")

    seen: set[str] = set()
    for r in key_rows:
        kl = r["token"].strip().lower()
        if kl in seen:
            errors.append(f"dup_key:{r['token']}")
        seen.add(kl)

    all_nums: list[int] = []
    for wr in word_rows:
        nums = [int(x) for x in wr["tokens"].split()]
        if len(nums) != int(wr["length"]):
            errors.append(f"group_len_mismatch:{wr['group_id']}")
        all_nums.extend(nums)

    st = data["stats"]
    if len(word_rows) != st["total_groups"]:
        errors.append("total_groups_mismatch")
    if len(all_nums) != st["total_tokens"]:
        errors.append("total_tokens_mismatch")

    counts = Counter(all_nums)
    if len(counts) != st["unique_tokens"] or len(key_rows) != len(counts):
        errors.append("unique_tokens_mismatch")
    for r in key_rows:
        if counts[int(r["value"])] != int(r["count"]):
            errors.append(f"count_mismatch:{r['token']}")

    if ic_of(all_nums) != st["ic_all_29"]:
        errors.append("ic_all_mismatch")

    arch = data.get("archive_files", [])
    if len(arch) != 3:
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
        f"VERIFY_CAT11928: PASS "
        f"(groups={len(word_rows)}, tokens={len(all_nums)}, unique={len(counts)}, "
        f"range={min(all_nums)}..{max(all_nums)}, IC_all={ic_of(all_nums):.4f}, archive_digests={len(arch)})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
