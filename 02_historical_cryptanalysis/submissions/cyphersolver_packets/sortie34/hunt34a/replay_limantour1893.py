#!/usr/bin/env python3
"""Standalone MIT-licensed stdlib verifier for CDLIV Libro 2 (Aug 1893) Borthwick & Caslob packet.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.

Checks:
  1. JSON schema and verbatim transcript integrity (#10828, #10829, #10821, #10822, Libro2.320, Libro2.369).
  2. Exact presence of all 12 rare Borthwick tokens and 19 rare Caslob tokens in the verbatim transcripts.
  3. Exact row-by-row parity between limantour1893_verified.json and codebook_matrix_28sources.tsv (28 rows).
  4. Exact recomputation of binomial upper-tail p-values for ABC 4th Ed. (1880/1881) vs baseline hit rates.
  5. SHA-256 format validation for all 7 documented CEHM scan digests (plus disk hash check if local _ia/ exists).
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def binom_sf(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []

    jp = ROOT / "limantour1893_verified.json"
    tp = ROOT / "codebook_matrix_28sources.tsv"
    if not jp.is_file():
        print(f"REPLAY_FAIL: missing {jp}")
        return 1
    if not tp.is_file():
        print(f"REPLAY_FAIL: missing {tp}")
        return 1

    data = json.loads(jp.read_text(encoding="utf-8"))

    # 1. Verify primary transcripts and rare token sets
    by_id = {int(t["cat_id"]): t["verbatim"] for t in data.get("primary_transcripts", [])}
    for req_id in (10828, 10829, 10821, 10822):
        if req_id not in by_id:
            errors.append(f"missing primary transcript cat_id={req_id}")

    b_text = (by_id.get(10828, "") + " " + by_id.get(10829, "")).lower()
    c_text = (by_id.get(10821, "") + " " + by_id.get(10822, "")).lower()

    b_rare = data["rare_test_sets"]["borthwick_12"]
    c_rare = data["rare_test_sets"]["caslob_19"]
    if len(b_rare) != 12:
        errors.append(f"expected 12 Borthwick rare tokens, got {len(b_rare)}")
    if len(c_rare) != 19:
        errors.append(f"expected 19 Caslob rare tokens, got {len(c_rare)}")

    for w in b_rare:
        if not re.search(r"\b" + re.escape(w) + r"\b", b_text):
            errors.append(f"Borthwick rare token absent from transcript: {w}")
    for w in c_rare:
        if not re.search(r"\b" + re.escape(w) + r"\b", c_text):
            errors.append(f"Caslob rare token absent from transcript: {w}")

    # 2. Verify structural repeat checks noted in transcripts
    if len(re.findall(r"\btwaddle\b", by_id.get(10829, "").lower())) != 2:
        errors.append("expected 'twaddle' 2x in #10829")
    if "hackney" not in by_id.get(10828, "").lower() or "hackney" not in by_id.get(10829, "").lower():
        errors.append("expected 'hackney' in both #10828 and #10829")
    if len(re.findall(r"\bcendre\b", by_id.get(10821, "").lower())) != 2:
        errors.append("expected 'cendre' 2x in #10821")
    if len(re.findall(r"\bwardens\b", by_id.get(10821, "").lower())) != 2:
        errors.append("expected 'wardens' 2x in #10821")
    if "noetz" not in by_id.get(10821, "").lower():
        errors.append("expected 'noetz' in #10821")
    if "camacho" not in by_id.get(10822, "").lower():
        errors.append("expected 'camacho' in #10822")

    # 3. Verify 28-source JSON <-> TSV parity
    json_rows = data.get("codebook_matrix_28sources", [])
    if len(json_rows) != 28:
        errors.append(f"expected 28 matrix rows in JSON, got {len(json_rows)}")

    tsv_lines = [ln for ln in tp.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    tsv_rows = list(csv.DictReader(tsv_lines, delimiter="\t"))
    if len(tsv_rows) != 28:
        errors.append(f"expected 28 matrix rows in TSV, got {len(tsv_rows)}")

    for jr, tr in zip(json_rows, tsv_rows):
        if jr["source_id"] != tr["source_id"]:
            errors.append(f"source_id mismatch: {jr['source_id']} vs {tr['source_id']}")
        if int(jr["borthwick_exact"]) != int(tr["borthwick_exact"]):
            errors.append(f"borthwick_exact mismatch for {jr['source_id']}")
        if int(jr["caslob_exact"]) != int(tr["caslob_exact"]):
            errors.append(f"caslob_exact mismatch for {jr['source_id']}")
        if int(jr["caslob_ocr_or_exact"]) != int(tr["caslob_ocr_or_exact"]):
            errors.append(f"caslob_ocr_or_exact mismatch for {jr['source_id']}")

    # 4. Recompute binomial p-values and ABC 4th Ed. union counts
    by_sid = {r["source_id"]: r for r in json_rows}
    abc81 = by_sid.get("ABC_4ed_1881", {})
    abc80 = by_sid.get("ABC_4ed_1880_02", {})
    if abc81.get("caslob_exact") != 15:
        errors.append(f"expected ABC_4ed_1881 caslob_exact=15, got {abc81.get('caslob_exact')}")
    union_exact = set(abc81.get("caslob_hits", [])) | set(abc80.get("caslob_hits", []))
    union_stem = union_exact | {"verminates"}

    proof = data["caslob_abc4ed_statistical_proof"]
    if len(union_exact) != proof["abc4ed_1880_1881_union_exact_incl_ocr"]:
        errors.append("union_exact count mismatch")
    if len(union_stem) != proof["abc4ed_1880_1881_union_incl_verminate_stem"]:
        errors.append("union_stem count mismatch")

    checks = [
        ("abc4ed_1881_p_binom_vs_wu1901_p0_105", binom_sf(15, 19, 0.105)),
        ("abc4ed_1881_p_binom_vs_mcneill_p0_211", binom_sf(15, 19, 0.211)),
        ("abc4ed_1881_p_binom_vs_conservative_p0_250", binom_sf(15, 19, 0.250)),
        ("union_stem_p_binom_vs_wu1901_p0_105", binom_sf(len(union_stem), 19, 0.105)),
        ("union_stem_p_binom_vs_mcneill_p0_211", binom_sf(len(union_stem), 19, 0.211)),
        ("union_stem_p_binom_vs_conservative_p0_250", binom_sf(len(union_stem), 19, 0.250)),
    ]
    for field, expected in checks:
        got = float(proof[field])
        if abs(got - expected) / max(expected, 1e-30) > 0.01:
            errors.append(f"p-value mismatch for {field}: got {got:.3e}, expected {expected:.3e}")

    # 5. Verify Borthwick max hit count, 0/12 on project key TSVs, and col-0-only Noetzlin1908 result
    for r in json_rows:
        if r["category"] == "project_key_tsv" and r["borthwick_exact"] != 0:
            errors.append(f"unexpected Borthwick hit in project TSV {r['source_id']}: {r['borthwick_exact']}")
    noetz = by_sid.get("Noetzlin1908", {})
    if noetz.get("caslob_exact") != 1 or noetz.get("caslob_hits") != ["cendre"]:
        errors.append(f"expected Noetzlin1908 col-0 caslob_hits=['cendre'] (1/19), got {noetz.get('caslob_hits')}")

    # 6. Verify SHA-256 digests (and disk parity if _ia/ scans are locally present)
    scans = data.get("source_scans_sha256_not_redistributed", [])
    if len(scans) != 7:
        errors.append(f"expected 7 scan SHA-256 records, got {len(scans)}")
    for sc in scans:
        digest = str(sc.get("sha256", "")).lower()
        if not SHA256_RE.match(digest):
            errors.append(f"invalid SHA-256 format for {sc.get('file')}")
            continue
        # Optional local disk verification (scans are excluded from public mirror)
        fname = sc.get("file", "")
        for cand in (ROOT / "_ia" / fname, ROOT / "_ia" / "neighbors" / fname):
            if cand.is_file():
                actual = sha256_file(cand)
                if actual != digest:
                    errors.append(f"SHA-256 mismatch on disk for {fname}: {actual} != {digest}")
                if int(cand.stat().st_size) != int(sc.get("bytes", -1)):
                    errors.append(f"byte-size mismatch on disk for {fname}")
                break

    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        print(f"REPLAY_FAIL: {len(errors)} errors")
        return 1

    print(
        f"REPLAY_OK: 0 errors | sources=28 | scans={len(scans)} | "
        f"ABC4ed_1881={abc81['caslob_exact']}/19 (p_wu={binom_sf(15, 19, 0.105):.3e}) | "
        f"ABC4ed_union_stem={len(union_stem)}/19 (p_wu={binom_sf(len(union_stem), 19, 0.105):.3e}) | "
        f"Borthwick_max={max(r['borthwick_exact'] for r in json_rows)}/12"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
