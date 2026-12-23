#!/usr/bin/env python3
"""Standalone verifier for cat11955 (TRAFFIC_CARD_ONLY)."""
from __future__ import annotations

import hashlib
import json
import os
import sys

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11955.md",
    "cat11955_verified.json",
    "cat11955_groups.tsv",
    "replay_cat11955.py",
    "verify_cat11955.py",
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

    # Load verified JSON
    vpath = os.path.join(HERE, "cat11955_verified.json")
    with open(vpath, encoding="utf-8") as f:
        ver = json.load(f)

    assert ver["catalogue_id"] == 11955, "catalogue_id mismatch"
    assert ver["verdict"] == "TRAFFIC_CARD_ONLY", "verdict mismatch"

    # Verify TSV matches raw_tokens and lengths
    tsv_path = os.path.join(HERE, "cat11955_groups.tsv")
    with open(tsv_path, encoding="utf-8") as f:
        lines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    header = lines[0].split("\t")
    rows = [dict(zip(header, ln.split("\t"))) for ln in lines[1:]]
    assert len(rows) == 9, f"expected 9 TSV rows, got {len(rows)}"
    tsv_tokens = [r["raw_ink"] for r in rows]
    assert tsv_tokens == ver["transcription"]["raw_tokens"], "TSV vs JSON raw_tokens mismatch"
    assert sum(int(r["len"]) for r in rows) == 62, "total char count != 62"

    # Replay parity check
    sys.path.insert(0, HERE)
    import replay_cat11955

    stats = replay_cat11955.run_stats()
    rep = ver["reproduced_in_replay"]
    for k in (
        "n_tokens",
        "n_chars",
        "unique_raw",
        "unique_norm26",
        "ic_raw",
        "ic_norm26",
        "missing_raw_az",
        "missing_norm26",
        "max_missing_gap_norm26",
    ):
        assert stats[k] == rep[k], f"parity mismatch on {k}: {stats[k]} vs {rep[k]}"

    assert stats["vowel_check_s1"]["max_vowel_run_s1_literal"] == rep["vowel_check_s1"]["max_vowel_run_s1_literal"]
    assert stats["vowel_check_s1"]["max_vowel_run_s1_preserve_aacute"] == rep["vowel_check_s1"]["max_vowel_run_s1_preserve_aacute"]
    assert stats["caesar_top3_chi2"][0]["shift_minus"] == 1
    assert stats["caesar_top3_chi2"][0]["chi2"] == rep["caesar_top3_chi2"][0]["chi2"]
    assert stats["sum_conservation"] == rep["sum_conservation"], "sum_conservation mismatch"
    assert stats["slice_caesar_peaks"] == rep["slice_caesar_peaks"], "slice_caesar_peaks mismatch"
    assert stats["monte_carlo_seed1984"]["random_mono_min_chi_le_obs"] == rep["monte_carlo_seed1984"]["random_mono_min_chi_le_obs"]
    assert stats["monte_carlo_seed1984"]["es_true_chi_le_obs"] == rep["monte_carlo_seed1984"]["es_true_chi_le_obs"]
    assert stats["word_final_test"]["mc_es_end_le_s1"] == rep["word_final_test"]["mc_es_end_le_s1"]

    # Check _ia source SHA-256 only when running inside the sortie workspace
    ia_dir = os.path.join(HERE, "_ia")
    ia_checked = 0
    if os.path.isdir(ia_dir):
        for src in ver["sources"]:
            p = os.path.join(ia_dir, src["filename"])
            if os.path.isfile(p):
                actual = sha256_file(p)
                assert actual == src["sha256"], f"SHA mismatch on {src['filename']}"
                assert os.path.getsize(p) == src["bytes"], f"size mismatch on {src['filename']}"
                ia_checked += 1

    print(
        f"VERIFY PASS: cat11955 ({len(whitelist)} whitelisted files, 9 tokens, 62 chars, "
        f"IC={stats['ic_raw']}, shift-1 chi2={stats['caesar_top3_chi2'][0]['chi2']}, "
        f"ia_sha_checked={ia_checked}, verdict=TRAFFIC_CARD_ONLY)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
