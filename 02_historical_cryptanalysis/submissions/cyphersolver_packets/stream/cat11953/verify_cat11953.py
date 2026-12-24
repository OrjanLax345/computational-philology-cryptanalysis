#!/usr/bin/env python3
"""Self-contained verification script for Cat #11953 packet."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import replay_cat11953 as rp


def main() -> None:
    here = Path(__file__).resolve().parent
    required = ["LICENSE", "REPORT_cat11953.md", "cat11953_verified.json", "replay_cat11953.py", "verify_cat11953.py"]
    for name in required:
        assert (here / name).is_file(), f"Missing required file: {name}"

    data = json.loads((here / "cat11953_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 11953
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    assert data["cipher_runs"] == rp.CIPHER_RUNS
    assert len(data["ciphertext_tokens"]) == 26
    assert rp.compute_stats(data["cipher_runs"]) == data["statistics"]

    esc = data["escalation_checklist"]
    expected_checks = {
        "check1_companion_folder_sweep",
        "check2_digit_perm_120",
        "check3_block_route_transposition",
        "check4_sibling_target_lookup",
        "check5_free_homophone_and_full_corpus",
    }
    assert set(esc.keys()) == expected_checks
    for k, v in esc.items():
        assert v["status"] in {"RUN", "HIT", "NOT_APPLICABLE"}, f"Bad status on {k}"
        assert v.get("notes", "").strip(), f"Empty notes on {k}"

    nom = data["escalation_nomination"]
    assert nom["nominate"] is True
    assert nom["priority"] == "MEDIUM"
    assert nom["hook_type"] == "structural_law"
    assert nom["evidence"].strip()

    report = (here / "REPORT_cat11953.md").read_text(encoding="utf-8")
    assert "cbbffea94912c3cf3b1aa9a30338585908485e11146d3fb4608da8013b351536" in report
    assert "2 47 10 12 28 55 15 11 17 35 59 45 3 6 2 28 63 3 12 16 48 20 44 17 11 1" in report
    print("VERIFY OK: Cat #11953 packet passed all self-contained checks.")


if __name__ == "__main__":
    main()
