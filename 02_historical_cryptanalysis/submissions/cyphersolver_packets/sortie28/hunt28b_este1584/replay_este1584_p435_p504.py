#!/usr/bin/env python3
"""Deterministic standalone replay for Cardinal Luigi d'Este (1584, BnF Cinq Cents
de Colbert 338, pp. 435 and 504; catalogue 1572) key-audit verification against
targets/este1585/ (key.tsv [K-C01] and key-p517.tsv [K-C02]).

MIT License
Copyright (c) 2026 Computational Philology Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys


def load_key(path: str, col: int = 2) -> dict[str, str]:
    out: dict[str, str] = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\r\n")
            # Important: do NOT drop '#\t...' (hash sign '# = i')!
            if not line or line.startswith("# ") or line == "#" or line.startswith("token\t"):
                continue
            ps = line.split("\t")
            if len(ps) > col:
                out[ps[0]] = ps[col]
    return out


def decode_line(line: str, key: dict[str, str]) -> str:
    parts: list[str] = []
    for tok in line.split():
        if tok == "/":
            parts.append(" ")
        elif tok == "?":
            parts.append("?")
        else:
            val = key.get(tok, f"<{tok}>")
            parts.append("" if val in ("(null)", "") else val)
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="Replay Colbert 338 p.435 & p.504 audit against este1585 keys.")
    ap.add_argument("--data", default=os.path.join(here, "este1584_p435_p504_verified.json"))
    ap.add_argument("--k-c01", default=os.path.join(here, "este1585_ref", "key.tsv"))
    ap.add_argument("--k-c02", default=os.path.join(here, "este1585_ref", "key-p517.tsv"))
    args = ap.parse_args()

    k_c01 = load_key(args.k_c01, 2)
    k_c02 = load_key(args.k_c02, 2)
    data = json.load(open(args.data, encoding="utf-8"))
    errors: list[str] = []

    if k_c01.get("#") != "i" or k_c02.get("#") != "i":
        errors.append("Key loader lost '# = i' entry!")
    if k_c01.get("Ho") != "m" or k_c02.get("Ho") != "m":
        errors.append("Key loader missing 'Ho = m' entry!")
    if k_c01.get("dl") != "l" or k_c02.get("dl") != "l":
        errors.append("Key loader missing 'dl = l' entry!")
    if k_c01.get("BIGA") != "[pour]" or k_c02.get("BIGA") != "[pour]":
        errors.append("Key loader missing 'BIGA = [pour]' entry!")

    print("=== p.504 (December 1584, day illegible on 1300px; 'Tivoly', slash-separated) ===")
    p504 = data["p504_dec_1584"]
    toks = [t for v in p504["lines_canonical"].values() for t in v.split() if t != "/"]
    q_cnt = sum(1 for t in toks if t == "?")
    transcribed = len(toks) - q_cnt
    cov1 = sum(1 for t in toks if t != "?" and t in k_c01)
    cov2 = sum(1 for t in toks if t != "?" and t in k_c02)
    print(f"  Tokens (excl. '/'): {len(toks)} ({transcribed} transcribed + {q_cnt} '?') | K-C01: {cov1}/{transcribed} | K-C02: {cov2}/{transcribed}")
    for lid, raw in p504["lines_canonical"].items():
        d1 = decode_line(raw, k_c01)
        d2 = decode_line(raw, k_c02)
        if d1 != p504["decoded_K_C01"][lid]:
            errors.append(f"p.504 {lid} K-C01 mismatch: {d1!r} != {p504['decoded_K_C01'][lid]!r}")
        if d2 != p504["decoded_K_C02"][lid]:
            errors.append(f"p.504 {lid} K-C02 mismatch: {d2!r} != {p504['decoded_K_C02'][lid]!r}")
        print(f"  {lid}: {d2}")

    # Verify Rev-2 key-audit assertions:
    # F1 retracted -> dl+zs = 'le' on L2 & L3
    if "le mareschal" not in p504["decoded_K_C02"]["L3"] or "du cardinal" not in p504["decoded_K_C02"]["L2"]:
        errors.append("F1-retracted check failed: expected 'du cardinal' (L2) and 'le mareschal' (L3)")
    if "sig" in " ".join(p504["lines_canonical"].values()):
        errors.append("F1-retracted check failed: stale 'sig' token remains on p.504")
    # F2 -> BIGA = [pour] confirmed on L7
    if "sont [pour] estre enuoies audict ma" not in p504["decoded_K_C02"]["L7"]:
        errors.append("F2 check failed: expected 'sont [pour] estre enuoies audict ma' on p.504 L7")
    if " A " in p504["lines_canonical"]["L7"]:
        errors.append("F2 check failed: stale barred 'A' token remains on p.504 L7")
    # F3 -> Ho = m in 'acomode' AND # = i in 'ie' on L4
    if "Ho" not in p504["lines_canonical"]["L4"] or "#" not in p504["lines_canonical"]["L4"]:
        errors.append("F3 check failed: expected both 'Ho' and '#' on p.504 L4")
    if "acomode mais ie" not in p504["decoded_K_C02"]["L4"]:
        errors.append("F3 check failed: expected 'acomode mais ie' on p.504 L4")
    # Date correction check
    if "4 Dec 1584 (" in p504["date"] or "D'Ossat" not in p504["date_correction_note"]:
        errors.append("Date-fix check failed: p.504 date must not inherit p.505 D'Ossat '4 Dec 1584'")

    print("\n=== p.435 (7 Sept 1584, last cipher line L16) ===")
    p435 = data["p435_7_sept_1584"]
    d16 = decode_line(p435["verified_last_cipher_line_L16"], k_c02)
    print(f"  L16 (31 signs, K-C02): {d16}")
    if d16 != "dechapeauiusquesacequesamaieste":
        errors.append(f"p.435 L16 mismatch: {d16!r}")

    if errors:
        print("\nFAILURES:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"\nREPLAY_OK: 0 errors, p.504 ({cov1}/{transcribed} K-C01, {cov2}/{transcribed} K-C02, +{q_cnt} '?') & p.435 L16 (31/31) verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
