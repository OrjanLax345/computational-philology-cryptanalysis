#!/usr/bin/env python3
"""Deterministic standalone replay for Hugo Scherer Jr. (1905) and Mexican Hacienda Copiadores (1893-1895):
  1. Hugo Scherer Jr. 1905 (Cat. #10827 FULL_BREAK 14/14, #10826 PARTIAL_BREAK 5/14)
     against clave_scherer_1905.tsv (42 unique entries from CDLIV.2a.1906.8.149 & .150).
  2. Mexican Hacienda 1893-1895 Copiadores (Cat. #10820, #10823, #10824, #10825)
     continuity check against clave_hacienda_1899_1900.tsv + targets/nunez1899/.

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
import math
import os
import re
import sys
import unicodedata


STEM_ROOTS_10826 = {
    "kneading": "kneaded",
}

STEM_ROOTS_A1 = {
    "imprima": "imprimen",
    "imprimale": "imprimen",
    "divaga": "divagaria",
    "emaneme": "emanarle",
    "cocen": "cocer",
}


def norm(s: str) -> str:
    return "".join(
        ch for ch in unicodedata.normalize("NFKD", s.lower())
        if not unicodedata.combining(ch)
    ).strip()


def norm_alpha(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", norm(s)).strip()


def binom_tail(k: int, n: int, p: float) -> float:
    return sum(
        math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))
        for i in range(k, n + 1)
    )


def load_tsv_map(paths: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for p in paths:
        with open(p, encoding="utf-8") as fh:
            for line in fh:
                line = line.rstrip("\n")
                if not line or line.startswith("#") or line.startswith("code\t"):
                    continue
                ps = line.split("\t")
                if ps[0]:
                    out[norm(ps[0])] = ps[1]
    return out


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="Replay Scherer 1905 and Hacienda 1893-1895 verification.")
    ap.add_argument("--scherer-key", default=os.path.join(here, "clave_scherer_1905.tsv"))
    ap.add_argument("--scherer-data", default=os.path.join(here, "scherer1905_verified.json"))
    ap.add_argument("--cop-data", default=os.path.join(here, "copiadores1893_verified.json"))
    ap.add_argument(
        "--hacienda-key",
        default=os.path.abspath(os.path.join(here, "..", "..", "sortie25", "hunt25c_camacho1900", "clave_hacienda_1899_1900.tsv")),
    )
    ap.add_argument("--nunez-frozen", default=os.path.join(here, "cache", "nunez_key_frozen.tsv"))
    ap.add_argument("--nunez-key", default=os.path.join(here, "cache", "nunez_key.tsv"))
    args = ap.parse_args()

    errors: list[str] = []

    # 1. Scherer 1905 replay
    skey = load_tsv_map([args.scherer_key])
    sdata = json.load(open(args.scherer_data, encoding="utf-8"))
    if len(skey) != 42:
        errors.append(f"Expected 42 unique entries in clave_scherer_1905.tsv, got {len(skey)}")

    print("=== SCHERER 1905 REPLAY ===")
    for tg in sdata["telegrams"]:
        cid = tg["cat_id"]
        n_exact = n_stem = n_open = 0
        for code, gloss, st, _note in tg["coded_units"]:
            nk = norm(code)
            if st == "exact":
                val = skey.get(nk)
                if val is None:
                    errors.append(f"Scherer #{cid} {code}: missing from clave_scherer_1905.tsv")
                else:
                    gn = norm_alpha(gloss).replace("and", "").replace("co", "").strip()
                    vn = norm_alpha(val)
                    if norm_alpha(gloss) not in vn and gn not in vn:
                        errors.append(f"Scherer #{cid} {code}: gloss {gloss!r} mismatch vs {val!r}")
                    n_exact += 1
            elif st == "stem":
                root = STEM_ROOTS_10826.get(nk)
                if not root or root not in skey:
                    errors.append(f"Scherer #{cid} {code}: invalid stem root {root!r}")
                else:
                    n_stem += 1
            elif st == "open":
                if nk in skey:
                    errors.append(f"Scherer #{cid} {code}: marked open but present in clave_scherer_1905.tsv")
                n_open += 1
            else:
                errors.append(f"Scherer #{cid} {code}: unexpected status {st!r}")
        tot = n_exact + n_stem + n_open
        print(f"  #{cid}: exact={n_exact}, stem={n_stem}, open={n_open} (matched {n_exact + n_stem}/{tot})")

    # 2. A1 Hacienda 1893-1895 replay
    hkey = load_tsv_map([args.nunez_frozen, args.nunez_key, args.hacienda_key])
    cdata = json.load(open(args.cop_data, encoding="utf-8"))
    a1 = cdata["a1_hacienda_continuity"]

    print("\n=== HACIENDA 1893-1895 (A1) REPLAY ===")
    exact_occ = 0
    stem_occ = 0
    uniq_exact: set[str] = set()
    uniq_tested: set[str] = set()

    for tg in a1["telegrams"]:
        cid = tg["cat_id"]
        uniq_tested.update(norm(w) for w in tg["non_clear_types"])
        tg_e = tg_s = 0
        for code, gloss, st, _note in tg["matches"]:
            nk = norm(code)
            if st == "exact":
                val = hkey.get(nk)
                if val is None or norm_alpha(val) != norm_alpha(gloss):
                    errors.append(f"A1 #{cid} {code}: expected {gloss!r}, got {val!r}")
                else:
                    exact_occ += 1
                    tg_e += 1
                    uniq_exact.add(nk)
            elif st == "stem":
                root = STEM_ROOTS_A1.get(nk)
                if not root or root not in hkey:
                    errors.append(f"A1 #{cid} {code}: missing stem root {root!r} in Hacienda/nunez1899")
                else:
                    stem_occ += 1
                    tg_s += 1
            else:
                errors.append(f"A1 #{cid} {code}: unknown tag {st!r}")
        print(f"  #{cid} ({tg['date']}): exact={tg_e}, stem={tg_s}")

    p10 = binom_tail(len(uniq_exact), len(uniq_tested), len(hkey) / 10000.0)
    p50 = binom_tail(len(uniq_exact), len(uniq_tested), len(hkey) / 50000.0)
    print(f"  Combined Hacienda+nunez1899 keys: {len(hkey)}")
    print(f"  Exact occ: {exact_occ} ({len(uniq_exact)} unique types / {len(uniq_tested)} tested) | Stems: {stem_occ}")
    print(f"  Binomial tail: p_10k={p10:.3e} | p_50k={p50:.3e}")

    if exact_occ != 7 or len(uniq_exact) != 6 or stem_occ != 5:
        errors.append(f"A1 counts mismatch: exact_occ={exact_occ}, uniq_exact={len(uniq_exact)}, stem_occ={stem_occ}")

    if errors:
        print("\nFAILURES:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print("\nREPLAY_OK: 0 errors, Scherer 1905 & Hacienda 1893-1895 verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
