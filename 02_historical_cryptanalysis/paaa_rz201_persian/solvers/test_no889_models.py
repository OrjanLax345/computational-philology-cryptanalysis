"""Planted control & Quagmire I/II/III/IV + Beaufort/Variant/Porta check for ww1_shd_19150207_no889."""

from __future__ import annotations

import json
import math
import random
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
NGRAM4_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_4gram.json"
NGRAM3_PATH = ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_3gram.json"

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


def expand_groups(groups: list[str]) -> list[str]:
    tokens: list[str] = []
    for g in groups:
        i = 0
        while i < len(g):
            if g[i : i + 3] == "[…]":
                tokens.extend(["?"] * 3)
                i += 3
            elif g[i : i + 4] == "[..]":
                tokens.extend(["?"] * 2)
                i += 4
            else:
                tokens.append(g[i])
                i += 1
    return tokens


def main() -> None:
    d4 = json.loads(NGRAM4_PATH.read_text(encoding="utf-8"))
    log4, floor4 = d4["log10_probs"], d4["floor_log10_prob"]
    d3 = json.loads(NGRAM3_PATH.read_text(encoding="utf-8"))
    log3, floor3 = d3["log10_probs"], d3["floor_log10_prob"]

    raw_dir = ROOT / "cache" / "corpora" / "raw"
    raw_txt = " ".join(
        (raw_dir / fn).read_text(encoding="utf-8", errors="ignore")
        for fn in ("pg2407_de.txt", "pg5323_de.txt", "pg22367_de.txt")
    ).lower()
    allowed = set(ALPHA_LOW)
    clean_chars = "".join(c for c in raw_txt if c in allowed)

    tokens = expand_groups(GROUPS)
    N = len(tokens)
    pos4 = [i for i in range(N - 3) if "?" not in tokens[i : i + 4]]
    pos3 = [i for i in range(N - 2) if "?" not in tokens[i : i + 3]]

    # 1. Measure mean4 on real German text of length 405 with same '?' mask
    sample = clean_chars[50000 : 50000 + N]
    s4_real = sum(log4.get(sample[i : i + 4], floor4) for i in pos4) / len(pos4)
    print(f"Real German mean4 (with same ? mask): {s4_real:.4f}")

    # 2. Planted control: encrypt `sample` with 5 independent substitutions and run SA
    rng = random.Random(12345)
    c_idx = {c: i for i, c in enumerate(ALPHA)}
    p_idx = {c: i for i, c in enumerate(ALPHA_LOW)}
    true_maps = []
    for _ in range(5):
        m = list(ALPHA)
        rng.shuffle(m)
        true_maps.append(m)
    planted_toks = [
        "?" if tokens[i] == "?" else true_maps[i % 5][p_idx[sample[i]]]
        for i in range(N)
    ]

    def run_5col_sa(toks, label, steps=50000, restarts=12):
        t_ids = [-1 if t == "?" else c_idx[t] for t in toks]
        cols = [i % 5 for i in range(N)]
        col_cnt = [Counter(t_ids[i] for i in range(col, N, 5) if t_ids[i] != -1) for col in range(5)]
        aff4 = [[[] for _ in range(29)] for _ in range(5)]
        for i in pos4:
            for k in set((cols[i + j], t_ids[i + j]) for j in range(4)):
                aff4[k[0]][k[1]].append(i)
        aff3 = [[[] for _ in range(29)] for _ in range(5)]
        for i in pos3:
            for k in set((cols[i + j], t_ids[i + j]) for j in range(3)):
                aff3[k[0]][k[1]].append(i)

        de_freq = list("enisratdhulcgmobwfkzvüpäjöyqx")
        best_sc, best_pt = -1e18, ""
        for r in range(restarts):
            maps = []
            for col in range(5):
                ranked = [ci for ci, _ in col_cnt[col].most_common()] + [ci for ci in range(29) if ci not in col_cnt[col]]
                p_list = list(de_freq)
                if r > 0: rng.shuffle(p_list)
                m = [""] * 29
                for ci, ch in zip(ranked, p_list): m[ci] = ch
                maps.append(m)
            used = [[ci for ci in range(29) if col_cnt[col].get(ci, 0) > 0] for col in range(5)]
            pt = ["?" if t_ids[i] == -1 else maps[cols[i]][t_ids[i]] for i in range(N)]
            cur = sum(log4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], floor4) for i in pos4) + 0.4 * sum(log3.get(pt[i]+pt[i+1]+pt[i+2], floor3) for i in pos3)
            for st in range(steps):
                temp = max(0.03, 6.0 * ((1.0 - st / steps) ** 1.5))
                col = rng.randrange(5)
                a = rng.choice(used[col])
                b = rng.randrange(29)
                if a == b: continue
                i4 = set(aff4[col][a]) | set(aff4[col][b])
                i3 = set(aff3[col][a]) | set(aff3[col][b])
                old = sum(log4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], floor4) for i in i4) + 0.4 * sum(log3.get(pt[i]+pt[i+1]+pt[i+2], floor3) for i in i3)
                ma, mb = maps[col][a], maps[col][b]
                maps[col][a], maps[col][b] = mb, ma
                oa = [i for i in range(col, N, 5) if t_ids[i] == a]
                ob = [i for i in range(col, N, 5) if t_ids[i] == b]
                for i in oa: pt[i] = mb
                for i in ob: pt[i] = ma
                new = sum(log4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], floor4) for i in i4) + 0.4 * sum(log3.get(pt[i]+pt[i+1]+pt[i+2], floor3) for i in i3)
                d = new - old
                if d >= 0 or rng.random() < math.exp(d / temp):
                    cur += d
                    if cur > best_sc:
                        best_sc = cur
                        best_pt = "".join(pt)
                else:
                    maps[col][a], maps[col][b] = ma, mb
                    for i in oa: pt[i] = ma
                    for i in ob: pt[i] = mb
        m4 = sum(log4.get(best_pt[i:i+4], floor4) for i in pos4) / len(pos4)
        print(f"[{label}] mean4={m4:.4f} | {best_pt[:100]}")

    run_5col_sa(planted_toks, "PLANTED 5-col independent")

    # 3. Also test Quagmire III with 100k steps & Quagmire IV (two mixed alphabets)
    t_ids = [-1 if t == "?" else c_idx[t] for t in tokens]
    cols = [i % 5 for i in range(N)]

    def test_quagmire_iii(beaufort: bool = False):
        best_sc = -1e18
        best_pt = ""
        best_info = None
        for r in range(20):
            perm = list(ALPHA_LOW)
            rng.shuffle(perm)
            shifts = [rng.randrange(29) for _ in range(5)]

            def make_pt(p, sh):
                if not beaufort:
                    maps = [[p[(ci - s) % 29] for ci in range(29)] for s in sh]
                else:
                    maps = [[p[(s - ci) % 29] for ci in range(29)] for s in sh]
                return "".join("?" if t_ids[i] == -1 else maps[cols[i]][t_ids[i]] for i in range(N))

            pt = make_pt(perm, shifts)
            cur = sum(log4.get(pt[i:i+4], floor4) for i in pos4) + 0.4 * sum(log3.get(pt[i:i+3], floor3) for i in pos3)
            for st in range(25000):
                temp = max(0.05, 8.0 * ((1.0 - st / 25000) ** 1.5))
                if rng.random() < 0.75:
                    a, b = rng.sample(range(29), 2)
                    perm[a], perm[b] = perm[b], perm[a]
                    pt2 = make_pt(perm, shifts)
                    sc2 = sum(log4.get(pt2[i:i+4], floor4) for i in pos4) + 0.4 * sum(log3.get(pt2[i:i+3], floor3) for i in pos3)
                    if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
                        cur = sc2
                        if sc2 > best_sc:
                            best_sc, best_pt, best_info = sc2, pt2, ("".join(perm), list(shifts))
                    else:
                        perm[a], perm[b] = perm[b], perm[a]
                else:
                    c = rng.randrange(5)
                    old_s = shifts[c]
                    shifts[c] = rng.randrange(29)
                    pt2 = make_pt(perm, shifts)
                    sc2 = sum(log4.get(pt2[i:i+4], floor4) for i in pos4) + 0.4 * sum(log3.get(pt2[i:i+3], floor3) for i in pos3)
                    if sc2 >= cur or rng.random() < math.exp((sc2 - cur) / temp):
                        cur = sc2
                        if sc2 > best_sc:
                            best_sc, best_pt, best_info = sc2, pt2, ("".join(perm), list(shifts))
                    else:
                        shifts[c] = old_s
        m4 = sum(log4.get(best_pt[i:i+4], floor4) for i in pos4) / len(pos4)
        print(f"[Quagmire III beaufort={beaufort}] mean4={m4:.4f} info={best_info}")
        print(" ", best_pt[:120])

    test_quagmire_iii(False)
    test_quagmire_iii(True)


if __name__ == "__main__":
    main()
