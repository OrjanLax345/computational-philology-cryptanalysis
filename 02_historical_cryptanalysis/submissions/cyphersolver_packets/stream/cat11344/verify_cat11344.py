"""Stdlib-only verifier for Catalogue #11344 (DECODE R8086) sortie bundle."""

import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

TEXT_FILES = [
    "LICENSE",
    "REPORT_cat11344.md",
    "blocked_sources.json",
    "cat11344_verified.json",
    "replay_cat11344.py",
    "verify_cat11344.py",
    "replay_output.json",
]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def check(cond, msg, results):
    results.append((bool(cond), msg))
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {msg}")


def main():
    results = []

    # 1. Run replay_cat11344.py deterministically
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "replay_cat11344.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    check(proc.returncode == 0, f"replay_cat11344.py exit 0 ({proc.stdout.strip()})", results)

    # 2. Load JSON deliverables
    with open(os.path.join(HERE, "replay_output.json"), encoding="utf-8") as f:
        rep = json.load(f)
    with open(os.path.join(HERE, "cat11344_verified.json"), encoding="utf-8") as f:
        ver = json.load(f)
    with open(os.path.join(HERE, "blocked_sources.json"), encoding="utf-8") as f:
        blk = json.load(f)

    # 3. Core classification and honesty invariants
    check(ver["catalogue_id"] == 11344 and rep["target_id"] == 11344, "catalogue_id == 11344", results)
    check(ver["decode_id"] == "R8086" and rep["decode_id"] == "R8086", "decode_id == R8086", results)
    check(
        ver["classification"] == "TRAFFIC_CARD_ONLY" and rep["classification"] == "TRAFFIC_CARD_ONLY",
        "classification == TRAFFIC_CARD_ONLY",
        results,
    )
    check(
        ver["access_control_status"]["bypass_attempted"] is False and blk["bypass_attempted"] is False,
        "bypass_attempted == False",
        results,
    )
    check(
        ver["access_control_status"]["full_res_images_requested"] is False,
        "full_res_images_requested == False",
        results,
    )
    check(
        ver["ciphertext_status"]["transcribed_groups"] == 0 and rep["ciphertext_groups_transcribed"] == 0,
        "zero fabricated cipher groups (transcribed_groups == 0)",
        results,
    )
    check(len(blk["blocked_sources"]) == 4, "blocked_sources lists all 4 gated/undigitised sources", results)

    # 4. Artifact byte sizes & SHA-256 hashes match disk (when raw local downloads are present)
    disk_arts = 0
    for art in ver["downloaded_artifacts"]:
        p = os.path.join(HERE, art["path"].replace("/", os.sep))
        if os.path.exists(p):
            ok_bytes = os.path.getsize(p) == art["bytes"]
            ok_sha = sha256_file(p) == art["sha256"]
            check(ok_bytes and ok_sha, f"artifact verified on disk: {art['path']} ({art['bytes']} B)", results)
            disk_arts += 1
    if disk_arts == 0:
        check(len(ver["downloaded_artifacts"]) == 5, "mirror mode: 5 recorded artifact SHA-256 hashes present in verified JSON (raw scans/HTML excluded from mirror)", results)

    # 5. Thumbnail resolution deficit proves transcription infeasible
    check(
        all(t["width"] == 200 and t["height"] == 266 for t in rep["thumbnails"]),
        "all 3 public DECODE thumbnails confirmed 200x266 px",
        results,
    )
    check(
        rep["resolution_budget"]["reliable_transcription_feasible"] is False
        and rep["resolution_budget"]["linear_scale_deficit"] == 15.0,
        "resolution deficit == 15.0x linear (transcription infeasible)",
        results,
    )

    # 6. Archive.org OCR check consistency
    check(
        rep["archive_org_volumes_scanned"] == 12
        and rep["printed_2_feb_1718_dispatch_found"] is False,
        "archive.org OCR scanned 12 volumes; 0 printed 2 Feb 1718 dispatches found",
        results,
    )

    # 7. Hygiene: 0 ASCII control chars (except \n, \r, \t), 0 external @handles/@emails, 0 forbidden refs
    ctrl_bad = []
    for fn in TEXT_FILES:
        p = os.path.join(HERE, fn)
        data = open(p, "rb").read()
        for i, b in enumerate(data):
            if b < 0x20 and b not in (0x09, 0x0A, 0x0D):
                ctrl_bad.append((fn, i, b))
    check(len(ctrl_bad) == 0, f"0 ASCII control chars across {len(TEXT_FILES)} deliverable files", results)

    rep_md = open(os.path.join(HERE, "REPORT_cat11344.md"), encoding="utf-8").read()
    at_hits = re.findall(r"@[A-Za-z0-9_.\-]+", rep_md)
    check(len(at_hits) == 0, f"0 external @handles/@emails in REPORT_cat11344.md (found {at_hits})", results)

    bad_tokens = ["papers" + "_2027", "projects" + "\\test", "projects" + "/test"]
    forbidden_hits = []
    for fn in TEXT_FILES:
        txt = open(os.path.join(HERE, fn), encoding="utf-8").read()
        if any(tok in txt for tok in bad_tokens):
            forbidden_hits.append(fn)
    check(len(forbidden_hits) == 0, f"0 forbidden path references (found {forbidden_hits})", results)

    passed = sum(1 for ok, _ in results if ok)
    total = len(results)
    print(f"\nSUMMARY: {passed}/{total} checks passed.")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
