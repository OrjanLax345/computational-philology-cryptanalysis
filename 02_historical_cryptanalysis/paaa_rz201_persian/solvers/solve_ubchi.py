"""Single columnar + ÜBCHI double transposition solver for ww1_shd_19150121_2200_ubchi."""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
DE4 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "de_4gram.json").read_text(encoding="utf-8"))
LOG4, FLOOR4 = DE4["log10_probs"], DE4["floor_log10_prob"]

# Exact transcript with ? preserving original positions (99 chars in part1, 119 in part2)
# Part 1: AGLGS [3]WF[3]? Wait: note says 'first three groups of part 1 are known only from small letters over dots' and CHI 99.
# With 5 chars per group: AGLGS (5) + ??WF? or ?WF?? (5) + 17*5 + 4 (SANO) = 99!
PART1_99 = "AGLGS??WF?SPEXABDNNLOEGVNELRNWRREXNRETUAEAANTMESFEXNZHGR?SNSXUVCRDRDOEC?UATUAEAUHOSDIXNRRCIAWAASANO"
PART2_119 = "KREUIXRTLNAGKXOMEINLENXGNA?AGI?AASVZETATCUUOVSOGGWEAENDKIASNHPTEWCEDMXCRNTARNDERNACUSDENRNWFNN?SNZSTYNRERUI?EREADIE?THU"
PART2_CLEAN = PART2_119.replace("?", "")


def score4(s: str) -> float:
    s = s.lower()
    tot = 0.0
    cnt = 0
    for i in range(len(s) - 3):
        g = s[i : i + 4]
        if "?" not in g:
            tot += LOG4.get(g, FLOOR4)
            cnt += 1
    return tot / cnt if cnt else -9.0


def col_c2p(n: int, w: int, perm: list[int], mode: str) -> list[int]:
    nrows = math.ceil(n / w)
    c2p = []
    if mode == "row_in_col_out":
        for col in perm:
            for row in range(nrows):
                pi = row * w + col
                if pi < n:
                    c2p.append(pi)
    elif mode == "col_in_row_out":
        grid = [[None] * w for _ in range(nrows)]
        pi = 0
        for col in range(w):
            for row in range(nrows):
                if pi < n:
                    grid[row][col] = pi
                    pi += 1
        for row in range(nrows):
            for col in perm:
                if grid[row][col] is not None:
                    c2p.append(grid[row][col])
    return c2p


def apply_c2p_dec(s: str, c2p: list[int]) -> str:
    out = [""] * len(s)
    for ci, pi in enumerate(c2p):
        out[pi] = s[ci]
    return "".join(out)


def main() -> None:
    print(f"PART1 len={len(PART1_99)}, PART2 len={len(PART2_119)}, PART2_CLEAN len={len(PART2_CLEAN)}")
    rng = random.Random(2026)

    # 1. Single columnar on PART2_119 and PART2_CLEAN across w=5..36
    for label, s in [("PART2_119", PART2_119), ("PART2_CLEAN", PART2_CLEAN)]:
        best = (-1e9, None, None, None, None)
        for w in range(5, 36):
            for mode in ("row_in_col_out", "col_in_row_out"):
                restarts = 6 if w <= 15 else 8
                steps = 3000 if w <= 15 else 5000
                for _ in range(restarts):
                    perm = list(range(w))
                    rng.shuffle(perm)
                    pt = apply_c2p_dec(s, col_c2p(len(s), w, perm, mode))
                    cur = score4(pt)
                    for st in range(steps):
                        temp = max(0.01, 0.25 * (1.0 - st / steps))
                        cand = list(perm)
                        a, b = rng.sample(range(w), 2)
                        cand[a], cand[b] = cand[b], cand[a]
                        pt2 = apply_c2p_dec(s, col_c2p(len(s), w, cand, mode))
                        sc2 = score4(pt2)
                        if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
                            perm, cur = cand, sc2
                            if sc2 > best[0]:
                                best = (sc2, w, mode, list(perm), pt2)
        print(f"Single-col best {label}: score4={best[0]:.3f} w={best[1]} {best[2]} perm={best[3]}")
        print(" ", best[4])

    # 2. ÜBCHI same-key double columnar on PART2_119 (w=5..15, nulls=0..8)
    print("\n=== Testing ÜBCHI same-key double columnar on PART2_119 ===")
    best_ub = (-1e9, None, None, None, None, None)
    for w in range(5, 16):
        for nulls in range(0, min(9, w)):
            for mode in ("row_in_col_out", "col_in_row_out"):
                n2 = len(PART2_119)
                n1 = n2 - nulls
                for _ in range(6):
                    perm = list(range(w))
                    rng.shuffle(perm)

                    def dec_ub(p):
                        c2p2 = col_c2p(n2, w, p, mode)
                        mid = apply_c2p_dec(PART2_119, c2p2)[:n1]
                        c2p1 = col_c2p(n1, w, p, mode)
                        return apply_c2p_dec(mid, c2p1)

                    pt = dec_ub(perm)
                    cur = score4(pt)
                    steps = 3000
                    for st in range(steps):
                        temp = max(0.01, 0.25 * (1.0 - st / steps))
                        cand = list(perm)
                        a, b = rng.sample(range(w), 2)
                        cand[a], cand[b] = cand[b], cand[a]
                        pt2 = dec_ub(cand)
                        sc2 = score4(pt2)
                        if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
                            perm, cur = cand, sc2
                            if sc2 > best_ub[0]:
                                best_ub = (sc2, w, nulls, mode, list(perm), pt2)
        print(f"w={w}: best so far {best_ub[0]:.3f} (w={best_ub[1]}, nulls={best_ub[2]}, {best_ub[3]}) -> {best_ub[5][:80]}")


if __name__ == "__main__":
    main()
