#!/usr/bin/env python3
"""Deterministic, read-only replay of catalogue #11423 strict decode & counts.

MIT License: Copyright (c) 2026 Contributors.
Free to use, modify, and distribute with attribution.
Read-only by default; pass --write to regenerate codebook_brackets_11423.tsv.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Replay strict decode for catalogue #11423.")
    parser.add_argument("--write", action="store_true", help="Write regenerated TSV output (disabled by default).")
    args = parser.parse_args(argv)

    data = json.loads((HERE / "verified_11423.json").read_text(encoding="utf-8"))
    tokens = data["tokens"]
    counts = data["counts"]

    # Recompute raw text, strict decoded text, and token counts strictly from token table
    raw_rebuilt = " ".join(t["raw"] for t in tokens)
    strict_rebuilt = " ".join(
        t["strict_reading"] + ("," if t["raw"].endswith(",") else "." if t["raw"].endswith(".") else "")
        for t in tokens
    )
    clear_cnt = sum(1 for t in tokens if t["kind"] == "clear_spanish")
    dec_cnt = sum(1 for t in tokens if t["kind"] == "codeword_decoded")
    open_cnt = sum(1 for t in tokens if t["kind"] == "codeword_open")
    amb_cnt = sum(1 for t in tokens if t["kind"] == "ambiguous_code_or_plain")
    coded_or_amb = dec_cnt + open_cnt + amb_cnt
    strict_read = clear_cnt + dec_cnt

    errors: list[str] = []
    if raw_rebuilt != data["raw_body_verbatim"]:
        errors.append("raw_body_verbatim mismatch")
    if strict_rebuilt != data["strict_decoded_body"]:
        errors.append("strict_decoded_body mismatch")
    if len(tokens) != counts["total_body_tokens"]:
        errors.append(f"total_body_tokens: {len(tokens)} != {counts['total_body_tokens']}")
    if clear_cnt != counts["clear_spanish_tokens"]:
        errors.append("clear_spanish_tokens mismatch")
    if dec_cnt != counts["decoded_codeword_tokens"]:
        errors.append("decoded_codeword_tokens mismatch")
    if open_cnt != counts["open_codeword_tokens"]:
        errors.append("open_codeword_tokens mismatch")
    if amb_cnt != counts["ambiguous_code_or_plain_tokens"]:
        errors.append("ambiguous_code_or_plain_tokens mismatch")
    if strict_read != counts["strict_read_body_tokens"]:
        errors.append("strict_read_body_tokens mismatch")

    # Verify TSV matches verified_11423.json codeword_brackets exactly
    tsv_path = HERE / "codebook_brackets_11423.tsv"
    tsv_lines = [ln for ln in tsv_path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    tsv_rows = list(csv.DictReader(tsv_lines, delimiter="\t"))
    jb = data["codeword_brackets"]
    if len(tsv_rows) != len(jb):
        errors.append(f"TSV row count {len(tsv_rows)} != JSON {len(jb)}")
    else:
        for idx, (tr, jr) in enumerate(zip(tsv_rows, jb)):
            if tr["codeword"] != jr["codeword"] or tr["strict_gloss"] != jr["strict_gloss"] or tr["status"] != jr["status"]:
                errors.append(f"TSV row {idx} mismatch: {tr['codeword']} vs {jr['codeword']}")
            if int(tr["occ_11423"]) < 1:
                errors.append(f"TSV row {idx} has zero occurrences")

    # Verify binomial checks mathematically
    for key, b in data["binomial_checks"].items():
        p0 = b["reference_keys"] / b["vocab_size"]
        expected = round(1.0 - (1.0 - p0) ** b["trials"], 6)
        if abs(expected - b["p_ge1"]) > 1e-6:
            errors.append(f"binomial {key}: {expected} != {b['p_ge1']}")

    if args.write and not errors:
        cols = ["codeword", "strict_gloss", "status", "occ_11423", "tier1_lo_code", "tier1_lo_plain", "tier1_hi_code", "tier1_hi_plain", "cross_witness", "editorial_note"]
        out_lines = [
            "# MIT License. Coded/ambiguous tokens of catalogue #11423 (CEHM-Carso CDLIV.Copiadores.Ministro-I.3.Libro7.33). Brackets are structural alphabetical constraints ONLY, not decoded meanings.",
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

    print(f"REPLAY_OK: 0 errors | {strict_read}/{len(tokens)} body tokens ({100.0*strict_read/len(tokens):.1f}%) | {dec_cnt}/{coded_or_amb} code/amb ({100.0*dec_cnt/coded_or_amb:.1f}%) | {len(tsv_rows)} TSV rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
