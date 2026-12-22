#!/usr/bin/env python3
"""Deterministic, read-only replay of catalogue #11424 stem-5 decode & counts.

MIT License: Copyright (c) 2026 Contributors.
Free to use, modify, and distribute with attribution.
Read-only by default; pass --write to regenerate codebook_brackets_11424.tsv.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Replay strict decode for catalogue #11424.")
    parser.add_argument("--write", action="store_true", help="Regenerate TSV output (disabled by default).")
    args = parser.parse_args(argv)

    data = json.loads((HERE / "verified_11424.json").read_text(encoding="utf-8"))
    tokens = data["tokens"]
    counts = data["counts"]

    strict_rebuilt = " ".join(
        t["strict_reading"] + ("." if t["raw"].endswith(".") else "")
        for t in tokens
    )
    clear_cnt = sum(1 for t in tokens if t["kind"] == "clear_spanish")
    exact_cnt = sum(1 for t in tokens if t["kind"] == "codeword_exact_decoded")
    stem_cnt = sum(1 for t in tokens if t["kind"] == "codeword_stem_decoded")
    open_cnt = sum(1 for t in tokens if t["kind"] == "codeword_open")
    coded_cnt = exact_cnt + stem_cnt + open_cnt
    read_cnt = clear_cnt + exact_cnt + stem_cnt

    errors: list[str] = []
    if data.get("verdict") != "TRAFFIC_CARD_ONLY":
        errors.append(f"unexpected verdict: {data.get('verdict')}")
    if strict_rebuilt != data["strict_decoded_body"]:
        errors.append("strict_decoded_body mismatch")
    if len(tokens) != counts["total_body_tokens"]:
        errors.append("total_body_tokens mismatch")
    if clear_cnt != counts["clear_spanish_tokens"] or exact_cnt != counts["exact_decoded_codeword_tokens"] or stem_cnt != counts["stem5_decoded_codeword_tokens"] or open_cnt != counts["open_codeword_tokens"]:
        errors.append("token category count mismatch")
    if read_cnt != counts["read_body_tokens_incl_stem"] or coded_cnt != counts["coded_total"]:
        errors.append("derived count mismatch")

    # Verify TSV
    tsv_path = HERE / "codebook_brackets_11424.tsv"
    tsv_lines = [ln for ln in tsv_path.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#")]
    tsv_rows = list(csv.DictReader(tsv_lines, delimiter="\t"))
    jb = data["codeword_brackets"]
    if len(tsv_rows) != len(jb):
        errors.append(f"TSV row count {len(tsv_rows)} != JSON {len(jb)}")
    else:
        for i, (tr, jr) in enumerate(zip(tsv_rows, jb)):
            if tr["codeword"] != jr["codeword"] or tr["status"] != jr["status"]:
                errors.append(f"TSV row {i} mismatch")
            if int(tr["occ_11424"]) < 1:
                errors.append(f"TSV row {i} zero occ")

    # Verify binomial math
    for key, b in data["binomial_checks"].items():
        p0 = b["unique_prefixes_frozen"] / b["vocab_size"]
        n = b["trials"]
        p_ge2 = 1.0 - (1.0 - p0) ** n - n * p0 * ((1.0 - p0) ** (n - 1))
        if abs(round(p_ge2, 7) - b["p_ge2"]) > 1e-7:
            errors.append(f"binomial {key} mismatch: {p_ge2:.7f} != {b['p_ge2']}")

    if args.write and not errors:
        cols = ["codeword", "strict_gloss", "status", "tier", "occ_11424", "tier1_lo_code", "tier1_lo_plain", "tier1_hi_code", "tier1_hi_plain", "witness"]
        out_lines = [
            "# MIT License. Coded tokens of catalogue #11424 (CEHM-Carso CDLIV.Copiadores.Ministro-I.3.Libro7.54). Stem-5 decodes separated cleanly from open tokens; brackets are structural alphabetical constraints ONLY.",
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

    print(f"REPLAY_OK: 0 errors | {read_cnt}/{len(tokens)} body ({100.0*read_cnt/len(tokens):.1f}%) | stem5={stem_cnt}/{coded_cnt} ({100.0*stem_cnt/coded_cnt:.1f}%) | exact={exact_cnt}/{coded_cnt} | {len(tsv_rows)} TSV rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
