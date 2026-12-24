#!/usr/bin/env python3
"""Self-contained verification script for Cat #11484 packet."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import replay_cat11484 as rp

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat11484.md",
    "cat11484_key.tsv",
    "cat11484_verified.json",
    "replay_cat11484.py",
    "verify_cat11484.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    here = Path(__file__).resolve().parent
    manifest_p = here / "packet_manifest.json"
    if manifest_p.is_file():
        wl = json.loads(manifest_p.read_text(encoding="utf-8"))["mirror_whitelist"]
    else:
        wl = STATIC_WHITELIST
    for name in wl:
        assert (here / name).is_file(), f"Missing whitelisted file: {name}"

    data = json.loads((here / "cat11484_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 11484
    assert data["verdict"] == "PARTIAL_BREAK"

    tb, p38 = rp.load_key(here / "cat11484_key.tsv")
    metrics = rp.compute_metrics(data, tb, p38)
    assert metrics == data["metrics"], f"Metrics mismatch: {metrics} != {data['metrics']}"
    assert metrics["unused_key_rows"] == 0

    assert "".join(tb[c] for c in [101, 155, 261, 110]) == "palacios"
    assert "".join(tb[c] for c in [203, 75, 251]) == "hasido"

    esc = data["escalation_checklist"]
    expected = {
        "check1_companion_folder_sweep",
        "check2_digit_perm_120",
        "check3_block_route_transposition",
        "check4_sibling_target_lookup",
        "check5_free_homophone_and_full_corpus",
    }
    assert set(esc.keys()) == expected
    for k, v in esc.items():
        assert v["status"] in {"RUN", "HIT", "NOT_APPLICABLE"}, f"Bad status on {k}"
        assert v.get("notes", "").strip(), f"Empty notes on {k}"

    # Conditional local _ia/ disk SHA-256 verification (skipped in isolated temp dir)
    ia_dir = here / "_ia"
    disk_checked = 0
    if ia_dir.is_dir():
        for entry in data.get("local_scans", []):
            p = ia_dir / entry["filename"]
            if p.is_file():
                actual = sha256_file(p)
                assert actual == entry["sha256"], f"SHA mismatch on {p.name}: {actual}"
                assert p.stat().st_size == entry["bytes"], f"Size mismatch on {p.name}"
                disk_checked += 1

    print(f"VERIFY OK: Cat #11484 (whitelist={len(wl)}, disk_sha256={disk_checked}, unused_key_rows=0)")


if __name__ == "__main__":
    main()
