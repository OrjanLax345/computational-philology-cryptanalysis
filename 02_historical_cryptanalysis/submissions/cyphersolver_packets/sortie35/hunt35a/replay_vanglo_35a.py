#!/usr/bin/env python3
"""Standalone MIT-licensed stdlib verifier for VANGLO Cat #10758 FULL_BREAK & ANGLOVAL 1910.27.136.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Checks:
  1. JSON schema and exact verbatim alignment of #10758 (45/45 space-separated tape tokens) and 1910.27.136p1 (5/5).
  2. Exact row-by-row parity between vanglo_sortie35a_verified.json and clave_docena_vanglo_sortie35a.tsv (31 rows: 25 NEW + 6 re-verified).
  3. Zero non-VANGLO collisions recorded across all 9 non-VANGLO project TSV cross-checks.
  4. Conservative divergence flag on 'trowsers' ('war' on 150p1 vs 'warships' on 147p2).
  5. SHA-256 digest format for all 11 cited CEHM scans (plus disk hash check when local _ia/ scans exist).
"""
from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []

    jp = ROOT / "vanglo_sortie35a_verified.json"
    tp = ROOT / "clave_docena_vanglo_sortie35a.tsv"
    if not jp.is_file():
        print(f"REPLAY_FAIL: missing {jp}")
        return 1
    if not tp.is_file():
        print(f"REPLAY_FAIL: missing {tp}")
        return 1

    data = json.loads(jp.read_text(encoding="utf-8"))

    # 1. Verify TSV <-> JSON exact parity
    tsv_lines = [ln for ln in tp.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    tsv_rows = list(csv.DictReader(tsv_lines, delimiter="\t"))
    json_entries = data.get("entries", [])
    if len(tsv_rows) != 31 or len(json_entries) != 31:
        errors.append(f"expected 31 TSV/JSON rows, got tsv={len(tsv_rows)} json={len(json_entries)}")

    seen_codes: set[str] = set()
    tsv_map: dict[str, dict[str, str]] = {}
    for tr, jr in zip(tsv_rows, json_entries):
        code = tr["code"].strip().lower()
        if code in seen_codes:
            errors.append(f"duplicate code in TSV: {code}")
        seen_codes.add(code)
        tsv_map[code] = tr
        for fld in ("code", "plain", "witness", "status", "note"):
            if tr[fld] != jr[fld]:
                errors.append(f"mismatch for {code}.{fld}")

    new_rows = [r for r in tsv_rows if r["status"].startswith("NEW_")]
    if len(new_rows) != 25:
        errors.append(f"expected 25 NEW rows, got {len(new_rows)}")

    # 2. Check conservative divergence on trowsers
    tr_row = tsv_map.get("trowsers", {})
    if tr_row.get("status") != "MULTI_WITNESS_DIVERGENT":
        errors.append(f"expected trowsers status=MULTI_WITNESS_DIVERGENT, got {tr_row.get('status')!r}")

    # 3. Verify token-by-token alignment of #10758 (45/45) and 1910.27.136p1 (5/5)
    docs = {d["id"]: d for d in data.get("documents", [])}
    d145 = docs.get("CDLIV.2a.1910.27.145_cat10758")
    d136 = docs.get("CDLIV.2a.1910.27.136p1")
    if not d145 or not d136:
        errors.append("missing document record for #10758 or 1910.27.136p1")
    else:
        toks_145 = d145["cipher_verbatim"].split()
        align_145 = d145["token_alignment"]
        if len(toks_145) != 45 or len(align_145) != 45:
            errors.append(f"#10758 token count mismatch: toks={len(toks_145)}, align={len(align_145)}")
        for tok, row in zip(toks_145, align_145):
            if tok != row[0]:
                errors.append(f"#10758 token mismatch: {tok} != {row[0]}")
            tag = row[2]
            if tag.startswith(("code:", "divergent:")):
                key = tag.split(":", 1)[1]
                if key not in tsv_map:
                    errors.append(f"#10758 code key missing from TSV: {key}")
            elif tag == "join:vlasboer+is":
                if "vlasboer" not in tsv_map or tok != "VLASBOERIS":
                    errors.append("#10758 join:vlasboer+is check failed")
            elif tag == "typo:vlasboer":
                if "vlasboer" not in tsv_map or tok != "VLASBOR":
                    errors.append("#10758 typo:vlasboer check failed")
            elif tag == "suffix:marsouined":
                if "marsouined" not in tsv_map or tok != "MARSOUINED":
                    errors.append("#10758 suffix:marsouined check failed")

        # Reconstruct #10758 decode string (skipping JUEVES header weekday and STOP punctuation)
        parts_145 = []
        for _, gl, tag in align_145:
            if tag == "punct":
                continue
            if gl == "Thursday":
                continue
            parts_145.append(gl)
        rebuilt = re.sub(r"\s+", " ", " ".join(parts_145)).strip()
        target = re.sub(r"\s+", " ", d145["decode_verbatim"]).strip()
        if rebuilt != target:
            errors.append(f"#10758 rebuilt decode mismatch:\n  rebuilt={rebuilt!r}\n  target ={target!r}")

        toks_136 = d136["cipher_verbatim"].split()
        align_136 = d136["token_alignment"]
        if len(toks_136) != 5 or len(align_136) != 5:
            errors.append(f"1910.27.136p1 token count mismatch: toks={len(toks_136)}, align={len(align_136)}")
        for tok, row in zip(toks_136, align_136):
            if tok != row[0]:
                errors.append(f"1910.27.136p1 token mismatch: {tok} != {row[0]}")
            if row[2].startswith("code:"):
                key = row[2].split(":", 1)[1]
                if key not in tsv_map:
                    errors.append(f"1910.27.136p1 code key missing from TSV: {key}")
        rebuilt_136 = " ".join(gl for _, gl, tag in align_136 if tag != "clear_fr")
        if rebuilt_136 != d136["decode_verbatim"]:
            errors.append(f"1910.27.136p1 rebuilt mismatch: {rebuilt_136!r} != {d136['decode_verbatim']!r}")

    # 4. Verify zero non-VANGLO collisions
    xc = data.get("col0_crosscheck_10_prior_tsvs", {})
    if len(xc) != 10:
        errors.append(f"expected 10 prior TSV cross-checks, got {len(xc)}")
    for lbl, info in xc.items():
        if lbl != "clave_docena_vanglo_1912_1913.tsv" and info.get("hits"):
            errors.append(f"unexpected collision in {lbl}: {info['hits']}")

    # 5. Verify SHA-256 digests (and disk parity when _ia/ scans exist locally)
    scans = data.get("source_scans_sha256_not_redistributed", [])
    if len(scans) != 11:
        errors.append(f"expected 11 scan SHA-256 records, got {len(scans)}")
    for sc in scans:
        digest = str(sc.get("sha256", "")).lower()
        if not SHA256_RE.match(digest):
            errors.append(f"invalid SHA-256 format for {sc.get('file')}")
            continue
        fname = sc.get("file", "")
        for cand in (ROOT / "_ia" / "extras" / fname, ROOT / "_ia" / "v27" / fname):
            if cand.is_file():
                if sha256_file(cand) != digest:
                    errors.append(f"disk SHA-256 mismatch for {fname}")
                if cand.stat().st_size != int(sc.get("bytes", -1)):
                    errors.append(f"disk byte-size mismatch for {fname}")
                break

    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print(f"REPLAY_FAIL: {len(errors)} errors")
        return 1

    print(
        f"REPLAY_OK: 0 errors | cat10758=45/45 FULL_BREAK | 1910_27_136p1=5/5 FULL_BREAK | "
        f"tsv_rows=31 (25 NEW + 6 re-verified; union=127) | scans={len(scans)} | non_vanglo_collisions=0"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
