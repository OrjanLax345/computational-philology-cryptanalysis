#!/usr/bin/env python3
"""MIT License.

Deterministic statistical replay for the 1921 Odesa-Vaslui "Engineer Zaharia"
5-digit codebook cluster (CAW-WBH I.301.8.655/5, catalogue #6345, #7071-#7074).
Recomputes all structural invariants from zaharia1921_messages.tsv and verifies
exact parity against zaharia1921_verified.json.
"""

from __future__ import annotations

import collections
import json
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def poisson_sf(k: int, lam: float) -> float:
    cdf = sum(math.exp(-lam) * (lam ** i) / math.factorial(i) for i in range(k))
    return max(0.0, 1.0 - cdf)


def main() -> int:
    data = json.loads((HERE / "zaharia1921_verified.json").read_text(encoding="utf-8"))
    exp = data["statistics"]

    # Load tokens from TSV
    by_msg: dict[str, list[str]] = collections.defaultdict(list)
    lines = (HERE / "zaharia1921_messages.tsv").read_text(encoding="utf-8").splitlines()
    assert lines[0] == "token_id\tmessage_id\tcatalogue_id\ttoken_idx\ttoken\tkind", "bad TSV header"
    for line in lines[1:]:
        _tid, mid, _cid, _idx, tok, _kind = line.split("\t")
        by_msg[mid].append(tok)

    errors: list[str] = []
    if len(by_msg) != len(data["messages"]):
        errors.append(f"message count mismatch: {len(by_msg)} vs {len(data['messages'])}")

    clean: list[str] = []
    for m in data["messages"]:
        if by_msg[m["message_id"]] != m["tokens"]:
            errors.append(f"token mismatch for {m['message_id']}")
        for t in m["tokens"]:
            if re.fullmatch(r"\d{5}", t) and int(t) < 31000:
                clean.append(t)

    N = len(clean)
    cnt = collections.Counter(clean)
    uniq = sorted({int(x) for x in clean})
    U = len(uniq)
    ic_tok = sum(c * (c - 1) for c in cnt.values()) / (N * (N - 1))
    diff1 = [[f"{a:05d}", f"{b:05d}"] for a, b in zip(uniq, uniq[1:]) if b - a == 1]
    exp_d1 = U * (U - 1) / 30000.0
    p_d1 = poisson_sf(len(diff1), exp_d1)
    ubins = [sum(1 for x in uniq if b * 1000 <= x < (b + 1) * 1000) for b in range(30)]
    u_mean = sum(ubins) / 30.0
    chi2_u = sum(((v - u_mean) ** 2) / u_mean for v in ubins)

    checks = [
        ("total_clean_5digit_lt_31000", N, exp["total_clean_5digit_lt_31000"]),
        ("unique_clean_5digit", U, exp["unique_clean_5digit"]),
        ("min_clean_code", f"{min(uniq):05d}", exp["min_clean_code"]),
        ("max_clean_code", f"{max(uniq):05d}", exp["max_clean_code"]),
        ("count_00101", cnt["00101"], exp["count_00101"]),
        ("count_below_00101", sum(1 for x in clean if int(x) < 101), exp["count_below_00101"]),
        ("count_ending_00", sum(1 for x in clean if x.endswith("00")), exp["count_ending_00"]),
        ("token_ic", round(ic_tok, 5), exp["token_ic"]),
        ("diff1_pair_count", len(diff1), exp["diff1_pair_count"]),
        ("unique_per_1000_chi2_df29", round(chi2_u, 2), exp["unique_per_1000_chi2_df29"]),
    ]
    for name, got, want in checks:
        if got != want:
            errors.append(f"{name}: got {got!r} != want {want!r}")

    if abs(p_d1 - exp["diff1_poisson_p"]) > max(1e-13, exp["diff1_poisson_p"] * 0.05):
        errors.append(f"diff1_poisson_p: got {p_d1:.3e} != want {exp['diff1_poisson_p']:.3e}")

    # Verify closing formula 06405 29077 on 5 of 6 messages
    closing_hits = sum(1 for m in data["messages"] if m["tokens"][-2:] == ["06405", "29077"])
    if closing_hits != 5:
        errors.append(f"closing 06405 29077 count: got {closing_hits} != 5")
    if data["messages"][4]["tokens"][-2:] != ["00505", "29077"]:
        errors.append("6345_no97 closing mismatch")

    if errors:
        print(f"REPLAY_FAIL: {len(errors)} errors")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"REPLAY_OK: 0 errors | N={N} uniq={U} min={min(uniq):05d} max={max(uniq):05d} "
        f"IC={ic_tok:.5f} ({ic_tok*30000:.1f}x) diff1={len(diff1)} (exp={exp_d1:.2f}, p={p_d1:.3e}) "
        f"chi2_30bins={chi2_u:.2f} closing_06405_29077=5/6"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
