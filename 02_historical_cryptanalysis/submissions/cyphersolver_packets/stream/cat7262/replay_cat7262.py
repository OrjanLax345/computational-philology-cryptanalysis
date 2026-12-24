#!/usr/bin/env python3
"""Deterministic replay of the Cat #7262 (ASR, CC, C 47-7) vowel-digit substitution key.

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

DIGITS = ("1", "2", "3", "4", "5")
VOWELS = ("a", "e", "i", "o", "u")
KEY = dict(zip(DIGITS, VOWELS))

# Strict core Spanish lexicon covering the 11 high-confidence cipher tokens
STRICT_ES = frozenset({
    "a", "e", "o", "u",
    "de", "da", "di", "no", "ni", "en", "un", "su", "se", "si", "so",
    "casa", "cosa", "para", "pero", "dias", "dios", "estado",
    "lo", "la", "le", "las", "los", "es", "os", "as",
})


def decode_token(token: str, key: dict[str, str]) -> str:
    return "".join(key.get(ch, ch) for ch in token)


def run_permutation_sweep(tokens: list[str]) -> dict:
    ranked = []
    for perm in itertools.permutations(VOWELS):
        mapping = dict(zip(DIGITS, perm))
        decoded = [decode_token(t, mapping) for t in tokens]
        hits = sum(1 for w in decoded if w in STRICT_ES)
        ranked.append((hits, mapping, decoded))
    ranked.sort(key=lambda item: (-item[0], tuple(item[1].values())))
    top_hits, top_key, top_dec = ranked[0]
    ru_hits, ru_key, ru_dec = ranked[1]
    exact_top_count = sum(1 for h, _, _ in ranked if h == top_hits)
    return {
        "space_size": len(ranked),
        "top_hits": top_hits,
        "top_key": top_key,
        "top_decoded": top_dec,
        "exact_top_count": exact_top_count,
        "runner_up_hits": ru_hits,
        "runner_up_key": ru_key,
        "runner_up_decoded": ru_dec,
        "exact_permutation_p_value": exact_top_count / len(ranked),
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    data = json.loads((here / "cat7262_verified.json").read_text(encoding="utf-8"))
    tokens = [item["raw"] for item in data["permutation_test"]["tokens_tested"]]
    sweep = run_permutation_sweep(tokens)
    decoded_seq = " ".join(sweep["top_decoded"])
    print(f"Cat #7262 replay | space={sweep['space_size']} | top={sweep['top_hits']}/{len(tokens)}")
    print(f"Key: {sweep['top_key']}")
    print(f"Decoded: {decoded_seq}")
    print(f"Unique top count: {sweep['exact_top_count']} (p={sweep['exact_permutation_p_value']:.6f})")
    print(f"Runner-up ({sweep['runner_up_hits']}/{len(tokens)}): {' '.join(sweep['runner_up_decoded'])}")


if __name__ == "__main__":
    main()
