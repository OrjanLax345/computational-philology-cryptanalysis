#!/usr/bin/env python3
"""Standalone verifier for Cat #11282 packet (works both in sortie dir and isolated mirror).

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
    "REPORT_cat11282.md",
    "cat11282_groups.tsv",
    "cat11282_chatter.tsv",
    "cat11282_verified.json",
    "replay_cat11282.py",
    "verify_cat11282.py",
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
        whitelist = list(m.get("mirror_whitelist") or m.get("whitelist_files") or STATIC_WHITELIST)
    else:
        whitelist = STATIC_WHITELIST

    for name in whitelist:
        p = HERE / name
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty whitelist file: {name}")

    verified = json.loads((HERE / "cat11282_verified.json").read_text(encoding="utf-8"))
    if verified.get("catalogue_id") != 11282:
        errors.append("catalogue_id != 11282")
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

    # Verify _ia/ source digests when local cache exists
    ia_checked = 0
    ia_dir = HERE / "_ia"
    if ia_dir.is_dir():
        candidates = {
            "I_301_8_665_1.pdf": ia_dir / "I_301_8_665_1.pdf",
            "source_editions.json": ia_dir / "source_editions.json",
            "ice_keys.json": ia_dir / "ice_keys.json",
            "p097.png": ia_dir / "renders" / "p097.png",
            "p098.png": ia_dir / "renders" / "p098.png",
        }
        for src in verified.get("sources", []):
            p = candidates.get(src["file"])
            if p and p.is_file():
                digest = sha256_file(p)
                if digest != src["sha256"]:
                    errors.append(f"SHA mismatch for {src['file']}: {digest} != {src['sha256']}")
                ia_checked += 1

    # Run replay_cat11282.py
    proc = subprocess.run([sys.executable, "-B", str(HERE / "replay_cat11282.py")], capture_output=True, text=True)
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
