#!/usr/bin/env python3
"""Self-contained verification script for Catalogue ID 7065 packet.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat7065.md",
    "cat7065_groups.tsv",
    "cat7065_verified.json",
    "replay_cat7065.py",
    "verify_cat7065.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_whitelist() -> list[str]:
    manifest = HERE / "packet_manifest.json"
    if manifest.is_file():
        data = json.loads(manifest.read_text(encoding="utf-8"))
        wl = data.get("mirror_whitelist")
        if isinstance(wl, list) and wl:
            return [str(x) for x in wl]
    return list(STATIC_WHITELIST)


def main() -> int:
    errors: list[str] = []
    wl = load_whitelist()
    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty whitelisted file: {rel}")

    vj = json.loads((HERE / "cat7065_verified.json").read_text(encoding="utf-8"))
    if vj.get("catalog_id") != 7065:
        errors.append("catalog_id mismatch")
    if vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {vj.get('verdict')}")

    sha_checked = 0
    for art in vj.get("source_artifacts", []):
        local = HERE / "_ia" / art["file"]
        if local.is_file():
            sha_checked += 1
            actual = sha256_file(local)
            if actual != art["sha256"]:
                errors.append(f"SHA mismatch for {art['file']}: {actual} != {art['sha256']}")

    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat7065.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        errors.append(f"replay_cat7065.py failed: {proc.stderr.strip()}")
    else:
        rep = json.loads(proc.stdout)
        st = vj["stats"]
        for key in (
            "b1_complete_5d",
            "b1_partial",
            "b1_unique_5d",
            "b1_repeats",
            "b2_complete_5d",
            "b2_partial",
            "b2_unique_5d",
            "b2_repeats",
            "total_complete_5d",
            "total_partial",
            "total_unique_5d",
            "cross_block_overlaps",
            "b3_saf_ababab_count",
            "b3_saf_value_counts_top",
            "pos_unique_counts",
            "digit_counts_unique_90",
            "digit_chi2_df9",
            "val_mod3_chi2_df2",
            "val_mod9_chi2_df8",
            "val_mod11_chi2_df10",
            "dsum_mod10_chi2_df9",
        ):
            if rep[key] != st[key]:
                errors.append(f"stat mismatch for {key}: replay={rep[key]} != verified={st[key]}")
        if abs(float(rep["p_digit8_le_11_of_450"]) - float(st["p_digit8_le_11_of_450"])) > 1e-12:
            errors.append(f"p_digit8 mismatch: {rep['p_digit8_le_11_of_450']} != {st['p_digit8_le_11_of_450']}")
        if rep["perm120_identity_score"] != 0.05 or rep["perm120_best_score"] != 0.05:
            errors.append(f"perm120 mismatch: id={rep['perm120_identity_score']} best={rep['perm120_best_score']}")

    result = {
        "status": "PASS" if not errors else "FAIL",
        "whitelist_checked": len(wl),
        "local_sha256_checked": sha_checked,
        "errors": errors,
    }
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
