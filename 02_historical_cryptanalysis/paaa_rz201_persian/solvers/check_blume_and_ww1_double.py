"""Check alternate transposition families (disrupted, boustrophedon, Myszkowski, joint ÜBCHI) on blume & ww1."""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
ES4 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "es_4gram.json").read_text(encoding="utf-8"))
DE4 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "de_4gram.json").read_text(encoding="utf-8"))

CT1 = (ROOT / "cache" / "probes" / "shortlisted" / "blume_ct1_raw.txt").read_text(encoding="utf-8").strip()
CT2 = (ROOT / "cache" / "probes" / "shortlisted" / "blume_ct2_raw.txt").read_text(encoding="utf-8").strip()


def make_scorer(d):
    log4, floor4 = d["log10_probs"], d["floor_log10_prob"]
    def sc(s: str) -> float:
        s = s.lower()
        tot, cnt = 0.0, 0
        for i in range(len(s) - 3):
            g = s[i : i + 4]
            if "?" not in g:
                tot += log4.get(g, floor4)
                cnt += 1
        return tot / cnt if cnt else -9.0
    return sc


score_es = make_scorer(ES4)
score_de = make_scorer(DE4)


def disrupted_c2p(n: int, w: int, perm: list[int], mode: str = "tri") -> list[int]:
    # Disrupted columnar (triangular write: row r stops at col where perm[col] == r % w, then fills remaining!)
    # Classic German/Swiss disrupted columnar:
    # Fill rows stopping at the next key column in order (1, 2, ..., w), then fill remaining cells!
    inv_perm = [0] * w
    for order, col in enumerate(perm):
        inv_perm[col] = order
    nrows = math.ceil(n / w)
    # Build grid of plaintext indices
    grid = [[-1] * w for _ in range(nrows)]
    pi = 0
    # Phase 1: disrupted triangles
    r = 0
    k_step = 0
    while pi < n and r < nrows:
        stop_col = perm[k_step % w]
        for c in range(w):
            if pi >= n:
                break
            grid[r][c] = pi
            pi += 1
            if c == stop_col:
                break
        r += 1
        if r == nrows or (k_step % w == w - 1):
            k_step += 1
    # Actually standard disrupted: stop_col cycles through perm[0], perm[1], ..., or stops until row >= nrows, then fills empties!
    # Let's implement standard disrupted: for each key_col = perm[k], write row-by-row stopping at key_col, reset to top if hit bottom?
    # Simpler standard disrupted (2-pass): pass 1 writes rows stopping at perm[r % w], pass 2 fills remaining -1 cells row by row.
    grid = [[-1] * w for _ in range(nrows)]
    pi = 0
    for r in range(nrows):
        stop_col = perm[r % w]
        for c in range(w):
            if r * w + c >= n:
                break
            if pi < n:
                grid[r][c] = pi
                pi += 1
            if c == stop_col:
                break
    for r in range(nrows):
        for c in range(w):
            if r * w + c < n and grid[r][c] == -1 and pi < n:
                grid[r][c] = pi
                pi += 1
    c2p = []
    for col in perm:
        for r in range(nrows):
            if grid[r][col] != -1:
                c2p.append(grid[r][col])
    return c2p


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
    elif mode == "boustro_col_out":
        # Write in rows, read columns alternating down/up
        for idx_c, col in enumerate(perm):
            rows = range(nrows) if idx_c % 2 == 0 else range(nrows - 1, -1, -1)
            for row in rows:
                pi = row * w + col
                if pi < n:
                    c2p.append(pi)
    elif mode == "boustro_row_in":
        # Write boustrophedon in rows, read columns
        grid = [[None] * w for _ in range(nrows)]
        pi = 0
        for row in range(nrows):
            cols = range(w) if row % 2 == 0 else range(w - 1, -1, -1)
            for col in cols:
                if pi < n:
                    grid[row][col] = pi
                    pi += 1
        for col in perm:
            for row in range(nrows):
                if grid[row][col] is not None:
                    c2p.append(grid[row][col])
    return c2p


def dec_c2p(s: str, c2p: list[int]) -> str:
    out = [""] * len(s)
    for ci, pi in enumerate(c2p):
        out[pi] = s[ci]
    return "".join(out)


def main() -> None:
    rng = random.Random(2026)

    # 1. Check blume_ct1 disrupted columnar & boustrophedon (w=6..24)
    print("=== Checking blume_ct1 disrupted & boustrophedon (w=6..24) ===")
    for mode in ("disrupted", "boustro_col_out", "boustro_row_in"):
        best = (-1e9, None, "")
        for w in range(6, 25):
            for _ in range(4):
                perm = list(range(w))
                rng.shuffle(perm)
                def eval_p(p):
                    c2p = disrupted_c2p(len(CT1), w, p) if mode == "disrupted" else col_c2p(len(CT1), w, p, mode)
                    pt = dec_c2p(CT1, c2p)
                    return score_es(pt), pt
                cur, _ = eval_p(perm)
                for st in range(2500):
                    temp = max(0.01, 0.25 * (1.0 - st / 2500))
                    cand = list(perm)
                    a, b = rng.sample(range(w), 2)
                    cand[a], cand[b] = cand[b], cand[a]
                    sc2, pt2 = eval_p(cand)
                    if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
                        perm, cur = cand, sc2
                        if sc2 > best[0]:
                            best = (sc2, w, pt2)
        print(f"  {mode}: best={best[0]:.3f} w={best[1]} | {best[2][:100]}")

    # 2. Check WW1 19150121_2200_ubchi JOINT PART1_99 + PART2_119 same-key ÜBCHI (w=6..14)
    p1 = "AGLGS??WF?SPEXABDNNLOEGVNELRNWRREXNRETUAEAANTMESFEXNZHGR?SNSXUVCRDRDOEC?UATUAEAUHOSDIXNRRCIAWAASANO"
    p2 = "KREUIXRTLNAGKXOMEINLENXGNA?AGI?AASVZETATCUUOVSOGGWEAENDKIASNHPTEWCEDMXCRNTARNDERNACUSDENRNWFNN?SNZSTYNRERUI?EREADIE?THU"
    print("\n=== Checking joint PART1+PART2 ÜBCHI on ww1_shd_19150121_2200_ubchi (w=6..14) ===")
    best_ub = (-1e9, None, None, None, "", "")
    for w in range(6, 15):
        for nulls in range(0, 7):
            for mode in ("row_in_col_out", "col_in_row_out"):
                for _ in range(5):
                    perm = list(range(w))
                    rng.shuffle(perm)
                    def eval_ub(p):
                        pts = []
                        for s in (p1, p2):
                            n2 = len(s)
                            n1 = n2 - nulls
                            mid = dec_c2p(s, col_c2p(n2, w, p, mode))[:n1]
                            pts.append(dec_c2p(mid, col_c2p(n1, w, p, mode)))
                        sc = (score_de(pts[0]) * len(pts[0]) + score_de(pts[1]) * len(pts[1])) / (len(pts[0]) + len(pts[1]))
                        return sc, pts[0], pts[1]
                    cur, _, _ = eval_ub(perm)
                    for st in range(3000):
                        temp = max(0.01, 0.25 * (1.0 - st / 3000))
                        cand = list(perm)
                        a, b = rng.sample(range(w), 2)
                        cand[a], cand[b] = cand[b], cand[a]
                        sc2, pt1, pt2 = eval_ub(cand)
                        if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
                            perm, cur = cand, sc2
                            if sc2 > best_ub[0]:
                                best_ub = (sc2, w, nulls, mode, pt1, pt2)
        print(f"  w={w}: best={best_ub[0]:.3f} (w={best_ub[1]} nulls={best_ub[2]} {best_ub[3]}) | p2={best_ub[5][:80]}")

    # 3. Check WW1 19141221_2237 JOINT 5-part ÜBCHI (w=6..14)
    parts_2237 = [
        "KSNEACVNHZOAMIXCFWXEOSXZJXMCATXZASRRZCDNNHHKEXCWGAFZEEDXORNZSTNNUIXTXHVATH",
        "WMIKUAEWXEICIMAXIHKRXTXRHXERDNIGHXDSERXTOBTRSHTMPCETXIXKEIR",
        "TRNERSHUSXUDFTEXAHZEURXHTAGKTXEXNXUSUUUXESEUNNXUTRDFTAFF",
        "SRWRPSAACRXRUKETHGUMEENRUUEEXNZXBUNXHEVUADEKAHHTNBTSKDXNPIRUXALTHXSIRMEDXX",
        "NRKNUICANNGEXHXXTXHTEKEIDLFMAUEFPUPHEMOTRTOGSLUHSWDRZMZNOXAFXVXSEOMXBWEOCOFODXSSANUAUTXREEMXRUBASHPGXERRERXRXUZXEXETTXSAAGDXTHOEIG",
    ]
    print("\n=== Checking joint 5-part ÜBCHI on ww1_shd_19141221_2237 (w=6..14) ===")
    best_2237 = (-1e9, None, None, None, [])
    for w in range(6, 15):
        for nulls in range(0, 6):
            for mode in ("row_in_col_out", "col_in_row_out"):
                for _ in range(4):
                    perm = list(range(w))
                    rng.shuffle(perm)
                    def eval_2237(p):
                        pts = []
                        for s in parts_2237:
                            n2 = len(s)
                            n1 = n2 - nulls
                            mid = dec_c2p(s, col_c2p(n2, w, p, mode))[:n1]
                            pts.append(dec_c2p(mid, col_c2p(n1, w, p, mode)))
                        sc = sum(score_de(x) * len(x) for x in pts) / sum(len(x) for x in pts)
                        return sc, pts
                    cur, _ = eval_2237(perm)
                    for st in range(2500):
                        temp = max(0.01, 0.25 * (1.0 - st / 2500))
                        cand = list(perm)
                        a, b = rng.sample(range(w), 2)
                        cand[a], cand[b] = cand[b], cand[a]
                        sc2, pts2 = eval_2237(cand)
                        if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
                            perm, cur = cand, sc2
                            if sc2 > best_2237[0]:
                                best_2237 = (sc2, w, nulls, mode, pts2)
        print(f"  w={w}: best={best_2237[0]:.3f} (w={best_2237[1]} nulls={best_2237[2]} {best_2237[3]}) | p5={best_2237[4][-1][:80]}")


if __name__ == "__main__":
    main()
