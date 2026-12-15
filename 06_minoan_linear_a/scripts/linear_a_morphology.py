import json, math, os, random, re, sys
from collections import Counter, defaultdict
import numpy as np

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
OUT_JSON = os.path.join(BASE, "linear_a_morphology.json")


def normalize_syl(s):
    """Strip subscript disambiguators only when comparing base phonetics? Keep exact syllabogram ID for morphology!"""
    return s.strip().upper()


def extract_affix_paradigms(words_syl_lists, min_stem_len=2):
    """
    Unsupervised Kober-Triplet & Prefix/Suffix Paradigm Extractor on CV syllabic word lists (unique types!).
    - A suffix paradigm: stem S (len >= min_stem_len) appearing with >= 2 distinct outcomes
      among {bare S, S + suf_1, S + suf_2, ...} (where suf is 1 syllable).
    - A prefix paradigm: stem S (len >= min_stem_len) appearing with >= 2 distinct outcomes
      among {bare S, pre_1 + S, pre_2 + S, ...} (where pre is 1 syllable).
    Returns rich metrics:
      - n_suffix_families, n_prefix_families, prefix_share_pct
      - productive_suffixes (count of alternating stem families per suffix)
      - productive_prefixes (count of alternating stem families per prefix)
      - exact stem family tables (Kober triplets & doublets!)
    """
    uniq = sorted(set(tuple(w) for w in words_syl_lists if len(w) >= min_stem_len))
    uniq_set = set(uniq)

    suf_stems = defaultdict(set)
    pre_stems = defaultdict(set)
    for w in uniq:
        if len(w) >= min_stem_len:
            suf_stems[w].add("Ø")
            pre_stems[w].add("Ø")
        if len(w) >= min_stem_len + 1:
            suf_stems[w[:-1]].add("-" + w[-1])
            pre_stems[w[1:]].add(w[0] + "-")

    suf_families = {st: sorted(affs) for st, affs in suf_stems.items() if len(affs) >= 2}
    pre_families = {st: sorted(affs) for st, affs in pre_stems.items() if len(affs) >= 2}

    suf_prod = Counter()
    for st, affs in suf_families.items():
        for a in affs:
            if a != "Ø":
                suf_prod[a] += 1

    pre_prod = Counter()
    for st, affs in pre_families.items():
        for a in affs:
            if a != "Ø":
                pre_prod[a] += 1

    # Also compute exact 1-syllable affix entropy reduction: H(initial) vs H(final) on words len >= 3
    w3 = [w for w in uniq if len(w) >= 3]
    def ent(items):
        c = Counter(items)
        n = len(items)
        return -sum((v / n) * math.log2(v / n) for v in c.values()) if n else 0.0

    h_init = ent([w[0] for w in w3])
    h_med = ent([s for w in w3 for s in w[1:-1]])
    h_fin = ent([w[-1] for w in w3])

    n_pre = len(pre_families)
    n_suf = len(suf_families)
    pre_share = 100.0 * n_pre / (n_pre + n_suf) if (n_pre + n_suf) > 0 else 0.0

    return {
        "n_unique_types": len(uniq),
        "n_suffix_families": n_suf,
        "n_prefix_families": n_pre,
        "n_suffix_triplets_ge3": sum(1 for v in suf_families.values() if len(v) >= 3),
        "n_prefix_triplets_ge3": sum(1 for v in pre_families.values() if len(v) >= 3),
        "prefix_share_pct": round(pre_share, 2),
        "H_initial_syl": round(h_init, 3),
        "H_medial_syl": round(h_med, 3),
        "H_final_syl": round(h_fin, 3),
        "top_suffixes": suf_prod.most_common(15),
        "top_prefixes": pre_prod.most_common(15),
        "suffix_families_sample": [
            {"stem": "-".join(st), "forms": affs}
            for st, affs in sorted(suf_families.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:30]
        ],
        "prefix_families_sample": [
            {"stem": "-".join(st), "forms": affs}
            for st, affs in sorted(pre_families.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:30]
        ],
    }


def perm_test_morphology(words_syl_lists, n_perm=400, seed=42):
    """
    Within-position syllable-shuffle permutation test (N=400):
    Preserves EXACT word lengths AND exact marginal frequency of every syllable at EVERY position
    (initial, medial, final) while destroying true stem+affix morphological pairing!
    """
    obs = extract_affix_paradigms(words_syl_lists)
    uniq = sorted(set(tuple(w) for w in words_syl_lists if len(w) >= 2))

    # Group by word length, shuffle columns independently within each length bucket!
    by_len = defaultdict(list)
    for w in uniq:
        by_len[len(w)].append(w)

    rng = random.Random(seed)
    null_suf, null_pre, null_pshare = [], [], []
    null_suf_ind = defaultdict(list)
    null_pre_ind = defaultdict(list)

    top_sufs = [k for k, _ in obs["top_suffixes"]]
    top_pres = [k for k, _ in obs["top_prefixes"]]

    for _ in range(n_perm):
        shuf_words = []
        for L, ws in by_len.items():
            cols = [[w[i] for w in ws] for i in range(L)]
            for c in cols:
                rng.shuffle(c)
            for row_i in range(len(ws)):
                shuf_words.append([cols[i][row_i] for i in range(L)])
        r = extract_affix_paradigms(shuf_words)
        null_suf.append(r["n_suffix_families"])
        null_pre.append(r["n_prefix_families"])
        null_pshare.append(r["prefix_share_pct"])
        sd = dict(r["top_suffixes"])
        pd = dict(r["top_prefixes"])
        for s in top_sufs:
            null_suf_ind[s].append(sd.get(s, 0))
        for p in top_pres:
            null_pre_ind[p].append(pd.get(p, 0))

    def zstat(val, arr):
        a = np.array(arr, dtype=float)
        sd = float(np.std(a, ddof=1))
        z = (val - float(np.mean(a))) / sd if sd > 0 else 0.0
        p = (sum(1 for x in arr if x >= val) + 1) / (len(arr) + 1)
        return {"obs": val, "null_mean": round(float(np.mean(a)), 2), "null_sd": round(sd, 2), "z": round(z, 2), "p": round(p, 4)}

    obs["perm_suffix_families"] = zstat(obs["n_suffix_families"], null_suf)
    obs["perm_prefix_families"] = zstat(obs["n_prefix_families"], null_pre)
    obs["perm_prefix_share_pct"] = zstat(obs["prefix_share_pct"], null_pshare)
    obs["suffix_z_table"] = [
        {"affix": s, **zstat(cnt, null_suf_ind[s])} for s, cnt in obs["top_suffixes"]
    ]
    obs["prefix_z_table"] = [
        {"affix": p, **zstat(cnt, null_pre_ind[p])} for p, cnt in obs["top_prefixes"]
    ]
    return obs


def reduplication_and_por(words_syl_lists):
    """Measure syllable reduplication (adjacent X-X like DI-DI-ZA-KE, A-SA-SA-RA-ME) and syllable POR."""
    uniq = sorted(set(tuple(w) for w in words_syl_lists if len(w) >= 2))
    adj_redup = [w for w in uniq if any(w[i] == w[i + 1] for i in range(len(w) - 1))]
    any_redup = [w for w in uniq if len(set(w)) < len(w)]

    pb, pt = Counter(), Counter()
    for w in uniq:
        for i in range(len(w)):
            for j in range(i + 1, len(w)):
                a, b = w[i], w[j]
                if a == b:
                    continue
                if a < b:
                    pb[(a, b)] += 1
                    pt[(a, b)] += 1
                else:
                    pt[(b, a)] += 1
    num = sum(tot * abs(2.0 * (pb[p] / tot) - 1.0) for p, tot in pt.items() if tot >= 5)
    den = sum(tot for tot in pt.values() if tot >= 5)
    por = num / den if den > 0 else 0.0
    return {
        "n_unique": len(uniq),
        "adj_syllable_redup_pct": round(100.0 * len(adj_redup) / len(uniq), 2) if uniq else 0.0,
        "any_syllable_repeat_pct": round(100.0 * len(any_redup) / len(uniq), 2) if uniq else 0.0,
        "syllable_POR": round(por, 4),
        "adj_redup_examples": ["-".join(w) for w in adj_redup[:20]],
    }


def self_test():
    lb = json.load(open(os.path.join(BASE, "linear_b_parsed.json"), encoding="utf-8"))
    # Clean Linear B running words (keep clean CV words without *)
    lb_syls = [
        [s.upper() for s in w.split("-")]
        for w in lb["running_words"]
        if "*" not in w and 2 <= len(w.split("-")) <= 7
    ]
    res = perm_test_morphology(lb_syls, n_perm=200, seed=42)
    z_suf = res["perm_suffix_families"]["z"]
    assert z_suf > 10.0, f"SELF-TEST FAIL: Linear B suffix families z={z_suf} (expected > +10)"
    assert res["prefix_share_pct"] < 50.0, f"SELF-TEST FAIL: Linear B should be suffix-dominant (<50%), got prefix_share={res['prefix_share_pct']}%"
    assert z_suf > res["perm_prefix_families"]["z"], f"SELF-TEST FAIL: Linear B suffix z ({z_suf}) should exceed prefix z ({res['perm_prefix_families']['z']})"
    print(
        f"SELF-TEST PASS (Linear B Mycenaean Greek): {res['n_unique_types']} unique words -> "
        f"{res['n_suffix_families']} suffix paradigms (z={z_suf:+.2f}) vs {res['n_prefix_families']} prefix paradigms "
        f"(z={res['perm_prefix_families']['z']:+.2f}), prefix share = {res['prefix_share_pct']:.1f}%"
    )
    return res, lb_syls


def main():
    if "--self-test" in sys.argv:
        self_test()
        return

    lb_res, lb_syls = self_test()

    la = json.load(open(os.path.join(BASE, "linear_a_parsed.json"), encoding="utf-8"))

    # Use transliteratedWords (resolves line wraps!) cleaned to pure multi-syllable words
    def extract_la_words(inscr_list):
        ws = []
        for r in inscr_list:
            for w in r["transliteratedWords"]:
                if "-" in w and "+" not in w and "?" not in w and "\U0001076b" not in w:
                    syls = [s.strip().upper() for s in w.split("-") if s.strip()]
                    if 2 <= len(syls) <= 8 and not any(s.isdigit() for s in syls):
                        ws.append(syls)
        return ws

    la_all = extract_la_words(la["inscriptions"])
    la_tablets = extract_la_words([r for r in la["inscriptions"] if r["support"] == "Tablet"])
    la_ritual = extract_la_words([r for r in la["inscriptions"] if r["support"] in ("Stone vessel", "Stone object", "Metal object") or "Za" in r["id"] or "Zf" in r["id"]])

    # Size-matched Linear B subsample (exact same unique-type count as Linear A!) for 100% fair comparison!
    rng_m = random.Random(42)
    lb_uniq_all = sorted(set(tuple(w) for w in lb_syls))
    la_uniq_n = len(set(tuple(w) for w in la_all))
    lb_matched = [list(w) for w in rng_m.sample(lb_uniq_all, min(la_uniq_n, len(lb_uniq_all)))]

    la_full_res = perm_test_morphology(la_all, n_perm=500, seed=42)
    la_tab_res = perm_test_morphology(la_tablets, n_perm=400, seed=43)
    lb_match_res = perm_test_morphology(lb_matched, n_perm=400, seed=44)

    redup = {
        "Linear_A_Full": reduplication_and_por(la_all),
        "Linear_A_Tablets": reduplication_and_por(la_tablets),
        "Linear_A_Ritual": reduplication_and_por(la_ritual),
        "Linear_B_Full": reduplication_and_por(lb_syls),
        "Linear_B_SizeMatched": reduplication_and_por(lb_matched),
    }

    out = {
        "Linear_A_Full": la_full_res,
        "Linear_A_Tablets": la_tab_res,
        "Linear_B_Full": lb_res,
        "Linear_B_SizeMatched": lb_match_res,
        "reduplication_and_por": redup,
    }
    json.dump(out, open(OUT_JSON, "w", encoding="utf-8"), indent=2)

    print("\n=== WORKSTREAM 3A: PREFIXING vs SUFFIXING ASYMMETRY (LINEAR A vs LINEAR B) ===")
    for name, r in [
        ("Linear_A_Full", la_full_res),
        ("Linear_A_Tablets", la_tab_res),
        ("Linear_B_SizeMatched", lb_match_res),
        ("Linear_B_Full", lb_res),
    ]:
        print(
            f"  {name:<22}: types={r['n_unique_types']:>4} | "
            f"SufFam={r['n_suffix_families']:>3} (z={r['perm_suffix_families']['z']:>+6.2f}) | "
            f"PreFam={r['n_prefix_families']:>3} (z={r['perm_prefix_families']['z']:>+6.2f}) | "
            f"PrefixShare={r['prefix_share_pct']:>5.1f}% (null {r['perm_prefix_share_pct']['null_mean']:.1f}%) | "
            f"H_init={r['H_initial_syl']:.2f} H_fin={r['H_final_syl']:.2f}"
        )

    print("\n=== WORKSTREAM 3B: TOP STATISTICALLY VERIFIED LINEAR A PREFIXES & SUFFIXES ===")
    print("  Top Prefixes:", [(x["affix"], x["obs"], f"z={x['z']:+.2f}") for x in la_full_res["prefix_z_table"][:10]])
    print("  Top Suffixes:", [(x["affix"], x["obs"], f"z={x['z']:+.2f}") for x in la_full_res["suffix_z_table"][:10]])
    print("  Linear A Kober Suffix Families (sample):", la_full_res["suffix_families_sample"][:10])
    print("  Linear A Kober Prefix Families (sample):", la_full_res["prefix_families_sample"][:10])

    print("\n=== WORKSTREAM 3C: SYLLABLE REDUPLICATION & POSITIONAL RIGIDITY ===")
    for k, v in redup.items():
        print(f"  {k:<22}: adj_redup={v['adj_syllable_redup_pct']:>5.2f}%, any_rep={v['any_syllable_repeat_pct']:>5.2f}%, POR={v['syllable_POR']:.4f}")


if __name__ == "__main__":
    main()
