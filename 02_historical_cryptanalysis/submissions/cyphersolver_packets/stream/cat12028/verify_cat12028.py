#!/usr/bin/env python3
"""Standalone verifier for Cat #12028 (works both in local workspace and archive mirror).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "replay_cat12028.py",
    "verify_cat12028.py",
    "cat12028_involution_key.tsv",
    "cat12028_qe_words.tsv",
    "cat12028_codebook_cribs.tsv",
    "verified_cat12028.json",
    "REPORT_cat12028.md",
    "STAGED_ISSUE_CAT12028.md",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_tsv(path: Path) -> list[dict[str, str]]:
    lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main() -> int:
    # 1. Manifest fallback
    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        wl = json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST)
    else:
        wl = STATIC_WHITELIST
    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            print(f"FAIL: missing or empty file {rel}")
            return 1

    # 2. Verify JSON & TSV parity + self-reciprocal involution round-trip
    vj = json.loads((HERE / "verified_cat12028.json").read_text(encoding="utf-8"))
    k_rows = load_tsv(HERE / "cat12028_involution_key.tsv")
    w_rows = load_tsv(HERE / "cat12028_qe_words.tsv")
    c_rows = load_tsv(HERE / "cat12028_codebook_cribs.tsv")

    if len(k_rows) != 12:
        print(f"FAIL: expected 12 involution pairs, got {len(k_rows)}")
        return 1
    inv: dict[str, str] = {}
    bidir_cnt = 0
    for r in k_rows:
        a, b = r["pair"].split("<->")
        if a in inv or b in inv or a == b:
            print(f"FAIL: non-disjoint involution pair {r['pair']}")
            return 1
        inv[a] = b
        inv[b] = a
        if r["bidirectional_ink"] == "true":
            bidir_cnt += 1
        elif r["pair"] != "j<->v":
            print(f"FAIL: unexpected unidirectional pair {r['pair']}")
            return 1
    if bidir_cnt != 11:
        print(f"FAIL: expected 11 bidirectional ink pairs, got {bidir_cnt}")
        return 1

    ink_n = 0
    ocr_n = 0
    for r in w_rows:
        raw = r["raw_token"]
        body = r["cipher_body"]
        if r["prefix_qe"] == "true":
            is_doc_ge_typo = (r["source"] == "r854_f447" and raw == "gehekf" and body == "hekf")
            assert raw == "qe" + body or is_doc_ge_typo, f"prefix mismatch: {raw}"
        else:
            assert raw == body, f"unprefixed mismatch: {raw}"
        dec = "".join(inv[c] for c in body)
        rt = "".join(inv[c] for c in dec)
        if dec != r["decoded"] or rt != body:
            print(f"FAIL: involution mismatch on {raw}: dec={dec}, exp={r['decoded']}")
            return 1
        if r["evidence"] == "ink_verified":
            ink_n += 1
        elif r["evidence"] == "ocr_only":
            ocr_n += 1
        else:
            print(f"FAIL: unknown evidence class {r['evidence']}")
            return 1

    ic = vj["involution_cipher"]
    assert ink_n == ic["ink_verified_tokens"], f"ink count mismatch: {ink_n} vs {ic['ink_verified_tokens']}"
    assert ocr_n == ic["ocr_only_tokens"], f"ocr count mismatch: {ocr_n} vs {ic['ocr_only_tokens']}"

    # 3. Verify 4xx92 numbers page TSV
    cs = vj["codebook_structure"]
    num_exact = [r for r in c_rows if r["kind"] == "numbers_page_d145_492" and r["value"].isdigit()]
    for r in num_exact:
        if int(r["group"][1:3]) != int(r["value"]):
            print(f"FAIL: 4xx92 mismatch {r}")
            return 1
    assert len(num_exact) == cs["numbers_page_exact_total"], "numbers page total mismatch"

    # 4. Verify SHA-256 against local _ia/ scans when present
    ia = HERE / "_ia"
    scans_checked = 0
    if ia.is_dir():
        for s in vj["nara_scans"]:
            fp = ia / s["file"]
            if fp.is_file():
                actual = sha256_file(fp)
                if actual != s["sha256"]:
                    print(f"FAIL: SHA-256 mismatch for {s['file']}: {actual} != {s['sha256']}")
                    return 1
                scans_checked += 1

    # 5. Parity check: every scan SHA-256 appears in REPORT and STAGED_ISSUE; banner on line 1
    rep = (HERE / "REPORT_cat12028.md").read_text(encoding="utf-8").lower()
    stg_raw = (HERE / "STAGED_ISSUE_CAT12028.md").read_text(encoding="utf-8")
    assert stg_raw.startswith("> **STAGED ARCHIVE-ONLY**"), "STAGED_ISSUE banner must be on line 1"
    stg = stg_raw.lower()
    for s in vj["nara_scans"]:
        sh = s["sha256"].lower()
        assert len(sh) == 64, f"bad sha for {s['file']}"
        assert sh in rep, f"sha missing in REPORT: {s['file']}"
        assert sh in stg, f"sha missing in STAGED_ISSUE: {s['file']}"

    print(
        f"VERIFY_OK cat12028: {bidir_cnt}/12 pairs bidir ink (j->v unidir), "
        f"{ink_n} ink + {ocr_n} ocr tokens round-trip exact, "
        f"{len(num_exact)}/{cs['numbers_page_exact_total']} 4xx92 numbers-page exact, "
        f"scans_checked={scans_checked}/{len(vj['nara_scans'])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
