#!/usr/bin/env python3
"""Standalone verifier for catalogue #11836 (Heinsius Rumpf ciphers) TRAFFIC_CARD_ONLY packet.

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
    "CAT11836_REPORT.md",
    "verified_cat11836.json",
    "cat11836_codes.tsv",
    "cat11836_blocks.tsv",
    "replay_cat11836.py",
    "verify_cat11836.py",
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


def calc_ic(seq: list[int]) -> float:
    c = Counter(seq)
    n = len(seq)
    return round(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)), 4)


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

    vj_path = HERE / "verified_cat11836.json"
    rpt_path = HERE / "CAT11836_REPORT.md"
    c_path = HERE / "cat11836_codes.tsv"
    b_path = HERE / "cat11836_blocks.tsv"
    replay_path = HERE / "replay_cat11836.py"

    vj = json.loads(vj_path.read_text(encoding="utf-8"))
    if vj.get("catalogue_id") != 11836 or vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append("bad catalogue_id or verdict")

    with b_path.open("r", encoding="utf-8") as f:
        brows = list(csv.DictReader(f, delimiter="\t"))
    with c_path.open("r", encoding="utf-8") as f:
        crows = list(csv.DictReader(f, delimiter="\t"))

    seq142: list[int] = []
    seq219: list[int] = []
    for r in brows:
        toks = [int(x) for x in r["tokens"].split()]
        if len(toks) != int(r["token_count"]):
            errors.append(f"block count mismatch for {r['block_id']}")
        if r["block_id"].startswith("L142_"):
            seq142.extend(toks)
        elif r["block_id"].startswith("L219_"):
            seq219.extend(toks)

    c_all = Counter(seq142 + seq219)
    seen: set[int] = set()
    for r in crows:
        code = int(r["code"])
        if code in seen:
            errors.append(f"duplicate code: {code}")
        seen.add(code)
        tot = int(r["count_total"])
        if tot <= 0 or c_all[code] != tot:
            errors.append(f"code count mismatch for {code}: tsv={tot} vs blocks={c_all[code]}")

    st = vj["stats"]
    if len(seq142) != st["tokens_142"] or len(seq219) != st["tokens_219"] or len(crows) != st["total_unique_codes"]:
        errors.append("corpus count mismatch")
    if calc_ic(seq142) != st["ic_142"] or calc_ic(seq219) != st["ic_219"] or calc_ic(seq142 + seq219) != st["ic_combined"]:
        errors.append("IC mismatch")

    rpt = rpt_path.read_text(encoding="utf-8")
    for sn in ("TRAFFIC_CARD_ONLY", f"IC = {st['ic_142']}", f"IC = {st['ic_219']}", f"IC = {st['ic_combined']}", "no. 743"):
        if sn not in rpt:
            errors.append(f"report missing snippet: {sn}")
    for sf in vj["source_files"]:
        if sf["sha256"] not in rpt:
            errors.append(f"report missing SHA-256 for {sf['file']}")

    before = {p.name: sha256_file(p) for p in (vj_path, c_path, b_path)}
    proc = subprocess.run([sys.executable, "-B", str(replay_path)], capture_output=True, text=True, timeout=30)
    if proc.returncode != 0:
        errors.append(f"replay exited {proc.returncode}: {proc.stderr.strip()}")
    after = {p.name: sha256_file(p) for p in (vj_path, c_path, b_path)}
    if before != after:
        errors.append("replay modified files without --write")

    if errors:
        print("VERIFY_FAIL:")
        for e in errors:
            print("  -", e)
        return 1
    print(f"VERIFY_OK: cat11836 ({len(wl)} files, 208+27={len(seq142)+len(seq219)} tokens, {len(crows)} unique codes, IC_142={st['ic_142']}, replay read-only PASS)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
