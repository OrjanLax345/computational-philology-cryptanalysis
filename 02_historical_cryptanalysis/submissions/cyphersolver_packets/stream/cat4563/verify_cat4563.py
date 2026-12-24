#!/usr/bin/env python3
"""Self-contained verification script for Cat #4563 (AHEA009 p. 1, telegram 45).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import replay_cat4563 as replay  # noqa: E402

STATIC_WHITELIST = (
    "LICENSE",
    "REPORT_cat4563.md",
    "cat4563_verified.json",
    "replay_cat4563.py",
    "verify_cat4563.py",
)


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    manifest_path = HERE / "packet_manifest.json"
    if manifest_path.is_file():
        wl = list(json.loads(manifest_path.read_text(encoding="utf-8"))["mirror_whitelist"])
    else:
        wl = list(STATIC_WHITELIST)
    for rel in wl:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"missing/empty whitelisted file: {rel}"

    data = json.loads((HERE / "cat4563_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 4563
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    got = replay.compute_stats(data["transcription_lines"])
    exp = data["stats"]
    for k in (
        "total_groups", "unique_groups", "count_4d", "unique_4d", "count_5d", "unique_5d",
        "aa_min", "aa_max", "aa_unique", "bb_min", "bb_max", "bb_unique",
        "bb_in_01_09", "bb_in_10_18", "bb_in_19_46", "g5_min", "g5_max", "repeats",
    ):
        assert got[k] == exp[k], f"{k}: {got[k]!r} != {exp[k]!r}"
    for k in ("aa_ic", "bb_ic", "bb_gap_prob_uniform_01_46"):
        assert abs(got[k] - exp[k]) < 1e-6, f"{k}: {got[k]} != {exp[k]}"

    ec = data["escalation_checklist"]
    for k in (
        "check1_companion_folder_sweep",
        "check2_digit_perm_120",
        "check3_block_route_transposition",
        "check4_sibling_target_lookup",
        "check5_free_homophone_and_full_corpus",
    ):
        assert k in ec and ec[k]["status"] in ("RUN", "HIT", "NOT_APPLICABLE")
    nom = data["escalation_nomination"]
    assert nom["nominate"] is True and nom["priority"] == "MEDIUM" and nom["hook_type"] == "structural_law"

    ia_dir = HERE / "_ia"
    disk_checked = 0
    for src in data["sources"]:
        sha = src["sha256"].lower()
        assert len(sha) == 64 and all(c in "0123456789abcdef" for c in sha)
        lf = ia_dir / src["file"]
        if ia_dir.is_dir() and lf.is_file():
            assert _sha256_file(lf) == sha, f"SHA-256 mismatch: {lf.name}"
            disk_checked += 1

    print(
        f"VERIFY_OK cat4563 groups={got['total_groups']} (4d={got['count_4d']}, 5d={got['count_5d']}) "
        f"bb_gap_p={got['bb_gap_prob_uniform_01_46']} whitelist={len(wl)} disk_sha256={disk_checked}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
