import json, math, os, re, random
from collections import Counter, defaultdict
import numpy as np
from scipy import stats

BASE = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\enochian_work"
CORPUS = json.load(open(os.path.join(BASE, "enochian_corpus.json"), encoding="utf-8"))
OUT_PATH = os.path.join(BASE, "enochian_grammar_report.json")


def clean_words(s):
    return re.findall(r"[a-z]+", (s or "").lower())


def build_dict_lookup(dictionary):
    lookup = defaultdict(set)
    for k, v in dictionary.items():
        w = v["norm"]
        for m in v["meanings"]:
            for gw in clean_words(m):
                if len(gw) >= 2:
                    lookup[w].add(gw)
    return lookup


def test_word_order_isomorphism(calls, lookup):
    """
    Test whether Enochian Calls follow Early Modern English SVO word order 1-to-1.
    1) Token-count ratio between Enochian words and Dee's word-by-word English gloss units.
    2) Monotonicity (Kendall tau) of dictionary-matched token anchors in Enochian vs Dee's English stream,
       compared against 1,000 random permutations.
    """
    ratios = []
    taus = []
    inversions = 0
    total_pairs = 0
    per_call = []

    for cl in calls[:18]:  # Calls 1-18 have Dee's exact glosses in keys.csv
        etoks = cl["tokens"]
        egloss_units = cl["dee_english_glosses"]
        if not egloss_units:
            continue
        ratio = len(etoks) / max(1, len(egloss_units))
        ratios.append(ratio)

        # Build aligned anchor positions using unambiguous gloss-word matches
        eng_words = clean_words(cl["dee_english_text"])
        anchors = []
        used_eng = set()
        # Greedy monotonic-neutral best match: find unique/closest match for each Enochian token
        for ei, et in enumerate(etoks):
            cands = lookup.get(et, set())
            if not cands:
                continue
            # Find indices in eng_words matching any candidate meaning
            matches = [idx for idx, ew in enumerate(eng_words) if ew in cands and idx not in used_eng]
            if len(matches) == 1:
                anchors.append((ei, matches[0]))
                used_eng.add(matches[0])
            elif len(matches) > 1:
                # Pick closest proportional position only if we track unbiasedly? No — to avoid bias,
                # test ONLY unambiguous (unique) word matches in the call!
                pass

        if len(anchors) >= 6:
            xs = [a[0] for a in anchors]
            ys = [a[1] for a in anchors]
            tau, pval = stats.kendalltau(xs, ys)
            taus.append(float(tau))
            # Count strict inversions
            for i in range(len(anchors)):
                for j in range(i + 1, len(anchors)):
                    total_pairs += 1
                    if (ys[j] - ys[i]) < 0:
                        inversions += 1
            per_call.append({
                "call_id": cl["call_id"],
                "n_enoch": len(etoks),
                "n_dee_gloss_units": len(egloss_units),
                "ratio": round(ratio, 3),
                "n_unique_anchors": len(anchors),
                "kendall_tau": round(float(tau), 4),
            })

    # Permutation control (N=1000) for mean Kendall tau
    rng = random.Random(42)
    obs_tau = float(np.mean(taus)) if taus else 0.0
    perm_taus = []
    anchor_lens = [p["n_unique_anchors"] for p in per_call]
    for _ in range(1000):
        pt = []
        for L in anchor_lens:
            xs = list(range(L))
            ys = list(range(L))
            rng.shuffle(ys)
            t, _ = stats.kendalltau(xs, ys)
            pt.append(float(t))
        perm_taus.append(float(np.mean(pt)))
    mu, sd = float(np.mean(perm_taus)), float(np.std(perm_taus)) + 1e-9
    z_tau = (obs_tau - mu) / sd

    return {
        "mean_enoch_to_gloss_unit_ratio": round(float(np.mean(ratios)), 4),
        "sd_ratio": round(float(np.std(ratios)), 4),
        "mean_kendall_tau": round(obs_tau, 4),
        "perm_null_tau": f"{mu:.4f} +- {sd:.4f}",
        "z_word_order_isomorphism": round(z_tau, 2),
        "strict_inversion_rate_pct": round(100.0 * inversions / max(1, total_pairs), 2),
        "total_anchor_pairs": total_pairs,
        "per_call": per_call,
    }


def audit_morphology_and_function_words(calls, dictionary):
    """Audit consistency of core Enochian function words, verb/pronoun families, and suffix productivity."""
    all_toks = [t for c in calls for t in c["tokens"]]
    freq = Counter(all_toks)
    total = len(all_toks)

    # Core grammatical stems claimed in Laycock 1978 / Enochian grammar literature
    families = {
        "conjunction_and": ["od"],
        "relativizer_which_that": ["ds", "dsonf"],
        "copula_are_is": ["chis", "i", "ge", "g"],
        "comparative_as": ["ta", "t"],
        "pronoun_1sg_I": ["ol", "o", "z", "zir", "zirom"],
        "pronoun_2pl_you": ["g", "ga", "ils", "nonci", "nonca", "noncf", "noncp"],
        "relative_whose": ["soba", "sobam", "sobra", "sobca", "sobha"],
        "relative_whom": ["casarm", "casarma", "casarman", "casarmg", "casarmi"],
        "verb_say": ["goho", "gohol", "gohus", "gohulim", "gohon", "gohed"],
        "noun_god": ["iad", "iada", "iadpil", "piad", "oiad", "mad", "iaida", "iadnah", "iadnamad"],
        "noun_earth": ["caosg", "caosgi", "caosgo", "caosgon", "caosga"],
        "adj_mighty": ["micaolz", "micalzo", "micalz", "micalp"],
        "verb_reign": ["sonf", "sonfa"],
        "negation_not": ["ip", "ipam", "ipamis", "ag", "larag"],
        "imperative_move_come": ["niis", "niiso", "zacar", "zacam", "zamran"],
    }

    fam_stats = {}
    for fname, members in families.items():
        cnts = {m: freq[m] for m in members if freq[m] > 0}
        # Also catch any token starting with stem for inflected families
        fam_stats[fname] = {"total": sum(cnts.values()), "forms": cnts}

    # Test consistency of suffix -i/-a/-o/-g/-n across dictionary meanings (plural, 2nd person, possessive)
    # Check suffix frequencies in unique lemmas vs running tokens
    uniq = sorted(set(all_toks))
    suf1 = Counter(w[-1] for w in uniq if len(w) >= 3)
    suf2 = Counter(w[-2:] for w in uniq if len(w) >= 4)

    # Check exact "plural -s" or "-i" or "-a" consistency across dictionary glosses!
    plural_endings = Counter()
    singular_endings = Counter()
    for k, v in dictionary.items():
        w = v["norm"]
        if len(w) < 3 or not v["meanings"]:
            continue
        m0 = v["meanings"][0].lower()
        # Heuristic: plural English nouns ending in s (excluding is/as/us/ss/righteousness/justice)
        ws = clean_words(m0)
        if not ws:
            continue
        last_w = ws[-1]
        if last_w.endswith("s") and not last_w.endswith(("ss", "us", "is", "as", "os", "ous")) and len(last_w) >= 4:
            plural_endings[w[-1]] += 1
        elif len(last_w) >= 4:
            singular_endings[w[-1]] += 1

    # Check if Enochian marks plural systematically (chi-square on final letter of plural vs singular glosses)
    chars = sorted(set(plural_endings) | set(singular_endings))
    p_vec = [plural_endings[c] for c in chars]
    s_vec = [singular_endings[c] for c in chars]
    # Filter to chars with total >= 10
    filt = [(c, p, s) for c, p, s in zip(chars, p_vec, s_vec) if p + s >= 10]
    chi2_p = None
    if len(filt) >= 3:
        mat = np.array([[x[1] for x in filt], [x[2] for x in filt]])
        chi2, pval, _, _ = stats.chi2_contingency(mat)
        chi2_p = {"chi2": round(float(chi2), 2), "p_val": round(float(pval), 5), "n_pl": int(sum(p_vec)), "n_sg": int(sum(s_vec))}

    # Check "g" = "you/your" enclitic consistency (famous Laycock observation: vorsg = over you, casarmg = in you, abramg = I have prepared [wait! -g = I or you?])
    g_final_meanings = []
    for k, v in dictionary.items():
        w = v["norm"]
        if len(w) >= 4 and w.endswith("g") and v["meanings"]:
            m = " | ".join(v["meanings"][:2])
            g_final_meanings.append((w, m))
    g_you = sum(1 for _, m in g_final_meanings if re.search(r"\b(you|your|thee|thy|ye)\b", m, re.I))
    g_i = sum(1 for _, m in g_final_meanings if re.search(r"\b(i|my|me)\b", m, re.I))
    g_other = len(g_final_meanings) - g_you - g_i

    return {
        "top_25_tokens": freq.most_common(25),
        "top_10_coverage_pct": round(100.0 * sum(c for _, c in freq.most_common(10)) / total, 2),
        "grammatical_families": fam_stats,
        "top_suffixes_2char": suf2.most_common(15),
        "plural_vs_singular_final_letter_test": chi2_p,
        "enclitic_g_audit": {
            "total_g_final_lemmas": len(g_final_meanings),
            "gloss_contains_2nd_person_you": g_you,
            "gloss_contains_1st_person_I": g_i,
            "gloss_neither": g_other,
            "samples": g_final_meanings[:12],
        },
    }


def test_chronological_decay(calls):
    """
    Track vocabulary novelty, reuse of Calls 1-3 core vocabulary, hapax rate, and mean word length
    from Call 1 (1584-04-13) through Call 19 (1584-05-22).
    """
    seen = set()
    core_1_3 = set(t for c in calls[:3] for t in c["tokens"])
    core_func = {"od", "ds", "chis", "ta", "i", "ol", "goho", "soba", "casarm", "iad", "mad", "caosg", "caosgi", "caosgo"}

    timeline = []
    for c in calls:
        toks = c["tokens"]
        uniq = set(toks)
        new_words = [w for w in uniq if w not in seen]
        novelty_rate = len(new_words) / max(1, len(uniq))
        reuse_1_3 = sum(1 for t in toks if t in core_1_3) / max(1, len(toks))
        func_rate = sum(1 for t in toks if t in core_func) / max(1, len(toks))
        mean_len = float(np.mean([len(t) for t in toks]))
        timeline.append({
            "call_id": c["call_id"],
            "date": c["date_1584"],
            "n_tokens": len(toks),
            "n_unique": len(uniq),
            "new_lemmas": len(new_words),
            "novelty_rate": round(novelty_rate, 3),
            "reuse_of_calls1to3": round(reuse_1_3, 3),
            "core_func_density": round(func_rate, 3),
            "mean_word_len": round(mean_len, 2),
        })
        seen.update(uniq)

    # Spearman trends across Calls 4..19 (after initial vocabulary setup in Calls 1-3)
    sub = timeline[3:]
    ids = [x["call_id"] for x in sub]
    rho_nov, p_nov = stats.spearmanr(ids, [x["novelty_rate"] for x in sub])
    rho_reuse, p_reuse = stats.spearmanr(ids, [x["reuse_of_calls1to3"] for x in sub])
    rho_func, p_func = stats.spearmanr(ids, [x["core_func_density"] for x in sub])
    rho_len, p_len = stats.spearmanr(ids, [x["mean_word_len"] for x in sub])

    # Overall hapax legomena rate across all 19 base Calls
    all_toks = [t for c in calls for t in c["tokens"]]
    freq = Counter(all_toks)
    hapax = sum(1 for _, v in freq.items() if v == 1)
    hapax_pct = round(100.0 * hapax / max(1, len(freq)), 2)

    return {
        "total_unique_lemmas": len(freq),
        "hapax_legomena_count": hapax,
        "hapax_legomena_pct_of_vocab": hapax_pct,
        "spearman_calls4to19": {
            "novelty_rate": {"rho": round(float(rho_nov), 3), "p": round(float(p_nov), 4)},
            "reuse_of_calls1to3": {"rho": round(float(rho_reuse), 3), "p": round(float(p_reuse), 4)},
            "core_func_density": {"rho": round(float(rho_func), 3), "p": round(float(p_func), 4)},
            "mean_word_len": {"rho": round(float(rho_len), 3), "p": round(float(p_len), 4)},
        },
        "timeline": timeline,
    }


def run():
    calls = CORPUS["calls"]
    dictionary = CORPUS["dictionary"]
    lookup = build_dict_lookup(dictionary)

    wo = test_word_order_isomorphism(calls, lookup)
    morph = audit_morphology_and_function_words(calls, dictionary)
    decay = test_chronological_decay(calls)

    rep = {"word_order": wo, "morphology": morph, "chronological_decay": decay}
    json.dump(rep, open(OUT_PATH, "w", encoding="utf-8"), indent=2)

    print("=== WORKSTREAM 2: ENOCHIAN GRAMMAR, SYNTAX & DECAY AUDIT ===")
    print(f"1. ENGLISH CALQUE / WORD-ORDER ISOMORPHISM:")
    print(f"   Enochian/Dee-gloss unit ratio: {wo['mean_enoch_to_gloss_unit_ratio']:.3f} +- {wo['sd_ratio']:.3f}")
    print(f"   Mean Kendall tau (anchors):    {wo['mean_kendall_tau']:+.4f} vs null {wo['perm_null_tau']} (z = {wo['z_word_order_isomorphism']:+.2f} sigma!)")
    print(f"   Strict word-order inversions:  {wo['strict_inversion_rate_pct']:.2f}% across {wo['total_anchor_pairs']} anchor pairs")

    print(f"\n2. MORPHOLOGY & FUNCTION WORDS:")
    print(f"   Top 10 tokens cover:           {morph['top_10_coverage_pct']}% of all 19 Calls")
    print(f"   Top 10 tokens:                 {morph['top_25_tokens'][:10]}")
    print(f"   Plural vs singular chi2 test:  {morph['plural_vs_singular_final_letter_test']}")
    print(f"   Enclitic -g audit:             {morph['enclitic_g_audit']['total_g_final_lemmas']} lemmas -> 2nd-person={morph['enclitic_g_audit']['gloss_contains_2nd_person_you']}, 1st-person={morph['enclitic_g_audit']['gloss_contains_1st_person_I']}, other={morph['enclitic_g_audit']['gloss_neither']}")
    for fn in ["conjunction_and", "relativizer_which_that", "copula_are_is", "relative_whose", "relative_whom", "verb_say", "noun_god", "noun_earth"]:
        print(f"   Family {fn:<24}: {morph['grammatical_families'][fn]}")

    print(f"\n3. CHRONOLOGICAL MEMORY-DECAY (APRIL 13 -> MAY 22, 1584):")
    print(f"   Vocab={decay['total_unique_lemmas']} lemmas | Hapax legomena={decay['hapax_legomena_count']} ({decay['hapax_legomena_pct_of_vocab']}% appear ONLY ONCE!)")
    for k, v in decay["spearman_calls4to19"].items():
        print(f"   Spearman {k:<22}: rho={v['rho']:+.3f} (p={v['p']:.4f})")
    print("   Call timeline (Call | Date | Toks | NewRate | ReuseC1-3 | FuncDens | MeanLen):")
    for t in decay["timeline"]:
        print(f"     C{t['call_id']:02d} {t['date']} | n={t['n_tokens']:2d} | new={t['novelty_rate']:.2f} | reuse1-3={t['reuse_of_calls1to3']:.2f} | func={t['core_func_density']:.2f} | len={t['mean_word_len']:.2f}")


if __name__ == "__main__":
    run()
