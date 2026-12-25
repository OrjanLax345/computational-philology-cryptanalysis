#!/usr/bin/env python3
"""Deterministic replay of Verkehrsbuch (VB) Default slider x718x on Cat #12193.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def invert_slider(tok: str, fwd: dict[str, list[str]]) -> str:
    inv = [{v[c]: k for k, v in fwd.items()} for c in range(3)]
    return tok[0] + inv[0][tok[1]] + inv[1][tok[2]] + inv[2][tok[3]] + tok[4]


def forward_slider(tok: str, fwd: dict[str, list[str]]) -> str:
    return tok[0] + fwd[tok[1]][0] + fwd[tok[2]][1] + fwd[tok[3]][2] + tok[4]


def main() -> int:
    ver = json.loads((HERE / "cat12193_verified.json").read_text(encoding="utf-8"))
    fwd = ver["slider_key_fwd"]
    with (HERE / "cat12193_tokens.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"))

    raw_roundtrip_ok = 0
    used_roundtrip_ok = 0
    emended_diffs = 0
    per_msg = Counter()
    all_raw = []
    for r in rows:
        raw = r["raw_ink"]
        used = r["ww1_used"]
        assert invert_slider(raw, fwd) == r["vb_unslid_raw"], (r["token_id"], raw)
        assert forward_slider(r["vb_unslid_raw"], fwd) == raw, (r["token_id"], raw)
        raw_roundtrip_ok += 1
        assert invert_slider(used, fwd) == r["vb_unslid_used"], (r["token_id"], used)
        assert forward_slider(r["vb_unslid_used"], fwd) == used, (r["token_id"], used)
        used_roundtrip_ok += 1
        if raw != used:
            emended_diffs += 1
        per_msg[r["msg_id"]] += 1
        all_raw.append(raw)

    p4_collisions = {p: c for p, c in Counter(t[:4] for t in all_raw).items() if c > 1}
    distinct_p4_multi = {p: sorted({t for t in all_raw if t[:4] == p}) for p in p4_collisions if len({t for t in all_raw if t[:4] == p}) > 1}
    out = {
        "status": "REPLAY_OK",
        "total_tokens": len(rows),
        "raw_roundtrip_ok": raw_roundtrip_ok,
        "used_roundtrip_ok": used_roundtrip_ok,
        "emended_diffs": emended_diffs,
        "per_msg": dict(sorted(per_msg.items())),
        "unique_raw_groups": len(set(all_raw)),
        "distinct_4digit_prefix_pairs": len(distinct_p4_multi),
    }
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
