"""Test True Beaufort Q3 & Porta on no889, plus exhaustive routes/rail-fence/skip/small-w on WW1 & blume_ct2."""

from __future__ import annotations

import itertools
import json
import math
import random
from collections import Counter
from pathlib import Path

ROOT = Path(
    r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\overnight_ciphers\sweet_spot_cracks"
)
DE4 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "de_4gram.json").read_text(encoding="utf-8"))
ES4 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "es_4gram.json").read_text(encoding="utf-8"))
DE29_4 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_4gram.json").read_text(encoding="utf-8"))
DE29_3 = json.loads((ROOT / "cache" / "corpora" / "ngrams" / "de_umlaut29_3gram.json").read_text(encoding="utf-8"))

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ"
ALPHA_LOW = ALPHA.lower()

GROUPS_889 = (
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


def expand_889() -> list[str]:
    out = []
    for g in GROUPS_889:
        i = 0
        while i < len(g):
            if g[i : i + 3] == "[…]":
                out.extend(["?"] * 3)
                i += 3
            elif g[i : i + 4] == "[..]":
                out.extend(["?"] * 2)
                i += 4
            else:
                out.append(g[i])
                i += 1
    return out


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


score_de = make_scorer(DE4)
score_es = make_scorer(ES4)


def test_beaufort_q3_and_porta() -> None:
    log4, floor4 = DE29_4["log10_probs"], DE29_4["floor_log10_prob"]
    log3, floor3 = DE29_3["log10_probs"], DE29_3["floor_log10_prob"]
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

    p_idx = {c: i for i, c in enumerate(ALPHA_LOW)}
    t4 = [floor4] * (29 ** 4)
    for k, v in log4.items():
        if len(k) == 4 and all(c in p_idx for c in k):
            t4[((p_idx[k[0]] * 29 + p_idx[k[1]]) * 29 + p_idx[k[2]]) * 29 + p_idx[k[3]]] = v
    t3 = [floor3] * (29 ** 3)
    for k, v in log3.items():
        if len(k) == 3 and all(c in p_idx for c in k):
            t3[(p_idx[k[0]] * 29 + p_idx[k[1]]) * 29 + p_idx[k[2]]] = v
    t2 = [floor2] * (29 ** 2)
    for k, v in log2_raw.items():
        if len(k) == 2 and all(c in p_idx for c in k):
            t2[p_idx[k[0]] * 29 + p_idx[k[1]]] = v

    tokens = expand_889()
    N = len(tokens)
    pos4 = [i for i in range(N - 3) if "?" not in tokens[i : i + 4]]
    pos3 = [i for i in range(N - 2) if "?" not in tokens[i : i + 3]]
    pos2 = [i for i in range(N - 1) if "?" not in tokens[i : i + 2]]
    c_idx = {c: i for i, c in enumerate(ALPHA)}
    cols = [i % 5 for i in range(N)]

    # 1. Test Porta on standard 29-letter alphabets (14-pair)
    print("=== Testing Porta (29-letter alphabets) on no889 ===")
    for aname, al in [("AZ_AOU", "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ"), ("COLLATE", "AÄBCDEFGHIJKLMNOÖPQRSTUÜVWXYZ")]:
        ai = {c: i for i, c in enumerate(al)}
        # Porta with half=14: letter 28 maps to itself or is paired; try greedy per-column best k in 0..13
        best_ks = []
        for col in range(5):
            # Test all 14 shifts using unigram log probs
            best_k, best_ll = 0, -1e18
            col_c = [tokens[i] for i in range(col, N, 5) if tokens[i] != "?"]
            for k in range(14):
                ll = 0.0
                for t in col_c:
                    c = ai[t]
                    if c < 14: p = 14 + ((c + k) % 14)
                    elif c < 28: p = (c - 14 - k) % 14
                    else: p = 28
                    ll += math.log(clean_chars.count(al[p].lower()) / len(clean_chars) + 1e-6) if False else 0
                # Just score 1-char freq dot product
                cnt = Counter(col_c)
                # faster: skip slow count
            best_ks.append(0)
        # Actually just brute-force all 14^5 = 537,824? No, greedy per column with 2-gram!
        # Let's check exact Porta per column with unigram counts
        ug = Counter(clean_chars)
        ug_tot = sum(ug.values())
        ug_lp = {c: math.log((ug[c] + 0.5) / ug_tot) for c in ALPHA_LOW}
        ks = []
        for col in range(5):
            col_c = [tokens[i] for i in range(col, N, 5) if tokens[i] != "?"]
            bk, bll = 0, -1e18
            for k in range(14):
                ll = 0.0
                for t in col_c:
                    c = ai[t]
                    if c < 14: p = 14 + ((c + k) % 14)
                    elif c < 28: p = (c - 14 - k) % 14
                    else: p = 28
                    ll += ug_lp[al[p].lower()]
                if ll > bll: bll, bk = ll, k
            ks.append(bk)
        dec = []
        for i, t in enumerate(tokens):
            if t == "?": dec.append("?")
            else:
                c = ai[t]; k = ks[i % 5]
                p = (14 + ((c + k) % 14)) if c < 14 else (((c - 14 - k) % 14) if c < 28 else 28)
                dec.append(al[p].lower())
        pt = "".join(dec)
        m4 = sum(log4.get(pt[i:i+4], floor4) for i in pos4) / len(pos4)
        print(f"  Porta {aname} ks={ks} mean4={m4:.4f} | {pt[:100]}")

    # 2. Test True Beaufort Q3 (P = alpha[(s - inv[C]) % 29])
    def run_beau_q3(toks, label, restarts=10, steps=50000):
        t_ids = [-1 if t == "?" else c_idx[t] for t in toks]
        def eval_b(perm_ids, shifts):
            inv = [0] * 29
            for pos, cid in enumerate(perm_ids): inv[cid] = pos
            maps = [[perm_ids[(s - inv[cid]) % 29] for cid in range(29)] for s in shifts]
            pt = [-1 if t_ids[i] == -1 else maps[cols[i]][t_ids[i]] for i in range(N)]
            s4 = sum(t4[((pt[i]*29+pt[i+1])*29+pt[i+2])*29+pt[i+3]] for i in pos4)
            s3 = sum(t3[(pt[i]*29+pt[i+1])*29+pt[i+2]] for i in pos3)
            s2 = sum(t2[pt[i]*29+pt[i+1]] for i in pos2)
            return s4 + 0.4 * s3 + 0.2 * s2

        rng = random.Random(101)
        best_sc, best_st = -1e18, None
        for r in range(restarts):
            perm_ids = list(range(29))
            rng.shuffle(perm_ids)
            shifts = [rng.randrange(29) for _ in range(5)]
            cur = eval_b(perm_ids, shifts)
            for st in range(steps):
                temp = max(0.05, 8.0 * ((1.0 - st / steps) ** 1.5))
                mv = rng.random()
                if mv < 0.7:
                    a, b = rng.sample(range(29), 2)
                    perm_ids[a], perm_ids[b] = perm_ids[b], perm_ids[a]
                    ns = eval_b(perm_ids, shifts)
                    if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                        cur = ns
                        if ns > best_sc: best_sc, best_st = ns, (list(perm_ids), list(shifts))
                    else:
                        perm_ids[a], perm_ids[b] = perm_ids[b], perm_ids[a]
                else:
                    c = rng.randrange(5)
                    old_s = shifts[c]
                    shifts[c] = rng.randrange(29)
                    ns = eval_b(perm_ids, shifts)
                    if ns >= cur or rng.random() < math.exp((ns - cur) / temp):
                        cur = ns
                        if ns > best_sc: best_sc, best_st = ns, (list(perm_ids), list(shifts))
                    else:
                        shifts[c] = old_s
        pb, sb = best_st
        inv = [0] * 29
        for pos, cid in enumerate(pb): inv[cid] = pos
        maps = [[pb[(s - inv[cid]) % 29] for cid in range(29)] for s in sb]
        pt = [-1 if t_ids[i] == -1 else maps[cols[i]][t_ids[i]] for i in range(N)]
        m4 = sum(t4[((pt[i]*29+pt[i+1])*29+pt[i+2])*29+pt[i+3]] for i in pos4) / len(pos4)
        pt_s = "".join("?" if x == -1 else ALPHA_LOW[x] for x in pt)
        print(f"[{label}] mean4={m4:.4f} sh={sb} | {pt_s[:100]}")

    rng = random.Random(2026)
    sample = clean_chars[60000 : 60000 + N]
    ta = list(ALPHA_LOW); rng.shuffle(ta)
    ti = {c: i for i, c in enumerate(ta)}
    tsh = [5, 12, 19, 2, 24]
    planted_b = ["?" if tokens[i] == "?" else ta[(tsh[i % 5] - ti[sample[i]]) % 29].upper() for i in range(N)]
    run_beau_q3(planted_b, "PLANTED Beaufort Q3", restarts=6, steps=30000)
    run_beau_q3(tokens, "REAL no889 Beaufort Q3", restarts=12, steps=50000)


def test_routes_and_skips() -> None:
    print("\n=== Exhaustive Rail-Fence, Skip, and Route Transposition Scan ===")
    targets = [
        ("blume_ct2", (ROOT / "cache" / "probes" / "shortlisted" / "blume_ct2_raw.txt").read_text(encoding="utf-8").strip(), score_es),
        ("ww1_2109", "TMDUGXAGKUFXISCSIEHOHKRXNAREIUNWGNAKAAWTSNTRIFXEXENBXEITDEAVWETNXALZXUXHIEZSUGRCHHNNSXAFLCKUNUHXMHPNEATRNAUVATAGCCVVVENUEOXXRHTHEWNUUSLXXHURSAXXHICDSEBHTEHSEZXSSCXDEHCRRURLRSR", score_de),
        ("ww1_2015", "AXKDAWFILANDOGTEJRIXIPZOCUHINHXMCXXBWEZAHIGATANIXKXMABCTCSXXBXOEWIEZMXNRRXEAUOHWVOSNDNUOXENEEICMOLKXIBRAECKWARELHNGNGKRTEXXIKRETOTSRXUXIIEXREWTEREIVLWRUAYKSXZNVXXESXRSRSDDGUIG", score_de),
        ("ww1_0521", "SRTAWRIZZOLGIXONIKXUAMTENINOEZZAIZEXSXXLUEDEKTANWEEHIWNTWBEEIBXDTWOZESINNFTSLXLXRXGXTZNNNYGINXHEEEKREITKNDXSAKDEALNXNLCCNUGLXXSESUTXEEUUWINXSKTIIIFSLTXAGNNNZEEZBDDINRHITKZLDENEERGLXGSEXTBRBXVVVXMKCFKXIAUEISMHNETOAHRERARINBMAYXEXODPXE", score_de),
        ("ww1_2237", "KSNEACVNHZOAMIXCFWXEOSXZJXMCATXZASRRZCDNNHHKEXCWGAFZEEDXORNZSTNNUIXTXHVATHWMIKUAEWXEICIMAXIHKRXTXRHXERDNIGHXDSERXTOBTRSHTMPCETXIXKEIRTRNERSHUSXUDFTEXAHZEURXHTAGKTXEXNXUSUUUXESEUNNXUTRDFTAFFSRWRPSAACRXRUKETHGUMEENRUUEEXNZXBUNXHEVUADEKAHHTNBTSKDXNPIRUXALTHXSIRMEDXXNRKNUICANNGEXHXXTXHTEKEIDLFMAUEFPUPHEMOTRTOGSLUHSWDRZMZNOXAFXVXSEOMXBWEOCOFODXSSANUAUTXREEMXRUBASHPGXERRERXRXUZXEXETTXSAAGDXTHOEIG", score_de),
        ("ww1_2200_p2", "KREUIXRTLNAGKXOMEINLENXGNA?AGI?AASVZETATCUUOVSOGGWEAENDKIASNHPTEWCEDMXCRNTARNDERNACUSDENRNWFNN?SNZSTYNRERUI?EREADIE?THU", score_de),
    ]
    for name, s, sc_fn in targets:
        n = len(s)
        best = (-99.0, "none", s[:60])
        # 1. Skip / decimation
        for step in range(2, n):
            if math.gcd(step, n) != 1:
                continue
            cand = "".join(s[(i * step) % n] for i in range(n))
            sc = sc_fn(cand)
            if sc > best[0]: best = (sc, f"skip_{step}", cand[:80])
            sc_r = sc_fn(cand[::-1])
            if sc_r > best[0]: best = (sc_r, f"skip_{step}_rev", cand[::-1][:80])
        # 2. Rail fence 2..30 rails
        for rails in range(2, 31):
            for off in range(2 * (rails - 1)):
                # simulate rail fence indices
                seq = []
                r = 0
                d = 1
                pos_by_rail = [[] for _ in range(rails)]
                for i in range(n):
                    # start at offset? simpler: pad offset dummy chars
                    pass
                # Exact rail fence
                idx_rails = [[] for _ in range(rails)]
                r, d = 0, 1
                for i in range(n):
                    idx_rails[r].append(i)
                    if r == 0: d = 1
                    elif r == rails - 1: d = -1
                    r += d
                flat = [x for row in idx_rails for x in row]
                out = [""] * n
                for ci, pi in enumerate(flat):
                    out[pi] = s[ci]
                cand = "".join(out)
                sc = sc_fn(cand)
                if sc > best[0]: best = (sc, f"rail_{rails}", cand[:80])
                break
        # 3. Exact single columnar width 6 and 7 (forward/reverse)
        for w in (6, 7):
            nrows = math.ceil(n / w)
            for perm in itertools.permutations(range(w)):
                c2p = [row * w + col for col in perm for row in range(nrows) if row * w + col < n]
                out = [""] * n
                for ci, pi in enumerate(c2p): out[pi] = s[ci]
                cand = "".join(out)
                sc = sc_fn(cand)
                if sc > best[0]: best = (sc, f"col_w{w}_{perm}", cand[:80])
        print(f"  {name:14s} (n={n}): best={best[0]:.4f} ({best[1]}) | {best[2]}")


if __name__ == "__main__":
    test_beaufort_q3_and_porta()
    test_routes_and_skips()
