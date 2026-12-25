#!/usr/bin/env python3
"""Self-contained verification script for Cat #12188 packet.

MIT License — Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import replay_cat12188 as rp

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat12188.md",
    "cat12188_verified.json",
    "replay_cat12188.py",
    "verify_cat12188.py",
]
EXPECTED_PDF_SHA256 = "3332d4fd66cee070008df29a02c75a78fa3045e6345eb00625e4c7310bee693c"


def main() -> None:
    here = Path(__file__).resolve().parent
    for name in STATIC_WHITELIST:
        p = here / name
        assert p.is_file(), f"Missing required file: {name}"
        raw = p.read_text(encoding="utf-8")
        bad_ctrl = [ord(ch) for ch in raw if ord(ch) < 32 and ch not in ("\n", "\r", "\t")]
        assert not bad_ctrl, f"ASCII control chars found in {name}: {bad_ctrl}"

    # Conditional SHA-256 check if raw archival PDF is present under _ia/
    pdf_path = here / "_ia" / "SEDENA_AH_XI_481_4_14609_19.pdf"
    if pdf_path.is_file():
        digest = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
        assert digest == EXPECTED_PDF_SHA256, f"PDF SHA-256 mismatch: {digest}"

    data = json.loads((here / "cat12188_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 12188
    assert data["verdict"] == "TRAFFIC_CARD_ONLY"
    assert data["source_pdf_sha256"] == EXPECTED_PDF_SHA256
    assert data["cipher_words"] == rp.CIPHER_WORDS

    stats = rp.compute_stats(data["cipher_words"])
    assert stats == data["statistics"], f"Stats mismatch:\n{stats}\n!=\n{data['statistics']}"
    assert stats["total_tokens"] == 68
    assert stats["unique_tokens"] == 52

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
    assert nom["hook_type"] == "companion_archive"
    assert nom["evidence"].strip()

    report = (here / "REPORT_cat12188.md").read_text(encoding="utf-8")
    assert EXPECTED_PDF_SHA256 in report
    assert "55 69" in report and "55 *" in report and "55 86" in report
    print("VERIFY OK: Cat #12188 packet passed all self-contained checks.")


if __name__ == "__main__":
    main()
