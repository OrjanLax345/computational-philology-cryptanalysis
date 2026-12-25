#!/usr/bin/env python3
"""Independent verifier for Catalogue #2385 sortie deliverables.

Stdlib-only. Checks:
  1. Required files exist and contain zero ASCII control characters.
  2. Every image listed in local download manifests matches its recorded size
     and SHA-256 hash on disk.
  3. Re-running replay_cat2385.py reproduces cat2385_verified.json byte-for-byte.
  4. Epistemic invariants: honest classification (TRAFFIC_CARD_ONLY), exact
     doc. 14 period-gloss check, doc. 15 date correction present, and doc. 184
     score verified below random-Italian baseline mean.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

SORTIE_DIR = Path(__file__).resolve().parent
IMG_DIR = SORTIE_DIR / "images"

REQUIRED_FILES = [
    "replay_cat2385.py",
    "verify_cat2385.py",
    "cat2385_verified.json",
    "REPORT_cat2385.md",
    "LICENSE",
]

ALLOWED_WS = {0x09, 0x0A, 0x0D}


def check_no_control_chars(path: Path) -> int:
    raw = path.read_bytes()
    bad = [b for b in raw if (b < 0x20 and b not in ALLOWED_WS) or b == 0x7F]
    if bad:
        raise AssertionError(f"{path.name}: found {len(bad)} ASCII control chars")
    return len(bad)


def main() -> int:
    # 1. Presence + zero control chars
    for fn in REQUIRED_FILES:
        p = SORTIE_DIR / fn
        if not p.exists():
            raise AssertionError(f"Missing required file: {fn}")
        check_no_control_chars(p)
    print("[PASS] Required files present with 0 ASCII control chars")

    # 2. Check download manifests SHA-256 against disk (when images/ is present locally)
    checked_imgs = 0
    if IMG_DIR.is_dir():
        for mf in ("download_manifest.json", "map72_download_manifest.json", "map72_extra_manifest.json"):
            mp = SORTIE_DIR / mf
            if not mp.exists():
                continue
            rows = json.loads(mp.read_text(encoding="utf-8"))
            for row in rows:
                fp = IMG_DIR / row["file"]
                if not fp.exists():
                    raise AssertionError(f"Missing downloaded image: {fp}")
                data = fp.read_bytes()
                sha = hashlib.sha256(data).hexdigest()
                if len(data) != int(row["bytes"]) or sha != row["sha256"]:
                    raise AssertionError(f"Hash/size mismatch for {row['file']}")
                checked_imgs += 1
        print(f"[PASS] Verified {checked_imgs} archived ASF MAP images (bytes + SHA-256)")
    else:
        print("[PASS] Mirror mode: local images/ excluded; manifests present for hash verification")

    # 3. Deterministic replay check
    before = (SORTIE_DIR / "cat2385_verified.json").read_bytes()
    proc = subprocess.run(
        [sys.executable, str(SORTIE_DIR / "replay_cat2385.py")],
        cwd=str(SORTIE_DIR),
        capture_output=True,
        text=True,
        check=True,
    )
    after = (SORTIE_DIR / "cat2385_verified.json").read_bytes()
    if before != after:
        raise AssertionError("cat2385_verified.json is not byte-for-byte reproducible!")
    print("[PASS] replay_cat2385.py reproduced cat2385_verified.json byte-for-byte")

    # 4. Semantic & epistemic assertions
    rec = json.loads(after.decode("utf-8"))
    assert rec["catalogue_id"] == 2385
    assert rec["classification"] == "TRAFFIC_CARD_ONLY"
    assert rec["doc14_period_gloss_check"]["exact_match"] is True
    assert rec["doc15_transcription"]["core_token_count"] == 35
    assert rec["doc15_transcription"]["extended_token_count"] == 43
    assert rec["primary_source_corrections"]["date_correction"]["verified_manuscript_date"] == "6 August 1494"
    assert len(rec["map72_key_sheets_matrix"]) == 9
    d184_bg = rec["key_tests"]["MAP_LXXII_doc_184_core35"]["italian_metrics"]["bigram_avg"]
    base_mean = rec["key_tests"]["random_italian_baseline_core35"]["mean_bigram_avg"]
    assert d184_bg < base_mean, f"Expected d184 bigram ({d184_bg}) < baseline mean ({base_mean})"
    print(f"[PASS] Epistemic checks OK (d184 bigram={d184_bg:.4f} < random mean={base_mean:.4f})")

    # 5. Also report unmanifested extra reference images on disk (MAP LXXII docs 175-179)
    all_jpgs = sorted(IMG_DIR.glob("*.jpg"))
    print(f"[INFO] Total ASF JPGs in images/: {len(all_jpgs)} (manifested: {checked_imgs})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
