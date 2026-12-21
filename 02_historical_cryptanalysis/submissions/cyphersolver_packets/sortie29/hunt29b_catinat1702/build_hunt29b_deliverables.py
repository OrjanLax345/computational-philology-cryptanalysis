#!/usr/bin/env python3
"""Build deterministic catinat1702_analysis.json for Hunt 29B (Cat #354)."""
import json
import math
import random
import statistics
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "hunt29b_euro_recon" / "_ia" / "catinat1702_tokens.json"
TOKS = [int(x) for x in json.loads(SRC.read_text(encoding="utf-8"))]

def ic(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

# Homophone union-find
UF = {}
def find(x):
    while UF.get(x, x) != x:
        x = UF[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        UF[rb] = ra

known_links = [(10, 17), (22, 277), (101, 350)]
new_links = [(24, 84), (97, 350), (17, 291), (20, 85), (30, 326)]
for a, b in known_links + new_links:
    union(a, b)
coll = [find(x) for x in TOKS]

# Context match permutation test
def count_ctx22(seq):
    cm = defaultdict(set)
    for i in range(2, len(seq) - 2):
        cm[(seq[i-2], seq[i-1], seq[i+1], seq[i+2])].add(seq[i])
    return sum(1 for v in cm.values() if len(v) >= 2)

def count_l2r1(seq):
    cm = defaultdict(set)
    for i in range(2, len(seq) - 1):
        cm[(seq[i-2], seq[i-1], seq[i+1])].add(seq[i])
    return sum(1 for v in cm.values() if len(v) >= 2)

rng = random.Random(1702)
obs22, obs21 = count_ctx22(TOKS), count_l2r1(TOKS)
mc22 = mc21 = 0
s = list(TOKS)
for _ in range(2000):
    rng.shuffle(s)
    if count_ctx22(s) >= obs22:
        mc22 += 1
    if count_l2r1(s) >= obs21:
        mc21 += 1

# Exact doubles test
c_all = Counter(TOKS)
n = len(TOKS)
obs_dbl = sum(1 for a, b in zip(TOKS, TOKS[1:]) if a == b)
exp_dbl = sum(v * (v - 1) for v in c_all.values()) / n
poisson_p0 = math.exp(-exp_dbl)

# Load key cross-test and GPU run
kres = json.loads((HERE / "key_crosstest_results.json").read_text(encoding="utf-8"))
graw = json.loads((HERE / "_cat1702_gpu_raw.json").read_text(encoding="utf-8"))
by_id = {r["id"]: r["variants"][0] for r in graw["live_results"]}

gpu_summary = []
for pfx in ["CAT_LE50", "CAT_LE99", "CAT_COLL_F2"]:
    r = by_id[f"{pfx}_REAL"]
    sh = [by_id[f"{pfx}_SHUF{k}"]["qg"] for k in range(3)]
    m, sd = statistics.mean(sh), statistics.stdev(sh)
    gpu_summary.append({
        "view": pfx,
        "real_qg": round(r["qg"], 4),
        "shuf_mean": round(m, 4),
        "shuf_sd": round(sd, 4),
        "delta": round(r["qg"] - m, 4),
        "z_shuf": round((r["qg"] - m) / sd, 2),
        "kl_log10": round(r["kl_log10"], 3),
        "pt_sample": r["pt"][:72],
    })

out = {
    "target": "catinat1702",
    "catalogue_id": 354,
    "cryptoole_id": "XX1702-1",
    "verdict": "TRAFFIC_CARD_ONLY",
    "gate1_status": "OPEN_NO_SOLUTIONS",
    "inventory": {
        "N": n,
        "S_raw": len(c_all),
        "N_over_S": round(n / len(c_all), 3),
        "IC_raw": round(ic(TOKS), 5),
        "range": f"{min(TOKS)}..{max(TOKS)}",
        "le50_N": sum(1 for x in TOKS if x <= 50),
        "le50_S": len({x for x in TOKS if x <= 50}),
        "le50_IC": round(ic([x for x in TOKS if x <= 50]), 5),
        "le99_N": sum(1 for x in TOKS if x <= 99),
        "le99_S": len({x for x in TOKS if x <= 99}),
        "le99_IC": round(ic([x for x in TOKS if x <= 99]), 5),
        "gt99_N": sum(1 for x in TOKS if x > 99),
        "gt99_S": len({x for x in TOKS if x > 99}),
        "unique_le99_even": sum(1 for x in set(TOKS) if x <= 99 and x % 2 == 0),
        "unique_le99_odd": sum(1 for x in set(TOKS) if x <= 99 and x % 2 == 1),
    },
    "no_self_doubles_law": {
        "observed_exact_doubles": obs_dbl,
        "expected_exact_doubles": round(exp_dbl, 2),
        "poisson_p_zero": round(poisson_p0, 5),
        "adjacent_homophone_pairs_10_17_291": [
            {"pos": "1.01.08", "pair": [291, 10]},
            {"pos": "1.23.12", "pair": [17, 10]},
            {"pos": "2.16.05", "pair": [291, 17]},
            {"pos": "2.23.02", "pair": [17, 10]},
        ],
    },
    "homophone_discovery": {
        "prior_known_links": known_links,
        "new_context_links": new_links,
        "collapsed_S": len(set(coll)),
        "collapsed_IC": round(ic(coll), 5),
        "ic_lift_pct": round(100 * (ic(coll) / ic(TOKS) - 1), 1),
        "ctx22_obs": obs22,
        "ctx22_mc_p_2000": mc22 / 2000,
        "l2r1_obs": obs21,
        "l2r1_mc_p_2000": mc21 / 2000,
        "fold_cut_resolution_2_12_13": "3 (confirmed over 9 via 5-token match 200 33 [24/84] 3 8)",
        "null_candidate_50": "1.09.10 (20 78 97 110 327) vs 2.03.14 (20 78 350 110 50 327)",
    },
    "key_crosstest_count": len(kres),
    "key_crosstest_results": kres,
    "shift_sweeps_negated": [
        {"key": "grand_chiffre_1691.tsv", "best_k": -49, "note": "no coherent prose"},
        {"key": "key_petit_chiffre_1690.tsv", "best_k": 77, "note": "gibberish"},
        {"key": "luxembourg1710/key.tsv", "best_k": 47, "note": "single-nomenclator-word spike (M. le marechal de Villars)"},
        {"key": "chateauneuf1691/key.tsv", "best_k": 54, "note": "gibberish"},
        {"key": "geertruidenberg/key_torcy.tsv", "best_k": -64, "note": "gibberish"},
    ],
    "vault_ii_search": {
        "archive_id": "mmoiresmilitai02vauluoft",
        "chars_searched": 2060239,
        "hits_14_15_16_sept": 0,
        "hits_lingolsheim_ingleshem": 0,
        "hits_lettres_chiffrees": 0,
        "hits_zurlauben": 16,
    },
    "gpu_targeted_test": {
        "gpu_name": graw["hardware"]["gpu_name"],
        "total_gpu_evals": graw["hardware"]["total_gpu_evals"],
        "max_single_dispatch_chunk_ms": round(graw["hardware"]["max_single_dispatch_chunk_ms"], 1),
        "parity_max_abs_diff": graw["hardware"]["parity"]["homophonic_max_abs_diff"],
        "views": gpu_summary,
    },
}

(HERE / "catinat1702_analysis.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"WROTE catinat1702_analysis.json | IC {ic(TOKS):.5f}->{ic(coll):.5f} (+{out['homophone_discovery']['ic_lift_pct']}%) | gpu_evals={graw['hardware']['total_gpu_evals']:,}")
