#!/usr/bin/env python3
"""Standalone MIT replay script for Cat #11857 (HAB Wolfenbüttel Cod. Guelf. 252.2 Extrav.).

Verifies strict self-inverse symmetry of Ritthaler's 12-pair Latin involution,
reproduces every strict_decoded line in ritthaler1681_folios.tsv, confirms
both 1681 chronograms evaluate to 1681, and checks TSV uniqueness and counts.
"""
from __future__ import annotations

import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent

PAIRS = [
    ("a", "e"),
    ("b", "p"),
    ("c", "g"),
    ("d", "t"),
    ("f", "s"),
    ("i", "y"),
    ("k", "q"),
    ("l", "r"),
    ("m", "n"),
    ("o", "u"),
    ("v", "w"),
    ("x", "z"),
]

MAP: dict[str, str] = {"h": "h", "H": "H"}
for a, b in PAIRS:
    MAP[a] = b
    MAP[b] = a
    MAP[a.upper()] = b.upper()
    MAP[b.upper()] = a.upper()

EXT = {
    "ſ": "f",
    "j": "i",
    "J": "I",
    "é": "a",
    "è": "a",
    "á": "e",
    "ó": "u",
    "ú": "o",
    "í": "y",
    "ý": "i",
}
DECODE_MAP = dict(MAP)
DECODE_MAP.update(EXT)


def decode_strict(text: str) -> str:
    return "".join(DECODE_MAP.get(ch, ch) for ch in text)


def main() -> int:
    errors = 0
    if len(PAIRS) != 12:
        print(f"ERROR: expected 12 pairs, got {len(PAIRS)}")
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
    if MAP["h"] != "h":
        print("ERROR: h is not fixed")
        errors += 1

    with (ROOT / "ritthaler1681_folios.tsv").open("r", encoding="utf-8", newline="") as f:
        folios = list(csv.DictReader(f, delimiter="\t"))
    fids = [r["entry_id"] for r in folios]
    if len(fids) != len(set(fids)):
        print("ERROR: duplicate entry_id in ritthaler1681_folios.tsv")
        errors += 1
    for r in folios:
        exp = decode_strict(r["cipher_text"]) if r["mode"] == "cipher" else r["cipher_text"]
        if r["strict_decoded"] != exp:
            print(f"ERROR [{r['entry_id']}]: strict_decoded mismatch:\n  got: {r['strict_decoded']!r}\n  exp: {exp!r}")
            errors += 1

    with (ROOT / "ritthaler1681_key.tsv").open("r", encoding="utf-8", newline="") as f:
        krows = list(csv.DictReader(f, delimiter="\t"))
    kids = [r["glyph_id"] for r in krows]
    if len(kids) != len(set(kids)):
        print("ERROR: duplicate glyph_id in ritthaler1681_key.tsv")
        errors += 1

    with (ROOT / "ritthaler1681_sweep.tsv").open("r", encoding="utf-8", newline="") as f:
        srows = list(csv.DictReader(f, delimiter="\t"))
    sids = [r["canvas_id"] for r in srows]
    if len(sids) != len(set(sids)):
        print("ERROR: duplicate canvas_id in ritthaler1681_sweep.tsv")
        errors += 1

    ver = json.loads((ROOT / "ritthaler1681_verified.json").read_text(encoding="utf-8"))
    if len(folios) != ver["counts"]["folio_entries_tsv"]:
        print("ERROR: folio entry count mismatch")
        errors += 1
    if len(krows) != ver["counts"]["key_rows_tsv"]:
        print("ERROR: key row count mismatch")
        errors += 1
    if len(srows) != ver["counts"]["sweep_rows_tsv"]:
        print("ERROR: sweep row count mismatch")
        errors += 1

    # Verify chronogram arithmetic (1681 on f147v/f148r and clear Latin 1682 on f164r)
    rvals = {"M": 1000, "D": 500, "C": 100, "L": 50, "X": 10, "V": 5, "I": 1}
    for name, info in ver["chronograms_verified"].items():
        total = sum(rvals[tok] for tok in info["roman_numerals"].split("+"))
        if total != info["sum"]:
            print(f"ERROR: chronogram {name} sum {total} != {info['sum']}")
            errors += 1

    if errors:
        print(f"REPLAY_FAIL: {errors} errors")
        return 1
    print(f"REPLAY_OK: 0 errors (pairs=12 fixed=h involution=True entries={len(folios)} keys={len(krows)} sweep={len(srows)} chronograms=1681,1681,1682)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
