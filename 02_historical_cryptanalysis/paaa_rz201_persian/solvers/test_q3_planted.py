"""Test planted Quagmire III (vigenere/beaufort on mixed 29-char alphabet) convergence + Quagmire I/II on no889."""

from __future__ import annotations

import json
import math
import random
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

    rng = random.Random(2026)
    sample = clean_chars[60000 : 60000 + N]
    true_alpha = list(ALPHA_LOW)
    rng.shuffle(true_alpha)
    true_idx = {c: i for i, c in enumerate(true_alpha)}
    true_shifts = [3, 11, 19, 25, 7]
    planted_toks = [
        "?" if tokens[i] == "?" else true_alpha[(true_idx[sample[i]] + true_shifts[i % 5]) % 29].upper()
        for i in range(N)
    ]

    c_idx = {c: i for i, c in enumerate(ALPHA)}
    cols = [i % 5 for i in range(N)]

    def solve_q3(toks, label, restarts=15, steps=40000):
        t_ids = [-1 if t == "?" else c_idx[t] for t in toks]
        best_sc, best_pt, best_info = -1e18, "", None
        for r in range(restarts):
            perm = list(ALPHA_LOW)
            rng.shuffle(perm)
            # Note: in Quagmire III, c_idx order is A-ZÄÖÜ, while perm maps cipher_index -> plain_char!
            # Wait: earlier test_quagmire_iii used t_ids (fixed A-ZÄÖÜ index!) instead of permuting cipher index too!
            # BUG CHECK! In Quagmire III, BOTH cipher and plain use the SAME mixed alphabet `perm`!
            # So if `perm` is the mixed alphabet, `c_pos = perm.index(c)`, `p_char = perm[(c_pos - s) % 29]`!
            # Earlier we wrote `maps[s][ci] = perm[(ci - s) % 29]` which is QUAGMIRE II (fixed cipher order, mixed plain)!
            shifts = [rng.randrange(29) for _ in range(5)]

            def make_pt(p, sh):
                inv = {ch.upper(): idx for idx, ch in enumerate(p)}
                maps = [[p[(inv[ALPHA[ci]] - s) % 29] for ci in range(29)] for s in sh]
                return "".join("?" if t_ids[i] == -1 else maps[cols[i]][t_ids[i]] for i in range(N))

            pt = make_pt(perm, shifts)
            cur = sum(log4.get(pt[i:i+4], floor4) for i in pos4) + 0.4 * sum(log3.get(pt[i:i+3], floor3) for i in pos3)
            for st in range(steps):
                temp = max(0.05, 8.0 * ((1.0 - st / steps) ** 1.5))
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
        print(f"[{label}] mean4={m4:.4f} info={best_info}")
        print(" ", best_pt[:120])

    solve_q3(planted_toks, "PLANTED TRUE Quagmire III", restarts=10, steps=30000)
    solve_q3(tokens, "REAL no889 TRUE Quagmire III", restarts=20, steps=40000)


if __name__ == "__main__":
    main()
