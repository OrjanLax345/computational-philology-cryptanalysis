#!/usr/bin/env python3
"""Standalone verifier for cat5608 (TRAFFIC_CARD_ONLY).

MIT License: Copyright (c) 2026.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat5608.md",
    "cat5608_verified.json",
    "cat5608_groups.tsv",
    "replay_cat5608.py",
    "verify_cat5608.py",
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

    with open(os.path.join(HERE, "cat5608_verified.json"), encoding="utf-8") as f:
        ver = json.load(f)

    assert ver["catalogue_id"] == 5608
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"

    # TSV parity check
    with open(os.path.join(HERE, "cat5608_groups.tsv"), encoding="utf-8") as f:
        lines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    header = lines[0].split("\t")
    rows = [dict(zip(header, ln.split("\t"))) for ln in lines[1:]]
    assert len(rows) == 22, f"expected 22 TSV rows, got {len(rows)}"

    sys.path.insert(0, HERE)
    import replay_cat5608

    tsv_tokens = [r["raw_token"] for r in rows]
    assert tsv_tokens == replay_cat5608.TOKENS, "TSV tokens mismatch vs replay"

    stats = replay_cat5608.run_stats()
    rep = ver["reproduced_in_replay"]
    assert stats == rep, f"replay parity mismatch:\n  stats={stats}\n  rep={rep}"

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
        f"VERIFY PASS: cat5608 ({len(whitelist)} whitelisted files, "
        f"22 tokens / 27 alpha / 6 (2) modifiers, P_wo={stats['p_paren2_in_ior_wo_repl']:.3e}, "
        f"ia_sha_checked={ia_checked}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
