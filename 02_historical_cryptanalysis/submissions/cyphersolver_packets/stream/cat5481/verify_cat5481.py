#!/usr/bin/env python3
"""Standalone verifier for Cat #5481 (HCPortal 371) packet.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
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
    "REPORT_cat5481.md",
    "cat5481_groups.tsv",
    "cat5481_verified.json",
    "replay_cat5481.py",
    "verify_cat5481.py",
]

REQUIRED_CHECKS = (
    "check1_companion_folder_sweep",
    "check2_digit_perm_120",
    "check3_block_route_transposition",
    "check4_sibling_target_lookup",
    "check5_free_homophone_and_full_corpus",
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []
    manifest_p = HERE / "packet_manifest.json"
    if manifest_p.exists():
        m = json.loads(manifest_p.read_text(encoding="utf-8"))
        whitelist = list(m.get("mirror_whitelist") or STATIC_WHITELIST)
    else:
        whitelist = STATIC_WHITELIST

    for name in whitelist:
        p = HERE / name
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty whitelist file: {name}")

    verified = json.loads((HERE / "cat5481_verified.json").read_text(encoding="utf-8"))
    if verified.get("catalogue_id") != 5481:
        errors.append("catalogue_id != 5481")
    if verified.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {verified.get('verdict')}")

    chk = verified.get("escalation_checklist") or {}
    for k in REQUIRED_CHECKS:
        ent = chk.get(k)
        if not isinstance(ent, dict) or ent.get("status") not in ("RUN", "HIT", "NOT_APPLICABLE"):
            errors.append(f"invalid checklist entry: {k}")

    c5 = chk.get("check5_free_homophone_and_full_corpus") or {}
    if not isinstance(c5.get("pages_available"), int) or not isinstance(c5.get("pages_transcribed"), int):
        errors.append("check5 missing integer pages_available/pages_transcribed")

    nom = verified.get("escalation_nomination") or {}
    if not isinstance(nom.get("nominate"), bool):
        errors.append("escalation_nomination.nominate must be bool")

    ia_checked = 0
    ia_dir = HERE / "_ia"
    if ia_dir.is_dir():
        for src in verified.get("sources", []):
            p = ia_dir / src["file"]
            if p.is_file():
                digest = sha256_file(p)
                if digest != src["sha256"]:
                    errors.append(f"SHA mismatch for {src['file']}: {digest} != {src['sha256']}")
                ia_checked += 1

    proc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat5481.py")], capture_output=True, text=True)
    if proc.returncode != 0:
        errors.append(f"replay failed: {proc.stdout.strip()} {proc.stderr.strip()}")

    if errors:
        for e in errors:
            print("VERIFY_FAIL:", e)
        return 1

    print(f"VERIFY_OK: whitelist={len(whitelist)} ia_sha_checked={ia_checked} replay=OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
