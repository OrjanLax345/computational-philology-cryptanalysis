"""Solve paaa_rz201_21289_img217 against Turkish (tr), Arabic (ar), and Persian (fa) models (RTL & LTR)."""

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
CORPORA = ROOT / "cache" / "corpora"

BODY_TOKENS = (
    "49 59 68 27 47 34 77 49 68 22 27 77 33 67 28 27 46 39 77 38 57 59 38 39 77 34 34 59 78 77 48 77 "
    "22 58 28 68 59 77 27 34 27 24 58 68 27 67 38 57 27 77 22 48 27 24 59 22 77 24 68 78 22 24 23 48 "
    "57 57 78 22 78 24 22 78 68 67 77 24 57 22 68 22 24 27 57 78 48 27 57 77 59 57 67 67 34 77 24 59 "
    "57 38 67 57 24 22 48 23 22 59 67 57 77 57 77 24 28 77 24 66 22 27 59 77 77 22 77 24 59 24 77 22 "
    "25 57 68 22 47 27 55 27 68 77 27 67 38 57 27 77 24 22 24 29 57 22 68 28 48 77 33 68 34 22 68 22 "
    "49 33 38 33 27 57 77 77 22 48 68 48 49 24 49 33 48 77 27 67 59 48 22 67 33 77 67 49 59 24 59 69 "
    "57 24 77 78 27 23 59 24 48 68 57 34 22 24 58 68 24 49 48 28 77 24 49 24 27 28 34 24 68 49 28 57 "
    "58 59 57 28 57 78 68 27 33 57 49 48 57 27 57 77 68 27 44 48 68 67 33 78 22 23 48 27 22 77 24 24 "
    "25 27 77 33 45 24 59 68 77 24 22 59 24 48 57 58 34 24 78 57 77 27 27 57 59 24 77 67 77 49 57 59"
).split()


def build_ar_or_ottoman_model(lang: str):
    ar_map = {
        "ا": "A", "أ": "A", "إ": "A", "آ": "A", "ى": "Y",
        "ب": "b", "پ": "p", "ت": "t", "ث": "v", "ج": "j", "چ": "C",
        "ح": "H", "خ": "x", "د": "d", "ذ": "Z", "ر": "r", "ز": "z",
        "ژ": "J", "س": "s", "ش": "S", "ص": "X", "ض": "D", "ط": "T",
        "ظ": "W", "ع": "E", "غ": "g", "ف": "f", "ق": "q", "ك": "k",
        "ک": "k", "گ": "G", "ل": "l", "م": "m", "ن": "n", "ه": "h",
        "ة": "h", "و": "w", "ي": "y", "ی": "y", "ئ": "y", "ؤ": "w",
        "ء": "e",
    }
    wpath = CORPORA / "wordlists" / f"{lang}_words.txt"
    c4, c3, c2, c1 = Counter(), Counter(), Counter(), Counter()
    for line in wpath.read_text(encoding="utf-8").splitlines()[:25000]:
        w, cnt_s = line.split("\t")
        cnt = int(cnt_s)
        mapped = "".join(ar_map[ch] for ch in w if ch in ar_map)
        if not mapped:
            continue
        for ch in mapped:
            c1[ch] += cnt
        for i in range(len(mapped) - 1):
            c2[mapped[i : i + 2]] += cnt
        for i in range(len(mapped) - 2):
            c3[mapped[i : i + 3]] += cnt
        for i in range(len(mapped) - 3):
            c4[mapped[i : i + 4]] += cnt

    def to_log(cnts):
        tot = sum(cnts.values())
        return {k: math.log10(v / tot) for k, v in cnts.items()}, math.log10(0.01 / tot)

    l4, f4 = to_log(c4)
    l3, f3 = to_log(c3)
    l2, f2 = to_log(c2)
    l1, f1 = to_log(c1)
    syms = [k for k, _ in c1.most_common()]
    return syms, l4, f4, l3, f3, l2, f2, l1, f1


def solve_model(name: str, syms: list[str], l4, f4, l3, f3, l2, f2, l1, f1, tokens: list[str]):
    vocab = sorted(set(tokens))
    V = len(vocab)
    v_idx = {t: i for i, t in enumerate(vocab)}
    t_ids = [v_idx[t] for t in tokens]
    N = len(t_ids)
    freq_rank = [v_idx[t] for t, _ in Counter(tokens).most_common()]

    pool = list(syms)
    rng = random.Random(42)

    # Pre-index positions per symbol for fast incremental scoring!
    occ = [[i for i, x in enumerate(t_ids) if x == s] for s in range(V)]
    aff4 = [sorted({i for pos in occ[s] for i in range(max(0, pos - 3), min(N - 3, pos + 1))}) for s in range(V)]
    aff3 = [sorted({i for pos in occ[s] for i in range(max(0, pos - 2), min(N - 2, pos + 1))}) for s in range(V)]
    aff2 = [sorted({i for pos in occ[s] for i in range(max(0, pos - 1), min(N - 1, pos + 1))}) for s in range(V)]
    sym_cnt = [len(occ[s]) for s in range(V)]

    def full_score(m):
        pt = [m[x] for x in t_ids]
        s4 = sum(l4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], f4) for i in range(N - 3))
        s3 = sum(l3.get(pt[i]+pt[i+1]+pt[i+2], f3) for i in range(N - 2))
        s2 = sum(l2.get(pt[i]+pt[i+1], f2) for i in range(N - 1))
        s1 = sum(l1.get(ch, f1) for ch in pt)
        return s4 + 0.4 * s3 + 0.2 * s2 + 0.05 * s1

    best_sc = -1e18
    best_m = None
    for r in range(30):
        if r == 0:
            m = [""] * V
            for ci, ch in zip(freq_rank, pool):
                m[ci] = ch
            unused = pool[V:]
        else:
            p2 = list(pool)
            rng.shuffle(p2)
            m = p2[:V]
            unused = p2[V:]
        pt = [m[x] for x in t_ids]
        cur = full_score(m)
        best_loc_sc = cur
        best_loc_m = list(m)
        steps = 40000
        for st in range(steps):
            temp = max(0.03, 5.0 * ((1.0 - st / steps) ** 1.5))
            if rng.random() < 0.75 or not unused:
                a, b = rng.sample(range(V), 2)
                i4 = set(aff4[a]) | set(aff4[b])
                i3 = set(aff3[a]) | set(aff3[b])
                i2 = set(aff2[a]) | set(aff2[b])
                old = (
                    sum(l4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], f4) for i in i4)
                    + 0.4 * sum(l3.get(pt[i]+pt[i+1]+pt[i+2], f3) for i in i3)
                    + 0.2 * sum(l2.get(pt[i]+pt[i+1], f2) for i in i2)
                    + 0.05 * (sym_cnt[a] * l1.get(m[a], f1) + sym_cnt[b] * l1.get(m[b], f1))
                )
                ma, mb = m[a], m[b]
                m[a], m[b] = mb, ma
                for pos in occ[a]: pt[pos] = mb
                for pos in occ[b]: pt[pos] = ma
                new = (
                    sum(l4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], f4) for i in i4)
                    + 0.4 * sum(l3.get(pt[i]+pt[i+1]+pt[i+2], f3) for i in i3)
                    + 0.2 * sum(l2.get(pt[i]+pt[i+1], f2) for i in i2)
                    + 0.05 * (sym_cnt[a] * l1.get(mb, f1) + sym_cnt[b] * l1.get(ma, f1))
                )
                d = new - old
                if d >= 0 or rng.random() < math.exp(d / temp):
                    cur += d
                    if cur > best_loc_sc:
                        best_loc_sc, best_loc_m = cur, list(m)
                else:
                    m[a], m[b] = ma, mb
                    for pos in occ[a]: pt[pos] = ma
                    for pos in occ[b]: pt[pos] = mb
            else:
                a = rng.randrange(V)
                u = rng.randrange(len(unused))
                i4, i3, i2 = aff4[a], aff3[a], aff2[a]
                old = (
                    sum(l4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], f4) for i in i4)
                    + 0.4 * sum(l3.get(pt[i]+pt[i+1]+pt[i+2], f3) for i in i3)
                    + 0.2 * sum(l2.get(pt[i]+pt[i+1], f2) for i in i2)
                    + 0.05 * (sym_cnt[a] * l1.get(m[a], f1))
                )
                ma, mb = m[a], unused[u]
                m[a], unused[u] = mb, ma
                for pos in occ[a]: pt[pos] = mb
                new = (
                    sum(l4.get(pt[i]+pt[i+1]+pt[i+2]+pt[i+3], f4) for i in i4)
                    + 0.4 * sum(l3.get(pt[i]+pt[i+1]+pt[i+2], f3) for i in i3)
                    + 0.2 * sum(l2.get(pt[i]+pt[i+1], f2) for i in i2)
                    + 0.05 * (sym_cnt[a] * l1.get(mb, f1))
                )
                d = new - old
                if d >= 0 or rng.random() < math.exp(d / temp):
                    cur += d
                    if cur > best_loc_sc:
                        best_loc_sc, best_loc_m = cur, list(m)
                else:
                    m[a], unused[u] = ma, mb
                    for pos in occ[a]: pt[pos] = ma

        if best_loc_sc > best_sc:
            best_sc = best_loc_sc
            best_m = best_loc_m

    pt = "".join(best_m[x] for x in t_ids)
    m4 = sum(l4.get(pt[i : i + 4], f4) for i in range(N - 3)) / (N - 3)
    print(f"\n=== [{name}] score={best_sc:.1f} mean4={m4:.4f} ===")
    print(" ", pt)
    print("  key:", {vocab[i]: best_m[i] for i in range(V)})


def main() -> None:
    # 1. Turkish Latin (tr_4gram + tr_3gram + tr_words)
    d4 = json.loads((CORPORA / "ngrams" / "tr_4gram.json").read_text(encoding="utf-8"))
    d3 = json.loads((CORPORA / "ngrams" / "tr_3gram.json").read_text(encoding="utf-8"))
    tr_l4, tr_f4 = d4["probs"], d4["floor_log10"]
    tr_l3, tr_f3 = d3["probs"], d3["floor_log10"]
    c2, c1 = Counter(), Counter()
    for line in (CORPORA / "wordlists" / "tr_words.txt").read_text(encoding="utf-8").splitlines()[:25000]:
        w, cs = line.split("\t")
        cnt = int(cs)
        w = re.sub(r"[^a-z]", "", "".join(c for c in unicodedata.normalize("NFKD", w.lower()) if not unicodedata.combining(c)))
        for ch in w: c1[ch] += cnt
        for i in range(len(w) - 1): c2[w[i:i+2]] += cnt
    t2 = sum(c2.values()); tr_l2 = {k: math.log10(v/t2) for k, v in c2.items()}; tr_f2 = math.log10(0.01/t2)
    t1 = sum(c1.values()); tr_l1 = {k: math.log10(v/t1) for k, v in c1.items()}; tr_f1 = math.log10(0.01/t1)
    tr_syms = [k for k, _ in c1.most_common()]
    for ch in "abcdefghijklmnopqrstuvwxyz_":
        if ch not in tr_syms:
            tr_syms.append(ch)
    print(f"tr_syms ({len(tr_syms)}): {tr_syms}")
    solve_model("Turkish Latin (RTL)", tr_syms, tr_l4, tr_f4, tr_l3, tr_f3, tr_l2, tr_f2, tr_l1, tr_f1, BODY_TOKENS)

    # 2. Arabic script (ar_words)
    ar_syms, l4, f4, l3, f3, l2, f2, l1, f1 = build_ar_or_ottoman_model("ar")
    print(f"ar_syms ({len(ar_syms)}): {ar_syms}")
    solve_model("Arabic Buckwalter (RTL)", ar_syms, l4, f4, l3, f3, l2, f2, l1, f1, BODY_TOKENS)

    # 3. Persian Arabic-script (fa_words)
    fa_syms, l4, f4, l3, f3, l2, f2, l1, f1 = build_ar_or_ottoman_model("fa")
    print(f"fa_syms ({len(fa_syms)}): {fa_syms}")
    solve_model("Persian Arabic-script (RTL)", fa_syms, l4, f4, l3, f3, l2, f2, l1, f1, BODY_TOKENS)


if __name__ == "__main__":
    main()
