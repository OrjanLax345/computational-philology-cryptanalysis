"""Lasry-Kopal-Wacker IDP exhaustive w2=6..8 double-transposition check on WW1 targets."""

from __future__ import annotations

import itertools
import json
import math
import random
import re
import time
import unicodedata
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
DE4 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "de_4gram.json").read_text(encoding="utf-8"))
LOG4, FLOOR4 = DE4["log10_probs"], DE4["floor_log10_prob"]

RAW_DE = " ".join(
    (ROOT / "cache" / "corpora" / "raw" / fn).read_text(encoding="utf-8", errors="ignore")
    for fn in ("pg2407_de.txt", "pg5323_de.txt", "pg22367_de.txt")
).lower()
RAW_DE_AZ = re.sub(
    r"[^a-z]",
    "",
    "".join(c for c in unicodedata.normalize("NFKD", RAW_DE) if not unicodedata.combining(c)),
)
BG_CNT = Counter(RAW_DE_AZ[i : i + 2] for i in range(len(RAW_DE_AZ) - 1))
BG_TOT = sum(BG_CNT.values())
LOG2_MAT = np.full((27, 27), math.log10(0.01 / BG_TOT), dtype=np.float32)
for k, v in BG_CNT.items():
    a, b = ord(k[0]) - 97, ord(k[1]) - 97
    LOG2_MAT[a, b] = math.log10(v / BG_TOT)


def str_to_arr(s: str) -> np.ndarray:
    return np.array([26 if c == "?" else ord(c.lower()) - 97 for c in s], dtype=np.int32)


def score4(s: str) -> float:
    s = s.lower()
    tot, cnt = 0.0, 0
    for i in range(len(s) - 3):
        g = s[i : i + 4]
        if "?" not in g:
            tot += LOG4.get(g, FLOOR4)
            cnt += 1
    return tot / cnt if cnt else -9.0


def col_c2p(n: int, w: int, perm: tuple[int, ...] | list[int], mode: str = "row_in_col_out") -> list[int]:
    nrows = math.ceil(n / w)
    if mode == "row_in_col_out":
        return [row * w + col for col in perm for row in range(nrows) if row * w + col < n]
    grid = [[None] * w for _ in range(nrows)]
    pi = 0
    for col in range(w):
        for row in range(nrows):
            if pi < n:
                grid[row][col] = pi
                pi += 1
    return [grid[row][col] for row in range(nrows) for col in perm if grid[row][col] is not None]


def dec_c2p(s: str, c2p: list[int]) -> str:
    out = [""] * len(s)
    for ci, pi in enumerate(c2p):
        out[pi] = s[ci]
    return "".join(out)


def idp_score_columns(mid_arr: np.ndarray, w1: int) -> float:
    # Undo w2 leaves `mid_arr` = column readout of rectangle of width w1.
    # Split `mid_arr` into w1 columns (each of length L or L-1) and score best-partner bigram pairing!
    n = len(mid_arr)
    q, rem = divmod(n, w1)
    if q < 6:
        return -99.0
    # Use upper-bound length `q` for fast vectorized column comparison
    # Slice first `q` chars of each column (assume regular or slightly irregular; first rem cols have q+1)
    # Build (w1, q) matrix ignoring last extra char if irregular
    cols = []
    pos = 0
    for c in range(w1):
        clen = q + 1 if c < rem else q
        cols.append(mid_arr[pos : pos + q])
        pos += clen
    M = np.stack(cols, axis=0)  # (w1, q)
    # Pairwise score S[i, j] = mean LOG2_MAT[M[i], M[j]]
    S = LOG2_MAT[M[:, None, :], M[None, :, :]].mean(axis=2)  # (w1, w1)
    np.fill_diagonal(S, -99.0)
    return float(S.max(axis=1).mean())


def anneal_k1(mid: str, w1: int) -> tuple[float, list[int], str]:
    rng = random.Random(42)
    n = len(mid)
    perm = list(range(w1))
    rng.shuffle(perm)
    pt = dec_c2p(mid, col_c2p(n, w1, perm))
    cur = score4(pt)
    best = (cur, list(perm), pt)
    for st in range(3000):
        temp = max(0.01, 0.25 * (1.0 - st / 3000))
        cand = list(perm)
        a, b = rng.sample(range(w1), 2)
        cand[a], cand[b] = cand[b], cand[a]
        pt2 = dec_c2p(mid, col_c2p(n, w1, cand))
        sc2 = score4(pt2)
        if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
            perm, cur = cand, sc2
            if sc2 > best[0]:
                best = (sc2, list(perm), pt2)
    return best


def test_target(name: str, ct: str, w2_list=(6, 7), w1_list=range(6, 16)) -> None:
    t0 = time.time()
    n = len(ct)
    arr = str_to_arr(ct)
    best_overall = (-99.0, None, None, None, "")
    for w2 in w2_list:
        nrows2 = math.ceil(n / w2)
        # Precompute col slices in ct for each column 0..w2-1
        # When reading out cols in perm, col c has length nrows2 if c < n % w2 (or n%w2==0) else nrows2-1
        rem2 = n % w2 or w2
        # Actually, let's test regular/near-regular permutation quickly:
        # For a given perm of 0..w2-1, compute inverse c2p
        top_cands = []
        for perm in itertools.permutations(range(w2)):
            c2p = [row * w2 + col for col in perm for row in range(nrows2) if row * w2 + col < n]
            mid_arr = np.empty(n, dtype=np.int32)
            mid_arr[c2p] = arr
            # Test best w1
            best_idp = -99.0
            best_w1 = 0
            for w1 in w1_list:
                sc = idp_score_columns(mid_arr, w1)
                if sc > best_idp:
                    best_idp, best_w1 = sc, w1
            if len(top_cands) < 10 or best_idp > top_cands[-1][0]:
                top_cands.append((best_idp, w1 if best_w1 == 0 else best_w1, perm))
                top_cands.sort(key=lambda x: -x[0])
                top_cands = top_cands[:10]

        for idp_sc, bw1, perm in top_cands[:5]:
            mid = dec_c2p(ct, col_c2p(n, w2, perm))
            for w1 in range(max(6, bw1 - 1), min(18, bw1 + 2)):
                sc4, p1, pt = anneal_k1(mid, w1)
                if sc4 > best_overall[0]:
                    best_overall = (sc4, (w1, w2), p1, perm, pt)
    print(f"[{name}] n={n} elapsed={time.time()-t0:.1f}s best_mean4={best_overall[0]:.4f} w={best_overall[1]} | {best_overall[4][:100]}")


def main() -> None:
    ct_2237 = "KSNEACVNHZOAMIXCFWXEOSXZJXMCATXZASRRZCDNNHHKEXCWGAFZEEDXORNZSTNNUIXTXHVATHWMIKUAEWXEICIMAXIHKRXTXRHXERDNIGHXDSERXTOBTRSHTMPCETXIXKEIRTRNERSHUSXUDFTEXAHZEURXHTAGKTXEXNXUSUUUXESEUNNXUTRDFTAFFSRWRPSAACRXRUKETHGUMEENRUUEEXNZXBUNXHEVUADEKAHHTNBTSKDXNPIRUXALTHXSIRMEDXXNRKNUICANNGEXHXXTXHTEKEIDLFMAUEFPUPHEMOTRTOGSLUHSWDRZMZNOXAFXVXSEOMXBWEOCOFODXSSANUAUTXREEMXRUBASHPGXERRERXRXUZXEXETTXSAAGDXTHOEIG"
    ct_0521 = "SRTAWRIZZOLGIXONIKXUAMTENINOEZZAIZEXSXXLUEDEKTANWEEHIWNTWBEEIBXDTWOZESINNFTSLXLXRXGXTZNNNYGINXHEEEKREITKNDXSAKDEALNXNLCCNUGLXXSESUTXEEUUWINXSKTIIIFSLTXAGNNNZEEZBDDINRHITKZLDENEERGLXGSEXTBRBXVVVXMKCFKXIAUEISMHNETOAHRERARINBMAYXEXODPXE"
    ct_2200_p2 = "KREUIXRTLNAGKXOMEINLENXGNA?AGI?AASVZETATCUUOVSOGGWEAENDKIASNHPTEWCEDMXCRNTARNDERNACUSDENRNWFNN?SNZSTYNRERUI?EREADIE?THU"
    test_target("ww1_2237", ct_2237, w2_list=(6, 7), w1_list=range(6, 20))
    test_target("ww1_0521", ct_0521, w2_list=(6, 7), w1_list=range(6, 16))
    test_target("ww1_2200_p2", ct_2200_p2, w2_list=(6, 7), w1_list=range(6, 14))


if __name__ == "__main__":
    main()
