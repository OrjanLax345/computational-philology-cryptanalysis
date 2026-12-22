#!/usr/bin/env python3
"""Deterministic standalone replay for catalogue 11566 (WVO nr. 57).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_verified() -> dict:
    return json.loads((HERE / "cat11566_verified.json").read_text(encoding="utf-8"))


def decode_tokens(tokens: list[str], alpha_map: dict[str, str], logo_map: dict[str, str]) -> str:
    out: list[str] = []
    i = 0
    while i < len(tokens):
        t = tokens[i]
        if i + 1 < len(tokens) and t == "Z" and tokens[i + 1] in ("z", "2"):
            out.append("[ZU]")
            i += 2
        elif t == ".":
            out.append(".")
            i += 1
        elif t in alpha_map:
            out.append(alpha_map[t])
            i += 1
        elif t in logo_map:
            out.append(logo_map[t])
            i += 1
        else:
            raise ValueError(f"Unknown token: {t!r}")
    return "".join(out)


def main() -> int:
    data = load_verified()
    alpha_map: dict[str, str] = {}
    logo_map: dict[str, str] = {}
    for row in data["key_table"]:
        if row["class"] in ("core", "allograph", "variant"):
            alpha_map[row["glyph"]] = row["value"]
        elif row["class"].startswith("logogram"):
            logo_map[row["glyph"]] = row["value"]

    all_cipher: list[str] = []
    total_incl_dots = 0
    print(f"Catalogue {data['catalogue_id']} (WVO nr. {data['wvo_nr']}) — {data['verdict']}")
    for rec in data["lines"]:
        toks = rec["raw_tokens"].split()
        ctoks = [t for t in toks if t != "."]
        total_incl_dots += len(toks)
        all_cipher.extend(ctoks)
        got = decode_tokens(toks, alpha_map, logo_map)
        assert got == rec["strict_decode"], f"Decode mismatch on {rec['line']}: {got!r} != {rec['strict_decode']!r}"
        assert len(ctoks) == rec["tokens_cipher"], f"Cipher token count mismatch on {rec['line']}"
        assert len(toks) == rec["tokens_total"], f"Total token count mismatch on {rec['line']}"
        print(f"  {rec['line']}: {got}")

    cnt = Counter(all_cipher)
    n = len(all_cipher)
    ic_raw = sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1))
    merged = ["z" if t == "2" else t for t in all_cipher]
    cm = Counter(merged)
    ic_2z = sum(v * (v - 1) for v in cm.values()) / (n * (n - 1))
    c45 = sum(1 for i in range(n - 1) if all_cipher[i] == "4" and all_cipher[i + 1] == "5")

    m = data["metrics"]
    assert total_incl_dots == m["total_tokens_incl_dots"]
    assert n == m["cipher_tokens_excl_dots"]
    assert len(cnt) == m["distinct_cipher_glyphs"]
    assert round(ic_raw, 4) == m["index_of_coincidence_raw"]
    assert round(ic_2z, 4) == m["index_of_coincidence_merged_2z"]
    assert c45 == m["ch_bigrams"] == m["c_tokens"]
    assert cnt["Z"] == m["digraph_zu_occurrences"]

    print(
        f"Stats OK: {n} cipher tokens ({total_incl_dots} incl. {m['separator_dots']} dots), "
        f"{len(cnt)} distinct glyphs, IC_raw={ic_raw:.4f}, IC_2z={ic_2z:.4f}, CH={c45}/{m['c_tokens']}, ZU={cnt['Z']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
