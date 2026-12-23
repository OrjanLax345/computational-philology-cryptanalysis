#!/usr/bin/env python3
"""Standalone verifier for catalogue #11654 (HCPortal 1499 / pc_hcp_180) packet.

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
    "CAT11654_REPORT.md",
    "STAGED_ISSUE_CAT11654.md",
    "verified_cat11654.json",
    "cat11654_key.tsv",
    "cat11654_words.tsv",
    "replay_cat11654.py",
    "verify_cat11654.py",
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

    vj_path = HERE / "verified_cat11654.json"
    rpt_path = HERE / "CAT11654_REPORT.md"
    draft_path = HERE / "STAGED_ISSUE_CAT11654.md"
    key_path = HERE / "cat11654_key.tsv"
    words_path = HERE / "cat11654_words.tsv"
    replay_path = HERE / "replay_cat11654.py"

    vj = json.loads(vj_path.read_text(encoding="utf-8"))
    if vj.get("catalogue_id") != 11654:
        errors.append("catalogue_id != 11654")
    if vj.get("verdict") != "FULL_BREAK":
        errors.append(f"unexpected verdict: {vj.get('verdict')}")

    with key_path.open("r", encoding="utf-8") as f:
        krows = list(csv.DictReader(f, delimiter="\t"))
    key_map: dict[str, str] = {}
    pt_seen: set[str] = set()
    for r in krows:
        gid = r["glyph_id"]
        pt = r["plaintext"]
        if gid in key_map:
            errors.append(f"duplicate glyph_id in key TSV: {gid}")
        if pt in pt_seen:
            errors.append(f"non-bijective plaintext in key TSV: {pt}")
        key_map[gid] = pt
        pt_seen.add(pt)
        if int(r["occurrences"]) <= 0:
            errors.append(f"zero-occurrence glyph in key TSV: {gid}")

    with words_path.open("r", encoding="utf-8") as f:
        wrows = list(csv.DictReader(f, delimiter="\t"))
    if len(wrows) != vj["stats"]["word_count"]:
        errors.append(f"words TSV count mismatch: {len(wrows)} vs {vj['stats']['word_count']}")

    tot_g = 0
    exact_w = 0
    for r in wrows:
        gs = r["glyphs"].split()
        rebuilt = "".join(key_map[g] for g in gs)
        if rebuilt != r["strict_decode"]:
            errors.append(f"L{r['line']}W{r['word_index']} decode mismatch: {rebuilt} != {r['strict_decode']}")
        tot_g += len(gs)
        tok = f"{r['punct_before']}{rebuilt}{r['punct_after']}"
        if tok == r["editorial_reading"]:
            exact_w += 1

    st = vj["stats"]
    if tot_g != st["glyph_count"] or exact_w != st["strict_complete_words"]:
        errors.append(f"tally mismatch: g={tot_g}/{st['glyph_count']} w={exact_w}/{st['strict_complete_words']}")

    rpt = rpt_path.read_text(encoding="utf-8")
    drf = draft_path.read_text(encoding="utf-8")
    for label, txt in (("report", rpt), ("draft", drf)):
        for sn in (
            "FULL_BREAK",
            f"{st['strict_decoded_glyphs']}/{st['glyph_count']}",
            f"{st['strict_decoded_glyph_pct']}%",
            f"{st['strict_complete_words']}/{st['word_count']}",
            f"{st['strict_complete_word_pct']}%",
            f"{st['index_of_coincidence']}",
        ):
            if sn not in txt:
                errors.append(f"{label} missing snippet: {sn}")
        for sf in vj["source_files"]:
            if sf["sha256"] not in txt:
                errors.append(f"{label} missing SHA-256 for {sf['file']}")
    if "STAGED ARCHIVE-ONLY" not in drf.splitlines()[0]:
        errors.append("STAGED_ISSUE_CAT11654.md missing top STAGED ARCHIVE-ONLY banner")
    if "![" in drf:
        errors.append("STAGED_ISSUE_CAT11654.md contains image embed")

    before = {p.name: sha256_file(p) for p in (vj_path, key_path, words_path)}
    proc = subprocess.run([sys.executable, "-B", str(replay_path)], capture_output=True, text=True, timeout=30)
    if proc.returncode != 0:
        errors.append(f"replay_cat11654.py exited {proc.returncode}: {proc.stderr.strip()}")
    after = {p.name: sha256_file(p) for p in (vj_path, key_path, words_path)}
    if before != after:
        errors.append("replay_cat11654.py modified files without --write")

    if errors:
        print("VERIFY_FAIL:")
        for e in errors:
            print("  -", e)
        return 1
    print(f"VERIFY_OK: cat11654 ({len(wl)} files, {len(krows)} bijective glyph forms, {tot_g}/{tot_g} strict glyphs, {exact_w}/{len(wrows)} exact words, replay read-only PASS)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
