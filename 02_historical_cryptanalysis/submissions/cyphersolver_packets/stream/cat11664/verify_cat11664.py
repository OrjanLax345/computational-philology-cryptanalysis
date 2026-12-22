#!/usr/bin/env python3
"""Standalone verifier for catalogue #11664 (PT/MPR/AAJA/CX232/0077) traffic-card packet.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "CAT11664_REPORT.md",
    "verified_cat11664.json",
    "cat11664_groups.tsv",
    "cat11664_neighbors.tsv",
    "replay_cat11664.py",
    "verify_cat11664.py",
]


def load_whitelist() -> list[str]:
    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        data = json.loads(mp.read_text(encoding="utf-8"))
        wl = data.get("mirror_whitelist")
        if isinstance(wl, list) and wl:
            return [str(x) for x in wl]
    return list(STATIC_WHITELIST)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    wl = load_whitelist()
    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"missing or empty whitelisted file: {rel}")

    if errors:
        print("VERIFY_FAIL:", errors)
        return 1

    vj_path = HERE / "verified_cat11664.json"
    rpt_path = HERE / "CAT11664_REPORT.md"
    grp_path = HERE / "cat11664_groups.tsv"
    nbr_path = HERE / "cat11664_neighbors.tsv"
    replay_path = HERE / "replay_cat11664.py"

    vj = json.loads(vj_path.read_text(encoding="utf-8"))
    if vj.get("catalogue_id") != 11664:
        errors.append("catalogue_id != 11664")
    if vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {vj.get('verdict')}")
    if vj.get("plaintext_status") != "CODEBOOK_UNBROKEN":
        errors.append(f"unexpected plaintext_status: {vj.get('plaintext_status')}")

    with grp_path.open("r", encoding="utf-8") as f:
        grows = list(csv.DictReader(f, delimiter="\t"))
    seen_g: set[str] = set()
    for r in grows:
        eid = r["entry_id"]
        if eid in seen_g:
            errors.append(f"duplicate entry_id: {eid}")
        seen_g.add(eid)
    if len(grows) != len(vj["groups"]):
        errors.append(f"groups TSV mismatch: {len(grows)} vs {len(vj['groups'])}")

    with nbr_path.open("r", encoding="utf-8") as f:
        nrows = list(csv.DictReader(f, delimiter="\t"))
    if len(nrows) != vj["stats"]["cx232_neighbors_cataloged"]:
        errors.append(f"neighbors TSV mismatch: {len(nrows)} vs {vj['stats']['cx232_neighbors_cataloged']}")

    rpt = rpt_path.read_text(encoding="utf-8")
    st = vj["stats"]
    for sn in (
        "`TRAFFIC_CARD_ONLY`",
        f"{st['doc077_min_code']}–{st['doc077_max_code']}",
        f"{st['doc076_min_code']}–{st['doc076_max_code']}",
        "40362S",
        "34755S",
        "41761",
        "1050",
    ):
        if sn not in rpt:
            errors.append(f"report missing snippet: {sn}")
    for sf in vj["source_files"]:
        if sf["sha256"] not in rpt:
            errors.append(f"report missing SHA-256 for {sf['file']}")

    before_hashes = {p.name: sha256_file(p) for p in (vj_path, grp_path, nbr_path)}
    proc = subprocess.run(
        [sys.executable, "-B", str(replay_path)],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        errors.append(f"replay_cat11664.py exited {proc.returncode}: {proc.stderr.strip()}")
    after_hashes = {p.name: sha256_file(p) for p in (vj_path, grp_path, nbr_path)}
    if before_hashes != after_hashes:
        errors.append("replay_cat11664.py modified files without --write")

    if errors:
        print("VERIFY_FAIL:")
        for e in errors:
            print("  -", e)
        return 1

    print(f"VERIFY_OK: cat11664 ({len(wl)} files, {len(grows)} group rows, {len(nrows)} neighbors, replay read-only PASS)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
