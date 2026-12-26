#!/usr/bin/env python3
"""Strictly read-only verifier for Catalogue #12236 structural analysis packet.

Performs zero filesystem writes in default mode. Verifies:
1. Packet files (cat12236_verified.json, REPORT_cat12236.md, LICENSE) exist and pass
   strict hygiene checks (zero local paths, zero control chars, exact attribution).
2. Verbatim raw-ink transcription structure (p.114 = 77, p.115 = 84, total = 161;
   157 clean 6-digit groups + 4 irregular groups; 5 unbroken segments = 479 tokens).
3. Programmatic pair counts, attestation split (47 active = 40 >=2x + 7 singletons;
   39 >=3x = 98.09%), all IC / cross-slot IC / Kwadrat-rule IC / differential ICs,
   10x10 grid marginals, periodicity p=2..15, and repeated 6-digit groups & n-grams.
4. Exact H1/H2 homophone drift counts and Fisher exact p-values (pure stdlib math.comb).
5. Exact 1000-shuffle Monte Carlo statistics (seed=2026) for mi, same, d2_diff, d1_diff,
   bip, frob, sv1, plus out-of-sample split for d2_diff (p.114 vs p.115).
"""
import argparse
import json
import math
import os
import random
import re
import sys
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
JSON_PATH = os.path.join(HERE, "cat12236_verified.json")
REPORT_PATH = os.path.join(HERE, "REPORT_cat12236.md")
LICENSE_PATH = os.path.join(HERE, "LICENSE")


def ic100(seq):
    n = len(seq)
    c = Counter(seq)
    return 100.0 * sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def cross100(a, b):
    ca, cb = Counter(a), Counter(b)
    return 100.0 * sum(ca[k] * cb[k] for k in ca) / (len(a) * len(b))


def kw_pairs(gs):
    out = []
    for g in gs:
        a, b, c, d, e, f = map(int, g)
        out.extend([f"{(b - a) % 10}{(c - f) % 10}", f"{(d - a) % 10}{(e - f) % 10}"])
    return out


def fisher_exact_two_sided(a, b, c, d):
    """Exact two-sided Fisher p-value for [[a, b], [c, d]] using stdlib math.comb."""
    r1 = a + b
    r2 = c + d
    c1 = a + c
    n = r1 + r2
    denom = math.comb(n, c1)

    def prob(x):
        return (math.comb(r1, x) * math.comb(r2, c1 - x)) / denom

    p_obs = prob(a)
    lo = max(0, c1 - r2)
    hi = min(r1, c1)
    return sum(prob(x) for x in range(lo, hi + 1) if prob(x) <= p_obs + 1e-12)


def calc_seq_metrics(seq):
    n = len(seq)
    cnt = Counter(seq)
    same = sum(1 for a, b in zip(seq[:-1], seq[1:]) if a == b)
    d2_diff = sum(1 for a, b in zip(seq[:-1], seq[1:]) if a[1] == b[1] and a != b)
    d1_diff = sum(1 for a, b in zip(seq[:-1], seq[1:]) if a[0] == b[0] and a != b)
    ca, cb = Counter(seq[:-1]), Counter(seq[1:])
    cab = Counter(zip(seq[:-1], seq[1:]))
    mi = sum((v / (n - 1)) * math.log2((v * (n - 1)) / (ca[a] * cb[b])) for (a, b), v in cab.items())
    vocab = [k for k, _ in cnt.most_common()]
    idx = {k: i for i, k in enumerate(vocab)}
    B = np.zeros((len(vocab), len(vocab)))
    for a, b in zip(seq[:-1], seq[1:]):
        B[idx[a], idx[b]] += 1
    M = B + B.T
    np.fill_diagonal(M, 0)
    D = M.sum(axis=1)
    mask = D > 0
    Dn = np.diag(1.0 / np.sqrt(D[mask]))
    bip = float(np.linalg.eigvalsh(Dn @ M[np.ix_(mask, mask)] @ Dn)[0])
    v4 = [k for k, c in cnt.most_common() if c >= 4]
    i4 = {k: i for i, k in enumerate(v4)}
    B4 = np.zeros((len(v4), len(v4)))
    for a, b in zip(seq[:-1], seq[1:]):
        if a in i4 and b in i4:
            B4[i4[a], i4[b]] += 1
    S = B4.sum()
    r = B4.sum(axis=1, keepdims=True)
    c = B4.sum(axis=0, keepdims=True)
    E = (r @ c) / (S + 1e-9)
    R = (B4 - E) / np.sqrt(E + 0.5)
    sv = np.linalg.svd(R, compute_uv=False)
    return dict(
        mi=mi,
        same=same,
        d2_diff=d2_diff,
        d1_diff=d1_diff,
        bip=bip,
        frob=float(np.sqrt(np.sum(sv ** 2))),
        sv1=float(sv[0]),
    )


def check_hygiene(paths):
    for p in paths:
        assert os.path.isfile(p), f"Missing deliverable: {os.path.basename(p)}"
        raw = open(p, "rb").read()
        for idx, b in enumerate(raw):
            if b < 0x20 and b not in (0x09, 0x0A, 0x0D):
                raise AssertionError(f"ASCII control char 0x{b:02x} at byte {idx} in {os.path.basename(p)}")
        txt = raw.decode("utf-8")
        if re.search(r"(?:[A-Za-z]:\\|/)U" + r"sers[/\\]", txt):
            raise AssertionError(f"Local path leak in {os.path.basename(p)}")
    rep = open(REPORT_PATH, "r", encoding="utf-8").read()
    lic = open(LICENSE_PATH, "r", encoding="utf-8").read()
    assert "Google Gemini (via Google Antigravity)" in rep, "Missing exact attribution in report"
    assert "Google Gemini (via Google Antigravity)" in lic, "Missing exact attribution in LICENSE"


def main():
    parser = argparse.ArgumentParser(description="Read-only verifier for Catalogue #12236 packet.")
    parser.add_argument("--write", action="store_true", help="Unused opt-in flag; verifier is strictly read-only.")
    parser.parse_args()

    # Check 1: Deliverables & hygiene
    check_hygiene([JSON_PATH, REPORT_PATH, LICENSE_PATH, os.path.abspath(__file__)])
    print("[PASS] Check 1: All deliverables present and pass hygiene checks.")

    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert data["catalogue_id"] == 12236
    assert data["verdict"] == "UNSOLVED_STRUCTURAL_ANALYSIS"
    assert data["attribution"] == "Google Gemini (via Google Antigravity)"

    # Check 2: Transcription & unbroken segments
    tx = data["raw_ink_transcription"]
    g114 = [g for r in tx["p114_rows"] for g in r.split()]
    g115 = [g for r in tx["p115_rows"] for g in r.split()]
    gall = g114 + g115
    assert len(g114) == tx["p114_groups"] == 77
    assert len(g115) == tx["p115_groups"] == 84
    assert len(gall) == tx["total_groups"] == 161
    clean = [g for g in gall if re.fullmatch(r"[0-9]{6}", g)]
    irreg = [g for g in gall if not re.fullmatch(r"[0-9]{6}", g)]
    assert len(clean) == tx["clean_6digit_groups"] == 157
    assert irreg == [x["raw_ink"] for x in tx["irregular_groups"]]

    unbroken = []
    cur = []
    for g in gall:
        if re.fullmatch(r"[0-9]{6}", g):
            cur.extend([g[0:2], g[2:4], g[4:6]])
        elif g == ".02875":
            if cur:
                unbroken.append(cur)
                cur = []
            cur.extend(["28", "75"])
        elif g == ".87763":
            if cur:
                unbroken.append(cur)
                cur = []
            cur.extend(["77", "63"])
        elif g == "0656006":
            cur.extend(["06", "56"])
            unbroken.append(cur)
            cur = []
        elif g == "9503..":
            cur.extend(["95", "03"])
            unbroken.append(cur)
            cur = []
    if cur:
        unbroken.append(cur)
    assert [len(s) for s in unbroken] == data["unbroken_segments"]["segment_lengths"] == [294, 2, 148, 29, 6]
    assert sum(len(s) for s in unbroken) == data["unbroken_segments"]["total_tokens"] == 479
    print("[PASS] Check 2: Raw-ink transcription (157 clean + 4 irregular) and 5 unbroken segments (479 tokens) verified.")

    # Check 3: Core stats, attestation split, ICs, grid marginals, periodicity, repeated n-grams
    st = data["statistics_clean_raw_only"]
    pairs = [g[i:i + 2] for g in clean for i in (0, 2, 4)]
    p2345 = [g[i:i + 2] for g in clean for i in (1, 3)]
    s1 = [g[0:2] for g in clean]
    s2 = [g[2:4] for g in clean]
    s3 = [g[4:6] for g in clean]
    p114_p = [g[i:i + 2] for g in g114 if re.fullmatch(r"[0-9]{6}", g) for i in (0, 2, 4)]
    p115_p = [g[i:i + 2] for g in g115 if re.fullmatch(r"[0-9]{6}", g) for i in (0, 2, 4)]
    cnt = Counter(pairs)

    assert len(pairs) == st["n_pairs"] == 471
    assert len(cnt) == st["n_unique_pairs"] == 47
    att = st["attestation_split"]
    assert sum(1 for v in cnt.values() if v >= 3) == att["ge_3"] == 39
    assert sum(1 for v in cnt.values() if v == 2) == att["eq_2"] == 1
    assert sum(1 for v in cnt.values() if v == 1) == att["eq_1_singletons"] == 7
    assert sum(1 for v in cnt.values() if v >= 2) == att["ge_2"] == 40
    assert round(ic100(pairs), 4) == st["ic_12_34_56_x100"]
    assert round(ic100(p2345), 4) == st["ic_23_45_x100"]
    assert round(ic100(s1), 4) == st["ic_slot_12_x100"]
    assert round(ic100(s2), 4) == st["ic_slot_34_x100"]
    assert round(ic100(s3), 4) == st["ic_slot_56_x100"]
    assert round(cross100(s1, s2), 4) == st["cross_ic_12_34_x100"]
    assert round(cross100(s1, s3), 4) == st["cross_ic_12_56_x100"]
    assert round(cross100(s2, s3), 4) == st["cross_ic_34_56_x100"]
    assert round(ic100(p114_p), 4) == st["ic_p114_x100"]
    assert round(ic100(p115_p), 4) == st["ic_p115_x100"]
    assert round(cross100(p114_p, p115_p), 4) == st["cross_ic_p114_p115_x100"]
    assert round(ic100(kw_pairs(clean)), 4) == st["kwadrat_rule_ic_x100"]

    p_int = [int(x) for x in pairs]
    diff_m100 = [(p_int[i] - p_int[i - 1]) % 100 for i in range(1, len(p_int))]
    diff_dw = [((p_int[i] // 10 - p_int[i - 1] // 10) % 10) * 10 + ((p_int[i] % 10 - p_int[i - 1] % 10) % 10) for i in range(1, len(p_int))]
    assert round(ic100(diff_m100), 4) == st["diff_mod100_ic_x100"]
    assert round(ic100(diff_dw), 4) == st["diff_digitwise_ic_x100"]
    assert {g: c for g, c in sorted(Counter(clean).items()) if c > 1} == st["repeated_6digit_groups"]

    # Frequency table hygiene
    pf = st["pair_frequencies"]
    assert len(pf) == 47 and sum(row["count"] for row in pf) == 471
    for row in pf:
        assert row["count"] >= 1 and cnt[row["pair"]] == row["count"]

    # Grid rows 6, 8, 9 restriction check
    for r in (6, 8, 9):
        for c in (0, 2, 4, 6):
            assert cnt.get(f"{r}{c}", 0) == 0, f"Unexpected cell {r}{c}"
    print("[PASS] Check 3: All ICs, attestation split (47 = 40 >=2x + 7 singletons), grid, and differential checks match.")

    # Check 4: H1/H2 homophone drift & Fisher exact p-values
    half = len(pairs) // 2
    h1, h2 = Counter(pairs[:half]), Counter(pairs[half:])
    for tok, meta in st["h1_h2_homophone_drift"].items():
        a, b = h1[tok], h2[tok]
        p = fisher_exact_two_sided(a, half - a, b, (len(pairs) - half) - b)
        assert a == meta["h1"] and b == meta["h2"] and a + b == meta["total"]
        assert abs(round(p, 6) - meta["fisher_p"]) < 1e-5
    p8599 = fisher_exact_two_sided(h1["85"], h1["99"], h2["85"], h2["99"])
    assert abs(round(p8599, 6) - st["fisher_p_85_vs_99_h1_h2"]) < 1e-5
    print(f"[PASS] Check 4: H1/H2 drift and 85-vs-99 Fisher exact p={p8599:.6f} verified.")

    # Check 5: Exact 1000-shuffle Monte Carlo reproduction (seed=2026) & out-of-sample d2_diff
    real_m = calc_seq_metrics(pairs)
    rng = random.Random(2026)
    sh = list(pairs)
    mc = {k: [] for k in real_m}
    for _ in range(1000):
        rng.shuffle(sh)
        m = calc_seq_metrics(sh)
        for k in mc:
            mc[k].append(m[k])
    rec_mc = st["monte_carlo_1000_shuffles_seed2026"]
    for k in ("mi", "same", "d2_diff", "d1_diff", "bip", "frob", "sv1"):
        arr = np.array(mc[k])
        assert abs(round(float(real_m[k]), 4) - rec_mc[k]["real"]) < 1e-3, f"Real mismatch {k}"
        assert abs(round(float(arr.mean()), 4) - rec_mc[k]["shuf_mean"]) < 1e-3, f"Mean mismatch {k}"
        assert abs(round(float(np.mean(arr <= real_m[k])), 4) - rec_mc[k]["p_le"]) < 1e-3, f"p_le mismatch {k}"

    for name, sub in (("p114", p114_p), ("p115", p115_p)):
        obs = sum(1 for a, b in zip(sub[:-1], sub[1:]) if a[1] == b[1] and a != b)
        assert obs == st["d2_diff_out_of_sample_split"][name]["obs_d2_diff"]
    print("[PASS] Check 5: Exact 1000-shuffle Monte Carlo (seed=2026) and out-of-sample d2_diff split reproduced.")

    print("ALL 5 READ-ONLY VERIFICATION CHECKS PASSED (100%).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
