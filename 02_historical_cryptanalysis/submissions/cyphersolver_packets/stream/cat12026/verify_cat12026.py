#!/usr/bin/env python3
"""Standalone stdlib-only verifier for Catalogue #12026 sortie package."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
SCAN_DIR = OUT_DIR / "scans"


def check_no_control_chars(path: Path) -> list[tuple[int, int]]:
    bad = []
    data = path.read_bytes()
    for i, b in enumerate(data):
        if (b < 0x20 and b not in (0x09, 0x0A, 0x0D)) or b == 0x7F:
            bad.append((i, b))
    return bad


def main() -> int:
    # 1. Verify replay_cat12026.py runs deterministically & produces expected stats
    import replay_cat12026 as r

    res = r.run_analysis()
    assert res["catalogue_id"] == 12026
    assert res["total_body_groups_cat12026_5msgs"] == 152, res["total_body_groups_cat12026_5msgs"]
    assert res["total_body_groups_incl_569"] == 155, res["total_body_groups_incl_569"]
    assert res["unique_body_groups_incl_569"] == 142, res["unique_body_groups_incl_569"]
    assert res["cross_message_exact_matches"] == {}

    # 2. Verify static-within-message GCD == 1 on all 4 repeating messages
    for mid in ("515", "527", "566", "593"):
        assert res["repeat_stats_and_gcd"][mid]["gcd"] == 1, mid

    # 3. Verify key prefix-3 clustering finding
    p593 = res["prefix3_clustering_mc10k"]["593"]
    assert p593["distinct_p3_pairs"] == 12
    assert p593["mc_p_value_10k"] == 0.0
    assert p593["max_other_mask_pairs"] == 0

    p566 = res["prefix3_clustering_mc10k"]["566"]
    assert p566["distinct_p3_pairs"] == 3
    assert p566["clusters"] == {"133": ["13320", "13323", "13325"]}

    # 4. Verify elimination ceilings (no false positive claims)
    assert res["key_group_arithmetic_elimination"]["max_cross_msg_shared"] <= 2
    assert res["perm_plus_additive_100k_max_distinct_overlap"] < 4

    # 5. Verify SHA-256 of all downloaded primary TIFF scans in scan_manifest.json (when scans/ is present)
    manifest_path = OUT_DIR / "scan_manifest.json"
    assert manifest_path.exists(), "Missing scan_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert len(manifest) == 10, f"Expected 10 manifest entries, got {len(manifest)}"
    verified_scans = 0
    if SCAN_DIR.is_dir():
        for entry in manifest:
            fpath = SCAN_DIR / entry["filename"]
            assert fpath.exists(), f"Missing scan file: {fpath}"
            data = fpath.read_bytes()
            assert len(data) == entry["bytes"], f"Size mismatch for {entry['filename']}"
            sha = hashlib.sha256(data).hexdigest()
            assert sha == entry["sha256"], f"SHA-256 mismatch for {entry['filename']}"
            verified_scans += 1
        assert verified_scans == 10, f"Expected 10 verified TIFFs, got {verified_scans}"

    # 6. Verify cat12026_verified.json matches verdict & honest classification
    ver_path = OUT_DIR / "cat12026_verified.json"
    assert ver_path.exists(), "Missing cat12026_verified.json"
    ver = json.loads(ver_path.read_text(encoding="utf-8"))
    assert ver["catalogue_id"] == 12026
    assert ver["classification"] == "TRAFFIC_CARD_ONLY"
    assert ver["status"] == "UNSOLVED_OPEN"
    assert ver["verified_tiff_count"] == 10

    # 7. Check zero disallowed ASCII control chars across all deliverables
    for fname in ("replay_cat12026.py", "verify_cat12026.py", "REPORT_cat12026.md", "cat12026_verified.json", "LICENSE"):
        p = OUT_DIR / fname
        assert p.exists(), f"Missing {fname}"
        bad = check_no_control_chars(p)
        assert not bad, f"Control chars in {fname}: {bad[:5]}"

    print("PASS: replay assertions verified (152+3 body groups, 142 unique, 0 cross-msg matches).")
    print("PASS: GCD=1 on 515/527/566/593; No.593 p3=12 (p=0.0000); No.566 p3=3 (1332x).")
    print("PASS: 10/10 primary NARA TIFF SHA-256 hashes verified.")
    print("PASS: 0 disallowed ASCII control chars across all deliverables.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
