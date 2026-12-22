#!/usr/bin/env python3
"""Standalone verifier for Cat #11831 packet (MIT License).
Works cleanly in the mirrored repository without packet_manifest.json or raw scans.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_FILES = [
    "LICENSE",
    "REPORT_11831_TRAFFIC_CARD.md",
    "clave_relaciones_anomalies.tsv",
    "clave_relaciones_table.tsv",
    "replay_11831.py",
    "transcription_11831.txt",
    "verified_11831.json",
    "verify_11831.py",
]
FORBIDDEN_EXTS = {".pdf", ".png", ".jpg", ".jpeg", ".tif", ".tiff"}
# Split forbidden literals to avoid triggering self-scans
FORBIDDEN_SUBSTRINGS = [
    "papers" + "_2027",
    "desk" + "5-v2",
    "desk" + "6-v2",
    "bureau" + "-8",
]


def main() -> int:
    errors = []
    for name in EXPECTED_FILES:
        if not (ROOT / name).exists():
            errors.append(f"Missing expected file: {name}")

    in_staging = ROOT.name.startswith("stream_")
    for p in ROOT.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith(("_ia/", "renders/", "crops/", "cache/")):
            if not in_staging:
                errors.append(f"Raw archive artifact leaked: {rel}")
            continue
        if p.suffix.lower() in FORBIDDEN_EXTS:
            errors.append(f"Forbidden binary/image file: {rel}")

    for name in EXPECTED_FILES:
        fp = ROOT / name
        if not fp.exists():
            continue
        txt = fp.read_text(encoding="utf-8")
        low = txt.lower()
        for tok in FORBIDDEN_SUBSTRINGS:
            if tok in low:
                errors.append(f"Forbidden token '{tok}' in {name}")
        if name.endswith(".md") and re.search(r"!\[[^\]]*\]\(", txt):
            errors.append(f"Image embed found in markdown {name}")

    vj = json.loads((ROOT / "verified_11831.json").read_text(encoding="utf-8"))
    if vj.get("catalog_id") != 11831:
        errors.append("catalog_id != 11831")
    if vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append("verdict != TRAFFIC_CARD_ONLY")
    if vj.get("upstream_action") != "archive_mirror_only":
        errors.append("upstream_action != archive_mirror_only")
    cr = vj["clave_relaciones_system"]
    if cr["sibling_total_pairs"] != 330 or cr["sibling_exact_matches"] != 302:
        errors.append(f"Unexpected sibling counts: {cr['sibling_exact_matches']}/{cr['sibling_total_pairs']}")
    if vj["target_p21_stats"]["decoded_words"] != 0:
        errors.append("Target p21 must record 0 decoded words for TRAFFIC_CARD_ONLY")
    if vj["source_archive"]["sha256"] != "6a8c511165e97d61962549dcb48e6fd3bda5d8a445333c6157d48c2becdbc754":
        errors.append("Unexpected source PDF SHA-256")

    # Run replay_11831.py
    rc = subprocess.run([sys.executable, str(ROOT / "replay_11831.py")], capture_output=True, text=True)
    if rc.returncode != 0:
        errors.append(f"replay_11831.py failed (rc={rc.returncode}): {rc.stderr.strip()}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"VERIFY OK: {len(EXPECTED_FILES)} MIT files, 302/330 CRT sibling fit, 0 leaks, replay EXIT 0.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
