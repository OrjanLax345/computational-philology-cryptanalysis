#!/usr/bin/env python3
"""Standalone verifier for cat6066 (TRAFFIC_CARD_ONLY, 49-notice corpus + p^1 superencipherment)."""
from __future__ import annotations

import hashlib
import json
import os
import sys

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat6066.md",
    "cat6066_verified.json",
    "cat6066_target.tsv",
    "cat6066_series.tsv",
    "replay_cat6066.py",
    "verify_cat6066.py",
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

    with open(os.path.join(HERE, "cat6066_verified.json"), encoding="utf-8") as f:
        ver = json.load(f)

    assert ver["catalogue_id"] == 6066
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY"

    # Target TSV parity
    with open(os.path.join(HERE, "cat6066_target.tsv"), encoding="utf-8") as f:
        tlines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    thdr = tlines[0].split("\t")
    trows = [dict(zip(thdr, ln.split("\t"))) for ln in tlines[1:]]
    assert len(trows) == 22, f"expected 22 target rows, got {len(trows)}"

    # Series TSV parity
    with open(os.path.join(HERE, "cat6066_series.tsv"), encoding="utf-8") as f:
        slines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    shdr = slines[0].split("\t")
    srows = [dict(zip(shdr, ln.split("\t"))) for ln in slines[1:]]
    assert len(srows) == 49, f"expected 49 series rows, got {len(srows)}"

    sys.path.insert(0, HERE)
    import replay_cat6066

    tsv_target = [(int(r["page"]), int(r["entry"])) for r in trows]
    assert tsv_target == [tuple(x) for x in replay_cat6066.NOTICES[0][6]], "target TSV mismatch vs replay"

    for r, n in zip(srows, replay_cat6066.NOTICES):
        assert r["date"] == n[0] and r["tag"] == n[1] and int(r["phase"]) == n[3] and int(r["pair_count"]) == len(n[6])

    stats = replay_cat6066.run_stats()
    rep = ver["reproduced_in_replay"]
    for k in (
        "notice_count",
        "phase1_notice_count",
        "phase2_notice_count",
        "target_pair_count",
        "total_pairs",
        "unique_pairs_raw",
        "unique_pairs_normalized",
        "p_min",
        "p_max",
        "p_mean",
        "l_min",
        "l_max",
        "l_mean",
        "p_hist_bins_50",
        "l_hist_bins_10",
        "l_hist_bins_5",
        "desc1_tag_sequence",
        "asc1_tag_sequence",
        "desc2_tag_sequence",
        "phase2_transform_matches",
        "elided_token_count",
        "elided_in_a_band_1_33",
        "elided_in_e_band_127_144",
        "elided_in_h_band_188",
        "elided_uniform_prob",
        "elided_tokens",
        "top_repeated_pairs_ge4",
        "target_overlaps_by_date",
    ):
        assert stats[k] == rep[k], f"parity mismatch on {k}"

    # Verify v3.2 5-check escalation checklist presence
    esc = ver.get("escalation_checklist", {})
    for ck in (
        "check1_companion_folder_sweep",
        "check2_digit_perm_120",
        "check3_block_route_transposition",
        "check4_sibling_target_lookup",
        "check5_free_homophone_and_full_corpus",
    ):
        assert ck in esc and esc[ck].get("status") in ("RUN", "HIT", "NOT_APPLICABLE"), f"bad checklist {ck}"

    # Verify _ia SHA-256 digests when running inside local working directory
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
        f"VERIFY_OK: cat6066 ({len(whitelist)} whitelisted files, "
        f"{stats['notice_count']} notices [P1={stats['phase1_notice_count']}, P2={stats['phase2_notice_count']}] / "
        f"{stats['total_pairs']} pairs / {stats['unique_pairs_normalized']} unique norm, "
        f"p^1_matches={stats['phase2_transform_matches']['p_xor_1_open_spread']} vs id={stats['phase2_transform_matches']['identity']}, "
        f"elided={stats['elided_token_count']}/{stats['elided_token_count']} (P={stats['elided_uniform_prob']:.3e}), "
        f"ia_sha_checked={ia_checked}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
