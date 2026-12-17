"""Zero-dependency standalone verifier for Track 9: The Indus Valley Script (~2600-1900 BCE).

Runs purely on the Python 3 standard library without importing any specialist module.
Re-computes all 7 independent audit checks directly from 09_indus_valley_script/data/.
"""
import json
import math
import os
import random
from collections import Counter

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def entropy(counts):
    tot = sum(counts.values())
    if tot == 0:
        return 0.0
    return -sum((c / tot) * math.log2(c / tot) for c in counts.values() if c > 0)


def pairwise_order_rigidity(seqs, min_co=5):
    ab = Counter()
    pairs = set()
    for s in seqs:
        uniq = []
        seen = set()
        for x in s:
            if x not in seen:
                seen.add(x)
                uniq.append(x)
        for i in range(len(uniq)):
            for j in range(i + 1, len(uniq)):
                a, b = uniq[i], uniq[j]
                ab[(a, b)] += 1
                pairs.add((min(a, b), max(a, b)))
    vals = []
    for x, y in pairs:
        c1, c2 = ab[(x, y)], ab[(y, x)]
        tot = c1 + c2
        if tot >= min_co:
            vals.append(max(c1, c2) / tot)
    return sum(vals) / len(vals) if vals else 0.0, len(vals)


def main():
    master = json.load(open(os.path.join(DATA_DIR, "indus_corpus_clean.json"), encoding="utf-8"))
    hyg = json.load(open(os.path.join(DATA_DIR, "indus_hygiene_audit.json"), encoding="utf-8"))
    s1 = json.load(open(os.path.join(DATA_DIR, "specialist1_speech_vs_symbols.json"), encoding="utf-8"))
    s3 = json.load(open(os.path.join(DATA_DIR, "specialist3_decipherment_audit.json"), encoding="utf-8"))

    recs = master["records"]

    # 1. Corpus hygiene, mold-duplication audit, and Jar '740' reading-direction proof
    sc_ge2 = [r for r in recs if r["is_strict_complete"] and r["n_signs_clean"] >= 2]
    ug_ge2 = [r for r in sc_ge2 if r["is_unique_global"]]
    seals_ust = [r for r in sc_ge2 if r["type"] == "SEAL:S" and r["is_unique_site_type"]]
    tab_i = [r for r in sc_ge2 if r["type"] == "TAB:I"]
    tab_i_dup = 1.0 - sum(1 for r in tab_i if r["is_unique_global"]) / len(tab_i)
    seal_dup = 1.0 - len(seals_ust) / sum(1 for r in sc_ge2 if r["type"] == "SEAL:S")
    jar_fin = sum(1 for r in sc_ge2 if r["clean_signs_rl"][-1] == "740")
    jar_ini = sum(1 for r in sc_ge2 if r["clean_signs_rl"][0] == "740")
    assert len(recs) == 5680 and len(sc_ge2) == 3315 and len(ug_ge2) == 2082 and len(seals_ust) == 1210
    assert tab_i_dup > 0.70 and seal_dup < 0.05 and jar_fin > 900 and jar_ini < 10 and hyg["synthetic_rows_count"] == 0
    print(f"[1/7 PASS] Hygiene: 5680 ICIT, 3315 complete_ge2 -> 2082 unique_global (TAB:I dup={tab_i_dup:.1%}, SEAL:S dup={seal_dup:.1%}); Jar740 fin/ini={jar_fin}/{jar_ini}.")

    # 2. Independent POR rigidity & Farmer-Sproat anti-repetition on deduplicated SEAL:S
    seal_seqs = [r["clean_signs_rl"] for r in seals_ust]
    por_obs, n_pairs = pairwise_order_rigidity(seal_seqs, min_co=5)
    rep_obs = sum(1 for s in seal_seqs if len(set(s)) < len(s)) / len(seal_seqs)
    rng = random.Random(20261217)
    all_toks = [x for s in seal_seqs for x in s]
    iid_reps = []
    for _ in range(100):
        cnt = sum(1 for s in seal_seqs if len(set(all_toks[rng.randrange(len(all_toks))] for _ in range(len(s)))) < len(s))
        iid_reps.append(cnt / len(seal_seqs))
    iid_mean = sum(iid_reps) / len(iid_reps)
    assert por_obs > 0.85 and rep_obs < 0.06 and iid_mean > 0.18 and rep_obs < iid_mean / 3.0
    print(f"[2/7 PASS] SEAL:S POR={por_obs:.4f} (n_pairs={n_pairs}), rep={rep_obs:.2%} vs iid={iid_mean:.2%} ({iid_mean/rep_obs:.2f}x suppression).")

    # 3. Independent Right-Edge Entropy Compression with & without Jar '740'
    ug_seqs = [r["clean_signs_rl"] for r in ug_ge2]
    delta_h = entropy(Counter(s[0] for s in ug_seqs)) - entropy(Counter(s[-1] for s in ug_seqs))
    no740 = [s for s in ug_seqs if s[-1] != "740"]
    delta_h_no740 = entropy(Counter(s[0] for s in no740)) - entropy(Counter(s[-1] for s in no740))
    assert delta_h > 2.0 and delta_h_no740 > 1.0
    print(f"[3/7 PASS] Right-edge compression: Delta_H=+{delta_h:.3f} bits (excl_740_final=+{delta_h_no740:.3f} bits).")

    # 4. Iconography null vs Artifact Type coupling
    s1_animal_z = s1["analysis3_iconography_and_artifact_mi"]["animal_mi"]["SEAL_S_ust2_major8_token"]["MI_z"]
    s1_animal_p = s1["analysis3_iconography_and_artifact_mi"]["animal_mi"]["SEAL_S_ust2_major8_token"]["MI_p_perm"]
    s1_art_z = s1["analysis3_iconography_and_artifact_mi"]["artifact_mi"]["Artifact6_Unique_SiteType_token"]["MI_z"]
    assert abs(s1_animal_z) < 2.0 and s1_animal_p > 0.10 and s1_art_z > 25.0
    print(f"[4/7 PASS] Animal iconography MI z={s1_animal_z:+.2f} (p={s1_animal_p:.4f}, NULL) vs Artifact Type MI z={s1_art_z:+.2f}.")

    # 5. Independent West Asian common-sign OOV bigram anomaly & Gulf SEAL:C split
    dom_ug = [r for r in ug_ge2 if r["macro_region"] != "WEST_ASIA_FOREIGN"]
    wa_ge2 = [r for r in recs if r["macro_region"] == "WEST_ASIA_FOREIGN" and r["n_signs_clean"] >= 2]
    dom_uni = Counter(x for r in dom_ug for x in r["clean_signs_rl"])
    dom_bi = set((r["clean_signs_rl"][i], r["clean_signs_rl"][i+1]) for r in dom_ug for i in range(len(r["clean_signs_rl"]) - 1))
    wa_c5_tot = wa_c5_oov = 0
    for r in wa_ge2:
        s = r["clean_signs_rl"]
        for i in range(len(s) - 1):
            if dom_uni[s[i]] >= 5 and dom_uni[s[i+1]] >= 5:
                wa_c5_tot += 1
                if (s[i], s[i+1]) not in dom_bi:
                    wa_c5_oov += 1
    wa_c5_rate = wa_c5_oov / wa_c5_tot
    wa_seal_c = [r for r in wa_ge2 if r["type"] == "SEAL:C"]
    wa_jar = sum(1 for r in wa_seal_c if r["clean_signs_rl"][-1] == "740") / len(wa_seal_c)
    dom_jar = sum(1 for r in seals_ust if r["clean_signs_rl"][-1] == "740") / len(seals_ust)
    assert len(wa_ge2) == 36 and len(wa_seal_c) == 17 and wa_c5_rate > 0.55 and wa_jar < 0.15 and dom_jar > 0.35
    print(f"[5/7 PASS] West Asia (n={len(wa_ge2)}): common-sign OOV bigram={wa_c5_rate:.1%}; Gulf SEAL:C Jar740={wa_jar:.1%} vs Domestic SEAL:S={dom_jar:.1%}.")

    # 6. Cryptanalytic courtroom — both Yajnadevam & Field Cady fail affix-pinned / root nulls
    a1 = s3["audit1_yajnadevam_sanskrit"]
    a2 = s3["audit2_fieldcady_proto_dravidian"]
    yaj_u = a1["shannon_unicity_distance"]["unicity_distance_decipher78_trigram_signs"]
    yaj_r12 = a1["courtroom_decipher78_1000trials"]["controls"]["unconstrained_random_keys"]["1_or_2word"]["null_mean"]
    yaj_pin = a1["courtroom_decipher78_1000trials"]["controls"]["affix_pinned_random_keys"]["bigram_ll"]["z_score"]
    yaj_shuf = a1["courtroom_decipher78_1000trials"]["controls"]["stem_only_shuffled_indus"]["bigram_ll"]["z_score"]
    fc_root4 = a2["per_language_1000trial_courtroom"]["proto_dravidian_old_tamil"]["vs_1000_unconstrained_random_keys"]["boundary_crossing_root4_rate"]["z_score"]
    fc_pin = a2["affix_pinning_and_junction_decomposition_1000trials"]["vs_1000_affix_pinned_random"]["internal_sign_junction_ll"]["z_score"]
    assert yaj_u > 250 and yaj_r12 > 0.85 and abs(yaj_pin) < 1.5 and abs(yaj_shuf) < 1.5 and abs(fc_root4) < 1.0 and abs(fc_pin) < 2.0
    print(f"[6/7 PASS] Courtroom: Yajnadevam U={yaj_u:.1f}, rand12w={yaj_r12:.1%}, pinLL z={yaj_pin:+.2f}, stemShuf z={yaj_shuf:+.2f}; FieldCady root4 z={fc_root4:+.2f}, pinInt z={fc_pin:+.2f}.")

    # 7. Independent Shannon key entropy
    cls_sizes = [len(v["signs"]) for v in master["yajnadevam_key"]["class_to_signs"].values()]
    n_slots = sum(cls_sizes)
    h_yaj = (math.lgamma(n_slots + 1) - sum(math.lgamma(c + 1) for c in cls_sizes)) / math.log(2)
    h_fc = math.lgamma(len(master["fieldcady_pdr_key"]) + 1) / math.log(2)
    assert h_yaj > 270.0 and h_fc > 510.0
    print(f"[7/7 PASS] Key entropy: Yajnadevam H(K)={h_yaj:.2f} bits; FieldCady H(K)={h_fc:.2f} bits.")
    print("TRACK 9 STANDALONE VERIFICATION PASS (7/7)")


if __name__ == "__main__":
    main()
