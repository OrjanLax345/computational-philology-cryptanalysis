#!/usr/bin/env python3
"""Standalone read-only verification script for Catalogue #12238
(Polish General Staff Ref. "S" cipher telegrams, CAW-WBH I.301.8.632/3, pp. 54-72).

Attribution: Google Gemini (via Google Antigravity)
License: MIT (see accompanying LICENSE)

Usage:
  python verify_cat12238.py              # Read-only verification (exits 0 on pass)
  python verify_cat12238.py --write-json # Also writes cat12238_verified.json
"""
import argparse
import hashlib
import itertools
import json
import math
import pathlib
import random
from collections import Counter

UPSTREAM_TRANSCRIPTION_SHA256 = "f955adf25f9433daf1c1dca2924ffba5633a9585625c3105c991cea18df03ad5"

# Verbatim copy of upstream research/hunt_2026-12-23/wbh_x3/sztgen_transcription.txt
UPSTREAM_TRANSCRIPTION = """# CAW-WBH I.301.8.632 part 3, PDF pp. 54-73. Read once from page images 1,000 px wide by lane wbh_x3. First column = page | number | place | stamp date | groups
54|482|Moscow|31 Oct|48532 74263 51497 52648 15783 46193 54627 95816 69834 57241 98467 94682 82431
55|505|Moscow|7 Nov|68154 86237 64871 29483 93546 36829 71623
56|455|Bucharest|25 Oct|61728 ????? 97748 43795 52147 94162 92516 91258 83649 37416 32759 85729 97153 36214 61547 15839 18379 32467 47518 56491 96274 24367 23687 19423 36491 23569 45732 18756 95274 71634 31582 51863 57293 39258 93872 58471 62578 27496 36827 43215 29847 76235 82157 47928 83647 21765 12469 27638 34652
58|496|Tokyo|4 Nov|79485 64391 68795 13945 38142 38561 65742 82954 23419 84925 13854 46539 68915 58762 97143 29875 69587 63289 69813 18943 48976 64329 54921 96874 39718 97523 71695 49317 37641 32851 93724 46918 74163 14759 51476 53812 23487 67128 68429 74532 94726 17238 62487 56428 38261 73286 12748
59|481|Belgrade|31 Oct|43971 28917 56427 67528 25386 19264 19234 34586 73145 32541 86592 18452 64932 92763 41627 69485 39158 42378 38947 52831 94726 45783 86142 28637 82753 21358 63172 19427 67583 51247 67514 51472 86274 73542 39476 68794 59718 58973 75129
60|484|Belgrade|no stamp|31247 94756 61783 17493 91387 85432 91465 56174 21394 34829 15248 23167 93576 91768
61|467|Paris 86|29 Oct|69148 16489 39268 58472 37159 83946 75124 19728 19647 74923 64152 76952 57986 94678 16579 53194 34986 92847 84217 81964 81329 82719 47152 12796 19736 49782 32791 98714 71423 71952 92143 67128 17842 28341 52416 47851 51278 94652 16489 18469 64375 57986 58473 25738 83497 19827 76429 76583 53914 62715 63594 68241 29783 49167 27698 79263 51268 53987 19573 75918 58472 93187 28164 23816 61235 79135
62|477|Bucharest|31 Oct|93741 63825 64918 16592 26198 89246 57643 48351 63185 69532 97126 78235 83167 57184 23986 75923 15924 56281 62931 81362 76895 75481 41895 25368 41679 76921 98532 71532 54386 13968 26147 74319 79512 19428 92865 37498 58473 38495 95843 62137 56914 51946 17382 42783 34987 59431 83591
63|498|Helsinki|4 Nov|29413 43927 58317 26534 49615 92786 79862 39628 12389 67548 53621 51834 91547 32897 14576
64|469|Berlin|29 Oct|74218 69251 61784 56437 45173 75264 27158 92853 89634 67842 93854 25467 52149 96352 51829 26153 84937
65|378|Helsinki|2 Oct|48196 34967 39874 43678 73912 26789 95312
66|5699|Moscow|13 Oct|29374 37518 21697 14895 83159 51736 15498 59134 15794 96452 56731 57923 56437 21847 42831 74569 28173 12583 15762 27961 56982 72841 85713 31862
67|497|Tokyo|Nov (day not stamped)|39725 17643 16987 61873 93164 95428 79286 92854 72348 35946 87631 69571 58249 74356 59326 58691 86542 51642 64871 12753 87914 53489 97251 86152 65342 41568 16945 79825 78451 26179 51732
68|406|Paris 86|18 Oct|94781 26983 12394 72691 18347 12978 93567 28674 29765 45973 96521 37456 59347 85196 38926 17842 26931 92651 12856 76129 78152 58216 34691 16954 58497 78312 75281 49873 67591 46751 34761 83679 37542 23148 85246 93854 57369 53468 51736 84365 19256 29315 13796 28615 27543 27813 76819 51946 91287 97436 86549 34782 38165 39652 67138 69135
69|380|Moscow|3 Oct|81634 45327 93175 41835 91583 61798 61283 74839 31876 52671 15248 68341 43621 82975 65421 48273 78643 57241 98174 21358
70|390|Moscow|Oct (day unclear)|49853 32485 32518 91863 71263 95234 24867 63987 64713 98643 59618 68729 94872 48275 29674 59618 67923 79638 49726 87463 24936 95831 35726 15896 95837 56419 97218 27983 91684 71259 76589 79186 27956 78563 93842 72913 61324 21674 94582 37654 23649 23615 86752 65489 95768 91523 13987 98257 51873 68432 41352 65482 95782 21785 43152 78563 57681 58416 36819 54269 86359 98362 61452
71|405|Bucharest|18 Oct|45987 65718 57849 91237 58732 68275 19435 59628 72613 65149 43956 75132 47381 25739 47568 68437 43527 97243 29756 45932 95618 87293 78142 27194 73816 51623 85724 64732 93681 47935 91847 76143 65148 69387 61428 65792
72|399|Bucharest|15 Oct|28763 65428 56814 14826 37458 98245 14628 15924 61759 95648 68792 49765 76825 87913 73149 48125 15479
73|376|Bucharest|1 Oct|26470 42932 80378 95482 65148 19453 45229 49589 16291 63151 07292 61430 19601 97208 50965 06322 01799 24749 75960 75293 74321 36582
"""

# Original typed layer of PDF p. 57 (folio 314, blue pencil "16 do 18."),
# verified at 4x-6x native resolution from CAW-WBH I.301.8.632/3 p. 57:
# - idx 21 (row 2, col 11): originally typed ".3527", later penciled "4" over ".",
#   boxed in blue, and crossed out / marked "#" in graphite.
# - idx 24 (row 3, col 3): originally typed "7..43", later penciled "6" and "1" over ".."
#   and boxed in graphite (matching p. 71 idx 31 = 76143).
P57_TYPED_ORIG = [
    "5..24", "4975.", "25739", "29473", "2794.", "..352", "..573", ".9.42", ".4.92", "2.74.", ".3975",
    "3745.", "74..2", "7...2", ".953.", "5.47.", "43527", "239.5", "95.3.", "9.3..", "7259.", ".3527",
    "9.432", "54..9", "7..43", "249.5", ".73.5", ".74.9", "47.3.", "4.92.", ".294.", "2...9", "4.5.7",
    "394..", "9.523", ".3.9.", "5.974", "92.5.", ".39.4", ".974.", "5.29.", "..35.", "97.34", "79532",
    "9.3..",
]

# Alternative reading treating row 2 col 11 as edited "43527" (75/225 dots, 43 distinct patterns)
P57_WITH_R2C11_AS_43527 = ["43527" if i == 21 else g for i, g in enumerate(P57_TYPED_ORIG)]

# Packet numbers (1..20) written in pencil in the top-right corner of pp. 54-73 (sorted by post; #17 missing)
PACKET_NUMBERS = {
    58: 1, 67: 2,
    68: 3, 61: 4,
    55: 5, 54: 6, 66: 7, 70: 8, 69: 9,
    63: 10, 65: 11,
    64: 12,
    60: 13, 59: 14,
    62: 15, 56: 16, 71: 18, 72: 19, 73: 20,
}

N_SPACE = 15120  # P(9, 5) = 9 * 8 * 7 * 6 * 5
FACT_9 = 362880  # 9! = |S_9|


def is_valid_5distinct(grp):
    return len(grp) == 5 and "?" not in grp and "0" not in grp and grp.isdigit() and len(set(grp)) == 5


def load_corpus():
    sha = hashlib.sha256(UPSTREAM_TRANSCRIPTION.encode("utf-8")).hexdigest()
    assert sha == UPSTREAM_TRANSCRIPTION_SHA256, f"Transcription SHA mismatch: {sha}"
    msgs_18 = []
    p73 = None
    for line in UPSTREAM_TRANSCRIPTION.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p_str, num, place, date, grps_str = line.split("|")
        rec = {
            "page": int(p_str),
            "number": num,
            "place": place,
            "post": place.split()[0],
            "date": date,
            "packet_no": PACKET_NUMBERS.get(int(p_str)),
            "raw_groups": grps_str.split(),
        }
        if rec["page"] == 73:
            p73 = rec
        else:
            msgs_18.append(rec)
    return msgs_18, p73


def strict_match_p57(pat, grp):
    if not is_valid_5distinct(grp):
        return False
    return all((b in "168") if a == "." else (a == b) for a, b in zip(pat, grp))


def hg_ge(pop, succ, draws, k_min):
    if k_min <= 0:
        return 1.0
    denom = math.comb(pop, draws)
    return sum(
        math.comb(succ, k) * math.comb(pop - succ, draws - k)
        for k in range(k_min, min(succ, draws) + 1)
    ) / denom


def mv_hg_ge(pop, m1, m2, draws, k1_min, k2_min):
    denom = math.comb(pop, draws)
    m3 = pop - m1 - m2
    tot = 0
    for k1 in range(k1_min, min(m1, draws) + 1):
        for k2 in range(k2_min, min(m2, draws - k1) + 1):
            k3 = draws - k1 - k2
            if 0 <= k3 <= m3:
                tot += math.comb(m1, k1) * math.comb(m2, k2) * math.comb(m3, k3)
    return tot / denom


def draw_mvhg_nodot_and_dot(rng, pop, m_nd, m_dt, draws):
    """Exact draw from multivariate hypergeometric(pop, m_nd, m_dt, draws) exploiting symmetry."""
    x1 = 0
    rem_pop = pop
    rem_k = draws
    for _ in range(m_nd):
        if rng.random() * rem_pop < rem_k:
            x1 += 1
            rem_k -= 1
        rem_pop -= 1
    x2 = 0
    if x1 >= 2:
        rem_pop2 = pop - m_nd
        rem_m2 = m_dt
        for _ in range(draws - x1):
            if rng.random() * rem_pop2 < rem_m2:
                x2 += 1
                rem_m2 -= 1
            rem_pop2 -= 1
    return x1, x2


def exact_s9_scan(groups_a, groups_b):
    """Exact scan over all 9! = 362,880 digit permutations S_9 via partial-injection voting."""
    set_a = list(dict.fromkeys(groups_a))
    set_b = list(dict.fromkeys(groups_b))
    votes = Counter()
    all9 = set("123456789")
    for a in set_a:
        rem_a = tuple(sorted(all9 - set(a)))
        idx_rem = [ord(c) - 49 for c in rem_a]
        for b in set_b:
            base = [None] * 9
            for k in range(5):
                base[ord(a[k]) - 49] = b[k]
            rem_b = sorted(all9 - set(b))
            for perm in itertools.permutations(rem_b):
                p = base[:]
                for idx, val in zip(idx_rem, perm):
                    p[idx] = val
                votes[tuple(p)] += 1
    if not votes:
        return 0, 0, None, []
    top = votes.most_common(5)
    best_pi = "".join(top[0][0])
    best_hits = top[0][1]
    runner_up = top[1][1] if len(top) > 1 else 0
    return best_hits, runner_up, best_pi, [("".join(k), v) for k, v in top]


def inv_perm(pi):
    mp = {v: str(i + 1) for i, v in enumerate(pi)}
    return "".join(mp[str(d)] for d in range(1, 10))


def comp_perm(p2, p1):
    return "".join(p2[int(c) - 1] for c in p1)


def perm_cycles(pi):
    seen = set()
    out = []
    for d in "123456789":
        if d in seen:
            continue
        cyc = []
        cur = d
        while cur not in seen:
            seen.add(cur)
            cyc.append(cur)
            cur = pi[int(cur) - 1]
        out.append("(" + "".join(cyc) + ")")
    return "".join(out)


def run_verification():
    msgs, p73 = load_corpus()
    assert len(msgs) == 18

    by_page = {}
    body_by_page = {}
    anomalies = []
    for m in msgs:
        valid = [g for g in m["raw_groups"] if is_valid_5distinct(g)]
        for i, g in enumerate(m["raw_groups"]):
            if not is_valid_5distinct(g):
                anomalies.append((m["page"], i, g))
        m["valid_groups"] = valid
        m["body_groups"] = valid[1:-1]
        by_page[m["page"]] = valid
        body_by_page[m["page"]] = valid[1:-1]

    raw_total = sum(len(m["raw_groups"]) for m in msgs)
    valid_total = sum(len(m["valid_groups"]) for m in msgs)
    body_total = sum(len(m["body_groups"]) for m in msgs)
    assert raw_total == 568 and valid_total == 566 and body_total == 530
    assert anomalies == [(56, 1, "?????"), (56, 2, "97748")]

    # p. 73 (Cat #12239) shape separation
    p73_non_distinct = sum(1 for g in p73["raw_groups"] if not is_valid_5distinct(g))
    assert len(p73["raw_groups"]) == 22 and p73_non_distinct == 16

    # 1. Opening-indicator check
    firsts = [m["valid_groups"][0] for m in msgs]
    body_set = {g for m in msgs for g in m["valid_groups"][1:]}
    assert len(set(firsts)) == 18
    first_in_body = [g for g in firsts if g in body_set]
    assert len(first_in_body) == 0

    # 2. Stratified repeat-rate IC + Monte Carlo
    ic_stats = {}
    for label, key in [("all_valid_566", "valid_groups"), ("body_only_530", "body_groups")]:
        sm_r = sm_p = sp_r = sp_p = dp_r = dp_p = 0
        for i in range(len(msgs)):
            gsi = msgs[i][key]
            for j in range(i, len(msgs)):
                gsj = msgs[j][key]
                if i == j:
                    sm_p += len(gsi) * (len(gsi) - 1) // 2
                    sm_r += sum(v * (v - 1) // 2 for v in Counter(gsi).values())
                else:
                    np = len(gsi) * len(gsj)
                    ci, cj = Counter(gsi), Counter(gsj)
                    nr = sum(ci[g] * cj[g] for g in ci if g in cj)
                    if msgs[i]["post"] == msgs[j]["post"]:
                        sp_p += np
                        sp_r += nr
                    else:
                        dp_p += np
                        dp_r += nr
        ic_stats[label] = {
            "same_msg": {"repeats": sm_r, "pairs": sm_p, "exp": round(sm_p / N_SPACE, 4), "ratio": round(sm_r / (sm_p / N_SPACE), 2)},
            "same_post_diff_msg": {"repeats": sp_r, "pairs": sp_p, "exp": round(sp_p / N_SPACE, 4), "ratio": round(sp_r / (sp_p / N_SPACE), 2)},
            "within_post": {"repeats": sm_r + sp_r, "pairs": sm_p + sp_p, "exp": round((sm_p + sp_p) / N_SPACE, 4), "ratio": round((sm_r + sp_r) / ((sm_p + sp_p) / N_SPACE), 2)},
            "between_post": {"repeats": dp_r, "pairs": dp_p, "exp": round(dp_p / N_SPACE, 4), "ratio": round(dp_r / (dp_p / N_SPACE), 2)},
        }

    rng_ic = random.Random(42)
    lens_all = [len(m["valid_groups"]) for m in msgs]
    post_lens = Counter()
    for m in msgs:
        post_lens[m["post"]] += len(m["valid_groups"])
    n_sim_ic = 5000
    ge5_sm = ge3_mx = ge8_wp = 0
    for _ in range(n_sim_ic):
        sm = mx = 0
        for L in lens_all:
            c = Counter(rng_ic.choices(range(N_SPACE), k=L))
            r = sum(v * (v - 1) // 2 for v in c.values())
            sm += r
            mx = max(mx, r)
        wp = 0
        for L in post_lens.values():
            c = Counter(rng_ic.choices(range(N_SPACE), k=L))
            wp += sum(v * (v - 1) // 2 for v in c.values())
        if sm >= 5:
            ge5_sm += 1
        if mx >= 3:
            ge3_mx += 1
        if wp >= 8:
            ge8_wp += 1

    lam_41 = (ic_stats["all_valid_566"]["between_post"]["pairs"] / N_SPACE) * 4.1
    p_le10_single_cb = sum(math.exp(-lam_41) * lam_41 ** k / math.factorial(k) for k in range(11))

    # 3. Exact deduplicated hypergeometric, MVHG & Monte Carlo for p. 57 vs ALL 18 telegrams
    assert len(P57_TYPED_ORIG) == 45
    for g in P57_TYPED_ORIG:
        vis = [c for c in g if c != "."]
        assert len(g) == 5 and len(vis) == len(set(vis)) and all(c in "234579" for c in vis)

    distinct_k_list = [len(set(m["valid_groups"])) for m in msgs]
    p71_idx = next(i for i, m in enumerate(msgs) if m["page"] == 71)
    assert distinct_k_list[p71_idx] == 36

    p57_models = {}
    for model_key, pat_list in [
        ("model_A_typed_orig_r2c11_dot3527", P57_TYPED_ORIG),
        ("model_B_r2c11_as_43527", P57_WITH_R2C11_AS_43527),
    ]:
        uniq_pats = list(dict.fromkeys(pat_list))
        dot_dist_tokens = dict(sorted(Counter(g.count(".") for g in pat_list).items()))
        dot_dist_distinct = dict(sorted(Counter(g.count(".") for g in uniq_pats).items()))
        dots_total = sum(g.count(".") for g in pat_list)
        m_nodot = sum(1 for g in uniq_pats if g.count(".") == 0)
        m_dot = sum(math.perm(3, g.count(".")) for g in uniq_pats if g.count(".") > 0)
        m_total = m_nodot + m_dot

        per_msg = []
        for m in msgs:
            u_msg = list(dict.fromkeys(m["valid_groups"]))
            K = len(u_msg)
            u_nodot = [(pat, g) for pat in uniq_pats if pat.count(".") == 0 for g in u_msg if strict_match_p57(pat, g)]
            u_dot = [(pat, g) for pat in uniq_pats if pat.count(".") > 0 for g in u_msg if strict_match_p57(pat, g)]
            per_msg.append({
                "page": m["page"],
                "number": m["number"],
                "post": m["post"],
                "date": m["date"],
                "distinct_groups": K,
                "distinct_nodot_hits": len(u_nodot),
                "distinct_dot_hits": len(u_dot),
                "matches": [f"{pat}=={g}" for pat, g in (u_nodot + u_dot)],
            })

        p_nd_71 = hg_ge(N_SPACE, m_nodot, 36, 2)
        p_all_71 = hg_ge(N_SPACE, m_total, 36, 3)
        p_joint_71 = mv_hg_ge(N_SPACE, m_nodot, m_dot, 36, 2, 1)
        p_nd_union18 = sum(hg_ge(N_SPACE, m_nodot, K, 2) for K in distinct_k_list)
        p_joint_union18 = sum(mv_hg_ge(N_SPACE, m_nodot, m_dot, K, 2, 1) for K in distinct_k_list)
        p57_models[model_key] = {
            "tokens": len(pat_list),
            "distinct_patterns": len(uniq_pats),
            "dots_total": dots_total,
            "dot_fraction": round(dots_total / 225.0, 4),
            "dot_dist_tokens": dot_dist_tokens,
            "dot_dist_distinct": dot_dist_distinct,
            "disjoint_match_space": {"nodot": m_nodot, "dotted": m_dot, "total": m_total},
            "p71_nodot_ge2_hg": p_nd_71,
            "p71_nodot_ge2_bonf18": min(1.0, 18 * p_nd_71),
            "p71_nodot_ge2_union18": p_nd_union18,
            "p71_total_ge3_hg": p_all_71,
            "p71_total_ge3_bonf18": min(1.0, 18 * p_all_71),
            "p71_joint_nodot2_dot1_mvhg": p_joint_71,
            "p71_joint_nodot2_dot1_bonf18": min(1.0, 18 * p_joint_71),
            "p71_joint_nodot2_dot1_union18": p_joint_union18,
            "other_17_msgs_total_distinct_hits": sum(r["distinct_nodot_hits"] + r["distinct_dot_hits"] for r in per_msg if r["page"] != 71),
            "per_msg_hits": [r for r in per_msg if (r["distinct_nodot_hits"] + r["distinct_dot_hits"]) > 0],
        }

    # Exact Monte Carlo (N=50,000, Model A, all 18 telegrams simultaneously)
    rng_p57 = random.Random(2026)
    n_mc_p57 = 50000
    mc_nd_p71 = mc_nd_any18 = mc_jt_p71 = mc_jt_any18 = 0
    for _ in range(n_mc_p57):
        any_nd = any_jt = False
        for idx_m, K in enumerate(distinct_k_list):
            x1, x2 = draw_mvhg_nodot_and_dot(rng_p57, N_SPACE, 4, 204, K)
            if x1 >= 2:
                any_nd = True
                if idx_m == p71_idx:
                    mc_nd_p71 += 1
                if x2 >= 1:
                    any_jt = True
                    if idx_m == p71_idx:
                        mc_jt_p71 += 1
        if any_nd:
            mc_nd_any18 += 1
        if any_jt:
            mc_jt_any18 += 1

    # 4. BREAKTHROUGH #1: Exact 45/45 index-by-index proof p. 56 (#16) -> p. 57 ("16 do 18.") -> p. 71 (#18)
    pi_56_71 = "798543162"  # 1->7, 2->9, 3->8, 4->5, 5->4, 6->3, 7->1, 8->6, 9->2
    tr_56_71 = str.maketrans("123456789", pi_56_71)
    p56_body = body_by_page[56]
    assert len(p56_body) == 45
    for i, (g56, pat57) in enumerate(zip(p56_body, P57_TYPED_ORIG)):
        mapped = g56.translate(tr_56_71)
        masked = "".join("." if c in "168" else c for c in mapped)
        assert masked == pat57, f"p56->p57 mismatch at {i}: {g56}->{mapped}->{masked} != {pat57}"
    # Verify r2c11 (.3527) = p56_body[21] = 36491 -> 83527 (NOT 43527!)
    assert p56_body[21] == "36491" and p56_body[21].translate(tr_56_71) == "83527"
    # Verify r3c3 (7..43 -> penciled 76143) = p56_body[24] = 18756 -> 76143 == p71[31]
    assert p56_body[24] == "18756" and p56_body[24].translate(tr_56_71) == "76143"
    assert by_page[71][31] == "76143"
    log10_e_56_57 = sum(math.log10(math.perm(3, g.count(".")) / N_SPACE) for g in P57_TYPED_ORIG) + math.log10(math.perm(9, 6))
    p56_to_p71_hits = [
        (i + 1, g, g.translate(tr_56_71), by_page[71].index(g.translate(tr_56_71)))
        for i, g in enumerate(p56_body)
        if g.translate(tr_56_71) in body_by_page[71]
    ]
    assert len(p56_to_p71_hits) == 3

    # 5. BREAKTHROUGH #2: Exact full S_9 scan p. 68 (#406 Paris 18 Oct) <-> p. 71 (#405 Bucharest 18 Oct)
    h_68_71, ru_68_71, pi_68_71, top_68_71 = exact_s9_scan(body_by_page[68], body_by_page[71])
    assert h_68_71 == 10 and ru_68_71 == 4 and pi_68_71 == "286417593"
    tr_68_71 = str.maketrans("123456789", pi_68_71)
    matches_68_71 = [
        {"p68_idx": i + 1, "p68_grp": g, "p71_idx": by_page[71].index(g.translate(tr_68_71)), "p71_grp": g.translate(tr_68_71)}
        for i, g in enumerate(body_by_page[68])
        if g.translate(tr_68_71) in body_by_page[71]
    ]
    assert any(m["p68_idx"] == 3 and m["p71_grp"] == "58732" for m in matches_68_71)
    p_hg_68_71 = hg_ge(N_SPACE, len(set(body_by_page[71])), len(set(body_by_page[68])), 10)
    # Verify S_5 = id is uniquely optimal
    s5_68_71 = max(
        (sum(1 for g in set(body_by_page[68]) if "".join(g.translate(tr_68_71)[k] for k in sp) in set(body_by_page[71])), sp)
        for sp in itertools.permutations(range(5))
    )
    assert s5_68_71 == (10, (0, 1, 2, 3, 4))

    # 6. BREAKTHROUGH #3: Exact full S_9 scan p. 59 (#481 Belgrade 31 Oct) <-> p. 60 (#484 Belgrade)
    h_59_60, ru_59_60, pi_59_60, top_59_60 = exact_s9_scan(body_by_page[59], body_by_page[60])
    assert h_59_60 == 6 and ru_59_60 == 3 and pi_59_60 == "549172863"
    tr_59_60 = str.maketrans("123456789", pi_59_60)
    matches_59_60 = [
        {"p59_idx": i + 1, "p59_grp": g, "p60_idx": by_page[60].index(g.translate(tr_59_60)), "p60_grp": g.translate(tr_59_60)}
        for i, g in enumerate(body_by_page[59])
        if g.translate(tr_59_60) in body_by_page[60]
    ]
    assert [m["p59_idx"] for m in matches_59_60] == [11, 12, 13, 14, 15, 16]
    assert [m["p60_idx"] for m in matches_59_60] == [7, 8, 9, 10, 11, 12]
    p_hg_59_60 = hg_ge(N_SPACE, len(set(body_by_page[60])), len(set(body_by_page[59])), 6)
    e_contig_59_60 = FACT_9 * (len(body_by_page[59]) - 5) * (len(body_by_page[60]) - 5) / (N_SPACE ** 6)

    # 7. Full all-pairs (153 pairs) body-only S_9 scan to confirm no other pairs exceed noise floor
    pages = sorted(body_by_page)
    pair_top = []
    for i1 in range(len(pages)):
        for i2 in range(i1 + 1, len(pages)):
            p1, p2 = pages[i1], pages[i2]
            mx, ru, pi, _ = exact_s9_scan(body_by_page[p1], body_by_page[p2])
            p_hg = hg_ge(N_SPACE, len(set(body_by_page[p2])), len(set(body_by_page[p1])), mx)
            pair_top.append({
                "p1": p1, "p2": p2, "hits": mx, "runner_up": ru,
                "pi": pi, "hg_single": p_hg, "e_s9": p_hg * FACT_9,
                "e_s9_x153": p_hg * FACT_9 * 153,
            })
    pair_top.sort(key=lambda r: r["e_s9"])
    assert pair_top[0]["p1"] == 68 and pair_top[0]["p2"] == 71 and pair_top[0]["hits"] == 10
    assert pair_top[1]["p1"] == 59 and pair_top[1]["p2"] == 60 and pair_top[1]["hits"] == 6
    assert pair_top[2]["e_s9_x153"] > 1.0  # 3rd-best pair is consistent with noise across 153 pairs

    # 8. Aligned Cluster C71 (p56 + p68 + p71 in canonical p. 71 key) crystallization check
    c71_body = set(body_by_page[71]) | {g.translate(tr_56_71) for g in body_by_page[56]} | {g.translate(tr_68_71) for g in body_by_page[68]}
    assert len(c71_body) == 120
    c71_scan = []
    for p in pages:
        if p in (56, 68, 71):
            continue
        mx, ru, pi, _ = exact_s9_scan(body_by_page[p], list(c71_body))
        p_hg = hg_ge(N_SPACE, len(c71_body), len(set(body_by_page[p])), mx)
        c71_scan.append({"page": p, "hits": mx, "e_s9": p_hg * FACT_9, "pi": pi})
    c71_scan.sort(key=lambda r: r["e_s9"])
    assert c71_scan[0]["e_s9"] > 0.5  # Remaining 15 messages sit below the 9!-key noise floor

    # 9. Negative control: constant shift mod 9 across all valid pairs
    shift_counts = Counter()
    for i in range(len(msgs)):
        gsi = msgs[i]["valid_groups"]
        for j in range(i, len(msgs)):
            gsj = msgs[j]["valid_groups"]
            for a in range(len(gsi)):
                da = [int(c) - 1 for c in gsi[a]]
                for b in range(a + 1 if i == j else 0, len(gsj)):
                    db = [int(c) - 1 for c in gsj[b]]
                    diffs = {(db[t] - da[t]) % 9 for t in range(5)}
                    if len(diffs) == 1:
                        shift_counts[diffs.pop()] += 1

    pi_56_68 = comp_perm(inv_perm(pi_68_71), pi_56_71)

    report = {
        "target": "Catalogue #12238 (CAW-WBH I.301.8.632/3, pp. 54-72)",
        "attribution": "Google Gemini (via Google Antigravity)",
        "verdict": "SUPERENCIPHERMENT_BROKEN_CODEBOOK_OPEN",
        "upstream_transcription_sha256": UPSTREAM_TRANSCRIPTION_SHA256,
        "inventory": {
            "telegrams": 18,
            "raw_tokens": raw_total,
            "valid_5distinct_1_to_9": valid_total,
            "body_groups_excl_open_close": body_total,
            "p56_overtype_anomalies": anomalies,
            "p73_cat12239_groups": len(p73["raw_groups"]),
            "p73_cat12239_with_zero_or_repeat": p73_non_distinct,
            "opening_groups_unique": 18,
            "opening_groups_in_any_body": 0,
            "packet_numbers_1_to_20_missing": [17],
        },
        "stratified_ic": ic_stats,
        "ic_monte_carlo_5000": {
            "p_same_msg_ge5": ge5_sm / n_sim_ic,
            "p_max_single_msg_ge3": ge3_mx / n_sim_ic,
            "p_within_post_ge8": ge8_wp / n_sim_ic,
            "single_4_1x_codebook_exp_between_post": round(lam_41, 2),
            "single_4_1x_codebook_poisson_p_le10": p_le10_single_cb,
        },
        "p57_exact_deduplicated_stats": {
            "models": p57_models,
            "monte_carlo_50000_model_A": {
                "n_trials": n_mc_p57,
                "p71_nodot_ge2": mc_nd_p71 / n_mc_p57,
                "any18_nodot_ge2": mc_nd_any18 / n_mc_p57,
                "p71_joint_nodot2_dot1": mc_jt_p71 / n_mc_p57,
                "any18_joint_nodot2_dot1": mc_jt_any18 / n_mc_p57,
            },
        },
        "superencipherment_break": {
            "mechanism": "Single shared 15,120-group distinct-digit (1-9, no 0) codebook superenciphered by a per-message constant monoalphabetic digit substitution pi in S_9 (S_5 position permutation = identity), framed by unnumbered opening and closing indicator groups.",
            "link_1_p56_p57_p71": {
                "p56_to_p57_exact_order_matches": "45/45",
                "p56_to_p57_log10_e_value": round(log10_e_56_57, 2),
                "partial_6digit_map_p56_to_p71": {"1": "7", "2": "9", "4": "5", "5": "4", "6": "3", "9": "2"},
                "masked_digits_p56_to_p71": {"p56_source": ["3", "7", "8"], "p71_target": ["1", "6", "8"]},
                "resolved_3digit_completion_via_76143": {"3": "8", "7": "1", "8": "6"},
                "full_pi_56_to_71": pi_56_71,
                "cycles_56_to_71": perm_cycles(pi_56_71),
                "r2c11_resolution": {"p56_idx": 22, "p56_grp": "36491", "p57_typed": ".3527", "true_p71_key": "83527", "note": "Analyst penciled 4 over dot, boxed blue, then crossed out with #."},
                "p56_to_p71_shared_groups": [{"p56_idx": a, "p56_grp": b, "p71_grp": c, "p71_idx": d} for a, b, c, d in p56_to_p71_hits],
            },
            "link_2_p68_p71": {
                "full_pi_68_to_71": pi_68_71,
                "cycles_68_to_71": perm_cycles(pi_68_71),
                "derived_pi_56_to_68": pi_56_68,
                "cycles_56_to_68": perm_cycles(pi_56_68),
                "body_hits": h_68_71,
                "runner_up_hits": ru_68_71,
                "hg_single_perm": p_hg_68_71,
                "e_value_x362880": p_hg_68_71 * FACT_9,
                "e_value_x362880_x153": p_hg_68_71 * FACT_9 * 153,
                "contiguous_bigrams": ["p68[24..25]->p71[6..7]", "p68[27..28]->p71[10..11]"],
                "explains_p71_blue_circled_58732": "p68[3]=72691 -> p71[4]=58732",
                "matches": matches_68_71,
            },
            "link_3_p59_p60": {
                "full_pi_59_to_60": pi_59_60,
                "cycles_59_to_60": perm_cycles(pi_59_60),
                "body_hits": h_59_60,
                "runner_up_hits": ru_59_60,
                "all_6_contiguous": True,
                "hg_unordered_single_perm": p_hg_59_60,
                "e_value_unordered_x362880": p_hg_59_60 * FACT_9,
                "e_value_unordered_x362880_x153": p_hg_59_60 * FACT_9 * 153,
                "e_value_contiguous_6run_x362880": e_contig_59_60,
                "matches": matches_59_60,
            },
            "all_153_pairs_top5": pair_top[:5],
            "aligned_c71_distinct_body_groups": len(c71_body),
            "c71_remaining_15_msgs_best_e_s9": c71_scan[0]["e_s9"],
        },
        "negative_controls": {
            "shift_mod_9_pairs": dict(sorted(shift_counts.items())),
        },
    }

    print(f"Corpus verified (SHA-256={UPSTREAM_TRANSCRIPTION_SHA256[:16]}...): 18 telegrams, {valid_total} valid groups ({body_total} body), 2 p56 overtype anomalies.")
    print(f"Opening indicators: 18/18 unique, 0/18 in any body. Cat #12239 (p. 73): 22 groups (16 with 0/repeat).")
    print(f"Stratified IC (body-only): same-msg {ic_stats['body_only_530']['same_msg']['ratio']:.2f}x vs between-post {ic_stats['body_only_530']['between_post']['ratio']:.2f}x (single 4.1x codebook P={p_le10_single_cb:.2e}).")
    mA = p57_models["model_A_typed_orig_r2c11_dot3527"]
    print(f"p. 57 vs p. 71 (Model A, 76/225 dots, M=208): nodot>=2 HG={mA['p71_nodot_ge2_hg']:.3e} (Bonf18={mA['p71_nodot_ge2_bonf18']:.3e}, Union18={mA['p71_nodot_ge2_union18']:.3e}, MC50k={mc_nd_any18/n_mc_p57:.3e}); joint MVHG={mA['p71_joint_nodot2_dot1_mvhg']:.3e} (Union18={mA['p71_joint_nodot2_dot1_union18']:.3e}, MC50k={mc_jt_any18/n_mc_p57:.3e}).")
    print(f"BREAK #1 (p56 -> p57 -> p71): 45/45 EXACT order match (log10 E = {log10_e_56_57:.1f}); pi_56_71={pi_56_71} {perm_cycles(pi_56_71)}; r2c11=.3527=p56[22]=36491->83527; r3c3=7..43=p56[25]=18756->76143.")
    print(f"BREAK #2 (p68 -> p71): 10 exact body hits (runner-up 4), 2 contiguous bigrams, pi_68_71={pi_68_71} {perm_cycles(pi_68_71)}, HG={p_hg_68_71:.3e}, E_x362880={p_hg_68_71*FACT_9:.3e}, E_x362880x153={p_hg_68_71*FACT_9*153:.3e}. Explains p71[4]=58732!")
    print(f"BREAK #3 (p59 -> p60): 6 CONSECUTIVE body hits (runner-up 3), pi_59_60={pi_59_60} {perm_cycles(pi_59_60)}, unordered E_x362880={p_hg_59_60*FACT_9:.3e}, contiguous E={e_contig_59_60:.3e}.")
    print(f"All-153-pair S_9 scan & 120-group C71 crystallization: 3rd-best pair E={pair_top[2]['e_s9']:.3f}, best remaining vs C71 E={c71_scan[0]['e_s9']:.3f} (noise floor).")
    print("ALL CHECKS PASSED.")
    return report


def main():
    parser = argparse.ArgumentParser(description="Read-only verification for Catalogue #12238.")
    parser.add_argument("--write-json", action="store_true", help="Write cat12238_verified.json alongside this script.")
    args = parser.parse_args()
    report = run_verification()
    if args.write_json:
        out_path = pathlib.Path(__file__).resolve().parent / "cat12238_verified.json"
        out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"Wrote {out_path.name}")


if __name__ == "__main__":
    main()
