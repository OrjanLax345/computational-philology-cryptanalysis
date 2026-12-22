#!/usr/bin/env python3
"""Standalone MIT verifier for catalogue 11452 (TRAFFIC_CARD_ONLY).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import replay_11452 as R  # noqa: E402

STATIC_WHITELIST = ('LICENSE', 'REPORT_11452_TRAFFIC_CARD.md', 'frequencies_11452.tsv', 'replay_11452.py', 'tokens_11452.tsv', 'transcription_11452.txt', 'verified_11452.json', 'verify_11452.py')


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

    vj = json.loads((BASE / "verified_11452.json").read_text(encoding="utf-8"))
    s = R.compute_stats()
    assert vj["catalogue_id"] == 11452
    assert vj["verdict"] == "TRAFFIC_CARD_ONLY"
    assert vj["method"] == "not solved"
    assert vj["metrics"] == s
    for sc in vj["source_scans"]:
        local = BASE / "_ia" / sc["file"]
        if local.is_file():
            assert sha256_file(local) == sc["sha256"]
            assert local.stat().st_size == sc["bytes"]

    print(
        f"VERIFY_11452: PASS ({s['segments']} segments, {s['total_tokens']} tokens, "
        f"{s['unique_tokens']} unique, IC={s['ic_full']:.4f}, {len(wl)} whitelisted files)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
