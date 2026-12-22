#!/usr/bin/env python3
"""Standalone MIT verifier for catalogue 11444 (FULL_BREAK via contemporary doc 223).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import replay_11444 as R  # noqa: E402

STATIC_WHITELIST = ('LICENSE', 'REPORT_11444.md', 'STAGED_ISSUE_11444.md', 'alignment_11444.tsv', 'codebook_screening_11444.tsv', 'key_11444.tsv', 'replay_11444.py', 'transcription_11444.txt', 'verified_11444.json', 'verify_11444.py')


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    # Standalone mirror-repo compatibility: guard packet_manifest.json with STATIC_WHITELIST fallback
    mp = BASE / "packet_manifest.json"
    if mp.is_file():
        wl = tuple(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"])
    else:
        wl = STATIC_WHITELIST
    for rel in wl:
        assert (BASE / rel).is_file(), f"missing whitelisted file: {rel}"

    vj = json.loads((BASE / "verified_11444.json").read_text(encoding="utf-8"))
    res = R.replay()
    m = vj["metrics"]

    assert vj["catalogue_id"] == 11444
    assert vj["verdict"] == "FULL_BREAK"
    assert m["total_wire_tokens"] == res["total_wire_tokens"] == vj["header_check_count"] == 54
    assert m["code_token_occurrences"] == res["code_token_occurrences"]
    assert m["plain_token_occurrences"] == res["plain_token_occurrences"]
    assert m["active_unique_code_words"] == res["active_unique_code_words"]
    assert m["code_words_attested_2plus"] == res["code_words_attested_2plus"]
    assert m["code_words_singleton_1x"] == res["code_words_singleton_1x"]
    assert m["repeated_code_words"] == res["repeated_code_words"]
    assert m["codebooks_screened"] == res["codebooks_screened"] == 20
    assert m["wu_1901_exact_hits"] == res["wu_1901_exact_hits"] == 14
    assert m["wu_1901_ocr_variant_hits"] == res["wu_1901_ocr_variant_hits"] == 2
    assert vj["wire_body_raw"] == res["wire_body_raw"]
    assert vj["wire_body_canonical"] == res["wire_body_canonical"]

    # Check inline SHA-256 coverage in STAGED_ISSUE_11444.md
    draft = (BASE / "STAGED_ISSUE_11444.md").read_text(encoding="utf-8")
    assert "STAGED ARCHIVE-ONLY" in draft
    assert "![" not in draft
    for sc in vj["source_scans"]:
        assert sc["sha256"] in draft, f"SHA-256 missing in STAGED_ISSUE: {sc['file']}"
        local = BASE / "_ia" / sc["file"]
        if local.is_file():
            assert sha256_file(local) == sc["sha256"], f"disk SHA-256 mismatch: {sc['file']}"
            assert local.stat().st_size == sc["bytes"], f"disk bytes mismatch: {sc['file']}"

    print(
        f"VERIFY_11444: PASS (54/54 wire tokens, "
        f"{m['active_unique_code_words']} active code words = "
        f"{m['code_words_attested_2plus']} repeated + {m['code_words_singleton_1x']} singletons, "
        f"20 codebooks screened, {len(wl)} whitelisted files)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
