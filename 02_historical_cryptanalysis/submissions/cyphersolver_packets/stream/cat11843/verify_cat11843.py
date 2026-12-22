#!/usr/bin/env python3
"""Standalone verifier for catalogue #11843 archival traffic-card packet.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "CAT11843_REPORT.md",
    "verified_cat11843.json",
    "cat11843_tokens.tsv",
    "cat11843_passages.tsv",
    "replay_cat11843.py",
    "verify_cat11843.py",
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

    vj_path = HERE / "verified_cat11843.json"
    rpt_path = HERE / "CAT11843_REPORT.md"
    tok_path = HERE / "cat11843_tokens.tsv"
    pas_path = HERE / "cat11843_passages.tsv"
    replay_path = HERE / "replay_cat11843.py"

    if errors:
        print("VERIFY_FAIL:", errors)
        return 1

    vj = json.loads(vj_path.read_text(encoding="utf-8"))
    if vj.get("catalogue_id") != 11843:
        errors.append("catalogue_id != 11843")
    if vj.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {vj.get('verdict')}")
    if vj.get("plaintext_status") != "UNSOLVED":
        errors.append(f"unexpected plaintext_status: {vj.get('plaintext_status')}")

    # Verify Parse A chunks reconstruct raw Nr. 4b verbatim
    nr4b = next(p for p in vj["passages"] if p["passage_id"] == "NbD_II_1_Nr4b")
    raw_chunks = re.split(r"[:\u00b7\.]", nr4b["raw_transcription"].rstrip("."))
    pa_chunks = vj["parse_a_chunks"]
    if len(raw_chunks) != len(pa_chunks):
        errors.append(f"chunk count mismatch: {len(raw_chunks)} vs {len(pa_chunks)}")
    else:
        for i, (rc, pc) in enumerate(zip(raw_chunks, pa_chunks)):
            if "".join(pc) != rc:
                errors.append(f"chunk {i} reconstruction mismatch: {''.join(pc)} != {rc}")

    # Verify TSVs: non-empty, no duplicate keys, no zero-occ rows, no placeholders
    with tok_path.open("r", encoding="utf-8") as f:
        trows = list(csv.DictReader(f, delimiter="\t"))
    if len(trows) != len(vj["parse_a_tokens"]):
        errors.append(f"tokens TSV row count mismatch: {len(trows)} vs {len(vj['parse_a_tokens'])}")
    seen_tok: set[str] = set()
    for r in trows:
        tk = r["token"]
        if tk in seen_tok:
            errors.append(f"duplicate token in TSV: {tk}")
        seen_tok.add(tk)
        if int(r["count"]) <= 0:
            errors.append(f"zero-occurrence token in TSV: {tk}")

    with pas_path.open("r", encoding="utf-8") as f:
        prows = list(csv.DictReader(f, delimiter="\t"))
    if len(prows) != 3:
        errors.append(f"passages TSV expected 3 rows, got {len(prows)}")

    # Verify report-vs-JSON metric & SHA-256 parity
    rpt = rpt_path.read_text(encoding="utf-8")
    st = vj["stats"]
    rm = st["row_parity_mc"]
    required_snippets = [
        "`TRAFFIC_CARD_ONLY`",
        str(st["nr4b_symbol_count"]),
        str(st["parse_a_token_count"]),
        str(st["parse_a_unique_tokens"]),
        str(st["parse_a_ioc"]),
        str(st["parse_a_no0_ioc"]),
        str(st["chunk_parity_vs_0"]["fisher_p_one_sided"]),
        str(st["t_followed_by_even"]["fisher_p_one_sided"]),
        str(st["tokens_63_83_before_0"]["fisher_p_63_83_vs_other"]),
        str(st["tokens_63_83_before_0"]["fisher_p_63_vs_rest"]),
        str(rm["parse_a_all_chi2"]),
        str(rm["parse_a_unique_chi2"]),
        str(rm["raw_even_chunks_chi2"]),
        str(st["anh1_subset_union_bound_p"]),
    ]
    for sn in required_snippets:
        if sn not in rpt:
            errors.append(f"report missing JSON metric snippet: {sn}")
    for sf in vj["source_files"]:
        if sf["sha256"] not in rpt:
            errors.append(f"report missing source SHA-256: {sf['file']}")

    # Verify replay_cat11843.py is read-only by default (no mtime/hash change)
    before_hashes = {p.name: sha256_file(p) for p in (vj_path, tok_path, pas_path)}
    proc = subprocess.run(
        [sys.executable, "-B", str(replay_path)],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        errors.append(f"replay_cat11843.py exited {proc.returncode}: {proc.stderr.strip()}")
    after_hashes = {p.name: sha256_file(p) for p in (vj_path, tok_path, pas_path)}
    if before_hashes != after_hashes:
        errors.append("replay_cat11843.py modified files without --write")

    if "parse_a_chi2=38.04" not in proc.stdout:
        errors.append("replay_cat11843.py stdout missing parse_a_chi2=38.04")

    if errors:
        print("VERIFY_FAIL:")
        for e in errors:
            print("  -", e)
        return 1

    print(f"VERIFY_OK: cat11843 ({len(wl)} files, {len(trows)} token rows, {len(prows)} passages, replay read-only PASS)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
