#!/usr/bin/env python3
"""Deterministic standalone replay for catalogue 11859 (Kassel 4° Ms. chem. 60[8,1 & [8,2).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def strict_decode(text: str, key_map: dict[str, str]) -> str:
    words: list[str] = []
    for w in text.split():
        out: list[str] = []
        i = 0
        while i < len(w):
            if w[i:i + 2] == "εo":
                out.append("CH")
                i += 2
            elif w[i:i + 2] == "oo":
                out.append("W")
                i += 2
            else:
                ch = w[i]
                if ch not in key_map:
                    raise ValueError(f"Unmapped glyph {ch!r} in {w!r}")
                out.append(key_map[ch])
                i += 1
        words.append("".join(out))
    return " ".join(words)


def main() -> int:
    data = json.loads((HERE / "cat11859_verified.json").read_text(encoding="utf-8"))
    key_map = {r["glyph"]: r["value"] for r in data["key_table"]}

    all_chars: list[str] = []
    total_words = 0
    print(f"Catalogue {data['catalogue_id']} — {data['verdict']}")
    for rec in data["flagship_115r_lines"]:
        got = strict_decode(rec["raw_cipher"], key_map)
        assert got == rec["strict_decode"], f"115r mismatch on {rec['line']}: {got!r} != {rec['strict_decode']!r}"
        ns = rec["raw_cipher"].replace(" ", "")
        assert len(ns) == rec["tokens"]
        assert len(rec["raw_cipher"].split()) == rec["words"]
        all_chars.extend(ns)
        total_words += rec["words"]
        print(f"  {rec['line']}: {got}")

    anchor_toks = 0
    for rec in data["multi_folio_anchors"]:
        got = strict_decode(rec["raw_cipher"], key_map)
        assert got == rec["strict_decode"], f"Anchor mismatch on {rec['folio']} {rec['lines']}: {got!r} != {rec['strict_decode']!r}"
        t = len(rec["raw_cipher"].replace(" ", ""))
        assert t == rec["tokens"]
        anchor_toks += t

    cnt = Counter(all_chars)
    n = len(all_chars)
    ic = sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1))
    m = data["metrics"]
    assert n == m["flagship_115r_tokens"]
    assert total_words == m["flagship_115r_words"]
    assert len(cnt) == m["flagship_115r_distinct_glyphs"]
    assert round(ic, 4) == m["flagship_115r_ic"]
    assert anchor_toks == m["multi_folio_anchor_tokens"]
    assert len(data["multi_folio_anchors"]) == m["multi_folio_anchor_runs"]

    print(
        f"Stats OK: 115r={n} tokens ({total_words} words, {len(cnt)} glyphs, IC={ic:.4f}, "
        f"{m['flagship_115r_decoded_tokens']}/{n}={m['flagship_115r_decoded_pct']:.1f}% mapped); "
        f"anchors={len(data['multi_folio_anchors'])} runs ({anchor_toks} tokens) across 7 additional folios."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
