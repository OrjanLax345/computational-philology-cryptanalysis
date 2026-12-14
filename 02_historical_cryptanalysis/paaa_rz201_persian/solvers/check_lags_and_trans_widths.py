"""Check wide single-col, joint multi-part, lag scan with ?, and alternate transpositions."""

from __future__ import annotations

import json
import math
import random
import re
import unicodedata
from collections import Counter
from pathlib import Path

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
LOG2 = {k: math.log10(v / BG_TOT) for k, v in BG_CNT.items()}
FLOOR2 = math.log10(0.01 / BG_TOT)


def score4(s: str) -> float:
    s = s.lower()
    tot, cnt = 0.0, 0
    for i in range(len(s) - 3):
        g = s[i : i + 4]
        if "?" not in g:
            tot += LOG4.get(g, FLOOR4)
            cnt += 1
    return tot / cnt if cnt else -9.0


def lag_scan_q(s: str, max_lag: int = 50) -> list[tuple[int, str, float]]:
    s = s.lower()
    n = len(s)
    rng = random.Random(123)
    shuf = []
    pairs_valid = [i for i in range(n - 1) if s[i] != "?" and s[i + 1] != "?"]
    arr = [c for c in s if c != "?"]
    for _ in range(100):
        rng.shuffle(arr)
        shuf.append(sum(LOG2.get(arr[i] + arr[i + 1], FLOOR2) for i in range(len(arr) - 1)) / (len(arr) - 1))
    mu = sum(shuf) / len(shuf)
    sd = math.sqrt(sum((x - mu) ** 2 for x in shuf) / (len(shuf) - 1))

    peaks = []
    for lag in range(1, min(max_lag + 1, n // 2)):
        idx = [i for i in range(n - lag) if s[i] != "?" and s[i + lag] != "?"]
        if len(idx) < 20:
            continue
        fwd = sum(LOG2.get(s[i] + s[i + lag], FLOOR2) for i in idx) / len(idx)
        rev = sum(LOG2.get(s[i + lag] + s[i], FLOOR2) for i in idx) / len(idx)
        zf = (fwd - mu) / sd
        zr = (rev - mu) / sd
        if zf >= 3.0:
            peaks.append((lag, "fwd", round(zf, 2)))
        if zr >= 3.0:
            peaks.append((lag, "rev", round(zr, 2)))
    peaks.sort(key=lambda x: -x[2])
    return peaks[:8]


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


def dec_c2p(s: str, c2p: list[int]) -> str:
    out = [""] * len(s)
    for ci, pi in enumerate(c2p):
        out[pi] = s[ci]
    return "".join(out)


def main() -> None:
    part2_119 = "KREUIXRTLNAGKXOMEINLENXGNA?AGI?AASVZETATCUUOVSOGGWEAENDKIASNHPTEWCEDMXCRNTARNDERNACUSDENRNWFNN?SNZSTYNRERUI?EREADIE?THU"
    print("PART2_119 lag scan:", lag_scan_q(part2_119, 50))

    # Check 19141218_2015 part2_with_gnn wide widths w=4..35
    p2_gnn = "GNNBWEZAHIGATANIXKXMABCTCSXXBXOEWIEZMXNRRXEAUOHWVOSNDNUOXENEEICMOLKXIBRAECKWARELHNGNGKRTEXXIKRETOTSRXUXIIEXREWTEREIVLWRUAYKSXZNVXXESXRSRSDDGUIG"
    rng = random.Random(99)
    best = (-1e9, None, None, None, None)
    for w in range(4, 36):
        for mode in ("row_in_col_out", "col_in_row_out"):
            for _ in range(4):
                perm = list(range(w))
                rng.shuffle(perm)
                cur = score4(dec_c2p(p2_gnn, col_c2p(len(p2_gnn), w, perm, mode)))
                for st in range(2500):
                    temp = max(0.01, 0.25 * (1.0 - st / 2500))
                    cand = list(perm)
                    a, b = rng.sample(range(w), 2)
                    cand[a], cand[b] = cand[b], cand[a]
                    pt2 = dec_c2p(p2_gnn, col_c2p(len(p2_gnn), w, cand, mode))
                    sc2 = score4(pt2)
                    if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
                        perm, cur = cand, sc2
                        if sc2 > best[0]:
                            best = (sc2, w, mode, list(perm), pt2)
    print(f"2015_p2_gnn single-col best: {best[0]:.3f} w={best[1]} {best[2]} -> {best[4]}")

    # Joint 5-part single columnar for 19141221_2237
    parts_2237 = [
        "KSNEACVNHZOAMIXCFWXEOSXZJXMCATXZASRRZCDNNHHKEXCWGAFZEEDXORNZSTNNUIXTXHVATH",
        "WMIKUAEWXEICIMAXIHKRXTXRHXERDNIGHXDSERXTOBTRSHTMPCETXIXKEIR",
        "TRNERSHUSXUDFTEXAHZEURXHTAGKTXEXNXUSUUUXESEUNNXUTRDFTAFF",
        "SRWRPSAACRXRUKETHGUMEENRUUEEXNZXBUNXHEVUADEKAHHTNBTSKDXNPIRUXALTHXSIRMEDXX",
        "NRKNUICANNGEXHXXTXHTEKEIDLFMAUEFPUPHEMOTRTOGSLUHSWDRZMZNOXAFXVXSEOMXBWEOCOFODXSSANUAUTXREEMXRUBASHPGXERRERXRXUZXEXETTXSAAGDXTHOEIG",
    ]
    best_j = (-1e9, None, None, None, None)
    for w in range(5, 22):
        for mode in ("row_in_col_out", "col_in_row_out"):
            for _ in range(5):
                perm = list(range(w))
                rng.shuffle(perm)
                def sc_parts(p):
                    pts = [dec_c2p(pt, col_c2p(len(pt), w, p, mode)) for pt in parts_2237]
                    return sum(score4(x) * len(x) for x in pts) / sum(len(x) for x in pts), pts
                cur, _ = sc_parts(perm)
                for st in range(2500):
                    temp = max(0.01, 0.25 * (1.0 - st / 2500))
                    cand = list(perm)
                    a, b = rng.sample(range(w), 2)
                    cand[a], cand[b] = cand[b], cand[a]
                    sc2, pts2 = sc_parts(cand)
                    if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
                        perm, cur = cand, sc2
                        if sc2 > best_j[0]:
                            best_j = (sc2, w, mode, list(perm), pts2)
    print(f"2237 joint 5-part single-col best: {best_j[0]:.3f} w={best_j[1]} {best_j[2]}")
    for idx, p in enumerate(best_j[4]):
        print(f"  part{idx+1}: {p}")


if __name__ == "__main__":
    main()
