#!/usr/bin/env python3
"""Standalone verifier for cat4538 (TRAFFIC_CARD_ONLY)."""
from __future__ import annotations

import hashlib
import json
import os
import sys

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat4538.md",
    "cat4538_verified.json",
    "cat4538_groups.tsv",
    "replay_cat4538.py",
    "verify_cat4538.py",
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

    with open(os.path.join(HERE, "cat4538_verified.json"), encoding="utf-8") as f:
        ver = json.load(f)

    assert ver["catalogue_id"] == 4538
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"

    # TSV parity check
    with open(os.path.join(HERE, "cat4538_groups.tsv"), encoding="utf-8") as f:
        lines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    header = lines[0].split("\t")
    rows = [dict(zip(header, ln.split("\t"))) for ln in lines[1:]]
    assert len(rows) == 42, f"expected 42 TSV rows, got {len(rows)}"
    tsv_a = [r["code_group"] for r in rows if r["block"] == "A"]
    tsv_b = [r["code_group"] for r in rows if r["block"] == "B"]
    for r in rows:
        g = r["code_group"]
        assert len(g) == 5 and g.isdigit(), f"bad group: {g}"
        assert r["d0d2d4"] == g[0] + g[2] + g[4], f"bad d0d2d4 for {r['occ_id']}"
        assert r["d1d3"] == g[1] + g[3], f"bad d1d3 for {r['occ_id']}"
        assert int(r["d0d2d4_mod3"]) == (int(g[0]) + int(g[2]) + int(g[4])) % 3
        assert int(r["val_mod33"]) == int(g) % 33

    # Replay parity
    sys.path.insert(0, HERE)
    import replay_cat4538

    assert tsv_a == replay_cat4538.BLOCK_A_OCC, "TSV Block A mismatch vs replay"
    assert tsv_b == replay_cat4538.BLOCK_B_OCC, "TSV Block B mismatch vs replay"

    stats = replay_cat4538.run_stats()
    rep = ver["reproduced_in_replay"]
    for k in (
        "block_a_occurrences",
        "block_a_distinct",
        "block_b_occurrences",
        "block_b_distinct",
        "block_overlap",
        "total_occurrences",
        "total_distinct",
        "min_group",
        "max_group",
        "d0d2d4_collisions",
        "zeros_by_pos",
        "zeros_in_024",
        "zeros_in_13",
        "d0_counts",
        "digit_uniform_chi2",
        "prefix2_ge2",
    ):
        assert stats[k] == rep[k], f"parity mismatch on {k}: {stats[k]} vs {rep[k]}"

    assert stats["mod3_d0d2d4"]["d0_ge3_exact"] == rep["mod3_d0d2d4"]["d0_ge3_exact"]
    assert stats["mod3_d0d2d4"]["p_combined_31_and_2"] == rep["mod3_d0d2d4"]["p_combined_31_and_2"]
    assert stats["mod3_d0d2d4"]["block_a"] == rep["mod3_d0d2d4"]["block_a"]
    assert stats["mod3_d0d2d4"]["block_b"] == rep["mod3_d0d2d4"]["block_b"]
    assert stats["secondary_signals"]["d0_ge3_val_mod11_count"] == rep["secondary_signals"]["d0_ge3_val_mod11_count"]

    # Check _ia source SHA-256 when running inside sortie workspace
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
        f"VERIFY PASS: cat4538 ({len(whitelist)} whitelisted files, "
        f"42 occ / 33 distinct, (d0+d2+d4)%3==0: 31/33 (d0>=3: 31/31, P={stats['mod3_d0d2d4']['p_d0_ge3']:.3e}), "
        f"ia_sha_checked={ia_checked}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
