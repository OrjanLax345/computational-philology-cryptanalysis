"""Hill-climbing / SA solver for ww1_shd_19150207_no889 (period-5 arbitrary & Quagmire III)."""

from __future__ import annotations

import json
import math
import random
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
NGRAM_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_4gram.json"
NGRAM3_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_3gram.json"
WORDLIST_PATH = ROOT / "cache" / "corpora" / "wordlists" / "de_words.txt"

GROUPS = (
    "OAUÜK IJF?F BIGQK WRHER OÄAKN IPNVF XKBHN QQI?I BRWEH "
    "SRTXA QEEUJ PCKH? XJVJV BYXUS BIGIL ?M?UR JÄTYN RMEJH "
    "KGNZ? XYKDU FOFJW QPADÜ QEAQQ HUTPZ QÄJYH OFÖQM PTRJW "
    "PGÖ?U BRNZO BETGA EENYP M?ELV OTVTW […]?F QAGQV CKÖLF "
    "QÄÖEN QQI?? BRWEH […]ON FMN?N ?GZKG ?PÖFY BNN[..] […]XV "
    "IÄAQD QPTRS XEAVB QPGVS EASYJ IIHQF QAGÜN CLU?V QASBE "
    "QPNQX BWIDA HERÄS TATÄW ÜNSE? CCK?F QAGQS KLLFC BNFMA "
    "?RTIV PTFJS XSGJN AEFQG QBHVN ÖIGPA IUÖNR KNGÄÄ NCTRR "
    "XPPIE BGOHN JÖXBE OFDHQ QÄIEN TÜGGV [..]ÄIN IÜGGV KÄNQW"
).split()

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ"
ALPHA_LOW = ALPHA.lower()


def expand_groups(groups: list[str], ellipsis_len: int = 3) -> list[str]:
    tokens: list[str] = []
    for g in groups:
        i = 0
        while i < len(g):
            if g[i : i + 3] == "[…]":
                tokens.extend(["?"] * ellipsis_len)
                i += 3
            elif g[i : i + 4] == "[..]":
                tokens.extend(["?"] * 2)
                i += 4
            else:
                tokens.append(g[i])
                i += 1
    return tokens


def main() -> None:
    with open(NGRAM_PATH, encoding="utf-8") as f:
        d4 = json.load(f)
    log4 = d4["log10_probs"]
    floor4 = d4["floor_log10_prob"]

    with open(NGRAM3_PATH, encoding="utf-8") as f:
        d3 = json.load(f)
    log3 = d3["log10_probs"]
    floor3 = d3["floor_log10_prob"]

    tokens = expand_groups(GROUPS, 3)
    N = len(tokens)
    # Build contiguous valid 4-gram and 3-gram positions
    pos4 = [i for i in range(N - 3) if "?" not in tokens[i : i + 4]]
    pos3 = [i for i in range(N - 2) if "?" not in tokens[i : i + 3]]

    # Pre-encode tokens as indices or -1 for '?'
    c_idx = {c: i for i, c in enumerate(ALPHA)}
    tok_ids = [-1 if t == "?" else c_idx[t] for t in tokens]
    cols = [i % 5 for i in range(N)]

    def score_maps(maps: list[list[str]]) -> float:
        pt = ["?" if tok_ids[i] == -1 else maps[cols[i]][tok_ids[i]] for i in range(N)]
        s4 = sum(log4.get(pt[i] + pt[i + 1] + pt[i + 2] + pt[i + 3], floor4) for i in pos4)
        s3 = sum(log3.get(pt[i] + pt[i + 1] + pt[i + 2], floor3) for i in pos3)
        return s4 / len(pos4) + 0.3 * (s3 / len(pos3))

    # First test Quagmire III / shifted mixed alphabet (one alphabet + 5 shifts)
    print("=== Testing Quagmire III (shared mixed alphabet + 5 shifts) ===")
    rng = random.Random(42)
    best_q3_score = -1e9
    best_q3 = None
    for restart in range(25):
        perm = list(ALPHA_LOW)
        rng.shuffle(perm)
        shifts = [rng.randrange(29) for _ in range(5)]

        def make_maps(p, sh):
            return [[p[(ci - s) % 29] for ci in range(29)] for s in sh]

        cur_score = score_maps(make_maps(perm, shifts))
        for step in range(8000):
            temp = max(0.005, 0.3 * (1.0 - step / 8000))
            if rng.random() < 0.7:
                a, b = rng.sample(range(29), 2)
                perm[a], perm[b] = perm[b], perm[a]
                ns = score_maps(make_maps(perm, shifts))
                if ns >= cur_score or rng.random() < math.exp((ns - cur_score) / temp):
                    cur_score = ns
                else:
                    perm[a], perm[b] = perm[b], perm[a]
            else:
                c = rng.randrange(5)
                old_s = shifts[c]
                shifts[c] = rng.randrange(29)
                ns = score_maps(make_maps(perm, shifts))
                if ns >= cur_score or rng.random() < math.exp((ns - cur_score) / temp):
                    cur_score = ns
                else:
                    shifts[c] = old_s
        if cur_score > best_q3_score:
            best_q3_score = cur_score
            best_q3 = (list(perm), list(shifts))
    perm, shifts = best_q3
    maps = [[perm[(ci - s) % 29] for ci in range(29)] for s in shifts]
    pt = "".join("?" if tok_ids[i] == -1 else maps[cols[i]][tok_ids[i]] for i in range(N))
    print(f"Best Quagmire III score: {best_q3_score:.4f}, shifts={shifts}, alpha={''.join(perm)}")
    print(" ", pt[:160])
    print(" ", pt[160:320])
    print(" ", pt[320:])

    # Second test: 5 independent column substitutions initialized by frequency
    print("\n=== Testing 5 independent column substitutions ===")
    de_freq_order = list("enisratdhulcgmobwfkzvüpäjöyqx")
    init_maps = []
    for col in range(5):
        cnt = Counter(tok_ids[i] for i in range(col, N, 5) if tok_ids[i] != -1)
        ranked = [ci for ci, _ in cnt.most_common()] + [ci for ci in range(29) if ci not in cnt]
        m = [""] * 29
        for r, ch in zip(ranked, de_freq_order):
            m[r] = ch
        init_maps.append(m)

    best_ind_score = -1e9
    best_ind_maps = None
    for restart in range(20):
        maps = [list(m) for m in init_maps]
        if restart > 0:
            for col in range(5):
                # light shuffle of lower-freq or full shuffle
                if restart % 2 == 1:
                    rng.shuffle(maps[col])
                else:
                    for _ in range(10):
                        a, b = rng.sample(range(29), 2)
                        maps[col][a], maps[col][b] = maps[col][b], maps[col][a]
        cur_score = score_maps(maps)
        for step in range(15000):
            temp = max(0.002, 0.25 * (1.0 - step / 15000))
            col = rng.randrange(5)
            a, b = rng.sample(range(29), 2)
            maps[col][a], maps[col][b] = maps[col][b], maps[col][a]
            ns = score_maps(maps)
            if ns >= cur_score or rng.random() < math.exp((ns - cur_score) / temp):
                cur_score = ns
            else:
                maps[col][a], maps[col][b] = maps[col][b], maps[col][a]
        if cur_score > best_ind_score:
            best_ind_score = cur_score
            best_ind_maps = [list(m) for m in maps]
    pt = "".join("?" if tok_ids[i] == -1 else best_ind_maps[cols[i]][tok_ids[i]] for i in range(N))
    print(f"Best 5-col independent score: {best_ind_score:.4f}")
    print(" ", pt[:160])
    print(" ", pt[160:320])
    print(" ", pt[320:])


if __name__ == "__main__":
    main()
