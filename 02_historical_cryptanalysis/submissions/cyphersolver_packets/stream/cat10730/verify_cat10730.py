#!/usr/bin/env python3
"""Standalone verifier for cat10730 (TRAFFIC_CARD_ONLY).

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat10730.md",
    "cat10730_verified.json",
    "cat10730_groups.tsv",
    "replay_cat10730.py",
    "verify_cat10730.py",
]

HERE = os.path.dirname(os.path.abspath(__file__))


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    manifest_path = os.path.join(HERE, "packet_manifest.json")
    if os.path.exists(manifest_path):
        with open(manifest_path, encoding="utf-8") as f:
            whitelist = json.load(f).get("mirror_whitelist", STATIC_WHITELIST)
    else:
        whitelist = STATIC_WHITELIST

    for name in whitelist:
        p = os.path.join(HERE, name)
        if not os.path.isfile(p) or os.path.getsize(p) == 0:
            print(f"FAIL: missing or empty whitelisted file: {name}")
            return 1

    with open(os.path.join(HERE, "cat10730_verified.json"), encoding="utf-8") as f:
        ver = json.load(f)

    assert ver["catalogue_id"] == 10730
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"

    # TSV parity check
    with open(os.path.join(HERE, "cat10730_groups.tsv"), encoding="utf-8") as f:
        lines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    header = lines[0].split("\t")
    rows = [dict(zip(header, ln.split("\t"))) for ln in lines[1:]]
    assert len(rows) == 8, f"expected 8 TSV rows, got {len(rows)}"

    cats = {}
    for r in rows:
        cats[r["category"]] = cats.get(r["category"], 0) + 1
    assert cats.get("target_alias") == 3
    assert cats.get("new_unindexed_witness") == 2
    assert cats.get("rejected_key_collision") == 3

    # Replay parity
    sys.path.insert(0, HERE)
    import replay_cat10730

    tsv_target_ids = [r["record_id"] for r in rows if r["category"] == "target_alias"]
    assert tsv_target_ids == [a["record_id"] for a in replay_cat10730.TARGET_ALIASES]
    tsv_witness_ids = [r["record_id"] for r in rows if r["category"] == "new_unindexed_witness"]
    assert tsv_witness_ids == [w["record_id"] for w in replay_cat10730.NEW_WITNESSES]
    for r in rows:
        if r["category"] == "new_unindexed_witness":
            match = [w for w in replay_cat10730.NEW_WITNESSES if w["record_id"] == r["record_id"]][0]
            assert int(r["offset_days"]) == match["offset_days"]

    stats = replay_cat10730.run_stats()
    rep = ver["reproduced_in_replay"]
    assert stats == rep, f"replay parity mismatch:\n  stats={stats}\n  rep={rep}"

    # Verify _ia scan SHA-256 digests when running inside local sortie workspace
    ia_dir = os.path.join(HERE, "_ia")
    ia_checked = 0
    if os.path.isdir(ia_dir):
        for src in ver["sources"]:
            p = os.path.join(ia_dir, src["filename"])
            if os.path.isfile(p):
                assert sha256_file(p) == src["sha256"], f"SHA mismatch on {src['filename']}"
                assert os.path.getsize(p) == src["bytes"], f"size mismatch on {src['filename']}"
                ia_checked += 1

    print(
        f"VERIFY PASS: cat10730 ({len(whitelist)} whitelisted files, "
        f"3 target aliases / 2 new unindexed witnesses / 3 rejected Vol. VI checks, "
        f"8 volumes ({stats['corpus_total_chars']} chars), "
        f"ia_sha_checked={ia_checked}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
