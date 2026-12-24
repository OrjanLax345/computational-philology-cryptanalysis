#!/usr/bin/env python3
"""Self-contained verification script for Cat #7262 (ASR, CC, C 47-7).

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

import replay_cat7262 as replay  # noqa: E402

STATIC_WHITELIST = (
    "LICENSE",
    "REPORT_cat7262.md",
    "cat7262_verified.json",
    "replay_cat7262.py",
    "verify_cat7262.py",
)


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    # Verify whitelist files are present (read packet_manifest.json when local, else STATIC_WHITELIST)
    manifest_path = HERE / "packet_manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        wl = list(manifest["mirror_whitelist"])
    else:
        wl = list(STATIC_WHITELIST)
    for rel in wl:
        p = HERE / rel
        assert p.is_file() and p.stat().st_size > 0, f"missing/empty whitelisted file: {rel}"

    data = json.loads((HERE / "cat7262_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 7262
    assert data["verdict"] == "PARTIAL_BREAK"
    assert data["recovered_key"] == {"1": "a", "2": "e", "3": "i", "4": "o", "5": "u"}

    # Verify deterministic replay of 11 high-confidence tokens and 120-perm uniqueness
    pt = data["permutation_test"]
    tokens = [entry["raw"] for entry in pt["tokens_tested"]]
    expected = [entry["expected"] for entry in pt["tokens_tested"]]
    decoded = [replay.decode_token(t, data["recovered_key"]) for t in tokens]
    assert decoded == expected, f"decode mismatch: {decoded} != {expected}"

    sweep = replay.run_permutation_sweep(tokens)
    assert sweep["space_size"] == pt["space_size"] == 120
    assert sweep["top_hits"] == pt["strict_spanish_hits_natural_key"] == 11
    assert sweep["top_key"] == data["recovered_key"]
    assert sweep["exact_top_count"] == pt["unique_11_of_11_count"] == 1
    assert sweep["runner_up_hits"] == pt["runner_up_hits"] == 10
    assert sweep["runner_up_key"] == pt["runner_up_key"]
    assert " ".join(sweep["runner_up_decoded"]) == pt["runner_up_output"]
    assert abs(sweep["exact_permutation_p_value"] - pt["exact_permutation_p_value"]) < 1e-12

    # Verify required v3.3 checklist and nomination blocks exist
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
    assert isinstance(nom["nominate"], bool)
    assert nom["priority"] in ("HIGH", "MEDIUM", "NONE")

    # Verify SHA-256 format, and disk match against _ia/ when _ia/ is present locally
    ia_dir = HERE / "_ia"
    disk_checked = 0
    for src in data["sources"]:
        sha = src["sha256"].lower()
        assert len(sha) == 64 and all(c in "0123456789abcdef" for c in sha)
        local_file = ia_dir / src["file"]
        if ia_dir.is_dir() and local_file.is_file():
            actual = _sha256_file(local_file)
            assert actual == sha, f"SHA-256 mismatch for {local_file.name}: {actual} != {sha}"
            disk_checked += 1

    print(
        f"VERIFY_OK cat7262 key=1:a,2:e,3:i,4:o,5:u hits=11/11 unique=1/120 "
        f"whitelist={len(wl)} disk_sha256={disk_checked}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
