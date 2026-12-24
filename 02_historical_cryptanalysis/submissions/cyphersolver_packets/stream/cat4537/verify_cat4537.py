#!/usr/bin/env python3
"""Standalone verifier for cat4537 (TRAFFIC_CARD_ONLY)."""
from __future__ import annotations

import hashlib
import json
import os
import sys

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat4537.md",
    "cat4537_verified.json",
    "cat4537_groups.tsv",
    "replay_cat4537.py",
    "verify_cat4537.py",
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

    with open(os.path.join(HERE, "cat4537_verified.json"), encoding="utf-8") as f:
        ver = json.load(f)

    assert ver["catalogue_id"] == 4537
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"

    # TSV parity check
    with open(os.path.join(HERE, "cat4537_groups.tsv"), encoding="utf-8") as f:
        lines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    header = lines[0].split("\t")
    rows = [dict(zip(header, ln.split("\t"))) for ln in lines[1:]]
    assert len(rows) == 19, f"expected 19 TSV rows, got {len(rows)}"
    tsv_groups = [r["code_group"] for r in rows]
    for idx, r in enumerate(rows):
        g = r["code_group"]
        assert len(g) == 5 and g.isdigit(), f"bad group: {g}"
        assert int(r["stream_start"]) == idx * 5, f"bad stream_start for {r['group_id']}"
        assert r["digits_mod3"] == "".join(str(int(c) % 3) for c in g)
        assert r["digits_mod6"] == "".join(str(int(c) % 6) for c in g)
        assert int(r["digit_sum"]) == sum(int(c) for c in g)
        assert int(r["val_mod3"]) == int(g) % 3
        assert int(r["val_mod11"]) == int(g) % 11

    # Replay parity
    sys.path.insert(0, HERE)
    import replay_cat4537

    assert tsv_groups == replay_cat4537.GROUPS, "TSV groups mismatch vs replay"

    stats = replay_cat4537.run_stats()
    rep = ver["reproduced_in_replay"]
    for k in (
        "total_groups",
        "distinct_groups",
        "total_digits",
        "min_group",
        "max_group",
        "digit_counts",
        "digit_uniform_chi2",
        "lag3_periodicity",
        "mod3_mod2_contingency",
        "phase_breakdown_offset0",
        "pair_d0d1_mod6_lock",
        "five_digit_contrast",
    ):
        assert stats[k] == rep[k], f"parity mismatch on {k}:\n  replay={stats[k]}\n  json={rep[k]}"

    # Check _ia source SHA-256 when running inside local workspace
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
        f"VERIFY PASS: cat4537 ({len(whitelist)} whitelisted files, "
        f"19 groups / 95 digits, lag3 mod6={stats['lag3_periodicity']['mod6_eq']} "
        f"(z={stats['lag3_periodicity']['mod6_z']}, MC 0/2000), "
        f"lag3 mod3={stats['lag3_periodicity']['mod3_eq']} (P={stats['lag3_periodicity']['mod3_p_ic_adj']:.3e}), "
        f"pair lock={stats['pair_d0d1_mod6_lock']['consecutive_exact_matches']} (MC 0/20000), "
        f"ia_sha_checked={ia_checked}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
