#!/usr/bin/env python3
"""Standalone read-only structural & statistical verifier for Cat #12225 ('Kirkod').

Runs cleanly BOTH in-place (verifying exact parity with sibling cat12225_verified.json)
AND standalone from any temporary directory (using embedded compressed fallback with
zero external dependencies and zero disk writes).

Zero external dependencies (Python 3.10+ standard library only).
Attribution: Google Gemini (via Google Antigravity)
"""

import base64
from collections import Counter
import hashlib
import json
import math
import os
import random
import sys
import zlib

EMBEDDED_JSON_B64 = (
    "eNqtO21vG0d63/MrBvxiGaGonffZBG4hy3aiWrYEyU7umgSLJbkkN1ru7u0uJctpgLaHAgX6Z9L2Di2K9vIXkn/UZ2ZJ7j5DyvLh"
    "Dogj8pm35/1thj98QshgEjdxVsxXSZROB58RyhiTQzvQpE2WAGTw6GVaXRfTR5+Rq+ImTRoyS2+Sw1k6X1UJqeJpWsyreFmTpiCX"
    "Vy+uLkmZJXlaFk2SN2lcpUk9JK+Lm2Q5TipCQ8ZInE/Ji2RcreLqzkL4wJ14k1TTdNLYM9++vjo/++r5s+jqzeXbkzdvL4/PouPX"
    "x2e/vTq9aicXZZLnSV1HsCqdpYlF/gcYgKEqKYs6bYrqzm41HReraprEq6PJXblIqrrIYInbBObO02axGkdpXa+SOlrGzWSR5nNY"
    "F+AJZbV3tImredLU0azIpkm1b0bdxM2qtoicXzx/PQDgjw7/uGmqdLxq0iK3g18UxTxLyBfJMs1TcnCTxmQNOgYuAoNv0ubucUt6"
    "XMEhN3EW1UDZJOkIbwec0E6A+VWckVdpljaWzcft2LCDfJnWwKN0ArOegijj1ZB8HVd1fEsOTo6/Pvz66ZePN1yqF0k2W8bVtd36"
    "9bOvL8iz9CatAXdyejokpyMe0JEZKSWGpIyrhrAhmc1GhLHgkDFBDi6evSBlOSKGHRq13fY2vhvHk+toVWV240XTlPVnR0e3yXi0"
    "JmVUVHP7/YgFLAh0wKmWhvF0Gh1tZ48Xo9tytEyzUZkdTY7KeJ7UR8De2i06UkenEaAXmQjQi9ionM4256+lNgHlrKLSMIvEG2DF"
    "5DpNyDd1U60m16RYNd+RI7Kxgk6CS9A+e1bH/2U9j+LtVwCU6/Fv1gBCjBh2n+X643cbmMUoLfAKMMhh7wvfWbNIYqDC4l5MwahA"
    "nH+3quZpkiW36eQ9ASGXgP/VDYnBWsfkCSkmiyR/RG7i94s8JnVN8oqw0DBySyjXpM5GhMqj35yC/DiTpAa5/a5akrLIyiqZkqqe"
    "VSOw9psRscqe3gL/VuSbJ+RksVqmsfsG58GXu7ipr+/+9js489pxjzwZ9EgFD+HQhuOpCGHNZEHex7DnrCpugYx4PI+r4iZuSZgX"
    "0/eE0UCPuj2mceO0ncrOw3zjXExZFeN4nCXfdZPnVbEqQdirvHGOTnfbpGDl2xHF5bATYFq1A1G5iOskgHHQwe042BiYUz6Pynga"
    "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"
    "NHoKAeXl1aAr0j758ZP/B8zhVvQ="
)


def _decompress(b64_str: str) -> bytes:
    return zlib.decompress(base64.b64decode(b64_str))


def pair_ic(seq):
    n = len(seq)
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) * 100.0


def bigram_ic(seq):
    n = len(seq)
    c = Counter((seq[i], seq[i + 1]) for i in range(n - 1))
    return sum(v * (v - 1) for v in c.values()) / ((n - 1) * (n - 2)) * 10000.0


def pearson(x, y):
    mx = sum(x) / len(x)
    my = sum(y) / len(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx > 0 and dy > 0 else 0.0


def best_shift_corr(pairs_a, pairs_b):
    va = [0] * 100
    for p in pairs_a:
        va[p] += 1
    best = (-1.0, "")
    for rev in (False, True):
        for da in range(10):
            for db in range(10):
                vb = [0] * 100
                for p in pairs_b:
                    r, c = (p // 10 + da) % 10, (p % 10 + db) % 10
                    vb[c * 10 + r if rev else r * 10 + c] += 1
                cc = pearson(va, vb)
                if cc > best[0]:
                    best = (cc, f"{'R' if rev else 'N'}+{da}{db}")
    return best


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "cat12225_verified.json")
    emb_data = json.loads(_decompress(EMBEDDED_JSON_B64).decode("utf-8"))
    if os.path.isfile(jpath):
        with open(jpath, "r", encoding="utf-8") as f:
            data = json.load(f)
        assert data == emb_data, "Sibling cat12225_verified.json differs from embedded payload!"
        mode = "in-place (sibling cat12225_verified.json parity verified)"
    else:
        data = emb_data
        mode = "standalone (embedded fallback)"

    assert data["catalogue_id"] == 12225
    assert data["verdict"] == "UNSOLVED_STRUCTURAL_ANALYSIS"

    # 1. Verify Message (a) integrity & digest
    msg_a = data["messages"]["msg_a"]
    groups_a = msg_a["groups"]
    assert len(groups_a) == 127, f"Expected 127 groups, got {len(groups_a)}"
    assert all(len(g) == 5 and g.isdigit() for g in groups_a)
    assert groups_a[25] == "38946", "Group 26 visual check mismatch"
    assert groups_a[76] == "17141", "Group 77 visual check mismatch"
    s_a = "".join(groups_a)
    assert len(s_a) == 635
    digest = hashlib.sha256(s_a.encode("ascii")).hexdigest()
    assert digest == msg_a["sha256_digits"], "SHA-256 mismatch on Msg (a)"

    # 2. Verify Message (b) & p83 strip counts
    msg_b = data["messages"]["msg_b"]
    b1 = msg_b["part1_before_qrm"]
    b2 = msg_b["part2_after_qrm"]
    assert len(b1) == 32 and len(b2) == 18
    assert len(data["messages"]["p83_strip"]["groups"]) == 5

    # 3. Verify Phase-0 2-digit lock & Pair-Bigram IC with 2,000 reproducible shuffles
    p0 = [int(s_a[i : i + 2]) for i in range(0, len(s_a) - 1, 2)]
    p1 = [int(s_a[i : i + 2]) for i in range(1, len(s_a) - 1, 2)]
    assert len(p0) == 317 and len(set(p0)) == 83
    ic1_0 = pair_ic(p0)
    ic1_1 = pair_ic(p1)
    ic2_0 = bigram_ic(p0)
    assert abs(ic1_0 - 1.5893) < 0.001
    assert abs(ic1_1 - 1.0861) < 0.001
    assert abs(ic2_0 - 12.2564) < 0.001

    rng = random.Random(12225)
    digs = list(s_a)
    ge1 = 0
    max_sh1 = 0.0
    for _ in range(2000):
        rng.shuffle(digs)
        sp = [int(digs[i] + digs[i + 1]) for i in range(0, len(digs) - 1, 2)]
        v = pair_ic(sp)
        if v > max_sh1:
            max_sh1 = v
        if v >= ic1_0:
            ge1 += 1
    assert ge1 == 0, f"Unexpected digit-shuffle hit: {ge1}"

    p_sh = list(p0)
    ge2 = 0
    max_sh2 = 0.0
    for _ in range(2000):
        rng.shuffle(p_sh)
        v = bigram_ic(p_sh)
        if v > max_sh2:
            max_sh2 = v
        if v >= ic2_0:
            ge2 += 1
    assert ge2 == 0, f"Unexpected pair-shuffle hit: {ge2}"

    # 4. Verify 14 exact 3-pair repeats & gcd = 1 (Period = 1 proof)
    c3 = {}
    for i in range(len(p0) - 2):
        t = (p0[i], p0[i + 1], p0[i + 2])
        c3.setdefault(t, []).append(i)
    rep3 = {t: pos for t, pos in c3.items() if len(pos) >= 2}
    assert len(rep3) == 14, f"Expected 14 distinct 3-pair repeats, got {len(rep3)}"
    pos_145681 = rep3[(14, 56, 81)]
    assert pos_145681 == [49, 170, 219, 277]
    diffs = [pos_145681[i + 1] - pos_145681[i] for i in range(len(pos_145681) - 1)]
    g = math.gcd(*diffs)
    assert g == 1, f"Expected gcd=1, got {g}"

    # Verify 5-pair exact repeats
    c5 = {}
    for i in range(len(p0) - 4):
        t = tuple(p0[i : i + 5])
        c5.setdefault(t, []).append(i)
    rep5 = {t: pos for t, pos in c5.items() if len(pos) >= 2}
    assert (51, 56, 14, 56, 81) in rep5 and (63, 7, 16, 19, 47) in rep5

    # 5. Verify comparator null shift correlations (Msg B1, Cat #10630, nolx p. 48 Phase-0 & Phase-1)
    s_b1 = "".join(b1)
    pb1 = [int(s_b1[i : i + 2]) for i in range(0, len(s_b1) - 1, 2)]
    cc_b1, sh_b1 = best_shift_corr(p0, pb1)

    s_10630 = "".join(data["archival_comparators"]["cat10630_provenance_twin"]["clean_segments"]["seg3"])
    p_10630 = [int(s_10630[i : i + 2]) for i in range(0, len(s_10630) - 1, 2)]
    cc_10630, sh_10630 = best_shift_corr(p0, p_10630)

    s_nolx = "".join(data["archival_comparators"]["nolx_tehran_glossed_sister"]["p48_groups"])
    p_nolx0 = [int(s_nolx[i : i + 2]) for i in range(0, len(s_nolx) - 1, 2)]
    p_nolx1 = [int(s_nolx[i : i + 2]) for i in range(1, len(s_nolx) - 1, 2)]
    ic_nolx = pair_ic(p_nolx0)
    cc_nolx0, sh_nolx0 = best_shift_corr(p0, p_nolx0)
    cc_nolx1, sh_nolx1 = best_shift_corr(p0, p_nolx1)
    assert abs(ic_nolx - 1.8160) < 0.002
    assert abs(cc_nolx0 - 0.2378) < 0.001 and sh_nolx0 == "R+84"
    assert abs(cc_nolx1 - 0.2471) < 0.001 and sh_nolx1 == "R+46"

    print("Cat #12225 ('Kirkod') Standalone Structural Verification")
    print(f"  Mode   : {mode}")
    print(f"  Msg (a): {len(groups_a)} groups, {len(s_a)} digits, {len(p0)} pairs ({len(set(p0))} unique)")
    print(f"  SHA-256: {digest}")
    print(f"  Phase-0 Pair IC   : {ic1_0:.4f} vs Phase-1 {ic1_1:.4f} (2000 shuffles max={max_sh1:.4f}, ge={ge1}/2000)")
    print(f"  Phase-0 Bigram IC : {ic2_0:.4f} (2000 shuffles max={max_sh2:.4f}, ge={ge2}/2000)")
    print(f"  Exact repeats     : {len(rep3)} 3-pair repeats, {len(rep5)} 5-pair repeats; 14-56-81 at {pos_145681} (gcd={g})")
    print(f"  Comparator nulls  : B1={cc_b1:+.3f} ({sh_b1}), #10630={cc_10630:+.3f} ({sh_10630}), nolx48 Ph0={cc_nolx0:+.3f} ({sh_nolx0}) / Ph1={cc_nolx1:+.3f} ({sh_nolx1}, IC1={ic_nolx:.3f})")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
