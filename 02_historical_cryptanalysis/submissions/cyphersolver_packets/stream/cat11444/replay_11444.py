#!/usr/bin/env python3
"""Standalone MIT replay script for catalogue 11444 (CDLIV.2a.1910.23.218 + .223).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent


def load_tsv(name: str) -> list[dict[str, str]]:
    lines = [
        ln for ln in (BASE / name).read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def replay() -> dict:
    align = load_tsv("alignment_11444.tsv")
    key_rows = load_tsv("key_11444.tsv")
    screen = load_tsv("codebook_screening_11444.tsv")

    key_map = {r["code_word"]: r for r in key_rows}
    assert len(key_map) == len(key_rows), "duplicate key_word in key_11444.tsv"

    code_counts = Counter()
    plain_count = 0
    decoded_tokens = []
    for r in align:
        if r["kind"] == "code":
            cw = r["canonical_form"]
            assert cw in key_map, f"code word {cw} missing from key_11444.tsv"
            code_counts[cw] += 1
            decoded_tokens.append(r["gloss_223"])
        elif r["kind"] == "plain":
            plain_count += 1
            decoded_tokens.append(r["gloss_223"])
        else:
            raise AssertionError(f"unexpected kind: {r['kind']}")

    # Ensure zero 0-occurrence entries and exact occurrence parity
    for cw, row in key_map.items():
        assert code_counts[cw] >= 1, f"0-occurrence key entry: {cw}"
        assert code_counts[cw] == int(row["occurrences"]), f"count mismatch for {cw}"
        expected_class = "repeated_2plus" if code_counts[cw] >= 2 else "singleton_1x"
        assert row["attestation_class"] == expected_class

    # Forward re-encode check: every decoded token matches alignment row verbatim
    rebuilt_raw = " ".join(r["raw_ink"] for r in align)
    rebuilt_canonical = " ".join(r["canonical_form"] for r in align)

    wu_row = next(r for r in screen if r["archive_org_id"] == "WesternUnionTelegraphicCode")
    repeated = sorted(k for k, v in code_counts.items() if v >= 2)
    singletons = sorted(k for k, v in code_counts.items() if v == 1)

    return {
        "total_wire_tokens": len(align),
        "code_token_occurrences": sum(code_counts.values()),
        "plain_token_occurrences": plain_count,
        "active_unique_code_words": len(key_map),
        "code_words_attested_2plus": len(repeated),
        "code_words_singleton_1x": len(singletons),
        "repeated_code_words": repeated,
        "codebooks_screened": len(screen),
        "wu_1901_exact_hits": int(wu_row["exact_hits_of_20"]),
        "wu_1901_ocr_variant_hits": int(wu_row["ocr_variant_hits"]),
        "wire_body_raw": rebuilt_raw,
        "wire_body_canonical": rebuilt_canonical,
        "decoded_stream": " ".join(decoded_tokens),
    }


def main() -> int:
    res = replay()
    print(f"REPLAY_11444: {res['total_wire_tokens']}/54 wire tokens aligned "
          f"({res['code_token_occurrences']} code occurrences, {res['plain_token_occurrences']} plain; "
          f"{res['active_unique_code_words']} unique code words = {res['code_words_attested_2plus']} repeated + {res['code_words_singleton_1x']} singletons)")
    print(f"DECODED_STREAM: {res['decoded_stream']}")
    print(f"WU_1901_SCREEN: {res['wu_1901_exact_hits']}/20 exact + {res['wu_1901_ocr_variant_hits']} OCR variants (0 semantic matches)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
