#!/usr/bin/env python3
"""MIT License.

Deterministic statistical & structural replay for the 1864 Mrozowicki
Danubian copybook cipher corpus (Catalogue #4646 + 5 newly inventoried
sibling strings in Res Historica 57, 2024).
"""

from __future__ import annotations

import collections
import json
import pathlib
import random

HERE = pathlib.Path(__file__).resolve().parent


def calc_ic(items):
    n = len(items)
    if n < 2:
        return 0.0
    c = collections.Counter(items)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def main() -> int:
    data = json.loads((HERE / "mrozowicki1864_verified.json").read_text(encoding="utf-8"))
    st = data["statistics"]
    errors: list[str] = []

    # Verify TSV matches JSON token lists
    lines = (HERE / "mrozowicki1864_tokens.tsv").read_text(encoding="utf-8").splitlines()
    if lines[0] != "token_id\tsystem\tstring_id\tin_cat_4646\tidx\troman\ttoken":
        errors.append("bad TSV header")
    a_tsv: dict[str, list[list]] = collections.defaultdict(list)
    b_tsv: dict[str, list] = collections.defaultdict(list)
    for line in lines[1:]:
        _tid, sys_lbl, sid, _cat, _idx, rom, tok = line.split("\t")
        if sys_lbl == "A":
            a_tsv[sid].append([rom, int(tok)])
        else:
            b_tsv[sid].append(int(tok) if tok.isdigit() else tok)

    for s in data["system_a_strings"]:
        if a_tsv[s["string_id"]] != s["tokens"]:
            errors.append(f"System A TSV mismatch for {s['string_id']}")
    for s in data["system_b_strings"]:
        if b_tsv[s["string_id"]] != s["tokens_raw"]:
            errors.append(f"System B TSV mismatch for {s['string_id']}")

    # Recompute statistics & Monte Carlo nulls
    all_a = [(r, n) for s in data["system_a_strings"] for r, n in s["tokens"]]
    ic_a = calc_ic(all_a)
    b_raw = [t for s in data["system_b_strings"] for t in s["tokens_raw"] if isinstance(t, int)]
    b_split = [t for s in data["system_b_strings"] for t in s["tokens_split_hypothesis"]]
    ic_b_raw = calc_ic(b_raw)
    ic_b_split = calc_ic(b_split)

    rng = random.Random(st["monte_carlo_seed"])
    trials = st["monte_carlo_trials"]
    i_vals = [n for rn, n in all_a if rn == "I"]
    p_i = sum(1 for _ in range(trials) if calc_ic(rng.choices(range(1, 26), k=len(i_vals))) >= calc_ic(i_vals)) / trials
    slots_a = [(r, x) for r, mx in [("I",25),("II",22),("III",14),("IV",32)] for x in range(1, mx + 1)]
    p_a = sum(1 for _ in range(trials) if calc_ic(rng.choices(slots_a, k=len(all_a))) >= ic_a) / trials
    b_le60 = [x for x in b_split if x <= 60]
    p_b = sum(1 for _ in range(trials) if calc_ic(rng.choices(range(1, 61), k=len(b_le60))) >= ic_b_split) / trials

    bg_b = collections.Counter(
        f"{seq[i]}.{seq[i+1]}"
        for s in data["system_b_strings"]
        for seq in [s["tokens_split_hypothesis"]]
        for i in range(len(seq) - 1)
    )
    rep_bg = [[k, v] for k, v in bg_b.most_common() if v >= 2]

    checks = [
        ("sysA_total", len(all_a), st["system_a"]["total_tokens"]),
        ("sysA_unique", len(set(all_a)), st["system_a"]["unique_pairs"]),
        ("sysA_ic", round(ic_a, 5), st["system_a"]["combined_ic"]),
        ("sysA_p", round(p_a, 4), st["system_a"]["combined_ic_mc_p_vs_93_slots"]),
        ("sysA_I_p", round(p_i, 4), st["system_a"]["roman_i_ic_mc_p_vs_1_to_25"]),
        ("sysB_raw_total", len(b_raw), st["system_b"]["total_raw_ints"]),
        ("sysB_raw_ic", round(ic_b_raw, 5), st["system_b"]["raw_ic"]),
        ("sysB_split_total", len(b_split), st["system_b"]["total_split_tokens"]),
        ("sysB_split_ic", round(ic_b_split, 5), st["system_b"]["split_ic"]),
        ("sysB_split_p", round(p_b, 4), st["system_b"]["split_ic_mc_p_vs_1_to_60"]),
        ("sysB_bigrams", sorted(rep_bg), sorted(st["system_b"]["repeated_bigrams_split"])),
    ]
    for name, got, want in checks:
        if got != want:
            errors.append(f"{name}: got {got!r} != want {want!r}")

    if errors:
        print(f"REPLAY_FAIL: {len(errors)} errors")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"REPLAY_OK: 0 errors | sysA={len(all_a)} ({len(set(all_a))} uniq, IC={ic_a:.5f}, p={p_a:.4f}) "
        f"| sysB_split={len(b_split)} (IC={ic_b_split:.5f}, p={p_b:.4f}) | bigrams={rep_bg}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
