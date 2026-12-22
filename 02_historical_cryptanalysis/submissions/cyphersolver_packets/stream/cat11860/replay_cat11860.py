#!/usr/bin/env python3
"""Deterministic standalone replay for catalogue 11860 (Kassel 4° Ms. chem. 60[9,2).

Recomputes exact f. 46r draft token counts, distinct glyph counts, raw/merged IC,
and repeated words/endings, and prints the f. 52v Hebrew-script German readings.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    data = json.loads((HERE / "cat11860_verified.json").read_text(encoding="utf-8"))
    words_raw: list[str] = []
    for sp in data["f46r_draft_spans"]:
        toks = sp["draft_tokens"].split()
        assert len(toks) == sp["word_count"], f"Word count mismatch on {sp['span_id']}"
        assert len(sp["draft_tokens"].replace(" ", "")) == sp["char_count"], f"Char count mismatch on {sp['span_id']}"
        words_raw.extend(toks)

    stream_raw = "".join(words_raw)
    cnt_raw = Counter(stream_raw)
    n = len(stream_raw)
    ic_raw = sum(v * (v - 1) for v in cnt_raw.values()) / (n * (n - 1))

    words_m = [w.replace("^", "T").replace("6", "b").replace("9", "g") for w in words_raw]
    stream_m = "".join(words_m)
    cnt_m = Counter(stream_m)
    ic_m = sum(v * (v - 1) for v in cnt_m.values()) / (n * (n - 1))

    fm = data["f46r_metrics"]
    assert len(data["f46r_draft_spans"]) == fm["spans_transcribed"]
    assert len(words_raw) == fm["draft_words"]
    assert n == fm["draft_tokens"]
    assert len(cnt_raw) == fm["distinct_glyphs_raw"]
    assert len(cnt_m) == fm["distinct_glyphs_merged"]
    assert round(ic_raw, 4) == fm["ic_raw"]
    assert round(ic_m, 4) == fm["ic_merged"]

    print(f"Catalogue {data['catalogue_id']} — {data['verdict']}")
    print("f. 52v (Ashkenazi Hebrew-script Early New High German, NOT a secret cipher):")
    for row in data["f52v_findings"]:
        print(f"  {row['id']}: {row['german_translit']}")
    print(
        f"f. 46r (UNSOLVED draft): {fm['spans_transcribed']} spans, {n} tokens, {len(words_raw)} words, "
        f"glyphs={len(cnt_raw)} raw / {len(cnt_m)} merged, IC={ic_raw:.4f} raw / {ic_m:.4f} merged"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
