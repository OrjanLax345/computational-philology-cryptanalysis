#!/usr/bin/env python3
"""Standalone verifier for cat6185 (TRAFFIC_CARD_ONLY).

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat6185.md",
    "cat6185_verified.json",
    "cat6185_groups.tsv",
    "replay_cat6185.py",
    "verify_cat6185.py",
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

    with open(os.path.join(HERE, "cat6185_verified.json"), encoding="utf-8") as f:
        ver = json.load(f)

    assert ver["catalogue_id"] == 6185
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"

    # TSV parity check
    with open(os.path.join(HERE, "cat6185_groups.tsv"), encoding="utf-8") as f:
        lines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    header = lines[0].split("\t")
    rows = [dict(zip(header, ln.split("\t"))) for ln in lines[1:]]
    assert len(rows) == 34, f"expected 34 TSV rows, got {len(rows)}"

    tsv_groups = []
    for r in rows:
        g = r["code_group"]
        assert len(g) == 5 and g.isdigit(), f"bad group: {g}"
        for i in range(5):
            assert int(r[f"d{i}"]) == int(g[i]), f"d{i} mismatch for {r['occ_id']}"
        assert int(r["d1_in_1_6"]) == (1 if g[1] in "123456" else 0)
        assert int(r["d1d2d3_mod3"]) == (int(g[1]) + int(g[2]) + int(g[3])) % 3
        assert int(r["d0d2d4_mod3"]) == (int(g[0]) + int(g[2]) + int(g[4])) % 3
        tsv_groups.append(g)

    # Replay parity
    sys.path.insert(0, HERE)
    import replay_cat6185

    assert tsv_groups == replay_cat6185.GROUPS, "TSV groups mismatch vs replay"
    stats = replay_cat6185.run_stats()
    rep = ver["reproduced_in_replay"]
    assert stats == rep, f"replay parity mismatch:\n  stats={stats}\n  rep={rep}"

    # Verify _ia scan SHA-256 digests when running inside local workspace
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
        f"VERIFY PASS: cat6185 ({len(whitelist)} whitelisted files, "
        f"34 occ / 34 distinct, d1 in 1..6: {stats['d1_in_1_6_count']}/34 (P={stats['d1_in_1_6_p_raw']:.3e}), "
        f"ia_sha_checked={ia_checked}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
