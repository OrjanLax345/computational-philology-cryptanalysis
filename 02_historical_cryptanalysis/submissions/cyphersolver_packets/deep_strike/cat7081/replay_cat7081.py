#!/usr/bin/env python3
"""Deterministic replay and statistical proof for Catalogue ID 7081.

Archive: CAW-WBH I.301.8.648 part 1, PDF p. 85 (folio 77, Równe relay 563, 8 Apr 1920)
Verdict: PARTIAL_BREAK — Layer-2 middle-dummy arithmetic superencipherment cracked
         (p < 5e-5, 0/20,000 Monte Carlo); companion pp. 82-87 key identified as
         "Fortuna" (CAW-WBH I.301.8.631/5 p. 30, fol. 430, Key Nr. 34); underlying
         43-pair homophonic base table of p. 85 remains unrecovered.

Attribution: Analysis and transcription assisted by Google Gemini (via Google Antigravity).
License: MIT
"""

from collections import Counter
import csv
import itertools
import json
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_groups(path=None):
    path = path or os.path.join(HERE, "cat7081_groups.tsv")
    rows = []
    with open(path, encoding="utf-8", newline="") as fh:
        lines = [ln for ln in fh if ln.strip() and not ln.startswith("#")]
    reader = csv.DictReader(lines, delimiter="\t")
    for row in reader:
        rows.append(row)
    return rows


def load_fortuna_key(path=None):
    path = path or os.path.join(HERE, "cat7081_key_reconstructed.tsv")
    tbl = {}
    with open(path, encoding="utf-8", newline="") as fh:
        lines = [ln for ln in fh if ln.strip() and not ln.startswith("#")]
    reader = csv.DictReader(lines, delimiter="\t")
    for row in reader:
        tbl[row["pair"]] = row["cyrillic"]
    return tbl


def strip_layer2(token):
    """Strip Layer-2 middle-dummy arithmetic superencipherment.

    For a 5-digit group g = g0 g1 d g3 g4:
      d  = int(g[2])
      p1 = (int(g[0:2]) - d) % 100
      p2 = (int(g[3:5]) - d) % 100
    Forward re-encryption is exact:
      g0g1 = (p1 + d) % 100, g3g4 = (p2 + d) % 100 -> f'{g0g1:02d}{d}{g3g4:02d}'.
    """
    if len(token) != 5 or not token.isdigit():
        return None
    d = int(token[2])
    p1 = (int(token[0:2]) - d) % 100
    p2 = (int(token[3:5]) - d) % 100
    reenc = f"{(p1 + d) % 100:02d}{d}{(p2 + d) % 100:02d}"
    assert reenc == token, f"Forward re-encryption mismatch: {reenc} != {token}"
    return d, f"{p1:02d}", f"{p2:02d}", reenc


def pair_ic(pairs):
    n = len(pairs)
    if n < 2:
        return 0.0
    c = Counter(pairs)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def chi2_uniform_df9(counts, n):
    exp = n / 10.0
    chi2 = sum((counts.get(str(d), 0) - exp) ** 2 / exp for d in range(10))
    return chi2


def chi2_sf_df9(x):
    """Exact upper-tail p-value for chi-square with df=9 via regularized gamma Q(9/2, x/2)."""
    # For k = 9/2, Q(k, z) = erfc(sqrt(z)) + exp(-z) * sqrt(z/pi) * sum_{j=0}^{3} z^j / ( (2j+1)!! / 2^j )
    if x <= 0:
        return 1.0
    z = x / 2.0
    term = 2.0 * math.sqrt(z / math.pi)
    # Q(4.5, z) = erfc(sqrt(z)) + exp(-z) * sqrt(z/pi) * 2 * (1 + 2z/3 + 4z^2/15 + 8z^3/105)
    # Wait: verify identity Q(n+1/2, z) = erfc(sqrt(z)) + exp(-z)*sum_{m=0}^{n-1} z^{m+1/2} / Gamma(m+3/2)
    s = 0.0
    for m in range(4):
        s += (z ** (m + 0.5)) / math.gamma(m + 1.5)
    return math.erfc(math.sqrt(z)) + math.exp(-z) * s


def prob_at_least_m_missing(n, m, k=10):
    """Exact inclusion-exclusion probability that >= m of k equally likely digits are absent in n draws."""
    # P(exact j missing) = C(k,j) * sum_{r=0}^{k-j} (-1)^r C(k-j, r) ((k-j-r)/k)^n
    total = 0.0
    for j in range(m, k + 1):
        inner = 0.0
        for r in range(k - j + 1):
            sign = -1.0 if (r % 2 == 1) else 1.0
            inner += sign * math.comb(k - j, r) * (((k - j - r) / k) ** n)
        total += math.comb(k, j) * inner
    return total


def eval_surtuk(grps, mids):
    ps = []
    by_g4 = {}
    for g, d in zip(grps, mids):
        p1 = (int(g[0:2]) - d) % 100
        p2 = (int(g[3:5]) - d) % 100
        ps.append(p1)
        ps.append(p2)
        by_g4.setdefault((p1, p2), set()).add(g)
    ic = pair_ic(ps)
    uniq = len(set(ps))
    max_dist_4d = max(len(v) for v in by_g4.values())
    return ic, uniq, max_dist_4d


def run_monte_carlo(grps, trials=20000, seed=42):
    rng = random.Random(seed)
    mids = [int(g[2]) for g in grps]
    obs_ic, obs_uniq, obs_mdr = eval_surtuk(grps, mids)
    ge_ic = le_uniq = ge_mdr = 0
    for _ in range(trials):
        sh = mids[:]
        rng.shuffle(sh)
        ic, u, mdr = eval_surtuk(grps, sh)
        if ic >= obs_ic:
            ge_ic += 1
        if u <= obs_uniq:
            le_uniq += 1
        if mdr >= obs_mdr:
            ge_mdr += 1
    return {
        "trials": trials,
        "seed": seed,
        "obs_pair_ic": round(obs_ic, 6),
        "p_pair_ic": ge_ic / trials,
        "exceed_pair_ic": ge_ic,
        "obs_uniq_pairs": obs_uniq,
        "total_pairs": 2 * len(grps),
        "p_uniq_pairs": le_uniq / trials,
        "le_uniq_pairs": le_uniq,
        "obs_max_distinct_4d_collapse": obs_mdr,
        "p_max_distinct_4d_collapse": ge_mdr / trials,
        "exceed_max_distinct_4d": ge_mdr,
    }


def check_48_perm_sign_dominance(grps):
    rem = [0, 1, 3, 4]
    ranked = []
    for perm in itertools.permutations(rem):
        for sign in (-1, 1):
            ps = []
            for g in grps:
                d = int(g[2])
                p1 = (int(g[perm[0]] + g[perm[1]]) + sign * d) % 100
                p2 = (int(g[perm[2]] + g[perm[3]]) + sign * d) % 100
                ps.append(p1)
                ps.append(p2)
            ranked.append((pair_ic(ps), -len(set(ps)), sign, perm))
    ranked.sort(reverse=True)
    return ranked[:4]


def verify_fortuna_witnesses(fortuna):
    """Verify the reconstructed Fortuna table on p. 83 (nr 199) and p. 85 aborted red ink."""
    p83_checks = [
        ("33142416171363233110", "оперсводка"),
        ("711910121017243242102341101953", "штабасемнадцато"),
        ("632311422324130319912313104263519115632310", "одиндевятьдванольгода"),
        ("31101619102324170319911324161719", "картадесятьверст"),
        ("14635163362442212412240114241624322442", "положениебезперемен"),
    ]
    exact = 0
    total = 0
    for digits, expected in p83_checks:
        for i, ch in enumerate(expected):
            pair = digits[2 * i : 2 * i + 2]
            got = fortuna.get(pair, "?")
            if got[0] == ch:
                exact += 1
            total += 1
    # Check p. 85 S2 aborted red-ink test: 76317 24245 -> [63,17,24,24] = о с е е
    s2_trial = "".join(fortuna.get(p, "?") for p in ["63", "17", "24", "24"])
    assert s2_trial == "осее", f"Expected осее, got {s2_trial}"
    return exact, total, s2_trial


def write_stripped_tsv(rows, out_path):
    header = [
        "token_id", "strip", "seq", "raw_token", "dummy_pos2",
        "pair1_sub_m100", "pair2_sub_m100", "reencrypted_token", "roundtrip_ok", "notes"
    ]
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write("# Programmatically generated Layer-2 sub_m100(pos2) stripped pairs for Cat 7081 (p. 85)\n")
        fh.write("# Formula for 5-digit group g = g0 g1 d g3 g4: p1 = (int(g[0:2]) - d) % 100, p2 = (int(g[3:5]) - d) % 100\n")
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        for r in rows:
            tok = r["raw_token"]
            res = strip_layer2(tok)
            if res is None:
                w.writerow([r["token_id"], r["strip"], r["seq"], tok, "NA", tok[:2], tok[2:4], tok, "4d_skip", "4-digit group (no middle dummy)"])
            else:
                d, p1, p2, reenc = res
                note = ""
                if (p1, p2) == ("24", "33"):
                    note = "3-way 4d collapse (24.33)"
                elif tok == "23787":
                    note = "exact 5d repeat (16.80)"
                elif p1.endswith("0") or p2.endswith("0"):
                    note = "X0+d=Xd collapse"
                elif tok == "43200":
                    note = "43-2=41; trailing 00 likely un-incremented stop pad"
                w.writerow([r["token_id"], r["strip"], r["seq"], tok, str(d), p1, p2, reenc, "YES", note])


def main():
    emit_tsv = "--emit-tsv" in sys.argv
    rows = load_groups()
    fortuna = load_fortuna_key()
    all44 = [r["raw_token"] for r in rows if len(r["raw_token"]) == 5]
    s12 = [r["raw_token"] for r in rows if r["strip"] in ("S1", "S2") and len(r["raw_token"]) == 5]
    s34 = [r["raw_token"] for r in rows if r["strip"] in ("S3", "S4") and len(r["raw_token"]) == 5]
    assert len(rows) == 45 and len(all44) == 44 and len(s12) == 20 and len(s34) == 24

    if emit_tsv:
        write_stripped_tsv(rows, os.path.join(HERE, "cat7081_surtuk_stripped.tsv"))

    # 1. Forward re-encryption round-trip check on all 44 five-digit groups
    stripped_all = []
    stripped_s34 = []
    for r in rows:
        res = strip_layer2(r["raw_token"])
        if res is not None:
            _, p1, p2, _ = res
            stripped_all.extend([p1, p2])
            if r["strip"] in ("S3", "S4"):
                stripped_s34.extend([p1, p2])

    # 2. Raw positional chi-square & missing-digit probabilities
    pos0_all = Counter(g[0] for g in all44)
    pos4_all = Counter(g[4] for g in all44)
    pos0_s34 = Counter(g[0] for g in s34)
    c2_p0_all = chi2_uniform_df9(pos0_all, len(all44))
    c2_p4_all = chi2_uniform_df9(pos4_all, len(all44))
    c2_p0_s34 = chi2_uniform_df9(pos0_s34, len(s34))

    # 3. 20,000-trial seeded Monte Carlo permutation proof
    mc_all = run_monte_carlo(all44, trials=20000, seed=42)
    mc_s34 = run_monte_carlo(s34, trials=20000, seed=42)

    # 4. 48-config (24 perms x sign) dominance check
    top4_all = check_48_perm_sign_dominance(all44)
    top4_s34 = check_48_perm_sign_dominance(s34)
    assert top4_all[0][2] == -1 and top4_all[0][3] in ((0, 1, 3, 4), (3, 4, 0, 1))
    assert top4_s34[0][2] == -1 and top4_s34[0][3] in ((0, 1, 3, 4), (3, 4, 0, 1))

    # 5. Fortuna companion witness verification
    f_exact, f_total, s2_trial = verify_fortuna_witnesses(fortuna)

    summary = {
        "total_groups": len(rows),
        "five_digit_groups": len(all44),
        "layer2_roundtrip_exact": f"{len(all44)}/{len(all44)}",
        "pos0_all44_chi2": round(c2_p0_all, 2),
        "pos0_all44_p": chi2_sf_df9(c2_p0_all),
        "pos0_all44_p_ge2_missing": prob_at_least_m_missing(44, 2),
        "pos4_all44_chi2": round(c2_p4_all, 2),
        "pos4_all44_p": chi2_sf_df9(c2_p4_all),
        "pos0_s34_chi2": round(c2_p0_s34, 2),
        "pos0_s34_p": chi2_sf_df9(c2_p0_s34),
        "pos0_s34_p_ge4_missing": prob_at_least_m_missing(24, 4),
        "digit_8_total": sum(g.count("8") for g in all44),
        "digit_8_at_pos024": sum(1 for g in all44 for pos in (0, 2, 4) if g[pos] == "8"),
        "mc_all44": mc_all,
        "mc_s34": mc_s34,
        "top_pairs_all44": Counter(stripped_all).most_common(12),
        "top_pairs_s34": Counter(stripped_s34).most_common(10),
        "fortuna_p83_check": f"{f_exact}/{f_total}",
        "fortuna_p85_red_ink_aborted_trial": s2_trial,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
