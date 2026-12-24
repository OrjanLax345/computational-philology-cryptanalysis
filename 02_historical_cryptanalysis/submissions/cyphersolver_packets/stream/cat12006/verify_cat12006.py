#!/usr/bin/env python3
"""Standalone verifier for cat12006 (TRAFFIC_CARD_ONLY)."""
from __future__ import annotations

import hashlib
import json
import os
import sys

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat12006.md",
    "cat12006_verified.json",
    "cat12006_messages.tsv",
    "cat12006_tokens.tsv",
    "replay_cat12006.py",
    "verify_cat12006.py",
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

    with open(os.path.join(HERE, "cat12006_verified.json"), encoding="utf-8") as f:
        ver = json.load(f)

    assert ver["catalogue_id"] == 12006
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"

    # Messages TSV parity
    with open(os.path.join(HERE, "cat12006_messages.tsv"), encoding="utf-8") as f:
        mlines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    mhdr = mlines[0].split("\t")
    mrows = [dict(zip(mhdr, ln.split("\t"))) for ln in mlines[1:]]
    assert len(mrows) == 9, f"expected 9 message rows, got {len(mrows)}"

    # Tokens TSV parity
    with open(os.path.join(HERE, "cat12006_tokens.tsv"), encoding="utf-8") as f:
        tlines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    thdr = tlines[0].split("\t")
    trows = [dict(zip(thdr, ln.split("\t"))) for ln in tlines[1:]]
    assert len(trows) == 138, f"expected 138 token rows, got {len(trows)}"

    sys.path.insert(0, HERE)
    import replay_cat12006

    expected_toks = [t for m in replay_cat12006.MESSAGES for t in m[9]]
    tsv_toks = [r["token"] for r in trows]
    assert tsv_toks == expected_toks, "TSV token sequence mismatch vs replay"

    for r in trows:
        tok = r["token"]
        assert len(tok) == 4
        assert r["pos0"] == tok[0] and r["pos1"] == tok[1] and r["pos2"] == tok[2] and r["pos3"] == tok[3]
        assert int(r["has_internal_repeat"]) == (1 if len(set(tok)) < 4 else 0)

    stats = replay_cat12006.run_stats()
    rep = ver["reproduced_in_replay"]
    for k in (
        "message_count",
        "total_body_groups",
        "unique_body_groups",
        "total_chars",
        "alphabet_size_observed",
        "chi2_df29",
        "ic",
        "pos_distinct_of_30",
        "pos0_chi2_df29",
        "pos0_m_count",
        "internal_repeat_groups",
        "internal_repeat_expected",
        "internal_repeat_p_le",
        "repeated_group_count",
        "repeated_groups",
        "hd1_pair_count",
        "hd1_expected_uniform",
        "hd1_enrichment_ratio",
        "hd1_by_diff_pos",
        "hd1_pairs",
    ):
        assert stats[k] == rep[k], f"parity mismatch on {k}"

    # Verify _ia SHA-256 digests when running inside sortie workspace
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
        f"VERIFY PASS: cat12006 ({len(whitelist)} whitelisted files, "
        f"9 messages / 138 body groups / 123 unique, chi2={stats['chi2_df29']}, "
        f"pos0_m={stats['pos0_m_count']}/138 (15/30 init letters), "
        f"internal_rep={stats['internal_repeat_groups']}/138 (P={stats['internal_repeat_p_le']:.3e}), "
        f"hd1={stats['hd1_pair_count']} (16.8x), ia_sha_checked={ia_checked}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
