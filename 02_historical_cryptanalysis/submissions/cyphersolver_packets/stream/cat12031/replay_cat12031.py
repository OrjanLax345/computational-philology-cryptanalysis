#!/usr/bin/env python3
"""Deterministic replay verifier for Cat #12031 (Berlin-Madrid SB4 & SB7 telegrams).

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_sb6_map() -> dict[str, int]:
    out: dict[str, int] = {}
    with (HERE / "cat12031_sb6_pages.tsv").open(encoding="utf-8") as f:
        lines = (ln for ln in f if not ln.startswith("#"))
        for row in csv.DictReader(lines, delimiter="\t"):
            out[row["sb6_page"]] = int(row["main_sb_page"])
    return out


def sb4_decode(tok: str) -> tuple[str, str]:
    if len(tok) == 4:
        pl = f"{tok[:2]}-{tok[3]}{tok[2]}"
        pg = int(tok[:2]) - 12
        return pl, f"{pg:02d}-{tok[3]}{tok[2]}"
    if len(tok) == 5:
        p3 = "1" + tok[1:3]
        pl = f"{p3}-{tok[4]}{tok[3]}"
        pg = int(p3) - 12
        if int(p3) >= 192:
            return pl, ""
        base = f"{pg:03d}-{tok[4]}{tok[3]}" if pg >= 100 else f"{pg:02d}-{tok[4]}{tok[3]}"
        return pl, base
    raise ValueError(f"Unexpected SB4 token length: {tok!r}")


def sb7_plaig_decode(tok: str, sb6_map: dict[str, int], add: int = 2) -> tuple[str, str, str]:
    p = tok[0] + tok[2] + tok[4]
    l = (int(tok[1]) - add) % 10
    i = (int(tok[3]) - add) % 10
    sb6_pl = f"{p}-{l}{i}"
    mp = sb6_map.get(p)
    main_pl = (f"{mp:03d}-{l}{i}" if mp >= 100 else f"{mp:02d}-{l}{i}") if mp is not None else ""
    return f"{p}-{tok[1]}{tok[3]}", sb6_pl, main_pl


def equiv_main(a: str, b: str) -> bool:
    if a == b:
        return True
    try:
        pa, la = a.split("-")
        pb, lb = b.split("-")
        return la == lb and (int(pa) - 800 == int(pb) or int(pb) - 800 == int(pa))
    except Exception:
        return False


def main() -> int:
    sb6_map = load_sb6_map()
    with (HERE / "cat12031_tokens.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "cat12031_messages.tsv").open(encoding="utf-8") as f:
        msgs = list(csv.DictReader(f, delimiter="\t"))

    sb4_ok = 0
    sb7_ok = 0
    counts: dict[str, int] = {}
    for row in rows:
        mid = row["msg_id"]
        counts[mid] = counts.get(mid, 0) + 1
        code = row["bam_token"]
        if row["variant"] == "SB4":
            if row["intermediate_pl"] and code.isdigit() and len(code) in (4, 5):
                pl, base = sb4_decode(code)
                if pl != row["intermediate_pl"]:
                    raise SystemExit(f"SB4 intermediate mismatch {mid}#{row['idx']}: {pl} != {row['intermediate_pl']}")
                if row["sb_base_pl"] and base != row["sb_base_pl"]:
                    raise SystemExit(f"SB4 base mismatch {mid}#{row['idx']}: {base} != {row['sb_base_pl']}")
                sb4_ok += 1
        else:
            idx = int(row["idx"])
            if 4 <= idx <= 41:
                raw_pl, sb6_pl, main_pl = sb7_plaig_decode(code, sb6_map, add=2)
                exp_inter = f"{raw_pl} -> -22 -> {sb6_pl}"
                if exp_inter != row["intermediate_pl"]:
                    raise SystemExit(f"SB7 intermediate mismatch {mid}#{idx}: {exp_inter} != {row['intermediate_pl']}")
                if row["sb_base_pl"] and not equiv_main(main_pl, row["sb_base_pl"]):
                    raise SystemExit(f"SB7 base mismatch {mid}#{idx}: {main_pl} != {row['sb_base_pl']}")
                sb7_ok += 1

    for m in msgs:
        if counts.get(m["msg_id"], 0) != int(m["token_count"]):
            raise SystemExit(f"Count mismatch for {m['msg_id']}")

    print(json.dumps({
        "status": "REPLAY_OK",
        "messages": len(msgs),
        "total_tokens": len(rows),
        "sb4_decoded": sb4_ok,
        "sb7_decoded": sb7_ok,
        "sb6_half_pages": len(sb6_map),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
