#!/usr/bin/env python3
"""Self-contained verification script for Catalogue ID 11735 packet.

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
    "REPORT_cat11735.md",
    "cat11735_tokens.tsv",
    "cat11735_cx232_candidates.tsv",
    "cat11735_verified.json",
    "replay_cat11735.py",
    "verify_cat11735.py",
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

    vj = json.loads((HERE / "cat11735_verified.json").read_text(encoding="utf-8"))
    if vj.get("catalog_id") != 11735:
        errors.append("catalog_id mismatch")
    if vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {vj.get('verdict')}")

    # Verify local source artifact SHA-256 digests when _ia/ is available
    sha_checked = 0
    for art in vj.get("source_artifacts", []):
        local = HERE / "_ia" / art["file"]
        if local.is_file():
            sha_checked += 1
            actual = sha256_file(local)
            if actual != art["sha256"]:
                errors.append(f"SHA mismatch for {art['file']}: {actual} != {art['sha256']}")

    # Run deterministic replay and compare stats
    proc = subprocess.run(
        [sys.executable, "-B", str(HERE / "replay_cat11735.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        errors.append(f"replay_cat11735.py failed: {proc.stderr.strip()}")
    else:
        rep = json.loads(proc.stdout)
        st = vj["stats"]
        for key in (
            "code_groups_5digit",
            "numeric_tokens_3digit",
        ):
            if rep[key] != vj[key]:
                errors.append(f"top-level mismatch for {key}: replay={rep[key]} != verified={vj[key]}")
        for key in (
            "count_5digit_groups",
            "unique_5digit_groups",
            "repeated_groups",
            "min_5digit",
            "max_5digit",
            "mean_5digit",
            "median_5digit",
            "leading_digit_counts",
            "pos_unique_counts",
            "suffix_3_repeats",
        ):
            if rep[key] != st[key]:
                errors.append(f"stat mismatch for {key}: replay={rep[key]} != verified={st[key]}")
        for key in (
            "p_sample_range_vs_32k",
            "p_sample_range_vs_50k",
            "p_sample_range_vs_100k",
        ):
            if abs(float(rep[key]) - float(st[key])) > max(1e-12, 1e-3 * abs(float(st[key]))):
                errors.append(f"range p-value mismatch for {key}: replay={rep[key]} != verified={st[key]}")
        if abs(float(rep["perm120_identity_score"]) - 58.05) > 1e-6 or abs(float(rep["perm120_best_score"]) - 59.0) > 1e-6:
            errors.append(f"perm120 score mismatch: id={rep['perm120_identity_score']} best={rep['perm120_best_score']}")
        if rep["word_count_reconciled"] != vj["header_fields"]["word_count_declared"]:
            errors.append(f"word count mismatch: {rep['word_count_reconciled']} != 30")
        if rep["cx232_palma_rows"] != 5:
            errors.append(f"expected 5 Palma-related rows (4 authored + 1 mentioning Palma), got {rep['cx232_palma_rows']}")
        if rep["cx232_unsummarized_rows"] != 21:
            errors.append(f"expected 21 unsummarized rows, got {rep['cx232_unsummarized_rows']}")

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
