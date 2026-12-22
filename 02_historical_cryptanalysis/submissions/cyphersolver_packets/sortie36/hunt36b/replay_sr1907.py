#!/usr/bin/env python3
"""Standalone MIT replay script for Cat #11849 (IISG ARCH01038 inv. 743).

Reproduces every deterministic involution decoding in sr1907_slips.tsv,
verifies strict self-inverse symmetry of the 14-pair Cyrillic involution,
verifies all Greek-token counts and diacritic variant totals, and confirms
that every clear-text entry passes through unmodified.
"""
from __future__ import annotations

import csv
import json
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent

PAIRS = [
    ("а", "я"),
    ("б", "в"),
    ("г", "х"),
    ("д", "т"),
    ("е", "о"),
    ("ж", "з"),
    ("и", "ы"),
    ("к", "с"),
    ("л", "м"),
    ("н", "п"),
    ("р", "ф"),
    ("у", "ю"),
    ("ц", "ч"),
    ("ш", "щ"),
]

MAP: dict[str, str] = {}
for a, b in PAIRS:
    MAP[a] = b
    MAP[b] = a
    MAP[a.upper()] = b.upper()
    MAP[b.upper()] = a.upper()

SPECIAL = {"ß": "ъ", "'": "й"}


def decode(text: str, drop_nulls: bool = False) -> str:
    out = []
    for ch in text:
        if drop_nulls and ch in ("γ", "ʒ"):
            continue
        if ch in MAP:
            out.append(MAP[ch])
        elif ch in SPECIAL:
            out.append(SPECIAL[ch])
        else:
            out.append(ch)
    return "".join(out)


def base_of(sym: str) -> str:
    for ch in ("ω", "ξ", "x", "r", "v", "λ"):
        if sym.startswith(ch):
            return ch
    raise ValueError(f"Unknown Greek symbol {sym!r}")


def main() -> int:
    errors = 0
    if len(PAIRS) != 14:
        print(f"ERROR: expected 14 pairs, got {len(PAIRS)}")
        errors += 1
    seen = set()
    for a, b in PAIRS:
        if a in seen or b in seen or a == b:
            print(f"ERROR: invalid pair ({a}, {b})")
            errors += 1
        seen.update((a, b))
        if MAP[MAP[a]] != a or MAP[MAP[b]] != b:
            print(f"ERROR: pair ({a}, {b}) is not self-inverse")
            errors += 1

    with (ROOT / "sr1907_slips.tsv").open("r", encoding="utf-8", newline="") as f:
        slips = list(csv.DictReader(f, delimiter="\t"))
    ids = [r["entry_id"] for r in slips]
    if len(ids) != len(set(ids)):
        print("ERROR: duplicate entry_id in sr1907_slips.tsv")
        errors += 1
    for r in slips:
        if r["mode"] in ("cipher", "mixed"):
            exp_raw = decode(r["cipher_text"], drop_nulls=False)
            exp_clean = decode(r["cipher_text"], drop_nulls=True)
        else:
            exp_raw = r["cipher_text"]
            exp_clean = r["cipher_text"]
        if r["decoded_strict"] != exp_raw:
            print(f"ERROR [{r['entry_id']}]: decoded_strict mismatch: {r['decoded_strict']!r} != {exp_raw!r}")
            errors += 1
        if r["decoded_nulls_dropped"] != exp_clean:
            print(f"ERROR [{r['entry_id']}]: decoded_nulls_dropped mismatch: {r['decoded_nulls_dropped']!r} != {exp_clean!r}")
            errors += 1

    with (ROOT / "sr1907_greek_tokens.tsv").open("r", encoding="utf-8", newline="") as f:
        gtoks = list(csv.DictReader(f, delimiter="\t"))
    gids = [r["token_id"] for r in gtoks]
    if len(gids) != len(set(gids)):
        print("ERROR: duplicate token_id in sr1907_greek_tokens.tsv")
        errors += 1
    gcnt: Counter[str] = Counter()
    vcnt: Counter[str] = Counter()
    dcnt: Counter[str] = Counter()
    adj = 0
    for r in gtoks:
        slist = [s for s in r["greek_symbols"].split(",") if s]
        for s in slist:
            gcnt[base_of(s)] += 1
            vcnt[s] += 1
        for a, b in zip(slist, slist[1:]):
            if base_of(a) == base_of(b):
                adj += 1
        for ch in r["arabic_digits"]:
            if ch.isdigit():
                dcnt[ch] += 1

    ver = json.loads((ROOT / "sr1907_verified.json").read_text(encoding="utf-8"))
    sec = ver["cipher_secondary_numeric_greek"]
    if len(gtoks) != sec["token_count"]:
        print(f"ERROR: greek token count {len(gtoks)} != {sec['token_count']}")
        errors += 1
    if dict(gcnt) != sec["greek_base_counts"]:
        print(f"ERROR: greek base counts mismatch: {dict(gcnt)} != {sec['greek_base_counts']}")
        errors += 1
    if dict(vcnt) != sec["greek_variant_counts"]:
        print(f"ERROR: greek variant counts mismatch: {dict(vcnt)} != {sec['greek_variant_counts']}")
        errors += 1
    if dict(sorted(dcnt.items())) != sec["arabic_digit_counts"]:
        print(f"ERROR: arabic digit counts mismatch: {dict(sorted(dcnt.items()))} != {sec['arabic_digit_counts']}")
        errors += 1
    if adj != sec["adjacent_same_base_repeats"]:
        print(f"ERROR: adjacent repeats mismatch: {adj} != {sec['adjacent_same_base_repeats']}")
        errors += 1

    # Confirm every greek token raw string also appears in sr1907_slips.tsv
    all_slip_text = "\n".join(r["cipher_text"] for r in slips)
    for r in gtoks:
        if r["raw_token"] not in all_slip_text:
            print(f"ERROR: greek token {r['token_id']} ({r['raw_token']!r}) not found in sr1907_slips.tsv")
            errors += 1

    with (ROOT / "sr1907_key.tsv").open("r", encoding="utf-8", newline="") as f:
        krows = list(csv.DictReader(f, delimiter="\t"))
    kids = [r["glyph_id"] for r in krows]
    if len(kids) != len(set(kids)):
        print("ERROR: duplicate glyph_id in sr1907_key.tsv")
        errors += 1
    if len(slips) != ver["counts"]["slip_entries_tsv"]:
        print("ERROR: slip count mismatch with sr1907_verified.json")
        errors += 1
    if len(krows) != ver["counts"]["key_rows_tsv"]:
        print("ERROR: key row count mismatch with sr1907_verified.json")
        errors += 1

    if errors:
        print(f"REPLAY_FAIL: {errors} errors")
        return 1
    print(f"REPLAY_OK: 0 errors (pairs=14 involution=True slips={len(slips)} keys={len(krows)} greek_tokens={len(gtoks)} greek_syms={sum(gcnt.values())})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
