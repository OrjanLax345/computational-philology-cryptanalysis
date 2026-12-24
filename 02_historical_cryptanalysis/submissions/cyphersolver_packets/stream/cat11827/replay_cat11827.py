#!/usr/bin/env python3
"""Deterministic stdlib replay for catalogue #11827 (Col. G. Alvarez to T. Mastache, 22 Apr 1920).

Reads cat11827_groups.tsv and cat11827_key.tsv directly and reproduces:
- Raw body pair counts (clean vs right-edge clipped vs cancelled repeat)
- 3x9 row/column marginal and cell counts across clean body pairs
- Key attestation split (raw body occurrences and crib-core occurrences)
- Column-digit match rate against targets/martinez1920 / cat11826 (25-letter Spanish 3x9 column-major grid omitting W, matching 38=y)
- Row-shift d=(cr-rr)%3 distribution under both the Obregon copy (15=M,25=N,35=O)
  and the Mastache-variant M/N swap (15=N,25=M,35=O), exact two-sided binomial p-values,
  col-5 uniformity chi-square (df=2), and Wald-Wolfowitz runs test on d in {0,2}
- Negative-result periodicity sweep (periods 1..24) and historical keyword sweep
  on the d-stream

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent

ES_FREQ = {
    "A": 12.53, "B": 1.42, "C": 4.68, "D": 5.86, "E": 13.68, "F": 0.69,
    "G": 1.01, "H": 0.70, "I": 6.25, "J": 0.44, "K": 0.02, "L": 4.97,
    "M": 3.15, "N": 6.71, "O": 8.68, "P": 2.51, "Q": 0.88, "R": 6.87,
    "S": 7.98, "T": 4.63, "U": 3.93, "V": 0.90, "W": 0.01, "X": 0.22,
    "Y": 0.90, "Z": 0.52,
}

KEYWORDS = [
    "OBREGON", "IGUALA", "MASTACHE", "ALVAREZ", "GERONIMO", "FIGUEROA",
    "TELOLOAPAN", "AGUAPRIETA", "REVOLUCION", "GUERRERO", "ESTRADA",
    "MAYCOTTE", "MEXICO", "MARTINEZ", "CARRANZA", "TRINIDAD", "BRAVOS",
    "CHILPANCINGO", "CLAVE", "SECRETO",
]


def split_pairs(raw_ink: str) -> tuple[list[str], list[str]]:
    """Split a raw_ink token into (clean_2digit_pairs, clipped_pairs)."""
    s = raw_ink.strip().rstrip(".")
    clean: list[str] = []
    clipped: list[str] = []
    i = 0
    while i < len(s):
        if s[i : i + 2].isdigit() and len(s[i : i + 2]) == 2:
            clean.append(s[i : i + 2])
            i += 2
        else:
            m = re.match(r"(\d\[[^\]]+\]|\d\?)", s[i:])
            if m:
                clipped.append(m.group(1))
                i += len(m.group(1))
            else:
                raise ValueError(f"Unparseable chunk in {raw_ink!r} at {i}: {s[i:]!r}")
    return clean, clipped


def binom_p_two_sided(k: int, n: int, p: float = 0.5) -> float:
    def pmf(i: int) -> float:
        return math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))

    obs = pmf(k)
    return sum(pmf(i) for i in range(n + 1) if pmf(i) <= obs + 1e-15)


def runs_count(seq: list[int]) -> int:
    if not seq:
        return 0
    return 1 + sum(1 for i in range(1, len(seq)) if seq[i] != seq[i - 1])


def load_tsv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def run_replay() -> dict:
    grows = load_tsv("cat11827_groups.tsv")
    krows = load_tsv("cat11827_key.tsv")

    rc_to_mn: dict[tuple[int, int], str] = {}
    pt_to_mn: dict[str, tuple[int, int]] = {}
    pt_to_26: dict[str, tuple[int, int]] = {}
    for r in krows:
        rr, cc = int(r["row"]), int(r["col"])
        pt_mn = r["plaintext"]
        pt_26 = r["cat11826_plaintext"]
        rc_to_mn[(rr, cc)] = pt_mn
        pt_to_mn[pt_mn] = (rr, cc)
        pt_to_26[pt_26] = (rr, cc)

    body_rows = [r for r in grows if r["crib_scope"] != "cancelled_repeat"]
    cancelled_rows = [r for r in grows if r["crib_scope"] == "cancelled_repeat"]

    clean_pairs_all: list[str] = []
    clipped_total = 0
    row_counts: Counter[str] = Counter()
    col_counts: Counter[str] = Counter()
    cell_counts: Counter[str] = Counter()

    # Crib extraction: core = L1..L7 crib letters (excl. L0_W1 COMO and L5_W2 slip candidate)
    crib_core_obs: list[tuple[int, str, str, str, int, int, int, int]] = []
    crib_l0_obs: list[tuple[str, str, int, int, int, int]] = []
    d_internal_same = 0
    d_internal_diff = 0

    g_idx = 0  # 0-based clean body pair index starting at L1_W1
    for r in body_rows:
        clean, clipped = split_pairs(r["raw_ink"])
        if len(clean) != int(r["pair_count_clean"]):
            raise ValueError(f"{r['token_id']}: clean count mismatch")
        if len(clipped) != int(r["pair_count_clipped"]):
            raise ValueError(f"{r['token_id']}: clipped count mismatch")

        clean_pairs_all.extend(clean)
        clipped_total += len(clipped)
        for p in clean:
            row_counts[p[0]] += 1
            col_counts[p[1]] += 1
            cell_counts[p] += 1

        scope = r["crib_scope"]
        reading = r["crib_reading"]
        if scope == "crib_core":
            assert len(reading) == len(clean), f"{r['token_id']} length mismatch"
            d_word: list[int] = []
            for j, (ch, p) in enumerate(zip(reading, clean)):
                rr_mn, cc_mn = pt_to_mn[ch]
                cr, cc = int(p[0]), int(p[1])
                crib_core_obs.append((g_idx + j, r["token_id"], ch, p, rr_mn, cc_mn, cr, cc))
                d_word.append((cr - rr_mn) % 3)
            for j in range(1, len(d_word)):
                if d_word[j] in (0, 2) and d_word[j - 1] in (0, 2):
                    if d_word[j] == d_word[j - 1]:
                        d_internal_same += 1
                    else:
                        d_internal_diff += 1
        elif scope == "crib_core_prefix":
            # Prefix of token matched (L3_W3 OBREGON before tail 2537273[5?])
            for j, ch in enumerate(reading):
                p = clean[j]
                rr_mn, cc_mn = pt_to_mn[ch]
                cr, cc = int(p[0]), int(p[1])
                crib_core_obs.append((g_idx + j, r["token_id"], ch, p, rr_mn, cc_mn, cr, cc))
            d_word = [(int(clean[j][0]) - pt_to_mn[reading[j]][0]) % 3 for j in range(len(reading))]
            for j in range(1, len(d_word)):
                if d_word[j] in (0, 2) and d_word[j - 1] in (0, 2):
                    if d_word[j] == d_word[j - 1]:
                        d_internal_same += 1
                    else:
                        d_internal_diff += 1
        elif scope == "crib_core_suffix":
            # Suffix of token matched (L6_W3 MOMENTOS after prefix 2637)
            off = len(clean) - len(reading)
            for j, ch in enumerate(reading):
                p = clean[off + j]
                rr_mn, cc_mn = pt_to_mn[ch]
                cr, cc = int(p[0]), int(p[1])
                crib_core_obs.append((g_idx + off + j, r["token_id"], ch, p, rr_mn, cc_mn, cr, cc))
            d_word = [(int(clean[off + j][0]) - pt_to_mn[reading[j]][0]) % 3 for j in range(len(reading))]
            for j in range(1, len(d_word)):
                if d_word[j] in (0, 2) and d_word[j - 1] in (0, 2):
                    if d_word[j] == d_word[j - 1]:
                        d_internal_same += 1
                    else:
                        d_internal_diff += 1
        elif scope == "crib_L0_separate":
            assert len(reading) == len(clean)
            for ch, p in zip(reading, clean):
                rr_mn, cc_mn = pt_to_mn[ch]
                cr, cc = int(p[0]), int(p[1])
                crib_l0_obs.append((ch, p, rr_mn, cc_mn, cr, cc))

        if r["token_id"] != "L0_W1":
            g_idx += len(clean)

    # Verify key table attestation counts match
    crib_pt_counts = Counter(x[2] for x in crib_core_obs)
    key_raw_multi = sum(1 for r in krows if cell_counts[r["code"]] >= 2)
    key_raw_single = sum(1 for r in krows if cell_counts[r["code"]] == 1)
    key_raw_zero = sum(1 for r in krows if cell_counts[r["code"]] == 0)
    key_crib_multi = sum(1 for r in krows if crib_pt_counts[r["plaintext"]] >= 2)
    key_crib_single = sum(1 for r in krows if crib_pt_counts[r["plaintext"]] == 1)
    key_crib_zero = sum(1 for r in krows if crib_pt_counts[r["plaintext"]] == 0)
    for r in krows:
        if int(r["raw_body_count"]) != cell_counts[r["code"]]:
            raise ValueError(f"key raw_body_count mismatch on {r['code']}")
        if int(r["crib_core_count"]) != crib_pt_counts[r["plaintext"]]:
            raise ValueError(f"key crib_core_count mismatch on {r['code']}")

    # Column matches and Spanish coincidence probability
    n_core = len(crib_core_obs)
    col_match_core = sum(1 for x in crib_core_obs if x[5] == x[7])
    n_l0 = len(crib_l0_obs)
    col_match_l0 = sum(1 for x in crib_l0_obs if x[3] == x[5])

    col_prob: dict[int, float] = defaultdict(float)
    es_total = sum(f for ch, f in ES_FREQ.items() if ch in pt_to_mn)
    for ch, f in ES_FREQ.items():
        if ch in pt_to_mn:
            col_prob[pt_to_mn[ch][1]] += f / es_total
    ic_col = sum(v * v for v in col_prob.values())
    p_col_match_core = ic_col ** n_core

    # d=(cr-rr)%3 under M/N swap vs cat11826
    d_mn_all = Counter()
    d_mn_nc5 = Counter()
    d_mn_c5 = Counter()
    d_26_all = Counter()
    d_26_c5 = Counter()
    d_26_nc5 = Counter()
    d_l0_mn = Counter()
    cm_mn = Counter()

    for _, _, ch, _, rr_mn, cc_mn, cr, cc in crib_core_obs:
        dm = (cr - rr_mn) % 3
        rr_26, _ = pt_to_26[ch]
        d26 = (cr - rr_26) % 3
        d_mn_all[dm] += 1
        d_26_all[d26] += 1
        cm_mn[(rr_mn, cr)] += 1
        if cc_mn == 5:
            d_mn_c5[dm] += 1
            d_26_c5[d26] += 1
        else:
            d_mn_nc5[dm] += 1
            d_26_nc5[d26] += 1

    for ch, _, rr_mn, cc_mn, cr, cc in crib_l0_obs:
        d_l0_mn[(cr - rr_mn) % 3] += 1

    d_mn_incl_l0 = d_mn_all + d_l0_mn

    n_c5 = sum(d_mn_c5.values())
    chi2_26_c5 = sum((d_26_c5[k] - n_c5 / 3.0) ** 2 / (n_c5 / 3.0) for k in (0, 1, 2))
    chi2_mn_c5 = sum((d_mn_c5[k] - n_c5 / 3.0) ** 2 / (n_c5 / 3.0) for k in (0, 1, 2))

    # Runs test on d in {0, 2} across crib_core (excl. the single d=1 in ALTA)
    d_seq_02 = [(cr - rr_mn) % 3 for _, _, _, _, rr_mn, _, cr, _ in crib_core_obs if (cr - rr_mn) % 3 in (0, 2)]
    n0 = d_seq_02.count(0)
    n2 = d_seq_02.count(2)
    N02 = n0 + n2
    runs_obs = runs_count(d_seq_02)
    runs_exp = 1.0 + 2.0 * n0 * n2 / N02
    runs_var = (2.0 * n0 * n2 * (2.0 * n0 * n2 - N02)) / (N02 * N02 * (N02 - 1.0))
    runs_z = (runs_obs - runs_exp) / math.sqrt(runs_var)

    # Periodicity sweep (periods 1..24) on crib_core M/N-swap d stream
    best_per = (0, 0, 0.0)
    for per in range(1, 25):
        buckets: dict[int, Counter[int]] = defaultdict(Counter)
        for gi, _, _, _, rr_mn, _, cr, _ in crib_core_obs:
            buckets[gi % per][(cr - rr_mn) % 3] += 1
        hit = sum(c.most_common(1)[0][1] for c in buckets.values())
        if hit > best_per[1]:
            best_per = (per, hit, hit / n_core)

    # Keyword sweep on crib_core M/N-swap d stream
    best_kw = ("", "", 0, 0, 0.0)
    for kw in KEYWORDS:
        for mode in ("vow", "even", "mod3_02", "mod3"):
            for sh in range(len(kw)):
                hit = 0
                for gi, _, _, _, rr_mn, _, cr, _ in crib_core_obs:
                    d = (cr - rr_mn) % 3
                    ch = kw[(gi + sh) % len(kw)]
                    if mode == "vow":
                        pred = 2 if ch in "AEIOU" else 0
                    elif mode == "even":
                        pred = 2 if (ord(ch) - 65) % 2 == 1 else 0
                    elif mode == "mod3_02":
                        pred = 2 if (ord(ch) - 65) % 3 == 2 else 0
                    else:
                        pred = (ord(ch) - 65) % 3
                    if pred == d:
                        hit += 1
                if hit > best_kw[3]:
                    best_kw = (kw, mode, sh, hit, hit / n_core)

    return {
        "body_tokens": len(body_rows),
        "cancelled_tokens": len(cancelled_rows),
        "clean_pairs": len(clean_pairs_all),
        "clipped_pairs": clipped_total,
        "total_body_pairs": len(clean_pairs_all) + clipped_total,
        "distinct_clean_codes": len(cell_counts),
        "row_counts": {k: row_counts.get(k, 0) for k in ("1", "2", "3")},
        "col_counts": {k: col_counts.get(k, 0) for k in ("1", "2", "3", "4", "5", "6", "7", "8", "9")},
        "key_raw_attestation": {
            "attested_multi": key_raw_multi,
            "attested_singleton": key_raw_single,
            "unattested": key_raw_zero,
        },
        "key_crib_attestation": {
            "attested_multi": key_crib_multi,
            "attested_singleton": key_crib_single,
            "unattested": key_crib_zero,
        },
        "crib_core_chars": n_core,
        "crib_core_col_matches": col_match_core,
        "crib_l0_chars": n_l0,
        "crib_l0_col_matches": col_match_l0,
        "spanish_col_coincidence_rate": round(ic_col, 4),
        "p_col_match_core_sci": f"{p_col_match_core:.2e}",
        "d_cat11826_core": {str(k): d_26_all.get(k, 0) for k in (0, 1, 2)},
        "d_cat11826_col5": {str(k): d_26_c5.get(k, 0) for k in (0, 1, 2)},
        "d_cat11826_noncol5": {str(k): d_26_nc5.get(k, 0) for k in (0, 1, 2)},
        "d_mn_swap_core": {str(k): d_mn_all.get(k, 0) for k in (0, 1, 2)},
        "d_mn_swap_col5": {str(k): d_mn_c5.get(k, 0) for k in (0, 1, 2)},
        "d_mn_swap_noncol5": {str(k): d_mn_nc5.get(k, 0) for k in (0, 1, 2)},
        "d_mn_swap_l0": {str(k): d_l0_mn.get(k, 0) for k in (0, 1, 2)},
        "d_mn_swap_incl_l0": {str(k): d_mn_incl_l0.get(k, 0) for k in (0, 1, 2)},
        "p_d2_vs_d1_core": f"{binom_p_two_sided(d_mn_all[1], d_mn_all[1] + d_mn_all[2]):.3e}",
        "p_d2_vs_d1_noncol5": f"{binom_p_two_sided(d_mn_nc5[1], d_mn_nc5[1] + d_mn_nc5[2]):.3e}",
        "p_d2_vs_d1_col5": f"{binom_p_two_sided(d_mn_c5[1], d_mn_c5[1] + d_mn_c5[2]):.3e}",
        "p_d2_vs_d1_incl_l0": f"{binom_p_two_sided(d_mn_incl_l0[1], d_mn_incl_l0[1] + d_mn_incl_l0[2]):.3e}",
        "chi2_col5_cat11826": round(chi2_26_c5, 2),
        "chi2_col5_mn_swap": round(chi2_mn_c5, 2),
        "rr_to_cr_matrix_mn_core": {
            f"rr{rr}": {f"cr{cr}": cm_mn.get((rr, cr), 0) for cr in (1, 2, 3)}
            for rr in (1, 2, 3)
        },
        "runs_test_d02": {
            "n0": n0,
            "n2": n2,
            "n_total": N02,
            "runs_observed": runs_obs,
            "runs_expected": round(runs_exp, 2),
            "z_score": round(runs_z, 2),
        },
        "word_internal_same_d": d_internal_same,
        "word_internal_diff_d": d_internal_diff,
        "best_periodicity_1_to_24": {
            "period": best_per[0],
            "hits": best_per[1],
            "total": n_core,
            "pct": round(100.0 * best_per[2], 1),
        },
        "best_keyword_sweep": {
            "keyword": best_kw[0],
            "mode": best_kw[1],
            "shift": best_kw[2],
            "hits": best_kw[3],
            "total": n_core,
            "pct": round(100.0 * best_kw[4], 1),
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_replay(), indent=2))
