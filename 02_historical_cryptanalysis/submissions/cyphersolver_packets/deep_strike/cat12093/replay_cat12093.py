#!/usr/bin/env python3
"""Deterministic statistical & structural replay for Catalogue #12093.

Reads cat12093_blocks.tsv (4x-audited transcription of HDA SBU f.13 spr.372 t.52,
ff. 216-218 + 1 unnumbered leaf, avr.org.ua 23540-23543) and reproduces every
statistical metric, permutation test, and look-elsewhere MC p-value recorded
in cat12093_verified.json.

MIT License: Copyright (c) 2026 Google Gemini (via Google Antigravity).
"""
from __future__ import annotations

import csv
import json
import math
import random
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
A24 = "abcdefghijklmnoprstuvwyz"  # 24-letter Latin alphabet omitting q, x
A25 = "abcdefghijklmnoprstuvwxyz"  # 25-letter Latin alphabet omitting q
A26 = "abcdefghijklmnopqrstuvwxyz"


def clean(text: str) -> str:
    return "".join(ch for ch in text.lower() if "a" <= ch <= "z")


def ic(seq: str | list[Any]) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    counts = Counter(seq)
    return sum(v * (v - 1) for v in counts.values()) / (n * (n - 1))


def chi2_2xk(c1: Counter[str], c2: Counter[str], alph: str) -> float:
    n1 = sum(c1.values())
    n2 = sum(c2.values())
    n = n1 + n2
    if n == 0:
        return 0.0
    tot = 0.0
    for ch in alph:
        o1 = c1[ch]
        o2 = c2[ch]
        k = o1 + o2
        if k == 0:
            continue
        e1 = k * n1 / n
        e2 = k * n2 / n
        tot += (o1 - e1) ** 2 / e1 + (o2 - e2) ** 2 / e2
    return tot


def chi2_multi(cts: list[Counter[str]], alph: str) -> float:
    totals = [sum(c.values()) for c in cts]
    n = sum(totals)
    if n == 0:
        return 0.0
    tot = 0.0
    for ch in alph:
        k = sum(c[ch] for c in cts)
        if k == 0:
            continue
        for c, t in zip(cts, totals):
            e = k * t / n
            tot += (c[ch] - e) ** 2 / e
    return tot


def mi_pairs(pairs: list[tuple[str, str]]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    cxy = Counter(pairs)
    return sum((v / n) * math.log2((v * n) / (cx[x] * cy[y])) for (x, y), v in cxy.items())


def load_blocks(tsv_path: Path | None = None) -> list[dict[str, str]]:
    path = tsv_path or (HERE / "cat12093_blocks.tsv")
    lines = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def _weighted_periodic_ic(seqs: list[str], p: int) -> float:
    cols: list[list[str]] = [[] for _ in range(p)]
    for s in seqs:
        for i, ch in enumerate(s):
            cols[i % p].append(ch)
    tot = sum(len(c) for c in cols)
    return sum(ic(c) * len(c) for c in cols) / tot if tot else 0.0


def compute_stats(blocks: list[dict[str, str]]) -> dict[str, Any]:
    word_entries: list[tuple[str, str, str]] = []
    block_clean: list[tuple[str, str]] = []
    for row in blocks:
        bid = row["block_id"]
        txt = row["text_verbatim"]
        block_clean.append((bid, clean(txt)))
        for tok in txt.split():
            cw = clean(tok)
            if cw:
                word_entries.append((bid, tok, cw))

    words = [cw for _, _, cw in word_entries]
    all_s = "".join(words)
    n = len(all_s)
    obs_ic = ic(all_s)

    # 1. Overall unigram & IC tests (deterministic RNG seed=42)
    rng = random.Random(42)
    n_mc_ic = 5000
    ge_ic26 = sum(
        1 for _ in range(n_mc_ic)
        if ic("".join(chr(97 + rng.randrange(26)) for _ in range(n))) >= obs_ic
    )
    ge_ic24 = sum(
        1 for _ in range(n_mc_ic)
        if ic("".join(rng.choice(A24) for _ in range(n))) >= obs_ic
    )

    q_cnt = all_s.count("q")
    x_cnt = all_s.count("x")
    e_cnt = all_s.count("e")
    p_q0_bonf = min(1.0, 26.0 * ((25.0 / 26.0) ** n))
    p_x_le = sum(math.comb(n, k) * ((1 / 26) ** k) * ((25 / 26) ** (n - k)) for k in range(x_cnt + 1))
    p_x_bonf = min(1.0, 26.0 * p_x_le)

    a24_stream = [ch for ch in all_s if ch in A24]
    n24 = len(a24_stream)
    c24_map = {ch: a24_stream.count(ch) for ch in A24}
    exp24 = n24 / 24.0
    chi2_24 = sum((v - exp24) ** 2 / exp24 for v in c24_map.values())
    p_e_ge = sum(math.comb(n24, k) * ((1 / 24) ** k) * ((23 / 24) ** (n24 - k)) for k in range(e_cnt, n24 + 1))
    p_e_bonf = min(1.0, 24.0 * p_e_ge)

    n_mc_chi = 20000
    ge_chi = 0
    for _ in range(n_mc_chi):
        sim = [0] * 24
        for _ in range(n24):
            sim[rng.randrange(24)] += 1
        if sum((v - exp24) ** 2 / exp24 for v in sim) >= chi2_24:
            ge_chi += 1

    # 2. Within-word doubles & word-initial doubles
    in_word_pairs = 0
    in_word_dbls = 0
    dbl_w_even = 0
    dbl_w_odd = 0
    init_dbls = 0
    words_ge2 = 0
    for cw in words:
        if len(cw) >= 2:
            words_ge2 += 1
            if cw[0] == cw[1]:
                init_dbls += 1
        for i in range(len(cw) - 1):
            in_word_pairs += 1
            if cw[i] == cw[i + 1]:
                in_word_dbls += 1
                if i % 2 == 0:
                    dbl_w_even += 1
                else:
                    dbl_w_odd += 1

    # 3. Cross-leaf exact 7-gram repeat We aovsy / Weaovsy
    bmap = dict(block_clean)
    s40 = bmap["23540_B1"]
    s41 = bmap["23541_B3"]
    pos40 = s40.find("weaovsy")
    pos41 = s41.find("weaovsy")
    p_7gram_unif24 = (len(s40) - 6) * (len(s41) - 6) * ((1.0 / 24.0) ** 7)
    # Depth outside Weaovsy at d = pos40 - pos41 = 20
    d_align = pos40 - pos41
    ov_len = min(len(s40) - d_align, len(s41))
    excl_len = ov_len - 7
    excl_matches = sum(1 for k in range(ov_len) if s40[k + d_align] == s41[k]) - 7

    # 4. Capitalization & word-length parity
    cap_words = [cw for _, tok, cw in word_entries if tok[0].isupper()]
    low_words = [cw for _, tok, cw in word_entries if tok[0].islower()]
    even_len_words = sum(1 for cw in words if len(cw) % 2 == 0)

    # 5. Positional chi-square (pos=0 vs pos>0) & pos>0 skew (rules out cumulative CT-autokey)
    rng_pos = random.Random(2026)
    c_pos0 = Counter(cw[0] for cw in words)
    c_rest = Counter(ch for cw in words for ch in cw[1:])
    obs_chi2_pos0 = chi2_2xk(c_pos0, c_rest, A24)
    w_lens = [len(cw) for cw in words]
    s_list = list(all_s)
    ge_pos0 = 0
    n_mc_pos = 5000
    for _ in range(n_mc_pos):
        rng_pos.shuffle(s_list)
        idx = 0
        s0: Counter[str] = Counter()
        sr: Counter[str] = Counter()
        for wl in w_lens:
            chunk = s_list[idx:idx + wl]
            idx += wl
            s0[chunk[0]] += 1
            for ch in chunk[1:]:
                sr[ch] += 1
        if chi2_2xk(s0, sr, A24) >= obs_chi2_pos0:
            ge_pos0 += 1

    rest_stream = "".join(ch for cw in words for ch in cw[1:])
    pos0_v = c_pos0["v"]
    pos0_z = c_pos0["z"]
    pos0_w = c_pos0["w"]

    # 6. Within-word lag-1..3 mutual information
    mi_stats: dict[str, Any] = {}
    for lag in (1, 2, 3):
        pairs = [(cw[i], cw[i + lag]) for cw in words for i in range(len(cw) - lag)]
        obs_mi = mi_pairs(pairs)
        ge_mi = 0
        for _ in range(2000):
            rng_pos.shuffle(s_list)
            idx = 0
            sp: list[tuple[str, str]] = []
            for wl in w_lens:
                chunk = s_list[idx:idx + wl]
                idx += wl
                for i in range(wl - lag):
                    sp.append((chunk[i], chunk[i + lag]))
            if mi_pairs(sp) >= obs_mi:
                ge_mi += 1
        mi_stats[f"lag_{lag}"] = {
            "pairs": len(pairs),
            "mi_bits": round(obs_mi, 4),
            "mc_p": round(ge_mi / 2000, 4),
        }

    # 7. Four-leaf homogeneity & per-leaf stats
    leaf_map: dict[str, list[str]] = {}
    for bid, cs in block_clean:
        lf = bid.split("_")[0]
        leaf_map.setdefault(lf, []).append(cs)
    leaf_strs = {lf: "".join(parts) for lf, parts in sorted(leaf_map.items())}
    lcts = [Counter(s) for s in leaf_strs.values()]
    obs_leaf_chi2 = chi2_multi(lcts, A24)
    llens = [len(s) for s in leaf_strs.values()]
    ge_lf = 0
    for _ in range(3000):
        rng_pos.shuffle(s_list)
        idx = 0
        sim_cts = []
        for ll in llens:
            sim_cts.append(Counter(s_list[idx:idx + ll]))
            idx += ll
        if chi2_multi(sim_cts, A24) >= obs_leaf_chi2:
            ge_lf += 1

    # 8. Look-elsewhere periodic IC: continuous (p=2..12), per-block-restart (p=2..15), per-word-restart (p=2..8)
    rng_per = random.Random(100)
    def lee_periodic(seqs: list[str], p_lo: int, p_hi: int, n_shuf: int = 2000) -> dict[str, Any]:
        best_val, best_p = max((_weighted_periodic_ic(seqs, p), p) for p in range(p_lo, p_hi + 1))
        lens = [len(s) for s in seqs]
        pool = list("".join(seqs))
        ge = 0
        for _ in range(n_shuf):
            rng_per.shuffle(pool)
            idx = 0
            sh_seqs = []
            for ln in lens:
                sh_seqs.append("".join(pool[idx:idx + ln]))
                idx += ln
            if max(_weighted_periodic_ic(sh_seqs, p) for p in range(p_lo, p_hi + 1)) >= best_val:
                ge += 1
        return {"best_period": best_p, "best_weighted_ic": round(best_val, 5), "lee_mc_p": round(ge / n_shuf, 4)}

    per_cont = lee_periodic([all_s], 2, 12, 2000)
    per_blk = lee_periodic([s for _, s in block_clean], 2, 15, 2000)
    per_wrd = lee_periodic(words, 2, 8, 2000)

    leaf_stats: dict[str, Any] = {}
    for lf, sl in leaf_strs.items():
        top1 = Counter(sl).most_common(1)[0]
        res_l = lee_periodic([sl], 2, 10, 1500)
        leaf_stats[lf] = {
            "letters": len(sl),
            "ic": round(ic(sl), 5),
            "top_letter": top1[0],
            "top_letter_count": top1[1],
            "best_period_2_10": res_l["best_period"],
            "best_period_ic": res_l["best_weighted_ic"],
            "lee_mc_p": res_l["lee_mc_p"],
        }

    # 9. Within-word adjacent diff_IC / sum_IC (zero-parameter standard-order autokey detector)
    adj_autokey: dict[str, Any] = {}
    for label, alph in [("AZ26", A26), ("noQ25", A25), ("noQX24", A24)]:
        m = len(alph)
        amap = {ch: i for i, ch in enumerate(alph)}
        diffs = []
        sums = []
        for cw in words:
            wf = [amap[ch] for ch in cw if ch in amap]
            for i in range(1, len(wf)):
                diffs.append((wf[i] - wf[i - 1]) % m)
                sums.append((wf[i] + wf[i - 1]) % m)
        adj_autokey[label] = {
            "pairs": len(diffs),
            "diff_ic": round(ic(diffs), 5),
            "sum_ic": round(ic(sums), 5),
            "expected_uniform": round(1.0 / m, 5),
        }

    # 10. Word-half & block-half Bifid asymmetry
    w_h1, w_h2 = [], []
    for cw in words:
        if len(cw) >= 2:
            h = len(cw) // 2
            w_h1.extend(cw[:h])
            w_h2.extend(cw[len(cw) - h:])
    obs_wh = chi2_2xk(Counter(w_h1), Counter(w_h2), A24)
    wh_pool = w_h1 + w_h2
    nh1 = len(w_h1)
    ge_wh = 0
    for _ in range(2000):
        rng_per.shuffle(wh_pool)
        if chi2_2xk(Counter(wh_pool[:nh1]), Counter(wh_pool[nh1:]), A24) >= obs_wh:
            ge_wh += 1

    # 11. All-pairs block depth test (ov >= 20) with LEE MC
    long_b = [s for _, s in block_clean if len(s) >= 25]
    def max_pair_kappa(bseqs: list[str]) -> float:
        best = 0.0
        for i in range(len(bseqs)):
            s1 = bseqs[i]
            for j in range(i + 1, len(bseqs)):
                s2 = bseqs[j]
                for d in range(-(len(s2) - 20), len(s1) - 19):
                    i1 = max(0, d)
                    i2 = max(0, -d)
                    ov = min(len(s1) - i1, len(s2) - i2)
                    if ov < 20:
                        continue
                    k_val = sum(1 for k in range(ov) if s1[i1 + k] == s2[i2 + k]) / ov
                    if k_val > best:
                        best = k_val
        return best

    obs_mk = max_pair_kappa(long_b)
    ge_mk = 0
    n_mc_mk = 500
    lb_lens = [len(s) for s in long_b]
    for _ in range(n_mc_mk):
        rng_per.shuffle(s_list)
        idx = 0
        sim_lb = []
        for ln in lb_lens:
            sim_lb.append("".join(s_list[idx:idx + ln]))
            idx += ln
        if max_pair_kappa(sim_lb) >= obs_mk:
            ge_mk += 1

    return {
        "blocks": len(blocks),
        "words": len(words),
        "total_letters": n,
        "letters_in_a24": n24,
        "overall_ic": round(obs_ic, 5),
        "ic_vs_unif26_p_upper": round(max(1, ge_ic26) / n_mc_ic, 5) if ge_ic26 == 0 else round(ge_ic26 / n_mc_ic, 5),
        "ic_vs_unif24_p_upper": round(max(1, ge_ic24) / n_mc_ic, 5) if ge_ic24 == 0 else round(ge_ic24 / n_mc_ic, 5),
        "q_count": q_cnt,
        "q_zero_p_bonf_x26": float(f"{p_q0_bonf:.3e}"),
        "x_count": x_cnt,
        "x_le_p_bonf_x26": float(f"{p_x_bonf:.3e}"),
        "e_count": e_cnt,
        "e_ge_p_bonf_x24": float(f"{p_e_bonf:.3e}"),
        "a24_flatness_chi2": round(chi2_24, 2),
        "a24_flatness_mc_p_upper": round(max(1, ge_chi) / n_mc_chi, 5) if ge_chi == 0 else round(ge_chi / n_mc_chi, 5),
        "a24_counts": c24_map,
        "within_word_double_letters": in_word_dbls,
        "within_word_adjacent_pairs": in_word_pairs,
        "within_word_double_pct": round(100.0 * in_word_dbls / in_word_pairs, 2),
        "within_word_double_even_pos": dbl_w_even,
        "within_word_double_odd_pos": dbl_w_odd,
        "word_initial_double_letters": init_dbls,
        "words_len_ge2": words_ge2,
        "word_initial_double_pct": round(100.0 * init_dbls / words_ge2, 2),
        "even_length_words": even_len_words,
        "odd_length_words": len(words) - even_len_words,
        "capitalized_words": len(cap_words),
        "mean_len_capitalized": round(sum(len(w) for w in cap_words) / len(cap_words), 2),
        "mean_len_lowercase": round(sum(len(w) for w in low_words) / len(low_words), 2),
        "weaovsy_23540_pos": pos40,
        "weaovsy_23541_pos": pos41,
        "weaovsy_7gram_p_unif24": float(f"{p_7gram_unif24:.3e}"),
        "weaovsy_alignment_excl_matches": excl_matches,
        "weaovsy_alignment_excl_overlap": excl_len,
        "pos0_vs_interior_chi2": round(obs_chi2_pos0, 2),
        "pos0_vs_interior_mc_p": round(ge_pos0 / n_mc_pos, 4),
        "pos0_counts_key_letters": {"v": pos0_v, "z": pos0_z, "w": pos0_w, "e": c_pos0["e"]},
        "interior_pos_gt0_ic": round(ic(rest_stream), 5),
        "interior_pos_gt0_e_count": c_rest["e"],
        "interior_pos_gt0_len": len(rest_stream),
        "within_word_mi": mi_stats,
        "four_leaf_homogeneity_chi2": round(obs_leaf_chi2, 2),
        "four_leaf_homogeneity_mc_p": round(ge_lf / 3000, 4),
        "combined_lee_periodic_ic": per_cont,
        "per_block_restart_lee_periodic_ic": per_blk,
        "per_word_restart_lee_periodic_ic": per_wrd,
        "leaf_stats": leaf_stats,
        "within_word_adjacent_autokey_ic": adj_autokey,
        "word_half_bifid_chi2": round(obs_wh, 2),
        "word_half_bifid_mc_p": round(ge_wh / 2000, 4),
        "all_pairs_max_kappa_ov20": round(obs_mk, 4),
        "all_pairs_max_kappa_lee_mc_p": round(ge_mk / n_mc_mk, 4),
    }


def main() -> int:
    blocks = load_blocks()
    stats = compute_stats(blocks)
    print(json.dumps(stats, indent=2, sort_keys=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
