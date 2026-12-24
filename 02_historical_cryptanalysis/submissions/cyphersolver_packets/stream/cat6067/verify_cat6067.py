#!/usr/bin/env python3
"""Self-contained verification script for Cat #6067 (Le Figaro 1892-11-29 and pooled siblings).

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

import replay_cat6067 as replay  # noqa: E402

STATIC_WHITELIST = (
    "LICENSE",
    "REPORT_cat6067.md",
    "cat6067_verified.json",
    "replay_cat6067.py",
    "verify_cat6067.py",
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

    data = json.loads((HERE / "cat6067_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 6067
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    assert len(data["transcribed_notices"]) == 14

    n_1892 = [n for n in data["transcribed_notices"] if n["date"].startswith("1892")]
    assert len(n_1892) == 11
    s_1892 = replay.compute_stats(n_1892)
    s_all = replay.compute_stats(data["transcribed_notices"])

    for label, got, exp in (
        ("stats_1892", s_1892, data["stats_1892"]),
        ("stats_pooled_14", s_all, data["stats_pooled_14"]),
    ):
        for k in (
            "notices", "total_pairs", "unique_pairs", "p_min", "p_max", "q_min", "q_max",
            "exact_collisions_obs", "exact_collisions_exp", "exact_collision_ratio",
            "same_p_collisions_obs", "same_p_collisions_exp", "same_p_ratio",
            "q_eq_1_count", "q_eq_1_exp", "q_uniform_chi2_df5", "repeats",
        ):
            assert got[k] == exp[k], f"{label}.{k}: {got[k]!r} != {exp[k]!r}"
        assert abs(got["poisson_upper_tail_p"] - exp["poisson_upper_tail_p"]) < 1e-18

    # Escalation checklist & nomination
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
    assert nom["nominate"] is True and nom["priority"] == "HIGH" and nom["hook_type"] == "book_cipher"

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
        f"VERIFY_OK cat6067 notices=14 pairs={s_all['total_pairs']} "
        f"coll={s_all['exact_collisions_obs']}/{s_all['exact_collisions_exp']} "
        f"chi2_q={s_all['q_uniform_chi2_df5']} whitelist={len(wl)} disk_sha256={disk_checked}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
