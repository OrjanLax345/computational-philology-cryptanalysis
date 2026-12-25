#!/usr/bin/env python3
"""Self-contained replay script for Catalogue #12191 full break.

MIT License — Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

# Verbatim raw ink cipher passages from AHSEDENA, Fondo Operaciones Militares,
# exp. XI/481.4/10831, PDF pp. 634-635 (folios 564 / 541).
# No clerk slips are altered in the raw ink transcription:
# - seg0 preserves capital '1B' and capital 'A' as written in ink; 't' is the
#   crossed lowercase 't' (verified against clear 'tambien' on p. 634), and
#   'vv' is written as a single connected double-v (cursive 'w') glyph.
# - seg1 preserves raw ink 'R1blb' (capital 'R' and final bare 'b', where '1'
#   of '1b' is omitted after tall 'l' or written in shorthand).
SEGMENTS_RAW = [
    "c1Bj1bhpñoAjñzñon3rtpvvon3ld2",  # p. 634 lines 11-13 (after "todos Jefes de 24 y ")
    "R1blb",                          # p. 634 line 13 (between "= " and ". Cupo ")
    "ip1br",                          # p. 634 line 13 (between "Cupo " and " a realizar 26.")
    "hñc1brñ",                        # p. 635 lines 1-2 (between "dice que " and " ejecutará idea Romero Rubio.")
]

# Raw-case tokenized stream (37 tokens total) preserving ink casing verbatim
SEGMENTS_TOKENS_RAW = [
    ["c", "1B", "j", "1b", "h", "p", "ñ", "o", "A", "j", "ñ", "z", "ñ", "o",
     "n3", "r", "t", "p", "vv", "o", "n3", "l", "d2"],
    ["R", "1b", "l", "b"],
    ["i", "p", "1b", "r"],
    ["h", "ñ", "c", "1b", "r", "ñ"],
]

# Normalized lookup key mapping (only case variants 1B->1b and R->r fold to base lowercase row)
CASE_FOLD = {"1B": "1b", "R": "r"}


def normalize_token(tok: str) -> str:
    return CASE_FOLD.get(tok, tok)


def load_key(tsv_path: Path) -> tuple[dict[str, str], dict[str, int]]:
    key: dict[str, str] = {}
    declared_counts: dict[str, int] = {}
    with tsv_path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            k = row["cipher"].strip()
            v = row["plain"].strip()
            c = int(row["count"].strip())
            assert k not in key, f"Duplicate cipher key: {k}"
            assert k.lower() not in {x.lower() for x in key}, f"Case-insensitive duplicate key: {k}"
            key[k] = v
            declared_counts[k] = c
    return key, declared_counts


def decode_segments(segments: list[list[str]], key: dict[str, str]) -> list[str]:
    out = []
    for seg in segments:
        chars = []
        for t in seg:
            nk = normalize_token(t)
            chars.append(key.get(nk, f"[{t}]"))
        out.append("".join(chars))
    return out


def compute_stats(segments: list[list[str]], key: dict[str, str]) -> dict:
    flat_norm = [normalize_token(t) for seg in segments for t in seg]
    counts = Counter(flat_norm)
    decoded_tokens = sum(1 for t in flat_norm if t in key)
    return {
        "total_tokens": len(flat_norm),
        "unique_tokens": len(counts),
        "decoded_tokens": decoded_tokens,
        "unresolved_tokens": len(flat_norm) - decoded_tokens,
        "decoded_fraction": round(decoded_tokens / len(flat_norm), 4),
        "raw_char_count": sum(len(s) for s in SEGMENTS_RAW),
        "token_counts": dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        "active_key_entries": len(key),
        "key_entries_ge_2": sum(1 for k in key if counts[k] >= 2),
        "key_singletons": sum(1 for k in key if counts[k] == 1),
        "distinct_plaintext_letters": len(set(key.values())),
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    key, _ = load_key(here / "cat12191_key.tsv")
    decoded = decode_segments(SEGMENTS_TOKENS_RAW, key)
    stats = compute_stats(SEGMENTS_TOKENS_RAW, key)
    # Verify exact raw-string reconstruction from tokenized stream
    rejoined = ["".join(seg) for seg in SEGMENTS_TOKENS_RAW]
    assert rejoined == SEGMENTS_RAW, f"Tokenization mismatch: {rejoined} != {SEGMENTS_RAW}"
    print(json.dumps({
        "raw_passages": SEGMENTS_RAW,
        "decoded_passages": decoded,
        "spaced_passages": [
            "matarlos a todos inclusive",
            "Nava",
            "plan",
            "Romano",
        ],
        "statistics": stats,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
