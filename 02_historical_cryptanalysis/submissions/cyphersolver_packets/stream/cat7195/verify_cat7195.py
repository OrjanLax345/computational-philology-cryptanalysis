#!/usr/bin/env python3
"""Standalone verifier for cat7195 (HCPortal 1322, pc_hcp_3) archive packet.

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
    "CAT7195_REPORT.md",
    "verified_cat7195.json",
    "cat7195_key.tsv",
    "cat7195_words.tsv",
    "replay_cat7195.py",
    "verify_cat7195.py",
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

    data = json.loads((BASE_DIR / "verified_cat7195.json").read_text(encoding="utf-8"))
    key_rows = load_tsv(BASE_DIR / "cat7195_key.tsv")
    word_rows = load_tsv(BASE_DIR / "cat7195_words.tsv")

    if data.get("target_id") != 7195:
        errors.append("bad_target_id")
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append("bad_verdict")

    seen: set[str] = set()
    for r in key_rows:
        kl = r["glyph"].strip().lower()
        if kl in seen:
            errors.append(f"dup_key:{r['glyph']}")
        seen.add(kl)

    single = [w for w in word_rows if w["kind"] in ("initial", "digit")]
    g_counts = Counter(w["glyph"] for w in single)
    alpha_c = [w["canonical"].upper() for w in single if w["canonical"].isalpha()]

    st = data["stats"]
    if len(word_rows) != st["total_slots"]:
        errors.append("total_slots_mismatch")
    if len(single) != st["single_glyph_tokens"]:
        errors.append("single_glyph_tokens_mismatch")
    if len(key_rows) != len(g_counts) or len(g_counts) != st["unique_strict_glyphs"]:
        errors.append("unique_strict_glyphs_mismatch")
    for r in key_rows:
        if g_counts[r["glyph"]] != int(r["count"]):
            errors.append(f"glyph_count_mismatch:{r['glyph']}")

    if ic_of(alpha_c) != st["ic_alpha_canonical_46"]:
        errors.append("ic_alpha_mismatch")

    # Verify visually distinct variants remained separate
    for req_g in ("M_curs", "M_block", "A_curs", "A_block", "H_curs", "H_block", "E_block", "E_eps", "D_curs", "D_block", "b_loop", "d6_loop", "O_block", "f_curs", "d9_loop"):
        if req_g not in g_counts:
            errors.append(f"missing_distinct_glyph:{req_g}")

    arch = data.get("archive_files", [])
    if len(arch) != 2:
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
        f"VERIFY_CAT7195: PASS "
        f"(slots={len(word_rows)}, single={len(single)}, alpha={len(alpha_c)}, "
        f"unique_strict={len(g_counts)}, IC_alpha={ic_of(alpha_c):.4f}, archive_digests={len(arch)})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
