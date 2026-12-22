#!/usr/bin/env python3
"""Deterministic, read-only replay of catalogue #11425 strict decode & counts.

MIT License: Copyright (c) 2026 Contributors.
Free to use, modify, and distribute with attribution.
Read-only by default; pass --write to regenerate codebook_brackets_11425.tsv.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Replay strict decode for catalogue #11425.")
    parser.add_argument("--write", action="store_true", help="Regenerate TSV output (disabled by default).")
    args = parser.parse_args(argv)

    data = json.loads((HERE / "verified_11425.json").read_text(encoding="utf-8"))
    tokens = data["tokens"]
    counts = data["counts"]

    errors: list[str] = []
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")

    raw_rebuilt = " ".join(t["raw"] for t in tokens)
    strict_rebuilt = " ".join(
        t["strict_reading"] + ("." if t["raw"].endswith(".") else "")
        for t in tokens
    )
    clear_cnt = sum(1 for t in tokens if t["kind"] == "clear_spanish")
    dec_cnt = sum(1 for t in tokens if t["kind"] == "codeword_decoded")
    open_cnt = sum(1 for t in tokens if t["kind"] == "codeword_open")
    coded_cnt = dec_cnt + open_cnt
    read_cnt = clear_cnt + dec_cnt

    if raw_rebuilt != data["raw_body_verbatim"]:
        errors.append("raw_body_verbatim mismatch")
    if strict_rebuilt != data["strict_decoded_body"]:
        errors.append("strict_decoded_body mismatch")
    if len(tokens) != counts["total_body_tokens"]:
        errors.append("total_body_tokens mismatch")
    if clear_cnt != counts["clear_spanish_tokens"] or dec_cnt != counts["decoded_codeword_tokens"] or open_cnt != counts["open_codeword_tokens"]:
        errors.append("category count mismatch")
    if coded_cnt != counts["coded_total"] or read_cnt != counts["strict_read_body_tokens"]:
        errors.append("derived count mismatch")

    tsv_path = HERE / "codebook_brackets_11425.tsv"
    tsv_lines = [ln for ln in tsv_path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    tsv_rows = list(csv.DictReader(tsv_lines, delimiter="\t"))
    jb = data["codeword_brackets"]
    if len(tsv_rows) != len(jb):
        errors.append(f"TSV row count {len(tsv_rows)} != JSON {len(jb)}")
    else:
        for i, (tr, jr) in enumerate(zip(tsv_rows, jb)):
            if tr["codeword"] != jr["codeword"] or tr["status"] != jr["status"]:
                errors.append(f"TSV row {i} mismatch")
            if int(tr["occ_11425"]) < 1:
                errors.append(f"TSV row {i} zero occ")

    for key, b in data["binomial_checks"].items():
        p0 = b["reference_keys"] / b["vocab_size"]
        expected = round(1.0 - (1.0 - p0) ** b["trials"], 6)
        if abs(expected - b["p_ge1"]) > 1e-6:
            errors.append(f"binomial {key} mismatch: {expected} != {b['p_ge1']}")

    if args.write and not errors:
        cols = ["codeword", "strict_gloss", "status", "occ_11425", "tier1_lo_code", "tier1_lo_plain", "tier1_hi_code", "tier1_hi_plain", "witness"]
        out_lines = [
            "# MIT License. Coded tokens of catalogue #11425 (CEHM-Carso CDLIV.Copiadores.Ministro-I.3.Libro7.71). Brackets are structural alphabetical constraints ONLY, not decoded meanings.",
            "\t".join(cols),
        ]
        for r in jb:
            out_lines.append("\t".join(str(r[c]).replace("\t", " ").replace("\n", " ") for c in cols))
        tsv_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
        print(f"WROTE {tsv_path.name} ({len(jb)} rows)")

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(f"REPLAY_OK: 0 errors | {read_cnt}/{len(tokens)} body ({100.0*read_cnt/len(tokens):.1f}%) | exact={dec_cnt}/{coded_cnt} ({100.0*dec_cnt/coded_cnt:.1f}%) | {len(tsv_rows)} TSV rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
