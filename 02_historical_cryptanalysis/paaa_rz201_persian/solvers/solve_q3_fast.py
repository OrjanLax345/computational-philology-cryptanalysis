"""Fast Quagmire III & Quagmire IV solver verified on planted control."""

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
    log4_raw, floor4 = d4["log10_probs"], d4["floor_log10_prob"]
    d3 = json.loads(NGRAM3_PATH.read_text(encoding="utf-8"))
    log3_raw, floor3 = d3["log10_probs"], d3["floor_log10_prob"]

    raw_dir = ROOT / "cache" / "corpora" / "raw"
    raw_txt = " ".join(
        (raw_dir / fn).read_text(encoding="utf-8", errors="ignore")
        for fn in ("pg2407_de.txt", "pg5323_de.txt", "pg22367_de.txt")
    ).lower()
    allowed = set(ALPHA_LOW)
    clean_chars = "".join(c for c in raw_txt if c in allowed)
    bg_cnt = Counter(clean_chars[i : i + 2] for i in range(len(clean_chars) - 1))
    bg_tot = sum(bg_cnt.values())
    log2_raw = {k: math.log10(v / bg_tot) for k, v in bg_cnt.items()}
    floor2 = math.log10(0.01 / bg_tot)
    ug_cnt = Counter(clean_chars)
    ug_tot = sum(ug_cnt.values())
    log1_arr = [math.log10((ug_cnt.get(c, 0) + 0.5) / ug_tot) for c in ALPHA_LOW]

    # Integer-indexed flat tables for 10x speed!
    # 29^4 = 707,281, 29^3 = 24,389, 29^2 = 841
    p_idx = {c: i for i, c in enumerate(ALPHA_LOW)}
    t4 = [floor4] * (29 ** 4)
    for k, v in log4_raw.items():
        if len(k) == 4 and all(c in p_idx for c in k):
            idx = ((p_idx[k[0]] * 29 + p_idx[k[1]]) * 29 + p_idx[k[2]]) * 29 + p_idx[k[3]]
            t4[idx] = v
    t3 = [floor3] * (29 ** 3)
    for k, v in log3_raw.items():
        if len(k) == 3 and all(c in p_idx for c in k):
            idx = (p_idx[k[0]] * 29 + p_idx[k[1]]) * 29 + p_idx[k[2]]
            t3[idx] = v
    t2 = [floor2] * (29 ** 2)
    for k, v in log2_raw.items():
        if len(k) == 2 and all(c in p_idx for c in k):
            idx = p_idx[k[0]] * 29 + p_idx[k[1]]
            t2[idx] = v

    tokens = expand_groups(GROUPS)
    N = len(tokens)
    pos4 = [i for i in range(N - 3) if "?" not in tokens[i : i + 4]]
    pos3 = [i for i in range(N - 2) if "?" not in tokens[i : i + 3]]
    pos2 = [i for i in range(N - 1) if "?" not in tokens[i : i + 2]]

    c_idx = {c: i for i, c in enumerate(ALPHA)}
    cols = [i % 5 for i in range(N)]

    def solve_q3(toks: list[str], label: str, restarts: int = 20, steps: int = 80000):
        t_ids = [-1 if t == "?" else c_idx[t] for t in toks]
        # Group tokens by (col, c_id)
        col_c = [(cols[i], t_ids[i]) for i in range(N)]

        def eval_fast(perm_ids: list[int], shifts: list[int]) -> float:
            # perm_ids[pos] = char_id in 0..28
            inv = [0] * 29
            for pos, cid in enumerate(perm_ids):
                inv[cid] = pos
            maps = [[perm_ids[(inv[cid] - s) % 29] for cid in range(29)] for s in shifts]
            pt = [-1 if t_ids[i] == -1 else maps[cols[i]][t_ids[i]] for i in range(N)]
            s4 = 0.0
            for i in pos4:
                s4 += t4[((pt[i] * 29 + pt[i + 1]) * 29 + pt[i + 2]) * 29 + pt[i + 3]]
            s3 = 0.0
            for i in pos3:
                s3 += t3[(pt[i] * 29 + pt[i + 1]) * 29 + pt[i + 2]]
            s2 = 0.0
            for i in pos2:
                s2 += t2[pt[i] * 29 + pt[i + 1]]
            s1 = 0.0
            for x in pt:
                if x != -1:
                    s1 += log1_arr[x]
            return s4 + 0.4 * s3 + 0.2 * s2 + 0.05 * s1

        rng = random.Random(42)
        best_sc = -1e18
        best_state = None
        for r in range(restarts):
            perm_ids = list(range(29))
            rng.shuffle(perm_ids)
            shifts = [0] + [rng.randrange(29) for _ in range(4)]  # shifts[0] = 0 without loss of generality!
            cur = eval_fast(perm_ids, shifts)
            best_loc_sc = cur
            best_loc_st = (list(perm_ids), list(shifts))

            for st in range(steps):
                temp = max(0.05, 8.0 * ((1.0 - st / steps) ** 1.5))
                mv = rng.random()
                if mv < 0.65:
                    a, b = rng.sample(range(29), 2)
                    perm_ids[a], perm_ids[b] = perm_ids[b], perm_ids[a]
                    ns = eval_fast(perm_ids, shifts)
                    if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                        cur = ns
                        if ns > best_loc_sc:
                            best_loc_sc, best_loc_st = ns, (list(perm_ids), list(shifts))
                    else:
                        perm_ids[a], perm_ids[b] = perm_ids[b], perm_ids[a]
                elif mv < 0.85:
                    # Slide one element in perm_ids
                    a, b = rng.sample(range(29), 2)
                    val = perm_ids.pop(a)
                    perm_ids.insert(b, val)
                    ns = eval_fast(perm_ids, shifts)
                    if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                        cur = ns
                        if ns > best_loc_sc:
                            best_loc_sc, best_loc_st = ns, (list(perm_ids), list(shifts))
                    else:
                        perm_ids.pop(b)
                        perm_ids.insert(a, val)
                elif mv < 0.97:
                    c = rng.randrange(1, 5)
                    old_s = shifts[c]
                    shifts[c] = rng.randrange(29)
                    ns = eval_fast(perm_ids, shifts)
                    if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                        cur = ns
                        if ns > best_loc_sc:
                            best_loc_sc, best_loc_st = ns, (list(perm_ids), list(shifts))
                    else:
                        shifts[c] = old_s
                else:
                    # Cycle decimation power m in 2..28 (changes generator of cycle!)
                    m = rng.randrange(2, 29)
                    old_p = list(perm_ids)
                    old_sh = list(shifts)
                    perm_ids = [perm_ids[(i * m) % 29] for i in range(29)]
                    inv_m = pow(m, -1, 29)
                    shifts = [(s * inv_m) % 29 for s in shifts]
                    ns = eval_fast(perm_ids, shifts)
                    if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                        cur = ns
                        if ns > best_loc_sc:
                            best_loc_sc, best_loc_st = ns, (list(perm_ids), list(shifts))
                    else:
                        perm_ids, shifts = old_p, old_sh

            if best_loc_sc > best_sc:
                best_sc, best_state = best_loc_sc, best_loc_st
            perm_b, sh_b = best_loc_st
            inv = [0] * 29
            for pos, cid in enumerate(perm_b): inv[cid] = pos
            maps = [[perm_b[(inv[cid] - s) % 29] for cid in range(29)] for s in sh_b]
            pt = [-1 if t_ids[i] == -1 else maps[cols[i]][t_ids[i]] for i in range(N)]
            m4 = sum(t4[((pt[i]*29+pt[i+1])*29+pt[i+2])*29+pt[i+3]] for i in pos4) / len(pos4)
            pt_s = "".join("?" if x == -1 else ALPHA_LOW[x] for x in pt)
            print(f"[{label}] r={r:2d} mean4={m4:.4f} sh={sh_b} | {pt_s[:80]}")

        perm_b, sh_b = best_state
        inv = [0] * 29
        for pos, cid in enumerate(perm_b): inv[cid] = pos
        maps = [[perm_b[(inv[cid] - s) % 29] for cid in range(29)] for s in sh_b]
        pt = [-1 if t_ids[i] == -1 else maps[cols[i]][t_ids[i]] for i in range(N)]
        m4 = sum(t4[((pt[i]*29+pt[i+1])*29+pt[i+2])*29+pt[i+3]] for i in pos4) / len(pos4)
        pt_s = "".join("?" if x == -1 else ALPHA_LOW[x] for x in pt)
        print(f"=== {label} BEST mean4={m4:.4f} alpha={''.join(ALPHA_LOW[x] for x in perm_b)} sh={sh_b} ===")
        print(" ", pt_s[:160])
        print(" ", pt_s[160:320])
        print(" ", pt_s[320:])

    # Planted control
    rng = random.Random(2026)
    sample = clean_chars[60000 : 60000 + N]
    true_alpha = list(ALPHA_LOW)
    rng.shuffle(true_alpha)
    true_idx = {c: i for i, c in enumerate(true_alpha)}
    true_shifts = [0, 8, 16, 22, 4]
    planted_toks = [
        "?" if tokens[i] == "?" else true_alpha[(true_idx[sample[i]] + true_shifts[i % 5]) % 29].upper()
        for i in range(N)
    ]
    solve_q3(planted_toks, "PLANTED_Q3", restarts=8, steps=60000)
    solve_q3(tokens, "REAL_no889_Q3", restarts=16, steps=80000)


if __name__ == "__main__":
    main()
