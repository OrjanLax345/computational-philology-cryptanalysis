"""Structural & lag/route/single-columnar scan on the 5 WW1 transposition targets."""

from __future__ import annotations

import json
import math
import random
import re
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
DE4 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "de_4gram.json").read_text(encoding="utf-8"))
DE3 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "de_3gram.json").read_text(encoding="utf-8"))
LOG4 = DE4["log10_probs"]
FLOOR4 = DE4["floor_log10_prob"]
LOG3 = DE3["log10_probs"]
FLOOR3 = DE3["floor_log10_prob"]

# Build exact German 2-gram log10 probs from raw corpus
RAW_DE = ""
for fn in ("pg2407_de.txt", "pg5323_de.txt", "pg22367_de.txt"):
    RAW_DE += (ROOT / "cache" / "corpora" / "raw" / fn).read_text(encoding="utf-8", errors="ignore") + " "
import unicodedata
RAW_DE_AZ = re.sub(
    r"[^a-z]",
    "",
    "".join(c for c in unicodedata.normalize("NFKD", RAW_DE.lower()) if not unicodedata.combining(c)),
)
BG_CNT = Counter(RAW_DE_AZ[i : i + 2] for i in range(len(RAW_DE_AZ) - 1))
BG_TOT = sum(BG_CNT.values())
LOG2 = {k: math.log10(v / BG_TOT) for k, v in BG_CNT.items()}
FLOOR2 = math.log10(0.01 / BG_TOT)

# Exact clean transcripts from ww1_raw HTML (excluding headers/part numbers/footnotes)
MESSAGES = {
    "ww1_shd_19141218_2109": {
        "full": "TMDUGXAGKUFXISCSIEHOHKRXNAREIUNWGNAKAAWTSNTRIFXEXENBXEITDEAVWETNXALZXUXHIEZSUGRCHHNNSXAFLCKUNUHXMHPNEATRNAUVATAGCCVVVENUEOXXRHTHEWNUUSLXXHURSAXXHICDSEBHTEHSEZXSSCXDEHCRRURLRSR",
    },
    "ww1_shd_19141218_2015": {
        "part1": "AXKDAWFILANDOGTEJRIXIPZOCUHINHXMCXXBWEZA",
        "part2_with_gnn": "GNNBWEZAHIGATANIXKXMABCTCSXXBXOEWIEZMXNRRXEAUOHWVOSNDNUOXENEEICMOLKXIBRAECKWARELHNGNGKRTEXXIKRETOTSRXUXIIEXREWTEREIVLWRUAYKSXZNVXXESXRSRSDDGUIG",
        "part2_no_dup": "HIGATANIXKXMABCTCSXXBXOEWIEZMXNRRXEAUOHWVOSNDNUOXENEEICMOLKXIBRAECKWARELHNGNGKRTEXXIKRETOTSRXUXIIEXREWTEREIVLWRUAYKSXZNVXXESXRSRSDDGUIG",
    },
    "ww1_shd_19141221_0521": {
        "clean": "SRTAWRIZZOLGIXONIKXUAMTENINOEZZAIZEXSXXLUEDEKTANWEEHIWNTWBEEIBXDTWOZESINNFTSLXLXRXGXTZNNNYGINXHEEEKREITKNDXSAKDEALNXNLCCNUGLXXSESUTXEEUUWINXSKTIIIFSLTXAGNNNZEEZBDDINRHITKZLDENEERGLXGSEXTBRBXVVVXMKCFKXIAUEISMHNETOAHRERARINBMAYXEXODPXE",
    },
    "ww1_shd_19141221_2237": {
        "part1": "KSNEACVNHZOAMIXCFWXEOSXZJXMCATXZASRRZCDNNHHKEXCWGAFZEEDXORNZSTNNUIXTXHVATH",
        "part2": "WMIKUAEWXEICIMAXIHKRXTXRHXERDNIGHXDSERXTOBTRSHTMPCETXIXKEIR",
        "part3": "TRNERSHUSXUDFTEXAHZEURXHTAGKTXEXNXUSUUUXESEUNNXUTRDFTAFF",
        "part4": "SRWRPSAACRXRUKETHGUMEENRUUEEXNZXBUNXHEVUADEKAHHTNBTSKDXNPIRUXALTHXSIRMEDXX",
        "part5": "NRKNUICANNGEXHXXTXHTEKEIDLFMAUEFPUPHEMOTRTOGSLUHSWDRZMZNOXAFXVXSEOMXBWEOCOFODXSSANUAUTXREEMXRUBASHPGXERRERXRXUZXEXETTXSAAGDXTHOEIG",
    },
    "ww1_shd_19150121_2200_ubchi": {
        "part1_clean": "AGLGSWFSPEXABDNNLOEGVNELRNWRREXNRETUAEAANTMESFEXNZHGRSNSXUVCRDRDOECUATUAEAUHOSDIXNRRCIAWAASANO",
        "part2_clean": "KREUIXRTLNAGKXOMEINLENXGNAAGIAASVZETATCUUOVSOGGWEAENDKIASNHPTEWCEDMXCRNTARNDERNACUSDENRNWFNNSNZSTYNRERUIEREADIETHU",
    },
}


def score4(s: str) -> float:
    s = s.lower()
    if len(s) < 4:
        return -9.0
    return sum(LOG4.get(s[i : i + 4], FLOOR4) for i in range(len(s) - 3)) / (len(s) - 3)


def lag_scan(s: str, max_lag: int = 40) -> list[tuple[int, str, float]]:
    s = s.lower()
    n = len(s)
    # Shuffle baseline
    rng = random.Random(123)
    arr = list(s)
    shuf_scores = []
    for _ in range(100):
        rng.shuffle(arr)
        shuf_scores.append(sum(LOG2.get(arr[i] + arr[i + 1], FLOOR2) for i in range(n - 1)) / (n - 1))
    mu = sum(shuf_scores) / len(shuf_scores)
    sd = math.sqrt(sum((x - mu) ** 2 for x in shuf_scores) / (len(shuf_scores) - 1))

    peaks = []
    for lag in range(1, min(max_lag + 1, n // 2)):
        fwd = sum(LOG2.get(s[i] + s[i + lag], FLOOR2) for i in range(n - lag)) / (n - lag)
        rev = sum(LOG2.get(s[i + lag] + s[i], FLOOR2) for i in range(n - lag)) / (n - lag)
        zf = (fwd - mu) / sd
        zr = (rev - mu) / sd
        if zf >= 3.0:
            peaks.append((lag, "fwd", round(zf, 2)))
        if zr >= 3.0:
            peaks.append((lag, "rev", round(zr, 2)))
    peaks.sort(key=lambda x: -x[2])
    return peaks[:8]


def anneal_single_col(s: str, w: int, mode: str = "row_in_col_out", restarts: int = 8, steps: int = 5000) -> tuple[float, list[int], str]:
    n = len(s)
    nrows = math.ceil(n / w)
    rng = random.Random(42 + w)

    def decode(perm):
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
        out = [""] * n
        for ci, pi in enumerate(c2p):
            out[pi] = s[ci]
        return "".join(out)

    best_sc = -1e9
    best_perm = list(range(w))
    best_pt = ""
    for _ in range(restarts):
        perm = list(range(w))
        rng.shuffle(perm)
        pt = decode(perm)
        cur_sc = score4(pt)
        for st in range(steps):
            temp = max(0.01, 0.25 * (1.0 - st / steps))
            cand = list(perm)
            if rng.random() < 0.7:
                a, b = rng.sample(range(w), 2)
                cand[a], cand[b] = cand[b], cand[a]
            else:
                # slide block
                a, b = sorted(rng.sample(range(w), 2))
                seg = cand[a:b]
                del cand[a:b]
                ins = rng.randrange(len(cand) + 1)
                cand[ins:ins] = seg
            pt2 = decode(cand)
            sc2 = score4(pt2)
            if sc2 >= cur_sc or rng.random() < math.exp((sc2 - cur_sc) / temp):
                perm = cand
                cur_sc = sc2
                if sc2 > best_sc:
                    best_sc = sc2
                    best_perm = list(perm)
                    best_pt = pt2
    return best_sc, best_perm, best_pt


def main() -> None:
    for mid, parts in MESSAGES.items():
        print(f"\n================ {mid} ================")
        for pname, s in parts.items():
            print(f"  [{pname}] len={len(s)}, lag_peaks={lag_scan(s)}")
        # Also test full concatenated
        if len(parts) > 1 and "part1" in parts:
            full = "".join(v for k, v in parts.items() if k.startswith("part") and "no_dup" not in k)
            print(f"  [CONCAT] len={len(full)}, lag_peaks={lag_scan(full)}")

    # Quick single columnar check on ww1_shd_19141218_2109 and others
    for mid, s in [
        ("2109_full", MESSAGES["ww1_shd_19141218_2109"]["full"]),
        ("2015_nodup", MESSAGES["ww1_shd_19141218_2015"]["part1"] + MESSAGES["ww1_shd_19141218_2015"]["part2_no_dup"]),
        ("0521_clean", MESSAGES["ww1_shd_19141221_0521"]["clean"]),
        ("2237_p5", MESSAGES["ww1_shd_19141221_2237"]["part5"]),
    ]:
        best_overall = (-1e9, None, None, None)
        for w in range(6, 17):
            for mode in ("row_in_col_out", "col_in_row_out"):
                sc, perm, pt = anneal_single_col(s, w, mode=mode, restarts=4, steps=3000)
                if sc > best_overall[0]:
                    best_overall = (sc, w, mode, perm, pt)
        print(f"\nSingle-col best for {mid}: score4={best_overall[0]:.3f} w={best_overall[1]} {best_overall[2]} perm={best_overall[3]}")
        print(" ", best_overall[4][:150])


if __name__ == "__main__":
    main()
