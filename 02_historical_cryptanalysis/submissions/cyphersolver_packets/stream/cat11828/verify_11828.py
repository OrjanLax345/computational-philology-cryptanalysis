#!/usr/bin/env python3
"""Standalone MIT verifier for catalogue 11828 (FULL_BREAK).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import replay_11828 as R  # noqa: E402

STATIC_WHITELIST = ('LICENSE', 'REPORT_11828.md', 'STAGED_ISSUE_11828.md', 'alignment_11828.tsv', 'alphabet_11828.tsv', 'replay_11828.py', 'transcription_11828.txt', 'verified_11828.json', 'verify_11828.py')


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    mp = BASE / "packet_manifest.json"
    wl = tuple(json.loads(mp.read_text(encoding="utf-8"))["mirror_whitelist"]) if mp.is_file() else STATIC_WHITELIST
    for rel in wl:
        assert (BASE / rel).is_file(), f"missing whitelisted file: {rel}"

    vj = json.loads((BASE / "verified_11828.json").read_text(encoding="utf-8"))
    res = R.replay()
    m = vj["metrics"]

    assert vj["catalogue_id"] == 11828
    assert vj["verdict"] == "FULL_BREAK"
    assert vj["cipher_system"]["alphabet"] == res["alphabet"]
    assert m["p18_length"] == res["p18_length"] == 141
    assert m["p18_exact_reenc"] == res["p18_exact_reenc"] == 141
    assert m["p20_length"] == res["p20_length"] == 161
    assert m["p20_exact_letters"] == res["p20_exact_letters"] == 159
    assert m["p20_clerk_slips"] == res["p20_clerk_slips"] == 2
    assert vj["p20_ciphertext_raw"] == res["p20_ciphertext_raw"]
    assert vj["p20_plaintext_strict"] == res["p20_plaintext_strict"]

    draft = (BASE / "STAGED_ISSUE_11828.md").read_text(encoding="utf-8")
    assert "STAGED ARCHIVE-ONLY" in draft
    assert "![" not in draft
    for sc in vj["source_scans"]:
        assert sc["sha256"] in draft, f"SHA-256 missing in STAGED_ISSUE: {sc['file']}"
        local = BASE / "_ia" / sc["file"]
        if local.is_file():
            assert sha256_file(local) == sc["sha256"]
            assert local.stat().st_size == sc["bytes"]

    print(
        f"VERIFY_11828: PASS (p18 141/141=100.0%, p20 {res['p20_exact_letters']}/161="
        f"{res['p20_exact_pct']}%, {len(wl)} whitelisted files)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
