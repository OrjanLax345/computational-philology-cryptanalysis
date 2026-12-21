#!/usr/bin/env python3
"""Build deterministic Hunt 28A JSON summary & stats for Cat #3995 (BnF fr. 4687, fol. 89r)."""
import hashlib
import json
import math
import random
import re
import statistics
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "bozio_nevers_1593_f89r_4k_verified.json").read_text(encoding="utf-8"))
SEG = DATA["segments_4k"]
CAPS = {"s", "ss", "B", "G", "R", "D", "A", "L", "M"}

def split_bd(t):
    t = t.replace("?", "")
    m = re.match(r"^([A-Za-z0-9▽□≠ξρ]+)(.*)$", t)
    return (m.group(1), m.group(2)) if m else (t, "")

def ic(seq):
    n = len(seq)
    if n < 2:
        return 0.0
    c = Counter(seq)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

def log_comb(n, k):
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)

def fisher_1sided_zero(a, b, c, d):
    n = a + b + c + d
    return math.exp(log_comb(a + b, a) + log_comb(c + d, c) - log_comb(n, a + c))

toks = [t.replace("?", "") for v in SEG.values() for t in v.split()]
base = [split_bd(t)[0] for t in toks]
caret_d = [split_bd(t)[0] + ("^" if split_bd(t)[1] == "^" else "") for t in toks]

# Law 1: CAP register separation
a_cnt, s_cnt = Counter(), Counter()
adj_cap_cap = 0
cap_total = 0
cap_followed_by_num_or_g = 0
diac_after_cap = 0
diac_standalone = 0
for v in SEG.values():
    st = [t.replace("?", "") for t in v.split()]
    sb = [split_bd(x)[0] for x in st]
    sd = [split_bd(x)[1] for x in st]
    for i, b in enumerate(sb):
        if b in CAPS:
            cap_total += 1
            if i + 1 < len(sb):
                if sb[i + 1] in CAPS:
                    adj_cap_cap += 1
                if sb[i + 1].isdigit() or sb[i + 1] == "g":
                    cap_followed_by_num_or_g += 1
        if b.isdigit() and len(b) == 2:
            if i > 0 and sb[i - 1] in CAPS:
                a_cnt[b] += 1
            else:
                s_cnt[b] += 1
        if b.isdigit() and sd[i]:
            if i > 0 and sb[i - 1] in CAPS:
                diac_after_cap += 1
            else:
                diac_standalone += 1

def g_stat(ac, sc):
    ta, ts = sum(ac.values()), sum(sc.values())
    tot = ta + ts
    g = 0.0
    for k in set(ac) | set(sc):
        o1, o2 = ac[k], sc[k]
        e1 = (o1 + o2) * ta / tot
        e2 = (o1 + o2) * ts / tot
        if o1:
            g += 2 * o1 * math.log(o1 / e1)
        if o2:
            g += 2 * o2 * math.log(o2 / e2)
    return g

rng = random.Random(42)
obs_g = g_stat(a_cnt, s_cnt)
labels = [1] * sum(a_cnt.values()) + [0] * sum(s_cnt.values())
vals = [k for k, c in a_cnt.items() for _ in range(c)] + [k for k, c in s_cnt.items() for _ in range(c)]
g_ge = 0
for _ in range(5000):
    rng.shuffle(labels)
    ac, sc = Counter(), Counter()
    for l, v in zip(labels, vals):
        (ac if l else sc)[v] += 1
    if g_stat(ac, sc) >= obs_g:
        g_ge += 1

# Law 2: Even-parity '^', double-digits, '+'
plain_ev = plain_od = car_ev = car_od = 0
plain_1_ev = plain_1_od = car_1_ev = car_1_od = 0
plus_ev = plus_od = 0
dd = Counter()
for t in toks:
    b, d = split_bd(t)
    if b.isdigit():
        ev = int(b[-1]) % 2 == 0
        if d == "^":
            car_ev += int(ev); car_od += int(not ev)
            if len(b) == 1:
                car_1_ev += int(ev); car_1_od += int(not ev)
        elif d == "":
            plain_ev += int(ev); plain_od += int(not ev)
            if len(b) == 1:
                plain_1_ev += int(ev); plain_1_od += int(not ev)
        elif d == "+":
            plus_ev += int(ev); plus_od += int(not ev)
        if len(b) == 2 and b[0] == b[1]:
            dd[b] += 1

# Law 3: Class-preserving repeat test + C1 overlap
def tok_cls(st, i):
    b, d = split_bd(st[i])
    if b in CAPS: return "CAP"
    if i > 0 and split_bd(st[i - 1])[0] in CAPS and b.isdigit(): return "ACAP"
    if d == "^": return "CAR"
    if b.isdigit(): return "NUM"
    return "OTH"

cls_seq = [tok_cls([t.replace("?", "") for t in v.split()], i) for v in SEG.values() for i in range(len(v.split()))]
def rep_bg(s): return sum(v - 1 for v in Counter(zip(s, s[1:])).values() if v > 1)
def rep_tg(s): return sum(v - 1 for v in Counter(zip(s, s[1:], s[2:])).values() if v > 1)
obs_bg, obs_tg = rep_bg(caret_d), rep_tg(caret_d)
pools = {}
for i, c in enumerate(cls_seq):
    pools.setdefault(c, []).append(caret_d[i])
rng2 = random.Random(3995)
bgs, tgs = [], []
for _ in range(5000):
    sp = {c: rng2.sample(v, len(v)) for c, v in pools.items()}
    idx = {c: 0 for c in pools}
    s = []
    for c in cls_seq:
        s.append(sp[c][idx[c]]); idx[c] += 1
    bgs.append(rep_bg(s)); tgs.append(rep_tg(s))

c1_base = set(split_bd(t)[0] for k, v in SEG.items() if k.startswith("C1_") for t in v.split())
overlap = {}
for ck in ["C2", "C3", "C4"]:
    cb = [split_bd(t)[0] for t in SEG[ck].split()]
    overlap[ck] = {"shared": sum(1 for x in cb if x in c1_base), "total": len(cb)}

# GPU runs summary
gpu_files = {
    "null_cal": "_null_cal_raw.json",
    "shootout_4k": "shootout_4k_raw.json",
    "cp_null": "_cp_null_raw.json",
    "cons10": "_cons10_raw.json",
}
gpu_loaded = {k: json.loads((HERE / fn).read_text(encoding="utf-8")) for k, fn in gpu_files.items()}
tot_evals = sum(j["hardware"]["total_gpu_evals"] for j in gpu_loaded.values())
max_chunk = max(j["hardware"]["max_single_dispatch_chunk_ms"] for j in gpu_loaded.values())
max_parity = max(max(j["hardware"]["parity"].values()) for j in gpu_loaded.values())

# Summarize shootout_4k table
sh_by_id = {r["id"]: r for r in gpu_loaded["shootout_4k"]["live_results"]}
view_names = [
    "base_no_diac", "base_nd_Bss", "caret_distinct", "base_nd_drop_caret",
    "merged_prefix_nd", "merged_prefix_nd_Bss", "pairs_cap_reset",
    "atomic_raw", "C1_base_no_diac", "C1_caret_distinct",
]
view_table = []
for vn in view_names:
    rv = sh_by_id[f"V_{vn}_emi24_REAL"]["variants"]
    rs = [x for x in rv if x["variant"] == "HOM_STRICT"][0]
    ra = [x for x in rv if x["variant"] == "HOM_AUTONULL"][0]
    shs = [[x for x in sh_by_id[f"V_{vn}_emi24_SHUF{k}"]["variants"] if x["variant"] == "HOM_STRICT"][0]["qg"] for k in range(3)]
    m, sd = statistics.mean(shs), statistics.stdev(shs)
    view_table.append({
        "view": vn, "N": rs["N"], "S": rs["S"],
        "real_strict_qg": round(rs["qg"], 4), "real_strict_kl": round(rs["kl_log10"], 3),
        "real_auto_qg": round(ra["qg"], 4),
        "shuf_mean": round(m, 4), "shuf_sd": round(sd, 4),
        "delta": round(rs["qg"] - m, 4), "z_shuf": round((rs["qg"] - m) / sd, 2),
    })

lang_table = []
for lm in ["emi_24", "it_26", "la_24", "emf_24", "ems_26", "eme_24"]:
    if lm == "emi_24":
        rs = sh_by_id["V_base_no_diac_emi24_REAL"]["variants"][0]
        shs = [sh_by_id[f"V_base_no_diac_emi24_SHUF{k}"]["variants"][0]["qg"] for k in range(3)]
    else:
        rs = sh_by_id[f"LANG_{lm}_REAL"]["variants"][0]
        shs = [sh_by_id[f"LANG_{lm}_SHUF{k}"]["variants"][0]["qg"] for k in range(2)]
    m = statistics.mean(shs)
    lang_table.append({
        "language": lm, "real_qg": round(rs["qg"], 4), "shuf_mean": round(m, 4),
        "delta": round(rs["qg"] - m, 4), "kl_log10": round(rs["kl_log10"], 3),
        "pt_sample": rs["pt"][:72],
    })

# Class-preserving + 10-restart consensus
cp_res = {r["id"]: r["variants"][0] for r in gpu_loaded["cp_null"]["live_results"]}
cp_shuf_qgs = [cp_res[f"CP_SHUF{k}"]["qg"] for k in range(5)]
cons_qgs = [r["variants"][0]["qg"] for r in gpu_loaded["cons10"]["live_results"]]
all_real_qgs = cons_qgs + [cp_res["CP_REAL"]["qg"]]
m1, s1, n1 = statistics.mean(all_real_qgs), statistics.stdev(all_real_qgs), len(all_real_qgs)
m2, s2, n2 = statistics.mean(cp_shuf_qgs), statistics.stdev(cp_shuf_qgs), len(cp_shuf_qgs)
welch_t = (m1 - m2) / math.sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)

invs = json.loads((HERE / "_cons10_invs.json").read_text(encoding="utf-8"))
maps = {}
for r in gpu_loaded["cons10"]["live_results"]:
    k = r["id"].replace("CONS_", "")
    inv = invs[k]
    maps[k] = {inv[i]: val for i, val in r["variants"][0]["key_map"].items()}
keys = sorted(maps)
syms = sorted(maps["R0"])
pairs = matches = 0
for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        for s in syms:
            pairs += 1
            if maps[keys[i]][s] == maps[keys[j]][s]:
                matches += 1

# Local scan SHA-256 verification
scan_hashes = {}
for fn in ["f96_4k.jpg", "f97_4k.jpg", "f98_4k.jpg"]:
    p = HERE / "_local_scans" / fn
    scan_hashes[fn] = hashlib.sha256(p.read_bytes()).hexdigest()

out = {
    "catalogue_id": 3995,
    "shelfmark": "Paris, BnF, ms. francais 4687, fol. 89r",
    "verdict": "TRAFFIC_CARD_ONLY",
    "gate1_status": "CONFIRMED_UNSOLVED",
    "scan_hashes_local_only": scan_hashes,
    "transcription_stats_4k": {
        "N_tokens": len(toks),
        "S_atomic_clean": len(set(toks)),
        "S_base_no_diac": len(set(base)),
        "S_caret_distinct": len(set(caret_d)),
        "IC_atomic": round(ic(toks), 5),
        "IC_base_no_diac": round(ic(base), 5),
        "IC_caret_distinct": round(ic(caret_d), 5),
        "uncertain_marked_q": DATA["stats"]["uncertain_marked_q"],
        "prose_correction": ", e presto se ne vuole andare a casa (not , e anche)",
    },
    "law1_cap_prefix_register": {
        "cap_total": cap_total,
        "cap_followed_by_num_or_g": cap_followed_by_num_or_g,
        "adj_cap_cap": adj_cap_cap,
        "n_after_cap_2digit": sum(a_cnt.values()),
        "n_standalone_2digit": sum(s_cnt.values()),
        "mean_after_cap": round(sum(int(k) * v for k, v in a_cnt.items()) / sum(a_cnt.values()), 1),
        "mean_standalone": round(sum(int(k) * v for k, v in s_cnt.items()) / sum(s_cnt.values()), 1),
        "g_stat": round(obs_g, 2),
        "mc_p_5000": g_ge / 5000,
        "after_cap_only": sorted(set(a_cnt) - set(s_cnt)),
        "both": sorted(set(a_cnt) & set(s_cnt)),
        "standalone_only": sorted(set(s_cnt) - set(a_cnt)),
        "diacritics_after_cap": diac_after_cap,
        "diacritics_standalone": diac_standalone,
    },
    "law2_even_parity_caret": {
        "caret_all_even": car_ev, "caret_all_odd": car_od,
        "plain_all_even": plain_ev, "plain_all_odd": plain_od,
        "caret_1dig_even": car_1_ev, "caret_1dig_odd": car_1_od,
        "plain_1dig_even": plain_1_ev, "plain_1dig_odd": plain_1_od,
        "plus_even": plus_ev, "plus_odd": plus_od,
        "double_digits": dict(sorted(dd.items())),
        "binom_p_31_0_fair": 0.5 ** car_ev,
        "fisher_p_all_caret_vs_plain": fisher_1sided_zero(car_ev, car_od, plain_ev, plain_od),
        "fisher_p_1dig_caret_vs_plain": fisher_1sided_zero(car_1_ev, car_1_od, plain_1_ev, plain_1_od),
        "binom_p_dd_even": 0.5 ** sum(dd.values()),
    },
    "law3_single_key_and_motifs": {
        "c1_overlap": overlap,
        "c1_overlap_total": f"{sum(x['shared'] for x in overlap.values())}/{sum(x['total'] for x in overlap.values())}",
        "class_pres_bg_rep": obs_bg,
        "class_pres_bg_exp_mean": round(statistics.mean(bgs), 2),
        "class_pres_bg_exp_sd": round(statistics.stdev(bgs), 2),
        "class_pres_bg_z": round((obs_bg - statistics.mean(bgs)) / statistics.stdev(bgs), 2),
        "class_pres_bg_p": sum(1 for x in bgs if x >= obs_bg) / 5000,
        "class_pres_tg_rep": obs_tg,
        "class_pres_tg_exp_mean": round(statistics.mean(tgs), 2),
        "class_pres_tg_exp_sd": round(statistics.stdev(tgs), 2),
        "class_pres_tg_z": round((obs_tg - statistics.mean(tgs)) / statistics.stdev(tgs), 2),
        "class_pres_tg_p": sum(1 for x in tgs if x >= obs_tg) / 5000,
        "key_motifs": ["s 43 s 31 (C1_L1 & C1_L7 end)", "31 R 26 s (C1_L3 & C1_L4)", "43 B 26 (C1_L6 & C2)", "G 52 (2x)", "B 32 (2x)", "A 3 (2x)", "s g (3x)", "16 23 (2x)", "36 00^ (2x)", "20 2^ (2x)"],
    },
    "gpu_summary": {
        "gpu_name": gpu_loaded["shootout_4k"]["hardware"]["gpu_name"],
        "total_gpu_evals": tot_evals,
        "max_single_dispatch_chunk_ms": round(max_chunk, 1),
        "max_parity_abs_diff": max_parity,
        "view_shootout_emi24": view_table,
        "language_shootout_base_no_diac": lang_table,
        "class_preserving_control": {
            "cp_real_qg": round(cp_res["CP_REAL"]["qg"], 4),
            "cp_shuf_qgs": [round(x, 4) for x in cp_shuf_qgs],
            "cp_shuf_mean": round(m2, 4),
            "cp_shuf_sd": round(s2, 4),
            "cons10_real_qgs": [round(x, 4) for x in cons_qgs],
            "all_real_n11_mean": round(m1, 4),
            "all_real_n11_sd": round(s1, 4),
            "welch_t_n11_vs_n5": round(welch_t, 2),
            "pairwise_key_agreement": f"{matches}/{pairs}",
            "pairwise_key_agreement_pct": round(100 * matches / pairs, 1),
        },
    },
}

(HERE / "nevers1593_4k_analysis.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"WROTE nevers1593_4k_analysis.json | total_gpu_evals={tot_evals:,} | max_chunk={max_chunk:.1f}ms | welch_t={welch_t:+.2f}")
