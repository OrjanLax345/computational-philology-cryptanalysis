#!/usr/bin/env python3
"""Deterministic replay of statistical and negative classical-cipher checks for cat7267.

Reads cat7267_groups.tsv directly (no hand-typed ciphertext copies).
MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

CONTEXT_KEYS = [
    "JOSEF", "MARIA", "IMST", "TIROL", "HIRSCHBACH", "ZUSCHROTT",
    "FREISTADT", "BRUDER", "LIEBE", "GRUSS", "1904", "1809",
    "2009", "1891904", "2091904", "18904",
]

GERMAN_COMMON = {
    "ICH", "DIE", "DER", "DAS", "UND", "EIN", "IST", "MIT", "VON", "WIE",
    "WIR", "MIR", "DIR", "SIE", "BIN", "WAR", "WAS", "GUT", "NUR", "NUN",
    "UNS", "BEI", "DEM", "DEN", "DES", "BIS", "ALS", "VOR", "LIEB", "LIEBE",
    "MARIA", "JOSEF", "IMST", "BALD", "DICH", "MICH", "AUCH", "NOCH", "SEHR",
    "HIER", "GELD", "BRIEF", "DER", "SO", "DU", "ZU", "IN", "IM", "AN", "AM",
}


def load_rows() -> list[dict[str, str]]:
    with (HERE / "cat7267_groups.tsv").open("r", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def ioc(seq: list[str]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    cnt = Counter(seq)
    return round(sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1)), 4)


def build_words(rows: list[dict[str, str]]) -> list[list[str]]:
    words: dict[tuple[str, int], list[str]] = {}
    for r in rows:
        key = (r["line"], int(r["word_idx"]))
        words.setdefault(key, []).append(r["raw_ink_pair"])
    return [words[k] for k in sorted(words.keys(), key=lambda x: (int(x[0][1:]), x[1]))]


def score_text(words: list[str]) -> float:
    sc = sum(5.0 for w in words if w in GERMAN_COMMON)
    joined = "".join(words)
    if joined:
        sc += sum(1.0 for ch in joined if ch in "ENISRAT") / len(joined) * 10.0
        sc -= sum(2.0 for ch in joined if ch in "QYXJ")
    return round(sc, 2)


def run_replay() -> dict:
    rows = load_rows()
    tokens = [r["raw_ink_pair"] for r in rows]
    d1s = [r["d1"] for r in rows]
    d2s = [r["d2"] for r in rows]
    words_tok = build_words(rows)

    unique_toks = sorted(set(tokens))
    fwd_vals = sorted(set(int(t) for t in tokens))
    rev_vals = sorted(set(int(t[::-1]) for t in tokens))

    # 1. Affine mod 100 mapping all distinct tokens into [1..26] or [0..30]
    affine_hits = {}
    for label, vs in [("forward", fwd_vals), ("reversed", rev_vals)]:
        h26 = 0
        h30 = 0
        for a in range(1, 100):
            for b in range(100):
                mp = [(a * v + b) % 100 for v in vs]
                if len(set(mp)) == len(vs):
                    mn, mx = min(mp), max(mp)
                    if mn >= 1 and mx <= 26:
                        h26 += 1
                    if mn >= 0 and mx <= 30:
                        h30 += 1
        affine_hits[label] = {"to_1_26": h26, "to_0_30": h30}

    # 2. Caesar / Atbash mod 26 (forward, reversed, digit sum, digit product)
    caesar_best = {}
    transforms = {
        "int_mod26": lambda t: int(t) % 26,
        "rev_mod26": lambda t: int(t[::-1]) % 26,
        "dsum_mod26": lambda t: (int(t[0]) + int(t[1])) % 26,
        "dprod_mod26": lambda t: (int(t[0]) * int(t[1])) % 26,
    }
    for name, fn in transforms.items():
        best_sc = -1e9
        best_sample = ""
        best_cfg = ""
        for s in range(26):
            for rev in (False, True):
                dec_words = []
                for w in words_tok:
                    chars = []
                    for t in w:
                        v = (fn(t) + s) % 26
                        if rev:
                            v = 25 - v
                        chars.append(chr(65 + v))
                    dec_words.append("".join(chars))
                sc = score_text(dec_words)
                if sc > best_sc:
                    best_sc = sc
                    best_sample = " ".join(dec_words)
                    best_cfg = f"shift={s},atbash={rev}"
        caesar_best[name] = {"best_score": best_sc, "config": best_cfg, "sample": best_sample[:70]}

    # 3. Keyed Vigenere / Beaufort / Gronsfeld on int(t)%26 and int(t[::-1])%26
    best_poly_sc = -1e9
    best_poly_cfg = ""
    best_poly_sample = ""
    trials = 0
    for fn_name, fn in [("fwd_mod26", lambda t: int(t) % 26), ("rev_mod26", lambda t: int(t[::-1]) % 26)]:
        for k in CONTEXT_KEYS:
            kn = [int(ch) if ch.isdigit() else (ord(ch) - 65) % 26 for ch in k]
            for mode in ("add", "sub", "beau"):
                trials += 1
                idx = 0
                dec_words = []
                for w in words_tok:
                    chars = []
                    for t in w:
                        v = fn(t)
                        kv = kn[idx % len(kn)]
                        if mode == "add":
                            p = (v + kv) % 26
                        elif mode == "sub":
                            p = (v - kv) % 26
                        else:
                            p = (kv - v) % 26
                        chars.append(chr(65 + p))
                        idx += 1
                    dec_words.append("".join(chars))
                sc = score_text(dec_words)
                if sc > best_poly_sc:
                    best_poly_sc = sc
                    best_poly_cfg = f"{fn_name},{k},{mode}"
                    best_poly_sample = " ".join(dec_words)

    # 4. Line-level word lengths and repeat check
    line_word_lengths: dict[str, list[int]] = {}
    for r in rows:
        ln = r["line"]
        wi = int(r["word_idx"])
        lst = line_word_lengths.setdefault(ln, [])
        while len(lst) < wi:
            lst.append(0)
        lst[wi - 1] += 1

    l2_w1 = [r["raw_ink_pair"] for r in rows if r["line"] == "L2" and r["word_idx"] == "1"]
    l2_w4 = [r["raw_ink_pair"] for r in rows if r["line"] == "L2" and r["word_idx"] == "4"]
    repeat_match = (l2_w1 == l2_w4[:len(l2_w1)])

    return {
        "token_count": len(tokens),
        "distinct_tokens": len(unique_toks),
        "word_count": len(words_tok),
        "line_word_lengths": line_word_lengths,
        "l2_prefix_repeat": {"w1": l2_w1, "w4_prefix": l2_w4[:3], "exact_match": repeat_match},
        "ioc_pairs": ioc(tokens),
        "ioc_d1": ioc(d1s),
        "ioc_d2": ioc(d2s),
        "d1_counts": dict(sorted(Counter(d1s).items())),
        "d2_counts": dict(sorted(Counter(d2s).items())),
        "d2_eq_2_count": sum(1 for d in d2s if d == "2"),
        "d2_eq_2_pct": round(100.0 * sum(1 for d in d2s if d == "2") / len(d2s), 1),
        "token_counts": dict(sorted(Counter(tokens).items())),
        "confidence_counts": dict(sorted(Counter(r["confidence"] for r in rows).items())),
        "negative_tests": {
            "affine_mod100": affine_hits,
            "caesar_atbash_mod26": caesar_best,
            "contextual_polyalphabetic": {
                "trials": trials,
                "best_score": best_poly_sc,
                "best_config": best_poly_cfg,
                "sample": best_poly_sample[:70],
            },
        },
        "plaintext_recovered": False,
        "verdict": "TRAFFIC_CARD_ONLY",
    }


def main() -> int:
    res = run_replay()
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
