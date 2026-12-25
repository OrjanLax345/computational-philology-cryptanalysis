#!/usr/bin/env python3
"""Self-contained verification script for Catalogue #12191 full-break packet.

Runs both in-place and in an isolated temporary directory containing only
the whitelisted packet files.

MIT License — Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import replay_cat12191 as rp

STATIC_WHITELIST = [
    "LICENSE",
    "REPORT_cat12191.md",
    "ISSUE_DRAFT_cat12191.md",
    "cat12191_key.tsv",
    "cat12191_verified.json",
    "replay_cat12191.py",
    "verify_cat12191.py",
]
EXPECTED_PDF_SHA256 = "86deea7c0bc499b571a6b03e334dd2c30cd082cc6711a686bf32b2d3d080666d"
EXPECTED_DECODED = [
    "matarlosatodosinclusive",
    "nava",
    "plan",
    "romano",
]


def main() -> None:
    here = Path(__file__).resolve().parent

    # 1. File existence and zero ASCII control characters (<0x20 excl. \n \r \t)
    for name in STATIC_WHITELIST:
        p = here / name
        assert p.is_file(), f"Missing required file: {name}"
        raw = p.read_text(encoding="utf-8")
        assert raw.strip(), f"Empty file: {name}"
        bad_ctrl = [ord(ch) for ch in raw if ord(ch) < 32 and ch not in ("\n", "\r", "\t")]
        assert not bad_ctrl, f"ASCII control chars found in {name}: {bad_ctrl}"

    # 2. Conditional SHA-256 verification if raw archival PDF is present under _ia/
    pdf_path = here / "_ia" / "SEDENA_AH_XI_481_4_10831.pdf"
    if pdf_path.is_file():
        h = hashlib.sha256()
        with pdf_path.open("rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        digest = h.hexdigest()
        assert digest == EXPECTED_PDF_SHA256, f"PDF SHA-256 mismatch: {digest}"

    # 3. Exact raw-ink tokenization parity
    rejoined = ["".join(seg) for seg in rp.SEGMENTS_TOKENS_RAW]
    assert rejoined == rp.SEGMENTS_RAW, f"Raw tokenization mismatch: {rejoined} != {rp.SEGMENTS_RAW}"

    # 4. Key table hygiene: 0 duplicates, 0 unused entries, exact count parity
    key, declared_counts = rp.load_key(here / "cat12191_key.tsv")
    decoded = rp.decode_segments(rp.SEGMENTS_TOKENS_RAW, key)
    stats = rp.compute_stats(rp.SEGMENTS_TOKENS_RAW, key)

    assert decoded == EXPECTED_DECODED, f"Decoded mismatch: {decoded} != {EXPECTED_DECODED}"
    assert stats["decoded_tokens"] == stats["total_tokens"] == 37
    assert stats["unresolved_tokens"] == 0
    assert stats["decoded_fraction"] == 1.0
    assert stats["active_key_entries"] == 17
    assert stats["key_entries_ge_2"] == 10
    assert stats["key_singletons"] == 7

    for k, decl_c in declared_counts.items():
        actual_c = stats["token_counts"].get(k, 0)
        assert actual_c >= 1, f"Zero-occurrence key entry in TSV: {k}"
        assert actual_c == decl_c, f"Count mismatch for {k}: TSV={decl_c} vs actual={actual_c}"
    assert set(key.keys()) == set(stats["token_counts"].keys()), "Key set does not match token set"

    # 5. Verified JSON parity
    data = json.loads((here / "cat12191_verified.json").read_text(encoding="utf-8"))
    assert data["catalogue_id"] == 12191
    assert data["verdict"] == "FULL_BREAK"
    assert data["source_pdf"]["sha256"] == EXPECTED_PDF_SHA256
    assert data["raw_passages"] == rp.SEGMENTS_RAW
    assert data["decoded_passages"] == decoded
    assert data["statistics"] == stats, f"Stats mismatch:\n{stats}\n!=\n{data['statistics']}"

    # 6. Public markdown parity checks
    for md_name in ("REPORT_cat12191.md", "ISSUE_DRAFT_cat12191.md"):
        txt = (here / md_name).read_text(encoding="utf-8")
        assert EXPECTED_PDF_SHA256 in txt, f"Missing PDF SHA-256 in {md_name}"
        for phrase in ("matarlos a todos inclusive", "Nava", "plan", "Romano"):
            assert phrase in txt, f"Missing '{phrase}' in {md_name}"

    print(
        f"VERIFY OK: Cat #12191 FULL_BREAK verified "
        f"({stats['decoded_tokens']}/{stats['total_tokens']} tokens = 100.0%, "
        f"{stats['active_key_entries']} active key entries: "
        f"{stats['key_entries_ge_2']} >=2x + {stats['key_singletons']} singletons, 0 contradictions)."
    )


if __name__ == "__main__":
    main()
