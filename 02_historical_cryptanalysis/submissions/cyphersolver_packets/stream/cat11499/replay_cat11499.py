#!/usr/bin/env python3
"""Standalone MIT replay script for Catalogue #11499 (AHSEDENA exp. 11959, PDF p. 21).

MIT License: Copyright (c) 2026 Contributors.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

NUM_KEY = {
    "132": "C", "134": "A", "137": "G", "138": "H", "139": "I",
    "142": "L", "144": "M", "145": "N", "147": "O", "148": "P",
    "150": "R", "151": "S", "152": "T", "153": "U", "154": "V",
    "159": "D", "160": "E",
}
LET_KEY = {
    "w": "A", "z": "B", "y": "C", "ch": "E", "c": "F",
    "v": "I", "s": "L", "q": "M", "o": "N", "\u00f1": "O",
    "ll": "R", "l": "S", "j": "U", "g": "X",
}


def decode_num(tokens: list[str]) -> str:
    return "".join(NUM_KEY[t] for t in tokens)


def decode_let(tokens: list[str]) -> str:
    return "".join(LET_KEY[t] for t in tokens)


def main() -> int:
    data = json.loads((HERE / "cat11499_verified.json").read_text(encoding="utf-8"))
    toks = data["tokens"]
    assert len(toks) == 26

    # Check target decoded words
    remitio = decode_num([t["raw_token"] for t in toks[6:13]])
    assert remitio == "REMITIO" == data["strict_decoded_segments"]["T07_T13"]
    assert toks[13]["raw_token"] == "cimbra" and toks[13]["decoded_val"] == "Coronel"
    assert decode_num([toks[17]["raw_token"]]) == "S"
    recorrio = decode_let([t["raw_token"] for t in toks[18:21]]) + decode_num([t["raw_token"] for t in toks[21:26]])
    assert recorrio == "RECORRIO" == data["strict_decoded_segments"]["T19_T26"]

    # Check key witness alignments across exp. 11959
    assert decode_num(["142","134","151"]) == "LAS"
    assert decode_num(["159","160","142"]) == "DEL"
    assert decode_num(["151","147","145"]) == "SON"
    assert decode_num(["142","160","154","134","145","152","134","159","134","151"]) == "LEVANTADAS"
    assert decode_num(["132","134","148","152","153","150","134","159","147","151"]) == "CAPTURADOS"
    assert decode_num(["150","160","142","160","154","147"]) == "RELEVO"
    assert decode_num(["150","153","150","134","142","160","151"]) == "RURALES"
    assert decode_let(["l","w","s","ch"]) == "SALE"
    assert decode_let(["y","w","z","\u00f1"]) == "CABO"

    st = data["stats"]
    solved = sum(1 for t in toks if t["status"] == "solved_sibling_key")
    assert solved == st["solved_tokens"] == 17
    print(f"REPLAY_OK: {remitio} | Coronel | -S | {recorrio} ({solved}/{len(toks)} = {100*solved/len(toks):.1f}%, 16/16 letter/num tokens exact).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
