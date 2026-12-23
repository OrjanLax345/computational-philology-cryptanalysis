#!/usr/bin/env python3
"""Standalone verifier for catalogue #5316 (HCPortal 920) TRAFFIC_CARD_ONLY packet.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "CAT5316_REPORT.md",
    "verified_cat5316.json",
    "cat5316_glyphs.tsv",
    "cat5316_tokens.tsv",
    "replay_cat5316.py",
    "verify_cat5316.py",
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
            errors.append(f"missing or empty file: {rel}")
    if errors:
        print("VERIFY_FAIL:", errors)
        return 1

    vj_path = HERE / "verified_cat5316.json"
    rpt_path = HERE / "CAT5316_REPORT.md"
    g_path = HERE / "cat5316_glyphs.tsv"
    t_path = HERE / "cat5316_tokens.tsv"
    replay_path = HERE / "replay_cat5316.py"

    vj = json.loads(vj_path.read_text(encoding="utf-8"))
    if vj.get("catalogue_id") != 5316 or vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append("bad catalogue_id or verdict")

    with g_path.open("r", encoding="utf-8") as f:
        grows = list(csv.DictReader(f, delimiter="\t"))
    with t_path.open("r", encoding="utf-8") as f:
        trows = list(csv.DictReader(f, delimiter="\t"))

    counts = Counter(r["glyph_id"] for r in trows)
    seen_g: set[str] = set()
    for r in grows:
        gid = r["glyph_id"]
        if gid in seen_g:
            errors.append(f"duplicate glyph_id: {gid}")
        seen_g.add(gid)
        occ = int(r["occurrences"])
        if occ <= 0 or counts[gid] != occ:
            errors.append(f"occurrence mismatch for {gid}: tsv={occ} vs tokens={counts[gid]}")

    st = vj["stats"]
    if len(trows) != st["strict_glyph_tokens"] or len(grows) != st["strict_unique_glyphs"]:
        errors.append("token/glyph total mismatch")
    n = len(trows)
    ic = round(sum(v * (v - 1) for v in counts.values()) / (n * (n - 1)), 4)
    if ic != st["ic_strict_28"]:
        errors.append(f"IC mismatch: {ic} != {st['ic_strict_28']}")

    rpt = rpt_path.read_text(encoding="utf-8")
    for sn in ("TRAFFIC_CARD_ONLY", f"`{st['ic_strict_28']}`", f"`{st['ic_merged_phi_e_28']}`", f"`{st['ic_nodot_merged_27']}`"):
        if sn not in rpt:
            errors.append(f"report missing snippet: {sn}")
    for sf in vj["source_files"]:
        if sf["sha256"] not in rpt:
            errors.append(f"report missing SHA-256 for {sf['file']}")

    before = {p.name: sha256_file(p) for p in (vj_path, g_path, t_path)}
    proc = subprocess.run([sys.executable, "-B", str(replay_path)], capture_output=True, text=True, timeout=30)
    if proc.returncode != 0:
        errors.append(f"replay exited {proc.returncode}: {proc.stderr.strip()}")
    after = {p.name: sha256_file(p) for p in (vj_path, g_path, t_path)}
    if before != after:
        errors.append("replay modified files without --write")

    if errors:
        print("VERIFY_FAIL:")
        for e in errors:
            print("  -", e)
        return 1
    print(f"VERIFY_OK: cat5316 ({len(wl)} files, {len(trows)} tokens, {len(grows)} unique glyphs, IC_strict={ic}, replay read-only PASS)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
